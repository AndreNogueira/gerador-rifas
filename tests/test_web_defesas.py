"""Defesas de um servico publico: corpos enormes, entradas estragadas, imagens e PDFs que rebentam a memoria, limites por hora e registos sem IP."""
import io
import os
import socket
import subprocess
import sys
import threading
import time
import urllib.request
from pathlib import Path

import pytest

pytest.importorskip("fastapi", reason="a webapp precisa do grupo `web` (uv sync)")
import core
from core import marca, motor, series
from core.pdftexto import Extrator, PdfDemasiadoComplexo
from fastapi.testclient import TestClient
from PIL import Image
from pypdf import PdfReader, PdfWriter
from pypdf.generic import ArrayObject, DecodedStreamObject, DictionaryObject, NameObject, NumberObject
from web import admin, callback, chaves_api, config, corpo
from web.app import criar_app
from web.trabalhos import Motor

RAIZ = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="module")
def motor_web():
    m = Motor(tempo_maximo_s=60)
    yield m
    m.parar()


@pytest.fixture
def cliente(tmp_path, motor_web):
    with TestClient(criar_app(frontend=tmp_path / "sem_frontend", armazenamento=tmp_path / "dados", motor=motor_web), raise_server_exceptions=False) as c:
        yield c


# ------------------------------------------------------------------ corpos e entradas
def _aos_bocados(n, bocado=65536):
    for _ in range(n // bocado + 1):
        yield b"x" * bocado


@pytest.mark.parametrize("sem_tamanho", [False, True])
def test_corpo_grande_demais_da_413_com_os_cabecalhos_de_seguranca(cliente, sem_tamanho):
    n = 2 * corpo.MB
    r = cliente.post("/api/comentarios", content=_aos_bocados(n) if sem_tamanho else b"x" * n, headers={"Content-Type": "application/json", "X-Lingua": "pt"})
    assert r.status_code == 413 and r.json()["tipo"] == "aviso"
    assert r.headers["x-content-type-options"] == "nosniff"


def test_tetos_por_caminho():
    assert corpo.teto("/api/comentarios") == corpo.OMISSAO
    assert corpo.teto("/api/cartaz/pdf") == 20 * corpo.MB
    assert corpo.teto("/api/sessoes/abc/template") > config.limite_upload_mb() * corpo.MB
    assert corpo.teto("/api/sessoes/abc/outra/template") == corpo.OMISSAO


def test_erro_de_validacao_nao_devolve_o_que_foi_enviado(cliente):
    r = cliente.post("/api/comentarios", json={"texto": ["segredo" * 1000]})
    assert r.status_code == 422 and "segredo" not in r.text and len(r.content) < 5000


def test_texto_com_surrogates_soltos_nao_da_500(cliente):
    for caminho, dados in (("/api/v1/signup", b'{"name": "a\\ud800b"}'), ("/api/admin/entrar", b'{"token": "\\ud800"}')):
        r = cliente.post(caminho, content=dados, headers={"Content-Type": "application/json"})
        assert r.status_code < 500, caminho


def test_caminho_com_byte_nulo_e_404(tmp_path, motor_web):
    (tmp_path / "index.html").write_text("<html><head></head><body></body></html>", encoding="utf-8")
    with TestClient(criar_app(frontend=tmp_path, armazenamento=tmp_path / "dados", motor=motor_web), raise_server_exceptions=False) as c:
        assert c.get("/a%00b").status_code == 404


def test_cookie_do_painel_com_algarismos_de_outra_escrita_nao_rebenta(monkeypatch):
    monkeypatch.setenv("ADMIN_TOKEN", "uma-palavra-passe-longa-123")
    for valor in ("\u0661\u0662.admin.x", "9" * 5000 + ".admin.x", "\u00b2.admin.x", ""):
        assert not admin.cookie_papel(valor)


# ------------------------------------------------------------------ motor
def test_intervalo_enorme_conta_se_sem_o_percorrer():
    t = time.monotonic()
    assert series.quantos(1, 10**15, ()) == 10**15
    assert time.monotonic() - t < 0.5


def test_quantos_da_o_mesmo_que_contar_um_a_um():
    for saltar in ((), ((3, 3),), ((0, 2), (5, 99)), ((2, 6), (4, 8)), ((1, 10),)):
        assert series.quantos(1, 10, saltar) == sum(1 for n in range(1, 11) if not any(a <= n <= b for a, b in saltar))


def _png(lado):
    b = io.BytesIO()
    Image.new("1", (lado, lado)).save(b, "PNG")
    return b.getvalue()


def test_imagem_com_demasiados_pixeis_e_recusada_antes_de_abrir():
    grande = _png(12_000)                                      # 144 Mpx em poucos KB
    assert len(grande) < 100_000
    with pytest.raises(core.ErroRifas):
        marca.ler_logotipo(grande)
    with pytest.raises(ValueError):
        motor.verificar_pixeis(Image.open(io.BytesIO(grande)), motor.MAX_PIXEIS)
    motor.verificar_pixeis(Image.open(io.BytesIO(_png(100))), motor.MAX_PIXEIS)


def _pdf_com_formularios(niveis, repetir, ciclo=False):
    """Cada formulario chama `repetir` vezes o seguinte; com `ciclo`, o ultimo volta a chamar o primeiro."""
    w = PdfWriter()
    pag = w.add_blank_page(200, 200)
    refs = []
    for i in range(niveis):
        f = DecodedStreamObject()
        f.set_data(b"/F Do " * repetir if i or ciclo else b"0 0 m")
        f.update({NameObject("/Type"): NameObject("/XObject"), NameObject("/Subtype"): NameObject("/Form"),
                  NameObject("/BBox"): ArrayObject([NumberObject(x) for x in (0, 0, 200, 200)])})
        if i:
            f[NameObject("/Resources")] = DictionaryObject({NameObject("/XObject"): DictionaryObject({NameObject("/F"): refs[-1]})})
        refs.append(w._add_object(f))
    if ciclo:
        refs[0].get_object()[NameObject("/Resources")] = DictionaryObject({NameObject("/XObject"): DictionaryObject({NameObject("/F"): refs[-1]})})
    pag[NameObject("/Resources")] = DictionaryObject({NameObject("/XObject"): DictionaryObject({NameObject("/F"): refs[-1]})})
    c = DecodedStreamObject()
    c.set_data(b"/F Do")
    pag[NameObject("/Contents")] = w._add_object(c)
    b = io.BytesIO()
    w.write(b)
    return PdfReader(io.BytesIO(b.getvalue()))


@pytest.mark.parametrize("args", [(30, 4, False), (3, 2, True)])
def test_pdf_com_formularios_encadeados_acaba_depressa(args):
    leitor = _pdf_com_formularios(*args)
    t = time.monotonic()
    try:
        Extrator(leitor, leitor.pages[0])
    except PdfDemasiadoComplexo:
        pass
    assert time.monotonic() - t < 3


# ------------------------------------------------------------------ limites e API v1
def test_gravacoes_tem_teto_por_hora(cliente):
    serv = cliente.app.state.servico
    codigos = [serv.limite_gravacoes_ip.permitir("a") for _ in range(41)]
    assert codigos == [True] * 40 + [False] and serv.limite_gravacoes_ip.permitir("b")


def test_signup_recusa_nome_vazio_e_para_quando_ha_demasiados_por_decidir(cliente, monkeypatch):
    assert cliente.post("/api/v1/signup", json={"name": "   "}).status_code == 422
    monkeypatch.setattr(chaves_api, "MAX_PEDIDOS_PENDENTES", 1)
    assert cliente.post("/api/v1/signup", json={"name": "A"}).status_code == 201
    assert cliente.post("/api/v1/signup", json={"name": "B"}).status_code == 503


def test_pedidos_de_chave_apagam_se_ao_fim_do_prazo(cliente):
    chaves = cliente.app.state.servico.chaves
    velho = chaves.pedir("antigo")
    agora = chaves._relogio()
    chaves._relogio = lambda: agora + (chaves_api.DIAS_PEDIDO + 1) * 86400
    novo = chaves.pedir("novo")
    assert [p.id for p in chaves.listar_pedidos()] == [novo.id] and velho.id != novo.id


@pytest.mark.parametrize("url", ["http://a.pt/x", "https://", "https://a.pt:99999/", "https://a.pt/a b", "https://a.pt/\r\nX: 1", "https://[::1", "https://é.pt/"])
def test_callback_com_forma_invalida(url):
    assert not callback.forma_valida(url) and not callback.url_e_segura(url)


def test_callback_so_para_enderecos_publicos():
    for ip in ("127.0.0.1", "10.0.0.1", "169.254.169.254", "100.64.0.1", "::1", "::ffff:10.0.0.1"):
        assert not callback._endereco_publico(ip), ip
    assert callback._endereco_publico("8.8.8.8") and callback.forma_valida("https://exemplo.pt/x?a=1")


def test_asterisco_nos_proxies_e_ignorado(monkeypatch):
    monkeypatch.setenv("FORWARDED_ALLOW_IPS", "*")
    assert "*" not in config.proxies_de_confianca() and "10.0.0.0/8" in config.proxies_de_confianca()
    monkeypatch.setenv("FORWARDED_ALLOW_IPS", "*, 10.1.0.0/16")
    assert config.proxies_de_confianca() == "10.1.0.0/16"


# ------------------------------------------------------------------ registos
def test_o_servidor_a_serio_nao_escreve_enderecos_ip_nos_registos(tmp_path):
    """Arranca `python -m src.web` como em producao e faz um pedido «atras do proxy»: o IP do visitante nao pode aparecer na saida."""
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        porta = s.getsockname()[1]
    amb = {**os.environ, "PORT": str(porta), "RIFAS_ARMAZENAMENTO": str(tmp_path / "a"), "RIFAS_METRICAS": str(tmp_path / "m"),
           "KEEPALIVE": "0", "INDEXNOW": "0", "PYTHONUNBUFFERED": "1"}
    amb.pop("DATABASE_URL", None)
    p = subprocess.Popen([sys.executable, "-m", "src.web"], cwd=RAIZ, env=amb, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    saida = []
    leitor = threading.Thread(target=lambda: saida.extend(p.stdout), daemon=True)
    leitor.start()
    try:
        fim = time.monotonic() + 60
        while True:
            try:
                pedido = urllib.request.Request(f"http://127.0.0.1:{porta}/api/linguas?x=1", headers={"X-Forwarded-For": "203.0.113.77"})
                assert urllib.request.urlopen(pedido, timeout=5).status == 200
                break
            except OSError:
                assert p.poll() is None and time.monotonic() < fim, b"".join(saida).decode(errors="replace")
                time.sleep(0.3)
        time.sleep(0.5)
    finally:
        p.terminate()
        p.wait(20)
        leitor.join(5)
    texto = b"".join(saida).decode(errors="replace")
    assert "/api/linguas" in texto and "203.0.113.77" not in texto and "127.0.0.1:" not in texto.replace(f"127.0.0.1:{porta}", "")
