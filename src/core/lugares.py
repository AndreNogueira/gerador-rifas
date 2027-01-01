"""Onde ficam o logotipo e o QR em cada rifa (#408): o canto que a pessoa escolheu ou, com a posicao automatica (`AUTO`, a que vem predefinida),
um sitio onde nao tapem o numero.

Nos desenhos da galeria a arrumacao conhece-se: `core.galeria` escreve no PDF (`/Keywords`, com `texto_das_zonas`) os espacos livres daquela rifa, e o
logotipo e o QR vao para o que os deixar maiores, reduzidos ate caberem. Nos outros modelos usa-se o canto do costume ou, se la houver um numero, o
primeiro canto que nao toque em nenhum. Um canto escolhido pela pessoa respeita-se sempre: so se avisa (`tapa_numero`) quando fica por cima de um numero.
Pela mesma razao sabe-se o espaco de cada numero desses desenhos, e o prefixo de uma serie e o sufixo cabem la dentro (`encaixe`, #483).
Tudo em coordenadas do PDF do modelo (pt, y para cima); um retangulo e (x0, y0, x1, y1).
"""
from __future__ import annotations

import math
import re

from . import barras as codigo_de_barras

AUTO = ""
CANTOS_LOGO, CANTOS_QR = ("sd", "se", "id", "ie"), ("ie", "id", "se", "sd")        # por ordem de preferencia (o primeiro e o do costume)
FOLGA_LOGO, FOLGA_QR = 8.0, 5.0            # do bordo da rifa (pt)
FOLGA_BORDO = 4.0                          # o que o sufixo deixa livre ate ao bordo, nos modelos que nao sao da galeria
LARGURA_MAX = 0.45                         # um logotipo muito largo (ou o QR) nunca passa de 45 % da rifa
_MARCA = "rifas-zonas"
_ZONA = re.compile(r"(logo|qr|barras)=(-?[\d.]{1,8}),(-?[\d.]{1,8}),(-?[\d.]{1,8}),(-?[\d.]{1,8})")
_MAX_ZONAS, _MIN_ZONA = 8, 12.0


def texto_das_zonas(zonas: list[tuple[str, tuple]]) -> str:
    """[("logo" | "qr" | "barras", retangulo)] -> o que se escreve no PDF do modelo."""
    return " ".join([_MARCA, *(f"{quem}=" + ",".join(f"{v:.1f}" for v in r) for quem, r in zonas)])


def ler_zonas(texto: str, caixa: tuple) -> tuple:
    """O contrario de `texto_das_zonas`. O PDF vem de fora: o que nao se percebe ou sai da pagina ignora-se."""
    if not texto.startswith(_MARCA):
        return ()
    zonas = []
    for m in _ZONA.finditer(texto[:1000]):
        try:
            r = tuple(float(v) for v in m.groups()[1:])
        except ValueError:
            continue
        if r[2] - r[0] >= _MIN_ZONA and r[3] - r[1] >= _MIN_ZONA and r[0] >= caixa[0] and r[1] >= caixa[1] and r[2] <= caixa[2] and r[3] <= caixa[3]:
            zonas.append((m.group(1), r))
    return tuple(zonas[:_MAX_ZONAS])


def tocam(a: tuple, b: tuple) -> bool:
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def caixa_do_numero(largura: float, altura: float) -> tuple[float, float]:
    """(largura, altura) da caixa a volta do numero, na parte principal dos desenhos da galeria, conforme o tamanho da rifa (`galeria.TAMANHOS`)."""
    if largura > 400:
        return 100.0, 30.0
    return 92.0, 26.0 if altura > 180 else 21.0


def _na_galeria(info, slot) -> bool:
    return slot.rot in (0, 90) and any(quem == "logo" for quem, _ in info.zonas)


def _espaco_do_numero(info, slot, rifa: tuple | None = None) -> tuple | None:
    """(inicio, fim) do que o prefixo, o numero e o sufixo podem ocupar no sentido da escrita, a contar da origem do `slot`: a caixa da parte principal ou,
    no talao, do fundo da rifa ate ao sitio do logotipo. Nos modelos que nao sao da galeria, os bordos da `rifa` (None se nao se da)."""
    if not _na_galeria(info, slot):
        if rifa is None:
            return None
        eixo = 0 if slot.rot in (0, 180) else 1
        origem = (info.caixa[0] + slot.origem[0], info.caixa[3] - slot.origem[1])[eixo]
        a, b = rifa[eixo] + FOLGA_BORDO - origem, rifa[eixo + 2] - FOLGA_BORDO - origem
        return (a, b) if slot.rot in (0, 90) else (-b, -a)
    logo = next(r for quem, r in info.zonas if quem == "logo")                       # o primeiro e o do talao
    if slot.rot == 0:
        meio, metade = slot.avanco / 2, caixa_do_numero(info.largura, info.altura)[0] / 2 - 4.0
        return meio - metade, meio + metade
    y = info.caixa[3] - slot.origem[1]
    return info.caixa[1] + 9.0 - y, logo[1] - 1.5 - y


def _para_a_esquerda(prefixo: str, tam: float) -> float:
    """O que a tinta do prefixo sai para tras de onde ele comeca: so o «j», e so no Arial Bold (0,046 do tamanho), que o Windows usa em vez da
    Helvetica-Bold (nao vai dentro do PDF)."""
    return 0.05 * tam if prefixo[:1] == "j" else 0.0


def encaixe(info, slot, num: str, prefixo: str, sufixo: str = "", rifa: tuple | None = None) -> tuple | None:
    """(escala, deslocamento) para o prefixo, o numero e o sufixo caberem no espaco do numero (#483): cada ponto `u` do sentido da escrita passa a
    `escala * u + deslocamento`. Na caixa ficam centrados; no talao so se mexem se nao couberem. None = ficam onde estao.
    Nos outros modelos o prefixo cresce a vontade, mas o sufixo nao sai da `rifa`: um numero encostado a direita recua o que for preciso (#503)."""
    from .motor import fator_ajuste
    from .series import largura_do_prefixo
    espaco = _espaco_do_numero(info, slot, rifa if sufixo else None) if prefixo or sufixo else None
    if espaco is None:
        return None
    tam = slot.tamanho * fator_ajuste(slot, num)
    bloco = slot.avanco * min(1.0, len(num) / max(len(slot.texto), 1))
    fim = slot.avanco / 2 + bloco / 2
    inicio = fim - bloco
    if prefixo:
        inicio = inicio - 0.15 * tam - largura_do_prefixo(prefixo, tam) - _para_a_esquerda(prefixo, tam)
    if sufixo:
        fim += 0.15 * tam + largura_do_prefixo(sufixo, tam)
    escala = min(1.0, (espaco[1] - espaco[0]) / (fim - inicio))
    na_caixa = slot.rot == 0 and _na_galeria(info, slot)
    if na_caixa and set(prefixo + sufixo) & set("gjpqy"):                                 # as pernas destas letras tambem ficam dentro da caixa
        escala = min(escala, (caixa_do_numero(info.largura, info.altura)[1] / 2 - 1.5) / (0.63 * tam))
    comprimento = (fim - inicio) * escala
    if na_caixa:
        novo = (espaco[0] + espaco[1] - comprimento) / 2
    elif inicio >= espaco[0] and (not sufixo or fim <= espaco[1]):
        return None
    else:
        novo = max(espaco[0], min(fim, espaco[1]) - comprimento)
    return escala, novo - inicio * escala


def caixas_dos_numeros(info, prefixos: tuple = (), sufixo: str = "", rifa: tuple | None = None) -> list[tuple]:
    """O que ocupa cada numero da rifa: os algarismos do modelo, o sufixo e, para tras deles, o prefixo mais comprido do pedido (o mesmo em todas as
    series, para o logotipo e o QR nao mudarem de sitio de uma para a outra). Com mais algarismos do que no modelo tudo encolhe: cabe na mesma."""
    from .motor import EIXOS
    from .series import largura_do_prefixo
    caixas = []
    for s in info.slots:
        if s.campo != 1:
            continue
        us = []
        for p in [p for p in prefixos if p] or [""]:
            k, d = encaixe(info, s, s.texto, p, sufixo, rifa) or (1.0, 0.0)
            us += [k * (-(0.15 * s.tamanho + largura_do_prefixo(p, s.tamanho) + _para_a_esquerda(p, s.tamanho) if p else 0.0)) + d - 1,
                   k * (s.avanco + (0.15 * s.tamanho + largura_do_prefixo(sufixo, s.tamanho) if sufixo else 0.0)) + d + 1]
        eu, ev = EIXOS[s.rot]
        pts = [(s.origem[0] + eu[0] * u + ev[0] * v, s.origem[1] + eu[1] * u + ev[1] * v)
               for u in (min(us), max(us)) for v in (-0.8 * s.tamanho, (0.22 if any(prefixos) or sufixo else 0.05) * s.tamanho)]
        xs, ys = [p[0] + info.caixa[0] for p in pts], [info.caixa[3] - p[1] for p in pts]
        caixas.append((min(xs), min(ys), max(xs), max(ys)))
    return caixas


def _no_canto(bbox: tuple, canto: str, larg: float, alt: float, folga: float) -> tuple:
    x0, y0, x1, y1 = bbox
    x = x0 + folga if canto in ("se", "ie") else x1 - folga - larg
    y = y1 - folga - alt if canto in ("se", "sd") else y0 + folga
    return x, y, x + larg, y + alt


def _na_zona(zona: tuple, larg: float, alt: float) -> tuple:
    """Reduzido ate caber na zona e centrado nela."""
    k = min(1.0, (zona[2] - zona[0]) / larg, (zona[3] - zona[1]) / alt)
    larg, alt = larg * k, alt * k
    x, y = (zona[0] + zona[2] - larg) / 2, (zona[1] + zona[3] - alt) / 2
    return x, y, x + larg, y + alt


def _escolher(quem: str, posicao: str, larg: float, alt: float, info, bbox: tuple, cantos: tuple, folga: float, ocupado: list, numeros: list) -> tuple:
    if posicao != AUTO:
        return _no_canto(bbox, posicao if posicao in cantos else cantos[0], larg, alt, folga)
    livres = [r for q, z in info.zonas if q == quem for r in (_na_zona(z, larg, alt),) if not any(tocam(r, o) for o in (*ocupado, *numeros))]
    if livres:                                         # o que o deixar maior; quase iguais, o primeiro
        return max(livres, key=lambda r: math.floor((r[2] - r[0]) / larg * 8))
    hipoteses = [_no_canto(bbox, c, larg, alt, folga) for c in cantos]
    for evitar in ((*ocupado, *numeros), numeros):
        livre = next((r for r in hipoteses if not any(tocam(r, o) for o in evitar)), None)
        if livre is not None:
            return livre
    return hipoteses[0]


def tem_barras(info) -> bool:
    """O modelo tem um sitio reservado para o codigo de barras (desenhos da galeria e etiquetas numeradas)?"""
    return any(quem == "barras" for quem, _ in info.zonas)


def barras_cabem(info, tr) -> bool:
    """O codigo de barras deste pedido (`motor.Trabalho`) cabe no sitio reservado do modelo, com o numero mais comprido? (sem contar com o logotipo e o QR)"""
    from . import series
    modulos = codigo_de_barras.modulos_do_pedido(tr.prefixos, series.largura(tr.digitos, tr.inicio, tr.fim, tr.passo), tr.sufixo)
    return lugar_barras(info, info.caixa, modulos, prefixos=tr.prefixos, sufixo=tr.sufixo) is not None


def lugar_barras(info, bbox: tuple, modulos: int, marca=None, qr=None, prefixos: tuple = (), sufixo: str = "") -> tuple | None:
    """Onde fica o codigo de barras (x0, y0, x1, y1), com um codigo de `modulos` modulos (o mais comprido do pedido, `barras.modulos_do_pedido`): a zona reservada onde
    a barra mais fina fica maior, sem tapar numeros nem o logotipo ou o QR a quem a pessoa escolheu o canto. None se nao cabe em nenhuma (nunca se encolhe mais)."""
    manuais = [r for r in lugares(info, bbox, marca if marca is not None and marca.posicao != AUTO else None,
                                  qr if qr is not None and qr.posicao != AUTO else None, prefixos, sufixo) if r is not None]
    evitar = (*manuais, *caixas_dos_numeros(info, prefixos, sufixo, bbox))
    melhores = []
    for quem, (x0, y0, x1, y1) in info.zonas:
        if quem != "barras" or any(tocam((x0, y0, x1, y1), o) for o in evitar) or not codigo_de_barras.cabe(x1 - x0, y1 - y0, modulos):
            continue
        modulo = min(codigo_de_barras.MODULO_MAX, (x1 - x0) / modulos)
        larg, alt = modulos * modulo, min(codigo_de_barras.ALTURA_MAX, y1 - y0)
        x, y = (x0 + x1 - larg) / 2, (y0 + y1 - alt) / 2
        melhores.append((round(modulo, 3), (x, y, x + larg, y + alt)))
    return max(melhores, key=lambda m: m[0])[1] if melhores else None          # iguais: a primeira zona


def lugares(info, bbox: tuple, marca=None, qr=None, prefixos: tuple = (), sufixo: str = "", reservado: tuple | None = None) -> tuple[tuple | None, tuple | None]:
    """(retangulo do logotipo, retangulo do QR) na rifa `bbox`; None para o que nao ha. O que tem o canto escolhido pela pessoa fica primeiro.
    `reservado`: o sitio do codigo de barras (`lugar_barras`), que o que tem posicao automatica nao tapa."""
    larg_rifa, alt_rifa = bbox[2] - bbox[0], bbox[3] - bbox[1]
    numeros = caixas_dos_numeros(info, prefixos, sufixo, bbox)
    pedidos = []
    if marca is not None:
        alt = alt_rifa * marca.tamanho / 100
        lar = alt * marca.largura / marca.altura
        if lar > larg_rifa * LARGURA_MAX:
            lar = larg_rifa * LARGURA_MAX
            alt = lar * marca.altura / marca.largura
        pedidos.append(("logo", marca.posicao, lar, alt, CANTOS_LOGO, FOLGA_LOGO))
    if qr is not None:
        lado = min(alt_rifa * qr.tamanho / 100, larg_rifa * LARGURA_MAX)
        pedidos.append(("qr", qr.posicao, lado, lado, CANTOS_QR, FOLGA_QR))
    feitos: dict = {}
    for quem, posicao, lar, alt, cantos, folga in sorted(pedidos, key=lambda p: p[1] == AUTO):
        ocupado = [*feitos.values(), *([reservado] if reservado else [])]
        feitos[quem] = _escolher(quem, posicao, lar, alt, info, bbox, cantos, folga, ocupado, numeros)
    return feitos.get("logo"), feitos.get("qr")


def tapa_numero(prep, marca=None, qr=None, prefixos: tuple = (), sufixo: str = "") -> bool:
    """O logotipo ou o QR fica por cima de um numero da rifa? (So em modo folha: nos outros modelos nao se desenham.)"""
    if prep.disp is None or (marca is None and qr is None):
        return False
    numeros = caixas_dos_numeros(prep.info, prefixos, sufixo, prep.caixa_da_rifa)
    return any(r is not None and tocam(r, n) for r in lugares(prep.info, prep.caixa_da_rifa, marca, qr, prefixos, sufixo) for n in numeros)
