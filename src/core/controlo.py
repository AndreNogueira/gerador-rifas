"""M2: a lista de bilhetes em CSV e a folha de controlo de vendas imprimivel (PDF), sem web e sem template.

Quem vende rifas precisa de saber quem ficou com que numero e se ja pagou: o CSV abre-se no Excel/Calc e a folha imprime-se e
preenche-se a caneta. Ambos saem dos mesmos bilhetes que os PDFs das rifas (`series.bilhetes`): prefixos, series e numeros saltados incluidos.
A folha usa a Helvetica do PDF (WinAnsi), que nao precisa de ir la dentro; se o nome da rifa ou a lingua tem letras fora dela (grego,
russo, chines, polaco...), o titulo e os cabecalhos escrevem-se com as de `core/letras.py`, cortadas as que se usam e uma so vez por
ficheiro. Hindi, arabe e hebraico nao tem letra: os textos saem em ingles e o nome fica fora do titulo, nunca com «?».
O CSV e UTF-8 com BOM e serve qualquer lingua.
"""
from __future__ import annotations

import csv
import io
import unicodedata

from pypdf import PdfReader, PdfWriter
from pypdf.generic import ArrayObject, DecodedStreamObject, DictionaryObject, FloatObject, NameObject

A4 = (595.276, 841.89)
MARGEM = 36.0
ALTURA_LINHA = 20.0
LINHAS_POR_PAGINA = 36
_LARGURAS = (100.0, 200.0, 150.0, A4[0] - 2 * MARGEM - 450.0)       # numero, nome, contacto, pago
_TITULO_MAX = 70                                                    # carateres do nome da rifa que se tentam escrever
_TITULO_TAMANHO, _TITULO_MINIMO = 14.0, 9.0                         # a letra do titulo, que encolhe para caber
_LARGURA_TITULO = A4[0] - 2 * MARGEM - 50.0                         # ate ao «n / N»
_CABECALHO_TAMANHO = 9.0
_MARCAS_DE_EMOJI = "\ufe0e\ufe0f\u20e3"                              # «2️⃣» = 2 + duas marcas: fica o 2


def csv_da_lista(bilhetes: list, cabecalhos: tuple) -> bytes:
    """`bilhetes` = [(serie, numero)]; `cabecalhos` = (Serie, Numero, Nome, Contacto, Pago). UTF-8 com BOM, separado por «;»
    (o que o Excel em portugues e noutras linguas europeias espera) e com as colunas em branco para preencher."""
    saida = io.StringIO()
    escritor = csv.writer(saida, delimiter=";", lineterminator="\r\n")
    escritor.writerow(cabecalhos)
    for serie, numero in bilhetes:
        escritor.writerow([_sem_formulas(serie), _sem_formulas(numero), "", "", ""])
    return ("﻿" + saida.getvalue()).encode("utf-8")


def _sem_formulas(texto: str) -> str:
    """Uma folha de calculo executa o que comeca por = + - @ : o prefixo «-» (permitido) nao pode virar uma formula."""
    return "'" + texto if texto[:1] in ("=", "+", "-", "@", "\t", "\r") else texto


def texto_cabe(*textos: str) -> bool:
    """Se todos estes textos se escrevem com a Helvetica do PDF (WinAnsi, a codificacao do Windows em Europa Ocidental)."""
    try:
        for t in textos:
            t.encode("cp1252")
        return True
    except UnicodeEncodeError:
        return False


def _pdf_texto(texto: str) -> str:
    """Um texto da Helvetica (ver `texto_cabe`) como cadeia literal de PDF."""
    seguro = texto.encode("cp1252", "replace").decode("latin-1")
    return "(" + seguro.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)") + ")"


def _nome_que_se_escreve(nome: str) -> str:
    """O nome da rifa como pode ir para o titulo. Os simbolos sem letra (emojis) e os carateres invisiveis saem; se falta uma letra a serio
    (hindi, arabe, hebraico...) devolve «»: um nome com letras a menos seria outro nome."""
    from . import letras
    nome = " ".join(unicodedata.normalize("NFC", nome).split())             # NFC: «o» + acento solto, como o macOS escreve, e uma letra so
    if texto_cabe(nome) and nome.isprintable():
        return nome
    limpo = ""
    for c in nome:
        if c == " " or c.isprintable() and (texto_cabe(c) or not letras.em_falta(c)):
            limpo += c
        elif not (unicodedata.category(c)[0] in "CSZ" or c in _MARCAS_DE_EMOJI):
            return ""
    limpo = " ".join(limpo.split())
    return limpo if texto_cabe(limpo) or not letras.em_falta(limpo) else ""


def _letra_para(textos: list):
    """texto -> nome da letra (negrito) com que o escrever: a Helvetica se os textos todos cabem nela; senao uma de `core/letras.py`, a mesma
    para todos quando ha uma que os tenha todos."""
    from . import letras
    if texto_cabe(*textos):
        return lambda texto: "Helvetica-Bold"
    juntos = "".join(textos)
    comum = letras.familia(juntos) is not None
    return lambda texto: letras.fonte(juntos if comum else texto, negrito=True)


def _titulo_que_cabe(nome: str, titulo: str, letra) -> tuple[list, float]:
    """([(texto, letra)], tamanho) do titulo «nome: titulo» a caber antes do «n / N»: primeiro encolhe a letra, depois corta o nome com «…»."""
    from reportlab.pdfbase.pdfmetrics import stringWidth
    def pecas(n):
        return ([(n, letra(n)), (": " + titulo, letra(titulo))] if n else [(titulo, letra(titulo))])

    def largura(n):                                                         # a 1 pt
        return sum(stringWidth(t, f, 1000) for t, f in pecas(n)) / 1000
    cortado = nome[:_TITULO_MAX].rstrip()
    nome = cortado + "…" if len(nome) > _TITULO_MAX else nome
    while cortado and largura(nome) * _TITULO_MINIMO > _LARGURA_TITULO:
        cortado = cortado[:-1].rstrip()
        nome = cortado + "…" if cortado else ""
    return pecas(nome), min(_TITULO_TAMANHO, _LARGURA_TITULO / max(largura(nome), 1e-6))


def _tamanho_do_cabecalho(texto: str, fonte: str, coluna: float) -> float:
    from reportlab.pdfbase.pdfmetrics import stringWidth
    return min(_CABECALHO_TAMANHO, (coluna - 8) / max(stringWidth(texto, fonte, 1), 1e-6))


def _f(v: float) -> str:
    return f"{v:.2f}".rstrip("0").rstrip(".") if v else "0"


def _colunas() -> list:
    x = [MARGEM]
    for w in _LARGURAS:
        x.append(x[-1] + w)
    return x


_TOPO_TABELA = A4[1] - 62.0


def _textos_fixos(pecas: list, tamanho: float, cabecalhos: tuple, letra) -> list:
    """O que se repete em todas as paginas: [(x, y, tamanho, [(texto, letra)])] do titulo e dos cabecalhos das colunas."""
    return [(MARGEM, A4[1] - 42, tamanho, pecas)] + [
        (x + 5, _TOPO_TABELA - ALTURA_LINHA + 6, _tamanho_do_cabecalho(cab, letra(cab), w), [(cab, letra(cab))])
        for x, w, cab in zip(_colunas(), _LARGURAS, cabecalhos)]


def _textos_embebidos(w: PdfWriter, textos: list):
    """`_textos_fixos` num «form XObject» com as letras la dentro (so os carateres usados): entra uma vez no ficheiro e cada pagina so o chama,
    por isso o tamanho nao depende do numero de paginas."""
    from reportlab.pdfgen import canvas
    dados = io.BytesIO()
    c = canvas.Canvas(dados, pagesize=A4, invariant=1)
    for x, y, tamanho, pecas in textos:
        t = c.beginText(x, y)
        for texto, fonte in pecas:
            t.setFont(fonte, tamanho)
            t.textOut(texto)
        c.drawText(t)
    c.showPage()
    c.save()
    pagina = PdfReader(io.BytesIO(dados.getvalue())).pages[0]
    form = DecodedStreamObject()
    form.set_data(pagina.get_contents().get_data())
    form = form.flate_encode()
    form.update({NameObject("/Type"): NameObject("/XObject"), NameObject("/Subtype"): NameObject("/Form"),
                 NameObject("/BBox"): ArrayObject([FloatObject(v) for v in (0, 0, *A4)]),
                 NameObject("/Resources"): pagina["/Resources"].clone(w)})
    return w._add_object(form)


def _pagina(numeros: list, textos: list, embebidos: bool, n: int, total: int) -> bytes:
    largura, altura = A4
    x = _colunas()
    fundo = _TOPO_TABELA - ALTURA_LINHA - LINHAS_POR_PAGINA * ALTURA_LINHA

    def escrever(bloco) -> str:
        bx, by, tamanho, pecas = bloco
        return f"BT /FB {_f(tamanho)} Tf {_f(bx)} {_f(by)} Td {_pdf_texto(''.join(t for t, _ in pecas))} Tj ET"
    ops = [] if embebidos else [escrever(textos[0])]
    ops += [f"BT /F 9 Tf {_f(largura - MARGEM - 40)} {_f(altura - 42)} Td {_pdf_texto(f'{n} / {total}')} Tj ET",
            f"0.9 g {_f(MARGEM)} {_f(_TOPO_TABELA - ALTURA_LINHA)} {_f(sum(_LARGURAS))} {_f(ALTURA_LINHA)} re f 0 g",
            "0.5 w"]
    ops += ["q /Textos Do Q"] if embebidos else [escrever(bloco) for bloco in textos[1:]]
    for k in range(LINHAS_POR_PAGINA + 1):                                        # linhas horizontais (a 1.a e a do cabecalho)
        y = _TOPO_TABELA - ALTURA_LINHA - k * ALTURA_LINHA
        ops.append(f"{_f(MARGEM)} {_f(y)} m {_f(x[-1])} {_f(y)} l S")
    ops.append(f"{_f(MARGEM)} {_f(_TOPO_TABELA)} m {_f(x[-1])} {_f(_TOPO_TABELA)} l S")
    for cx in x:                                                                  # linhas verticais
        ops.append(f"{_f(cx)} {_f(_TOPO_TABELA)} m {_f(cx)} {_f(fundo)} l S")
    for k, numero in enumerate(numeros):
        y = _TOPO_TABELA - ALTURA_LINHA - (k + 1) * ALTURA_LINHA
        ops.append(f"BT /F 10 Tf {_f(x[0] + 5)} {_f(y + 6)} Td {_pdf_texto(numero)} Tj ET")
        ops.append(f"{_f(x[3] + _LARGURAS[3] / 2 - 5)} {_f(y + 5)} 10 10 re S")      # a caixa de «pago»
    return "\n".join(ops).encode("latin-1")


def folha_de_controlo(titulo: str, bilhetes: list, cabecalhos: tuple, nome: str = "") -> bytes:
    """O PDF A4 da folha de controlo: `bilhetes` = [numero formatado] (p.ex. «A-0001»: os prefixos so tem letras de A a Z, `series.ler_prefixos`);
    `cabecalhos` = (Numero, Nome, Contacto, Pago); `nome` = o da rifa, posto antes do titulo se houver letra para ele.
    36 linhas por pagina, com o titulo e «n / N» no topo."""
    nome = _nome_que_se_escreve(nome)
    letra = _letra_para([nome, titulo, *cabecalhos])
    pecas, tamanho = _titulo_que_cabe(nome, titulo, letra)
    textos = _textos_fixos(pecas, tamanho, cabecalhos, letra)
    embebidos = letra(titulo) != "Helvetica-Bold"
    w = PdfWriter()
    fonte = lambda base: DictionaryObject({NameObject("/Type"): NameObject("/Font"), NameObject("/Subtype"): NameObject("/Type1"),   # noqa: E731
                                           NameObject("/BaseFont"): NameObject(base), NameObject("/Encoding"): NameObject("/WinAnsiEncoding")})
    recursos = DictionaryObject({NameObject("/Font"): DictionaryObject({
        NameObject("/F"): w._add_object(fonte("/Helvetica")), NameObject("/FB"): w._add_object(fonte("/Helvetica-Bold"))})})
    if embebidos:
        recursos[NameObject("/XObject")] = DictionaryObject({NameObject("/Textos"): _textos_embebidos(w, textos)})
    recursos = w._add_object(recursos)
    grupos = [bilhetes[i:i + LINHAS_POR_PAGINA] for i in range(0, len(bilhetes), LINHAS_POR_PAGINA)] or [[]]
    for n, grupo in enumerate(grupos, 1):
        pg = w.add_blank_page(width=A4[0], height=A4[1])
        st = DecodedStreamObject()
        st.set_data(_pagina(grupo, textos, embebidos, n, len(grupos)))
        pg[NameObject("/Contents")] = w._add_object(st.flate_encode())
        pg[NameObject("/Resources")] = recursos
    saida = io.BytesIO()
    w.write(saida)
    return saida.getvalue()


def nome_base(nome: str) -> str:
    """O nome (sem caracteres perigosos) para os ficheiros exportados; «rifas» se o utilizador nao escreveu nenhum."""
    from .motor import nome_seguro
    return nome_seguro(nome) or "rifas"


def exportar_csv(tr, bilhetes: list, lingua: str) -> tuple[str, bytes]:
    """(nome do ficheiro, CSV) da lista de bilhetes de `tr`, com os cabecalhos em `lingua`. Serve a webapp e a app Windows."""
    from .i18n import traduzir
    cabecalhos = tuple(traduzir("web_csv_cabecalho", lingua).split(";"))
    return f"{nome_base(tr.nome)}.csv", csv_da_lista(bilhetes, cabecalhos)


def exportar_folha(tr, bilhetes: list, lingua: str) -> tuple[str, bytes]:
    """(nome do ficheiro, PDF) da folha de controlo de vendas de `tr`, na lingua pedida; em ingles so se nao houver letra para ela (hindi)."""
    from . import letras
    from .i18n import traduzir
    for lg in (lingua, "en"):
        cab = traduzir("web_csv_cabecalho", lg).split(";")[1:]              # Numero, Nome, Contacto, Pago (sem a serie: o numero ja a leva)
        titulo = traduzir("web_folha_titulo", lg)
        if texto_cabe(titulo, *cab) or not any(letras.em_falta(x) for x in (titulo, *cab)):
            break
    return f"Controlo - {nome_base(tr.nome)}.pdf", folha_de_controlo(titulo, [n for _, n in bilhetes], tuple(cab), tr.nome)
