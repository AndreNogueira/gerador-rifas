"""Onde ficam o logotipo e o QR em cada rifa (#408): o canto que a pessoa escolheu ou, com a posicao automatica (`AUTO`, a que vem predefinida),
um sitio onde nao tapem o numero.

Nos desenhos da galeria a arrumacao conhece-se: `core.galeria` escreve no PDF (`/Keywords`, com `texto_das_zonas`) os espacos livres daquela rifa, e o
logotipo e o QR vao para o que os deixar maiores, reduzidos ate caberem. Nos outros modelos usa-se o canto do costume ou, se la houver um numero, o
primeiro canto que nao toque em nenhum. Um canto escolhido pela pessoa respeita-se sempre: so se avisa (`tapa_numero`) quando fica por cima de um numero.
Tudo em coordenadas do PDF do modelo (pt, y para cima); um retangulo e (x0, y0, x1, y1).
"""
from __future__ import annotations

import math
import re

AUTO = ""
CANTOS_LOGO, CANTOS_QR = ("sd", "se", "id", "ie"), ("ie", "id", "se", "sd")        # por ordem de preferencia (o primeiro e o do costume)
FOLGA_LOGO, FOLGA_QR = 8.0, 5.0            # do bordo da rifa (pt)
LARGURA_MAX = 0.45                         # um logotipo muito largo (ou o QR) nunca passa de 45 % da rifa
_MARCA = "rifas-zonas"
_ZONA = re.compile(r"(logo|qr)=(-?[\d.]{1,8}),(-?[\d.]{1,8}),(-?[\d.]{1,8}),(-?[\d.]{1,8})")
_MAX_ZONAS, _MIN_ZONA = 8, 12.0


def texto_das_zonas(zonas: list[tuple[str, tuple]]) -> str:
    """[("logo" | "qr", retangulo)] -> o que se escreve no PDF do modelo."""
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


def caixas_dos_numeros(info, prefixos: tuple = ()) -> list[tuple]:
    """O que ocupa cada numero da rifa: os algarismos do modelo e, para tras deles, o prefixo mais comprido do pedido (o mesmo em todas as series, para
    o logotipo e o QR nao mudarem de sitio de uma para a outra). Com mais algarismos do que no modelo tudo encolhe: cabe na mesma."""
    from .motor import EIXOS
    from .series import largura_do_prefixo
    caixas = []
    for s in info.slots:
        if s.campo != 1:
            continue
        extra = max((0.15 * s.tamanho + largura_do_prefixo(p, s.tamanho) for p in prefixos if p), default=0.0)
        eu, ev = EIXOS[s.rot]
        pts = [(s.origem[0] + eu[0] * u + ev[0] * v, s.origem[1] + eu[1] * u + ev[1] * v)
               for u in (-extra - 1, s.avanco + 1) for v in (-0.8 * s.tamanho, (0.22 if extra else 0.05) * s.tamanho)]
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


def lugares(info, bbox: tuple, marca=None, qr=None, prefixos: tuple = ()) -> tuple[tuple | None, tuple | None]:
    """(retangulo do logotipo, retangulo do QR) na rifa `bbox`; None para o que nao ha. O que tem o canto escolhido pela pessoa fica primeiro."""
    larg_rifa, alt_rifa = bbox[2] - bbox[0], bbox[3] - bbox[1]
    numeros = caixas_dos_numeros(info, prefixos)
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
        feitos[quem] = _escolher(quem, posicao, lar, alt, info, bbox, cantos, folga, list(feitos.values()), numeros)
    return feitos.get("logo"), feitos.get("qr")


def tapa_numero(prep, marca=None, qr=None, prefixos: tuple = ()) -> bool:
    """O logotipo ou o QR fica por cima de um numero da rifa? (So em modo folha: nos outros modelos nao se desenham.)"""
    if prep.disp is None or (marca is None and qr is None):
        return False
    numeros = caixas_dos_numeros(prep.info, prefixos)
    return any(r is not None and tocam(r, n) for r in lugares(prep.info, prep.caixa_da_rifa, marca, qr, prefixos) for n in numeros)
