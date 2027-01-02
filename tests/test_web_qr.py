"""M6 na webapp: o QR so existe com VERIFICACAO_CHAVE, e a pagina /V/<codigo> confirma (ou nao) os codigos emitidos."""
import html
import io
import re
import time
import urllib.parse
from pathlib import Path

import pytest
from pypdf import PdfReader

pytest.importorskip("fastapi", reason="a webapp precisa do grupo `web` (uv sync)")
from core import i18n, qr
from fastapi.testclient import TestClient
from web.app import criar_app
from web.trabalhos import Motor

FX = Path(__file__).resolve().parent / "fixtures"
CHAVE = "chave-secreta-do-servidor-123456"
CAMPOS = dict(nome="Rifa de Natal", inicio="1", fim="5", digitos="4", modo="unico", max_ficheiro="300", papel="A4", margem="5", porfolha="")


@pytest.fixture(scope="module")
def motor():
    m = Motor(tempo_maximo_s=60)
    yield m
    m.parar()


@pytest.fixture(autouse=True)
def _ambiente(monkeypatch):
    monkeypatch.delenv("VERIFICACAO_CHAVE", raising=False)
    monkeypatch.setenv("PUBLIC_URL", "https://rifas.exemplo.pt")


@pytest.fixture
def c(tmp_path, motor):
    dist = tmp_path / "dist"
    dist.mkdir()
    (dist / "index.html").write_text('<html><head><!--seo:cabecalho--></head><body><div id="raiz"><!--seo:corpo--></div></body></html>', encoding="utf-8")
    with TestClient(criar_app(frontend=dist, armazenamento=tmp_path / "dados", motor=motor)) as cliente:
        yield cliente


def _sessao(c) -> str:
    h = {"X-Lingua": "pt"}
    s = c.post("/api/sessoes", headers=h).json()["sessao"]
    cab = {"X-Nome": urllib.parse.quote("t.pdf"), "Content-Type": "application/octet-stream", "X-Lingua": "pt"}
    assert c.put(f"/api/sessoes/{s}/template", content=(FX / "template_exemplo_1_rifa.pdf").read_bytes(), headers=cab).status_code == 200
    assert c.put(f"/api/sessoes/{s}/algarismos", content=(FX / "digitos_exemplo.pdf").read_bytes(), headers=cab).json()["pronto"]
    return s


def test_sem_chave_nao_ha_qr_e_pedi_lo_e_um_aviso(c):
    assert c.get("/api/publico").json()["qr"] is False
    s = _sessao(c)
    r = c.post(f"/api/sessoes/{s}/previa", json={**CAMPOS, "qr": "1"}, headers={"X-Lingua": "en"})
    assert r.status_code == 422 and "not available" in r.json()["detail"]
    assert c.post(f"/api/sessoes/{s}/gerar", json={**CAMPOS, "qr": "1"}, headers={"X-Lingua": "en"}).status_code == 422
    assert c.post(f"/api/sessoes/{s}/previa", json=CAMPOS).status_code == 200                       # sem QR continua tudo igual
    r = c.get("/V/ABC.DEF", headers={"Accept-Language": "en"})
    assert r.status_code == 404 and "not available" in r.text
    assert 'href="https://rifas.exemplo.pt/en?utm_source=qr"' in r.text and "Made with" in r.text                 # ligação de promoção, mesmo sem QR ligado


def test_com_chave_a_previa_e_a_geracao_levam_o_qr(c, monkeypatch):
    monkeypatch.setenv("VERIFICACAO_CHAVE", CHAVE)
    assert c.get("/api/publico").json()["qr"] is True
    s = _sessao(c)
    h = {"X-Lingua": "pt"}
    campos = {**CAMPOS, "qr": "1", "qr_posicao": "id", "qr_tamanho": "30"}
    assert c.post(f"/api/sessoes/{s}/previa", json=campos, headers=h).status_code == 200
    pagina = PdfReader(io.BytesIO(c.get(f"/api/sessoes/{s}/previa.pdf").content)).pages[0]
    assert pagina.get_contents().get_data().count(b"1 g ") >= 5
    assert c.post(f"/api/sessoes/{s}/gerar", json=campos, headers=h).status_code == 202
    for _ in range(300):
        if c.get(f"/api/sessoes/{s}/trabalho").json()["estado"] in ("ok", "erros", "falhou", "cancelado"):
            break
        time.sleep(0.2)
    assert c.get(f"/api/sessoes/{s}/trabalho").json()["estado"] == "ok"


def _codigo(serie="A-", numero="0001", evento="Rifa de Natal", identificador="") -> str:
    return qr.codigo(CHAVE.encode(), evento, serie, numero, identificador)


def test_a_pagina_confirma_um_codigo_emitido_com_o_aviso_e_sem_indexar(c, monkeypatch):
    monkeypatch.setenv("VERIFICACAO_CHAVE", CHAVE)
    r = c.get(f"/V/{_codigo()}", headers={"Accept-Language": "pt-PT"})
    assert r.status_code == 200 and "Código válido" in r.text and "Bilhete A-0001" in r.text and "Rifa: Rifa de Natal" in r.text
    assert "Não prova que o bilhete foi pago" in r.text
    assert r.headers["cache-control"] == "no-store" and "noindex" in r.headers["x-robots-tag"] and 'content="noindex,nofollow"' in r.text
    assert 'href="https://rifas.exemplo.pt/?utm_source=qr"' in r.text and "Feito com o Gerador de Rifas" in r.text    # ligação de promoção, pt sem prefixo
    pagina_en = c.get(f"/v/{_codigo().lower()}", headers={"Accept-Language": "en"}).text
    assert pagina_en.count("Valid code") == 1          # minusculas e noutra lingua
    assert 'href="https://rifas.exemplo.pt/en?utm_source=qr"' in pagina_en and "Made with Raffle Generator" in pagina_en
    sem_evento = c.get(f"/V/{_codigo(evento='')}", headers={"Accept-Language": "pt"}).text
    assert "Código válido" in sem_evento and "Rifa:" not in sem_evento


def test_a_pagina_mostra_o_sufixo_como_esta_no_bilhete(c, monkeypatch):
    monkeypatch.setenv("VERIFICACAO_CHAVE", CHAVE)
    r = c.get(f"/V/{_codigo(numero='0003-X')}", headers={"Accept-Language": "pt"})
    assert r.status_code == 200 and "Bilhete A-0003-X<" in r.text


@pytest.mark.parametrize("codigo", ["", "LIXO", "AAAA.BBBB", "MFRGG.AAAAAAAAAAAAAAAA", "A" * 200])
def test_um_codigo_invalido_ou_alterado_nao_valida(c, monkeypatch, codigo):
    monkeypatch.setenv("VERIFICACAO_CHAVE", CHAVE)
    r = c.get(f"/V/{codigo}" if codigo else "/V/x", headers={"Accept-Language": "pt"})
    assert r.status_code == 404 and "Código inválido ou alterado" in r.text and "Código válido" not in r.text
    assert html.escape(i18n.traduzir("web_qr_aviso", "pt")) not in r.text                                # «foi emitido» só num código válido (#538)
    assert "Feito com o Gerador de Rifas" in r.text                                                     # a ligação aparece mesmo com código inválido
    alterado = _codigo()[:-1] + ("A" if _codigo()[-1] != "A" else "B")
    assert c.get(f"/V/{alterado}").status_code == 404
    assert c.get(f"/V/{qr.codigo(b'outra-chave-completamente-diferente', 'x', 'A-', '0001')}").status_code == 404


def test_robots_nao_deixa_indexar_as_verificacoes_e_as_metricas_so_levam_o_resultado(c, monkeypatch):
    monkeypatch.setenv("VERIFICACAO_CHAVE", CHAVE)
    assert "Disallow: /v/" in c.get("/robots.txt").text and "Disallow: /V/" in c.get("/robots.txt").text
    c.get(f"/V/{_codigo()}")
    c.get("/V/lixo")
    serv = c.app.state.servico
    serv.metricas.descarregar(tudo=True)
    linhas = serv.metricas._consultar("SELECT tipo, a, b, c FROM eventos WHERE tipo='verificacao' ORDER BY a")
    assert linhas == [("verificacao", "invalido", "", ""), ("verificacao", "ok", "", "")]            # nunca o numero, a serie nem o evento


def test_a_ligacao_da_pagina_do_qr_conta_como_campanha_e_nao_leva_nada_do_bilhete(c, monkeypatch):
    """#353: a etiqueta é a mesma para qualquer bilhete (válido ou não), soma em «Campanhas» e não muda o endereço canónico."""
    monkeypatch.setenv("VERIFICACAO_CHAVE", CHAVE)
    ligacoes = {re.search(r'<a href="([^"]+)"', c.get(f"/V/{codigo}", headers={"Accept-Language": "en"}).text)[1]
                for codigo in (_codigo(), _codigo(evento="Outra rifa"), "lixo")}
    assert ligacoes == {"https://rifas.exemplo.pt/en?utm_source=qr"}
    destino = urllib.parse.urlsplit(ligacoes.pop())
    assert '<link rel="canonical" href="https://rifas.exemplo.pt/en" />' in c.get(f"{destino.path}?{destino.query}").text
    ecra = {"ecra_l": 390, "ecra_a": 844, "janela_l": 390, "janela_a": 700, "dpr": 3, "toque": True, "campanha": urllib.parse.parse_qs(destino.query)["utm_source"][0]}
    assert c.post("/api/ecra", json=ecra, headers={"User-Agent": "Mozilla/5.0 (iPhone)"}).status_code == 204
    paineis = {p["id"]: p for p in c.app.state.servico.metricas.evolucao(1)["paineis"]}
    assert [(s["nome"], s["valores"]) for s in paineis["campanhas"]["series"]] == [("qr", [1])]


def test_o_qr_tem_um_teto_de_numeros_proprio(c, monkeypatch):
    monkeypatch.setenv("VERIFICACAO_CHAVE", CHAVE)
    monkeypatch.setenv("MAX_NUMEROS_QR", "20")
    s = _sessao(c)
    h = {"X-Lingua": "pt"}
    maior = {**CAMPOS, "fim": "50", "qr": "1"}
    resumo = c.post(f"/api/sessoes/{s}/calcular", json=maior, headers=h).json()["resumo"]
    assert resumo["aviso"] and "20" in resumo["texto"]
    r = c.post(f"/api/sessoes/{s}/gerar", json=maior, headers=h)
    assert r.status_code == 422 and "20" in r.json()["detail"]
    assert c.post(f"/api/sessoes/{s}/calcular", json={**maior, "qr": ""}, headers=h).json()["resumo"]["aviso"] is False      # sem QR o teto e o de sempre


# ------------------------------------------------------------------ o identificador de cada rifa (#383)
def _desenho(c, s, **extra) -> bytes:
    campos = {**CAMPOS, "qr": "1", **extra}
    assert c.post(f"/api/sessoes/{s}/previa", json=campos, headers={"X-Lingua": "pt"}).status_code == 200
    return PdfReader(io.BytesIO(c.get(f"/api/sessoes/{s}/previa.pdf").content)).pages[0].get_contents().get_data()


def test_o_identificador_do_formulario_vai_no_qr_e_repo_lo_da_a_mesma_rifa(c, monkeypatch):
    monkeypatch.setenv("VERIFICACAO_CHAVE", CHAVE)
    s = _sessao(c)
    um, outro, sem = (_desenho(c, s, qr_id=i) for i in ("K7QM-2XWP", "ABCD-EFG7", ""))
    assert um != outro and um != sem
    assert _desenho(c, s, qr_id="k7qm2xwp") == um and _desenho(c, s) == sem


def test_um_identificador_mal_escrito_avisa_logo_e_nao_gera(c, monkeypatch):
    monkeypatch.setenv("VERIFICACAO_CHAVE", CHAVE)
    s = _sessao(c)
    h, mau = {"X-Lingua": "pt"}, {**CAMPOS, "qr": "1", "qr_id": "K7QM"}
    resumo = c.post(f"/api/sessoes/{s}/calcular", json=mau, headers=h).json()["resumo"]
    assert resumo["aviso"] and "8 caracteres" in resumo["texto"]
    for rota in ("previa", "gerar"):
        r = c.post(f"/api/sessoes/{s}/{rota}", json=mau, headers=h)
        assert r.status_code == 422 and "K7QM-2XWP" in r.json()["detail"]
    sem_qr = c.post(f"/api/sessoes/{s}/calcular", json={**mau, "qr": ""}, headers=h).json()["resumo"]
    assert sem_qr["aviso"] is False                                                                     # sem QR o campo nao conta


def test_a_pagina_mostra_o_identificador_e_explica_o_em_todas_as_linguas(c, monkeypatch):
    from core import i18n
    monkeypatch.setenv("VERIFICACAO_CHAVE", CHAVE)
    for lg in i18n.LINGUAS:
        r = c.get(f"/V/{_codigo(identificador='K7QM2XWP')}", headers={"Accept-Language": lg})
        assert r.status_code == 200 and f'<html lang="{lg}">' in r.text and "K7QM-2XWP" in r.text, lg
        assert html.escape(i18n.traduzir("web_qr_id_explica", lg)) in r.text and html.escape(i18n.traduzir("web_qr_aviso", lg)) in r.text
    antigo = c.get(f"/V/{_codigo()}", headers={"Accept-Language": "pt"}).text                             # um bilhete ja impresso
    assert "Código válido" in antigo and "Identificador" not in antigo


def test_um_tamanho_do_qr_invalido_usa_o_valor_por_omissao(c, monkeypatch):
    """#436: «²» passa no `isdigit()` e rebentava no `int()`."""
    monkeypatch.setenv("VERIFICACAO_CHAVE", CHAVE)
    s = _sessao(c)
    paginas = []
    for tamanho in ("²", str(qr.TAMANHO_PADRAO)):
        assert c.post(f"/api/sessoes/{s}/previa", json={**CAMPOS, "qr": "1", "qr_tamanho": tamanho}).status_code == 200
        paginas.append(PdfReader(io.BytesIO(c.get(f"/api/sessoes/{s}/previa.pdf").content)).pages[0].get_contents().get_data())
    assert paginas[0] == paginas[1]
