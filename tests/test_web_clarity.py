"""Microsoft Clarity: desligado fora do Render (nunca em testes/local), e no Render o script no <head> das páginas públicas (nunca no painel, no 404
nem na página de verificação de bilhetes); a Política de privacidade diz a verdade nas línguas todas."""
import pytest

pytest.importorskip("fastapi", reason="a webapp precisa do grupo `web` (uv sync)")
from core import i18n
from fastapi.testclient import TestClient
from web import config, legal_clarity, textos_legais
from web.app import criar_app
from web.trabalhos import Motor

CLARITY = "clarity.ms"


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
    with TestClient(criar_app(frontend=dist, armazenamento=tmp_path / "dados", motor=motor)) as cliente:
        yield cliente


def test_sem_render_nunca_ha_clarity(c, monkeypatch):
    monkeypatch.delenv("RENDER", raising=False)
    for caminho in ("/", "/tutorial", "/en/sorteio"):
        assert CLARITY not in c.get(caminho).text
    assert config.clarity_ativo() is False


def test_no_render_o_script_vai_no_head_das_paginas_publicas_e_nunca_no_painel_nem_no_404(c, monkeypatch):
    monkeypatch.setenv("RENDER", "true")
    monkeypatch.setenv("ADMIN_TOKEN", "um-token-de-teste-longo")
    for caminho in ("/", "/tutorial", "/sorteio", "/editor", "/changelog", "/ja/tutorial"):
        h = c.get(caminho).text
        assert h.count(CLARITY) == 1, caminho
        assert h.index(CLARITY) < h.index("</head>")
    assert CLARITY not in c.get("/admin").text
    r = c.get("/nao-existe")
    assert r.status_code == 404 and CLARITY not in r.text


def test_a_pagina_de_verificacao_de_bilhetes_nunca_leva_clarity(c, monkeypatch):
    monkeypatch.setenv("RENDER", "true")
    assert CLARITY not in c.get("/v/qualquer-coisa").text


# ------------------------------------------------------------------ privacidade
@pytest.mark.parametrize("lg", list(i18n.LINGUAS))
def test_a_privacidade_fala_do_clarity_em_todas_as_linguas(lg):
    pagina = textos_legais.pagina("privacidade", lg)
    d = legal_clarity.TEXTOS[lg]
    titulos = [s["titulo"] for s in pagina["seccoes"]]
    assert d["seccao"]["titulo"] in titulos
    resumo, browser = pagina["seccoes"][0]["paragrafos"][0], pagina["seccoes"][2]["paragrafos"][-1]
    assert resumo.startswith(d["resumo"]) and browser.endswith(d["cookies"])
    for seccao in pagina["seccoes"]:
        for t in seccao["paragrafos"]:
            assert "{" not in t and "}" not in t


def test_cada_lingua_tem_o_seu_texto_de_clarity_e_so_essas():
    assert set(legal_clarity.TEXTOS) == set(i18n.LINGUAS)
