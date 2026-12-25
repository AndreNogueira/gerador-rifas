"""Um modelo em PDF rodado (/Rotate) ou recortado (CropBox) dá a mesma folha que o mesmo modelo direito (#458): o motor endireita a página ao abrir,
ou recusa-a com uma mensagem própria."""
import io

import core
import pypdfium2 as pdfium
import pytest
from conftest import erro_de, numeros_pdf, pdf_sintetico
from PIL import ImageChops, ImageStat
from pypdf import PdfReader, PdfWriter, Transformation
from pypdf.generic import NameObject, NumberObject, RectangleObject

ALGARISMOS = ("digitos_exemplo.pdf", "digitos_exemplo.png")


def _imagem(pdf):
    doc = pdfium.PdfDocument(pdf if isinstance(pdf, bytes) else str(pdf))
    try:
        return doc[0].render(scale=1.5).to_pil().convert("RGB")
    finally:
        doc.close()


def _iguais(a, b) -> bool:
    """A mesma imagem a menos do arredondamento dos contornos."""
    return a.size == b.size and max(ImageStat.Stat(ImageChops.difference(a, b)).mean) < 0.4


def _gravar(w: PdfWriter, destino):
    w.write(str(destino))
    return destino


def _rodado(origem, destino, rot: int, desvio=(0, 0)):
    """O mesmo desenho, guardado com o conteúdo rodado ao contrário e `/Rotate`: vê-se igual ao original. `desvio`: a origem da MediaBox."""
    w = PdfWriter()
    pg = w.add_page(PdfReader(str(origem)).pages[0])
    larg, alt = float(pg.mediabox.width), float(pg.mediabox.height)
    volta = {90: (0, 1, -1, 0, alt, 0), 180: (-1, 0, 0, -1, larg, alt), 270: (0, -1, 1, 0, 0, larg)}[rot]
    pg.add_transformation(Transformation(volta).translate(*desvio))
    w2, h2 = (alt, larg) if rot != 180 else (larg, alt)
    for k in ("/CropBox", "/TrimBox", "/BleedBox", "/ArtBox"):
        if k in pg:
            del pg[k]
    pg.mediabox = RectangleObject((desvio[0], desvio[1], desvio[0] + w2, desvio[1] + h2))
    pg[NameObject("/Rotate")] = NumberObject(rot)
    return _gravar(w, destino)


def _recortado(origem, destino, borda: float = 40):
    """O mesmo desenho no meio de uma página maior, com um traço fora da CropBox."""
    w = PdfWriter()
    pg = w.add_page(PdfReader(str(origem)).pages[0])
    larg, alt = float(pg.mediabox.width), float(pg.mediabox.height)
    pg.add_transformation(Transformation().translate(borda, borda))
    dados = pg.get_contents().get_data() + f"\nq 1 0 0 rg 0 0 {borda - 5} {alt} re f Q".encode()
    st = pg.get_contents()
    st.set_data(dados)
    pg[NameObject("/Contents")] = w._add_object(st)
    pg.mediabox = RectangleObject((0, 0, larg + 2 * borda, alt + 2 * borda))
    pg.trimbox = pg.bleedbox = pg.artbox = pg.cropbox = RectangleObject((borda, borda, larg + borda, alt + borda))
    return _gravar(w, destino)


def _previa(template, algarismos, folha: bool) -> bytes:
    prep = core.preparar(template, algarismos)
    return core.pdf_da_previa(prep.com_folha("A4", 5) if folha else prep, 7, 4)


@pytest.mark.parametrize("algarismos", ALGARISMOS)
@pytest.mark.parametrize("modelo, folha", [("template_exemplo.pdf", False), ("template_exemplo_1_rifa.pdf", True), ("template_exemplo_1_rifa_a4.pdf", True)])
@pytest.mark.parametrize("rot, desvio", [(90, (0, 0)), (180, (0, 0)), (270, (0, 0)), (90, (15, -20)), (270, (-7, 30))])
def test_um_modelo_rodado_da_a_mesma_folha(fx, tmp_path, rot, desvio, modelo, folha, algarismos):
    rodado = _rodado(fx(modelo), tmp_path / "r.pdf", rot, desvio)
    assert _iguais(_imagem(rodado), _imagem(fx(modelo)))                                     # o próprio teste: vê-se igual
    a, b = core.analisar_template(fx(modelo)), core.analisar_template(rodado)
    assert (b.largura, b.altura, b.n_campos) == pytest.approx((a.largura, a.altura, a.n_campos), abs=0.01) and [s.rot for s in a.slots] == [s.rot for s in b.slots]
    esperado, saida = _previa(fx(modelo), fx(algarismos), folha), _previa(rodado, fx(algarismos), folha)
    assert _iguais(_imagem(saida), _imagem(esperado))
    assert [round(float(v)) for v in PdfReader(io.BytesIO(saida)).pages[0].mediabox] == [round(float(v)) for v in PdfReader(io.BytesIO(esperado)).pages[0].mediabox]


@pytest.mark.parametrize("algarismos", ALGARISMOS)
@pytest.mark.parametrize("modelo, folha", [("template_exemplo.pdf", False), ("template_exemplo_1_rifa.pdf", True)])
def test_um_modelo_recortado_so_leva_o_que_se_ve(fx, tmp_path, modelo, folha, algarismos):
    recortado = _recortado(fx(modelo), tmp_path / "c.pdf")
    assert _iguais(_imagem(recortado), _imagem(fx(modelo)))
    assert _iguais(_imagem(_previa(recortado, fx(algarismos), folha)), _imagem(_previa(fx(modelo), fx(algarismos), folha)))


def test_rodado_e_recortado_gera_e_verifica(fx, tmp_path):
    p = _rodado(_recortado(fx("template_exemplo.pdf"), tmp_path / "c.pdf"), tmp_path / "rc.pdf", 90)
    w = PdfWriter(clone_from=str(p))
    w.pages[0].cropbox = RectangleObject((40, 40, 842 + 40, 595 + 40))
    _gravar(w, p)
    r = core.gerar(core.Trabalho(tmp_path / "s", "R", 1, 10), core.preparar(p, fx("digitos_exemplo.png")))
    assert [x.ok for x in r] == [True] and len(numeros_pdf(r[0].caminho, 4)) == 2


def test_um_modelo_direito_usa_se_tal_e_qual(fx):
    for nome in ("template_exemplo.pdf", "template_exemplo_1_rifa.pdf", "template_exemplo_1_rifa_a4.pdf"):
        assert core.motor._pagina_direita(PdfReader(str(fx(nome)))) is None and core.analisar_template(fx(nome)).direita


def test_numeros_de_exemplo_escondidos_pelo_recorte_dao_uma_mensagem_propria(tmp_path):
    p = pdf_sintetico(tmp_path / "t.pdf", [(50, 250, "0001", 0), (200, 250, "0001", 0), (50, 50, "0002", 0), (200, 50, "0002", 0)])
    assert core.analisar_template(p).n_campos == 2
    w = PdfWriter(clone_from=str(p))
    w.pages[0].cropbox = RectangleObject((0, 150, 400, 300))                                  # os 0002 ficam fora: contavam e ninguém os via
    assert erro_de(core.analisar_template, _gravar(w, tmp_path / "c.pdf")) == ("ErroRifas", "err_template_pagina", {})


def test_uma_rotacao_que_nao_e_de_90_graus_recusa_se(fx, tmp_path):
    w = PdfWriter(clone_from=str(fx("template_exemplo.pdf")))
    w.pages[0][NameObject("/Rotate")] = NumberObject(45)
    assert erro_de(core.analisar_template, _gravar(w, tmp_path / "r.pdf"))[1] == "err_template_pagina"
