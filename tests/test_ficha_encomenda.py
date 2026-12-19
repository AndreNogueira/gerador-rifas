"""B11.6: a ficha de encomenda para a grafica - quantidade/paginas (mesmo calculo do resumo) e o PDF de 1 pagina."""
import io
from pathlib import Path

import pypdfium2 as pdfium
import pytest

import core
from core import ficha_encomenda
from core.ficha_encomenda import Pedido
from core.motor import Trabalho

ROTULOS = {
    "titulo": "Ficha de encomenda para a gráfica", "quantidade": "Quantidade", "paginas": "Páginas",
    "tamanho": "Tamanho do papel", "tamanho_modelo": "Igual ao modelo carregado", "cor": "Cor",
    "cor_sim": "Sim, a cores", "cor_nao": "Não, só a preto", "acabamento": "Acabamento sugerido",
    "acabamento_marcas": "Cortar pelas marcas de corte impressas", "acabamento_reto": "Corte reto com guilhotina",
}


def _texto(pdf: bytes) -> str:
    doc = pdfium.PdfDocument(io.BytesIO(pdf))
    try:
        return doc[0].get_textpage().get_text_range()
    finally:
        doc.close()


def _tr(**kw) -> Trabalho:
    base = dict(saida=Path(""), inicio=1, fim=100, digitos=4)
    base.update(kw)
    return Trabalho(**base)


def test_quantidade_e_paginas_sem_series_nem_saltos():
    qtd, paginas = ficha_encomenda.quantidade_e_paginas(_tr(inicio=1, fim=100), n=24)
    assert (qtd, paginas) == (100, 5)


def test_quantidade_e_paginas_com_series():
    qtd, paginas = ficha_encomenda.quantidade_e_paginas(_tr(inicio=1, fim=50, prefixos=("A-", "B-")), n=24)
    assert (qtd, paginas) == (100, 6)        # 50 por serie, 3 paginas cada, x2 series


def test_quantidade_e_paginas_com_saltos():
    qtd, paginas = ficha_encomenda.quantidade_e_paginas(_tr(inicio=1, fim=10, saltar=((5, 5),)), n=24)
    assert (qtd, paginas) == (9, 1)


def test_quantidade_e_paginas_recusa_intervalo_invertido():
    with pytest.raises(core.ErroRifas) as e:
        ficha_encomenda.quantidade_e_paginas(_tr(inicio=10, fim=1), n=24)
    assert e.value.chave == "err_intervalo"


def test_quantidade_e_paginas_recusa_saltos_que_esvaziam_tudo():
    with pytest.raises(core.ErroRifas) as e:
        ficha_encomenda.quantidade_e_paginas(_tr(inicio=1, fim=3, saltar=((1, 3),)), n=24)
    assert e.value.chave == "err_intervalo"


def test_gerar_da_um_pdf_valido_com_os_valores():
    p = Pedido(quantidade=250, paginas=12, tamanho="A4", cor=True, marcas=True)
    pdf = ficha_encomenda.gerar(p, ROTULOS)
    assert pdf.startswith(b"%PDF-")
    t = _texto(pdf)
    assert "250" in t and "12" in t and "A4" in t
    assert ROTULOS["cor_sim"] in t and ROTULOS["acabamento_marcas"] in t


def test_gerar_sem_tamanho_mostra_o_rotulo_do_modelo():
    p = Pedido(quantidade=10, paginas=1, tamanho="", cor=False, marcas=False)
    t = _texto(ficha_encomenda.gerar(p, ROTULOS))
    assert ROTULOS["tamanho_modelo"] in t
    assert ROTULOS["cor_nao"] in t and ROTULOS["acabamento_reto"] in t
