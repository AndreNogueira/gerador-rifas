"""M4: galeria de templates prontos, para quem nao sabe fazer o template no Canva.

Cada desenho e UMA rifa (535 x 152 pt, 189 x 54 mm) com talao: o numero 0001 aparece duas vezes (talao e parte principal), como o motor
exige, e a webapp enche a folha com copias. Os textos (titulo, organizacao, premios, data, preco, n.o da autorizacao) escreve-os quem usa. A letra e a Vera
(Bitstream Vera, que vem com o reportlab: livre, pode-se embeber em PDFs) e os algarismos 0-9 vem noutro PDF na mesma letra.
Os desenhos sao originais deste projeto (nada de associacoes, marcas nem do Canva). O reportlab so se importa ao usar a galeria.
"""
from __future__ import annotations

import io
import math
import unicodedata
from dataclasses import dataclass
from pathlib import Path

from . import galeria_enfeites, galeria_textos, i18n, letras, pdftexto
from .motor import PADRAO_EXEMPLO, ErroRifas

LARGURA, ALTURA = 535.0, 152.0           # a rifa (pt)
MARGEM = 2.0
TALAO = 62.0                             # largura do talao (esquerda)
MAX_TITULO, MAX_ORGANIZACAO, MAX_PREMIO, MAX_DATA = 40, 60, 50, 60
MAX_PRECO, MAX_AUTORIZACAO = 20, 30
MIN_PREMIOS, MAX_PREMIOS = 3, 10         # quantos premios a pessoa pode escolher (as caixas na interface); a rifa tambem sai bem com menos
POR_COLUNA = 5                           # ate 5 premios vao sempre numa coluna; de 6 a 10, numa ou em duas, conforme a letra que der (`_dispor_premios`)
TITULO_MAX, TITULO_MIN, TITULO_2_LINHAS = 21.0, 11.0, 12.0        # a letra do titulo (pt): numa linha, a mais pequena numa linha, e a maior em duas
PREMIO_MAX, PREMIO_CHEIO, PREMIO_MIN = 9.5, 9.0, 4.5              # a letra dos premios (a mesma em todos): a maior, a maior com mais de 5 linhas e a mais pequena
PREMIOS_CIMA, PREMIOS_TOPO, PREMIOS_BAIXO = 82.0, 91.0, 23.4      # a linha do 1.o premio, a mais alta a que pode subir (por baixo da organizacao) e o fundo (por cima da data)
LETRA_MIN = 6.5                          # abaixo disto (pt) um texto opcional ja nao se le bem no papel: recusa-se, nao se encolhe mais
PRECO_MAX, AUTORIZACAO_MAX = 15.0, 7.0   # a letra do preco e a do numero da autorizacao
PREMIOS_PASSO, PREMIOS_ENTRELINHA, PREMIOS_GOTEIRA = 13.0, 1.12, 12.0       # entre linhas (pt), o minimo entre linhas (x a letra) e entre as duas colunas (pt)


@dataclass(frozen=True)
class Textos:
    titulo: str = ""
    organizacao: str = ""
    premios: tuple = ()
    data: str = ""
    preco: str = ""            # opcional, tal como a pessoa o escreve («2 €»)
    autorizacao: str = ""      # opcional: o numero que a pessoa recebeu com a licenca; so se imprime, ninguem o confirma

    def vazio(self) -> bool:
        return not (self.titulo.strip() or self.organizacao.strip() or any(p.strip() for p in self.premios) or self.data.strip()
                    or self.preco.strip() or self.autorizacao.strip())

    def ou_exemplo(self, lingua: str = "pt") -> "Textos":
        """Sem nada escrito, o texto de exemplo em `lingua` (a mesma rifa inventada dos ficheiros de exemplo)."""
        if not self.vazio():
            return self
        b = galeria_textos.bilhete(lingua)
        return Textos(b.titulo, b.organizacao, b.premios, b.data)


def textos_de_campos(v: dict, n_premios: int) -> Textos:
    """Os textos a partir dos campos da janela da app Windows («titulo», «organizacao», «p1»…, «data», «preco», «autorizacao»): sem espacos a volta, cortados ao limite de cada um, e
    so com os premios escritos nas `n_premios` caixas que se veem."""
    v = {k: x.strip() for k, x in v.items()}
    return Textos(v["titulo"][:MAX_TITULO], v["organizacao"][:MAX_ORGANIZACAO],
                  tuple(v[f"p{i}"][:MAX_PREMIO] for i in range(1, n_premios + 1) if v[f"p{i}"]), v["data"][:MAX_DATA], v["preco"][:MAX_PRECO],
                  v["autorizacao"][:MAX_AUTORIZACAO])


@dataclass(frozen=True)
class Desenho:
    id: str
    nome: str                  # nome proprio: nao se traduz (como os temas visuais)
    principal: tuple           # cor do titulo e dos contornos
    destaque: tuple            # cor dos numeros e do enfeite
    talao: tuple               # fundo do talao
    papel: tuple               # fundo da rifa
    enfeite: str               # estrela | riscas | flocos | losangos (os 4 de base) ou o nome de um motivo de `galeria_enfeites.MOTIVOS`


DESENHOS = (
    Desenho("bosque", "Bosque", (0.06, 0.43, 0.45), (0.93, 0.47, 0.08), (1.0, 0.95, 0.85), (1.0, 1.0, 1.0), "estrela"),
    Desenho("quermesse", "Quermesse", (0.75, 0.10, 0.18), (0.89, 0.55, 0.0), (1.0, 0.93, 0.62), (1.0, 0.98, 0.90), "riscas"),
    Desenho("natal", "Natal", (0.05, 0.38, 0.20), (0.78, 0.10, 0.12), (0.88, 0.96, 0.90), (1.0, 1.0, 1.0), "flocos"),
    Desenho("gala", "Gala", (0.09, 0.14, 0.34), (0.75, 0.58, 0.18), (0.93, 0.91, 0.84), (0.99, 0.98, 0.95), "losangos"),
)
DESENHOS += (
    Desenho("pascoa", "Páscoa", (0.45, 0.35, 0.7), (0.96, 0.55, 0.6), (1.0, 0.96, 0.8), (1.0, 1.0, 0.96), "pascoa"),
    Desenho("carnaval", "Carnaval", (0.55, 0.1, 0.55), (0.95, 0.35, 0.15), (0.99, 0.92, 0.7), (1.0, 0.99, 0.95), "carnaval"),
    Desenho("santos", "Santos Populares", (0.78, 0.15, 0.18), (0.15, 0.5, 0.25), (1.0, 0.93, 0.75), (1.0, 0.99, 0.93), "santos"),
    Desenho("coracao", "Coração", (0.7, 0.1, 0.3), (0.9, 0.25, 0.4), (1.0, 0.9, 0.92), (1.0, 0.98, 0.98), "coracao"),
    Desenho("praia", "Praia", (0.0, 0.45, 0.6), (0.98, 0.6, 0.15), (0.99, 0.93, 0.75), (0.97, 1.0, 1.0), "praia"),
    Desenho("halloween", "Halloween", (0.25, 0.12, 0.35), (0.95, 0.5, 0.1), (0.99, 0.88, 0.7), (1.0, 0.98, 0.94), "halloween"),
    Desenho("magusto", "Magusto", (0.5, 0.25, 0.1), (0.8, 0.4, 0.1), (0.97, 0.9, 0.75), (1.0, 0.98, 0.93), "magusto"),
    Desenho("futebol", "Futebol", (0.05, 0.4, 0.15), (0.15, 0.6, 0.25), (0.88, 0.96, 0.88), (1.0, 1.0, 1.0), "futebol"),
    Desenho("escola", "Escola", (0.1, 0.3, 0.65), (0.9, 0.3, 0.2), (1.0, 0.95, 0.78), (1.0, 1.0, 0.98), "escola"),
    Desenho("festival", "Festival", (0.35, 0.1, 0.55), (0.95, 0.2, 0.55), (0.95, 0.88, 1.0), (0.99, 0.97, 1.0), "festival"),
    Desenho("solidaria", "Solidária", (0.05, 0.35, 0.35), (0.85, 0.2, 0.25), (0.88, 0.96, 0.95), (1.0, 1.0, 1.0), "solidaria"),
    Desenho("bombeiros", "Bombeiros", (0.15, 0.15, 0.15), (0.8, 0.1, 0.1), (1.0, 0.9, 0.88), (1.0, 1.0, 1.0), "bombeiros"),
    Desenho("retro", "Retro", (0.2, 0.1, 0.45), (0.95, 0.35, 0.6), (1.0, 0.93, 0.7), (0.99, 0.96, 0.9), "retro"),
    Desenho("minimal", "Minimalista", (0.15, 0.15, 0.15), (0.45, 0.45, 0.45), (0.95, 0.95, 0.95), (1.0, 1.0, 1.0), "minimal"),
    Desenho("vindima", "Vindima", (0.35, 0.1, 0.3), (0.45, 0.15, 0.5), (0.96, 0.9, 0.8), (0.99, 0.98, 0.94), "vindima"),
    Desenho("arraial", "Arraial", (0.75, 0.2, 0.1), (0.15, 0.45, 0.8), (1.0, 0.93, 0.75), (1.0, 0.99, 0.94), "arraial"),
    Desenho("tesouro", "Tesouro", (0.4, 0.25, 0.1), (0.75, 0.15, 0.15), (0.96, 0.88, 0.68), (0.99, 0.96, 0.88), "tesouro"),
    Desenho("primavera", "Primavera", (0.2, 0.5, 0.25), (0.92, 0.35, 0.55), (0.92, 0.98, 0.88), (1.0, 1.0, 0.98), "primavera"),
    Desenho("inverno", "Inverno", (0.1, 0.3, 0.55), (0.35, 0.6, 0.85), (0.9, 0.95, 1.0), (0.98, 0.99, 1.0), "inverno"),
    Desenho("cinema", "Cinema", (0.1, 0.1, 0.15), (0.85, 0.65, 0.1), (0.95, 0.92, 0.82), (0.99, 0.98, 0.95), "cinema"),
    Desenho("aniversario", "Aniversário", (0.85, 0.15, 0.45), (0.05, 0.6, 0.6), (1.0, 0.95, 0.78), (1.0, 0.99, 0.96), "aniversario"),
)
POR_ID = {d.id: d for d in DESENHOS}
assert len(POR_ID) == len(DESENHOS) == 25
_REGISTADA = False             # (a registar das letras e do `core.letras`)


def _fontes() -> Path:
    import reportlab
    return Path(reportlab.__file__).parent / "fonts"


def _registar() -> None:
    """Regista as letras (Vera, DejaVu e as Noto de chinês, japonês e coreano; ver `core.letras`)."""
    letras.registar()


def _largura(texto: str, fonte: str, tamanho: float) -> float:
    from reportlab.pdfbase import pdfmetrics
    return pdfmetrics.stringWidth(texto, fonte, tamanho)


def _ajustar(texto: str, fonte: str, tamanho: float, maximo: float, minimo: float) -> float:
    """O tamanho da letra (entre `minimo` e `tamanho`) com que o texto cabe em `maximo` pt."""
    while tamanho > minimo and _largura(texto, fonte, tamanho) > maximo:
        tamanho -= 0.5
    return tamanho


def _partir_titulo(texto: str, fonte: str, maximo: float) -> tuple[list[str], float]:
    """O titulo em 1 linha ou, se nem na letra minima cabe em `maximo` pt, em 2 (com a mesma letra), para nunca chegar ao «Nº» nem a caixa do numero.
    Parte-se entre palavras; so uma palavra enorme (ou um texto sem espacos, como em chines) se parte a meio."""
    tam = _ajustar(texto, fonte, TITULO_MAX, maximo, TITULO_MIN)
    if _largura(texto, fonte, tam) <= maximo:
        return [texto], tam
    texto = texto.strip()
    palavras = [(texto[:i].rstrip(), texto[i:].lstrip()) for i, c in enumerate(texto) if c == " "]
    letras_ = [(texto[:i].rstrip(), texto[i:].lstrip()) for i in range(1, len(texto)) if not unicodedata.combining(texto[i])]
    for cortes, minimo in ((palavras, 8.0), (letras_, 1.0)):
        if not cortes:
            continue
        linhas = min(cortes, key=lambda par: max(_largura(x, fonte, 10) for x in par))
        tam = min(_ajustar(x, fonte, TITULO_2_LINHAS, maximo, minimo) for x in linhas)
        if all(_largura(x, fonte, tam) <= maximo for x in linhas):
            break
    return list(linhas), tam


def _dispor_premios(premios: list[str], largura: float) -> tuple[float, list[tuple[str, str, float, float]]]:
    """A letra dos premios (a mesma em todos) e, para cada um, (texto, fonte, x, y) a contar do canto de baixo da rifa e da margem dos textos.
    Com mais de `POR_COLUNA`, experimenta-se numa coluna de linhas mais juntas e em duas colunas repartidas conforme o texto; fica a letra maior."""
    if not premios:
        return PREMIO_MAX, []
    fontes = [letras.fonte(p) for p in premios]
    em = [_largura(p, f, 1) for p, f in zip(premios, fontes, strict=True)]                       # a largura de cada um com letra de 1 pt
    n = len(premios)

    def letra(filas: int, em_total: float, livre: float) -> float:
        altura = (PREMIOS_TOPO - PREMIOS_BAIXO) / ((filas - 1) * PREMIOS_ENTRELINHA + 0.24)        # 0,24: o que as letras descem abaixo da ultima linha
        cabe = min(PREMIO_MAX if filas <= POR_COLUNA else PREMIO_CHEIO, livre / max(em_total, 0.01), altura)
        return max(PREMIO_MIN, math.floor(cabe * 4) / 4)                                          # de 0,25 em 0,25 pt

    filas, tam = n, letra(n, max(em), largura)
    if n > POR_COLUNA:
        for k in range((n + 1) // 2, POR_COLUNA + 1):                                              # k premios na 1.a coluna, os outros na 2.a
            t2 = letra(k, max(em[:k]) + max(em[k:]), largura - PREMIOS_GOTEIRA)
            if t2 > tam or (t2 == tam and filas == n):                                            # com a mesma letra, as duas colunas ficam mais folgadas
                filas, tam = k, t2
    x2 = 0.0
    if filas < n:                                                                                  # a 2.a coluna comeca a meio, ou onde os textos deixarem
        x2 = min(max(largura / 2 + PREMIOS_GOTEIRA / 2, max(em[:filas]) * tam + PREMIOS_GOTEIRA), largura - max(em[filas:]) * tam)
    p, y = PREMIOS_PASSO, PREMIOS_CIMA
    if filas > POR_COLUNA:                                                                         # a coluna cheia sobe e aperta as linhas para caber
        p, y = min(tam * 1.3, (PREMIOS_TOPO - PREMIOS_BAIXO - tam * 0.24) / (filas - 1)), PREMIOS_TOPO
    return tam, [(texto, f, x2 if i >= filas else 0.0, y - (i % filas) * p) for i, (texto, f) in enumerate(zip(premios, fontes, strict=True))]


def _recusar_numero(texto: str) -> None:
    raise ErroRifas("err_galeria_numero", texto=texto)


def _parece_o_numero(texto: str) -> str:
    """O bocado do texto que o motor confundia com o numero da rifa («0001», «001»…) ou com o da rifa seguinte («0002»), ou «». Os outros numeros com zeros a
    esquerda («0345/2026») nao fazem mal: o motor deixa-os como estao."""
    return next((m.group(0) for m in PADRAO_EXEMPLO.finditer(texto) if int(m.group(0)) in (1, 2)), "")


def _confirmar_numero(pdf: bytes) -> None:
    """A ultima palavra e do motor: no PDF ja desenhado, so pode reconhecer o 0001 do talao e o da parte principal (um titulo partido em duas linhas, p. ex.,
    podia deixar um «001» que nao estava no texto escrito)."""
    from pypdf import PdfReader
    leitor = PdfReader(io.BytesIO(pdf))
    achados = [k.texto for k in pdftexto.Extrator(leitor, leitor.pages[0]).tokens(PADRAO_EXEMPLO) if int(k.texto) in (1, 2)]
    if achados != ["0001", "0001"]:
        _recusar_numero(next((a for a in achados if a != "0001"), "0001"))


def validar(textos: Textos) -> None:
    """Os textos cabem, ha letra para todos (latinas, gregas, cirilicas, vietnamitas, chines, japones e coreano: `core.letras`) e nenhum traz um numero que o motor
    confundia com o da rifa. Levanta err_galeria_texto ou err_galeria_numero."""
    _registar()
    todos = [textos.titulo, textos.organizacao, *textos.premios, textos.data, textos.preco, textos.autorizacao]
    limites = [MAX_TITULO, MAX_ORGANIZACAO, *([MAX_PREMIO] * len(textos.premios)), MAX_DATA, MAX_PRECO, MAX_AUTORIZACAO]
    if len(textos.premios) > MAX_PREMIOS:
        raise ErroRifas("err_galeria_texto", car="…")
    for t, m in zip(todos, limites, strict=True):
        if len(t) > m:
            raise ErroRifas("err_galeria_texto", car=t[:14] + "…")
        falta = letras.em_falta(t)
        if falta:
            raise ErroRifas("err_galeria_texto", car=falta)
        if _parece_o_numero(t):
            _recusar_numero(_parece_o_numero(t))


# ------------------------------------------------------------------ o desenho
def _estrela(c, cx: float, cy: float, r: float) -> None:
    p = c.beginPath()
    for i in range(10):
        ang = math.pi / 2 + i * math.pi / 5
        raio = r if i % 2 == 0 else r * 0.45
        x, y = cx + raio * math.cos(ang), cy + raio * math.sin(ang)
        p.moveTo(x, y) if i == 0 else p.lineTo(x, y)
    p.close()
    c.drawPath(p, stroke=0, fill=1)


def _enfeite(c, d: Desenho, x: float, yb: float, w: float, h: float, bx: float) -> None:
    """O enfeite do desenho: a estrela, as riscas do toldo, a neve ou os losangos (dentro da parte principal)."""
    if d.enfeite in galeria_enfeites.MOTIVOS:                         # os 20 desenhos novos: ver galeria_enfeites.py
        c.saveState()
        galeria_enfeites.MOTIVOS[d.enfeite](c, d, x, yb, w, h, bx)
        c.restoreState()
        return
    c.saveState()
    c.setFillColorRGB(*d.destaque)
    c.setStrokeColorRGB(*d.destaque)
    if d.enfeite == "estrela":
        _estrela(c, bx + 18, yb + h - 33, 17)
        c.setFillColorRGB(*d.papel)
        c.circle(bx + 18, yb + h - 33, 5.5, stroke=0, fill=1)
    elif d.enfeite == "riscas":                                       # toldo de feira: riscas na margem de cima
        largura = 14.0
        n = int((w - TALAO - 24) // largura)
        for i in range(n):
            c.setFillColorRGB(*(d.principal if i % 2 == 0 else d.papel))
            c.rect(x + TALAO + 12 + i * largura, yb + h - 12, largura, 9, stroke=0, fill=1)
        c.setFillColorRGB(*d.destaque)
        c.circle(bx + 18, yb + h - 36, 11, stroke=0, fill=1)
    elif d.enfeite == "flocos":                                       # neve a cair: pontos claros, sempre os mesmos sitios (nada aleatorio)
        c.setFillColorRGB(*[1 - (1 - v) * 0.22 for v in d.principal])
        semente = 7
        for i in range(34):
            semente = (semente * 1103515245 + 12345) % 2147483648
            px = x + TALAO + 12 + (semente % 10000) / 10000 * (w - TALAO - 24)
            semente = (semente * 1103515245 + 12345) % 2147483648
            py = yb + 8 + (semente % 10000) / 10000 * (h - 16)
            c.circle(px, py, 1.4 + (i % 3) * 0.8, stroke=0, fill=1)
        c.setFillColorRGB(*d.principal)
        for k in range(3):                                            # um pinheiro
            c.saveState()
            p = c.beginPath()
            p.moveTo(bx + 18, yb + h - 20 - k * 9)
            p.lineTo(bx + 8 - k * 2, yb + h - 33 - k * 9)
            p.lineTo(bx + 28 + k * 2, yb + h - 33 - k * 9)
            p.close()
            c.drawPath(p, stroke=0, fill=1)
            c.restoreState()
    else:                                                             # losangos art deco
        c.setLineWidth(1)
        c.setFillColorRGB(*d.destaque)
        for ox, oy in ((x + TALAO + 14, yb + h - 14), (x + w - 14, yb + h - 14), (x + w - 14, yb + 14)):
            p = c.beginPath()
            p.moveTo(ox, oy + 6)
            p.lineTo(ox + 6, oy)
            p.lineTo(ox, oy - 6)
            p.lineTo(ox - 6, oy)
            p.close()
            c.drawPath(p, stroke=0, fill=1)
        c.setStrokeColorRGB(*d.destaque)
        c.rect(x + TALAO + 6, yb + 6, w - TALAO - 12, h - 12, stroke=1, fill=0)
    c.restoreState()


def _rotulo(c, x: float, y: float, texto: str, tamanho: float, maximo: float) -> None:
    """Um rotulo fixo («Nº», «Nome:», «Tel.:»), na letra que o sabe desenhar e reduzido ate caber em `maximo`."""
    f = letras.fonte(texto)
    c.setFont(f, _ajustar(texto, f, tamanho, maximo, 5))
    c.drawString(x, y, texto)


def _letra_que_cabe(texto: str, f: str, tamanho: float, maximo: float) -> float:
    """O tamanho com que o texto cabe em `maximo` pt, sem nunca descer da letra que se le bem: se nem assim cabe, err_galeria_texto."""
    tam = _ajustar(texto, f, tamanho, maximo, LETRA_MIN)
    if _largura(texto, f, tam) > maximo:
        raise ErroRifas("err_galeria_texto", car=texto[:14] + "…")
    return tam


def _linha_autorizacao(texto: str, lingua: str) -> tuple[str, str]:
    """(rotulo, numero) da autorizacao na lingua do bilhete (em ingles se nao ha letra para ela); sem rotulo se a pessoa ja o escreveu («Autorizacao 12/2026»)."""
    texto = texto.strip()
    rotulo = i18n.traduzir("web_galeria_autorizacao", lingua)
    if letras.em_falta(rotulo):
        rotulo = i18n.traduzir("web_galeria_autorizacao", "en")
    return ("" if texto.casefold().startswith(rotulo.split()[0].casefold()) else rotulo), texto


def _autorizacao(c, x: float, y: float, largura: float, rotulo: str, numero: str) -> int:
    """Escreve a autorizacao em letra pequena, numa linha em `y` ou, se nao couber, em duas (o rotulo por cima). Devolve quantas linhas gastou."""
    inteira = f"{rotulo} {numero}".strip()
    f = letras.fonte(inteira)
    linhas = [inteira]
    if rotulo and _largura(inteira, f, LETRA_MIN) > largura:
        linhas = [rotulo, numero]
    c.setFillColorRGB(0.35, 0.35, 0.35)
    for i, linha in enumerate(reversed(linhas)):
        f = letras.fonte(linha)
        c.setFont(f, _letra_que_cabe(linha, f, AUTORIZACAO_MAX, largura))
        c.drawString(x, y + i * 8.5, linha)
    return len(linhas)


def _canto(c, d: Desenho, x: float, yb: float, largura: float, textos: Textos, lingua: str) -> None:
    """O que e opcional, no canto de baixo a direita (ao lado da data, por baixo de «Tel.:»): o preco e o numero da autorizacao. `x` e onde o canto comeca."""
    n = _autorizacao(c, x, yb + 13, largura, *_linha_autorizacao(textos.autorizacao, lingua)) if textos.autorizacao.strip() else 0
    preco = textos.preco.strip()
    if preco:
        f = letras.fonte(preco, True)
        c.setFillColorRGB(*d.principal)
        c.setFont(f, _letra_que_cabe(preco, f, PRECO_MAX, largura))
        c.drawString(x, yb + (24, 27, 32)[n], preco)


def _rifa(c, d: Desenho, x: float, yb: float, w: float, h: float, textos: Textos, numero: str = "0001",
          rotulos: galeria_textos.Bilhete = galeria_textos.BILHETES["pt"], lingua: str = "pt") -> None:
    c.saveState()
    c.setLineWidth(2)
    c.setStrokeColorRGB(*d.principal)
    c.setFillColorRGB(*d.papel)
    c.roundRect(x, yb, w, h, 10, stroke=1, fill=1)
    # talao (esquerda), tracejado a separar
    c.setFillColorRGB(*d.talao)
    c.setLineWidth(0)
    c.roundRect(x + 1, yb + 1, TALAO, h - 2, 9, stroke=0, fill=1)
    c.rect(x + TALAO - 12, yb + 1, 12, h - 2, stroke=0, fill=1)
    c.setStrokeColorRGB(*d.principal)
    c.setLineWidth(1)
    c.setDash(3, 3)
    c.line(x + TALAO, yb + 6, x + TALAO, yb + h - 6)
    c.setDash()
    # numero do talao (a subir)
    c.setFillColorRGB(*d.destaque)
    c.saveState()
    c.translate(x + TALAO / 2 + 6, yb + h / 2 - 25)
    c.rotate(90)
    c.setFont("VeraBd", 19)
    c.drawString(0, 0, numero)
    c.restoreState()
    c.setFillColorRGB(0.35, 0.35, 0.35)
    c.saveState()
    c.translate(x + TALAO / 2 - 12, yb + h / 2 - 8)
    c.rotate(90)
    _rotulo(c, 0, 0, rotulos.numero, 9, 40)
    c.restoreState()
    # parte principal
    bx = x + TALAO + 14
    _enfeite(c, d, x, yb, w, h, bx)
    largura_titulo = (w - 148 - 12) - (bx + 44)
    linhas = []
    if textos.titulo.strip():
        f = letras.fonte(textos.titulo, True)
        linhas, tam = _partir_titulo(textos.titulo, f, largura_titulo)
        c.setFillColorRGB(*d.principal)
        c.setFont(f, tam)
        for i, linha in enumerate(linhas):
            c.drawString(bx + 44, yb + h - (33 if len(linhas) == 1 else 25 + i * 12.5), linha)
    if textos.organizacao.strip():
        f = letras.fonte(textos.organizacao)
        tam = _ajustar(textos.organizacao, f, 8.5, largura_titulo, 5.5)
        c.setFillColorRGB(0.35, 0.35, 0.35)
        c.setFont(f, tam)
        c.drawString(bx + 44, yb + h - (48 if len(linhas) > 1 else 47), textos.organizacao)
    c.setFillColorRGB(0.15, 0.15, 0.15)
    premios = [p for p in textos.premios if p.strip()]
    tam, dispostos = _dispor_premios(premios, w - 148 - 12 - bx + x)   # a largura que ha para os premios
    for linha, f, dx, dy in dispostos:
        c.setFont(f, tam)
        c.drawString(bx + dx, yb + dy, linha)
    if textos.data.strip():
        f = letras.fonte(textos.data, True)
        tam = _ajustar(textos.data, f, 10.5, w - 148 - 12 - bx + x, 7)
        c.setFillColorRGB(*d.principal)
        c.setFont(f, tam)
        c.drawString(bx, yb + 14, textos.data)
    # o numero na parte principal (caixa) e os campos a preencher
    ex = x + w - 148
    c.setFillColorRGB(0.35, 0.35, 0.35)
    _rotulo(c, ex - 6, yb + h - 41, rotulos.numero, 11, 18)            # a caixa do numero comeca 20 pt a direita
    c.setStrokeColorRGB(*d.destaque)
    c.setLineWidth(2.5)
    c.setFillColorRGB(*d.talao)
    c.roundRect(ex + 14, yb + h - 52, 100, 30, 8, stroke=1, fill=1)
    c.setFillColorRGB(*d.destaque)
    c.setFont("VeraBd", 20)
    c.drawString(ex + 14 + (100 - _largura(numero, "VeraBd", 20)) / 2, yb + h - 44, numero)
    c.setFillColorRGB(0.35, 0.35, 0.35)
    c.setLineWidth(0.6)
    c.setStrokeColorRGB(0.5, 0.5, 0.5)
    c.setDash(1, 2)
    for i, rotulo in enumerate((rotulos.nome, rotulos.telefone)):
        yy = yb + h - 76 - i * 24
        _rotulo(c, ex - 6, yy, rotulo, 8, 33)                          # a linha a preencher comeca 36 pt a direita
        c.line(ex + 30, yy - 2, x + w - 14, yy - 2)
    c.setDash()
    _canto(c, d, ex - 6, yb, 128, textos, lingua)                              # ate 26 pt do bordo: ai comeca o losango do «Gala»
    c.restoreState()


def criar_template(desenho: str, textos: Textos, lingua: str = "pt") -> bytes:
    """O PDF do template (a pagina e a rifa, com 2 pt de folga): 1 rifa com talao, numero 0001 duas vezes. `lingua` e a dos rotulos («Nº», «Nome:»,
    «Tel.:») e do texto de exemplo. `ErroRifas` se o desenho nao existe ou os textos nao cabem na letra."""
    d = POR_ID.get(desenho)
    if d is None:
        raise ErroRifas("err_galeria_texto", car="?")
    textos = textos.ou_exemplo(lingua)
    validar(textos)
    from reportlab.pdfgen import canvas
    saida = io.BytesIO()
    c = canvas.Canvas(saida, pagesize=(LARGURA + 2 * MARGEM, ALTURA + 2 * MARGEM), pageCompression=1, invariant=1)   # invariant: mesmos bytes para os mesmos textos
    c.setFillColorRGB(1, 1, 1)
    c.rect(0, 0, LARGURA + 2 * MARGEM, ALTURA + 2 * MARGEM, stroke=0, fill=1)
    _rifa(c, d, MARGEM, MARGEM, LARGURA, ALTURA, textos, rotulos=galeria_textos.bilhete(lingua), lingua=lingua)
    c.save()
    _confirmar_numero(saida.getvalue())
    return saida.getvalue()


def criar_algarismos() -> bytes:
    """O PDF com os algarismos 0-9 na mesma letra do numero do template (VeraBd)."""
    _registar()
    from reportlab.pdfgen import canvas
    saida = io.BytesIO()
    c = canvas.Canvas(saida, pagesize=(520, 110), pageCompression=1, invariant=1)
    c.setFont("VeraBd", 54)
    c.drawString(20, 35, "0123456789")
    c.save()
    return saida.getvalue()
