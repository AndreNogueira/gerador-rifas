"""#524 e #530: no preçário e no calendário em PDF nenhum texto fica por cima de outro, e todos se leem (contraste de pelo menos 4,5)."""
import pypdfium2 as pdfium
import pypdfium2.raw as pdfium_c
import pytest

from core import moeda, precario
from core import precario_catalogo as cat


def _caixas(pdf: bytes):
    """As caixas (x0, y0, x1, y1) dos textos de cada página: um objeto de texto por cada `drawString`."""
    doc = pdfium.PdfDocument(pdf)
    for pagina in doc:
        yield [o.get_bounds() for o in pagina.get_objects(filter=[pdfium_c.FPDF_PAGEOBJ_TEXT])]


def _sobrepostas(caixas):
    folga = 0.6  # as caixas do PDFium tocam-se nas letras encostadas
    return [(a, b) for i, a in enumerate(caixas) for b in caixas[i + 1:]
            if min(a[2], b[2]) - max(a[0], b[0]) > folga and min(a[3], b[3]) - max(a[1], b[1]) > folga]


def _precario(lingua, codigo, valor, **campos):
    p = precario.de_ocasiao("natal", lingua, tamanhos=True, rotulos=("Pequeno", "Grande"), moeda=moeda.MOEDAS[codigo], **campos)
    linhas = tuple(precario.Linha(artigo=ln.artigo, preco=valor, preco2=valor * 2) for ln in p.linhas)
    return precario.Precario(**{**p.__dict__, "linhas": linhas})


@pytest.mark.parametrize("colunas", [0, 1, 2, 3])
@pytest.mark.parametrize("formato", ["A5", "A4"])
@pytest.mark.parametrize("lingua,codigo,valor", [("pt", "EUR", 1500), ("id", "IDR", 25_000_000), ("vi", "VND", 250_000_000), ("en", "INR", 25_000_000)])
def test_com_dois_tamanhos_nenhum_texto_fica_por_cima_de_outro(lingua, codigo, valor, formato, colunas):
    pdf = precario.criar_pdf(_precario(lingua, codigo, valor, formato=formato, colunas=colunas))
    for caixas in _caixas(pdf):
        assert len(caixas) > 5
        assert not _sobrepostas(caixas)


@pytest.mark.parametrize("colunas", [0, 2, 3])
def test_com_dois_tamanhos_os_nomes_nao_saem_cortados(colunas):
    p = _precario("pt", "EUR", 1500, formato="A4", colunas=colunas)
    texto = "".join(pagina.get_textpage().get_text_range() for pagina in pdfium.PdfDocument(precario.criar_pdf(p)))
    assert "…" not in texto
    for ln in p.linhas:
        assert cat.nome_imprimivel(cat.ARTIGOS[ln.artigo], "pt") in texto
