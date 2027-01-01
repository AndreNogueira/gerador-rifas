"""B11.6: a ficha de encomenda para a grafica - quantidade/paginas (mesmo calculo do resumo) e o PDF de 1 pagina."""
import io
from pathlib import Path

import pypdfium2 as pdfium
import pytest
from PIL import Image, ImageDraw

import core
from core import ficha_encomenda, galeria
from core.ficha_encomenda import Pedido
from core.motor import Trabalho

ROTULOS = {
    "titulo": "Ficha de encomenda para a gráfica", "quantidade": "Quantidade", "paginas": "Páginas",
    "tamanho": "Tamanho do papel", "tamanho_modelo": "Igual ao modelo carregado", "cor": "Cor",
    "cor_sim": "Sim, a cores", "cor_nao": "Não, só a preto",
    "numeracao": "Numeração", "numeracao_valor": "Já incluída no PDF: não voltar a numerar", "picote": "Picotado entre talão e bilhete",
    "sim": "Sim", "nao": "Não", "blocos": "Blocos", "blocos_valor": "Blocos de: ______ bilhetes, agrafados", "acabamento": "Acabamento sugerido",
    "acabamento_marcas": "Cortar pelas marcas de corte impressas", "acabamento_reto": "Corte reto com guilhotina", "acabamento_picotada": "Folha já picotada: não cortar",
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


def test_a_cor_de_uma_imagem():
    cinzentos = Image.new("RGB", (100, 100), (255, 255, 255))
    ImageDraw.Draw(cinzentos).rectangle((0, 0, 50, 50), fill=(147, 149, 152))     # o cinzento de um preto CMYK a 50 %
    assert not ficha_encomenda.imagem_tem_cor(cinzentos)
    pastel = Image.new("RGB", (100, 100), (235, 250, 224))
    assert ficha_encomenda.imagem_tem_cor(pastel)
    ImageDraw.Draw(cinzentos).rectangle((60, 60, 63, 63), fill=(200, 30, 30))     # um so ponto vermelho ja conta
    assert ficha_encomenda.imagem_tem_cor(cinzentos)


@pytest.mark.parametrize("desenho", [d.id for d in galeria.DESENHOS])
def test_na_galeria_so_o_minimalista_e_a_preto(desenho, tmp_path):
    ficheiro = tmp_path / "t.pdf"
    ficheiro.write_bytes(galeria.criar_template(desenho, galeria.Textos("Rifa", "Associação", ("Cabaz",), "1 de maio"), "pt"))
    info = core.analisar_template(ficheiro)
    info.tem_cor = ficha_encomenda.pdf_tem_cor(core.motor.criar_fundo(ficheiro, info))
    assert ficha_encomenda.a_cores(info, _tr()) is (desenho != "minimal")
