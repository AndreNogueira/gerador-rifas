"""Folhas de organização na webapp (`web/rotas_organizacao.py`, #515): PDF, PNG, limites e, sobretudo, que o que se escreve (pode ter nomes) não fica em
lado nenhum (registos, livro de erros, métricas, disco, mensagens de erro)."""
import io
import json
import logging

import pytest

pytest.importorskip("fastapi", reason="a webapp precisa do grupo `web` (uv sync)")
from fastapi.testclient import TestClient
from pypdf import PdfReader

from core import organizacao
from web import corpo, observabilidade
from web.app import criar_app
from web.trabalhos import Motor

PEDIDO = {"tipo": "tarefas", "linhas": [["Montar o palco", "Zulmira Quintanilha", "Sexta"]], "evento": "Quermesse Secreta", "data": "3 de maio"}
SEGREDOS = ("zulmira", "quintanilha", "quermesse secreta", "montar o palco")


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


@pytest.mark.parametrize("tipo, ficheiro", [("presencas", "presencas.pdf"), ("tarefas", "tarefas.pdf"), ("leva", "quem-leva-o-que.pdf")])
def test_pdf_e_previa(c, tipo, ficheiro):
    r = c.post("/api/organizacao/pdf", json={**PEDIDO, "tipo": tipo}, headers={"X-Lingua": "pt"})
    assert r.status_code == 200 and r.headers["content-type"] == "application/pdf" and r.headers["cache-control"] == "no-store"
    assert r.headers["content-disposition"] == f'attachment; filename="{ficheiro}"'
    assert "Zulmira Quintanilha" in PdfReader(io.BytesIO(r.content)).pages[0].extract_text()
    p = c.post("/api/organizacao/previa.png", json={**PEDIDO, "tipo": tipo})
    assert p.status_code == 200 and p.content.startswith(b"\x89PNG\r\n\x1a\n") and p.headers["cache-control"] == "no-store"


def test_em_branco_sem_escrever_nada(c):
    r = c.post("/api/organizacao/pdf", json={"em_branco": True})
    assert r.status_code == 200 and len(PdfReader(io.BytesIO(r.content)).pages) == 1


def test_letras_que_faltam_dizem_so_o_numero_da_linha(c):
    for url in ("/api/organizacao/previa.png", "/api/organizacao/pdf"):
        r = c.post(url, json={"linhas": [["a", "", ""], ["Zulmira नमस्ते", "", ""]]}, headers={"X-Lingua": "pt"})
        assert r.status_code == 422 and r.json()["tipo"] == "aviso" and "Linhas: 2." in r.json()["detail"], r.text
        assert "zulmira" not in r.text.lower() and "नमस्ते" not in r.text


@pytest.mark.parametrize("mudanca", [{"tipo": "outra"}, {"linhas": [["x" * 61, "", ""]]}, {"linhas": [["", "", ""]] * 101}, {"linhas": [["a", "b"]]},
                                     {"evento": "x" * 61}, {"data": "x" * 61}])
def test_campos_fora_dos_limites_sao_recusados_sem_repetir_o_que_se_enviou(c, mudanca):
    r = c.post("/api/organizacao/pdf", json={**PEDIDO, **mudanca})
    assert r.status_code == 422 and "xxxxx" not in r.text and "zulmira" not in r.text.lower()


def test_o_corpo_tem_o_teto_dos_formularios_pequenos(c):
    assert corpo.teto("/api/organizacao/pdf") == corpo.OMISSAO
    assert c.post("/api/organizacao/pdf", json={"evento": "x" * (corpo.OMISSAO + 1)}).status_code == 413


def test_o_que_se_escreve_nao_fica_em_registos_metricas_erros_nem_em_disco(c, tmp_path, monkeypatch):
    fluxo = io.StringIO()
    h = logging.StreamHandler(fluxo)
    observabilidade.configurar(True)
    logging.getLogger("rifas").addHandler(h)
    try:
        for tipo in organizacao.TIPOS:
            assert c.post("/api/organizacao/previa.png", json={**PEDIDO, "tipo": tipo}).status_code == 200
            assert c.post("/api/organizacao/pdf", json={**PEDIDO, "tipo": tipo}).status_code == 200

        def rebenta(*_a, **_k):                        # uma falha inesperada com o nome na mensagem: nem assim passa para fora
            raise RuntimeError("Zulmira Quintanilha")
        monkeypatch.setattr(organizacao, "criar_pdf", rebenta)
        r = c.post("/api/organizacao/pdf", json=PEDIDO)
        assert r.status_code == 500 and "zulmira" not in r.text.lower()
    finally:
        logging.getLogger("rifas").removeHandler(h)
    serv = c.app.state.servico
    serv.metricas.descarregar(tudo=True)
    eventos = serv.metricas._consultar("SELECT a, b, c FROM eventos WHERE tipo='organizacao'")
    assert sorted(e[0] for e in eventos) == ["leva", "presencas", "tarefas"] and {e[1] for e in eventos} == {"preenchida"}
    registos = fluxo.getvalue() + json.dumps(serv.metricas._consultar("SELECT * FROM eventos"), ensure_ascii=False) + json.dumps(serv.obs.livro(), ensure_ascii=False)
    assert "RuntimeError" in registos and not any(s in registos.lower() for s in SEGREDOS)
    for f in tmp_path.rglob("*"):
        if f.is_file():
            assert not any(s.encode() in f.read_bytes().lower() for s in SEGREDOS), f.name
