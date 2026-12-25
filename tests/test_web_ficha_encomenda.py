"""B11.6 na webapp: o PDF da ficha de encomenda (quantidade, paginas, tamanho, cor, acabamento) por sessao."""
import io
import urllib.parse
from pathlib import Path

import pytest
from PIL import Image
from pypdf import PdfReader

from core import i18n

pytest.importorskip("fastapi", reason="a webapp precisa do grupo `web` (uv sync)")
from fastapi.testclient import TestClient
from web.app import criar_app
from web.trabalhos import Motor

FX = Path(__file__).resolve().parent / "fixtures"
PDF_UMA, PDF_MULTI, DIGITOS = "template_exemplo_1_rifa.pdf", "template_exemplo.pdf", "digitos_exemplo.pdf"
CAMPOS = dict(nome="Rifa", inicio="1", fim="50", digitos="4", modo="unico", max_ficheiro="300", papel="A4", margem="5", porfolha="")


@pytest.fixture(scope="module")
def motor():
    m = Motor(tempo_maximo_s=60)
    yield m
    m.parar()


@pytest.fixture
def c(tmp_path, motor):
    dist = tmp_path / "dist"
    dist.mkdir()
    (dist / "index.html").write_text('<html><head><!--seo:cabecalho--></head><body><div id="raiz"><!--seo:corpo--></div></body></html>', encoding="utf-8")
    with TestClient(criar_app(frontend=dist, armazenamento=tmp_path / "dados", motor=motor)) as cliente:
        yield cliente


def _sessao(c, template=PDF_UMA) -> str:
    h = {"X-Lingua": "pt"}
    s = c.post("/api/sessoes", headers=h).json()["sessao"]
    cab = {"X-Nome": urllib.parse.quote("t.pdf"), "Content-Type": "application/octet-stream", "X-Lingua": "pt"}
    assert c.put(f"/api/sessoes/{s}/template", content=(FX / template).read_bytes(), headers=cab).status_code == 200
    assert c.put(f"/api/sessoes/{s}/algarismos", content=(FX / DIGITOS).read_bytes(), headers=cab).json()["pronto"]
    return s


def test_sessao_inexistente_da_404(c):
    r = c.post("/api/sessoes/nao-existe/ficha-encomenda.pdf", json=CAMPOS, headers={"X-Lingua": "pt"})
    assert r.status_code == 404


def test_com_folha_sai_o_tamanho_do_papel_e_as_marcas(c):
    s = _sessao(c, PDF_UMA)
    r = c.post(f"/api/sessoes/{s}/ficha-encomenda.pdf", json={**CAMPOS, "marcas": "1"}, headers={"X-Lingua": "pt"})
    assert r.status_code == 200 and r.content.startswith(b"%PDF")
    assert r.headers["content-type"] == "application/pdf"
    assert "ficha-encomenda.pdf" in r.headers["content-disposition"]
    assert r.headers["cache-control"] == "no-store" and r.headers["x-content-type-options"] == "nosniff"
    texto = PdfReader(io.BytesIO(r.content)).pages[0].extract_text()
    assert "50" in texto and "A4" in texto
    assert "Cortar pelas marcas de corte impressas" in texto


def test_sem_folha_o_tamanho_sai_como_o_do_modelo_carregado(c):
    s = _sessao(c, PDF_MULTI)
    r = c.post(f"/api/sessoes/{s}/ficha-encomenda.pdf", json=CAMPOS, headers={"X-Lingua": "pt"})
    assert r.status_code == 200
    texto = PdfReader(io.BytesIO(r.content)).pages[0].extract_text()
    assert "Igual ao modelo carregado" in texto
    assert "Corte reto com guilhotina" in texto


def _da_galeria(c, desenho: str) -> str:
    s = c.post("/api/sessoes", headers={"X-Lingua": "pt"}).json()["sessao"]
    assert c.post(f"/api/sessoes/{s}/galeria", json={"desenho": desenho}, headers={"X-Lingua": "pt"}).json()["pronto"]
    return s


def _ficha(c, s: str, lg: str = "pt", **campos) -> str:
    r = c.post(f"/api/sessoes/{s}/ficha-encomenda.pdf", json={**CAMPOS, **campos}, headers={"X-Lingua": lg})
    assert r.status_code == 200
    paginas = PdfReader(io.BytesIO(r.content)).pages
    assert len(paginas) == 1
    return paginas[0].extract_text()


def _logotipo(c, s: str, cor: tuple) -> None:
    b = io.BytesIO()
    Image.new("RGB", (40, 40), cor).save(b, "PNG")
    cab = {"X-Nome": "l.png", "Content-Type": "application/octet-stream", "X-Lingua": "pt"}
    assert c.put(f"/api/sessoes/{s}/logotipo", content=b.getvalue(), headers=cab).status_code == 200


@pytest.mark.parametrize("template", ["natal", PDF_UMA])
def test_modelo_colorido_nunca_diz_so_a_preto(c, template):
    s = _da_galeria(c, template) if template == "natal" else _sessao(c, template)
    for campos in ({}, {"cor_numeros": "#000000"}):              # o fundo continua a cores
        t = _ficha(c, s, **campos)
        assert "Sim, a cores" in t and "só a preto" not in t


def test_modelo_a_preto_so_passa_a_cores_com_cor_nos_numeros_na_serie_ou_no_logotipo(c):
    s = _da_galeria(c, "minimal")
    assert "Não, só a preto" in _ficha(c, s)
    assert "Não, só a preto" in _ficha(c, s, cor_numeros="#333333")
    assert "Sim, a cores" in _ficha(c, s, cor_numeros="#c81e1e")
    assert "Sim, a cores" in _ficha(c, s, cor_serie="1", prefixos="A-,B-")
    _logotipo(c, s, (90, 90, 90))
    assert "Não, só a preto" in _ficha(c, s)
    _logotipo(c, s, (20, 90, 200))
    assert "Sim, a cores" in _ficha(c, s)


def test_tem_as_linhas_da_grafica(c):
    t = _ficha(c, _sessao(c, PDF_UMA))
    assert "Já incluída no PDF: não voltar a numerar" in t
    assert "PICOTADO ENTRE TALÃO E BILHETE" in t and "Sim" in t and "Não" in t
    assert "Blocos de: ______ bilhetes, agrafados" in t


@pytest.mark.parametrize("lg", ["pt", "en", "hi"])
def test_leva_o_endereco_do_guia_para_graficas(c, monkeypatch, lg):
    """#356: quem recebe a ficha é a gráfica; o endereço é o do guia dela, na língua da página."""
    monkeypatch.setenv("PUBLIC_URL", "https://rifas.exemplo.pt")
    esperado = "https://rifas.exemplo.pt/rifas-para-graficas" if lg == "pt" else f"https://rifas.exemplo.pt/{lg}/rifas-para-graficas"
    assert esperado in _ficha(c, _da_galeria(c, "minimal"), lg)


def test_sem_template_analisado_da_409(c):
    s = c.post("/api/sessoes", headers={"X-Lingua": "pt"}).json()["sessao"]
    r = c.post(f"/api/sessoes/{s}/ficha-encomenda.pdf", json=CAMPOS, headers={"X-Lingua": "pt"})
    assert r.status_code == 409


def test_intervalo_invertido_da_422(c):
    s = _sessao(c, PDF_UMA)
    r = c.post(f"/api/sessoes/{s}/ficha-encomenda.pdf", json={**CAMPOS, "inicio": "50", "fim": "1"}, headers={"X-Lingua": "pt"})
    assert r.status_code == 422


def test_saltos_que_esvaziam_tudo_dao_422(c):
    s = _sessao(c, PDF_UMA)
    r = c.post(f"/api/sessoes/{s}/ficha-encomenda.pdf", json={**CAMPOS, "inicio": "1", "fim": "3", "saltar": "1-3"}, headers={"X-Lingua": "pt"})
    assert r.status_code == 422


def test_a_lingua_traduz_os_rotulos(c):
    s = _da_galeria(c, "minimal")
    texto = _ficha(c, s, "en")
    assert "Order sheet for the print shop" in texto and "No, black only" in texto


@pytest.mark.parametrize("lg", i18n.LINGUAS)
def test_uma_pagina_e_todas_as_letras_nas_22_linguas(c, lg):
    """Sem o quadrado de «letra que não existe»: o texto extraído é o traduzido (o hindi, sem letra para o PDF, sai em inglês)."""
    t = _ficha(c, _da_galeria(c, "minimal"), lg).replace("\r", "").replace("\n", "").replace(" ", "")
    esperado = "en" if lg == "hi" else lg
    for chave in ("titulo", "numeracao_valor", "blocos_valor", "acabamento_reto"):
        assert i18n.traduzir(f"web_ficha_{chave}", esperado).replace(" ", "") in t


def test_a_ficha_faz_se_na_fila_dos_desenhos(c, monkeypatch):
    import threading
    from web import trabalhos
    onde, ler = [], trabalhos._marca
    monkeypatch.setattr(trabalhos, "_marca", lambda *a: onde.append(threading.current_thread().name) or ler(*a))
    s = _sessao(c, PDF_UMA)
    assert c.post(f"/api/sessoes/{s}/ficha-encomenda.pdf", json=CAMPOS, headers={"X-Lingua": "pt"}).status_code == 200
    assert len(onde) == 1 and onde[0].startswith("desenhos")
