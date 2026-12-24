"""A cartela de 100 números (issue #371): uma só folha A4 com 100 quadrados (00 a 99 ou 1 a 100), para a rifa pequena que se faz sem bilhetes. Cada
quadrado tem o número num canto e o resto livre para escrever à mão o nome de quem ficou com ele; por cima, o título, o prémio, o preço e a data do
sorteio, todos opcionais (o que está vazio não se imprime; sem nada, o cimo da folha fica em branco para se escrever à mão).

Os quadrados têm sempre 19 × 23,4 mm: por baixo do número sobram 19 × 20 mm, que é o que uma pessoa precisa para escrever um nome. Quem cede é o
cabeçalho: os textos quebram em linhas e encolhem até caberem no espaço deles, e nunca são cortados. Cada texto escolhe a sua letra (`core.letras`); as
legendas («Prémio», «Preço por número»…) saem em inglês quando não há letra para a língua (hindi), como nas outras ferramentas. **Nada se guarda.**"""
from __future__ import annotations

import io
from dataclasses import dataclass

from . import i18n, letras, moeda, pedido
from .motor import ErroRifas

MM = 72 / 25.4
LARGURA, ALTURA = 210 * MM, 297 * MM
MARGEM = 10 * MM                                     # o que qualquer impressora de casa consegue imprimir
COLUNAS, LINHAS = 10, 10
QUADRADO_L, QUADRADO_A = 19 * MM, 23.4 * MM
LETRA_NUMERO, FOLGA_NUMERO = 9.0, 1 * MM             # o número, no canto de cima à esquerda
INICIOS = (0, 1)                                     # o primeiro número: 0 (00 a 99) ou 1 (1 a 100)
MAX_TITULO, MAX_PREMIO, MAX_PRECO, MAX_DATA = 60, 120, 20, 60
TITULO_PT, TEXTO_PT = 26.0, 14.0                     # os maiores tamanhos de letra do cabeçalho
ENTRELINHA, ESCALA_MIN, PASSO_ESCALA = 1.22, 0.3, 0.02
_CABECALHO = ALTURA - 2 * MARGEM - LINHAS * QUADRADO_A - 3 * MM      # a altura do cabeçalho, com uma folga por cima da grelha
_PRETO, _CINZA = (0.08, 0.08, 0.08), (0.35, 0.35, 0.35)


@dataclass(frozen=True)
class Cartela:
    titulo: str = ""
    premio: str = ""
    preco: str = ""                    # como a pessoa o escreve («1,50», «R$ 2»): lê-se com `pedido.ler_preco`, na língua do pedido
    data: str = ""                     # texto livre («12 de julho, 21h»)
    inicio: int = 0


def intervalo(c: Cartela) -> tuple[int, int]:
    """O primeiro e o último número: o que o sorteio recebe."""
    return c.inicio, c.inicio + COLUNAS * LINHAS - 1


def numeros(c: Cartela) -> list[str]:
    """Os 100 números como se escrevem nos quadrados: «00»…«99» ou «1»…«100»."""
    de, ate = intervalo(c)
    return [f"{n:02d}" if de == 0 else str(n) for n in range(de, ate + 1)]


def validar(c: Cartela, lingua: str) -> None:
    """`ErroRifas`: `err_cartela_texto` (comprido demais ou letra que o PDF não tem) ou `web_calc_valor_invalido` (o preço não se percebe)."""
    if c.inicio not in INICIOS:
        raise ErroRifas("err_cartela_texto", car="?")
    for texto, maximo in ((c.titulo, MAX_TITULO), (c.premio, MAX_PREMIO), (c.preco, MAX_PRECO), (c.data, MAX_DATA)):
        falta = texto[:14] + "…" if len(texto) > maximo else letras.em_falta(texto)
        if falta:
            raise ErroRifas("err_cartela_texto", car=falta)
    pedido.ler_preco(c.preco, lingua)


# ------------------------------------------------------------------ o cabeçalho
def _rotulo(chave: str, lingua: str) -> str:
    """A legenda com os dois pontos à maneira da língua; em inglês se não há letra para ela."""
    texto = i18n.traduzir(chave, lingua)
    if letras.em_falta(texto):
        return i18n.traduzir(chave, "en") + ":"
    return texto + {"fr": " :", "zh": "：", "ja": "："}.get(lingua, ":")


def _partir(trocos: list, tamanho: float, largura: float) -> list[list]:
    """Os troços (texto, negrito, cor) em linhas que cabem em `largura`, partidos entre palavras; uma palavra maior do que a linha (chinês e japonês não
    têm espaços) parte-se a meio. Cada linha é uma lista de [texto, letra, cor]; troços seguidos separam-se por um espaço."""
    from reportlab.pdfbase.pdfmetrics import stringWidth
    linhas, usado = [[]], 0.0

    def juntar(texto: str, letra: str, cor) -> None:
        nonlocal usado
        if linhas[-1] and linhas[-1][-1][1:] == [letra, cor]:
            linhas[-1][-1][0] += texto
        else:
            linhas[-1].append([texto, letra, cor])
        usado += stringWidth(texto, letra, tamanho)

    for texto, negrito, cor in trocos:
        letra = letras.fonte(texto, negrito)
        for palavra in texto.split():
            if usado and usado + stringWidth(" " + palavra, letra, tamanho) <= largura:
                juntar(" " + palavra, letra, cor)
                continue
            if stringWidth(palavra, letra, tamanho) <= largura:
                if usado:
                    linhas.append([])
                    usado = 0.0
                juntar(palavra, letra, cor)
                continue
            if usado:
                juntar(" ", letra, cor)
            for c in palavra:
                if usado and usado + stringWidth(c, letra, tamanho) > largura:
                    linhas.append([])
                    usado = 0.0
                juntar(c, letra, cor)
    return [linha for linha in linhas if linha]


def _paragrafos(c: Cartela, lingua: str, largura: float) -> list[tuple[list, float]]:
    """O que há a escrever, de cima para baixo: (troços, tamanho da letra). O preço e a data ficam na mesma linha quando cabem os dois."""
    saida = []
    if c.titulo.strip():
        saida.append(([(c.titulo, True, _PRETO)], TITULO_PT))
    if c.premio.strip():
        saida.append(([(_rotulo("web_cartao_premio", lingua), False, _CINZA), (c.premio, True, _PRETO)], TEXTO_PT))
    detalhes = []
    preco = pedido.ler_preco(c.preco, lingua)
    if preco:
        detalhes.append([(_rotulo("web_cartela_preco", lingua), False, _CINZA), (moeda.formatar(*preco, lingua), True, _PRETO)])
    if c.data.strip():
        detalhes.append([(_rotulo("web_galeria_data", lingua), False, _CINZA), (c.data, True, _PRETO)])
    if len(detalhes) == 2:
        juntos = [*detalhes[0], ("·", False, _CINZA), *detalhes[1]]
        if len(_partir(juntos, TEXTO_PT, largura)) == 1:
            detalhes = [juntos]
    return saida + [(d, TEXTO_PT) for d in detalhes]


def _cabecalho(cv, c: Cartela, lingua: str) -> None:
    """Os textos centrados no espaço por cima da grelha, com a maior escala em que cabem todos."""
    largura = LARGURA - 2 * MARGEM
    paragrafos = _paragrafos(c, lingua, largura)
    escala = 1.0
    while True:
        linhas = [(linha, pt * escala) for trocos, pt in paragrafos for linha in _partir(trocos, pt * escala, largura)]
        altura = sum(tamanho * ENTRELINHA for _, tamanho in linhas)
        if altura <= _CABECALHO or escala <= ESCALA_MIN:
            break
        escala = round(escala - PASSO_ESCALA, 4)
    from reportlab.pdfbase.pdfmetrics import stringWidth
    y = ALTURA - MARGEM - (_CABECALHO - altura) / 2
    for linha, tamanho in linhas:
        x = (LARGURA - sum(stringWidth(texto, letra, tamanho) for texto, letra, _ in linha)) / 2
        for texto, letra, cor in linha:
            cv.setFillColorRGB(*cor)
            cv.setFont(letra, tamanho)
            cv.drawString(x, y - tamanho, texto)
            x += stringWidth(texto, letra, tamanho)
        y -= tamanho * ENTRELINHA


# ------------------------------------------------------------------ a folha
def criar_pdf(c: Cartela, lingua: str) -> bytes:
    """O PDF da cartela (1 página A4). Levanta `ErroRifas` se algo não serve (ver `validar`)."""
    letras.registar()
    validar(c, lingua)
    from reportlab.pdfgen import canvas
    saida = io.BytesIO()
    cv = canvas.Canvas(saida, pagesize=(LARGURA, ALTURA), pageCompression=1, invariant=1)
    cv.setTitle(c.titulo.strip() or i18n.traduzir("web_cartela_titulo", lingua))
    _cabecalho(cv, c, lingua)
    x0, y0, x1, y1 = MARGEM, MARGEM, MARGEM + COLUNAS * QUADRADO_L, MARGEM + LINHAS * QUADRADO_A
    cv.setStrokeColorRGB(0.3, 0.3, 0.3)
    cv.setLineWidth(0.7)
    cv.grid([x0 + i * QUADRADO_L for i in range(COLUNAS + 1)], [y0 + i * QUADRADO_A for i in range(LINHAS + 1)])
    cv.setLineWidth(1.4)
    cv.rect(x0, y0, x1 - x0, y1 - y0)
    cv.setFillColorRGB(*_PRETO)
    cv.setFont("VeraBd", LETRA_NUMERO)
    for i, numero in enumerate(numeros(c)):
        linha, coluna = divmod(i, COLUNAS)
        cv.drawString(x0 + coluna * QUADRADO_L + FOLGA_NUMERO, y1 - linha * QUADRADO_A - FOLGA_NUMERO - LETRA_NUMERO * 0.73, numero)
    cv.showPage()
    cv.save()
    return saida.getvalue()


def de_dict(d: dict) -> Cartela:
    """A `Cartela` do JSON do site (ou das caixas da app Windows): `titulo`, `premio`, `preco`, `data` e `inicio` (0 ou 1)."""
    if not isinstance(d, dict):
        raise ErroRifas("err_cartela_texto", car="?")
    textos = {k: d.get(k) or "" for k in ("titulo", "premio", "preco", "data")}
    inicio = d.get("inicio", 0)
    if not all(isinstance(v, str) for v in textos.values()) or isinstance(inicio, bool) or inicio not in INICIOS:
        raise ErroRifas("err_cartela_texto", car="?")
    return Cartela(**{k: v.strip() for k, v in textos.items()}, inicio=inicio)
