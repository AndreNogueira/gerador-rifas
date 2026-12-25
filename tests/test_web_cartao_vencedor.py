"""B11.4 na webapp: o PDF do cartão do vencedor (prémio + número do sorteio), sem sessão, e o QR só com `VERIFICACAO_CHAVE`."""
import io

import pytest
from pypdf import PdfReader

pytest.importorskip("fastapi", reason="a webapp precisa do grupo `web` (uv sync)")
from web.app import criar_app

CHAVE = "chave-secreta-do-servidor-123456"
PEDIDO = {"premio": "Cabaz de Natal", "numero": "42", "desenho": "bosque"}


@pytest.fixture(autouse=True)
def _ambiente(monkeypatch):
    monkeypatch.delenv("VERIFICACAO_CHAVE", raising=False)


@pytest.fixture
def c(tmp_path):
    from fastapi.testclient import TestClient
    dist = tmp_path / "dist"
    dist.mkdir()
    (dist / "index.html").write_text('<html><head><!--seo:cabecalho--></head><body><div id="raiz"><!--seo:corpo--></div></body></html>', encoding="utf-8")
    with TestClient(criar_app(frontend=dist, armazenamento=tmp_path / "dados")) as cliente:
        yield cliente


def test_o_pdf_sai_com_o_premio_e_o_numero_sem_nada_guardado(c):
    r = c.post("/api/cartao-vencedor.pdf", json=PEDIDO, headers={"X-Lingua": "pt"})
    assert r.status_code == 200 and r.content.startswith(b"%PDF")
    assert r.headers["content-type"] == "application/pdf" and "cartao-vencedor.pdf" in r.headers["content-disposition"]
    assert r.headers["cache-control"] == "no-store" and r.headers["x-content-type-options"] == "nosniff"
    texto = PdfReader(io.BytesIO(r.content)).pages[0].extract_text()
    assert "Cabaz de Natal" in texto and "42" in texto


@pytest.mark.parametrize(("lingua", "legenda"), [("ru", "ВЫПАВШИЙ НОМЕР"), ("ja", "当選番号"), ("hi", "DRAWN NUMBER")])
def test_as_legendas_saem_na_lingua_pedida_ou_em_ingles_sem_letra_para_ela(c, lingua, legenda):
    r = c.post("/api/cartao-vencedor.pdf", json=PEDIDO, headers={"X-Lingua": lingua})
    assert r.status_code == 200 and legenda in PdfReader(io.BytesIO(r.content)).pages[0].extract_text()


def test_sem_evento_nao_ha_qr_nem_texto_do_evento(c):
    r = c.post("/api/cartao-vencedor.pdf", json=PEDIDO)
    assert r.status_code == 200
    sem_evento = len(r.content)
    r2 = c.post("/api/cartao-vencedor.pdf", json={**PEDIDO, "evento": "Festa da escola"})
    assert r2.status_code == 200
    texto = PdfReader(io.BytesIO(r2.content)).pages[0].extract_text()
    assert "Festa da escola" in texto                                  # evento aparece como texto simples...
    assert len(r2.content) < sem_evento + 2000                         # ...mas sem a chave no servidor, sem QR (PDF não cresce muito)


def test_com_evento_e_verificacao_chave_o_qr_entra_no_pdf(c, monkeypatch):
    sem_chave = c.post("/api/cartao-vencedor.pdf", json={**PEDIDO, "evento": "Festa da escola"})
    monkeypatch.setenv("VERIFICACAO_CHAVE", CHAVE)
    com_chave = c.post("/api/cartao-vencedor.pdf", json={**PEDIDO, "evento": "Festa da escola"})
    assert com_chave.status_code == 200
    assert len(com_chave.content) > len(sem_chave.content) + 500       # o QR (muitos quadrados desenhados) faz o PDF crescer bem mais
    texto = PdfReader(io.BytesIO(com_chave.content)).pages[0].extract_text()
    assert "Festa da escola" in texto


def test_sem_logica_nova_de_verificacao_o_qr_do_cartao_confirma_na_pagina_de_sempre(c, monkeypatch):
    from core import qr
    monkeypatch.setenv("VERIFICACAO_CHAVE", CHAVE)
    r = c.post("/api/cartao-vencedor.pdf", json={**PEDIDO, "evento": "Festa da escola"})
    assert r.status_code == 200
    codigo = qr.codigo(CHAVE.encode(), qr.evento_limpo("Festa da escola"), "", PEDIDO["numero"])
    pagina = c.get(f"/V/{codigo}", headers={"Accept-Language": "pt"})
    assert pagina.status_code == 200 and "Código válido" in pagina.text and "Festa da escola" in pagina.text


def test_com_identificador_a_pagina_do_cartao_mostra_o(c, monkeypatch):
    from core import qr
    monkeypatch.setenv("VERIFICACAO_CHAVE", CHAVE)
    enderecos = []
    original = qr.url
    monkeypatch.setattr(qr, "url", lambda *a: enderecos.append(original(*a)) or enderecos[-1])
    r = c.post("/api/cartao-vencedor.pdf", json={**PEDIDO, "evento": "Festa da escola", "identificador": "k7qm-2xwp"})
    assert r.status_code == 200
    pagina = c.get(f"/V/{enderecos[-1].rsplit('/', 1)[1]}", headers={"Accept-Language": "pt"})
    assert pagina.status_code == 200 and "K7QM-2XWP" in pagina.text and "Identificador da rifa" in pagina.text


def test_um_identificador_mal_escrito_avisa(c, monkeypatch):
    monkeypatch.setenv("VERIFICACAO_CHAVE", CHAVE)
    r = c.post("/api/cartao-vencedor.pdf", json={**PEDIDO, "evento": "Festa", "identificador": "abc"}, headers={"X-Lingua": "pt"})
    assert r.status_code == 422 and "8 caracteres" in r.json()["detail"]


@pytest.mark.parametrize(("campo", "valor", "esperado"), [
    ("premio", "", "prize"),
    ("premio", "x" * 61, "prize"),
    ("numero", "12a", "number"),
    ("numero", "", "number"),
    ("evento", "x" * 41, "event"),
])
def test_erros_de_validacao_saem_traduzidos_como_422(c, campo, valor, esperado):
    r = c.post("/api/cartao-vencedor.pdf", json={**PEDIDO, campo: valor}, headers={"X-Lingua": "en"})
    assert r.status_code == 422 and esperado in r.json()["detail"].lower()


def test_desenho_desconhecido_cai_para_bosque_sem_rebentar(c):
    r = c.post("/api/cartao-vencedor.pdf", json={**PEDIDO, "desenho": "isto-nao-existe"})
    assert r.status_code == 200 and r.content.startswith(b"%PDF")
