"""#505: folhas de cartoes ja picotadas (a venda), o desvio da impressora e a pagina de teste.

Os formatos identificam-se pelas medidas, sem marcas. Cada medida vem do modelo Word que o fabricante publica (lido a 2026-12-31; o URL fica
junto ao formato): tamanho da pagina, margens, larguras das colunas e alturas das linhas do documento. Um formato que nao se confirme assim nao entra.

A rifa do modelo e posta ao meio de cada cartao, reduzida ou ampliada (e rodada 90 graus se assim ficar maior) ate caber nele. O desvio corrige a
impressora: milimetros para a direita e para baixo, medidos na pagina que se imprime, iguais na frente e no verso (a impressora e a mesma e o erro
dela nao depende do lado da folha).
"""
from __future__ import annotations

import io
import re
from dataclasses import dataclass

from . import moeda
from .i18n import t, traduzir
from .motor import MM, PAPEIS, Disposicao, ErroRifas, InfoTemplate

DESVIO_MAX_MM = 10
_POL = 25.4


@dataclass(frozen=True)
class Formato:
    id: str
    papel: str            # chave de motor.PAPEIS
    deitada: bool         # a folha imprime-se ao baixo
    colunas: int
    linhas: int
    largura: float        # do cartao, mm
    altura: float
    esquerda: float       # margem da folha ate ao 1.o cartao, mm
    topo: float
    intervalo: float = 0.0    # entre colunas, mm (entre linhas nao ha)
    talao: float = 0.0    # picotado de talao dentro do cartao, mm a contar da borda direita (0 = nao tem)

    @property
    def n(self) -> int:
        return self.colunas * self.linhas

    @property
    def pagina(self) -> tuple:
        """(largura, altura) da pagina em pt."""
        w, h = PAPEIS[self.papel]
        return (h, w) if self.deitada else (w, h)

    def cartoes(self) -> list:
        """[(x, y)] do canto superior esquerdo de cada cartao em pt, linha a linha (y para baixo)."""
        return [((self.esquerda + c * (self.largura + self.intervalo)) * MM, (self.topo + l * self.altura) * MM)
                for l in range(self.linhas) for c in range(self.colunas)]


FORMATOS = {f.id: f for f in (
    # A4 ao alto, 2 x 5 cartoes de 85 x 54 mm; margens 15 (lados) e 13,5 (cima e baixo), 10 entre colunas
    # https://www.avery.co.uk/sites/avery.co.uk/files/avery_importer/template/files/Avery_C32011_WordTemplate.doc
    Formato("a4-85x54", "A4", False, 2, 5, 85.0, 54.0, 15.0, 13.5, intervalo=10.0),
    # A4 ao baixo, 2 x 2 cartoes de um quarto de folha (o modelo Word usa 148,5 x 105), sem margens
    # https://www.avery-zweckform.com/sites/default/files/avery_importer/template/files/Avery_template_C32252.doc
    Formato("a4-148x105", "A4", True, 2, 2, 148.5, 105.0, 0.0, 0.0),
    # Letter ao baixo, 2 x 5 bilhetes de 5,5 x 1,7 pol (139,7 x 43,2 mm), sem margens, com talao de 1,5 pol a direita
    # modelo «Avery16154TicketsWithTearAwayStubs.doc» de https://www.avery.ca/en/avery-tickets-with-tear-away-stubs-stub-on-right-16154-template-n.html
    # e medidas do talao em https://www.avery.com/help/article/16154-ticket-and-ticket-stub-dimension
    Formato("carta-140x43", "Letter", True, 2, 5, 5.5 * _POL, 1.7 * _POL, 0.0, 0.0, talao=1.5 * _POL),
    # Letter ao baixo, 5 x 2 cartoes ao alto de 2 x 3,5 pol (50,8 x 88,9 mm); margens 0,5 (lados) e 0,75 pol (cima e baixo)
    # modelo Word de https://www.avery.ca/en/avery-two-sided-business-cards-tall-5371-template-n.html
    Formato("carta-51x89", "Letter", True, 5, 2, 2 * _POL, 3.5 * _POL, 0.5 * _POL, 0.75 * _POL),
)}


def formato(id_: str) -> Formato:
    try:
        return FORMATOS[id_]
    except KeyError:
        raise ErroRifas("err_picotada") from None


def medida(mm: float):
    """A medida como se escreve: inteira se e inteira («85»), senao com uma casa («148,5», na lingua do texto)."""
    v = round(mm, 1)
    return int(v) if v == int(v) else v


def rotulo(id_: str) -> str:
    """O formato como aparece na lista, na lingua em vigor (o site monta o mesmo texto em `formulario.PICOTADAS`)."""
    f = formato(id_)
    txt = t("web_picotada_formato", w=medida(f.largura), h=medida(f.altura), n=f.n, papel=f.papel)
    return txt + (" · " + t("web_picotada_talao") if f.talao else "")


def ler_desvio(txt: str) -> float:
    """O desvio em mm escrito pela pessoa (virgula ou ponto; vazio = 0), de -10 a 10; senao `err_desvio`."""
    txt = txt.strip().replace("−", "-")
    if not txt:
        return 0.0
    if re.fullmatch(r"[+-]?[0-9]{1,2}([.,][0-9]{1,2})?", txt):
        v = float(txt.replace(",", "."))
        if abs(v) <= DESVIO_MAX_MM:
            return v
    raise ErroRifas("err_desvio", max=DESVIO_MAX_MM)


def disposicao(info: InfoTemplate, id_: str, desvio_x: float = 0.0, desvio_y: float = 0.0) -> Disposicao:
    """A rifa do modelo (so `info.n_campos == 1`) em cada cartao do formato, com o desvio em mm."""
    f = formato(id_)
    if info.n_campos != 1 or info.celula is None:
        raise ErroRifas("err_folha_varias")
    cel = info.celula
    cw, ch = max(cel.width, 1.0), max(cel.height, 1.0)
    w, h = f.largura * MM, f.altura * MM
    deitada, ao_alto = min(w / cw, h / ch), min(w / ch, h / cw)
    rot, escala = (90, ao_alto) if ao_alto > deitada * 1.0001 else (0, deitada)
    pw, ph = (ch * escala, cw * escala) if rot else (cw * escala, ch * escala)
    pos = [(x + (w - pw) / 2, y + (h - ph) / 2, rot) for x, y in f.cartoes()]
    W, H = f.pagina
    return Disposicao(f.papel, W, H, 0.0, pos, f.n, cel, info.celula_origem,
                      escala=escala, desvio=(desvio_x * MM, desvio_y * MM), formato=id_)


# ------------------------------------------------------------------ a pagina de teste
_REGUA = 10          # mm para cada lado da linha


def _textos(lingua: str, desvio_x: float, desvio_y: float) -> str:
    from . import letras

    def em(lg: str) -> str:
        return "\n".join((traduzir("teste_titulo", lg), traduzir("teste_instrucoes", lg),
                          traduzir("teste_desvio", lg, x=_com_sinal(desvio_x, lg), y=_com_sinal(desvio_y, lg))))
    texto = em(lingua)
    return em("en") if letras.em_falta(texto.replace("\n", " ")) else texto          # hindi: sem letra para o PDF (docs/LETRAS.md)


def _com_sinal(mm: float, lingua: str) -> str:
    """O desvio como se escreve na lingua («-1,5»): `moeda.numero` so sabe de numeros positivos."""
    casas = 0 if mm == int(mm) else 1 if round(mm * 10, 6) == int(mm * 10) else 2
    return ("-" if mm < 0 else "") + moeda.numero(round(abs(mm) * 1000), casas, lingua)


def _regua(c, x: float, y: float, ao_longo_de_x: bool) -> None:
    """Regua de -10 a +10 mm centrada no ponto (x, y) do PDF. O numero onde passa o picotado e o que se soma ao desvio: positivo para a direita
    (regua deitada) ou para baixo (regua de pe)."""
    c.setStrokeGray(0)
    c.setFillGray(0)
    c.setFont("Helvetica", 5.5)
    for k in range(-_REGUA, _REGUA + 1):
        meio = 3.2 * MM if k == 0 else 2.4 * MM if k % 5 == 0 else 1.4 * MM
        c.setLineWidth(0.6 if k == 0 else 0.25)
        if ao_longo_de_x:
            u = x + k * MM
            c.line(u, y - meio, u, y + meio)
            if k % 5 == 0:
                c.drawCentredString(u, y - 3.2 * MM - 5.5, f"{k:+d}" if k else "0")
        else:
            v = y - k * MM
            c.line(x - meio, v, x + meio, v)
            if k % 5 == 0:
                c.drawString(x + 3.2 * MM + 1.5, v - 2, f"{k:+d}" if k else "0")


def pagina_de_teste(id_: str, desvio_x: float, desvio_y: float, lingua: str, verso: bool = False) -> bytes:
    """PDF com os contornos dos cartoes (ja deslocados) e quatro reguas nas linhas de corte interiores; `verso`: uma 2.a pagina igual, para
    confirmar o desvio no lado de tras (as folhas sao simetricas, por isso os cartoes calham nos mesmos sitios)."""
    from reportlab.pdfgen import canvas
    from . import verso as modulo_verso

    f = formato(id_)
    W, H = f.pagina
    w, h = f.largura * MM, f.altura * MM
    dx, dy = desvio_x * MM, desvio_y * MM
    cartoes = [(x + dx, H - y - dy - h) for x, y in f.cartoes()]            # canto inferior esquerdo, coordenadas do PDF
    primeiro, ultimo = cartoes[0], cartoes[-1]
    pad, folga = 3 * MM, (_REGUA + 4) * MM
    caixa = (w - pad - folga, h - pad - folga)                              # o texto, no 2.o cartao, fora das reguas
    arranjo = modulo_verso.arranjar(_textos(lingua, desvio_x, desvio_y), *caixa)

    dados = io.BytesIO()
    c = canvas.Canvas(dados, pagesize=(W, H), invariant=1)
    for _ in range(2 if verso else 1):
        c.setStrokeGray(0.35)
        c.setLineWidth(0.4)
        for x, y in cartoes:
            c.rect(x, y, w, h)
        _regua(c, primeiro[0] + w, primeiro[1] + h / 2, True)               # borda direita do 1.o cartao
        _regua(c, primeiro[0] + w / 2, primeiro[1], False)                  # borda de baixo
        _regua(c, ultimo[0], ultimo[1] + h / 2, True)                       # borda esquerda do ultimo
        _regua(c, ultimo[0] + w / 2, ultimo[1] + h, False)                  # borda de cima
        ox, oy = cartoes[1][0] + folga, cartoes[1][1] + folga
        c.setFillGray(0)
        for tx, ty, tamanho, pecas in modulo_verso.textos_do_arranjo(arranjo):
            t = c.beginText(ox + tx, oy + ty)
            for texto, fonte in pecas:
                t.setFont(fonte, tamanho)
                t.textOut(texto)
            c.drawText(t)
        c.showPage()
    c.save()
    return dados.getvalue()
