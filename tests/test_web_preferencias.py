"""B6: as preferencias (lingua, tema, modo) em cookies. O servidor so usa o da lingua, e so em `/`: a lingua de cada pagina continua a ser a
do URL (SEO), um robo sem cookies ve sempre `/` em portugues, e a Politica de privacidade descreve os cookies nas linguas todas."""
import pytest

pytest.importorskip("fastapi", reason="a webapp precisa do grupo `web` (uv sync)")
from core import i18n
from fastapi.testclient import TestClient
from web import legal_preferencias, textos_legais
from web.app import criar_app
from web.preferencias import COOKIE_LINGUA
from web.trabalhos import Motor


@pytest.fixture(scope="module")
def motor():
    m = Motor(tempo_maximo_s=60)
    yield m
    m.parar()


@pytest.fixture
def c(tmp_path, motor):
    dist = tmp_path / "dist"
    dist.mkdir()
    (dist / "index.html").write_text('<html lang="pt"><head><!--seo:cabecalho--></head><body><div id="raiz"><!--seo:corpo--></div></body></html>', encoding="utf-8")
    with TestClient(criar_app(frontend=dist, armazenamento=tmp_path / "dados", motor=motor), follow_redirects=False) as cliente:
        yield cliente


def _pedir(c, caminho, lingua=None):
    c.cookies.clear()
    if lingua is not None:
        c.cookies.set(COOKIE_LINGUA, lingua)
    return c.get(caminho)


@pytest.mark.parametrize("lg", [x for x in i18n.LINGUAS if x != "pt"])
def test_a_raiz_com_o_cookie_de_outra_lingua_vai_para_ela_sem_ficar_em_cache(c, lg):
    r = _pedir(c, "/", lg)
    assert r.status_code == 302 and r.headers["location"] == f"/{lg}"
    assert r.headers["cache-control"] == "no-store" and "Cookie" in r.headers["vary"]


def test_sem_cookie_ou_com_portugues_a_raiz_fica_em_portugues_e_diz_que_depende_do_cookie(c):
    for lingua in (None, "pt"):
        r = _pedir(c, "/", lingua)
        assert r.status_code == 200 and r.headers["content-language"] == "pt", lingua
        assert "Cookie" in r.headers["vary"]


@pytest.mark.parametrize("valor", ["xx", "EN", "en/../admin", "//mal.exemplo", "pt-prefixado", ""])
def test_um_cookie_desconhecido_ou_malicioso_e_ignorado(c, valor):
    r = _pedir(c, "/", valor)
    assert r.status_code == 200


def test_o_cookie_nunca_muda_um_url_com_prefixo_nem_outra_pagina_portuguesa(c):
    assert _pedir(c, "/ja", "en").status_code == 200                       # o URL manda: /ja e japones mesmo com cookie ingles
    assert _pedir(c, "/ja", "en").headers["content-language"] == "ja"
    r = _pedir(c, "/tutorial", "en")                                         # so a raiz: as outras paginas sem prefixo sao sempre portuguesas
    assert r.status_code == 200 and r.headers["content-language"] == "pt"
    assert "Cookie" not in r.headers.get("vary", "")


def test_a_raiz_com_parametros_nunca_se_redireciona_pelo_cookie(c):
    r = _pedir(c, "/?utm_source=jornal", "en")
    assert r.status_code == 200


def test_a_app_instalada_abre_no_gerador_na_lingua_escolhida(c):
    """`/criar?app=1` e o `start_url` do manifesto: um so para todas as linguas (issue #334)."""
    r = c.get("/criar?app=1", headers={"Cookie": f"{COOKIE_LINGUA}=en"}, follow_redirects=False)
    assert r.status_code == 302 and r.headers["location"] == "/en/criar" and r.headers["cache-control"] == "no-store"
    r = c.get("/criar?app=1", follow_redirects=False)
    assert r.status_code == 200 and "Cookie" in r.headers["vary"]
    for outro in ("/criar", "/criar?app=1&de=1", "/tutorial?app=1"):              # so esse endereco exato: os outros sao sempre portugueses
        assert c.get(outro, headers={"Cookie": f"{COOKIE_LINGUA}=en"}, follow_redirects=False).status_code == 200, outro


def test_um_robo_sem_cookies_ve_sempre_a_raiz_em_portugues(c):
    c.cookies.clear()
    r = c.get("/", headers={"User-Agent": "Googlebot/2.1", "Accept-Language": "en"})
    assert r.status_code == 200 and r.headers["content-language"] == "pt"


# ------------------------------------------------------------------ privacidade
@pytest.mark.parametrize("lg", list(i18n.LINGUAS))
def test_a_privacidade_descreve_os_cookies_das_preferencias_em_todas_as_linguas(lg):
    d = legal_preferencias.TEXTOS[lg]
    browser = textos_legais.pagina("privacidade", lg)["seccoes"][2]["paragrafos"]
    assert browser[0] == d["cookies"] and browser[1].startswith(d["browser"])
    for nome in ("rifas_lingua", "rifas_visual", "rifas_tema", "rifas_aviso"):
        assert nome in d["cookies"], (lg, nome)
    assert "{" not in d["cookies"] and "}" not in d["cookies"]


def test_cada_lingua_tem_o_seu_texto_dos_cookies_e_so_essas():
    assert set(legal_preferencias.TEXTOS) == set(i18n.LINGUAS)
