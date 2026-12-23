"""A casca da pagina (`index.html`): o cabecalho com o nome da app que se ve antes de o JavaScript correr."""
import re
from pathlib import Path

import pytest

pytest.importorskip("fastapi", reason="a webapp precisa do grupo `web` (uv sync)")
from core import i18n
from web import seo

INDEX = (Path(__file__).parents[1] / "src/web/frontend/index.html").read_text(encoding="utf-8")


def _nome(html: str) -> str:
    return re.search(r'<div class="casca">.*?<p class="nome">([^<]*)</p>', html, re.S)[1]


@pytest.mark.parametrize("lg", ["pt", "en", "ja"])
def test_a_casca_traz_o_nome_da_app_na_lingua_da_pagina(lg):
    for pagina in (seo.ROTAS["/"], seo.ROTAS["/criar"], seo.SEM_INDICE["/comentarios"], seo.pagina_nao_encontrada()):
        h = seo.renderizar(INDEX, pagina, "https://exemplo.pt", lg)
        assert _nome(h) == i18n.traduzir("app_nome", lg), (pagina.caminho, lg)


def test_a_casca_fica_ao_lado_do_texto_de_seo_que_continua_escondido():
    corpo = seo.renderizar(INDEX, seo.ROTAS["/"], "https://exemplo.pt").split('<div id="raiz">')[1]
    assert corpo.index('class="casca"') < corpo.index('class="seo-estatico"')
    assert corpo.split('class="seo-estatico"')[0].count("<h1") == 0 and corpo.count("<h1") == 1      # um so h1, o da pagina
