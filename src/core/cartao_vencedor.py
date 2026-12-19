"""B11.4: o cartao do vencedor - uma pagina (A5) com o premio, o numero sorteado e, se se escrever o nome do evento e o
servidor tiver `VERIFICACAO_CHAVE`, o QR de verificacao do bilhete: pronto para mostrar no palco ou na cerimonia.

Liga tres funcionalidades ja existentes, sem logica nova: o sorteio verificavel (`core.sorteio`, que corre no browser e
devolve o numero), o QR de verificacao (`core.qr`, que ja assina o codigo - aqui so se desenham os quadrados que
`qr.modulos()` devolve, com `canvas.rect`, em vez dos operadores PDF em bruto de `qr.ops_pdf`) e as cores da galeria
(`core.galeria.DESENHOS`, reaproveitadas para o fundo e os destaques, tal como no preçário e nos vales).
"""
from __future__ import annotations

import io
from dataclasses import dataclass

from . import galeria, letras
from . import qr as qr_mod
from .motor import ErroRifas

LARGURA, ALTURA = 419.5, 595.3           # A5 (pt), de pe
MARGEM = 24.0
LADO_QR = 110.0
MAX_PREMIO, MAX_EVENTO = 60, 40


@dataclass(frozen=True)
class Pedido:
    premio: str
    numero: str
    desenho: str = "bosque"
    evento: str = ""                     # nome do evento (so letras ASCII, numeros, espaco, hifen; `qr.evento_limpo`)
    qr: qr_mod.Qr | None = None           # so com `evento` preenchido e `VERIFICACAO_CHAVE` configurada no servidor


def validar(p: Pedido) -> None:
    """ErroRifas se o premio ou o numero nao servem, se o evento e longo demais ou se falta alguma letra (como a galeria)."""
    premio, numero, evento = p.premio.strip(), p.numero.strip(), p.evento.strip()
    if not premio or len(premio) > MAX_PREMIO:
        raise ErroRifas("err_cartao_premio", max=MAX_PREMIO)
    if not numero.isdigit() or len(numero) > 12:
        raise ErroRifas("err_cartao_numero")
    if len(evento) > MAX_EVENTO:
        raise ErroRifas("err_cartao_evento", max=MAX_EVENTO)
    falta = letras.em_falta(premio) or letras.em_falta(evento)
    if falta:
        raise ErroRifas("err_cartao_texto", car=falta)


def _tamanho_que_cabe(texto: str, negrito: bool, tamanho: float, maximo: float, minimo: float) -> float:
    while tamanho > minimo and letras.largura(texto, negrito, tamanho) > maximo:
        tamanho -= 0.5
    return tamanho


def _desenhar_qr(c, matriz: list, x: float, y: float, lado: float, silencio: int = 3) -> None:
    """Os quadrados escuros do QR (a mesma geometria de `qr.ops_pdf`, mas com `canvas.rect` em vez de operadores PDF em bruto)."""
    n = len(matriz)
    m = lado / (n + 2 * silencio)
    c.setFillColorRGB(1, 1, 1)
    c.rect(x, y, lado, lado, stroke=0, fill=1)
    c.setFillColorRGB(0, 0, 0)
    for r, linha in enumerate(matriz):
        yy = y + lado - (silencio + r + 1) * m
        col = 0
        while col < n:
            if linha[col]:
                fim = col
                while fim + 1 < n and linha[fim + 1]:
                    fim += 1
                c.rect(x + (silencio + col) * m, yy, (fim - col + 1) * m, m, stroke=0, fill=1)
                col = fim + 1
            else:
                col += 1


def gerar(p: Pedido, rotulo_premio: str = "", rotulo_numero: str = "") -> bytes:
    """O PDF de 1 pagina do cartao. `rotulo_premio`/`rotulo_numero`: as legendas ja traduzidas por cima de cada campo."""
    from reportlab.pdfgen import canvas
    validar(p)
    letras.registar()
    d = galeria.POR_ID.get(p.desenho) or galeria.POR_ID["bosque"]
    premio, numero, evento = p.premio.strip(), p.numero.strip(), p.evento.strip()
    saida = io.BytesIO()
    c = canvas.Canvas(saida, pagesize=(LARGURA, ALTURA), pageCompression=1, invariant=1)
    c.setTitle(premio)
    c.setFillColorRGB(*d.papel)
    c.rect(0, 0, LARGURA, ALTURA, stroke=0, fill=1)
    c.setStrokeColorRGB(*d.principal)
    c.setLineWidth(3)
    c.roundRect(MARGEM, MARGEM, LARGURA - 2 * MARGEM, ALTURA - 2 * MARGEM, 14, stroke=1, fill=0)

    y = ALTURA - MARGEM - 64
    if rotulo_premio:
        c.setFillColorRGB(*d.destaque)
        c.setFont("Vera", 12)
        c.drawCentredString(LARGURA / 2, y, rotulo_premio.upper())
        y -= 28
    c.setFillColorRGB(*d.principal)
    fonte_premio = letras.fonte(premio, negrito=True)
    tamanho_premio = _tamanho_que_cabe(premio, True, 30, LARGURA - 2 * MARGEM - 24, 14)
    c.setFont(fonte_premio, tamanho_premio)
    c.drawCentredString(LARGURA / 2, y, premio)

    y -= tamanho_premio + 56
    if rotulo_numero:
        c.setFillColorRGB(*d.destaque)
        c.setFont("Vera", 12)
        c.drawCentredString(LARGURA / 2, y, rotulo_numero.upper())
        y -= 50
    c.setFillColorRGB(*d.principal)
    c.setFont("VeraBd", 64)
    c.drawCentredString(LARGURA / 2, y, numero)

    if evento:
        c.setFillColorRGB(*d.destaque)
        c.setFont(letras.fonte(evento), 11)
        c.drawCentredString(LARGURA / 2, MARGEM + (LADO_QR + 36 if p.qr is not None else 20), evento)
    if evento and p.qr is not None:
        texto_qr = qr_mod.url(p.qr, "", numero)
        _desenhar_qr(c, qr_mod.modulos(texto_qr), (LARGURA - LADO_QR) / 2, MARGEM + 16, LADO_QR)

    c.showPage()
    c.save()
    return saida.getvalue()
