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

from . import galeria, letras, pedido
from . import qr as qr_mod
from .motor import ErroRifas

LARGURA, ALTURA = 419.5, 595.3           # A5 (pt), de pe
MARGEM = 24.0
LADO_QR = 110.0
MAX_PREMIO, MAX_EVENTO = 60, 40
LARGURA_TEXTO = LARGURA - 2 * MARGEM - 24  # dentro da moldura, com folga dos dois lados
PREMIO_MAX, PREMIO_MIN, PREMIO_LINHAS = 30.0, 14.0, 3
ENTRELINHA = 1.2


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
    if pedido.inteiro_ou_nada(numero) is None:
        raise ErroRifas("err_cartao_numero")
    if len(evento) > MAX_EVENTO:
        raise ErroRifas("err_cartao_evento", max=MAX_EVENTO)
    falta = letras.em_falta(premio) or letras.em_falta(evento)
    if falta:
        raise ErroRifas("err_cartao_texto", car=falta)


def _tamanho_que_cabe(texto: str, fonte: str, tamanho: float, maximo: float) -> float:
    """O tamanho pedido ou, se o texto passar de `maximo`, o que o faz caber a justa (a largura e proporcional ao tamanho)."""
    from reportlab.pdfbase import pdfmetrics
    largura = pdfmetrics.stringWidth(texto, fonte, tamanho)
    return tamanho if largura <= maximo else tamanho * maximo / largura


def _partir(texto: str, fonte: str, tamanho: float, maximo: float, cortar: bool) -> list[str] | None:
    """O texto em linhas que cabem em `maximo`, partido entre palavras. Uma palavra que sozinha nao cabe: com `cortar` parte-se a
    meio (chines e japones nao tem espacos); sem ele devolve None."""
    from reportlab.pdfbase import pdfmetrics

    def cabe(x: str) -> bool:
        return pdfmetrics.stringWidth(x, fonte, tamanho) <= maximo

    linhas, atual = [], ""
    for palavra in texto.split():
        junto = f"{atual} {palavra}" if atual else palavra
        if cabe(junto):
            atual = junto
            continue
        if atual and (cabe(palavra) or not cortar):
            linhas.append(atual)
            atual = ""
        if cabe(palavra):
            atual = palavra
        elif not cortar:
            return None
        else:
            atual += " " if atual else ""
            for letra in palavra:
                if not cabe(atual + letra):
                    linhas.append(atual.rstrip())
                    atual = ""
                atual += letra
    return [*linhas, atual] if atual else linhas


def _linhas_do_premio(premio: str, fonte: str) -> tuple[list[str], float]:
    """O premio com a maior letra (de `PREMIO_MAX` a `PREMIO_MIN`) em que cabe em `PREMIO_LINHAS` linhas, equilibradas: mostra-se no
    palco. So se parte uma palavra a meio quando nem na letra mais pequena cabe inteira."""
    for cortar in (False, True):
        tamanho = PREMIO_MAX
        while tamanho >= PREMIO_MIN:
            linhas = _partir(premio, fonte, tamanho, LARGURA_TEXTO, cortar)
            if linhas and len(linhas) <= PREMIO_LINHAS:
                maximo = LARGURA_TEXTO                    # aperta-se a largura enquanto der o mesmo numero de linhas: nenhuma fica quase vazia
                while maximo > LARGURA_TEXTO / 3:
                    maximo -= 8
                    novas = _partir(premio, fonte, tamanho, maximo, cortar)
                    if not novas or len(novas) > len(linhas):
                        break
                    linhas = novas
                return linhas, tamanho
            tamanho -= 0.5
    return [premio], _tamanho_que_cabe(premio, fonte, PREMIO_MIN, LARGURA_TEXTO)      # so se nem partido couber (nao ha caso conhecido)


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


def _legenda(c, texto: str, y: float) -> None:
    """A legenda por cima do premio ou do numero, em maiusculas, na letra que a sabe escrever."""
    texto = texto.upper()
    fonte = letras.fonte(texto)
    c.setFont(fonte, _tamanho_que_cabe(texto, fonte, 12, LARGURA_TEXTO))
    c.drawCentredString(LARGURA / 2, y, texto)


def gerar(p: Pedido, rotulo_premio: str = "", rotulo_numero: str = "") -> bytes:
    """O PDF de 1 pagina do cartao. `rotulo_premio`/`rotulo_numero`: as legendas ja traduzidas por cima de cada campo (`letras.rotulo`)."""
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
        _legenda(c, rotulo_premio, y)
        y -= 34
    c.setFillColorRGB(*d.principal)
    fonte_premio = letras.fonte(premio, negrito=True)
    linhas, tamanho_premio = _linhas_do_premio(premio, fonte_premio)
    c.setFont(fonte_premio, tamanho_premio)
    for i, linha in enumerate(linhas):
        if i:
            y -= tamanho_premio * ENTRELINHA
        c.drawCentredString(LARGURA / 2, y, linha)

    y -= tamanho_premio + 56
    if rotulo_numero:
        c.setFillColorRGB(*d.destaque)
        _legenda(c, rotulo_numero, y)
        y -= 58
    c.setFillColorRGB(*d.principal)
    c.setFont("VeraBd", _tamanho_que_cabe(numero, "VeraBd", 64, LARGURA_TEXTO))
    c.drawCentredString(LARGURA / 2, y, numero)

    if evento:
        c.setFillColorRGB(*d.destaque)
        c.setFont(letras.fonte(evento), _tamanho_que_cabe(evento, letras.fonte(evento), 11, LARGURA_TEXTO))
        c.drawCentredString(LARGURA / 2, MARGEM + (LADO_QR + 36 if p.qr is not None else 20), evento)
    if evento and p.qr is not None:
        texto_qr = qr_mod.url(p.qr, "", numero)
        _desenhar_qr(c, qr_mod.modulos(texto_qr), (LARGURA - LADO_QR) / 2, MARGEM + 16, LADO_QR)

    c.showPage()
    c.save()
    return saida.getvalue()
