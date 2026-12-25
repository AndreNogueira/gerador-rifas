"""A cartela de 100 números na webapp (`web/rotas_cartela.py`, #371): pré-visualização, PDF, limites, avisos traduzidos e privacidade das métricas."""
import io
import json
import re
from pathlib import Path

import pytest

pytest.importorskip("fastapi", reason="a webapp precisa do grupo `web` (uv sync)")
from fastapi.testclient import TestClient
from pypdf import PdfReader

from core import cartela
from web import corpo
from web.app import criar_app
from web.trabalhos import Motor

CHEIA = {"titulo": "Rifa da Turma", "premio": "Cabaz de Natal", "preco": "1,50", "data": "19 de dezembro", "inicio": 1}
PAGINA = Path(__file__).resolve().parents[1] / "src" / "web" / "frontend" / "src" / "Cartela.tsx"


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


def test_previa_png(c):
    for pedido in ({}, CHEIA):
        r = c.post("/api/cartela/previa.png", json=pedido)
        assert r.status_code == 200 and r.content.startswith(b"\x89PNG\r\n\x1a\n") and r.headers["content-type"] == "image/png"
        assert r.headers["x-content-type-options"] == "nosniff" and r.headers["cache-control"] == "no-store"


def test_o_pdf_descarrega_se_numa_folha_com_o_que_se_escreveu(c):
    r = c.post("/api/cartela/pdf", json=CHEIA, headers={"X-Lingua": "pt"})
    assert r.status_code == 200 and r.headers["content-type"] == "application/pdf" and r.headers["cache-control"] == "no-store"
    assert r.headers["content-disposition"] == 'attachment; filename="cartela.pdf"'
    leitor = PdfReader(io.BytesIO(r.content))
    texto = leitor.pages[0].extract_text()
    assert len(leitor.pages) == 1 and all(x in texto for x in ("Rifa da Turma", "Cabaz de Natal", "1,50 €", "19 de dezembro", "100"))


@pytest.mark.parametrize("mudanca, trecho", [({"titulo": "नमस्ते"}, "raffle sheet"), ({"preco": "barato"}, "€"), ({"preco": "9999999,999"}, "€")])
def test_o_que_nao_serve_e_um_aviso_na_lingua_de_quem_pede(c, mudanca, trecho):
    for url in ("/api/cartela/previa.png", "/api/cartela/pdf"):
        r = c.post(url, json={**CHEIA, **mudanca}, headers={"X-Lingua": "en" if "titulo" in mudanca else "pt"})
        assert r.status_code == 422 and r.json()["tipo"] == "aviso" and trecho in r.json()["detail"], r.text


@pytest.mark.parametrize("mudanca", [{"titulo": "x" * 61}, {"premio": "x" * 121}, {"preco": "1" * 21}, {"data": "x" * 61}, {"inicio": 2}, {"inicio": "a"}])
def test_campos_fora_dos_limites_sao_recusados(c, mudanca):
    assert c.post("/api/cartela/pdf", json={**CHEIA, **mudanca}).status_code == 422
    assert c.post("/api/cartela/previa.png", json={**CHEIA, **mudanca}).status_code == 422


def test_o_corpo_tem_o_teto_dos_formularios_pequenos(c):
    assert corpo.teto("/api/cartela/pdf") == corpo.OMISSAO
    assert c.post("/api/cartela/pdf", json={"titulo": "x" * (corpo.OMISSAO + 1)}).status_code == 413


def test_a_metrica_so_leva_o_intervalo(c):
    segredos = {"titulo": "Segredo", "premio": "Oculto", "preco": "7,77", "data": "Escondida"}
    for inicio in cartela.INICIOS:
        assert c.post("/api/cartela/pdf", json={**segredos, "inicio": inicio}, headers={"X-Lingua": "pt"}).status_code == 200
    serv = c.app.state.servico
    serv.metricas.descarregar(tudo=True)
    eventos = serv.metricas._consultar("SELECT a, b, c FROM eventos WHERE tipo='cartela'")
    assert sorted(e[0] for e in eventos) == ["0-99", "1-100"] and not any(x for e in eventos for x in e[1:])
    tudo = json.dumps(serv.metricas._consultar("SELECT * FROM eventos"), ensure_ascii=False).lower()
    assert not any(s in tudo for s in ("segredo", "oculto", "7,77", "escondida"))


@pytest.mark.skipif(not PAGINA.exists(), reason="o código do frontend não está nesta cópia (imagem Docker de testes)")
def test_a_pagina_usa_os_mesmos_limites_que_o_servidor():
    limites = {k: int(v) for k, v in re.findall(r'\{ id: "(\w+)", chave: "\w+", max: (\d+) \}', PAGINA.read_text(encoding="utf-8"))}
    assert limites == {"titulo": cartela.MAX_TITULO, "premio": cartela.MAX_PREMIO, "preco": cartela.MAX_PRECO, "data": cartela.MAX_DATA}
