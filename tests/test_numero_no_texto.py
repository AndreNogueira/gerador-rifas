"""O número de exemplo no mesmo operador de texto que outras palavras (#332): apaga-se só o número e o resto não sai do sítio.

As posições medem-se com o PDFium (outro leitor de PDF), antes e depois de apagar: não se confia nas contas do próprio motor.
"""
import ctypes
import re
from pathlib import Path

import pypdfium2 as pdfium
import pypdfium2.raw as c_api
import pytest
from conftest import numeros_pdf, textos_pdf
from pypdf import PdfWriter
from pypdf.generic import ArrayObject, DecodedStreamObject, DictionaryObject, NameObject, NumberObject, TextStringObject

import core

pytest.importorskip("reportlab")
N = NameObject


def _dic(**kw):
    return DictionaryObject({N("/" + k): N(v) if type(v) is str else v for k, v in kw.items()})


def _fluxo(w, dados: bytes, **kw):
    s = DecodedStreamObject()
    s.set_data(dados)
    s.update(_dic(**kw))
    return w._add_object(s)


def _fontes(w) -> dict:
    """/H = Helvetica sem /Widths; /T = TrueType de um byte com /Widths; /C = CID (Identity-H, dois bytes), como as do Canva."""
    import reportlab
    from reportlab.pdfbase.ttfonts import TTFontFile
    ttf = Path(reportlab.__file__).parent / "fonts" / "VeraBd.ttf"
    tt = TTFontFile(str(ttf))
    dados = ttf.read_bytes()
    desc = w._add_object(_dic(Type="/FontDescriptor", FontName="/VeraBd", Flags=NumberObject(32), ItalicAngle=NumberObject(0),
                              Ascent=NumberObject(900), Descent=NumberObject(-200), CapHeight=NumberObject(700), StemV=NumberObject(80),
                              FontBBox=ArrayObject(map(NumberObject, (-200, -250, 1200, 950))),
                              FontFile2=_fluxo(w, dados, Length1=NumberObject(len(dados)))))
    larg = {c: round(tt.charWidths[c]) for c in range(32, 127)}
    pares = "".join(f"<{tt.charToGlyph[c]:04x}> <{c:04x}>\n" for c in range(32, 127))
    uni = _fluxo(w, f"1 begincodespacerange <0000> <ffff> endcodespacerange\n95 beginbfchar\n{pares}endbfchar".encode())
    cid = _dic(Type="/Font", Subtype="/CIDFontType2", BaseFont="/VeraBd", FontDescriptor=desc, CIDToGIDMap="/Identity",
               CIDSystemInfo=_dic(Registry=TextStringObject("Adobe"), Ordering=TextStringObject("Identity"), Supplement=NumberObject(0)),
               W=ArrayObject(x for c in larg for x in (NumberObject(tt.charToGlyph[c]), ArrayObject([NumberObject(larg[c])]))))
    fontes = _dic(H=_dic(Type="/Font", Subtype="/Type1", BaseFont="/Helvetica", Encoding="/WinAnsiEncoding"),
                  T=_dic(Type="/Font", Subtype="/TrueType", BaseFont="/VeraBd", Encoding="/WinAnsiEncoding", FontDescriptor=desc,
                         FirstChar=NumberObject(32), LastChar=NumberObject(126), Widths=ArrayObject(map(NumberObject, larg.values()))),
                  C=_dic(Type="/Font", Subtype="/Type0", BaseFont="/VeraBd", Encoding="/Identity-H", ToUnicode=uni,
                         DescendantFonts=ArrayObject([w._add_object(cid)])))
    return fontes, tt.charToGlyph


def _pdf(destino: Path, conteudo: str, formulario: bool = False) -> Path:
    """Uma página com `conteudo`; nas letras CID as strings «(...)» passam a hexadecimal com os códigos dos desenhos."""
    w = PdfWriter()
    pg = w.add_blank_page(width=500, height=300)
    fontes, glifo = _fontes(w)
    if "/C " in conteudo:
        conteudo = re.sub(r"\(([^)]*)\)", lambda m: "<" + "".join(f"{glifo[ord(c)]:04x}" for c in m.group(1)) + ">", conteudo)
    rec = _dic(Font=fontes)
    if formulario:
        x = _fluxo(w, conteudo.encode(), Type="/XObject", Subtype="/Form", BBox=ArrayObject(map(NumberObject, (0, 0, 500, 300))), Resources=rec)
        rec, conteudo = _dic(XObject=_dic(X=x)), "q /X Do Q"
    pg[N("/Resources")] = rec
    pg[N("/Contents")] = _fluxo(w, conteudo.encode())
    w.write(str(destino))
    return destino


def _letras(pdf) -> list:
    """[(carácter, x, y)] de tudo o que não é espaço, com a origem que o PDFium dá a cada letra."""
    doc = pdfium.PdfDocument(pdf if isinstance(pdf, bytes) else str(pdf))
    try:
        tp = doc[0].get_textpage()
        x, y, saida = ctypes.c_double(), ctypes.c_double(), []
        for i in range(tp.count_chars()):
            ch = chr(c_api.FPDFText_GetUnicode(tp, i))
            if ch.strip() and not c_api.FPDFText_IsGenerated(tp, i):
                c_api.FPDFText_GetCharOrigin(tp, i, x, y)
                saida.append((ch, x.value, y.value))
        return saida
    finally:
        doc.close()


def _imagem(pdf):
    doc = pdfium.PdfDocument(pdf if isinstance(pdf, bytes) else str(pdf))
    try:
        return doc[0].render(scale=2).to_pil().convert("L")
    finally:
        doc.close()


FORMAS = {
    "sufixo": "(0001 VALE 1 EUR) Tj",
    "prefixo": "(N. 0001) Tj",
    "prefixo e sufixo": "(N. 0001 VALE 1 EUR) Tj",
    "kerning a meio do número": "[(N. 00) -20 (01)] TJ",
    "kerning e sufixo": "[-300 (N. 0) 15 (00) -20 (1) -250 (VALE) 40 ( 1 EUR)] TJ",
    "outro texto a seguir": "(N. 0001) Tj ( VALE) Tj [(1) -30 (EUR)] TJ",
    "número sozinho com texto a seguir": "(0001) Tj ( VALE 1 EUR) Tj",
    "letra a letra": "(N) Tj (0) Tj (0) Tj (0) Tj (1) Tj (V) Tj",
    "linha nova": "(Rifa) Tj (N. 0001 VALE) ' (Boa sorte) '",
    "linha nova com espaços": "(Rifa) Tj 2 1.5 (N. 0001 VALE 1) \" (Boa sorte a todos) '",
    "linha nova só com o número": "(Rifa) Tj (0001) ' (Boa sorte) '",
}
ESTADOS = {
    "normal": "",
    "Tc": "1.3 Tc",
    "Tw": "4 Tw",
    "Tz": "80 Tz",
    "todos": "0.9 Tc 3 Tw 120 Tz 4 Ts",
}


def _conteudo(fonte: str, estado: str, forma: str) -> str:
    """O número de exemplo duas vezes (talão e bilhete), a segunda rodada 90 graus."""
    return "\n".join(f"BT /{fonte} {t} Tf 22 TL {estado} {tm} Tm {forma} ET" for t, tm in ((16, "1 0 0 1 40 220"), (14, "0 1 -1 0 420 30")))


@pytest.mark.parametrize("estado", ESTADOS)
@pytest.mark.parametrize("fonte", "HTC")
@pytest.mark.parametrize("forma", FORMAS)
def test_apaga_so_o_numero_e_o_resto_fica_no_sitio(tmp_path, forma, fonte, estado):
    p = _pdf(tmp_path / "t.pdf", _conteudo(fonte, ESTADOS[estado], FORMAS[forma]))
    info = core.analisar_template(p)
    antes, depois = _letras(p), _letras(core.criar_fundo(p, info))
    texto = "".join(c for c, _, _ in antes)
    fora = {i + k for i in (m.start() for m in re.finditer("0001", texto)) for k in range(4)}
    assert len(fora) == 8
    fica = [c for i, c in enumerate(antes) if i not in fora]
    assert [c for c, _, _ in depois] == [c for c, _, _ in fica] and "0" not in {c for c, _, _ in depois}
    for (ch, x, y), (_, x2, y2) in zip(fica, depois):
        assert abs(x - x2) < 0.5 and abs(y - y2) < 0.5, (ch, x, y, x2, y2)
    # e o sitio do numero, que e onde o novo se escreve, e o que o PDFium da
    primeiros = sorted((antes[i][1], 300 - antes[i][2]) for i in sorted(fora)[::4])
    for (x, y), s in zip(primeiros, sorted(s.origem for s in info.slots)):
        assert abs(x - s[0]) < 0.5 and abs(y - s[1]) < 0.5


@pytest.mark.parametrize("fonte", "HTC")
def test_a_imagem_so_muda_onde_estava_o_numero(tmp_path, fonte):
    from PIL import ImageChops, ImageDraw
    p = _pdf(tmp_path / "t.pdf", _conteudo(fonte, "0.5 Tc", "[(N. 00) -20 (01) -200 (VALE 1 EUR)] TJ"))
    info = core.analisar_template(p)
    dif = ImageChops.difference(_imagem(p), _imagem(core.criar_fundo(p, info)))
    assert dif.getbbox()                                                     # o numero saiu...
    for s in info.slots:
        c = s.caixa(1.0)
        ImageDraw.Draw(dif).rectangle([2 * v for v in (c.x0, c.y0, c.x1, c.y1)], fill=0)
    assert dif.point(lambda v: 255 if v > 8 else 0).getbbox() is None        # ...e mais nada mudou


def test_dentro_de_um_desenho_do_pdf(tmp_path):
    p = _pdf(tmp_path / "t.pdf", _conteudo("C", "", FORMAS["kerning e sufixo"]), formulario=True)
    info = core.analisar_template(p)
    fundo = tmp_path / "fundo.pdf"
    fundo.write_bytes(core.criar_fundo(p, info))
    assert "0001" not in textos_pdf(fundo)[0] and textos_pdf(fundo)[0].count("VALE") == 2
    assert not core.pdftexto.Extrator(*(lambda r: (r, r.pages[0]))(core._abrir_leitor(fundo))).tokens(core.PADRAO_EXEMPLO)


def test_gera_as_rifas_com_o_numero_novo_ao_lado_das_palavras(tmp_path, fx):
    p = _pdf(tmp_path / "t.pdf", _conteudo("H", "", FORMAS["prefixo e sufixo"]))
    prep = core.preparar(p, fx("digitos_exemplo.pdf"))
    r, = core.gerar(core.Trabalho(saida=tmp_path / "s", nome="R", inicio=37, fim=38), prep)
    assert r.ok and [n[0] for n in numeros_pdf(r.caminho, 4)] == ["0037", "0038"]
    linha = [(c, x) for c, x, y in _letras(r.caminho) if abs(y - 220) < 0.5]
    n, v = next(x for c, x in linha if c == "."), next(x for c, x in linha if c == "V")
    assert all(n < x < v for c, x in linha if c in "037")


def test_a_mensagem_diz_o_que_mudar_em_todas_as_linguas():
    for lg in core.i18n.LINGUAS:
        assert "Canv" in core.i18n.traduzir("err_apagar", lg), lg
