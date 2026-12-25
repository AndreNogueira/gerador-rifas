"""O blog (#198): um artigo por vídeo do canal, texto por língua em `web/blog/textos/`, no sitemap e com o HTML inicial completo.

Para correr só uma língua: `pytest tests/test_web_blog.py -k "[es]"`."""
import html
import json
import re
import unicodedata
from collections import Counter
from pathlib import Path

import pytest

pytest.importorskip("fastapi", reason="a webapp precisa do grupo `web` (uv sync)")
from core import i18n
from fastapi.testclient import TestClient
from web import blog, config, guias, seo
from web.app import criar_app
from web.trabalhos import Motor

URL = "https://rifas.exemplo.pt"
LINGUAS = list(i18n.LINGUAS)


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


def _textos(a):
    return [a["titulo"], a["resumo"], *(t for s in a["seccoes"] for t in (s["titulo"], *s["paragrafos"], *s.get("lista", ())))]


def _marcadores(a):
    """Os marcadores sem o rótulo de `{id:rotulo}` (que se traduz); a chave de `{t:chave}` fica."""
    return Counter(m if m.startswith("{t:") else m.split(":")[0].rstrip("}") + "}" for t in _textos(a) for m in re.findall(r"\{[^{}]*\}", t))


@pytest.mark.parametrize("lg", LINGUAS)
def test_cada_lingua_tem_o_seu_texto(lg):
    assert lg in blog.TEXTOS, f"falta src/web/blog/textos/{lg}.py"
    assert set(blog.TEXTOS[lg]) == set(blog.NOMES)


@pytest.mark.parametrize("lg", LINGUAS)
def test_a_lingua_tem_a_estrutura_e_os_marcadores_do_portugues(lg):
    """Mesmas secções, parágrafos, itens e marcadores (o rótulo de `{id:rotulo}` traduz-se; o id e a `{t:chave}` não)."""
    for nome, a in blog.TEXTOS.get(lg, {}).items():
        pt = blog.TEXTOS["pt"][nome]
        forma = lambda d: [(len(s["paragrafos"]), len(s.get("lista", ()))) for s in d["seccoes"]]  # noqa: E731
        assert forma(a) == forma(pt), nome
        if lg != "pt-br":        # o pt-br deriva-se; só as secções da licença são próprias
            assert _marcadores(a) == _marcadores(pt), (nome, _marcadores(pt) - _marcadores(a), _marcadores(a) - _marcadores(pt))


@pytest.mark.parametrize("lg", LINGUAS)
def test_nada_fica_por_preencher_e_cabe_nos_resultados_de_pesquisa(lg):
    largura = lambda t: sum(2 if unicodedata.east_asian_width(ch) in "WF" else 1 for ch in t)  # noqa: E731
    for nome in blog.NOMES:
        a = blog.artigo(nome, lg)
        assert largura(a["titulo"]) <= 60, (nome, largura(a["titulo"]), a["titulo"])
        assert (50 if lg in ("zh", "ja", "ko") else 100) <= largura(a["resumo"]) <= 158, (nome, largura(a["resumo"]))
        for t in _textos(a):
            resto = blog.ligacoes.MARCADOR.sub(lambda m: "" if m[1] in a["ligacoes"] else m[0], t)
            assert not re.search(r"[{}<>]", resto), (nome, t[:80])
        ligados = {m[1] for t in _textos(a) for m in blog.ligacoes.MARCADOR.finditer(t)}
        assert len(ligados) >= 2, (nome, ligados)


def test_os_botoes_e_os_limites_vem_da_interface_e_da_configuracao(monkeypatch):
    monkeypatch.setenv("MAX_NUMEROS", "12345")
    texto = " ".join(_textos(blog.artigo("milhares", "en")))
    assert "12 345" in texto and i18n.traduzir("web_exportar_csv", "en") in texto and "{" not in blog.ligacoes.MARCADOR.sub("", texto)


@pytest.mark.parametrize("lg", ["pt", "en"])
def test_os_artigos_sao_longos(lg):
    for nome in blog.NOMES:
        palavras = len(" ".join(_textos(blog.artigo(nome, lg))).split())
        assert 700 <= palavras <= 1100, (nome, palavras)


def test_o_que_os_artigos_afirmam_e_o_que_o_codigo_faz():
    from core import galeria

    assert config.max_numeros() == 30_000 and config.max_numeros_qr() == 10_000 and config.validade_min() == 30
    assert [t.por_folha for t in galeria.TAMANHOS] == [5, 8, 10] and (galeria.MIN_PREMIOS, galeria.MAX_PREMIOS) == (3, 10)
    for lg in ("pt", "pt-br", "en"):
        tudo = " ".join(t for n in blog.NOMES for t in _textos(blog.artigo(n, lg))).lower()
        for proibido in ("prefeitura", "lotaria", "lottery", "semente", "template" if lg != "en" else "rigged", "grátis para sempre", "free forever"):
            assert proibido not in tudo, (lg, proibido)
    br = " ".join(t for n in ("passos", "sorteio") for t in _textos(blog.artigo(n, "pt-br")))
    assert "Ministério da Fazenda" in br and "câmara" not in br and "Portugal" not in br


def test_a_lingua_sem_texto_mostra_o_portugues_sem_rebentar():
    assert blog.artigo("passos", "xx") == blog.artigo("passos", "pt")
    assert blog.lista("xx") == blog.lista("pt")


def test_a_api_entrega_a_lista_e_um_artigo_de_cada_vez(c):
    r = c.get("/api/blog", headers={"X-Lingua": "en"})
    assert r.status_code == 200 and r.headers["vary"].startswith("X-Lingua")
    itens = r.json()["artigos"]
    assert [i["nome"] for i in itens] == list(blog.NOMES)
    assert set(itens[0]) == {"nome", "caminho", "titulo", "resumo"}            # o índice não leva o corpo de nenhum
    d = c.get("/api/blog/passos", headers={"X-Lingua": "en"}).json()
    assert set(d) == {"titulo", "resumo", "seccoes", "video_id", "ligacoes", "guias"} and d["video_id"] == "-XBMkrewmy4"
    assert d["ligacoes"]["criar"]["caminho"] == "/criar"
    assert d["guias"][0] == {"caminho": guias.CAMINHOS["numerar"], "titulo": guias.guia("numerar", "en")["titulo"]}
    assert c.get("/api/blog/em-breve").status_code == 404 and c.get("/api/blog/..%2Fadmin").status_code == 404


@pytest.mark.parametrize("lg", ["pt", "pt-br", "en"])
def test_o_html_inicial_leva_o_texto_todo_as_ligacoes_e_os_dados_estruturados(c, lg):
    prefixo = "" if lg == "pt" else f"/{lg}"
    indice = c.get(f"{prefixo}/blog").text
    for nome, a in blog.ARTIGOS.items():
        assert f'href="{prefixo}{a.caminho}"' in indice
        h = c.get(f"{prefixo}{a.caminho}").text
        corpo = h.split('<div class="seo-estatico">')[1]
        dados = blog.artigo(nome, lg)
        assert len(re.findall(r"<h1>", corpo)) == 1 and "{" not in corpo
        for s in dados["seccoes"]:
            assert html.escape(s["titulo"]) in corpo
        for destino in dados["ligacoes"].values():
            assert f'href="{seo.caminho_na_lingua(destino["caminho"], lg)}"' in corpo, (nome, destino)
        for guia in a.guias:
            assert f'href="{prefixo}{guias.CAMINHOS[guia]}"' in corpo
        assert "youtube-nocookie" not in corpo and "index,follow" in h
        blocos = [json.loads(x) for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h)]
        nos = {n["@type"]: n for b in blocos for n in b.get("@graph", [b])}
        video, artigo = nos["VideoObject"], nos["BlogPosting"]
        assert (video["uploadDate"], video["duration"], video["name"]) == (a.data, a.duracao, a.video_titulo)
        assert video["thumbnailUrl"].endswith(f"/blog/{nome}.webp") and artigo["video"] == {"@id": video["@id"]} and artigo["headline"] == dados["titulo"]
        assert nos["BreadcrumbList"]["itemListElement"][1]["item"] == f"{URL}{prefixo}/blog"


def test_o_blog_esta_no_sitemap_e_no_llms_e_o_exemplo_antigo_redireciona(c):
    mapa = c.get("/sitemap.xml").text
    for caminho in (blog.CAMINHO_INDICE, *blog.CAMINHOS.values()):
        assert f"<loc>{URL}{caminho}</loc>" in mapa and caminho in seo.ROTAS and caminho not in seo.SEM_INDICE
    assert f"{URL}/blog" in c.get("/llms.txt").text and "Allow: /api/blog\n" in c.get("/robots.txt").text
    assert "blog-em-breve" not in mapa
    for pedido, destino in (("/blog-em-breve", "/blog"), ("/en/blog-em-breve", "/en/blog")):
        r = c.get(pedido, follow_redirects=False)
        assert r.status_code == 301 and r.headers["location"] == destino


@pytest.mark.parametrize("lg", [x for x in LINGUAS if x not in ("pt", "pt-br") and x in blog.TEXTOS])
def test_o_texto_traduzido_nao_e_o_portugues(lg):
    for nome in blog.NOMES:
        assert blog.artigo(nome, lg)["titulo"] != blog.artigo(nome, "pt")["titulo"]


def test_a_miniatura_de_cada_video_e_do_proprio_site():
    pasta = Path(__file__).resolve().parents[1] / "src/web/frontend/public/blog"
    assert {p.stem for p in pasta.glob("*.webp")} == set(blog.NOMES)


@pytest.mark.parametrize("lg", [x for x in LINGUAS if x in blog.TEXTOS])
def test_os_nomes_dos_botoes_levam_as_aspas_uma_so_vez(lg):
    """As aspas vêm de `blog._botao`: escritas também no texto, saíam a dobrar."""
    for nome in blog.NOMES:
        for t in _textos(blog.TEXTOS[lg][nome]):
            assert not re.search(r"[«„“”‚‘「]\s?\{t:|\{t:\w+\}\s?[»”“’」]", t), (nome, t[:80])
