"""A assinatura opcional no bilhete na webapp (docs/CRESCIMENTO.md): desligada por omissao, mostra o endereco publico
(sem o esquema `https://`) no rodape de cada rifa quando o utilizador liga a caixa."""
import io
import urllib.parse
from pathlib import Path

import pytest
from pypdf import PdfReader

pytest.importorskip("fastapi", reason="a webapp precisa do grupo `web` (uv sync)")
from fastapi.testclient import TestClient
from web.app import criar_app
from web.trabalhos import Motor

FX = Path(__file__).resolve().parent / "fixtures"
CAMPOS = dict(nome="Rifa de Natal", inicio="1", fim="5", digitos="4", modo="unico", max_ficheiro="300", papel="A4", margem="5", porfolha="")


@pytest.fixture(scope="module")
def motor():
    m = Motor(tempo_maximo_s=60)
    yield m
    m.parar()


@pytest.fixture(autouse=True)
def _ambiente(monkeypatch):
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


def _conteudo_previa(c, s) -> bytes:
    pagina = PdfReader(io.BytesIO(c.get(f"/api/sessoes/{s}/previa.pdf").content)).pages[0]
    return pagina.get_contents().get_data()


def test_desligada_por_omissao(c):
    s = _sessao(c)
    assert c.post(f"/api/sessoes/{s}/previa", json=CAMPOS).status_code == 200
    assert b"rifas.exemplo.pt" not in _conteudo_previa(c, s)


def test_ligada_mostra_o_endereco_sem_o_esquema(c):
    s = _sessao(c)
    campos = {**CAMPOS, "assinatura": "1"}
    assert c.post(f"/api/sessoes/{s}/previa", json=campos).status_code == 200
    conteudo = _conteudo_previa(c, s)
    assert b"(rifas.exemplo.pt) Tj" in conteudo and b"https://" not in conteudo
