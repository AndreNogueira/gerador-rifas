"""#524 e #530: no preçário e no calendário em PDF nenhum texto fica por cima de outro, e todos se leem (contraste de pelo menos 4,5)."""
import ctypes

import pypdfium2 as pdfium
import pypdfium2.raw as pdfium_c
import pytest

from core import calendario_atividades, i18n, letras, moeda, precario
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


# ------------------------------------------------------------------ #530: o texto lê-se sobre o fundo onde está
def _luz(rgb) -> float:
    def canal(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (canal(v) for v in rgb[:3])
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def _fracos(pdf: bytes) -> list:
    """Os textos com menos de 4,5 contra o que está por baixo: guarda-se a cor de cada um, tiram-se os textos da página e desenha-se só o fundo."""
    fracos = []
    for indice in range(len(pdfium.PdfDocument(pdf))):
        pagina = pdfium.PdfDocument(pdf)[indice]
        textos = list(pagina.get_objects(filter=[pdfium_c.FPDF_PAGEOBJ_TEXT]))
        lidos, tp = [], pagina.get_textpage()
        for o in textos:
            cor = [ctypes.c_uint() for _ in range(4)]
            assert pdfium_c.FPDFPageObj_GetFillColor(o.raw, *cor)
            caixa = o.get_bounds()
            lidos.append((tp.get_text_bounded(*caixa).strip(), caixa, [c.value for c in cor[:3]]))
        for o in textos:
            pagina.remove_obj(o)
        pagina.gen_content()
        escala = 2
        fundo = pagina.render(scale=escala).to_pil().convert("RGB")
        for texto, (x0, y0, x1, y1), cor in lidos:
            zona = fundo.crop((int(x0 * escala), int(fundo.height - y1 * escala), int(x1 * escala) + 1, int(fundo.height - y0 * escala) + 1))
            pixeis = sorted(zona.get_flattened_data(), key=_luz)
            meio = pixeis[len(pixeis) // 2]                          # a mediana: os fios e os pontos que passam por trás não são o fundo
            a, b = _luz(cor), _luz(meio)
            contraste = (max(a, b) + 0.05) / (min(a, b) + 0.05)
            if contraste < 4.5:
                fracos.append((texto, cor, meio, round(contraste, 2)))
    return fracos


@pytest.mark.parametrize("desenho", [d.id for d in precario.DESENHOS])
def test_o_preçario_le_se_em_todos_os_desenhos(desenho):
    p = _precario("pt", "EUR", 1500, desenho=desenho)
    assert _fracos(precario.criar_pdf(p)) == []


@pytest.mark.parametrize("disposicao", calendario_atividades.DISPOSICOES)
@pytest.mark.parametrize("desenho", [d.id for d in precario.DESENHOS])
def test_o_calendario_le_se_em_todos_os_desenhos(desenho, disposicao):
    atividades = tuple(calendario_atividades.Atividade(nome=f"Atividade {i}", inicio=f"{10 + i}:00", fim=f"{11 + i}:30", local="Sala", dias=(i,),
                                                        destaque=i == 1) for i in range(3))
    c = calendario_atividades.Calendario(titulo="Semana", dias=tuple(calendario_atividades.Dia(semana=i) for i in range(5)), atividades=atividades,
                                         desenho=desenho, disposicao=disposicao, mostrar_local=True)
    assert _fracos(calendario_atividades.criar_pdf(c)) == []


# ------------------------------------------------------------------ #526: o que a página traz de partida tem letra para o PDF, em todas as línguas
@pytest.mark.parametrize("lg", i18n.LINGUAS)
def test_os_textos_de_partida_do_precario_e_do_calendario_dao_um_pdf(lg):
    for o in cat.catalogo(lg)["ocasioes"]:
        assert not letras.em_falta(o["titulo"]), o
        assert precario.criar_pdf(precario.de_ocasiao(o["id"], lg, titulo=o["titulo"])).startswith(b"%PDF")
    titulo, atividade = (cat.texto_imprimivel(k, lg) for k in ("web_calendario_titulo", "web_calendario_atividade"))
    c = calendario_atividades.Calendario(titulo=titulo, dias=(calendario_atividades.Dia(semana=5),),
                                         atividades=(calendario_atividades.Atividade(nome=atividade, inicio="10:00", fim="12:00"),), lingua=lg)
    assert calendario_atividades.criar_pdf(c).startswith(b"%PDF")
