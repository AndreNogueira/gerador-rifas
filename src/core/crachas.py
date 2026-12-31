"""Crachás, certificados e marcadores de lugar a partir de uma lista de nomes (issue #514): um só PDF, pronto a imprimir em A4.

- **Crachá:** 10 por folha ao alto (90 × 55 mm), com marcas de corte: o nome da festa na faixa de cima, o nome da pessoa ao meio e uma linha comum em baixo («Voluntário»).
- **Certificado:** 1 por folha A4 deitada: «Certificado», o nome da festa, o nome da pessoa, uma frase editável, a data e o espaço em branco para assinar.
- **Marcador de mesa:** 6 por folha; cada um mede 90 × 90 mm e dobra ao meio (90 × 45 mm): a metade de cima sai virada ao contrário, para se ler dos dois lados.

Um nome comprido **encolhe** (e passa a duas linhas quando assim fica maior), nunca é cortado. Um nome com letras que o PDF não tem (`core/letras.py`) dá um
erro antes de se desenhar, com o **número da linha** e sem o texto. **Nada se guarda:** os nomes só entram no PDF; os erros nunca os repetem."""
from __future__ import annotations

import io
import unicodedata
from dataclasses import dataclass

from . import cartela, i18n, letras
from .motor import ErroRifas

MM = 72 / 25.4
A4 = (210 * MM, 297 * MM)
TIPOS = ("cracha", "certificado", "mesa")
POR_PAGINA = {"cracha": 10, "certificado": 1, "mesa": 6}
CARTOES = {"cracha": (90 * MM, 55 * MM, 2, 5), "mesa": (90 * MM, 90 * MM, 2, 3)}     # (largura, altura, colunas, linhas)
MAX_NOMES, MAX_NOME, MAX_LISTA = 300, 60, 20_000
MAX_EVENTO, MAX_TEXTO, MAX_FRASE, MAX_DATA = 60, 40, 200, 60
LINHAS_NO_ERRO = 8
_AZUL, _PRETO, _CINZA, _GUIA = (0.10, 0.32, 0.55), (0.08, 0.08, 0.08), (0.35, 0.35, 0.35), (0.72, 0.72, 0.72)


@dataclass(frozen=True)
class Lista:
    tipo: str = "cracha"
    nomes: str = ""                  # um nome por linha, como a pessoa os colou
    evento: str = ""                 # o nome da festa (os três desenhos)
    texto: str = ""                  # a linha por baixo do nome (crachá e marcador)
    frase: str = ""                  # certificado; vazia = a frase por omissão, na língua do pedido
    data: str = ""                   # certificado; vazia = fica a linha para escrever à mão


def ler_nomes(texto: str) -> list[tuple[int, str]]:
    """[(número da linha, nome)] das linhas com alguma coisa: espaços e tabulações juntam-se num só e as letras compõem-se (NFC: «e» + acento = «é»)."""
    linhas = unicodedata.normalize("NFC", texto.replace("\ufeff", "")).replace("\r\n", "\n").replace("\r", "\n").split("\n")
    return [(n, " ".join(x.split())) for n, x in enumerate(linhas, 1) if x.split()]


def _numeros_das_linhas(linhas: list[int]) -> str:
    return ", ".join(map(str, linhas[:LINHAS_NO_ERRO])) + ("…" if len(linhas) > LINHAS_NO_ERRO else "")


def validar(x: Lista) -> list[str]:
    """Os nomes a imprimir, ou `ErroRifas`: `err_crachas_vazia`, `_muitos`, `_comprido` e `_letra` (com os números das linhas) ou `_texto` (os outros campos)."""
    if x.tipo not in TIPOS:
        raise ErroRifas("err_crachas_texto")
    for texto, maximo in ((x.evento, MAX_EVENTO), (x.texto, MAX_TEXTO), (x.frase, MAX_FRASE), (x.data, MAX_DATA)):
        if len(texto) > maximo or letras.em_falta(" ".join(texto.split())):
            raise ErroRifas("err_crachas_texto")
    if len(x.nomes) > MAX_LISTA:
        raise ErroRifas("err_crachas_muitos", max=MAX_NOMES)
    nomes = ler_nomes(x.nomes)
    if not nomes:
        raise ErroRifas("err_crachas_vazia")
    if len(nomes) > MAX_NOMES:
        raise ErroRifas("err_crachas_muitos", max=MAX_NOMES)
    compridos = [n for n, nome in nomes if len(nome) > MAX_NOME]
    if compridos:
        raise ErroRifas("err_crachas_comprido", max=MAX_NOME, linhas=_numeros_das_linhas(compridos))
    sem_letra = [n for n, nome in nomes if letras.em_falta(nome)]
    if sem_letra:
        raise ErroRifas("err_crachas_letra", linhas=_numeros_das_linhas(sem_letra))
    return [nome for _, nome in nomes]


# ------------------------------------------------------------------ texto que encolhe
def _tamanho(texto: str, negrito: bool, largura: float, maximo: float) -> float:
    return min(maximo, largura / (letras.largura(texto, negrito, 1.0) or 1.0))


def ajustar_nome(nome: str, largura: float, altura: float, maximo: float) -> tuple[list[str], float]:
    """(linhas, tamanho): o nome numa linha, ou em duas quando numa ficava pequeno e em duas fica maior. Nunca se corta nada."""
    uma = min(_tamanho(nome, True, largura, maximo), altura)
    if uma >= maximo * 0.6:
        return [nome], uma
    # as duas metades mais parecidas, partindo entre palavras (ou entre letras, se não há espaços: chinês, japonês, uma palavra só)
    cortes = [(nome[:i], nome[i + 1:]) for i, c in enumerate(nome) if c == " "] or [(nome[:i], nome[i:]) for i in range(1, len(nome))]
    if not cortes:
        return [nome], uma
    a, b = min(cortes, key=lambda par: max(letras.largura(t, True, 1.0) for t in par))
    duas = min(_tamanho(a, True, largura, maximo), _tamanho(b, True, largura, maximo), altura / 2.3)
    return ([a, b], duas) if duas > uma else ([nome], uma)


def _centrado(cv, texto: str, x: float, y: float, largura: float, maximo: float, negrito: bool = False, cor=_PRETO) -> None:
    if not texto:
        return
    tam = _tamanho(texto, negrito, largura, maximo)
    cv.setFillColorRGB(*cor)
    cv.setFont(letras.fonte(texto, negrito), tam)
    cv.drawCentredString(x, y - tam * 0.33, texto)


def _nome(cv, nome: str, x: float, y: float, largura: float, altura: float, maximo: float) -> None:
    """O nome centrado em (x, y)."""
    linhas, tam = ajustar_nome(nome, largura, altura, maximo)
    cv.setFillColorRGB(*_PRETO)
    cv.setFont(letras.fonte(nome, True), tam)
    topo = y + (len(linhas) - 1) * tam * 0.575
    for i, linha in enumerate(linhas):
        cv.drawCentredString(x, topo - i * tam * 1.15 - tam * 0.33, linha)


# ------------------------------------------------------------------ os desenhos
def _face(cv, x: Lista, nome: str, larg: float, alt: float) -> None:
    """Uma face de `larg` × `alt` com o canto em (0, 0): faixa com o nome da festa, o nome da pessoa e a linha comum."""
    faixa = alt * 0.24 if x.evento else 0.0
    if x.evento:
        cv.setFillColorRGB(*_AZUL)
        cv.rect(0, alt - faixa, larg, faixa, stroke=0, fill=1)
        _centrado(cv, " ".join(x.evento.split()), larg / 2, alt - faixa / 2, larg - 6 * MM, 12, True, (1, 1, 1))
    pe = 9 * MM if x.texto.strip() else 0.0
    meio = (alt - faixa + pe) / 2
    _nome(cv, nome, larg / 2, meio, larg - 8 * MM, alt - faixa - pe - 4 * MM, 30)
    _centrado(cv, " ".join(x.texto.split()), larg / 2, 6 * MM, larg - 8 * MM, 11, False, _CINZA)


def _folha_de_cartoes(cv, x: Lista, nomes: list[str]) -> None:
    larg, alt, colunas, linhas = CARTOES[x.tipo]
    x0, y0 = (A4[0] - colunas * larg) / 2, (A4[1] - linhas * alt) / 2
    x1, y1 = x0 + colunas * larg, y0 + linhas * alt
    for i, nome in enumerate(nomes):
        linha, coluna = divmod(i, colunas)
        cv.saveState()
        cv.translate(x0 + coluna * larg, y1 - (linha + 1) * alt)
        if x.tipo == "cracha":
            _face(cv, x, nome, larg, alt)
        else:                                        # a de baixo direita; a de cima rodada 180°, para se ler do outro lado depois de dobrar
            _face(cv, x, nome, larg, alt / 2)
            cv.translate(larg, alt)
            cv.rotate(180)
            _face(cv, x, nome, larg, alt / 2)
        cv.restoreState()
    xs = [x0 + i * larg for i in range(colunas + 1)]
    ys = [y0 + j * alt for j in range(linhas + 1)]
    cv.setLineWidth(0.4)
    cv.setStrokeColorRGB(*_GUIA)
    cv.grid(xs, ys)
    cv.setStrokeColorRGB(0, 0, 0)                    # as marcas de corte, fora dos cartões
    for px in xs:
        cv.line(px, y1 + 1.5 * MM, px, y1 + 6 * MM)
        cv.line(px, y0 - 1.5 * MM, px, y0 - 6 * MM)
    for py in ys:
        cv.line(x0 - 1.5 * MM, py, x0 - 6 * MM, py)
        cv.line(x1 + 1.5 * MM, py, x1 + 6 * MM, py)
    if x.tipo == "mesa":                             # onde dobrar: a tracejado, ao meio de cada marcador
        cv.setDash(3, 3)
        cv.setStrokeColorRGB(*_GUIA)
        for j in range(linhas):
            meio = y0 + j * alt + alt / 2
            cv.line(x0 - 6 * MM, meio, x1 + 6 * MM, meio)
        cv.setDash()


def _certificado(cv, x: Lista, nome: str, lingua: str) -> None:
    larg, alt = A4[1], A4[0]
    meio = larg / 2
    cv.setStrokeColorRGB(*_AZUL)
    for margem, espessura in ((10 * MM, 2.4), (13 * MM, 0.8)):
        cv.setLineWidth(espessura)
        cv.rect(margem, margem, larg - 2 * margem, alt - 2 * margem)
    util = larg - 60 * MM
    _centrado(cv, letras.rotulo("web_crachas_doc_certificado", lingua), meio, alt - 42 * MM, util, 40, True, _AZUL)
    _centrado(cv, " ".join(x.evento.split()), meio, alt - 58 * MM, util, 18, False, _CINZA)
    _nome(cv, nome, meio, alt - 90 * MM, util, 32 * MM, 46)
    cv.setStrokeColorRGB(*_GUIA)
    cv.setLineWidth(0.8)
    cv.line(meio - 80 * MM, alt - 108 * MM, meio + 80 * MM, alt - 108 * MM)
    frase = " ".join(x.frase.split()) or letras.rotulo("web_crachas_frase_padrao", lingua)
    tam = 17.0
    while True:                                      # a frase quebra em linhas (até 4) e encolhe até caber
        linhas = cartela._partir([(frase, False, _PRETO)], tam, util)
        if len(linhas) <= 4 or tam <= 8:
            break
        tam -= 0.5
    from reportlab.pdfbase.pdfmetrics import stringWidth
    cv.setFillColorRGB(*_PRETO)
    for i, linha in enumerate(linhas):
        xx = meio - sum(stringWidth(t, f, tam) for t, f, _ in linha) / 2
        for t, f, _ in linha:
            cv.setFont(f, tam)
            cv.drawString(xx, alt - 122 * MM - i * tam * 1.35, t)
            xx += stringWidth(t, f, tam)
    for centro, rotulo, valor in ((75 * MM, "web_calendario_data", " ".join(x.data.split())), (larg - 75 * MM, "web_crachas_assinatura", "")):
        cv.setStrokeColorRGB(*_CINZA)
        cv.line(centro - 40 * MM, 36 * MM, centro + 40 * MM, 36 * MM)
        _centrado(cv, valor, centro, 40 * MM, 78 * MM, 14)
        _centrado(cv, letras.rotulo(rotulo, lingua), centro, 30 * MM, 78 * MM, 11, False, _CINZA)


def criar_pdf(x: Lista, lingua: str, so_primeira: bool = False) -> bytes:
    """O PDF de todos os nomes (`so_primeira`: só a 1.ª folha, para a pré-visualização; a lista valida-se sempre toda). Levanta `ErroRifas` (ver `validar`)."""
    letras.registar()
    nomes = validar(x)
    from reportlab.pdfgen import canvas
    por_pagina = POR_PAGINA[x.tipo]
    if so_primeira:
        nomes = nomes[:por_pagina]
    pagina = (A4[1], A4[0]) if x.tipo == "certificado" else A4
    saida = io.BytesIO()
    cv = canvas.Canvas(saida, pagesize=pagina, pageCompression=1, invariant=1)
    cv.setTitle(i18n.traduzir("web_crachas_titulo", lingua))           # nunca os nomes nos metadados
    for i in range(0, len(nomes), por_pagina):
        if x.tipo == "certificado":
            _certificado(cv, x, nomes[i], lingua)
        else:
            _folha_de_cartoes(cv, x, nomes[i:i + por_pagina])
        cv.showPage()
    cv.save()
    return saida.getvalue()


def de_dict(d: dict) -> Lista:
    """A `Lista` do JSON do site (ou das caixas da app Windows); tipos errados dão `ErroRifas`."""
    if not isinstance(d, dict):
        raise ErroRifas("err_crachas_texto")
    campos = {k: d.get(k) or "" for k in ("nomes", "evento", "texto", "frase", "data")}
    tipo = d.get("tipo", "cracha")
    if not isinstance(tipo, str) or not all(isinstance(v, str) for v in campos.values()):
        raise ErroRifas("err_crachas_texto")
    return Lista(tipo=tipo, **campos)
