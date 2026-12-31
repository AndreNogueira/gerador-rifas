"""#504: o verso do bilhete (regras, contactos): onde fica em cada bilhete, com que letra cabe e como se espelha na folha.

Depois de cada folha vem a do verso, para imprimir dos dois lados a virar pela **margem comprida**. A folha ao alto vira pelo eixo vertical (o que esta a
esquerda passa para a direita); a folha deitada vira pelo eixo horizontal (o de cima passa para baixo): `espelhar`. O texto fica sempre direito para quem vira
o BILHETE como a pagina de um livro, esteja a folha ao alto ou deitada e o bilhete direito ou rodado; por isso, numa folha deitada, aparece de cabeca para
baixo no PDF. O texto vai so na parte que fica com quem compra (sem o talao) e afastado do corte, porque as impressoras desviam o verso um ou dois milimetros.

`partes_do_verso` descobre, ao analisar o modelo, a parte de cada bilhete onde se escreve. Com uma so rifa no modelo a zona ja se conhece (`celula`); com
varias, o motor so sabe onde estao os numeros: deduz-se da grelha que eles formam, da tinta da pagina e das linhas que se repetem em todos os bilhetes.
Se os numeros nao formam uma grelha nao se adivinha: `err_verso_modelo`.
O texto e da pessoa: nunca vai em mensagens de erro, registos nem metricas (so a letra que falta). Tudo em pt, com y para baixo, salvo indicacao.
"""
from __future__ import annotations

import unicodedata
from dataclasses import dataclass

from PIL import Image, ImageChops

MAX_TEXTO = 600                          # carateres
TAMANHO_MAX, TAMANHO_MIN = 11.0, 6.0     # a maior letra em que o texto cabe; abaixo de 6 pt nao se le
ENTRELINHA = 1.25
FOLGA = 3 * 72 / 25.4                    # 3 mm ate ao corte (ou 8 % do lado, nos bilhetes pequenos)
_DESVIO = 4.0                            # o que os numeros de exemplo podem fugir da grelha (nem todos tem a mesma largura)


def limpo(texto: str) -> str:
    """O texto como se imprime: letras compostas (NFC), sem carateres invisiveis nem espacos a mais, com as mudancas de linha que a pessoa escreveu."""
    linhas = [" ".join(x.split()) for x in unicodedata.normalize("NFC", texto).replace("\r\n", "\n").replace("\r", "\n").split("\n")]
    linhas = ["".join(c for c in x if c not in "\ufe0e\ufe0f" and unicodedata.category(c) not in ("Cc", "Cf")) for x in linhas]
    return "\n".join(linhas).strip("\n")


# ------------------------------------------------------------------ onde fica
def espelhar(ret: tuple, largura: float, altura: float) -> tuple:
    """Onde o retangulo (x0, y0, x1, y1) da frente fica no verso da folha, virada pela margem comprida."""
    x0, y0, x1, y1 = ret
    return (largura - x1, y0, largura - x0, y1) if largura <= altura else (x0, altura - y1, x1, altura - y0)


def rotacao_espelhada(rot: int, largura: float, altura: float) -> int:
    """O angulo (anti-horario) do texto no verso para um bilhete que na frente se le rodado `rot`: o cimo do bilhete e o mesmo dos dois lados."""
    return (-rot if largura <= altura else 180 - rot) % 360


def matriz(ret: tuple, rot: int, altura: float) -> tuple:
    """Matriz PDF (y para cima) que poe uma caixa com a origem no canto inferior esquerdo e o tamanho de `ret` (trocado, se `rot` e 90 ou 270) em `ret`."""
    x0, x1, yb, yt = ret[0], ret[2], altura - ret[3], altura - ret[1]
    return {0: (1, 0, 0, 1, x0, yb), 90: (0, 1, -1, 0, x1, yb), 180: (-1, 0, 0, -1, x1, yt), 270: (0, -1, 1, 0, x0, yt)}[rot]


def leitura(info) -> int:
    """Como se le o bilhete no modelo: direito se algum dos seus numeros esta direito; senao, como eles."""
    rots = {s.rot for s in info.slots if s.campo == 1}
    return 0 if 0 in rots or len(rots) != 1 else rots.pop()


def _uniao(caixas: list) -> tuple:
    return min(c[0] for c in caixas), min(c[1] for c in caixas), max(c[2] for c in caixas), max(c[3] for c in caixas)


def _caixa_do_slot(s) -> tuple:
    r = s.caixa(0.0)
    return r.x0, r.y0, r.x1, r.y1


def _grelha(info) -> list | None:
    """[(dx, dy)] de cada bilhete em relacao ao 1.o, ou None se os numeros nao se repetem numa grelha regular."""
    centros = []
    for k in range(1, info.n_campos + 1):
        cs = [_caixa_do_slot(s) for s in info.slots if s.campo == k]
        rots = [s.rot for s in info.slots if s.campo == k]
        centros.append(sorted(((c[0] + c[2]) / 2, (c[1] + c[3]) / 2, r) for c, r in zip(cs, rots, strict=True)))
    desvios = []
    for c in centros:
        # os dois numeros podem estar na mesma coluna e trocar de ordem por uma fracao de ponto: experimentam-se as duas
        for ordem in (c, c[::-1]):
            ds = [(a[0] - b[0], a[1] - b[1]) for a, b in zip(ordem, centros[0])]
            if (len(ordem) == len(centros[0]) and all(a[2] == b[2] for a, b in zip(ordem, centros[0]))
                    and all(abs(d[i] - ds[0][i]) <= _DESVIO for d in ds for i in (0, 1))):
                desvios.append((sum(d[0] for d in ds) / len(ds), sum(d[1] for d in ds) / len(ds)))
                break
        else:
            return None
    for eixo in (0, 1):
        passos = _passos([d[eixo] for d in desvios])
        if any(abs(p - passos[0]) > _DESVIO for p in passos):
            return None
    return desvios if len({(round(a / 8), round(b / 8)) for a, b in desvios}) == len(desvios) else None


def _filas(valores: list) -> list:
    """Os valores (de um eixo) juntos por fila ou coluna: a posicao de cada uma, por ordem."""
    grupos: list = []
    for v in sorted(valores):
        if grupos and v - grupos[-1][-1] <= _DESVIO:
            grupos[-1].append(v)
        else:
            grupos.append([v])
    return [sum(g) / len(g) for g in grupos]


def _passos(valores: list) -> list:
    filas = _filas(valores)
    return [b - a for a, b in zip(filas, filas[1:])]


class _Perfis:
    """A pagina desenhada, para procurar as linhas direitas que delimitam um bilhete."""

    def __init__(self, imagem, escala: float):
        self.z = escala
        branco = Image.new("RGB", imagem.size, (255, 255, 255))
        self.tinta = _binaria(ImageChops.difference(imagem, branco)).getbbox()
        larg, alt = imagem.size
        # 255 onde a cor muda de um pixel para o seguinte: ao longo de x (linhas verticais) e de y (horizontais)
        self.muda = [_binaria(ImageChops.difference(imagem.crop((0, 0, larg - 1, alt)), imagem.crop((1, 0, larg, alt)))),
                     _binaria(ImageChops.difference(imagem.crop((0, 0, larg, alt - 1)), imagem.crop((0, 1, larg, alt))))]

    def linhas(self, eixo: int, a: float, b: float, c: float, d: float, partes: int = 1) -> list:
        """Para cada pixel de `a` a `b` no `eixo`, a menor fracao (0..1), entre `partes` troços iguais de `c` a `d` no outro, em que ha ali um traco
        (0 fora da pagina)."""
        a, b, c, d = (round(v * self.z) for v in (a, b, c, d))
        im = self.muda[eixo]
        antes, depois = max(0, -a), max(0, b - im.size[eixo])
        a, b, c, d = a + antes, b - depois, max(0, c), min(d, im.size[1 - eixo])
        if b <= a or d - c < partes:
            return [0.0] * max(0, b - a + antes + depois)
        corte = im.crop((a, c, b, d) if eixo == 0 else (c, a, d, b))
        perfil = corte.resize((b - a, partes) if eixo == 0 else (partes, b - a), Image.Resampling.BOX).tobytes()
        if eixo == 0:
            valores = [min(perfil[i::b - a]) / 255 for i in range(b - a)]
        else:
            valores = [min(perfil[i * partes:(i + 1) * partes]) / 255 for i in range(b - a)]
        return [0.0] * antes + valores + [0.0] * depois


def _binaria(dif):
    r, g, b = dif.split()
    return ImageChops.lighter(ImageChops.lighter(r, g), b).point(lambda v: 255 if v > 10 else 0)


def _lado(perfis: _Perfis, eixo: int, a: float, b: float, numeros: tuple, desvios: list, primeiro: bool) -> float | None:
    """A linha mais afastada dos numeros, entre `a` e `b`, que existe em TODOS os bilhetes no mesmo sitio (a do vizinho falta sempre num deles)."""
    outro = 1 - eixo
    comum: list = []
    for d in desvios:
        p = perfis.linhas(eixo, a + d[eixo] - 1, b + d[eixo] + 1, numeros[outro] + d[outro], numeros[outro + 2] + d[outro])
        p = [max(p[max(0, i - 2):i + 3]) for i in range(len(p))]                    # os arredondamentos de uma fila para a outra
        comum = p if not comum else [min(x, y) for x, y in zip(comum, p)]
    bons = [i for i, v in enumerate(comum) if v >= 0.85]
    return None if not bons else a - 1 + (bons[0] if primeiro else bons[-1]) / perfis.z


def _bilhete(info, perfis: _Perfis, desvios: list) -> tuple:
    """A zona do 1.o bilhete da grelha: a tinta da pagina (ou a pagina, se tem fundo) repartida pelos bilhetes e aparada pelas linhas que eles tem."""
    numeros = _uniao([_caixa_do_slot(s) for s in info.slots if s.campo == 1])
    pagina = (info.largura, info.altura)
    tinta = [v / perfis.z for v in perfis.tinta or (0, 0, *(p * perfis.z for p in pagina))]
    lados = [0.0] * 4
    for e in (0, 1):
        filas = _filas([d[e] for d in desvios])
        ini, fim, passo = tinta[e], tinta[e + 2], (filas[-1] - filas[0]) / max(1, len(filas) - 1)
        tamanho = fim - ini - (filas[-1] - filas[0])
        if len(filas) > 1 and tamanho > passo:                                      # margens maiores do que o espaco entre bilhetes: a grelha esta ao centro
            ini, tamanho = (ini + fim - len(filas) * passo) / 2, passo
        ini -= filas[0]                                                             # do 1.o bilhete, que pode nao estar na 1.a fila
        a, b = min(ini, numeros[e]), max(ini + tamanho, numeros[e + 2])
        if len(filas) > 1:                                                          # a grelha pode nao estar ao centro: procura-se ate ao vizinho
            a, b = min(a, numeros[e + 2] - passo), max(b, numeros[e] + passo)
        antes = _lado(perfis, e, a, numeros[e], numeros, desvios, True)
        depois = _lado(perfis, e, numeros[e + 2], b, numeros, desvios, False)
        lados[e] = antes if antes is not None else (depois - tamanho if depois is not None and len(filas) > 1 else min(ini, numeros[e]))
        lados[e + 2] = depois if depois is not None else (antes + tamanho if antes is not None and len(filas) > 1 else max(ini + tamanho, numeros[e + 2]))
        lados[e], lados[e + 2] = max(lados[e], -min(filas)), min(lados[e + 2], pagina[e] - max(filas))
    return tuple(lados)


def _sem_talao(zona: tuple, info, perfis: _Perfis) -> tuple:
    """A parte do bilhete que fica com quem compra. Com dois numeros, um e o do talao: corta-se no picotado (um traco, mesmo tracejado, de uma ponta a outra
    entre os dois) ou, se nao se ve nenhum, logo a seguir ao numero que esta mais perto de uma ponta."""
    caixas = [_caixa_do_slot(s) for s in info.slots if s.campo == 1]
    if len(caixas) != 2:
        return zona
    cortes = []
    for e in (0, 1):
        a, b = sorted(caixas, key=lambda c: c[e])
        if b[e] - a[e + 2] < 4:
            continue
        o, lado = 1 - e, zona[e + 2] - zona[e]
        margem = 0.12 * (zona[o + 2] - zona[o])
        perfil = perfis.linhas(e, a[e + 2], b[e], zona[o] + margem, zona[o + 2] - margem, 8)
        perfil = [max(perfil[max(0, i - 1):i + 2]) for i in range(len(perfil))]
        forca = max(perfil, default=0.0)
        no_inicio = (a[e + 2] + b[e]) / 2 - zona[e] < lado / 2
        if forca >= 0.12:
            bons = [i for i, v in enumerate(perfil) if v >= 0.7 * forca]
            corte = a[e + 2] + (bons[0] if no_inicio else bons[-1]) / perfis.z
            no_inicio = corte - zona[e] < zona[e + 2] - corte
        else:
            no_inicio = a[e + 2] - zona[e] < zona[e + 2] - b[e]
            corte = a[e + 2] + 4 if no_inicio else b[e] - 4
        cortes.append((forca >= 0.12, (b[e] - a[e + 2]) / lado, e, corte, no_inicio))
    if not cortes:
        return zona
    *_, e, corte, no_inicio = max(cortes)                                            # com picotado; senao, no sentido em que os numeros estao mais longe
    nova = list(zona)
    nova[e if no_inicio else e + 2] = corte
    return tuple(nova)


def partes_do_verso(info, imagem, escala: float) -> tuple:
    """Os retangulos do verso de cada bilhete do modelo (1.o, 2.o...), ja com a folga ate ao corte; () se nao se percebe onde acaba cada um.
    `imagem`: a pagina do modelo (RGB) a `escala` pixeis por ponto."""
    perfis = _Perfis(imagem, escala)
    if info.n_campos == 1 and info.celula is not None:
        c, desvios = info.celula, [(0.0, 0.0)]
        zona = (c.x0, c.y0, c.x1, c.y1)
    else:
        desvios = _grelha(info)
        if desvios is None:
            return ()
        zona = _bilhete(info, perfis, desvios)
    x0, y0, x1, y1 = _sem_talao(zona, info, perfis)
    fx, fy = min(FOLGA, 0.08 * (x1 - x0)), min(FOLGA, 0.08 * (y1 - y0))
    if x1 - x0 < 4 or y1 - y0 < 4:
        return ()
    return tuple((x0 + fx + dx, y0 + fy + dy, x1 - fx + dx, y1 - fy + dy) for dx, dy in desvios)


# ------------------------------------------------------------------ o texto
@dataclass(frozen=True)
class Arranjo:
    """O texto pronto a desenhar numa caixa de `largura` x `altura` pt."""
    largura: float
    altura: float
    tamanho: float
    linhas: tuple            # ((texto, letra), ...)
    ao_centro: bool          # nenhuma linha se partiu: ficam centradas


def _letras_do(texto: str) -> list:
    """[(paragrafo, letra)]: a mesma letra para tudo, se alguma tem o texto todo; senao, uma por paragrafo. `err_verso_letra` se falta uma."""
    from . import letras
    from .motor import ErroRifas
    paragrafos = texto.split("\n")
    if letras.familia("".join(paragrafos)) is not None and not letras.em_falta("".join(paragrafos)):
        fonte = letras.fonte("".join(paragrafos))
        return [(p, fonte) for p in paragrafos]
    for p in paragrafos:
        if falta := letras.em_falta(p):
            raise ErroRifas("err_verso_letra", car=falta)
    return [(p, letras.fonte(p)) for p in paragrafos]


def arranjar(texto: str, largura: float, altura: float) -> Arranjo:
    """A maior letra (de `TAMANHO_MAX` a `TAMANHO_MIN`) em que o texto cabe inteiro. So se parte uma palavra a meio (nada se perde) quando nem na mais pequena
    ela cabe, ou em chines e japones, que nao tem espacos. Levanta `err_verso_comprido`: nunca se corta texto."""
    from .cartao_vencedor import _partir
    from .motor import ErroRifas
    if len(texto) > MAX_TEXTO:
        raise ErroRifas("err_verso_comprido")
    paragrafos = _letras_do(texto)
    for cortar in (False, True):
        tamanho = TAMANHO_MAX
        while tamanho >= TAMANHO_MIN:
            maximo = int(altura / (tamanho * ENTRELINHA) + 1e-6)
            linhas: list | None = []
            for p, fonte in paragrafos if len(paragrafos) <= maximo else ():
                partes = _partir(p, fonte, tamanho, largura, cortar) if p else [""]
                if partes is None or len(linhas) + len(partes) > maximo or cortar and largura < tamanho * 2:
                    linhas = None
                    break
                linhas += [(x, fonte) for x in partes]
            if linhas:
                return Arranjo(largura, altura, tamanho, tuple(linhas), len(linhas) == len(paragrafos))
            tamanho -= 0.5
    raise ErroRifas("err_verso_comprido")


def caixa_do_texto(info) -> tuple:
    """(largura, altura) da caixa do verso, no sentido em que se le. `err_verso_modelo` se o modelo nao deixa perceber onde acaba cada bilhete."""
    if not info.versos:
        from .motor import ErroRifas
        raise ErroRifas("err_verso_modelo")
    x0, y0, x1, y1 = info.versos[0]
    return (y1 - y0, x1 - x0) if leitura(info) % 180 else (x1 - x0, y1 - y0)


def verificar(texto: str, info=None) -> None:
    """Avisa ANTES de gerar: levanta o erro do texto do verso (com `onde` = «verso»). Sem modelo so se ve se ha letra para tudo. Sem texto nao ha nada a ver."""
    from .motor import ErroRifas
    if not texto:
        return
    try:
        if info is None:
            if len(texto) > MAX_TEXTO:
                raise ErroRifas("err_verso_comprido")
            _letras_do(texto)
        else:
            arranjar(texto, *caixa_do_texto(info))
    except ErroRifas as e:
        e.onde = "verso"
        raise


def textos_do_arranjo(a: Arranjo) -> list:
    """As linhas como `controlo.pdf_dos_textos` as desenha: [(x, y, tamanho, [(texto, letra)])], y para cima, ao meio da caixa."""
    from reportlab.pdfbase.pdfmetrics import stringWidth
    alt = a.tamanho * ENTRELINHA
    larguras = [stringWidth(t, f, a.tamanho) for t, f in a.linhas]
    esquerda = (a.largura - max(larguras)) / 2
    topo = a.altura - (a.altura - alt * len(a.linhas)) / 2 - 0.95 * a.tamanho
    return [((a.largura - w) / 2 if a.ao_centro else esquerda, topo - i * alt, a.tamanho, [(t, f)])
            for i, ((t, f), w) in enumerate(zip(a.linhas, larguras)) if t]
