"""Cartões de bingo (issue #513): de 75 números (5 × 5, com as letras B-I-N-G-O), de 90 (3 × 9, 15 números) ou com palavras (3 × 3, 4 × 4 ou 5 × 5),
vários por folha A4, num só PDF. **Sem preços nem prémios em dinheiro** e **nada se guarda**.

Os cartões saem só do **código** (`K7QF-M2XD`), que vai impresso em cada um ao lado do número do cartão: o mesmo código dá sempre os mesmos cartões,
por isso o sorteador do site (`web/frontend/src/bingo.ts`, o mesmo algoritmo, com os mesmos casos em `bingo.casos.json`) sabe o que está no cartão n.º 12
e confere quem ganhou, sem servidor nem ficheiros. O algoritmo está em docs/BINGO.md; **mudá-lo estraga a conferência dos cartões já impressos**.

Dentro da mesma encomenda não há dois cartões com os mesmos números (nem por outra ordem)."""
from __future__ import annotations

import hashlib
import io
import itertools
import math
import secrets
import unicodedata
from dataclasses import dataclass

from . import crachas, i18n, letras, sorteio
from .motor import ErroRifas

MM = 72 / 25.4
A4 = (210 * MM, 297 * MM)
TIPOS = ("75", "90", "palavras")
TAMANHOS = (3, 4, 5)                                 # só nos de palavras; o de 3 e o de 5 têm a casa do meio livre
POR_FOLHA = {1: (1, 1), 2: (1, 2), 4: (2, 2), 6: (2, 3)}            # cartões por folha: (colunas, linhas); os de 90, deitados, vão um por linha
MAX_CARTOES = 600
MAX_PALAVRAS, MAX_PALAVRA, MAX_LISTA = 100, 30, 6000
MAX_EVENTO = crachas.MAX_EVENTO
ALFABETO = "23456789ABCDEFGHJKMNPQRSTVWXYZ"          # 30 sinais, sem os que se confundem (0 O, 1 I L, U)
LIVRE = "★"
MARGEM, FOLGA = 10 * MM, 4 * MM
_AZUL, _PRETO, _CINZA, _GUIA = (0.10, 0.32, 0.55), (0.08, 0.08, 0.08), (0.35, 0.35, 0.35), (0.72, 0.72, 0.72)
_COLUNAS_90 = [range(1, 10), *(range(d, d + 10) for d in range(10, 80, 10)), range(80, 91)]
_LINHAS_90 = list(itertools.combinations(range(9), 5))              # as 126 maneiras de uma linha ter 5 números em 9 colunas


@dataclass(frozen=True)
class Bingo:
    tipo: str = "75"
    palavras: str = ""               # uma por linha, como a pessoa as colou (só no tipo «palavras»)
    tamanho: int = 5                 # só no tipo «palavras»
    quantos: int = 30
    por_folha: int = 2
    evento: str = ""
    codigo: str = ""


def ler_palavras(texto: str) -> list[str]:
    """As palavras, uma por linha, sem repetidas (maiúsculas e minúsculas contam como a mesma)."""
    vistas: dict[str, str] = {}
    for _, palavra in crachas.ler_nomes(texto):
        vistas.setdefault(unicodedata.normalize("NFC", palavra.lower()), palavra)
    return list(vistas.values())


def casas(tipo: str, tamanho: int) -> int:
    """Quantos números (ou palavras) tem cada cartão."""
    return 24 if tipo == "75" else 15 if tipo == "90" else tamanho * tamanho - tamanho % 2


def maximo(tipo: str, tamanho: int, n_palavras: int) -> int:
    """Quantos cartões diferentes se conseguem fazer, até ao limite de uma encomenda."""
    return MAX_CARTOES if tipo != "palavras" else min(MAX_CARTOES, math.comb(n_palavras, casas(tipo, tamanho)))


# ------------------------------------------------------------------ o código
def _conferencia(tipo: str, tamanho: int, palavras: list[str], semente: str) -> str:
    """Os 2 últimos sinais do código: mudam com o tipo, o tamanho e as palavras, e apanham um código mal copiado ou uma lista que não é a dos cartões."""
    resto = f":{tamanho}:" + "\n".join(palavras) if tipo == "palavras" else ""
    x = int.from_bytes(hashlib.sha256(f"bingo:{tipo}:{semente}{resto}".encode()).digest()[:4], "big") % len(ALFABETO) ** 2
    return ALFABETO[x // len(ALFABETO)] + ALFABETO[x % len(ALFABETO)]


def codigo_de(tipo: str, tamanho: int, palavras: list[str], semente: str) -> str:
    c = semente + _conferencia(tipo, tamanho, palavras, semente)
    return f"{c[:4]}-{c[4:]}"


def novo_codigo(tipo: str, tamanho: int, palavras: list[str]) -> str:
    return codigo_de(tipo, tamanho, palavras, "".join(secrets.choice(ALFABETO) for _ in range(6)))


def semente_de(tipo: str, tamanho: int, palavras: list[str], codigo: str) -> str | None:
    """Os 6 sinais que fazem os cartões, ou None se o código não é deste tipo, tamanho e palavras."""
    c = "".join(codigo.split()).replace("-", "").upper()
    if len(c) != 8 or any(x not in ALFABETO for x in c) or c[6:] != _conferencia(tipo, tamanho, palavras, c[:6]):
        return None
    return c[:6]


# ------------------------------------------------------------------ os cartões
def cartoes(tipo: str, tamanho: int, n_palavras: int, semente: str):
    """Os cartões pela ordem do seu número (1, 2, 3…), sem fim: cada um é uma lista de linhas, com os números (ou a posição da palavra na lista, a
    contar de 1) e None nas casas livres ou vazias. Não acaba sozinho: quem pede mais do que `maximo` fica à espera para sempre."""
    base, contador = f"bingo:{tipo}:{semente}".encode(), itertools.count()

    def tirar(possiveis, quantos: int) -> list[int]:
        """`quantos` diferentes, ao acaso e pela ordem em que saem (o baralhar parcial do sorteio, `sorteio.sortear`)."""
        p = list(possiveis)
        for i in range(quantos):
            r = sorteio._abaixo_de(len(p) - i, base, next(contador))
            p[i], p[i + r] = p[i + r], p[i]
        return p[:quantos]

    def um() -> list[list[int | None]]:
        if tipo == "90":
            while True:                              # 3 linhas de 5 colunas; repete-se até nenhuma coluna ficar vazia
                linhas = [_LINHAS_90[sorteio._abaixo_de(len(_LINHAS_90), base, next(contador))] for _ in range(3)]
                if len({c for linha in linhas for c in linha}) == 9:
                    break
            grelha: list[list[int | None]] = [[None] * 9 for _ in range(3)]
            for c in range(9):
                onde = [i for i in range(3) if c in linhas[i]]
                for i, n in zip(onde, sorted(tirar(_COLUNAS_90[c], len(onde)))):
                    grelha[i][c] = n
            return grelha
        if tipo == "75":
            colunas: list[list[int | None]] = [list(tirar(range(15 * c + 1, 15 * c + 16), 4 if c == 2 else 5)) for c in range(5)]
            colunas[2].insert(2, None)
            return [[coluna[i] for coluna in colunas] for i in range(5)]
        valores: list[int | None] = list(tirar(range(1, n_palavras + 1), casas(tipo, tamanho)))
        if tamanho % 2:
            valores.insert(len(valores) // 2, None)
        return [valores[i:i + tamanho] for i in range(0, tamanho * tamanho, tamanho)]

    vistos = set()
    while True:
        cartao = um()
        numeros = frozenset(n for linha in cartao for n in linha if n)
        if numeros not in vistos:
            vistos.add(numeros)
            yield cartao


def validar(x: Bingo) -> tuple[list[str], str]:
    """(palavras, semente), ou `ErroRifas`: `err_bingo_quantos`, `_palavras`, `_poucas`, `_codigo`, `err_crachas_letra` (com as linhas) e `err_crachas_texto`."""
    if x.tipo not in TIPOS or x.tamanho not in TAMANHOS or x.por_folha not in POR_FOLHA:
        raise ErroRifas("err_crachas_texto")
    if len(x.evento) > MAX_EVENTO or letras.em_falta(" ".join(x.evento.split())):
        raise ErroRifas("err_crachas_texto")
    if not 1 <= x.quantos <= MAX_CARTOES:
        raise ErroRifas("err_bingo_quantos", max=MAX_CARTOES)
    palavras: list[str] = []
    if x.tipo == "palavras":
        palavras = ler_palavras(x.palavras) if len(x.palavras) <= MAX_LISTA else []
        if len(x.palavras) > MAX_LISTA or len(palavras) > MAX_PALAVRAS or any(len(p) > MAX_PALAVRA for p in palavras):
            raise ErroRifas("err_bingo_palavras", max=MAX_PALAVRAS, letras=MAX_PALAVRA)
        sem_letra = [n for n, p in crachas.ler_nomes(x.palavras) if letras.em_falta(p)]
        if sem_letra:
            raise ErroRifas("err_crachas_letra", linhas=crachas._numeros_das_linhas(sem_letra))
        ha = maximo(x.tipo, x.tamanho, len(palavras))
        if x.quantos > ha:
            raise ErroRifas("err_bingo_poucas", n=len(palavras), max=ha)
    semente = semente_de(x.tipo, x.tamanho, palavras, x.codigo)
    if semente is None:
        raise ErroRifas("err_bingo_codigo")
    return palavras, semente


# ------------------------------------------------------------------ o PDF
def _palavra(cv, palavra: str, larg: float, lado: float) -> None:
    """Centrada em (0, 0). Com espaços pode ir em duas linhas; uma palavra só encolhe, nunca se parte a meio."""
    if " " in palavra:
        crachas._nome(cv, palavra, 0, 0, larg, lado * 0.8, lado * 0.3)
    else:
        crachas._centrado(cv, palavra, 0, 0, larg, lado * 0.3, True)


def _cartao(cv, x: Bingo, grelha: list, palavras: list[str], rotulo: str, larg: float, alt: float) -> None:
    """Um cartão no retângulo (0, 0, larg, alt): o nome da festa, a grelha ao centro e, por baixo, o número do cartão e o código."""
    linhas, colunas = len(grelha), len(grelha[0])
    topo = min(9 * MM, max(5.5 * MM, alt * 0.12)) if x.evento.strip() else 0.0
    pe = min(7 * MM, max(5 * MM, alt * 0.10))
    cabeca = 0.6 if x.tipo == "75" else 0.0                          # a faixa B-I-N-G-O, em casas
    lado_a = min((alt - topo - pe) / (linhas + cabeca), larg / colunas)
    lado_l = min(larg / colunas, lado_a * {"75": 1.35, "90": 2, "palavras": 1.5}[x.tipo])                      # a casa pode ser mais larga do que alta (palavras e folhas com poucos cartões)
    w, h = colunas * lado_l, linhas * lado_a
    x0, y0 = (larg - w) / 2, pe + (alt - topo - pe - h - cabeca * lado_a) / 2
    cimo = y0 + h + cabeca * lado_a
    if topo:
        crachas._centrado(cv, " ".join(x.evento.split()), larg / 2, cimo + topo / 2, w, topo * 0.62, True)
    if cabeca:
        cv.setFillColorRGB(*_AZUL)
        cv.rect(x0, y0 + h, w, cabeca * lado_a, stroke=0, fill=1)
        for c, letra in enumerate("BINGO"):
            crachas._centrado(cv, letra, x0 + (c + 0.5) * lado_l, y0 + h + cabeca * lado_a / 2, lado_l, lado_a * 0.46, True, (1, 1, 1))
    for i, linha in enumerate(grelha):
        for c, n in enumerate(linha):
            px, py = x0 + (c + 0.5) * lado_l, y0 + h - (i + 0.5) * lado_a
            if n is None:
                if x.tipo == "90":
                    cv.setFillColorRGB(0.90, 0.92, 0.95)
                    cv.rect(px - lado_l / 2, py - lado_a / 2, lado_l, lado_a, stroke=0, fill=1)
                else:
                    crachas._centrado(cv, LIVRE, px, py, lado_l, lado_a * 0.6, False, _AZUL)
            elif palavras:                                           # cada palavra desenha-se uma só vez e repete-se: o PDF faz-se muito mais depressa
                if not cv.hasForm(f"p{n}"):
                    cv.beginForm(f"p{n}", -lado_l / 2, -lado_a / 2, lado_l / 2, lado_a / 2)
                    _palavra(cv, palavras[n - 1], lado_l * 0.9, lado_a)
                    cv.endForm()
                cv.saveState()
                cv.translate(px, py)
                cv.doForm(f"p{n}")
                cv.restoreState()
            else:
                crachas._centrado(cv, str(n), px, py, lado_l, lado_a * 0.56, True)
    cv.setStrokeColorRGB(*_PRETO)
    cv.setLineWidth(0.9)
    cv.grid([x0 + c * lado_l for c in range(colunas + 1)], [y0 + i * lado_a for i in range(linhas + 1)])
    tam = pe * 0.52
    cv.setFillColorRGB(*_PRETO)
    cv.setFont(letras.fonte(rotulo, True), tam)
    cv.drawString(x0, y0 - pe * 0.68, rotulo)
    cv.setFillColorRGB(*_CINZA)
    cv.setFont(letras.fonte(x.codigo), tam)
    cv.drawRightString(x0 + w, y0 - pe * 0.68, x.codigo)


def criar_pdf(x: Bingo, lingua: str, so_primeira: bool = False) -> bytes:
    """O PDF de todos os cartões (`so_primeira`: só a 1.ª folha, para a pré-visualização; valida-se sempre tudo). Levanta `ErroRifas` (ver `validar`)."""
    letras.registar()
    palavras, semente = validar(x)
    from reportlab.pdfgen import canvas
    colunas, linhas = (1, x.por_folha) if x.tipo == "90" else POR_FOLHA[x.por_folha]
    larg, alt = (A4[0] - 2 * MARGEM) / colunas, (A4[1] - 2 * MARGEM) / linhas
    quantos = min(x.quantos, x.por_folha) if so_primeira else x.quantos
    saida = io.BytesIO()
    cv = canvas.Canvas(saida, pagesize=A4, pageCompression=1, invariant=1)
    cv.setTitle(i18n.traduzir("web_bingo_titulo", lingua))
    x = Bingo(x.tipo, "", x.tamanho, x.quantos, x.por_folha, x.evento, codigo_de(x.tipo, x.tamanho, palavras, semente))
    for i, grelha in enumerate(itertools.islice(cartoes(x.tipo, x.tamanho, len(palavras), semente), quantos)):
        linha, coluna = divmod(i % x.por_folha, colunas)
        if i and not linha and not coluna:
            cv.showPage()
        if not linha and not coluna:                                 # as guias de corte, entre os cartões
            cv.setStrokeColorRGB(*_GUIA)
            cv.setLineWidth(0.4)
            cv.setDash(3, 3)
            for c in range(1, colunas):
                cv.line(MARGEM + c * larg, MARGEM / 2, MARGEM + c * larg, A4[1] - MARGEM / 2)
            for j in range(1, linhas):
                cv.line(MARGEM / 2, MARGEM + j * alt, A4[0] - MARGEM / 2, MARGEM + j * alt)
            cv.setDash()
        cv.saveState()
        cv.translate(MARGEM + coluna * larg + FOLGA, A4[1] - MARGEM - (linha + 1) * alt + FOLGA)
        _cartao(cv, x, grelha, palavras, letras.rotulo("web_bingo_cartao", lingua, n=i + 1), larg - 2 * FOLGA, alt - 2 * FOLGA)
        cv.restoreState()
    cv.showPage()
    cv.save()
    return saida.getvalue()


def de_dict(d: dict) -> Bingo:
    """O `Bingo` do JSON do site (ou das caixas da app Windows); tipos errados dão `ErroRifas`."""
    if not isinstance(d, dict):
        raise ErroRifas("err_crachas_texto")
    textos = {k: d.get(k) or "" for k in ("palavras", "evento", "codigo")} | {"tipo": d.get("tipo", "75")}
    if not all(isinstance(v, str) for v in textos.values()):
        raise ErroRifas("err_crachas_texto")
    numeros = {k: d.get(k, v) for k, v in (("tamanho", 5), ("quantos", 30), ("por_folha", 2))}
    if not all(isinstance(v, int) for v in numeros.values()):
        raise ErroRifas("err_bingo_quantos", max=MAX_CARTOES)
    return Bingo(**textos, **numeros)
