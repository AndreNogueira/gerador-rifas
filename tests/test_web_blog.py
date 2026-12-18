"""O blog (B9): infraestrutura por agora (índice, artigo de exemplo, API), as 23 línguas, e fora do sitemap/Google (`noindex`)."""
import html
import re

import pytest

pytest.importorskip("fastapi", reason="a webapp precisa do grupo `web` (uv sync)")
from core import i18n
from fastapi.testclient import TestClient
from web import blog, seo
from web.app import criar_app
from web.trabalhos import Motor

URL = "https://rifas.exemplo.pt"
LINGUAS = [*list(i18n.LINGUAS), "pt-br"]


@pytest.fixture(scope="module")
def motor():
    m = Motor(tempo_maximo_s=60)
    yield m
    m.parar()


@pytest.fixture
def c(tmp_path, motor, monkeypatch):
    monkeypatch.setenv("PUBLIC_URL", URL)
    dist = tmp_path / "dist"
    dist.mkdir()
    (dist / "index.html").write_text('<html lang="pt"><head><!--seo:cabecalho--></head><body><div id="raiz"><!--seo:corpo--></div></body></html>', encoding="utf-8")
    with TestClient(criar_app(frontend=dist, armazenamento=tmp_path / "dados", motor=motor)) as cliente:
        yield cliente


@pytest.mark.parametrize("nome", blog.NOMES)
def test_cada_artigo_tem_as_23_linguas(nome):
    assert set(blog.ARTIGOS[nome]) == {"video_id", *LINGUAS}


@pytest.mark.parametrize("nome", blog.NOMES)
@pytest.mark.parametrize("lg", LINGUAS)
def test_estrutura_igual_em_todas_as_linguas(nome, lg):
    a = blog.artigo(nome, lg)
    assert 8 <= len(a["titulo"]) <= 80 and len(a["resumo"]) > 20 and len(a["corpo"]) >= 1
    for p in a["corpo"]:
        assert len(p) > 40
    for texto in [a["titulo"], a["resumo"], *a["corpo"]]:
        assert "{" not in texto and "}" not in texto and "<" not in texto, (lg, texto[:40])


def test_o_artigo_de_exemplo_nao_tem_video_id_nenhum_url_inventado():
    # CLAUDE.md §4: os URLs dos videos vem do dono, nunca se inventam. O exemplo fica sem video ate um artigo a serio o substituir.
    assert blog.ARTIGOS["em-breve"]["video_id"] == ""


def test_as_linguas_nao_traduzidas_caem_no_portugues():
    assert blog.artigo("em-breve", "xx") == blog.artigo("em-breve", "pt")


def test_a_api_entrega_a_lista_e_o_artigo_na_lingua_do_pedido(c):
    r = c.get("/api/blog", headers={"X-Lingua": "en"})
    assert r.status_code == 200 and r.headers["vary"].startswith("X-Lingua")
    itens = r.json()["artigos"]
    assert len(itens) == len(blog.NOMES)
    item = next(i for i in itens if i["nome"] == "em-breve")
    assert item["caminho"] == blog.CAMINHOS["em-breve"] == "/blog-em-breve"
    assert item["titulo"] == blog.artigo("em-breve", "en")["titulo"]

    r2 = c.get("/api/blog/em-breve", headers={"X-Lingua": "ja"})
    assert r2.status_code == 200
    d = r2.json()
    assert d["titulo"] == blog.artigo("em-breve", "ja")["titulo"] and d["video_id"] == ""
    assert set(d) == {"titulo", "resumo", "corpo", "video_id"}

    assert c.get("/api/blog/nao-existe").status_code == 404
    assert c.get("/api/blog/..%2Fadmin").status_code == 404


def test_o_html_estatico_leva_o_indice_e_o_artigo_em_cada_lingua(c):
    for lg in LINGUAS:
        url_indice = blog.CAMINHO_INDICE if lg == "pt" else f"/{lg}{blog.CAMINHO_INDICE}"
        h = c.get(url_indice).text
        assert len(re.findall(r"<h1>", h.split('<div class="seo-estatico">')[1])) == 1
        titulo = i18n.traduzir("web_menu_blog", lg).rstrip("…")
        assert html.escape(titulo) in h and f"<title>{html.escape(titulo)}" in h

        url_artigo = blog.CAMINHOS["em-breve"] if lg == "pt" else f"/{lg}{blog.CAMINHOS['em-breve']}"
        a = blog.artigo("em-breve", lg)
        h2 = c.get(url_artigo).text
        corpo = h2.split('<div class="seo-estatico">')[1]
        assert len(re.findall(r"<h1>", corpo)) == 1
        assert html.escape(a["titulo"]) in corpo and f"<title>{html.escape(a['titulo'])}" in h2
        # sem video_id, a pagina liga ao canal verdadeiro, nunca a um embed inventado
        assert "youtube.com/@RaffleTicketMaker" in corpo and "youtube-nocookie" not in corpo


def test_as_paginas_do_blog_ficam_fora_do_sitemap_e_do_google(c):
    for caminho in (blog.CAMINHO_INDICE, blog.CAMINHOS["em-breve"]):
        r = c.get(caminho)
        assert r.status_code == 200 and "noindex" in r.text
        assert caminho not in c.get("/sitemap.xml").text
        assert c.get(f"/en{caminho}").status_code == 200
    assert blog.CAMINHO_INDICE in seo.SEM_INDICE and blog.CAMINHOS["em-breve"] in seo.SEM_INDICE
    assert blog.CAMINHO_INDICE not in seo.ROTAS and blog.CAMINHOS["em-breve"] not in seo.ROTAS
