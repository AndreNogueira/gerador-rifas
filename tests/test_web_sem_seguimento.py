"""Sem ferramentas de análise de terceiros: o Microsoft Clarity gravava as visitas sem pedir consentimento e foi retirado (issue #324). Nenhuma página
o carrega, nem no Render, a CSP não o prevê e a Política de privacidade volta a dizer que não há seguimento de terceiros."""
import pytest

pytest.importorskip("fastapi", reason="a webapp precisa do grupo `web` (uv sync)")
from core import i18n
from fastapi.testclient import TestClient
from web import textos_legais
from web.app import CSP_RELATORIO, criar_app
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
    with TestClient(criar_app(frontend=dist, armazenamento=tmp_path / "dados", motor=motor)) as cliente:
        yield cliente


def test_nem_no_render_ha_clarity(c, monkeypatch):
    monkeypatch.setenv("RENDER", "true")
    for caminho in ("/", "/criar", "/tutorial", "/en/sorteio", "/privacidade"):
        assert "clarity" not in c.get(caminho).text.lower(), caminho
    assert "clarity" not in CSP_RELATORIO and "bing.com" not in CSP_RELATORIO


@pytest.mark.parametrize("lg", list(i18n.LINGUAS))
def test_a_privacidade_nao_fala_do_clarity(lg):
    textos = [t for s in textos_legais.pagina("privacidade", lg)["seccoes"] for t in (s["titulo"], *s["paragrafos"])]
    assert not any("clarity" in t.lower() for t in textos)


def test_a_privacidade_volta_a_prometer_que_nao_ha_seguimento(monkeypatch):
    monkeypatch.delenv("ADSENSE_CLIENTE", raising=False)
    resumo = textos_legais.pagina("privacidade", "pt")["seccoes"][0]["paragrafos"][0]
    assert resumo.startswith("Não há contas, nem anúncios, nem ferramentas de seguimento de terceiros.")
