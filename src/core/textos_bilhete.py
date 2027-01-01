"""#507: um texto diferente em cada bilhete (nomes, mesas...), de uma coluna de uma folha de calculo gravada em CSV: cada linha da lista da um bilhete.

- `ler_tabela` le o CSV (o mesmo leitor da lista do sorteio). No site quem o faz e o browser (`web/frontend/src/textosBilhete.ts`, com os mesmos casos em
  `textosBilhete.casos.json`): ao servidor so chega a coluna escolhida.
- O texto fica num ponto do bilhete (`Textos.x`/`y`, em % da parte que fica com quem compra, sem o talao: a mesma do verso, `InfoTemplate.versos`), sempre
  centrado nele. Um texto comprido encolhe e passa a duas linhas; nunca se corta nem sai do bilhete. Perto do meio de um espaco livre dos desenhos da galeria
  (`lugares.ler_zonas`) o texto nao sai desse espaco.
- **Dados pessoais:** os textos nunca vao em mensagens de erro, registos nem metricas (os erros dizem as linhas da folha de calculo) e o site nao os escreve
  em disco: `motor.gerar(..., em_memoria=True)`.
Tudo em pt. «Caixa» = a parte do bilhete onde se escreve, no sentido em que se le, com a origem no canto inferior esquerdo e y para cima.
"""
from __future__ import annotations

import io
import re
from dataclasses import dataclass

from . import letras, lugares, verso
from .cartao_vencedor import _partir

MAX_BILHETES = 2000                       # com uma lista, bilhetes de cada vez (o site faz o PDF num so pedido, em memoria)
MAX_COLUNAS = 30
TAMANHO, TAMANHO_MIN, TAMANHO_MAX = 14.0, 6.0, 40.0
ENTRELINHA = 1.2
LINHAS = 2
LINHAS_NO_ERRO = 8
_ACIMA, _ABAIXO = 0.8, 0.25               # o que a tinta ocupa acima e abaixo da linha de base (x o tamanho da letra)


# ------------------------------------------------------------------ a lista
@dataclass(frozen=True)
class Tabela:
    """`linhas`: ((n.o da linha na folha de calculo, (celula, ...)), ...), sem as vazias; `colunas`: (titulo, exemplo) de cada uma, conforme haja cabecalho."""
    linhas: tuple = ()
    cabecalho: bool = False

    @property
    def dados(self) -> tuple:
        return self.linhas[1:] if self.cabecalho else self.linhas

    @property
    def colunas(self) -> list:
        n = min(MAX_COLUNAS, max((len(c) for _, c in self.linhas), default=0))
        titulos = self.linhas[0][1] if self.cabecalho and self.linhas else ()
        return [(titulos[i] if i < len(titulos) else "", next((c[i] for _, c in self.dados if i < len(c) and c[i]), "")) for i in range(n)]

    def nomes_das_colunas(self) -> dict:
        """{o que se le: coluna}, para a lista de escolha da app Windows."""
        from .i18n import t
        from .sorteio_lista import _sem_iguais
        return _sem_iguais((titulo or t("web_sorteio_lista_coluna_n", n=i + 1, exemplo=exemplo), i) for i, (titulo, exemplo) in enumerate(self.colunas))

    def primeira_com_letras(self) -> int:
        """A coluna por onde comecar: a primeira que tem um texto e nao so numeros."""
        return next((i for i, (_, exemplo) in enumerate(self.colunas) if any(c.isalpha() for c in exemplo)), 0)

    def coluna(self, i: int) -> tuple:
        """((n.o da linha, texto), ...) da coluna `i`: o que vai em cada bilhete («» = um bilhete sem texto)."""
        return tuple((n, limpo(c[i]) if i < len(c) else "") for n, c in self.dados)


def ler_tabela(texto: str, cabecalho: bool | None = None) -> Tabela:
    """O CSV como tabela. `cabecalho` None = adivinha-se: ha um se a lista tem mais de uma coluna. `sorteio_lista.ErroLista` se nao se consegue ler."""
    from .sorteio_lista import _celulas, _separador
    brutas = [x for x in re.split(r"\r\n|\r|\n", texto) if x.strip()]
    linhas = []
    for n, celulas in enumerate(_celulas(texto, _separador(brutas)), 1):
        while celulas and not celulas[-1]:
            celulas.pop()
        if celulas:
            linhas.append((n, tuple(celulas)))
    if cabecalho is None:
        cabecalho = len(linhas) > 1 and max(len(c) for _, c in linhas) > 1
    return Tabela(tuple(linhas), cabecalho)


def limpo(texto: str) -> str:
    """O texto como se imprime: numa so linha, com as letras compostas e sem carateres invisiveis."""
    return " ".join(verso.limpo(texto).split())


@dataclass(frozen=True)
class Textos:
    """O que se pede ao motor (`motor.Trabalho.textos`)."""
    linhas: tuple                         # como `Tabela.coluna`: a 1.a linha vai para o 1.o bilhete, e assim por diante (uma serie a seguir a outra)
    x: float = 50.0                       # onde fica o meio do texto: % da largura (da esquerda) e da altura (de cima) da caixa
    y: float = 50.0
    tamanho: float = TAMANHO              # a maior letra; so encolhe


def de_campos(linhas: tuple, x: str, y: str, tamanho: str, info=None) -> Textos:
    """Os `Textos` das caixas de texto da app Windows: vazias, o sitio sugerido para o modelo e a letra do costume. Levanta `int_invalido`."""
    from .i18n import t
    from .pedido import ler_inteiro
    sx, sy = sugestao(info) if info is not None and info.versos else (50, 50)
    return Textos(linhas, *(ler_inteiro(v, t(nome)) if v.strip() else omissao
                            for v, nome, omissao in ((x, "web_textos_x", sx), (y, "web_textos_y", sy), (tamanho, "web_textos_tamanho", TAMANHO))))


def contagem(bilhetes: int, linhas: int) -> tuple[str, dict] | None:
    """(chave, parametros) do aviso quando a lista e os bilhetes nao batem certo; None se batem."""
    if linhas == bilhetes:
        return None
    return ("web_textos_a_mais" if linhas > bilhetes else "web_textos_a_menos"), {"linhas": linhas, "bilhetes": bilhetes, "n": abs(linhas - bilhetes)}


def fim_certo(tr, linhas: int) -> int:
    """O «Ate» com que o pedido `tr` faz um bilhete para cada linha (com varias series pode sobrar algum)."""
    from . import series
    por_serie = -(-max(1, linhas) // max(1, len(tr.prefixos)))
    return series.numero_na_ordem(tr.inicio, tr.saltar, por_serie - 1, tr.passo)


# ------------------------------------------------------------------ onde fica
def _caixa(info) -> tuple[float, float]:
    if not info.versos:
        from .motor import ErroRifas
        raise ErroRifas("err_textos_modelo")
    return verso.caixa_do_texto(info)


def _livres(info) -> list:
    """Os espacos livres do desenho (so os da galeria os dizem), nas coordenadas da caixa."""
    if verso.leitura(info) != 0 or not info.versos:
        return []
    x0, _, x1, y1 = info.versos[0]
    ox, oy, topo = info.caixa[0] + x0, info.caixa[3] - y1, info.caixa[3] - info.versos[0][1]
    saida = []
    for _, (a, b, c, d) in info.zonas:
        a, b, c, d = max(a, ox), max(b, oy), min(c, info.caixa[0] + x1), min(d, topo)
        if c - a > 40 and d - b > 12:
            saida.append((a - ox, b - oy, c - ox, d - oy))
    return saida


def sugestao(info) -> tuple[int, int]:
    """O ponto (x, y) por onde comecar: o meio do maior espaco livre do desenho ou, se nao se conhece nenhum, o meio do bilhete."""
    livres = _livres(info)
    if not livres:
        return 50, 50
    w, h = _caixa(info)
    a, b, c, d = max(livres, key=lambda r: (r[2] - r[0]) * (r[3] - r[1]))
    return round(50 * (a + c) / w), round(100 - 50 * (b + d) / h)


def _espaco(info, t: Textos) -> tuple[float, float, float, float, float]:
    """(meio x, meio y, largura, chao, teto) do que o texto pode ocupar: nunca sai do bilhete; com o ponto perto do meio de um espaco livre, nem desse espaco."""
    w, h = _caixa(info)
    x, y = w * min(100.0, max(0.0, t.x)) / 100, h * (1 - min(100.0, max(0.0, t.y)) / 100)
    dentro = [r for r in _livres(info) if r[1] <= y <= r[3] and 2 * min(x - r[0], r[2] - x) >= 0.7 * (r[2] - r[0])]
    a, b, c, d = max(dentro, key=lambda r: min(x - r[0], r[2] - x)) if dentro else (0.0, 0.0, w, h)
    return x, y, 2 * min(x - a, c - x), b, d


# ------------------------------------------------------------------ o texto
@dataclass(frozen=True)
class Arranjo:
    """Um texto pronto a desenhar na caixa: cada linha com o seu x (para a esquerda) e a linha de base."""
    fonte: str
    tamanho: float
    linhas: tuple                         # ((x, y, largura, texto), ...)

    @property
    def ret(self) -> tuple:
        """O que a tinta ocupa, na caixa."""
        return (min(x for x, *_ in self.linhas), min(y for _, y, *_ in self.linhas) - _ABAIXO * self.tamanho,
                max(x + w for x, _, w, _ in self.linhas), max(y for _, y, *_ in self.linhas) + _ACIMA * self.tamanho)


def _arranjar(texto: str, espaco: tuple, maximo: float) -> Arranjo | None:
    """O texto com a maior letra em que cabe; None se nem na mais pequena. Primeiro numa so linha, se nao encolher para menos de 60 %; senao em duas.
    So se parte uma palavra a meio quando nao ha outra maneira."""
    from reportlab.pdfbase.pdfmetrics import stringWidth
    x, y, largura, chao, teto = espaco
    fonte = letras.fonte(texto, True)
    numa_linha = max(0.0, 2 * largura // stringWidth(texto, fonte, 1) / 2)            # a letra (de meio em meio ponto) em que cabe numa so linha
    for quantas, minimo, cortar in ((1, max(TAMANHO_MIN, 0.6 * maximo), False), (LINHAS, TAMANHO_MIN, False), (LINHAS, TAMANHO_MIN, True)):
        tamanho = min(maximo, numa_linha) if quantas == 1 else maximo
        while tamanho >= minimo:
            linhas = _partir(texto, fonte, tamanho, largura, cortar) if largura >= tamanho else None
            altura = tamanho * (_ACIMA + _ABAIXO + ENTRELINHA * (len(linhas) - 1)) if linhas else 0.0
            if linhas and len(linhas) <= quantas and altura <= teto - chao:
                # a altura das maiusculas ao meio do ponto, sem sair por cima nem por baixo
                base = y + ((len(linhas) - 1) / 2) * ENTRELINHA * tamanho - 0.36 * tamanho
                base = min(teto - _ACIMA * tamanho, max(chao + altura - _ACIMA * tamanho, base))
                larguras = [stringWidth(li, fonte, tamanho) for li in linhas]
                return Arranjo(fonte, tamanho, tuple((x - w / 2, base - i * ENTRELINHA * tamanho, w, li) for i, (li, w) in enumerate(zip(linhas, larguras))))
            tamanho -= 0.5
    return None


def _numeros(linhas: list) -> str:
    return ", ".join(map(str, linhas[:LINHAS_NO_ERRO])) + ("…" if len(linhas) > LINHAS_NO_ERRO else "")


def arranjar(t: Textos, info) -> list:
    """O `Arranjo` de cada linha da lista (None nas que nao tem texto). Ve a lista toda e levanta, com os numeros das linhas e nunca com o texto:
    `err_textos_modelo`, `err_textos_muitos`, `err_textos_letra` e `err_textos_comprido`."""
    from .motor import ErroRifas
    if len(t.linhas) > MAX_BILHETES:
        raise ErroRifas("err_textos_muitos", max=MAX_BILHETES)
    espaco, maximo = _espaco(info, t), min(TAMANHO_MAX, max(TAMANHO_MIN, t.tamanho))
    linhas = [(n, limpo(texto)) for n, texto in t.linhas]
    if sem_letra := [n for n, texto in linhas if texto and letras.em_falta(texto)]:
        raise ErroRifas("err_textos_letra", linhas=_numeros(sem_letra))
    arranjos = [_arranjar(texto, espaco, maximo) if texto else None for _, texto in linhas]
    if compridos := [n for (n, texto), a in zip(linhas, arranjos) if texto and a is None]:
        raise ErroRifas("err_textos_comprido", linhas=_numeros(compridos))
    return arranjos


def tapa(arranjos: list, info, ocupado: list) -> bool:
    """Algum texto fica por cima do que ja la esta (`ocupado`: numeros, logotipo, QR e codigo de barras, em coordenadas do PDF do modelo)?"""
    m = verso.matriz(info.versos[0], verso.leitura(info), info.altura)
    for a in arranjos:
        if a is None:
            continue
        x0, y0, x1, y1 = a.ret
        xs, ys = zip(*((m[0] * x + m[2] * y + m[4] + info.caixa[0], m[1] * x + m[3] * y + m[5] + info.caixa[1]) for x in (x0, x1) for y in (y0, y1)))
        if any(lugares.tocam((min(xs), min(ys), max(xs), max(ys)), o) for o in ocupado):
            return True
    return False


def cor(info, arranjos: list, imagem, escala: float) -> float:
    """O cinzento (0 = preto) em que os textos se leem sobre o desenho: preto ou, num fundo escuro, branco. `imagem`: o modelo sem numeros em tons de cinzento."""
    feitos = [a.ret for a in arranjos if a is not None]
    if not feitos:
        return 0.0
    m = verso.matriz(info.versos[0], verso.leitura(info), info.altura)
    cantos = [(x, y) for r in feitos for x in (r[0], r[2]) for y in (r[1], r[3])]
    xs, ys = zip(*((m[0] * x + m[2] * y + m[4], info.altura - (m[1] * x + m[3] * y + m[5])) for x, y in cantos))
    a, b = max(0, int(min(xs) * escala)), max(0, int(min(ys) * escala))
    c, d = min(imagem.width, int(max(xs) * escala) + 1), min(imagem.height, int(max(ys) * escala) + 1)
    if c <= a or d <= b:
        return 0.0
    return 1.0 if imagem.crop((a, b, c, d)).resize((1, 1), 4).getpixel((0, 0)) < 110 else 0.0      # 4 = BOX: a media


def pdf_das_folhas(folhas: list, tamanho: tuple, cinzento: float) -> bytes:
    """Um PDF com uma pagina por folha, so com os textos dela: `folhas` = [[(matriz, Arranjo)]]. As letras vao uma so vez, com os carateres usados."""
    from reportlab.pdfgen import canvas
    dados = io.BytesIO()
    cv = canvas.Canvas(dados, pagesize=tamanho, invariant=1)
    for folha in folhas:
        for matriz, a in folha:
            cv.saveState()
            cv.transform(*matriz)
            cv.setFillGray(cinzento)
            cv.setFont(a.fonte, a.tamanho)
            for x, y, _, texto in a.linhas:
                cv.drawString(x, y, texto)
            cv.restoreState()
        cv.showPage()
    cv.save()
    return dados.getvalue()
