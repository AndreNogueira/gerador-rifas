"""Onde ficam o logótipo e o QR em cada rifa (#408): com as posições automáticas não tapam o número nem o título; um canto escolhido respeita-se e avisa-se."""
import io
from functools import lru_cache

import core
import pypdfium2 as pdfium
import pytest
from core import galeria, lugares, marca, qr
from conftest import pdf_sintetico
from PIL import Image

pytest.importorskip("segno")
QUADRADO, LARGO, ALTO = (300, 300), (900, 300), (200, 500)
TEXTOS = {
    "simples": galeria.Textos("Grande Rifa de Natal", "Associação de Pais", ("Cabaz de Natal", "Bicicleta", "Jantar"), "Sorteio: 20 de dezembro de 2026"),
    "completo": galeria.Textos("Rifa de Natal da Associação de Pais", "Associação de Pais da Escola do Bairro", ("Cabaz", "Bicicleta", "Jantar", "Livro"),
                               "Sorteio a 20 de dezembro", "2 €", "123/2026"),
    "so_o_titulo": galeria.Textos("Rifa"),
}


def _logo(tamanho=QUADRADO, posicao=lugares.AUTO, pct=marca.TAMANHO_PADRAO):
    b = io.BytesIO()
    Image.new("RGB", tamanho, (20, 80, 200)).save(b, "PNG")
    return marca.ler_logotipo(b.getvalue(), posicao, pct)


def _qr(posicao=lugares.AUTO):
    return qr.Qr("https://rifas.exemplo.pt", b"chave-de-teste-0123456789", "Festa", posicao, identificador="K7QM2XWP")


def _letras(pdf: bytes) -> list:
    """(letra, caixa) de cada letra visível da 1.ª página, em pt."""
    doc = pdfium.PdfDocument(pdf)
    try:
        tp = doc[0].get_textpage()
        return [(tp.get_text_range(i, 1), tp.get_charbox(i)) for i in range(tp.count_chars()) if tp.get_text_range(i, 1).strip()]
    finally:
        doc.close()


@lru_cache(maxsize=None)
def _modelo(desenho: str, tamanho: str, textos: str = "simples"):
    pdf = galeria.criar_template(desenho, TEXTOS[textos], "pt", tamanho)
    return core.entradas.preparar_de_bytes(pdf, galeria.criar_algarismos()).com_folha("A4", 5), [caixa for _, caixa in _letras(pdf)]


def _confirmar(prep, letras, m, q, prefixos):
    a, b = lugares.lugares(prep.info, prep.caixa_da_rifa, m, q, prefixos)
    x0, y0, x1, y1 = prep.caixa_da_rifa
    for r in (a, b):
        assert x0 < r[0] < r[2] < x1 and y0 < r[1] < r[3] < y1                                    # dentro da rifa
        assert not [n for n in lugares.caixas_dos_numeros(prep.info, prefixos) if lugares.tocam(r, n)]
        assert not [n for n in letras if lugares.tocam(r, n)]                                     # nem no título nem em texto nenhum
    assert not lugares.tocam(a, b)
    assert b[2] - b[0] >= 36                                                                      # o QR lê-se: 13 mm ou mais
    assert not lugares.tapa_numero(prep, m, q, prefixos)


@pytest.mark.parametrize("prefixos", [(), ("A-",), ("A-", "WWWWW-")])
@pytest.mark.parametrize("tamanho", [t.id for t in galeria.TAMANHOS])
@pytest.mark.parametrize("desenho", [d.id for d in galeria.DESENHOS])
def test_nos_desenhos_da_galeria_nada_se_tapa(desenho, tamanho, prefixos):
    prep, letras = _modelo(desenho, tamanho)
    _confirmar(prep, letras, _logo(), _qr(), prefixos)


@pytest.mark.parametrize("prefixos", [(), ("ABC-",)])
@pytest.mark.parametrize("forma", [QUADRADO, LARGO, ALTO])
@pytest.mark.parametrize("textos", list(TEXTOS))
@pytest.mark.parametrize("tamanho", [t.id for t in galeria.TAMANHOS])
def test_com_outros_textos_e_outras_formas_de_logotipo(tamanho, textos, forma, prefixos):
    prep, letras = _modelo("gala", tamanho, textos)
    for pct in (marca.TAMANHO_PADRAO, marca.TAMANHO_MAX):
        _confirmar(prep, letras, _logo(forma, pct=pct), _qr(), prefixos)


def test_as_caixas_dos_numeros_contem_o_que_se_desenha():
    prep, _ = _modelo("bosque", "grande")
    x, y, rot = prep.disp.posicoes[0]
    assert rot == 0
    x0, _, _, y1 = prep.caixa_da_rifa
    caixas = [(a - x0 + x, prep.disp.altura - y - (y1 - b), c - x0 + x, prep.disp.altura - y - (y1 - d)) for a, b, c, d in lugares.caixas_dos_numeros(prep.info, ("Ag-",))]
    pdf = core.pdf_da_previa(prep.com_folha("A4", 5, 1), 1234, 4, prefixo="Ag-")
    prep1 = prep.com_folha("A4", 5, 1)
    dx, dy = prep1.disp.posicoes[0][0] - x, prep1.disp.posicoes[0][1] - y
    desenhadas = [c for letra, c in _letras(pdf) if letra in "1234Ag"]
    for texto in caixas:
        dentro = [c for c in desenhadas if texto[0] <= c[0] - dx and c[2] - dx <= texto[2] and texto[1] <= c[1] + dy and c[3] + dy <= texto[3]]
        assert len(dentro) >= 6


def test_sem_logotipo_nem_qr_o_desenho_e_o_mesmo_com_ou_sem_as_zonas(monkeypatch):
    com = galeria.criar_template("natal", TEXTOS["simples"], "pt", "medio")
    monkeypatch.setattr(lugares, "texto_das_zonas", lambda _z: "")
    assert core.png_de_pagina(com, 150) == core.png_de_pagina(galeria.criar_template("natal", TEXTOS["simples"], "pt", "medio"), 150)


# ------------------------------------------------------------------ os outros modelos
@pytest.fixture
def modelo(tmp_path, fx):
    """Uma rifa de 400 x 150 com os números no canto de cima à direita e no de baixo à esquerda: os do costume para o logótipo e o QR."""
    p = pdf_sintetico(tmp_path / "t.pdf", [(330, 120, "0001", 0), (10, 15, "0001", 0), (150, 70, "Rifa", 0), (2, 2, ".", 0), (394, 143, ".", 0)], (400, 150))
    return core.preparar(p, fx("digitos_exemplo.pdf")).com_folha("A4", 5)


def test_noutros_modelos_o_automatico_foge_do_numero_e_o_canto_escolhido_respeita_se_com_aviso(modelo):
    a, b = lugares.lugares(modelo.info, modelo.caixa_da_rifa, _logo(), _qr())
    assert a[0] < 100 and a[1] > 75 and b[0] > 200 and b[1] < 75 and not lugares.tapa_numero(modelo, _logo(), _qr())      # os outros dois cantos
    a, b = lugares.lugares(modelo.info, modelo.caixa_da_rifa, _logo(posicao="sd"), _qr("ie"))
    assert a[0] > 200 and a[1] > 75 and b[0] < 100 and b[1] < 75
    assert lugares.tapa_numero(modelo, _logo(posicao="sd")) and lugares.tapa_numero(modelo, None, _qr("ie"))
    assert not lugares.tapa_numero(modelo) and not lugares.tapa_numero(modelo, _logo(posicao="se"), _qr("id"))


def test_o_automatico_foge_do_canto_que_a_pessoa_escolheu_para_o_outro(fx):
    prep = core.preparar(fx("template_exemplo_1_rifa.pdf"), fx("digitos_exemplo.pdf")).com_folha("A4", 5)
    for canto in marca.POSICOES:
        a, b = lugares.lugares(prep.info, prep.caixa_da_rifa, _logo(), _qr(canto))
        assert not lugares.tocam(a, b)


def test_o_registo_avisa_ao_gerar_e_gera_na_mesma(tmp_path, modelo):
    linhas = []
    r = core.gerar(core.Trabalho(tmp_path / "s", "R", 1, 5, marca=_logo(posicao="sd")), modelo, linhas.append)
    assert r[0].ok and [m.chave for m in linhas].count("aviso_tapa_numero") == 1
    linhas.clear()
    core.gerar(core.Trabalho(tmp_path / "s", "R", 1, 5, marca=_logo()), modelo, linhas.append)
    assert "aviso_tapa_numero" not in [m.chave for m in linhas]


def test_o_lugar_e_o_mesmo_em_todas_as_series(tmp_path, modelo):
    r = core.gerar(core.Trabalho(tmp_path / "s", "R", 1, 5, prefixos=("A-", "WWWWW-"), marca=_logo()), modelo)
    from pypdf import PdfReader
    sitios = {next(ln for ln in PdfReader(str(x.caminho)).pages[0].get_contents().get_data().split(b"\n") if b"/Logo Do" in ln) for x in r}
    assert len(sitios) == 1


@pytest.mark.parametrize("texto", ["", "rifas-zonas", "rifas-zonas logo=1,2,3", "rifas-zonas logo=0,0,9,9", "rifas-zonas logo=-5,0,50,50 qr=0,0,500,50",
                                   "rifas-zonas logo=1.2.3,0,50,50", "outra coisa logo=0,0,50,50"])
def test_zonas_estragadas_ignoram_se(texto):
    assert lugares.ler_zonas(texto, (0, 0, 200, 100)) == ()


def test_as_zonas_leem_se_como_se_escreveram():
    zonas = [("logo", (1.0, 2.0, 50.5, 60.0)), ("qr", (60.0, 5.0, 100.0, 45.0))]
    assert lugares.ler_zonas(lugares.texto_das_zonas(zonas), (0, 0, 200, 100)) == tuple(zonas)
