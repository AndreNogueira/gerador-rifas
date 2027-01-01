"""Cartões de bingo na webapp (`web/rotas_bingo.py`, #513): PNG, PDF, limites e avisos; as palavras e o nome da festa não ficam em lado nenhum."""
import io
import json
import logging
import re
from pathlib import Path

import pytest

pytest.importorskip("fastapi", reason="a webapp precisa do grupo `web` (uv sync)")
from fastapi.testclient import TestClient
from pypdf import PdfReader

from core import bingo
from web import corpo, observabilidade
from web.app import criar_app
from web.trabalhos import Motor

PAGINA = Path(__file__).resolve().parents[1] / "src" / "web" / "frontend" / "src" / "bingo.ts"
PALAVRAS = "\n".join(["Zulmira", *(f"Palavra {i}" for i in range(30))])
PEDIDO = {"tipo": "palavras", "palavras": PALAVRAS, "tamanho": 4, "quantos": 20, "por_folha": 4, "evento": "Quermesse Secreta",
          "codigo": bingo.novo_codigo("palavras", 4, bingo.ler_palavras(PALAVRAS))}


@pytest.fixture(scope="module")
def motor():
    m = Motor(tempo_maximo_s=60)
    yield m
    m.parar()


@pytest.fixture
def c(tmp_path, motor, monkeypatch):
    for nome in ("RENDER_EXTERNAL_URL", "DATABASE_URL", "LOG_PEDIDOS", "RIFAS_METRICAS"):
        monkeypatch.delenv(nome, raising=False)
    dist = tmp_path / "dist"
    dist.mkdir()
    (dist / "index.html").write_text('<html><head><!--seo:cabecalho--></head><body><div id="raiz"><!--seo:corpo--></div></body></html>', encoding="utf-8")
    with TestClient(criar_app(frontend=dist, armazenamento=tmp_path / "dados", motor=motor), raise_server_exceptions=False) as cliente:
        yield cliente


def test_o_pdf_e_a_previa(c):
    r = c.post("/api/bingo/pdf", json=PEDIDO, headers={"X-Lingua": "pt"})
    assert r.status_code == 200 and r.headers["content-type"] == "application/pdf" and r.headers["cache-control"] == "no-store"
    assert r.headers["content-disposition"] == 'attachment; filename="bingo.pdf"'
    paginas = PdfReader(io.BytesIO(r.content)).pages
    assert len(paginas) == 5 and "Cartão n.º 20" in paginas[-1].extract_text()
    for tipo in ("75", "90"):
        r = c.post("/api/bingo/previa.png", json={"tipo": tipo, "codigo": bingo.novo_codigo(tipo, 5, [])})
        assert r.status_code == 200 and r.content.startswith(b"\x89PNG\r\n\x1a\n")


@pytest.mark.parametrize("mudanca, trecho", [
    ({"codigo": "ABCD-EFGH"}, "Este código não corresponde"),
    ({"palavras": "Zulmira\nRui"}, "Cartões possíveis: 0"),
    ({"evento": "Zulmira नमस्ते"}, "Um dos textos"),
])
def test_o_que_nao_serve_avisa_sem_repetir_o_que_se_escreveu(c, mudanca, trecho):
    for url in ("/api/bingo/previa.png", "/api/bingo/pdf"):
        r = c.post(url, json={**PEDIDO, **mudanca}, headers={"X-Lingua": "pt"})
        assert r.status_code == 422 and r.json()["tipo"] == "aviso" and trecho in r.json()["detail"], r.text
        assert "zulmira" not in r.text.lower()


@pytest.mark.parametrize("mudanca", [{"tipo": "outro"}, {"quantos": 601}, {"quantos": 0}, {"por_folha": 3}, {"tamanho": 6}, {"palavras": "x" * 6001}, {"evento": "x" * 61}, {"codigo": "x" * 21}])
def test_campos_fora_dos_limites_sao_recusados(c, mudanca):
    r = c.post("/api/bingo/pdf", json={**PEDIDO, **mudanca})
    assert r.status_code == 422 and "xxxxx" not in r.text


def test_nada_do_que_se_escreve_fica_guardado(c, tmp_path):
    assert corpo.teto("/api/bingo/pdf") == corpo.OMISSAO
    fluxo = io.StringIO()
    h = logging.StreamHandler(fluxo)
    observabilidade.configurar(True)
    logging.getLogger("rifas").addHandler(h)
    try:
        assert c.post("/api/bingo/previa.png", json=PEDIDO).status_code == 200
        assert c.post("/api/bingo/pdf", json=PEDIDO).status_code == 200
    finally:
        logging.getLogger("rifas").removeHandler(h)
    serv = c.app.state.servico
    serv.metricas.descarregar(tudo=True)
    assert [tuple(e) for e in serv.metricas._consultar("SELECT a, b FROM eventos WHERE tipo='bingo'")] == [("palavras", "1-30")]
    registos = fluxo.getvalue() + json.dumps(serv.metricas._consultar("SELECT * FROM eventos"), ensure_ascii=False) + json.dumps(serv.obs.livro(), ensure_ascii=False)
    segredos = ("zulmira", "quermesse secreta", PEDIDO["codigo"].lower())
    assert not any(s in registos.lower() for s in segredos)
    for f in tmp_path.rglob("*"):
        if f.is_file():
            assert not any(s.encode() in f.read_bytes().lower() for s in segredos), f.name


@pytest.mark.skipif(not PAGINA.exists(), reason="o código do frontend não está nesta cópia (imagem Docker de testes)")
def test_a_pagina_usa_os_mesmos_limites_que_o_servidor():
    limites = dict(re.findall(r"export const (MAX_\w+) = (\d+);", PAGINA.read_text(encoding="utf-8")))
    assert {k: int(v) for k, v in limites.items()} == {k: getattr(bingo, k) for k in ("MAX_CARTOES", "MAX_PALAVRAS", "MAX_LISTA", "MAX_EVENTO")}
