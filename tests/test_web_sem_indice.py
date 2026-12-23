"""`SEM_INDICE` (issue #294): o staging fica fora dos motores de pesquisa; sem a variavel, o site publico nao muda."""
import re

import pytest

pytest.importorskip("fastapi", reason="a webapp precisa do grupo `web` (uv sync)")
from fastapi.testclient import TestClient
from web import indexnow, seo
from web.app import criar_app

INDEX = ('<!doctype html><html lang="pt"><head>\n    <!--seo:cabecalho-->\n</head>'
         '<body><div id="raiz"><!--seo:corpo--></div></body></html>')
URL = "https://rifas-staging.exemplo.pt"


@pytest.fixture
def cliente(tmp_path, monkeypatch):
    monkeypatch.setenv("PUBLIC_URL", URL)
    monkeypatch.delenv("SEM_INDICE", raising=False)
    dist = tmp_path / "dist"
    (dist / "assets").mkdir(parents=True)
    (dist / "index.html").write_text(INDEX, encoding="utf-8")
    (dist / "assets" / "a.js").write_text("1", encoding="utf-8")
    return TestClient(criar_app(frontend=dist, armazenamento=tmp_path / "dados"))


def _robots(html: str) -> str:
    return re.search(r'<meta name="robots" content="([^"]*)"', html).group(1)


def test_com_a_variavel_todas_as_paginas_e_respostas_sao_noindex(cliente, monkeypatch):
    monkeypatch.setenv("SEM_INDICE", "1")
    for caminho in [*seo.ROTAS, "/en", "/pt-br/sobre", "/nao-existe"]:
        r = cliente.get(caminho)
        assert _robots(r.text) == "noindex,nofollow", caminho
        assert r.headers["x-robots-tag"] == "noindex, nofollow", caminho
    for caminho in ("/assets/a.js", "/robots.txt", "/sitemap.xml", "/llms.txt", "/agents.md", "/health"):
        assert cliente.get(caminho).headers["x-robots-tag"] == "noindex, nofollow", caminho
    robots = cliente.get("/robots.txt").text
    assert "Sitemap:" not in robots
    assert "Allow: /" in robots.splitlines() and "Disallow: /" not in robots.splitlines()      # o robo tem de poder ler o noindex


def test_sem_a_variavel_nada_muda_no_site_publico(cliente, monkeypatch):
    monkeypatch.setenv("CONTACTO_EMAIL", "ola@exemplo.pt")        # sem e-mail o /contacto não se indexa (#354, test_web_paginas)
    for caminho in seo.ROTAS:
        r = cliente.get(caminho)
        assert _robots(r.text) == "index,follow,max-image-preview:large", caminho
        assert "x-robots-tag" not in r.headers, caminho
    assert f"Sitemap: {URL}/sitemap.xml" in cliente.get("/robots.txt").text.splitlines()
    assert "x-robots-tag" not in cliente.get("/assets/a.js").headers


def test_com_a_variavel_o_indexnow_fica_desligado_mesmo_forcado(monkeypatch):
    monkeypatch.setenv("INDEXNOW", "1")
    monkeypatch.delenv("SEM_INDICE", raising=False)
    assert indexnow.ligado(URL)
    monkeypatch.setenv("SEM_INDICE", "1")
    assert not indexnow.ligado(URL)


def test_o_painel_sabe_que_o_site_esta_sem_indice(cliente, monkeypatch):
    monkeypatch.setenv("ADMIN_TOKEN", "palavra-de-teste-comprida")
    assert cliente.post("/api/admin/entrar", json={"token": "palavra-de-teste-comprida"}, headers={"Origin": "http://testserver"}).status_code < 300
    assert cliente.get("/api/admin/estado").json()["sem_indice"] is False
    monkeypatch.setenv("SEM_INDICE", "1")
    assert cliente.get("/api/admin/estado").json()["sem_indice"] is True
