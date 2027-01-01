"""M4: galeria de templates prontos, para quem nao sabe fazer o template no Canva.

Cada desenho e UMA rifa (535 x 152 pt, 189 x 54 mm; ha mais dois tamanhos, `TAMANHOS`) com talao: o numero 0001 aparece duas vezes (talao e parte principal), como o motor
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

from . import barras as codigo_de_barras
from . import galeria_enfeites, galeria_textos, i18n, letras, lugares, pdftexto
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
class Tamanho:
    id: str
    largura: float             # pt, a rifa sem a folga da pagina (`MARGEM`)
    altura: float
    por_folha: int             # quantas cabem numa A4 com a margem do costume (5 mm): o motor confirma-o nos testes

    def rotulo(self) -> str:
        """«8 (98 × 70 mm)»: igual em todas as linguas."""
        return f"{self.por_folha} ({self.largura / _PT_POR_MM:.0f} × {self.altura / _PT_POR_MM:.0f} mm)"


# O de sempre (uma tira a toda a largura da folha) e dois de meia largura, em 2 colunas de 4 e de 5: a mesma rifa com outra arrumacao (`_rifa_estreita`)
TAMANHOS = (Tamanho("grande", LARGURA, ALTURA, 5), Tamanho("medio", 279.0, 199.0, 8), Tamanho("pequeno", 279.0, 158.0, 10))
TAMANHO_POR_ID = {t.id: t for t in TAMANHOS}
_PT_POR_MM = 72 / 25.4
TALAO_ESTREITO = 48.0                    # largura do talao nos tamanhos de meia largura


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


def id_do_rotulo(rotulo: str) -> str:
    """O id do tamanho a partir do que a lista da app Windows mostra (`Tamanho.rotulo`); o de sempre se nao for nenhum."""
    return next((t.id for t in TAMANHOS if t.rotulo() == rotulo), TAMANHOS[0].id)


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


def _dispor_premios(premios: list[str], largura: float, cima: float | None = None,
                    baixo: float = PREMIOS_BAIXO) -> tuple[float, list[tuple[str, str, float, float]]]:
    """A letra dos premios (a mesma em todos) e, para cada um, (texto, fonte, x, y) a contar do canto de baixo da rifa e da margem dos textos.
    Com mais de `POR_COLUNA`, experimenta-se numa coluna de linhas mais juntas e em duas colunas repartidas conforme o texto; fica a letra maior.
    Com `cima` (a linha mais alta) e `baixo` (o fundo) o espaco e outro, o dos tamanhos de meia largura: ai as linhas apertam-se e ha duas colunas logo que ajude."""
    if not premios:
        return PREMIO_MAX, []
    fontes = [letras.fonte(p) for p in premios]
    em = [_largura(p, f, 1) for p, f in zip(premios, fontes, strict=True)]                       # a largura de cada um com letra de 1 pt
    n = len(premios)
    topo = PREMIOS_TOPO if cima is None else cima

    def letra(filas: int, em_total: float, livre: float) -> float:
        altura = (topo - baixo) / ((filas - 1) * PREMIOS_ENTRELINHA + 0.24)        # 0,24: o que as letras descem abaixo da ultima linha
        cabe = min(PREMIO_MAX if filas <= POR_COLUNA else PREMIO_CHEIO, livre / max(em_total, 0.01), altura)
        return max(PREMIO_MIN, math.floor(cabe * 4) / 4)                                          # de 0,25 em 0,25 pt

    filas, tam = n, letra(n, max(em), largura)
    if n > POR_COLUNA or cima is not None:
        for k in range((n + 1) // 2, min(POR_COLUNA + 1, n)):                                              # k premios na 1.a coluna, os outros na 2.a
            t2 = letra(k, max(em[:k]) + max(em[k:]), largura - PREMIOS_GOTEIRA)
            if t2 > tam or (t2 == tam and filas == n and n > POR_COLUNA):                                            # com a mesma letra, as duas colunas ficam mais folgadas
                filas, tam = k, t2
    x2 = 0.0
    if filas < n:                                                                                  # a 2.a coluna comeca a meio, ou onde os textos deixarem
        x2 = min(max(largura / 2 + PREMIOS_GOTEIRA / 2, max(em[:filas]) * tam + PREMIOS_GOTEIRA), largura - max(em[filas:]) * tam)
    p, y = PREMIOS_PASSO, PREMIOS_CIMA
    if cima is not None:
        y = cima
        if filas > 1:
            p = min(PREMIOS_PASSO, tam * 1.5, (cima - baixo - tam * 0.24) / (filas - 1))
    elif filas > POR_COLUNA:                                                                         # a coluna cheia sobe e aperta as linhas para caber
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


def _papel_e_talao(c, d: Desenho, x: float, yb: float, w: float, h: float, talao: float, numero: str, rotulos: galeria_textos.Bilhete) -> None:
    """O fundo da rifa e o talao a esquerda, com o numero a subir."""
    c.setLineWidth(2)
    c.setStrokeColorRGB(*d.principal)
    c.setFillColorRGB(*d.papel)
    c.roundRect(x, yb, w, h, 10, stroke=1, fill=1)
    # talao (esquerda), tracejado a separar
    c.setFillColorRGB(*d.talao)
    c.setLineWidth(0)
    c.roundRect(x + 1, yb + 1, talao, h - 2, 9, stroke=0, fill=1)
    c.rect(x + talao - 12, yb + 1, 12, h - 2, stroke=0, fill=1)
    c.setStrokeColorRGB(*d.principal)
    c.setLineWidth(1)
    c.setDash(3, 3)
    c.line(x + talao, yb + 6, x + talao, yb + h - 6)
    c.setDash()
    # numero do talao (a subir)
    c.setFillColorRGB(*d.destaque)
    c.saveState()
    c.translate(x + talao / 2 + 6, yb + h / 2 - 25)
    c.rotate(90)
    c.setFont("VeraBd", 19)
    c.drawString(0, 0, numero)
    c.restoreState()
    c.setFillColorRGB(0.35, 0.35, 0.35)
    c.saveState()
    c.translate(x + talao / 2 - 12, yb + h / 2 - 8)
    c.rotate(90)
    _rotulo(c, 0, 0, rotulos.numero, 9, 40)
    c.restoreState()


def _zona_do_talao(x: float, yb: float, h: float, talao: float) -> tuple:
    """O logotipo vai para o cimo do talao, por cima do numero (o prefixo de uma serie cresce para baixo)."""
    return "logo", (x + 4, yb + h / 2 + 30, x + talao - 4, yb + h - 4)


def _zona_do_icone(bx: float, yb: float, h: float, largura: float, cimo_dos_premios: float) -> tuple:
    """O QR (que leva fundo branco) fica no lugar do icone, na parte que o comprador guarda: ao lado do titulo e por cima dos premios."""
    return "qr", (bx, cimo_dos_premios + 1.5, bx + largura, yb + h - 4)


def _rifa(c, d: Desenho, x: float, yb: float, w: float, h: float, textos: Textos, numero: str = "0001",
          rotulos: galeria_textos.Bilhete = galeria_textos.BILHETES["pt"], lingua: str = "pt") -> list:
    """Desenha a rifa e devolve os espacos livres para o logotipo e o QR (`lugares.texto_das_zonas`)."""
    c.saveState()
    _papel_e_talao(c, d, x, yb, w, h, TALAO, numero, rotulos)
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
    direita = bx                                                       # ate onde vai o texto, para saber o que fica livre (codigo de barras)
    for linha, f, dx, dy in dispostos:
        c.setFont(f, tam)
        c.drawString(bx + dx, yb + dy, linha)
        direita = max(direita, bx + dx + _largura(linha, f, tam))
    if textos.data.strip():
        f = letras.fonte(textos.data, True)
        tam = _ajustar(textos.data, f, 10.5, w - 148 - 12 - bx + x, 7)
        c.setFillColorRGB(*d.principal)
        c.setFont(f, tam)
        c.drawString(bx, yb + 14, textos.data)
        direita = max(direita, bx + _largura(textos.data, f, tam))
    # o numero na parte principal (caixa) e os campos a preencher
    ex = x + w - 148
    c.setFillColorRGB(0.35, 0.35, 0.35)
    _rotulo(c, ex - 6, yb + h - 41, rotulos.numero, 11, 18)            # a caixa do numero comeca 20 pt a direita
    c.setStrokeColorRGB(*d.destaque)
    c.setLineWidth(2.5)
    c.setFillColorRGB(*d.talao)
    caixa, alto = lugares.caixa_do_numero(w, h)
    c.roundRect(ex + 14, yb + h - 52, caixa, alto, 8, stroke=1, fill=1)
    c.setFillColorRGB(*d.destaque)
    c.setFont("VeraBd", 20)
    c.drawString(ex + 14 + (caixa - _largura(numero, "VeraBd", 20)) / 2, yb + h - 44, numero)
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
    zonas = [_zona_do_talao(x, yb, h, TALAO)]
    if not textos.preco.strip() and not textos.autorizacao.strip():          # o canto de baixo a direita esta vazio, por baixo de «Tel.:»
        zonas += [("logo", (ex - 6, yb + 10, ex + 122, yb + h - 103)), ("qr", (ex - 6, yb + 10, ex + 36, yb + h - 103))]
    # o codigo de barras: a direita dos premios e da data (livre com premios curtos) ou, sem preco nem autorizacao, por baixo de «Tel.:»
    zonas += _zonas_de_barras((direita + 10, yb + 14, ex - 10, yb + 58))
    if not textos.preco.strip() and not textos.autorizacao.strip():
        zonas += _zonas_de_barras((ex - 6, yb + 12, ex + 122, yb + 47))
    return [*zonas, _zona_do_icone(bx, yb, h, 42, yb + max((dy for *_, dy in dispostos), default=0.0) + tam * 0.78)]


def _zonas_de_barras(ret: tuple) -> list:
    """A zona do codigo de barras, so se la couber o de um numero curto («0001»): senao nao se oferece."""
    x0, y0, x1, y1 = ret
    return [("barras", ret)] if codigo_de_barras.cabe(x1 - x0, y1 - y0, codigo_de_barras.n_modulos("0001")) else []


def _nao_cabe() -> ErroRifas:
    return ErroRifas("err_galeria_nao_cabe")


def _em_linhas(texto: str, f: str, maximo: float, maior: float, maior_2: float) -> tuple[list[str], float]:
    """O texto numa linha (letra entre `maior` e `maior_2`) ou em duas (de `maior_2` para baixo), partido entre palavras ou, sem espacos, a meio de uma; se nem com
    a letra mais pequena que se le (`LETRA_MIN`) cabe em `maximo` pt, err_galeria_nao_cabe."""
    texto = texto.strip()
    tam = _ajustar(texto, f, maior, maximo, maior_2)
    if _largura(texto, f, tam) <= maximo:
        return [texto], tam
    palavras = [(texto[:i].rstrip(), texto[i:].lstrip()) for i, c in enumerate(texto) if c == " "]
    letras_ = [(texto[:i].rstrip(), texto[i:].lstrip()) for i in range(1, len(texto)) if not unicodedata.combining(texto[i])]
    for cortes in (palavras, letras_):
        if cortes:
            linhas = [t.strip(" ·") for t in min(cortes, key=lambda par: max(_largura(t, f, 10) for t in par))]          # «Associação · Festa»: o ponto sai
            tam = min(_ajustar(t, f, maior_2, maximo, LETRA_MIN) for t in linhas)
            if all(_largura(t, f, tam) <= maximo for t in linhas):
                return linhas, tam
    raise _nao_cabe()


def _enfeite_estreito(c, d: Desenho, x: float, yb: float, w: float, h: float, bx: float) -> None:
    """O enfeite nos tamanhos de meia largura. Os motivos contam com o talao de 62 pt e, em cima, com a coluna do numero a direita (que aqui nao ha): recua-se `x` e
    desenha-se a faixa de cima noutra passagem, com a rifa a fingir que e mais larga, cada passagem recortada ao seu lugar."""
    recuo = TALAO - TALAO_ESTREITO
    passagens = [(0.0, h, 0.0)]                                        # (de, ate, largura a mais)
    if d.enfeite in galeria_enfeites.MOTIVOS:
        passagens = [(0.0, h - 15, 0.0), (h - 15, h, 144.0)]
    for de, ate, mais in passagens:
        c.saveState()
        p = c.beginPath()
        p.rect(x + TALAO_ESTREITO + 2, yb + de, w - TALAO_ESTREITO - 4, ate - de)
        c.clipPath(p, stroke=0, fill=0)
        _enfeite(c, d, x - recuo, yb, w + recuo + mais, h, bx)
        c.restoreState()


def _rifa_estreita(c, d: Desenho, x: float, yb: float, w: float, h: float, textos: Textos, numero: str, rotulos: galeria_textos.Bilhete, lingua: str,
                   folgada: bool) -> list:
    """A rifa de meia largura: de cima para baixo, o titulo e a organizacao, os premios, o numero com o preco ao lado, «Nome» e «Tel.» e, no fundo, a data e a
    autorizacao. Os premios ficam com o que sobrar; se nao couberem com letra que se leia, err_galeria_nao_cabe.
    Devolve os espacos livres para o logotipo e o QR, como `_rifa`.
    `folgada`: uma linha para «Nome» e outra para «Tel.», e o titulo parte-se em dois antes de encolher muito; senao poupa-se altura para os premios."""
    c.saveState()
    _papel_e_talao(c, d, x, yb, w, h, TALAO_ESTREITO, numero, rotulos)
    bx = x + TALAO_ESTREITO + 14
    largura = x + w - 10 - bx
    fundo = largura - 14                                               # as linhas de baixo param antes do losango do «Gala»
    _enfeite_estreito(c, d, x, yb, w, h, bx)
    cinza = (0.35, 0.35, 0.35)

    def escrever(linhas: list[str], f: str, tam: float, px: float, y: float, passo: float, cor: tuple) -> float:
        """As linhas a partir de `y` para baixo; devolve onde ficou a ultima."""
        c.setFillColorRGB(*cor)
        c.setFont(f, tam)
        for i, linha in enumerate(linhas):
            c.drawString(px, y - i * passo, linha)
        return y - (len(linhas) - 1) * passo

    # em cima, ao lado do icone
    y = yb + h - 20
    cabeca = largura - 42 - (12 if d.enfeite == "losangos" else 0)     # o losango do canto do «Gala» tambem esta em cima
    if textos.titulo.strip():
        f = letras.fonte(textos.titulo, True)
        linhas, tam = _em_linhas(textos.titulo, f, cabeca, 17, 11 if folgada else 9.5)
        y = escrever(linhas, f, tam, bx + 42, yb + h - (32 if len(linhas) == 1 else 29), tam * 1.12, d.principal)
    if textos.organizacao.strip():
        f = letras.fonte(textos.organizacao)
        linhas, tam = _em_linhas(textos.organizacao, f, cabeca, 8.5, 7.5 if folgada else LETRA_MIN)
        y = escrever(linhas, f, tam, bx + 42, y - 11.5, tam * 1.12, cinza)
    premios_cima = min(y - 12, yb + h - (64 if folgada else 60))       # por baixo do icone
    # em baixo: a data e a autorizacao, na mesma linha se couberem as duas
    y = yb + 13
    datas, f_data, tam_data = [], "Vera", 0.0
    if textos.data.strip():
        f_data = letras.fonte(textos.data, True)
        datas, tam_data = _em_linhas(textos.data, f_data, fundo, 10, 8)
    if textos.autorizacao.strip():
        rotulo, n_aut = _linha_autorizacao(textos.autorizacao, lingua)
        inteira = f"{rotulo} {n_aut}".strip()
        f = letras.fonte(inteira)
        livre = fundo - 10 - _largura(inteira, f, LETRA_MIN)
        if len(datas) == 1 and _largura(datas[0], f_data, 8.5) <= livre:                       # a data encolhe um nada para poupar uma linha aos premios
            tam_data = _ajustar(datas[0], f_data, tam_data, livre, 8.5)
            livre = fundo - 10 - _largura(datas[0], f_data, tam_data)
            _autorizacao(c, bx + fundo - _largura(inteira, f, _ajustar(inteira, f, AUTORIZACAO_MAX, livre, LETRA_MIN)), y, livre, rotulo, n_aut)
        else:
            y += _autorizacao(c, bx, y, fundo, rotulo, n_aut) * 8.5 + 1.5
    if datas:
        y += (len(datas) - 1) * tam_data * 1.12
        escrever(datas, f_data, tam_data, bx, y, tam_data * 1.12, d.principal)
        y += tam_data * 0.75 + 0.5
    # «Nome» e «Tel.»: uma linha para cada um ou os dois na mesma
    c.setFillColorRGB(*cinza)
    c.setLineWidth(0.6)
    c.setStrokeColorRGB(0.5, 0.5, 0.5)
    c.setDash(1, 2)

    def campo(rotulo: str, x0: float, x1: float, y: float) -> None:
        _rotulo(c, x0, y, rotulo, 8, 33)
        f = letras.fonte(rotulo)
        c.line(x0 + _largura(rotulo, f, _ajustar(rotulo, f, 8, 33, 5)) + 3, y - 2, x1, y - 2)

    y += 14 if folgada else 13
    if folgada:
        campo(rotulos.telefone, bx, bx + largura, y)
        y += 17
        campo(rotulos.nome, bx, bx + largura, y)
    else:
        campo(rotulos.nome, bx, bx + largura * 0.56, y)
        campo(rotulos.telefone, bx + largura * 0.56 + 6, bx + largura, y)
    c.setDash()
    # o numero, e o preco ao lado
    y += 9
    (caixa, alto), tam_numero = lugares.caixa_do_numero(w, h), 20 if h > 180 else 17
    _rotulo(c, bx, y + alto / 2 - 4, rotulos.numero, 11, 18)
    c.setStrokeColorRGB(*d.destaque)
    c.setLineWidth(2)
    c.setFillColorRGB(*d.talao)
    c.roundRect(bx + 20, y, caixa, alto, 7, stroke=1, fill=1)
    c.setFillColorRGB(*d.destaque)
    c.setFont("VeraBd", tam_numero)
    c.drawString(bx + 20 + (caixa - _largura(numero, "VeraBd", tam_numero)) / 2, y + alto / 2 - tam_numero * 0.365, numero)
    if textos.preco.strip():
        f = letras.fonte(textos.preco, True)
        linhas, tam = _em_linhas(textos.preco, f, largura - 122, 16, 10)
        meio = y + alto / 2 - tam * 0.365
        escrever(linhas, f, tam, bx + 122, meio + (len(linhas) - 1) * tam * 0.56, tam * 1.12, d.principal)
    # no meio, os premios
    tam, dispostos = _dispor_premios([p for p in textos.premios if p.strip()], largura, premios_cima, y + alto + 2)
    if tam < LETRA_MIN:
        raise _nao_cabe()
    c.setFillColorRGB(0.15, 0.15, 0.15)
    direita = bx
    for linha, f, dx, py in dispostos:
        c.setFont(f, tam)
        c.drawString(bx + dx, py, linha)
        direita = max(direita, bx + dx + _largura(linha, f, tam))
    c.restoreState()
    zonas = [_zona_do_talao(x, yb, h, TALAO_ESTREITO)]
    if not textos.preco.strip():                                       # ao lado do numero, onde iria o preco
        zonas.append(("logo", (bx + 118, y - 1, bx + largura, y + alto + 1)))
        zonas += _zonas_de_barras((bx + 118, y - 1, bx + largura, y + alto + 1))          # ao lado do numero
    zonas += _zonas_de_barras((direita + 8, y + alto + 4, bx + largura, premios_cima))    # ou a direita dos premios
    return [*zonas, _zona_do_icone(bx, yb, h, 40.5, premios_cima + tam * 0.78)]


def _desenhar(d: Desenho, t: Tamanho, textos: Textos, lingua: str, folgada: bool) -> bytes:
    from reportlab.pdfgen import canvas
    largura, altura = t.largura + 2 * MARGEM, t.altura + 2 * MARGEM
    saida = io.BytesIO()
    c = canvas.Canvas(saida, pagesize=(largura, altura), pageCompression=1, invariant=1)   # invariant: mesmos bytes para os mesmos textos
    c.setFillColorRGB(1, 1, 1)
    c.rect(0, 0, largura, altura, stroke=0, fill=1)
    rotulos = galeria_textos.bilhete(lingua)
    if t.largura == LARGURA:
        zonas = _rifa(c, d, MARGEM, MARGEM, t.largura, t.altura, textos, rotulos=rotulos, lingua=lingua)
    else:
        zonas = _rifa_estreita(c, d, MARGEM, MARGEM, t.largura, t.altura, textos, "0001", rotulos, lingua, folgada)
    c.setKeywords(lugares.texto_das_zonas(zonas))                       # nada disto se ve: diz ao motor onde ha espaco para o logotipo e o QR
    c.save()
    return saida.getvalue()


def criar_template(desenho: str, textos: Textos, lingua: str = "pt", tamanho: str = "grande") -> bytes:
    """O PDF do template (a pagina e a rifa, com 2 pt de folga): 1 rifa com talao, numero 0001 duas vezes. `lingua` e a dos rotulos («Nº», «Nome:»,
    «Tel.:») e do texto de exemplo; `tamanho`, um id de `TAMANHOS`. `ErroRifas` se o desenho ou o tamanho nao existem ou os textos nao cabem."""
    d, t = POR_ID.get(desenho), TAMANHO_POR_ID.get(tamanho)
    if d is None or t is None:
        raise ErroRifas("err_galeria_texto", car="?")
    textos = textos.ou_exemplo(lingua)
    validar(textos)
    try:                                                               # o medio so se aperta se os premios precisarem do espaco
        pdf = _desenhar(d, t, textos, lingua, t.id == "medio")
    except ErroRifas as e:
        if t.id != "medio" or e.chave != "err_galeria_nao_cabe":
            raise
        pdf = _desenhar(d, t, textos, lingua, False)
    _confirmar_numero(pdf)
    return pdf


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
