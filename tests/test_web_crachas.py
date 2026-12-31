"""Crachás, certificados e marcadores na webapp (`web/rotas_crachas.py`, #514): PNG, PDF, limites, avisos com o número da linha e, sobretudo, que os
nomes não ficam em lado nenhum (registos, livro de erros, métricas, disco, mensagens de erro)."""
import io
import json
import logging
import re
from pathlib import Path

import pytest

pytest.importorskip("fastapi", reason="a webapp precisa do grupo `web` (uv sync)")
from fastapi.testclient import TestClient
from pypdf import PdfReader

from core import crachas
from web import corpo, observabilidade
from web.app import criar_app
from web.trabalhos import Motor

PAGINA = Path(__file__).resolve().parents[1] / "src" / "web" / "frontend" / "src" / "Crachas.tsx"
PEDIDO = {"tipo": "cracha", "nomes": "Zulmira Quintanilha\nBartolomeu Vasconcelos", "evento": "Quermesse Secreta", "texto": "Voluntário"}
SEGREDOS = ("zulmira", "quintanilha", "bartolomeu", "vasconcelos", "quermesse secreta", "voluntário")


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


@pytest.mark.parametrize("tipo, ficheiro, paginas", [("cracha", "crachas.pdf", 20), ("certificado", "certificados.pdf", 200), ("mesa", "marcadores.pdf", 34)])
def test_200_nomes_saem_num_so_pdf(c, tipo, ficheiro, paginas):
    nomes = "\n".join(f"Pessoa Número {i}" for i in range(1, 201))
    r = c.post("/api/crachas/pdf", json={**PEDIDO, "tipo": tipo, "nomes": nomes}, headers={"X-Lingua": "pt"})
    assert r.status_code == 200 and r.headers["content-type"] == "application/pdf" and r.headers["cache-control"] == "no-store"
    assert r.headers["content-disposition"] == f'attachment; filename="{ficheiro}"'
    leitor = PdfReader(io.BytesIO(r.content))
    assert len(leitor.pages) == paginas and "Pessoa Número 200" in leitor.pages[-1].extract_text()


def test_previa_png(c):
    for tipo in crachas.TIPOS:
        r = c.post("/api/crachas/previa.png", json={**PEDIDO, "tipo": tipo})
        assert r.status_code == 200 and r.content.startswith(b"\x89PNG\r\n\x1a\n") and r.headers["cache-control"] == "no-store"


@pytest.mark.parametrize("mudanca, trecho", [
    ({"nomes": "Ana\n\nनमस्ते Zulmira\nRui\nשלום"}, "Linhas da lista: 3, 5."),
    ({"nomes": "Ana\n" + "Zulmira " * 10}, "Linhas da lista: 2."),
    ({"nomes": "  \n \n"}, "pelo menos um nome"),
    ({"nomes": "Zulmira\n" * 301}, "no máximo 300"),
    ({"evento": "Zulmira नमस्ते"}, "Um dos textos"),
])
def test_o_que_nao_serve_diz_so_o_numero_da_linha(c, mudanca, trecho):
    for url in ("/api/crachas/previa.png", "/api/crachas/pdf"):
        r = c.post(url, json={**PEDIDO, **mudanca}, headers={"X-Lingua": "pt"})
        assert r.status_code == 422 and r.json()["tipo"] == "aviso" and trecho in r.json()["detail"], r.text
        assert "zulmira" not in r.text.lower() and "नमस्ते" not in r.text


@pytest.mark.parametrize("mudanca", [{"tipo": "outro"}, {"nomes": "x" * 20_001}, {"evento": "x" * 61}, {"texto": "x" * 41}, {"frase": "x" * 201}, {"data": "x" * 61}])
def test_campos_fora_dos_limites_sao_recusados_sem_repetir_o_que_se_enviou(c, mudanca):
    r = c.post("/api/crachas/pdf", json={**PEDIDO, **mudanca})
    assert r.status_code == 422 and "xxxxx" not in r.text and "zulmira" not in r.text.lower()


def test_o_corpo_tem_o_teto_dos_formularios_pequenos(c):
    assert corpo.teto("/api/crachas/pdf") == corpo.OMISSAO
    assert c.post("/api/crachas/pdf", json={"nomes": "x" * (corpo.OMISSAO + 1)}).status_code == 413


def test_os_nomes_nao_ficam_em_registos_metricas_erros_nem_em_disco(c, tmp_path, monkeypatch):
    fluxo = io.StringIO()
    h = logging.StreamHandler(fluxo)
    observabilidade.configurar(True)
    logging.getLogger("rifas").addHandler(h)
    try:
        for tipo in crachas.TIPOS:
            assert c.post("/api/crachas/previa.png", json={**PEDIDO, "tipo": tipo}).status_code == 200
            assert c.post("/api/crachas/pdf", json={**PEDIDO, "tipo": tipo}).status_code == 200

        def rebenta(*_a, **_k):                        # uma falha inesperada com o nome na mensagem: nem assim passa para fora
            raise RuntimeError("Zulmira Quintanilha")
        monkeypatch.setattr(crachas, "criar_pdf", rebenta)
        r = c.post("/api/crachas/pdf", json=PEDIDO)
        assert r.status_code == 500 and "zulmira" not in r.text.lower()
    finally:
        logging.getLogger("rifas").removeHandler(h)
    serv = c.app.state.servico
    serv.metricas.descarregar(tudo=True)
    eventos = serv.metricas._consultar("SELECT a, b, c FROM eventos WHERE tipo='crachas'")
    assert sorted(e[0] for e in eventos) == ["certificado", "cracha", "mesa"] and {e[1] for e in eventos} == {"1-10"}
    registos = fluxo.getvalue() + json.dumps(serv.metricas._consultar("SELECT * FROM eventos"), ensure_ascii=False) + json.dumps(serv.obs.livro(), ensure_ascii=False)
    assert "RuntimeError" in registos and not any(s in registos.lower() for s in SEGREDOS)
    for f in tmp_path.rglob("*"):
        if f.is_file():
            assert not any(s.encode() in f.read_bytes().lower() for s in SEGREDOS), f.name


@pytest.mark.skipif(not PAGINA.exists(), reason="o código do frontend não está nesta cópia (imagem Docker de testes)")
def test_a_pagina_usa_os_mesmos_limites_que_o_servidor():
    fonte = PAGINA.read_text(encoding="utf-8")
    limites = {k: int(v) for k, v in re.findall(r'\{ id: "(\w+)", chave: "\w+", max: (\d+)', fonte)}
    assert limites == {"evento": crachas.MAX_EVENTO, "texto": crachas.MAX_TEXTO, "frase": crachas.MAX_FRASE, "data": crachas.MAX_DATA}
    assert {k: int(v) for k, v in re.findall(r'\{ id: "(\w+)", porPagina: (\d+)', fonte)} == crachas.POR_PAGINA
    assert f"maxLength={{{crachas.MAX_LISTA}}}" in fonte.replace("_", "")
