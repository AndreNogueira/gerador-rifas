"""Motor do Gerador de Rifas (sem interface).

Le um template em PDF (exportado do Canva) com os numeros de exemplo 0001, 0002, ... (um por
bilhete, 2x cada: talao + parte principal), apaga esses numeros e volta a escrever, em cada
pagina, os numeros pedidos.

Se o template tiver UMA so rifa (0001), `Preparado.com_folha(papel, margem)` enche a folha com copias dela (o
maximo que couber, com rotacao de 90 graus se compensar): cada copia e o fundo + os numeros dentro de um
`q <matriz> cm ... Q`, por isso a calibracao e as posicoes dos numeros ficam sempre nas coordenadas do template.

Os algarismos 0-9 TEM de ser fornecidos pelo utilizador:
  - um PDF com o texto 0123456789 (a letra e copiada do proprio PDF -> vetorial), ou
  - uma imagem PNG/JPG (ou um PDF sem texto) com os algarismos 0-9 -> imagem.

Bibliotecas (todas com licenca permissiva): pypdf (BSD-3), pypdfium2 (Apache-2.0/BSD-3, PDFium),
Pillow (HPND). Nada aqui imprime ou termina o programa: os erros sao ErroRifas (chave + parametros,
traduzidos so quando se mostram) e os avisos vao para a funcao `log`.
"""
from __future__ import annotations

import io
import logging
import math
import re
import threading
from collections import Counter
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Callable

import pypdfium2 as pdfium
from PIL import Image, ImageChops
from pypdf import PdfReader, PdfWriter
from pypdf.generic import (ArrayObject, DecodedStreamObject, DictionaryObject, FloatObject,
                           IndirectObject, NameObject, NumberObject, RectangleObject)

from . import barras as codigo_de_barras
from . import lugares, pdftexto
from .i18n import msg, t, traduzir

logging.getLogger("pypdf").setLevel(logging.CRITICAL)

DIGITOS = "0123456789"
# numero de exemplo: comeca por 0, pelo menos 3 algarismos (0001, 0010, 0100, 00001, ...)
PADRAO_EXEMPLO = re.compile(r"(?<!\d)0\d{2,}(?!\d)")
EXT_IMAGEM = {".png", ".jpg", ".jpeg"}
MAX_DIGITOS = 12
LIMITE_ALTURA_GLIFO = 300      # px; acima disto a imagem dos algarismos e reduzida
DPI_MEDIDA = 800               # resolucao a que se mede a tinta dos numeros de exemplo

Log = Callable[[str], None]


def _sem_log(_: str) -> None:
    pass


class ErroRifas(Exception):
    """Erro com mensagem pronta a mostrar ao utilizador (traduzida ao converter para texto)."""

    onde = ""      # o campo do formulario a que o erro diz respeito («inicio», «fim», «saltar»...), quando se sabe: ver `pedido.py`

    def __init__(self, chave: str, **params):
        super().__init__(chave)
        self.chave, self.params = chave, params

    def __str__(self) -> str:
        return t(self.chave, **self.params)

    def em(self, lingua: str) -> str:
        """A mensagem do erro numa lingua escolhida (sem mexer na lingua global)."""
        return traduzir(self.chave, lingua, **self.params)


class Cancelado(ErroRifas):
    def __init__(self):
        super().__init__("cancelado")


class ErroAlgarismos(ErroRifas):
    """O template esta bem mas faltam/falham os algarismos. `info` tem os dados do template."""

    def __init__(self, chave: str, info: "InfoTemplate", **params):
        super().__init__(chave, **params)
        self.info = info


# ------------------------------------------------------------------ geometria
# Eixos do texto em coordenadas da pagina com y PARA BAIXO (origem no canto superior esquerdo da
# MediaBox): u = sentido da escrita, v = "para baixo" da letra. rot e o angulo (anti-horario) da escrita.
EIXOS = {0: ((1, 0), (0, 1)), 90: ((0, -1), (1, 0)), 180: ((-1, 0), (0, -1)), 270: ((0, 1), (-1, 0))}


def _uv(p, rot: int) -> tuple:
    eu, ev = EIXOS[rot]
    return p[0] * eu[0] + p[1] * eu[1], p[0] * ev[0] + p[1] * ev[1]


def _xy(u: float, v: float, rot: int) -> tuple:
    eu, ev = EIXOS[rot]
    return u * eu[0] + v * ev[0], u * eu[1] + v * ev[1]


@dataclass
class Ret:
    x0: float
    y0: float
    x1: float
    y1: float

    @property
    def width(self) -> float:
        return self.x1 - self.x0

    @property
    def height(self) -> float:
        return self.y1 - self.y0


@dataclass
class Slot:
    campo: int            # 1 = A ... N
    texto: str            # numero de exemplo, ex.: "0001"
    origem: tuple         # inicio da linha de base (pagina, y para baixo)
    rot: int              # 0, 90 (a subir), 180, 270 (a descer)
    tamanho: float
    cor: tuple            # rgb 0..1
    fonte: str            # nome da fonte no PDF, sem o prefixo AAAAAA+
    avanco: float         # comprimento do numero de exemplo (pt)

    @property
    def vertical(self) -> bool:
        return self.rot in (90, 270)

    def caixa(self, margem: float = 3.0) -> Ret:
        """Retangulo que contem com folga a tinta do numero de exemplo."""
        eu, ev = EIXOS[self.rot]
        pts = []
        for u in (0.0, self.avanco):
            for v in (-1.1 * self.tamanho, 0.4 * self.tamanho):
                pts.append((self.origem[0] + eu[0] * u + ev[0] * v, self.origem[1] + eu[1] * u + ev[1] * v))
        return Ret(min(p[0] for p in pts) - margem, min(p[1] for p in pts) - margem,
                   max(p[0] for p in pts) + margem, max(p[1] for p in pts) + margem)


@dataclass
class InfoTemplate:
    caminho: Path
    slots: list
    n_campos: int         # bilhetes por pagina
    fontes: list          # nomes das fontes usadas nos numeros
    largura: float
    altura: float
    n_paginas: int
    primeiro: str         # ex.: "0001"
    ultimo: str           # ex.: "0005"
    caixa: tuple = (0.0, 0.0, 0.0, 0.0)    # MediaBox (x0, y0, x1, y1) em coordenadas do PDF
    celula: "Ret | None" = None            # so com 1 rifa: a zona da pagina que e a rifa (y para baixo)
    celula_origem: str = "pagina"          # "pagina" | "trim" | "conteudo"
    n_numeros: dict = field(default_factory=dict)   # campo -> quantas vezes o numero aparece (talao + principal = 2)
    zonas: tuple = ()     # so nos desenhos da galeria: os espacos livres para o logotipo e o QR (ver `lugares.ler_zonas`)
    direita: bool = True  # False = a pagina vinha rodada ou recortada e o motor endireita-a (`_pagina_direita`)
    versos: tuple = ()    # a parte de cada bilhete do modelo onde se escreve o verso (y para baixo); () = nao se percebe (ver `verso.partes_do_verso`)
    tem_cor: bool = True  # o modelo sem numeros tem cor (so a analise da webapp o mede; em duvida, sim): a ficha de encomenda


def limpar_nome_fonte(nome: str) -> str:
    return re.sub(r"^[A-Z]{6}\+", "", nome)


def normalizar(nome: str) -> str:
    return re.sub(r"[^a-z0-9]", "", limpar_nome_fonte(nome).lower())


def _mesma_letra(x: str, y: str) -> bool:      # "Comic Sans MS Regular" ~ "ComicSansMS"
    x, y = normalizar(x), normalizar(y)
    return x == y or x.startswith(y) or y.startswith(x)


def _abrir_leitor(origem) -> PdfReader:
    if isinstance(origem, bytes):
        origem = io.BytesIO(origem)
    rd = PdfReader(origem if isinstance(origem, (io.BytesIO,)) else str(origem))
    if rd.is_encrypted:
        rd.decrypt("")
    return rd


def _caixa(pagina) -> tuple:
    mb = pagina.mediabox
    return float(mb.left), float(mb.bottom), float(mb.right), float(mb.top)


def _pagina_direita(rd: PdfReader) -> bytes | None:
    """A 1.a pagina tal como se ve, quando o PDF a manda rodar (/Rotate) ou mostrar so uma parte (CropBox): um PDF de 1 pagina com a rotacao
    passada para o conteudo e a MediaBox igual a parte visivel, para o resto do motor so ver paginas direitas. None = ja esta direita (o costume):
    usa-se o ficheiro tal e qual. Levanta err_template_pagina se nao se sabe endireitar."""
    pagina = rd.pages[0]
    rot, media = pagina.rotation, _caixa(pagina)
    cb = pagina.cropbox
    corte = (max(float(cb.left), media[0]), max(float(cb.bottom), media[1]), min(float(cb.right), media[2]), min(float(cb.top), media[3]))
    if max(abs(a - b) for a, b in zip(corte, media)) <= 1.0:              # um arredondamento nao e um recorte
        corte = media
    if not rot % 360 and corte == media:
        return None
    x0, y0, x1, y1 = corte
    if rot % 90 or x1 - x0 < 1 or y1 - y0 < 1:
        raise ErroRifas("err_template_pagina")
    w = PdfWriter()
    pg = w.add_page(pagina)
    trim = pagina.trimbox
    if rot % 360:                                                          # /Rotate roda no sentido dos ponteiros do relogio
        a, b, c, d, e, f = {90: (0, -1, 1, 0, -y0, x1), 180: (-1, 0, 0, -1, x1, y1), 270: (0, 1, -1, 0, y1, -x0)}[rot % 360]
        cont = pg.get_contents()
        st = DecodedStreamObject()
        st.set_data(f"q {a} {b} {c} {d} {_f(e)} {_f(f)} cm\n".encode() + (cont.get_data() if cont is not None else b"") + b"\nQ")
        pg[NameObject("/Contents")] = w._add_object(st.flate_encode())
        pg[NameObject("/Rotate")] = NumberObject(0)
        l, t0, r, t1 = (float(v) for v in trim)
        xs, ys = zip(*((a * x + c * y + e, b * x + d * y + f) for x, y in ((l, t0), (r, t1))), strict=True)
        trim = RectangleObject((min(xs), min(ys), max(xs), max(ys)))
        larg, alt = (y1 - y0, x1 - x0) if rot % 180 else (x1 - x0, y1 - y0)
        corte = (0.0, 0.0, larg, alt)
    for k in ("/BleedBox", "/ArtBox", "/Annots"):                          # nada disto se usa, e ficava no sitio antigo
        if k in pg:
            del pg[k]
    pg.mediabox = pg.cropbox = RectangleObject(corte)
    pg.trimbox = trim
    saida = io.BytesIO()
    w.write(saida)
    return saida.getvalue()


def _so_o_que_se_ve(tokens: list, caixa: tuple) -> None:
    """Numa pagina recortada, um numero de exemplo escondido fora do recorte contava como bilhete e nunca se via: err_template_pagina."""
    x0, y0, x1, y1 = caixa
    if any(not (x0 - 1 <= tk.origem[0] <= x1 + 1 and y0 - 1 <= tk.origem[1] <= y1 + 1) for tk in tokens):
        raise ErroRifas("err_template_pagina")


def _rot_de(direcao: tuple) -> int:
    return round(math.degrees(math.atan2(direcao[1], direcao[0])) / 90) % 4 * 90


def _slots_de_tokens(tokens: list, caixa: tuple) -> tuple:
    """Converte tokens em Slots; so os numeros 1..N que aparecem exatamente 2x (talao + principal)."""
    x0, y0, x1, y1 = caixa
    contagem = Counter(int(tk.texto) for tk in tokens)
    n = 0
    while contagem.get(n + 1, 0) == 2:
        n += 1
    if n == 0 and contagem.get(1, 0) == 1 and not contagem.get(2, 0):
        n = 1          # uma so rifa com o numero escrito uma unica vez (sem talao)
    elif n and contagem.get(n + 1, 0):
        raise ErroRifas("err_sequencia", numero=f"{n + 1:04d}", vezes=contagem[n + 1])
    slots, escolhidos = [], []
    for tk in tokens:
        v = int(tk.texto)
        if not 1 <= v <= n:
            continue
        c = tk.corrida
        slots.append(Slot(
            campo=v, texto=tk.texto, origem=(tk.origem[0] - x0, y1 - tk.origem[1]), rot=_rot_de(c.direcao),
            tamanho=c.tamanho, cor=tuple(c.cor) if c.cor else (0.0, 0.0, 0.0),
            fonte=limpar_nome_fonte(c.fonte.nome), avanco=tk.avanco))
        escolhidos.append(tk)
    return slots, escolhidos, [tk.texto for tk in tokens]


def analisar_template(caminho: Path) -> InfoTemplate:
    try:
        rd = _abrir_leitor(caminho)
        n_pag = len(rd.pages)
    except Exception as e:  # ficheiro corrompido, nao e PDF, ...
        raise ErroRifas("err_abrir_template", erro=str(e)) from e
    if n_pag == 0:
        raise ErroRifas("err_sem_paginas")
    origem, inteira = caminho, _caixa(rd.pages[0])
    try:
        direita = _pagina_direita(rd)
        if direita is not None:
            rd, origem = _abrir_leitor(direita), direita
        pagina = rd.pages[0]
        caixa = _caixa(pagina)
        tokens = pdftexto.Extrator(rd, pagina).tokens(PADRAO_EXEMPLO)
        if direita is not None:
            _so_o_que_se_ve(tokens, caixa)
        slots, _, achados = _slots_de_tokens(tokens, caixa)
    except ErroRifas:
        raise
    except Exception as e:
        raise ErroRifas("err_abrir_template", erro=str(e)) from e
    if not slots:
        raise ErroRifas("err_sem_exemplos", achados=", ".join(sorted(set(achados))) or t("nenhum"))
    slots.sort(key=lambda s: (s.campo, s.origem[1], s.origem[0]))
    n = max(s.campo for s in slots)
    por_campo = {s.campo: s.texto for s in slots}
    info = InfoTemplate(
        caminho=Path(caminho), slots=slots, n_campos=n, fontes=sorted({s.fonte for s in slots}),
        largura=caixa[2] - caixa[0], altura=caixa[3] - caixa[1], n_paginas=n_pag,
        primeiro=por_campo[1], ultimo=por_campo[n], caixa=caixa,
        n_numeros=dict(Counter(s.campo for s in slots)), direita=direita is None)
    recortada = direita is not None and inteira[2] - inteira[0] + inteira[3] - inteira[1] - info.largura - info.altura > 1.0
    if n == 1:      # uma so rifa: o programa enche a folha com copias, por isso precisa de saber o tamanho dela
        info.celula, info.celula_origem = _celula_da_rifa(pagina, caixa, origem)
        if recortada and info.celula_origem != "trim":                 # quem recortou a pagina ja disse qual e a rifa
            info.celula, info.celula_origem = Ret(0.0, 0.0, info.largura, info.altura), "trim"
        if direita is None:
            info.zonas = _zonas_livres(rd, caixa)
    info.versos = _partes_do_verso(info, origem)
    return info


def _partes_do_verso(info: InfoTemplate, origem) -> tuple:
    from . import verso
    try:
        doc = _abrir_pdfium(origem)
        try:
            pg = doc[0]
            pw, ph = pg.get_size()
            if abs(pw - info.largura) > 1.0 or abs(ph - info.altura) > 1.0:        # o PDFium desenha outra caixa: nao medir
                return ()
            z = min(2.0, 1700 / max(info.largura, info.altura))
            im = pg.render(scale=z, grayscale=True).to_pil().convert("L")
        finally:
            doc.close()
        return verso.partes_do_verso(info, im, z)
    except Exception:              # so faz falta a quem pedir o verso, que recebe `err_verso_modelo`
        return ()


def _zonas_livres(rd: PdfReader, caixa: tuple) -> tuple:
    try:
        return lugares.ler_zonas(str((rd.metadata or {}).get("/Keywords") or ""), caixa)
    except Exception:              # metadados estragados: e como se nao os houvesse
        return ()


def _celula_da_rifa(pagina, caixa: tuple, origem) -> tuple:
    """Zona da pagina que e a rifa (retangulo, y para baixo) e de onde veio:
    TrimBox do PDF (se for menor que a pagina) > tinta desenhada (se ocupar bem menos que a pagina) > pagina."""
    x0, y0, x1, y1 = caixa
    w, h = x1 - x0, y1 - y0
    inteira = Ret(0.0, 0.0, w, h)
    try:
        tb = pagina.trimbox
        l, b, r, c = float(tb.left), float(tb.bottom), float(tb.right), float(tb.top)
        if max(abs(l - x0), abs(b - y0), abs(r - x1), abs(c - y1)) > 1.0 and r - l > 20 and c - b > 20:
            return Ret(max(l - x0, 0.0), max(y1 - c, 0.0), min(r - x0, w), min(y1 - b, h)), "trim"
    except Exception:
        pass
    try:
        doc = _abrir_pdfium(origem)
        try:
            pg = doc[0]
            pw, ph = pg.get_size()
            if abs(pw - w) > 1.0 or abs(ph - h) > 1.0:        # o PDFium desenha outra caixa: nao medir
                return inteira, "pagina"
            z = min(2.0, 3000 / max(w, h))
            im = pg.render(scale=z).to_pil().convert("RGB")
        finally:
            doc.close()
    except Exception:
        return inteira, "pagina"
    dif = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255))).convert("L")
    bb = dif.point(lambda v: 255 if v > 12 else 0).getbbox()
    if bb is None:
        return inteira, "pagina"
    pad = 1.5
    r = Ret(max(bb[0] / z - pad, 0.0), max(bb[1] / z - pad, 0.0), min(bb[2] / z + pad, w), min(bb[3] / z + pad, h))
    if r.width >= 0.97 * w and r.height >= 0.97 * h:
        return inteira, "pagina"
    return r, "conteudo"


def criar_fundo(caminho: Path, info: InfoTemplate) -> bytes:
    """PDF de 1 pagina com o template SEM os numeros de exemplo (so os numeros; o resto fica igual)."""
    rd = _abrir_leitor(caminho)
    if not info.direita:
        rd = _abrir_leitor(_pagina_direita(rd))
    w = PdfWriter()
    w.add_page(rd.pages[0])
    cp = w.pages[0]
    ex = pdftexto.Extrator(w, cp)
    _, escolhidos, _ = _slots_de_tokens(ex.tokens(PADRAO_EXEMPLO), info.caixa)
    ex.apagar(escolhidos)
    # confirmar
    ex2 = pdftexto.Extrator(w, cp)
    if any(1 <= int(tk.texto) <= info.n_campos for tk in ex2.tokens(PADRAO_EXEMPLO)):
        raise ErroRifas("err_apagar")
    saida = io.BytesIO()
    w.write(saida)
    return saida.getvalue()


# ------------------------------------------------------------------ renderizacao (pdfium)
def _abrir_pdfium(origem):
    return pdfium.PdfDocument(origem if isinstance(origem, (bytes, bytearray)) else str(origem))


def _render_recorte(doc, caixa: tuple, rect: Ret, escala: float) -> tuple:
    """Renderiza o retangulo `rect` (pagina, y para baixo) da 1.a pagina. Devolve (imagem RGB, escala x, escala y)."""
    w, h = caixa[2] - caixa[0], caixa[3] - caixa[1]
    rect = Ret(max(rect.x0, 0.0), max(rect.y0, 0.0), min(rect.x1, w), min(rect.y1, h))
    bmp = doc[0].render(scale=escala, crop=(rect.x0, h - rect.y1, w - rect.x1, rect.y0))
    im = bmp.to_pil().convert("RGB")
    return im, rect, im.width / rect.width, im.height / rect.height


MAX_PIXEIS = 40_000_000        # de uma imagem aberta para trabalhar (A4 a 600 dpi = 35 milhoes): acima disto a memoria do servidor nao chega
MAX_LADO_PNG = 5000            # do PNG de uma pagina (pre-visualizacoes e imagens para descarregar)


def verificar_pixeis(img: Image.Image, maximo: int = MAX_PIXEIS) -> None:
    """Recusa (ValueError) uma imagem com pixeis a mais ANTES de a descomprimir: o cabecalho chega para saber o tamanho."""
    if img.width * img.height > maximo:
        raise ValueError(f"{img.width} × {img.height} px > {maximo // 1_000_000} Mpx")


def imagem_de_pdf(caminho: Path) -> Image.Image:
    doc = _abrir_pdfium(caminho)
    try:
        pg = doc[0]
        w, h = pg.get_size()
        z = min(600 / 72, 9000 / max(w, h), math.sqrt(MAX_PIXEIS / max(w * h, 1)))
        return pg.render(scale=z).to_pil().convert("RGB")
    finally:
        doc.close()


def png_de_pagina(pdf, dpi: int, indice: int = 0) -> bytes:
    doc = _abrir_pdfium(pdf)
    try:
        buf = io.BytesIO()
        pg = doc[indice]
        z = min(dpi / 72, MAX_LADO_PNG / max(*pg.get_size(), 1))        # uma pagina gigante nao da uma imagem gigante
        pg.render(scale=z).to_pil().convert("RGB").save(buf, "PNG")
        return buf.getvalue()
    finally:
        doc.close()


# ------------------------------------------------------------------ algarismos como letra (vetorial)
def png_das_paginas(pdf, dpi: int) -> bytes:
    """As paginas de um PDF (a pre-visualizacao: a frente e, se ha, o verso) num so PNG, umas por baixo das outras."""
    doc = _abrir_pdfium(pdf)
    try:
        n = len(doc)
    finally:
        doc.close()
    if n == 1:
        return png_de_pagina(pdf, dpi)
    paginas = [Image.open(io.BytesIO(png_de_pagina(pdf, dpi, i))).convert("RGB") for i in range(n)]
    entre = max(4, dpi // 10)
    folha = Image.new("RGB", (max(p.width for p in paginas), sum(p.height for p in paginas) + entre * (n - 1)), (128, 128, 128))
    y = 0
    for p in paginas:
        folha.paste(p, (0, y))
        y += p.height + entre
    buf = io.BytesIO()
    folha.save(buf, "PNG")
    return buf.getvalue()


def _f(v: float) -> str:
    return f"{v:.4f}".rstrip("0").rstrip(".") if v else "0"


def _matriz_texto(rot: int, x: float, y: float) -> str:
    """Tm para escrever a `rot` graus (anti-horario) com origem (x, y) em coordenadas do PDF."""
    c, s = {0: (1, 0), 90: (0, 1), 180: (-1, 0), 270: (0, -1)}[rot]
    return f"{c} {s} {-s} {c} {_f(x)} {_f(y)} Tm"


def _origem_pdf(slot: Slot, largura_nova: float, caixa: tuple, dv: float = 0.0) -> tuple:
    """Origem (coordenadas do PDF) do texto novo, centrado na caixa de avanco do numero de exemplo
    (dv = deslocamento da linha de base no sentido "para baixo" da letra)."""
    eu, ev = EIXOS[slot.rot]
    d = slot.avanco / 2 - largura_nova / 2
    x, y = slot.origem[0] + eu[0] * d + ev[0] * dv, slot.origem[1] + eu[1] * d + ev[1] * dv
    return x + caixa[0], caixa[3] - y


def fator_ajuste(slot: Slot, texto: str) -> float:
    """Se o numero novo tem mais algarismos do que o de exemplo, reduz o tamanho para ocupar o mesmo espaco
    (igual em todos os bilhetes, pois todos os numeros tem o mesmo comprimento)."""
    return min(1.0, len(slot.texto) / max(len(texto), 1))


class LetraPDF:
    """Escreve os numeros com uma letra copiada de um PDF (vetorial)."""
    vetorial = True

    def __init__(self, leitor, fonte_ref, codigos: dict, n_bytes: int, larguras: dict, desc: tuple):
        self.leitor, self.fonte_ref = leitor, fonte_ref
        self.codigos, self.n_bytes, self.larguras, self._desc = codigos, n_bytes, larguras, desc

    @property
    def descricao(self) -> str:
        return t(self._desc[0], **self._desc[1])

    def contexto(self, doc: "Documento") -> "_CtxLetra":
        obj = self.fonte_ref.get_object() if isinstance(self.fonte_ref, IndirectObject) else self.fonte_ref
        ref = doc.w._add_object(obj.clone(doc.w))
        doc.fontes[NameObject("/FD")] = ref
        return _CtxLetra(self, doc)


class _CtxLetra:
    def __init__(self, letra: LetraPDF, doc: "Documento"):
        self.l, self.doc = letra, doc

    def ops(self, slot: Slot, texto: str, cor: tuple | None = None) -> str:
        l = self.l
        k = fator_ajuste(slot, texto)
        tam = slot.tamanho * k
        larg = sum(l.larguras[d] for d in texto) / 1000 * tam
        x, y = _origem_pdf(slot, larg, self.doc.caixa, -0.35 * slot.tamanho * (1 - k))   # mantem o centro vertical
        hexa = "".join(l.codigos[d].to_bytes(l.n_bytes, "big").hex() for d in texto)
        r, g, b = cor or slot.cor
        return (f"BT /FD {_f(tam)} Tf {_f(r)} {_f(g)} {_f(b)} rg {_matriz_texto(slot.rot, x, y)} "
                f"<{hexa}> Tj ET\n")


def letra_de_pdf(caminho: Path, nome_pedido: str, log: Log) -> LetraPDF | None:
    """Procura no PDF uma letra com os 10 algarismos e guarda o codigo de cada um. O Canva so embute as
    letras usadas, por isso um PDF com «0123456789» traz a letra completa para os numeros."""
    rd = _abrir_leitor(caminho)
    ex = pdftexto.Extrator(rd, rd.pages[0])
    por_fonte: dict = {}
    for c in ex.corridas:
        d = por_fonte.setdefault(id(c.fonte), {"fonte": c.fonte, "mapa": {}})
        for cod, ch in zip(c.codigos, c.chars):
            if ch in DIGITOS:
                d["mapa"][ch] = cod
    candidatos = [d for d in por_fonte.values() if len(d["mapa"]) == 10]
    if not candidatos:      # sem ToUnicode: aceita uma corrida com 10 codigos diferentes, na ordem 0..9
        for c in ex.corridas:
            if len(c.codigos) == 10 and len(set(c.codigos)) == 10:
                candidatos.append({"fonte": c.fonte, "mapa": {str(i): cod for i, cod in enumerate(c.codigos)}})
                break
    if not candidatos:
        return None
    escolhido = next((d for d in candidatos if _mesma_letra(d["fonte"].nome, nome_pedido)), None)
    if escolhido is None:
        escolhido = candidatos[0]
        log(msg("aviso_letra_diferente", usada=escolhido["fonte"].nome, pedida=nome_pedido))
    f = escolhido["fonte"]
    mapa = escolhido["mapa"]
    return LetraPDF(rd, f.ref if f.ref is not None else f.obj, {d: mapa[d] for d in DIGITOS}, f.n_bytes,
                    {d: f.largura(mapa[d]) for d in DIGITOS},
                    ("desc_letra_pdf", {"nome": f.nome, "pdf": Path(caminho).name}))


# ------------------------------------------------------------------ algarismos como imagem
@dataclass
class Glifo:
    mascara: Image.Image   # cobertura de tinta (L), mesma altura para todos (preserva a linha de base)
    w: int                 # largura da tinta (px)
    topo: float            # inicio da tinta na faixa (px)
    base: float            # fim da tinta na faixa (px)


def mascara_de_imagem(img: Image.Image) -> Image.Image:
    """Cobertura da tinta (0 = fundo, 255 = tinta), seja qual for a cor da imagem."""
    img = img.convert("RGBA")
    alfa = img.getchannel("A")
    if alfa.getextrema()[0] < 250:        # tem transparencia: a tinta e o alfa
        return alfa
    rgb = img.convert("RGB")
    w, h = rgb.size
    cantos = [rgb.getpixel(p) for p in ((0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1))]
    fundo = tuple(sorted(c[i] for c in cantos)[1] for i in range(3))
    dif = ImageChops.difference(rgb, Image.new("RGB", rgb.size, fundo))
    r, g, b = dif.split()
    m = ImageChops.lighter(ImageChops.lighter(r, g), b)
    hist = m.histogram()
    tinta = sum(hist[32:])
    if tinta == 0:
        raise ErroRifas("err_img_vazia")
    acc, ref = 0, 255
    for v in range(255, 31, -1):          # referencia = intensidade tipica da tinta
        acc += hist[v]
        if acc >= 0.10 * tinta:
            ref = v
            break
    ref = max(ref, 64)
    piso = 20                              # tira o ruido de JPEG
    return m.point(lambda v: 0 if v <= piso else min(255, int((v - piso) * 255 / max(ref - piso, 1))))


def _segmentar(mascara: Image.Image) -> list:
    """Devolve [(x0, x1)] de cada grupo de tinta (separados por colunas vazias)."""
    w, h = mascara.size
    binaria = mascara.point(lambda v: 255 if v >= 40 else 0)
    runs, ini = [], None
    for x in range(w):
        tem = binaria.crop((x, 0, x + 1, h)).getextrema()[1] > 0
        if tem and ini is None:
            ini = x
        elif not tem and ini is not None:
            runs.append((ini, x))
            ini = None
    if ini is not None:
        runs.append((ini, w))
    if not runs:
        return []
    alturas = []
    for x0, x1 in runs:
        bb = binaria.crop((x0, 0, x1, h)).getbbox()
        alturas.append(bb[3] - bb[1])
    maxh = max(alturas)
    return [r for r, a in zip(runs, alturas) if a >= 0.15 * maxh]   # ignora pontinhos / ruido


def extrair_glifos(mascara: Image.Image) -> list:
    runs = _segmentar(mascara)
    if len(runs) != 10:
        raise ErroRifas("err_img_simbolos", n=len(runs))
    w, h = mascara.size
    binaria = mascara.point(lambda v: 255 if v >= 40 else 0)
    caixas = []
    for x0, x1 in runs:
        bb = binaria.crop((x0, 0, x1, h)).getbbox()
        caixas.append((x0, bb[1], x1, bb[3]))
    y0 = min(c[1] for c in caixas)
    y1 = max(c[3] for c in caixas)
    f = min(1.0, LIMITE_ALTURA_GLIFO / (y1 - y0))
    glifos = []
    for (x0, gy0, x1, gy1) in caixas:
        faixa = mascara.crop((x0, y0, x1, y1))     # mesma faixa vertical -> linha de base preservada
        if f < 1.0:
            faixa = faixa.resize((max(1, round(faixa.width * f)), max(1, round(faixa.height * f))), Image.LANCZOS)
        glifos.append(Glifo(faixa, faixa.width, (gy0 - y0) * f, (gy1 - y0) * f))
    return glifos


def _medir_tinta(doc_orig, doc_branco, caixa: tuple, slot: Slot) -> tuple:
    """(retangulo da tinta do numero de exemplo, [(u_ini, u_fim)] de cada algarismo no sentido da escrita),
    em coordenadas da pagina (y para baixo)."""
    z = DPI_MEDIDA / 72
    area = slot.caixa()
    ia, area, sx, sy = _render_recorte(doc_orig, caixa, area, z)
    ib, _, _, _ = _render_recorte(doc_branco, caixa, area, z)
    dif = ImageChops.difference(ia, ib).convert("L").point(lambda v: 255 if v >= 40 else 0)
    bb = dif.getbbox()
    if bb is None:
        raise ErroRifas("err_medir", texto=slot.texto)
    rect = Ret(area.x0 + bb[0] / sx, area.y0 + bb[1] / sy, area.x0 + bb[2] / sx, area.y0 + bb[3] / sy)
    horiz = slot.rot in (0, 180)
    w, h = dif.size
    runs, ini = [], None
    for k in range(w if horiz else h):
        tem = dif.crop((k, 0, k + 1, h) if horiz else (0, k, w, k + 1)).getextrema()[1] > 0
        if tem and ini is None:
            ini = k
        elif not tem and ini is not None:
            runs.append((ini, k))
            ini = None
    if ini is not None:
        runs.append((ini, w if horiz else h))
    us = []
    for ra, rb in runs:
        if horiz:
            pa, pb = _uv((area.x0 + ra / sx, 0), slot.rot)[0], _uv((area.x0 + rb / sx, 0), slot.rot)[0]
        else:
            pa, pb = _uv((0, area.y0 + ra / sy), slot.rot)[0], _uv((0, area.y0 + rb / sy), slot.rot)[0]
        us.append((min(pa, pb), max(pa, pb)))
    return rect, sorted(us)


@dataclass
class _Calib:
    escala: float      # pt por px da imagem dos algarismos
    topo: float        # inicio da faixa no eixo v (altura da letra)
    centro: float      # centro do numero de exemplo no eixo u (sentido da escrita)
    v_centro: float    # centro vertical da tinta do numero de exemplo (eixo v)
    modelo: str        # "A": margens laterais por algarismo; "B": passo constante (algarismos de largura fixa)
    param: float       # B: passo entre centros dos algarismos (pt)
    margens: tuple = ()  # A: margem lateral de cada algarismo 0-9 (pt); intervalo entre a e b = margem[a] + margem[b]


class GlifosImagem:
    """Escreve os numeros colando a imagem de cada algarismo (tingida com a cor do template)."""
    vetorial = False

    def __init__(self, glifos: list, desc: tuple):
        self.glifos, self._desc = glifos, desc
        self.altura_faixa = glifos[0].mascara.height
        self.calib: dict = {}      # id(slot) -> _Calib

    @property
    def descricao(self) -> str:
        return t(self._desc[0], **self._desc[1])

    # -- calibracao: faz o "0001" desenhado coincidir com o "0001" do template
    def calibrar(self, info: InfoTemplate, template: Path | bytes, fundo: bytes, log: Log) -> None:
        d1, d2 = _abrir_pdfium(template), _abrir_pdfium(fundo)
        try:
            medidas, v1_ = [], {}
            for s in info.slots:
                r, runs = _medir_tinta(d1, d2, info.caixa, s)
                us, vs = zip(*(_uv(p, s.rot) for p in ((r.x0, r.y0), (r.x1, r.y1), (r.x0, r.y1), (r.x1, r.y0))))
                u0, u1, v0, v1 = min(us), max(us), min(vs), max(vs)
                gs = [self.glifos[int(c)] for c in s.texto]
                topo_min = min(g.topo for g in gs)
                hc = max(g.base for g in gs) - topo_min
                escala = (v1 - v0) / hc
                if (u1 - u0) < sum(g.w for g in gs) * escala - 0.15 * (v1 - v0) * (len(gs) - 1):
                    log(msg("aviso_mais_largos", texto=s.texto))
                v1_[id(s)] = v1
                medidas.append((s, u0, u1, v0, escala, topo_min, hc, runs if len(runs) == len(gs) else None))
        finally:
            d1.close()
            d2.close()

        # modelo de espacamento: que melhor explica as posicoes de cada algarismo no template?
        erro = {"A": 0.0, "B": 0.0}
        for s, u0, u1, v0, escala, topo_min, hc, runs in medidas:
            if not runs or len(runs) < 3:
                continue
            larg = [b - a for a, b in runs]
            d = [((runs[i + 1][0] + runs[i + 1][1]) - (runs[i][0] + runs[i][1])) / 2 for i in range(len(runs) - 1)]
            ink = [runs[i + 1][0] - runs[i][1] for i in range(len(runs) - 1)]
            p, g = sum(d) / len(d), sum(ink) / len(ink)
            erro["B"] += sum((x - p) ** 2 for x in d)
            erro["A"] += sum((d[i] - ((larg[i] + larg[i + 1]) / 2 + g)) ** 2 for i in range(len(d)))
        modelo = "B" if erro["B"] < erro["A"] else "A"

        # modelo A: margem lateral de cada algarismo (minimos quadrados com regularizacao), em px da folha
        obs = []
        for s, u0, u1, v0, escala, topo_min, hc, runs in medidas:
            if runs:
                obs += [(int(s.texto[i]), int(s.texto[i + 1]), (runs[i + 1][0] - runs[i][1]) / escala)
                        for i in range(len(runs) - 1)]
        margem_px = self._ajustar_margens(obs)

        pior_dpi = None
        for s, u0, u1, v0, escala, topo_min, hc, runs in medidas:
            gs = [self.glifos[int(c)] for c in s.texto]
            n = len(gs)
            margens: tuple = ()
            param = 0.0
            if modelo == "B":
                if runs:
                    ctr = [(a + b) / 2 for a, b in runs]
                    param = (ctr[-1] - ctr[0]) / (n - 1)
                    centro = (ctr[0] + ctr[-1]) / 2
                else:
                    param = ((u1 - u0) - (gs[0].w + gs[-1].w) * escala / 2) / (n - 1)
                    centro = (u0 + u1) / 2
            else:
                if obs:
                    margens = tuple(x * escala for x in margem_px)
                else:       # sem medidas por algarismo: intervalo uniforme
                    gap = ((u1 - u0) - sum(g.w for g in gs) * escala) / (n - 1)
                    margens = (gap / 2,) * 10
                # centro da caixa de avanco = centro da tinta corrigido pelas margens do 1.o e ultimo algarismo
                centro = (u0 + u1) / 2 - (margens[int(s.texto[-1])] - margens[int(s.texto[0])]) / 2
            self.calib[id(s)] = _Calib(escala, v0 - escala * topo_min, centro, (v0 + v1_[id(s)]) / 2, modelo,
                                       param, margens)
            dpi = 72 / escala
            pior_dpi = dpi if pior_dpi is None else min(pior_dpi, dpi)
        if pior_dpi is not None:
            log(msg("aviso_dpi_baixo" if pior_dpi < 300 else "info_dpi", dpi=f"{pior_dpi:.0f}"))

    @staticmethod
    def _ajustar_margens(obs: list) -> list:
        """obs = [(a, b, intervalo_px)]: intervalo(a, b) ~ m[a] + m[b]. Devolve m[0..9]."""
        if not obs:
            return [0.0] * 10
        medio = sum(g for _, _, g in obs) / len(obs) / 2
        m, lam = [medio] * 10, 0.3
        for _ in range(200):
            for d in range(10):
                num, den = lam * medio, lam
                for a, b, g in obs:
                    if a == d and b == d:
                        num += 2 * g
                        den += 4
                    elif a == d:
                        num += g - m[b]
                        den += 1
                    elif b == d:
                        num += g - m[a]
                        den += 1
                m[d] = num / den
        return m

    def contexto(self, doc: "Documento") -> "_CtxImagem":
        return _CtxImagem(self, doc)


def _img_xobject(w: PdfWriter, mascara: Image.Image, cor: tuple) -> IndirectObject:
    """Imagem RGB de cor constante com a mascara como transparencia (SMask)."""
    larg, alt = mascara.size
    sm = DecodedStreamObject()
    sm.set_data(mascara.tobytes())
    sm.update({NameObject("/Type"): NameObject("/XObject"), NameObject("/Subtype"): NameObject("/Image"),
               NameObject("/Width"): NumberObject(larg), NameObject("/Height"): NumberObject(alt),
               NameObject("/ColorSpace"): NameObject("/DeviceGray"), NameObject("/BitsPerComponent"): NumberObject(8)})
    sm_ref = w._add_object(sm.flate_encode())
    rgb = DecodedStreamObject()
    rgb.set_data(bytes(round(c * 255) for c in cor) * (larg * alt))
    rgb.update({NameObject("/Type"): NameObject("/XObject"), NameObject("/Subtype"): NameObject("/Image"),
                NameObject("/Width"): NumberObject(larg), NameObject("/Height"): NumberObject(alt),
                NameObject("/ColorSpace"): NameObject("/DeviceRGB"), NameObject("/BitsPerComponent"): NumberObject(8),
                NameObject("/SMask"): sm_ref})
    return w._add_object(rgb.flate_encode())


def _cm(rect: Ret, rot: int, caixa: tuple) -> str:
    """Matriz PDF que coloca a imagem (quadrado unitario) em `rect` (pagina, y para baixo), rodada `rot` graus
    no sentido anti-horario."""
    w, h = rect.width, rect.height
    x0, x1 = rect.x0 + caixa[0], rect.x1 + caixa[0]
    yb, yt = caixa[3] - rect.y1, caixa[3] - rect.y0          # y do PDF (para cima): base e topo do retangulo
    m = {0: (w, 0, 0, h, x0, yb), 90: (0, h, -w, 0, x1, yb), 180: (-w, 0, 0, -h, x1, yt), 270: (0, -h, w, 0, x0, yt)}[rot]
    return " ".join(_f(v) for v in m)


class _CtxImagem:
    """Estado por documento de saida: cada algarismo e criado uma unica vez como imagem do PDF e
    reutilizado por todas as paginas."""

    def __init__(self, g: GlifosImagem, doc: "Documento"):
        self.g, self.doc = g, doc
        self.nomes: dict = {}
        for s in doc.info.slots:
            self._nome(s.cor)

    def _nome(self, cor: tuple) -> int:
        """O indice dos 10 algarismos desta cor (cria-os, uma so vez, quando aparece uma cor nova: a cor por serie)."""
        if cor not in self.nomes:
            k = len(self.nomes)
            self.nomes[cor] = k
            for d, gl in enumerate(self.g.glifos):
                self.doc.xobjetos[NameObject(f"/G{k}_{d}")] = _img_xobject(self.doc.w, gl.mascara, cor)
        return self.nomes[cor]

    def ops(self, slot: Slot, texto: str, cor: tuple | None = None) -> str:
        g, caixa = self.g, self.doc.caixa
        c = g.calib[id(slot)]
        k = fator_ajuste(slot, texto)         # mais algarismos que o exemplo: tudo encolhe em torno do centro
        escala = c.escala * k
        topo = c.v_centro + (c.topo - c.v_centro) * k
        gs = [g.glifos[int(d)] for d in texto]
        larguras = [escala * x.w for x in gs]
        n = len(gs)
        faixa = escala * g.altura_faixa
        if c.modelo == "B":      # passo constante: centro de cada algarismo = centro do bloco + i*passo
            inicios = [c.centro + (i - (n - 1) / 2) * c.param * k - larguras[i] / 2 for i in range(n)]
        else:                    # margens por algarismo; bloco de tinta centrado na caixa de avanco
            ds = [int(d) for d in texto]
            gaps = [(c.margens[ds[i]] + c.margens[ds[i + 1]]) * k for i in range(n - 1)]
            total = sum(larguras) + sum(gaps)
            centro_tinta = c.centro + (c.margens[ds[-1]] - c.margens[ds[0]]) * k / 2
            inicios, u = [], centro_tinta - total / 2
            for i, w in enumerate(larguras):
                inicios.append(u)
                u += w + (gaps[i] if i < n - 1 else 0)
        ci = self._nome(cor or slot.cor)
        partes = []
        for d, w, ua in zip(texto, larguras, inicios):
            x1, y1 = _xy(ua, topo, slot.rot)
            x2, y2 = _xy(ua + w, topo + faixa, slot.rot)
            rect = Ret(min(x1, x2), min(y1, y2), max(x1, x2), max(y1, y2))
            partes.append(f"q {_cm(rect, slot.rot, caixa)} cm /G{ci}_{d} Do Q\n")
        # texto invisivel (Helvetica, modo 3): a rifa continua pesquisavel e a verificacao automatica funciona
        tam_h = slot.tamanho * k
        larg_h = len(texto) * 0.556 * tam_h
        x, y = _origem_pdf(slot, larg_h, caixa, -0.35 * slot.tamanho * (1 - k))
        partes.append(f"BT /FH {_f(tam_h)} Tf 3 Tr {_matriz_texto(slot.rot, x, y)} ({texto}) Tj 0 Tr ET\n")
        return "".join(partes)


def glifos_de_imagem(caminho: Path, log: Log) -> GlifosImagem:
    try:
        if caminho.suffix.lower() == ".pdf":
            img = imagem_de_pdf(caminho)
        else:
            img = Image.open(caminho)
            verificar_pixeis(img)
            img.load()
    except Exception as e:
        raise ErroRifas("err_abrir_ficheiro", nome=caminho.name, erro=str(e)) from e
    glifos = extrair_glifos(mascara_de_imagem(img))
    log(msg("log_imagem_ok", altura=glifos[0].mascara.height))
    return GlifosImagem(glifos, ("desc_imagem", {"nome": caminho.name}))


# ------------------------------------------------------------------ preparar
@dataclass
class Preparado:
    info: InfoTemplate
    escritores: dict           # nome da fonte no template -> escritor
    fundo: bytes               # PDF de 1 pagina: template sem numeros
    template: Path = Path()
    disp: "Disposicao | None" = None     # so com 1 rifa no template: como as copias enchem a folha

    @property
    def descricoes(self) -> list:
        vistos = {id(e): e for e in self.escritores.values()}
        return [e.descricao for e in vistos.values()]

    @property
    def por_pagina(self) -> int:
        """Rifas (numeros) por pagina de saida."""
        return self.disp.n if self.disp is not None else self.info.n_campos

    @property
    def caixa_da_rifa(self) -> tuple:
        """A rifa no modelo (x0, y0, x1, y1), em coordenadas do PDF: so uma zona da pagina quando a folha se enche com copias dela."""
        cx = self.info.caixa
        if self.disp is None:
            return cx
        c = self.disp.celula
        return cx[0] + c.x0, cx[3] - c.y1, cx[0] + c.x1, cx[3] - c.y0

    def com_folha(self, papel: str, margem_mm: float, n: int | None = None) -> "Preparado":
        """Copia deste Preparado (partilha o que e pesado) com a rifa repetida na folha; so para templates de 1 rifa."""
        return replace(self, disp=disposicao_da_folha(self.info, papel, margem_mm, n))


# ------------------------------------------------------------------ folha: uma rifa repetida o maximo de vezes
PAPEIS = {"A4": (595.276, 841.89), "A3": (841.89, 1190.551), "A5": (419.528, 595.276),
          "Letter": (612.0, 792.0), "Legal": (612.0, 1008.0)}
MM = 72 / 25.4
MARGEM_MM = 5                  # margem por defeito (as impressoras nao imprimem junto ao bordo)
AVISO_POR_PAGINA = 24          # acima disto as rifas ficam muito pequenas: avisa-se o utilizador
MAX_POR_FOLHA = 3000           # tecto de rifas numa folha (uma A3 cheia de rifas de 7 x 7 mm leva cerca de 2500)
ESPACO_MAX_MM = 15             # tecto do espaco entre rifas quando ha marcas de corte (o resto da folga fica so na margem)
_EPS = 0.01


@dataclass
class Disposicao:
    papel: str
    largura: float             # pagina de saida (pt)
    altura: float
    margem: float              # pt
    posicoes: list             # [(x, y, rot)] canto superior esquerdo de cada rifa na folha (y para baixo); rot 0 | 90
    maximo: int                # quantas cabem
    celula: Ret                # a rifa, no template (y para baixo)
    origem: str = "pagina"
    marcas: bool = False       # marcas de corte nas margens da folha (ver Documento._ops_marcas)
    escala: float = 1.0        # a rifa reduzida ou ampliada para caber num cartao ja picotado (core.picotadas)
    desvio: tuple = (0.0, 0.0)  # (direita, baixo) em pt: a correcao da impressora, igual na frente e no verso
    formato: str = ""          # o id de `picotadas.FORMATOS`, se a folha e picotada

    @property
    def n(self) -> int:
        return len(self.posicoes)

    @property
    def rodadas(self) -> int:
        return sum(1 for p in self.posicoes if p[2] == 90)


def _arrumar(aw: float, ah: float, cw: float, ch: float) -> list:
    """Maximo de retangulos cw x ch (rodados 90 graus ou nao) numa area aw x ah: dois blocos de grelha separados por
    um corte reto (vertical ou horizontal). Devolve [(x, y, rot)] com a origem no canto superior esquerdo.
    As hipoteses comparam-se so com contas; monta-se apenas a lista da melhor (no maximo `MAX_POR_FOLHA` rifas)."""
    tam = {0: (cw, ch), 90: (ch, cw)}

    def linhas_colunas(larg, alt, rot):
        w, h = tam[rot]
        return max(0, int((alt + _EPS) // h)), max(0, int((larg + _EPS) // w))

    melhor, chave = (), (0, 0)
    for a in (0, 90):
        b = 90 - a
        wa, ha = tam[a]
        cortes = [((0, 0, k * wa, ah, a), (k * wa, 0, aw - k * wa, ah, b)) for k in range(int((aw + _EPS) // wa) + 1)]
        cortes += [((0, 0, aw, k * ha, a), (0, k * ha, aw, ah - k * ha, b)) for k in range(int((ah + _EPS) // ha) + 1)]
        for blocos in cortes:       # mais rifas; a igualdade, menos rodadas
            n = {}
            for _, _, larg, alt, rot in blocos:
                nl, nc = linhas_colunas(larg, alt, rot)
                n[rot] = nl * nc
            if (n[0] + n[90], -n[90]) > chave:
                melhor, chave = blocos, (n[0] + n[90], -n[90])
    pos: list = []
    for x0, y0, larg, alt, rot in melhor:
        w, h = tam[rot]
        nl, nc = linhas_colunas(larg, alt, rot)
        for r in range(nl):
            if len(pos) >= MAX_POR_FOLHA:
                break
            pos += [(x0 + c * w, y0 + r * h, rot) for c in range(nc)]
    return pos[:MAX_POR_FOLHA]


def _espacar(pos: list, aw: float, ah: float, cw: float, ch: float) -> list:
    """Afasta as rifas de `pos` (saida de `_arrumar`, ainda sem margem nem centragem: a area e aw x ah) para a folga
    que sobra deixar de virar so margem extra (centragem) e passar a espaco ENTRE elas. Nunca muda quantas rifas ha
    nem a ordem; com encaixe perfeito (sem folga nenhuma) devolve `pos` sem alteracoes. Um corte entre dois blocos
    de orientacoes diferentes conta como uma so cadeia nesse eixo; no outro eixo cada bloco tem a sua folga."""
    tam = {0: (cw, ch), 90: (ch, cw)}

    def deslocamentos(bloco: list, eixo: int, livre: float) -> dict:
        valores = sorted(set(p[eixo] for p in bloco))
        k = len(valores)
        if k == 0:
            return {}
        fim = max(p[eixo] + tam[p[2]][eixo] for p in bloco)
        folga = max(0.0, livre - (fim - valores[0]))
        if k == 1:
            return {valores[0]: folga / 2}
        gap = min(folga / (k - 1), ESPACO_MAX_MM * MM)
        return {v: i * gap for i, v in enumerate(valores)}

    rots = sorted(set(r for _, _, r in pos))
    if len(rots) < 2:
        dx, dy = deslocamentos(pos, 0, aw), deslocamentos(pos, 1, ah)
        return [(x + dx[x], y + dy[y], r) for x, y, r in pos]
    a = [p for p in pos if p[2] == rots[0]]
    b = [p for p in pos if p[2] == rots[1]]
    fim_a_x = max(p[0] + tam[p[2]][0] for p in a)
    fim_b_x = max(p[0] + tam[p[2]][0] for p in b)
    inicio_a_x, inicio_b_x = min(p[0] for p in a), min(p[0] for p in b)
    divisao_x = fim_a_x <= inicio_b_x + _EPS or fim_b_x <= inicio_a_x + _EPS       # blocos lado a lado (corte vertical)
    if divisao_x:
        dx = deslocamentos(a + b, 0, aw)
        dy_a, dy_b = deslocamentos(a, 1, ah), deslocamentos(b, 1, ah)
        return [(x + dx[x], y + (dy_a if r == rots[0] else dy_b)[y], r) for x, y, r in a + b]
    dy = deslocamentos(a + b, 1, ah)
    dx_a, dx_b = deslocamentos(a, 0, aw), deslocamentos(b, 0, aw)
    return [(x + (dx_a if r == rots[0] else dx_b)[x], y + dy[y], r) for x, y, r in a + b]


def disposicao_da_folha(info: InfoTemplate, papel: str, margem_mm: float, n: int | None = None, espacos: bool = False) -> Disposicao:
    """Como encher uma folha `papel` com a rifa do template (so `info.n_campos == 1`). `n` = quantas por folha
    (None = o maximo que couber). `espacos`: afasta as rifas entre si (ver `_espacar`), para a margem poder ficar
    pequena e as marcas de corte (`Documento._ops_marcas`) terem onde desenhar entre cada rifa."""
    if info.n_campos != 1 or info.celula is None:
        raise ErroRifas("err_folha_varias")
    cel = info.celula
    cw, ch = max(cel.width, 1.0), max(cel.height, 1.0)          # nunca menos de 1 pt de lado
    margem = max(0.0, margem_mm) * MM
    W0, H0 = PAPEIS[papel]
    melhor = None
    for W, H in ((W0, H0), (H0, W0)):          # folha em altura e em largura: fica a que levar mais
        aw, ah = W - 2 * margem, H - 2 * margem
        if aw <= 0 or ah <= 0:
            continue
        pos = _arrumar(aw, ah, cw, ch)
        chave = (len(pos), -sum(1 for p in pos if p[2]), W <= H)
        if melhor is None or chave > melhor[0]:
            melhor = (chave, W, H, pos)
    if melhor is None or not melhor[3]:
        raise ErroRifas("err_rifa_grande", w=f"{cw / MM:.0f}", h=f"{ch / MM:.0f}", papel=papel, margem=f"{margem_mm:g}")
    _, W, H, pos = melhor      # ja vem por blocos, cada um em ordem de leitura: os numeros crescem bloco a bloco
    if espacos:
        pos = _espacar(pos, W - 2 * margem, H - 2 * margem, cw, ch)
    tam = {0: (cw, ch), 90: (ch, cw)}
    x0, y0 = min(p[0] for p in pos), min(p[1] for p in pos)
    x1, y1 = max(p[0] + tam[p[2]][0] for p in pos), max(p[1] + tam[p[2]][1] for p in pos)
    dx, dy = (W - (x1 - x0)) / 2 - x0, (H - (y1 - y0)) / 2 - y0     # grelha centrada na folha
    pos = [(x + dx, y + dy, r) for x, y, r in pos]
    maximo = len(pos)
    if n is not None:
        pos = pos[:max(1, min(n, maximo))]
        # recentrar o subconjunto: truncar tira sempre do fim (ordem de leitura), por isso o que fica ficava
        # encostado ao topo/esquerda e toda a folga ia para o lado de baixo/direito (margens desiguais, a
        # guilhotina a direito já não serve para todas as linhas)
        x0, y0 = min(p[0] for p in pos), min(p[1] for p in pos)
        x1, y1 = max(p[0] + tam[p[2]][0] for p in pos), max(p[1] + tam[p[2]][1] for p in pos)
        dx, dy = (W - (x1 - x0)) / 2 - x0, (H - (y1 - y0)) / 2 - y0
        pos = [(x + dx, y + dy, r) for x, y, r in pos]
    return Disposicao(papel, W, H, margem, pos, maximo, cel, info.celula_origem)


def preparar(template: Path, algarismos: Path | None, log: Log = _sem_log) -> Preparado:
    """Le o template e o ficheiro dos algarismos 0-9 (obrigatorio)."""
    info = analisar_template(template)
    log(msg("log_template", n=info.n_campos, primeiro=info.primeiro, ultimo=info.ultimo))
    if info.n_paginas > 1:
        log(msg("aviso_paginas_template", n=info.n_paginas))
    if algarismos is None:
        raise ErroAlgarismos("err_sem_ficheiro_algarismos", info)

    try:
        algarismos = Path(algarismos)
        if not algarismos.exists():
            raise ErroRifas("err_ficheiro_inexistente", caminho=str(algarismos))
        ext = algarismos.suffix.lower()
        if ext == ".pdf":
            esc = letra_de_pdf(algarismos, info.fontes[0], log)
            if esc is None:
                log(msg("log_pdf_imagem"))
                esc = glifos_de_imagem(algarismos, log)
        elif ext in EXT_IMAGEM:
            esc = glifos_de_imagem(algarismos, log)
        else:
            raise ErroRifas("err_formato")
    except ErroAlgarismos:
        raise
    except ErroRifas as e:      # o template esta bem; o problema e o ficheiro dos algarismos
        raise ErroAlgarismos(e.chave, info, **e.params) from e
    except Exception as e:
        raise ErroAlgarismos("err_usar_ficheiro", info, nome=algarismos.name, erro=str(e)) from e
    if len(info.fontes) > 1:
        log(msg("aviso_varias_letras"))

    fundo = criar_fundo(template, info)
    if not esc.vetorial:    # imagem: calibrar contra o template (precisa do original e do "sem numeros")
        esc.calibrar(info, Path(template) if info.direita else _pagina_direita(_abrir_leitor(template)), fundo, log)
    return Preparado(info, {n: esc for n in info.fontes}, fundo, Path(template))


# ------------------------------------------------------------------ documento de saida
class Documento:
    """Um PDF de saida: o fundo (template sem numeros) e guardado uma so vez como Form XObject e cada
    pagina so tem a referencia a ele + os numeros."""

    def __init__(self, prep: Preparado, marca=None, qr=None, assinatura: str = "", prefixos: tuple = (), sufixo: str = "", verso=None, barras: int = 0):
        self.sufixo = sufixo                # o mesmo em todos os bilhetes (series.py)
        self.verso = verso                  # `VersoPronto` ou None
        self._versos: dict = {}             # bilhetes na folha -> o conteudo do verso dela, igual em todas as folhas cheias
        self.folhas: list = []              # as paginas da frente, por ordem
        self.info = prep.info
        self.caixa = prep.info.caixa
        self.disp = prep.disp
        self.w = PdfWriter()
        rd = PdfReader(io.BytesIO(prep.fundo))
        pg = rd.pages[0]
        form = DecodedStreamObject()
        form.set_data(pg.get_contents().get_data())
        self.bbox = bbox = prep.caixa_da_rifa
        form.update({NameObject("/Type"): NameObject("/XObject"), NameObject("/Subtype"): NameObject("/Form"),
                     NameObject("/BBox"): ArrayObject([FloatObject(v) for v in bbox]),
                     NameObject("/Resources"): pg["/Resources"]})
        self.xobjetos = DictionaryObject({NameObject("/Bg"): self.w._add_object(form.clone(self.w))})
        helv = DictionaryObject({NameObject("/Type"): NameObject("/Font"), NameObject("/Subtype"): NameObject("/Type1"),
                                 NameObject("/BaseFont"): NameObject("/Helvetica"),
                                 NameObject("/Encoding"): NameObject("/WinAnsiEncoding")})
        helv_b = DictionaryObject({NameObject("/Type"): NameObject("/Font"), NameObject("/Subtype"): NameObject("/Type1"),
                                   NameObject("/BaseFont"): NameObject("/Helvetica-Bold"),
                                   NameObject("/Encoding"): NameObject("/WinAnsiEncoding")})
        self.fontes = DictionaryObject({NameObject("/FH"): self.w._add_object(helv), NameObject("/FB"): self.w._add_object(helv_b)})
        self.ctxs = {id(e): e.contexto(self) for e in prep.escritores.values()}
        self.prep = prep
        self.recursos = self.w._add_object(DictionaryObject({NameObject("/XObject"): self.xobjetos,
                                                             NameObject("/Font"): self.fontes}))
        self.largura, self.altura = prep.info.largura, prep.info.altura
        if self.disp is not None:
            self.largura, self.altura = self.disp.largura, self.disp.altura
        self.marcas = self._ops_marcas()
        self.qr = qr if self.disp is not None else None
        marca = marca if self.disp is not None else None
        # `barras` e o numero de modulos do codigo mais comprido do pedido (`barras.modulos_do_pedido`); 0 = sem codigo de barras
        self.lugar_barras = None
        if barras:
            if self.disp is None or (lugar := lugares.lugar_barras(self.info, bbox, barras, marca, self.qr, prefixos, sufixo)) is None:
                raise ErroRifas("err_barras_nao_cabe")
            self.lugar_barras, self.modulo_barras = lugar, (lugar[2] - lugar[0]) / barras
        lugar_logo, self.lugar_qr = lugares.lugares(self.info, bbox, marca, self.qr, prefixos, sufixo, self.lugar_barras)
        self.logo = self._logotipo(marca, lugar_logo) if marca is not None else ""
        self.assinatura_ops = self._assinatura(assinatura) if self.disp is not None and assinatura else ""

    def _matriz_rifa(self, x: float, y: float, rot: int) -> str:
        """Matriz que leva a rifa (zona `bbox` do template) para a posicao (x, y) da folha (canto superior esquerdo,
        y para baixo), rodada `rot` graus no sentido anti-horario."""
        cx0, cy0, cx1, cy1 = self.bbox
        cw, ch, alt = cx1 - cx0, cy1 - cy0, self.altura
        s = self.disp.escala
        x, y = x + self.disp.desvio[0], y + self.disp.desvio[1]
        if rot == 0:
            return f"{_f(s)} 0 0 {_f(s)} {_f(x - s * cx0)} {_f(alt - y - s * (ch + cy0))}"
        return f"0 {_f(s)} {_f(-s)} 0 {_f(x + s * (ch + cy0))} {_f(alt - y - s * (cw + cx0))}"

    def _logotipo(self, marca, lugar: tuple) -> str:
        """Embebe o logotipo (uma so vez neste PDF) e devolve os operadores que o desenham no seu lugar (`lugares`), em coordenadas do
        template (dentro do q...Q de cada rifa na folha)."""
        w = self.w
        img = DecodedStreamObject()
        img.set_data(marca.rgb)
        img.update({NameObject("/Type"): NameObject("/XObject"), NameObject("/Subtype"): NameObject("/Image"),
                    NameObject("/Width"): NumberObject(marca.largura), NameObject("/Height"): NumberObject(marca.altura),
                    NameObject("/ColorSpace"): NameObject("/DeviceRGB"), NameObject("/BitsPerComponent"): NumberObject(8)})
        if marca.alfa is not None:
            sm = DecodedStreamObject()
            sm.set_data(marca.alfa)
            sm.update({NameObject("/Type"): NameObject("/XObject"), NameObject("/Subtype"): NameObject("/Image"),
                       NameObject("/Width"): NumberObject(marca.largura), NameObject("/Height"): NumberObject(marca.altura),
                       NameObject("/ColorSpace"): NameObject("/DeviceGray"), NameObject("/BitsPerComponent"): NumberObject(8)})
            img[NameObject("/SMask")] = w._add_object(sm.flate_encode())
        self.xobjetos[NameObject("/Logo")] = w._add_object(img.flate_encode())
        x0, y0, x1, y1 = lugar
        return f"q {_f(x1 - x0)} 0 0 {_f(y1 - y0)} {_f(x0)} {_f(y0)} cm /Logo Do Q\n"

    def _assinatura(self, texto: str) -> str:
        """Uma linha pequena e cinzenta com o endereco do gerador, no canto inferior direito de cada rifa (coordenadas do
        template, dentro do q...Q de cada rifa na folha). Ao contrario do logotipo e do QR, o canto e fixo (nao ha posicao
        a escolher) e o texto fica alinhado a esquerda de uma reserva de largura fixa, para nao precisar de medir a
        largura real do texto numa letra proporcional (a Helvetica so tem tabela de largura para os caracteres do
        prefixo, em `series.py`)."""
        x0, y0, x1, _y1 = self.bbox
        tam = 5.5
        reserva = min((x1 - x0) * 0.5, 110.0)
        x, y = x1 - reserva, y0 + 4.0
        seguro = texto.replace("\\", r"\\").replace("(", r"\(").replace(")", r"\)")
        return f"BT /FH {_f(tam)} Tf 0.55 0.55 0.55 rg {_matriz_texto(0, x, y)} ({seguro}) Tj ET\n"

    def _ops_qr(self, prefixo: str, num: str) -> str:
        """O QR de verificacao deste bilhete, no seu lugar da rifa (coordenadas do template, dentro do q...Q da rifa)."""
        from . import qr as modulo_qr
        x, y, x1, _y1 = self.lugar_qr
        return modulo_qr.ops_pdf(modulo_qr.modulos(modulo_qr.url(self.qr, prefixo.strip(), num + self.sufixo)), x, y, x1 - x)

    def _ops_barras(self, prefixo: str, num: str) -> str:
        """O codigo de barras deste bilhete, com o numero tal como vai impresso, no sitio reservado (coordenadas do template, dentro do q...Q da rifa)."""
        return codigo_de_barras.ops_pdf(prefixo + num + self.sufixo, self.lugar_barras, self.modulo_barras)

    def _ops_marcas(self) -> str:
        """Marcas de corte (tracos curtos pretos) a prolongar cada linha de corte: nas margens da folha (como sempre)
        e tambem ENTRE cada rifa, quando ha espaco para isso (ver `disposicao_da_folha(..., espacos=True)`). Cada
        lado de cada rifa recebe a sua propria marca, a apontar para o espaco livre mais proximo nessa direcao (a
        folha, ou a rifa vizinha): sem espaco (encostadas, como antes de haver `espacos`) nao ha marca nenhuma nesse
        lado, e o resultado fica identico ao de antes. Vazio se não há folha ou as marcas estão desligadas."""
        d = self.disp
        if d is None or not d.marcas or not d.posicoes:
            return ""
        cw, ch = d.celula.width, d.celula.height
        caixas = [(x, y, x + (cw if rot == 0 else ch), y + (ch if rot == 0 else cw)) for x, y, rot in d.posicoes]
        folga = 1.0 * MM                                     # a marca nao toca na zona de corte (nem, havendo vizinha, nela)
        # junto a folha so precisa de 1 folga (do lado da rifa); junto a outra rifa precisa de 2 (uma de cada lado,
        # para a marca nao tocar em nenhuma das duas): comp_pagina/comp_vizinha
        comp_pagina = lambda livre: min(3.5 * MM, livre - folga)          # noqa: E731
        comp_vizinha = lambda livre: min(3.5 * MM, livre - 2 * folga)     # noqa: E731
        sobrepoe = lambda a0, a1, b0, b1: min(a1, b1) - max(a0, b0) > _EPS    # noqa: E731

        tracos: set = set()
        for ax, ay, bx, by in caixas:
            outras = [o for o in caixas if o != (ax, ay, bx, by)]
            acima = [o[3] for o in outras if o[3] <= ay + _EPS and sobrepoe(o[0], o[2], ax, bx)]
            comp = comp_vizinha if acima else comp_pagina
            if (c := comp(ay - (max(acima) if acima else 0.0))) >= 1:
                tracos |= {(round(v, 2), round(ay - folga, 2), round(v, 2), round(ay - folga - c, 2)) for v in (ax, bx)}
            abaixo = [o[1] for o in outras if o[1] >= by - _EPS and sobrepoe(o[0], o[2], ax, bx)]
            comp = comp_vizinha if abaixo else comp_pagina
            if (c := comp((min(abaixo) if abaixo else d.altura) - by)) >= 1:
                tracos |= {(round(v, 2), round(by + folga, 2), round(v, 2), round(by + folga + c, 2)) for v in (ax, bx)}
            esquerda = [o[2] for o in outras if o[2] <= ax + _EPS and sobrepoe(o[1], o[3], ay, by)]
            comp = comp_vizinha if esquerda else comp_pagina
            if (c := comp(ax - (max(esquerda) if esquerda else 0.0))) >= 1:
                tracos |= {(round(ax - folga, 2), round(v, 2), round(ax - folga - c, 2), round(v, 2)) for v in (ay, by)}
            direita = [o[0] for o in outras if o[0] >= bx - _EPS and sobrepoe(o[1], o[3], ay, by)]
            comp = comp_vizinha if direita else comp_pagina
            if (c := comp((min(direita) if direita else d.largura) - bx)) >= 1:
                tracos |= {(round(bx + folga, 2), round(v, 2), round(bx + folga + c, 2), round(v, 2)) for v in (ay, by)}
        linhas = [f"{_f(a)} {_f(d.altura - b)} m {_f(c)} {_f(d.altura - e)} l S" for a, b, c, e in sorted(tracos)]
        return "q 0 G 0.4 w\n" + "\n".join(linhas) + "\nQ\n" if linhas else ""

    def _escrever(self, slot: Slot, num: str, prefixo: str, cor: tuple | None) -> str:
        """Os operadores de um numero (e do prefixo e do sufixo, se houver) no sitio do numero de exemplo `slot`."""
        ops = self.ctxs[id(self.prep.escritores[slot.fonte])].ops(slot, num, cor)
        if prefixo:
            ops += self._ops_letras(slot, num, prefixo, cor)
        if self.sufixo:
            ops += self._ops_letras(slot, num, self.sufixo, cor, depois=True)
        if (cabe := lugares.encaixe(self.info, slot, num, prefixo, self.sufixo, self.bbox)) is not None:
            ops = self._encaixar(slot, ops, *cabe)
        return ops

    def _encaixar(self, slot: Slot, ops: str, escala: float, desvio: float) -> str:
        """`ops` reduzido `escala` vezes e deslocado `desvio` pt no sentido da escrita, sem mudar a altura do meio dos algarismos (`lugares.encaixe`)."""
        eu, ev = EIXOS[slot.rot]
        dv = -0.35 * slot.tamanho * (1 - escala)
        x, y = slot.origem[0] + self.caixa[0], self.caixa[3] - slot.origem[1]                          # a origem do numero, que passa a (x + dx, y + dy)
        dx, dy = eu[0] * desvio + ev[0] * dv, -(eu[1] * desvio + ev[1] * dv)
        return f"q {_f(escala)} 0 0 {_f(escala)} {_f(x + dx - escala * x)} {_f(y + dy - escala * y)} cm\n{ops}Q\n"

    def _ops_letras(self, slot: Slot, num: str, texto: str, cor: tuple | None, depois: bool = False) -> str:
        """O prefixo (ou, `depois`, o sufixo) em Helvetica-Bold, com o mesmo tamanho e cor dos algarismos, a terminar um pouco antes do 1.o algarismo
        (ou a comecar um pouco depois do ultimo): os algarismos ficam exatamente onde estariam sem ele e cresce para fora."""
        from .series import largura_do_prefixo
        k = fator_ajuste(slot, num)
        tam = slot.tamanho * k
        bloco = slot.avanco * min(1.0, len(num) / max(len(slot.texto), 1))        # largura aproximada do numero, centrado na caixa
        u = slot.avanco / 2 + bloco / 2 + 0.15 * tam if depois else slot.avanco / 2 - bloco / 2 - 0.15 * tam - largura_do_prefixo(texto, tam)
        eu, ev = EIXOS[slot.rot]
        dv = -0.35 * slot.tamanho * (1 - k)
        x = slot.origem[0] + eu[0] * u + ev[0] * dv + self.caixa[0]
        y = self.caixa[3] - (slot.origem[1] + eu[1] * u + ev[1] * dv)
        r, g, b = cor or slot.cor
        return f"BT /FB {_f(tam)} Tf {_f(r)} {_f(g)} {_f(b)} rg {_matriz_texto(slot.rot, x, y)} ({texto}) Tj ET\n"

    def adicionar_linha(self, linha: list, prefixo: str = "", cor: tuple | None = None) -> None:
        if self.disp is not None:
            # todas as rifas da folha sao o mesmo desenho (campo 1): cada uma e o fundo + os numeros, tudo dentro
            # de um q...Q com a matriz da posicao (os numeros e a calibracao ficam nas coordenadas do template)
            slots1 = [s for s in self.info.slots if s.campo == 1]
            partes = []
            for i, num in enumerate(linha):
                x, y, rot = self.disp.posicoes[i]
                ops = "".join(self._escrever(s, num, prefixo, cor) for s in slots1)
                qr = self._ops_qr(prefixo, num) if self.qr is not None else ""
                barras = self._ops_barras(prefixo, num) if self.lugar_barras is not None else ""
                partes.append(f"q {self._matriz_rifa(x, y, rot)} cm /Bg Do\n{self.logo}{qr}{barras}{ops}{self.assinatura_ops}Q\n")
            conteudo = "".join(partes) + self.marcas
        else:
            ops = []
            for slot in self.info.slots:
                if slot.campo <= len(linha):
                    ops.append(self._escrever(slot, linha[slot.campo - 1], prefixo, cor))
            conteudo = "/Bg Do\n" + "".join(ops)
        w = self.w
        pg = w.add_blank_page(width=self.largura, height=self.altura)
        if self.disp is None:
            pg.mediabox = RectangleObject(self.caixa)
        st = DecodedStreamObject()
        st.set_data(conteudo.encode("latin-1"))
        pg[NameObject("/Contents")] = w._add_object(st.flate_encode())
        pg[NameObject("/Resources")] = self.recursos
        self.folhas.append(pg)
        if self.verso is not None:
            self._adicionar_verso(len(linha))

    def _adicionar_verso(self, n: int) -> None:
        """A pagina do verso da folha que se acabou de juntar, com `n` bilhetes: o texto no sitio de cada um, sem marcas de corte (cortam-se pela frente)."""
        from . import controlo, verso
        w, v = self.w, self.verso
        if n not in self._versos:
            if "/Verso" not in self.xobjetos:
                self.xobjetos[NameObject("/Verso")] = controlo.textos_embebidos(w, v.pdf, v.tamanho)
            x0, y0 = (0.0, 0.0) if self.disp is not None else self.caixa[:2]
            ops = []
            s, (dx, dy) = (self.disp.escala, self.disp.desvio) if self.disp is not None else (1.0, (0.0, 0.0))
            x0, y0 = x0 + dx, y0 - dy                      # o desvio depois de espelhar: na pagina do verso vai para o mesmo lado
            for ret, rot in v.lugares[:n]:
                a, b, c, d, e, f = verso.matriz(ret, rot, self.altura)
                a, b, c, d = (_f(k * s) for k in (a, b, c, d))
                ops.append(f"q {a} {b} {c} {d} {_f(e + x0)} {_f(f + y0)} cm /Verso Do Q\n")
            st = DecodedStreamObject()
            st.set_data("".join(ops).encode("latin-1"))
            self._versos[n] = w._add_object(st.flate_encode())
        pg = w.add_blank_page(width=self.largura, height=self.altura)
        if self.disp is None:
            pg.mediabox = RectangleObject(self.caixa)
        pg[NameObject("/Contents")] = self._versos[n]
        pg[NameObject("/Resources")] = self.recursos

    def escrever_textos(self, arranjos: list, cinzento: float) -> None:
        """#507: poe por cima de cada folha da frente os textos dos seus bilhetes (`arranjos[folha][posicao]`, None = sem texto)."""
        from . import textos_bilhete, verso
        s, (dx, dy) = (self.disp.escala, self.disp.desvio) if self.disp is not None else (1.0, (0.0, 0.0))
        x0, y0 = (dx, -dy) if self.disp is not None else self.caixa[:2]
        matrizes = [(*(k * s for k in m[:4]), m[4] + x0, m[5] + y0) for m in (verso.matriz(ret, rot, self.altura) for ret, rot in caixas_na_frente(self.prep))]
        folhas = [[(m, a) for m, a in zip(matrizes, da_folha) if a is not None] for da_folha in arranjos]
        paginas = PdfReader(io.BytesIO(textos_bilhete.pdf_das_folhas(folhas, (self.largura, self.altura), cinzento))).pages
        ax, ay = (0.0, 0.0) if self.disp is not None else self.caixa[:2]
        for i, (pg, folha) in enumerate(zip(self.folhas, folhas)):
            if not folha:
                continue
            form = DecodedStreamObject()
            form.set_data(paginas[i].get_contents().get_data())
            form = form.flate_encode()
            form.update({NameObject("/Type"): NameObject("/XObject"), NameObject("/Subtype"): NameObject("/Form"),
                         NameObject("/BBox"): ArrayObject([FloatObject(v) for v in (ax, ay, ax + self.largura, ay + self.altura)]),
                         NameObject("/Resources"): paginas[i]["/Resources"].clone(self.w)})
            self.xobjetos[NameObject(f"/T{i}")] = self.w._add_object(form)
            st = DecodedStreamObject()
            st.set_data(f"/T{i} Do\n".encode("latin-1"))
            pg[NameObject("/Contents")] = ArrayObject([pg.raw_get("/Contents"), self.w._add_object(st)])

    def gravar(self, destino) -> None:
        if isinstance(destino, (io.BytesIO,)):
            self.w.write(destino)
        else:
            with open(destino, "wb") as f:
                self.w.write(f)


# ------------------------------------------------------------------ gerar
@dataclass
class Trabalho:
    saida: Path
    nome: str = ""
    inicio: int = 1
    fim: int = 100
    por_ficheiro: int | None = None     # None = tudo num unico PDF
    digitos: int = 4
    # series e saltos (ver series.py); por omissao nada disto muda o resultado
    prefixos: tuple = ()                # texto antes dos algarismos; com mais de um, cada um e uma serie com os seus ficheiros
    saltar: tuple = ()                  # ((a, b), ...) numeros que nunca se imprimem
    passo: int = 1                      # de quanto em quanto se conta a partir do `inicio` (2: 1, 3, 5...); o `fim` pode nao calhar
    sufixo: str = ""                    # texto depois dos algarismos, o mesmo em todas as series
    cor_por_serie: bool = False         # com varias series, uma cor para cada
    marca: object | None = None         # core.marca.Marca: o logotipo em cada rifa (so templates de uma rifa, em folha)
    cor_numeros: tuple | None = None    # (r, g, b) 0..1: a cor dos numeros (a da serie, se ha, ganha)
    qr: object | None = None            # core.qr.Qr: um QR de verificacao em cada rifa (so em modo folha)
    assinatura: str = ""                # endereco do site no rodape de cada rifa, se nao vazio (so em modo folha; M.crescimento)
    por_pilha: bool = False             # ordem dos numeros: False = folha a folha; True = cada posicao da folha desce por todas as folhas do ficheiro
    verso: str = ""                     # texto do verso de cada bilhete (`verso.limpo`): depois de cada folha vem a do verso. Conteudo da pessoa: nunca em registos
    barras: bool = False                # um codigo de barras Code 128 com o numero (so modelos com sitio reservado: `lugares.tem_barras`; ver `barras`)
    textos: object | None = None        # core.textos_bilhete.Textos: um texto diferente em cada bilhete. Dados pessoais: nunca em registos nem erros

    @property
    def faces(self) -> int:
        """Paginas de PDF por folha de papel."""
        return 2 if self.verso else 1


@dataclass
class Resultado:
    caminho: Path
    paginas: int
    erros: list
    dados: bytes | None = None          # so com `gerar(..., em_memoria=True)`: o PDF, que nao se escreveu em `caminho`

    @property
    def ok(self) -> bool:
        return not self.erros


def nome_seguro(nome: str) -> str:
    return re.sub(r'[<>:"/\\|?*\x00-\x1f]', "", nome).strip(" .")


def validar(tr: Trabalho, por_pagina: int) -> None:
    if not nome_seguro(tr.nome):
        raise ErroRifas("err_nome")
    if tr.inicio < 0 or tr.fim < tr.inicio:
        raise ErroRifas("err_intervalo")
    if not 1 <= tr.digitos <= MAX_DIGITOS:
        raise ErroRifas("err_digitos", max=MAX_DIGITOS)
    if tr.prefixos or tr.saltar or tr.sufixo or tr.passo != 1:
        from .series import validar_extras
        validar_extras(tr)
    if tr.por_ficheiro is not None:
        if tr.por_ficheiro < 1:
            raise ErroRifas("err_max")
        if tr.por_ficheiro % por_pagina:
            sug = max(tr.por_ficheiro // por_pagina, 1) * por_pagina
            raise ErroRifas("err_max_multiplo", max=tr.por_ficheiro, n=por_pagina, sug=sug)


def planear(tr: Trabalho, por_pagina: int) -> list:
    """[(caminho do PDF, primeiro numero, ultimo numero)]; `por_pagina` = rifas por pagina de saida. So o intervalo simples: com series, saltos ou
    passo o plano e o de `series.planear_partes`."""
    validar(tr, por_pagina)
    largura = max(tr.digitos, len(str(tr.fim)))
    if tr.por_ficheiro is None:
        partes = [(tr.inicio, tr.fim)]
    else:
        partes = [(a, min(a + tr.por_ficheiro - 1, tr.fim)) for a in range(tr.inicio, tr.fim + 1, tr.por_ficheiro)]
    base = nome_seguro(tr.nome)
    return [(tr.saida / f"{base} - {a:0{largura}d} - {b:0{largura}d}.pdf", a, b) for a, b in partes]


def inicios_das_pilhas(qtd: int, por_pagina: int) -> list[int]:
    """Por pilha: o indice (na lista de `qtd` numeros de um ficheiro) do 1.o numero de cada posicao da folha, ou seja, o que sai na 1.a folha.
    So a ultima folha pode ficar incompleta: as posicoes que ela preenche levam um numero por folha e as outras menos um."""
    folhas = -(-qtd // por_pagina)
    na_ultima = qtd - (folhas - 1) * por_pagina
    return [k * (folhas - 1) + min(k, na_ultima) for k in range(min(por_pagina, qtd))]


def em_linhas(nums: list, por_pagina: int, por_pilha: bool = False) -> list:
    """Os numeros de UM ficheiro repartidos pelas folhas dele: uma linha por folha, cada numero na sua posicao. Folha a folha, a linha enche-se com os
    seguintes; por pilha, cada posicao leva numeros seguidos de folha em folha, para cada monte ficar por ordem depois de cortar."""
    if not por_pilha:
        return [nums[i:i + por_pagina] for i in range(0, len(nums), por_pagina)]
    inicios = inicios_das_pilhas(len(nums), por_pagina)
    folhas = -(-len(nums) // por_pagina)
    na_ultima = len(nums) - (folhas - 1) * por_pagina
    return [[nums[i + f] for i in (inicios if f < folhas - 1 else inicios[:na_ultima])] for f in range(folhas)]


def linhas_de_numeros(a: int, b: int, n_campos: int, largura: int, por_pilha: bool = False) -> list:
    return em_linhas([f"{i:0{largura}d}" for i in range(a, b + 1)], n_campos, por_pilha)


@dataclass(frozen=True)
class VersoPronto:
    """O verso, igual em todos os ficheiros do pedido: o texto desenhado e o sitio de cada bilhete na folha."""
    pdf: bytes                 # so o texto, numa pagina do tamanho da caixa
    tamanho: tuple             # (largura, altura) da caixa, no sentido em que se le
    lugares: list              # [((x0, y0, x1, y1), rot)] na folha do verso, y para baixo, pela ordem dos bilhetes da folha


def caixas_na_frente(prep: Preparado) -> list:
    """[((x0, y0, x1, y1), rot)] na folha, y para baixo: a parte de cada bilhete onde se escreve (`InfoTemplate.versos`), pela ordem dos bilhetes da folha."""
    from . import verso
    rot0 = verso.leitura(prep.info)
    if prep.disp is None:
        return [(ret, rot0) for ret in prep.info.versos]
    d = prep.disp
    x0, y0, x1, y1 = prep.info.versos[0]
    a0, b0, a1, b1 = x0 - d.celula.x0, y0 - d.celula.y0, x1 - d.celula.x0, y1 - d.celula.y0         # dentro da rifa
    cw, s = d.celula.width, d.escala
    a0, b0, a1, b1, cw = a0 * s, b0 * s, a1 * s, b1 * s, cw * s
    return [((x + a0, y + b0, x + a1, y + b1) if rot == 0 else (x + b0, y + cw - a1, x + b1, y + cw - a0), (rot0 + rot) % 360)
            for x, y, rot in d.posicoes]


def cinzento_dos_textos(prep: Preparado, arranjos: list) -> float:
    """Preto ou branco, o que se le sobre o modelo onde ficam os `arranjos` (`textos_bilhete.cor`)."""
    from . import textos_bilhete
    doc = _abrir_pdfium(prep.fundo)
    try:
        pg = doc[0]
        z = min(2.0, 1200 / max(pg.get_size()))
        im = pg.render(scale=z, grayscale=True).to_pil().convert("L")
    finally:
        doc.close()
    return textos_bilhete.cor(prep.info, arranjos, im, z)


def textos_tapam(prep: Preparado, tr: Trabalho, arranjos: list, qr=None, largura: int = 0) -> bool:
    """Algum texto fica por cima de um numero, do logotipo, do QR ou do codigo de barras?"""
    from . import textos_bilhete
    caixa = prep.caixa_da_rifa
    ocupado = list(lugares.caixas_dos_numeros(prep.info, tr.prefixos, tr.sufixo, caixa))
    if prep.disp is not None:
        modulos = codigo_de_barras.modulos_do_pedido(tr.prefixos, largura, tr.sufixo) if tr.barras else 0
        sitio = lugares.lugar_barras(prep.info, caixa, modulos, tr.marca, qr, tr.prefixos, tr.sufixo) if modulos else None
        ocupado += [r for r in (sitio, *lugares.lugares(prep.info, caixa, tr.marca, qr, tr.prefixos, tr.sufixo, sitio)) if r is not None]
    return textos_bilhete.tapa(arranjos, prep.info, ocupado)


def preparar_verso(prep: Preparado, texto: str) -> VersoPronto | None:
    """None sem texto. Levanta os erros de `verso.verificar`."""
    if not texto:
        return None
    from . import controlo, verso
    tamanho = verso.caixa_do_texto(prep.info)
    larg, alt = (prep.info.largura, prep.info.altura) if prep.disp is None else (prep.disp.largura, prep.disp.altura)
    frente = caixas_na_frente(prep)
    lugares_ = [(verso.espelhar(ret, larg, alt), verso.rotacao_espelhada(rot, larg, alt)) for ret, rot in frente]
    return VersoPronto(controlo.pdf_dos_textos(verso.textos_do_arranjo(verso.arranjar(texto, *tamanho)), tamanho), tamanho, lugares_)


def _montar(linhas: list, prep: Preparado, progresso: Callable[[], None] | None = None,
            cancelar: threading.Event | None = None, prefixo: str = "", cor: tuple | None = None, marca=None, qr=None,
            assinatura: str = "", prefixos: tuple = (), sufixo: str = "", verso: VersoPronto | None = None, barras: int = 0) -> Documento:
    doc = Documento(prep, marca, qr, assinatura, prefixos or (prefixo,), sufixo, verso, barras)
    for row in linhas:
        if cancelar is not None and cancelar.is_set():
            raise Cancelado()
        doc.adicionar_linha(row, prefixo, cor)
        if progresso:
            progresso()
    return doc


def _texto_pagina(pagina) -> str:
    tp = pagina.get_textpage()
    try:
        return tp.get_text_range()
    finally:
        tp.close()


def _verso_mal(doc, n_folhas: int, linhas: list) -> int | None:
    """O indice da 1.a pagina do verso que nao tem um texto por bilhete, ou None. As folhas cheias partilham o mesmo conteudo: veem-se a 1.a e a ultima."""
    for f in {0, n_folhas - 1}:
        pg = doc[2 * f + 1]
        try:
            if sum(1 for _ in pg.get_objects(max_depth=1)) != len(linhas[f]):
                return 2 * f + 1
        finally:
            pg.close()
    return None


def _textos_a_menos(dados, arranjos: list, antes: list, faces: int) -> int | None:
    """O indice da 1.a pagina onde os textos dos bilhetes nao entraram (`antes`: quantos objetos tinha cada folha sem eles), ou None."""
    doc = _abrir_pdfium(dados)
    try:
        for f, folha in enumerate(arranjos):
            if _objetos(doc, f * faces) != antes[f] + (1 if any(a is not None for a in folha) else 0):
                return f * faces
    finally:
        doc.close()
    return None


def _objetos(doc, i: int) -> int:
    pg = doc[i]
    try:
        return sum(1 for _ in pg.get_objects(max_depth=1))
    finally:
        pg.close()


def verificar(destino: Path | bytes, linhas: list, prep: Preparado, largura: int, faces: int = 1) -> list:
    """Cada pagina tem de ter os numeros da sua linha (`em_linhas`, na ordem escolhida), 2x cada (talao + principal),
    alem dos numeros fixos do template (ex.: o ano na data do sorteio; numa folha com varias copias da mesma
    rifa, uma vez por copia). Com `faces` = 2, a seguir a cada uma vem a do verso, onde nao ha numeros de bilhetes: um numero escrito pela pessoa no
    texto do verso nao se confunde com eles, porque essas paginas nao se leem."""
    erros = []
    padrao = re.compile(rf"(?<!\d)\d{{{largura},}}(?!\d)")
    bg = _abrir_pdfium(prep.fundo)
    try:
        fixos = padrao.findall(_texto_pagina(bg[0]))
    finally:
        bg.close()
    mult, repetida = prep.info.n_numeros, prep.disp is not None
    doc = _abrir_pdfium(destino)
    try:
        if len(doc) != len(linhas) * faces:
            erros.append(msg("ver_paginas", tem=len(doc), esperado=len(linhas) * faces))
        elif faces == 2 and linhas and (mal := _verso_mal(doc, len(linhas), linhas)) is not None:
            erros.append(msg("ver_pagina", i=mal + 1, esperado=[], achado=[]))
        for i in range(min(len(doc) // faces, len(linhas))):
            pg = doc[i * faces]
            achados = sorted(padrao.findall(_texto_pagina(pg)))
            pg.close()
            c_esp = Counter()
            for k, n in enumerate(linhas[i]):
                c_esp[n] += mult.get(1 if repetida else k + 1, 2)
            copias = len(linhas[i]) if repetida else 1
            c_ach, c_fix = Counter(achados), Counter({k: v * copias for k, v in Counter(fixos).items()})
            # todos os numeros dos bilhetes tem de estar la (2x cada); o que sobrar so pode ser numero fixo do
            # template (o PDFium nem sempre extrai o texto de formularios aninhados, por isso tambem pode faltar)
            if (any(c_ach[k] < v for k, v in c_esp.items())
                    or any(c_ach[k] - c_esp.get(k, 0) > c_fix.get(k, 0) for k in c_ach)):
                erros.append(msg("ver_pagina", i=i * faces + 1, esperado=sorted(c_esp.elements()), achado=achados))
    finally:
        doc.close()
    return erros


def gerar(tr: Trabalho, prep: Preparado, log: Log = _sem_log,
          progresso: Callable[[int, int], None] | None = None,
          cancelar: threading.Event | None = None, em_memoria: bool = False) -> list:
    """Gera os PDFs. progresso(feitas, total) conta paginas. Devolve [Resultado]. Com `em_memoria` nada se escreve em disco: cada PDF vem em `Resultado.dados`."""
    from . import series, textos_bilhete
    info = prep.info
    por_pagina = prep.por_pagina
    partes = series.planear_partes(tr, por_pagina)
    largura = series.largura(tr.digitos, tr.inicio, tr.fim, tr.passo)
    if prep.disp is not None:
        d = prep.disp
        log(msg("log_folha", papel=d.papel, n=d.n, w=f"{d.escala * d.celula.width / MM:.0f}", h=f"{d.escala * d.celula.height / MM:.0f}"))
        if d.n > AVISO_POR_PAGINA:
            log(msg("aviso_muitas", n=d.n))
    verso = preparar_verso(prep, tr.verso)
    arranjos = textos_bilhete.arranjar(tr.textos, info) if tr.textos is not None else []
    if largura > len(info.primeiro):
        log(msg("aviso_algarismos", exemplo=len(info.primeiro), largura=largura,
              pct=round(100 * len(info.primeiro) / largura)))
    qtd_serie = sum(len(p.numeros) for p in partes) // max(1, len(tr.prefixos))
    if qtd_serie % por_pagina:
        log(msg("aviso_multiplo", qtd=qtd_serie, n=por_pagina))
    if not em_memoria:
        try:
            tr.saida.mkdir(parents=True, exist_ok=True)
        except OSError as e:
            raise ErroRifas("err_pasta", erro=str(e)) from e

    if lugares.tapa_numero(prep, tr.marca, tr.qr, tr.prefixos, tr.sufixo):
        log(msg("aviso_tapa_numero"))
    cinzento = 0.0
    if arranjos:
        cinzento = cinzento_dos_textos(prep, arranjos)
        if textos_tapam(prep, tr, arranjos, tr.qr, largura):
            log(msg("aviso_textos_tapam"))
    total = sum(-(-len(p.numeros) // por_pagina) for p in partes) * tr.faces
    feitas = 0
    barras = codigo_de_barras.modulos_do_pedido(tr.prefixos, largura, tr.sufixo) if tr.barras else 0

    def passo():
        nonlocal feitas
        feitas += tr.faces
        if progresso:
            progresso(feitas, total)

    resultados, feitos = [], 0
    for parte in partes:
        destino = parte.destino
        nums = [f"{i:0{largura}d}" for i in parte.numeros]
        linhas = em_linhas(nums, por_pagina, tr.por_pilha)
        paginas = len(linhas) * tr.faces
        log(msg("log_a_gerar", nome=destino.name, paginas=paginas))
        doc = _montar(linhas, prep, passo, cancelar, parte.prefixo, parte.cor, tr.marca, tr.qr, tr.assinatura, tr.prefixos, tr.sufixo, verso, barras)
        alvo = io.BytesIO() if em_memoria else destino
        erros = []
        if arranjos:
            # os numeros verificam-se antes de la por os textos, que tambem podem ter algarismos
            sem_textos = io.BytesIO()
            doc.gravar(sem_textos)
            erros = verificar(sem_textos.getvalue(), linhas, prep, largura, tr.faces)
            antes = _abrir_pdfium(sem_textos.getvalue())
            objetos = [_objetos(antes, f * tr.faces) for f in range(len(linhas))]
            antes.close()
            da_parte = arranjos[feitos:feitos + len(nums)]
            nas_folhas = em_linhas(da_parte + [None] * (len(nums) - len(da_parte)), por_pagina, tr.por_pilha)
            doc.escrever_textos(nas_folhas, cinzento)
        feitos += len(nums)
        try:
            doc.gravar(alvo)
        except Exception as e:
            raise ErroRifas("err_gravar", nome=destino.name, erro=str(e)) from e
        finally:
            del doc
        dados = alvo.getvalue() if em_memoria else None
        if not arranjos:
            erros = verificar(dados if em_memoria else destino, linhas, prep, largura, tr.faces)
        elif (mal := _textos_a_menos(dados if em_memoria else destino, nas_folhas, objetos, tr.faces)) is not None:
            erros.append(msg("ver_pagina", i=mal + 1, esperado=[], achado=[]))
        r = Resultado(destino, paginas, erros, dados)
        resultados.append(r)
        mb = (len(dados) if em_memoria else destino.stat().st_size) / 1e6                                  # a casa decimal escreve-se na lingua (core.i18n)
        if r.ok:
            log(msg("log_pronto_ok", nome=destino.name, paginas=paginas, mb=mb))
        else:
            log(msg("log_pronto_erro", nome=destino.name, paginas=paginas, mb=mb, n=len(erros), primeiro=erros[0]))
    return resultados


def pagina_previa(prep: Preparado, inicio: int, digitos: int, fim: int | None = None, dpi: int = 160, prefixo: str = "",
                  cor: tuple | None = None, saltar: tuple = (), marca=None, assinatura: str = "", prefixos: tuple = (),
                  por_pilha: bool = False, por_ficheiro: int | None = None, passo: int = 1, sufixo: str = "", verso: str = "",
                  barras: bool = False, textos=None) -> bytes:
    """PNG da 1.a pagina, com os numeros dela (e, como `pdf_da_previa`, prefixo, sufixo, cor, saltos, passo, logotipo e ordem). Com texto no verso,
    a folha do verso vai por baixo."""
    return png_das_paginas(pdf_da_previa(prep, inicio, digitos, fim, prefixo, cor, saltar, marca, assinatura=assinatura, prefixos=prefixos,
                                       por_pilha=por_pilha, por_ficheiro=por_ficheiro, passo=passo, sufixo=sufixo, verso=verso, barras=barras, textos=textos), dpi)


def pdf_da_previa(prep: Preparado, inicio: int, digitos: int, fim: int | None = None, prefixo: str = "",
                  cor: tuple | None = None, saltar: tuple = (), marca=None, qr=None, assinatura: str = "", prefixos: tuple = (),
                  por_pilha: bool = False, por_ficheiro: int | None = None, passo: int = 1, sufixo: str = "", verso: str = "",
                  barras: bool = False, textos=None) -> bytes:
    """PDF de 1 pagina, ou 2 com texto no `verso` (bytes) com os numeros da 1.a folha (`numeros_da_previa`): o que `pagina_previa` desenha, mas ainda vetorial
    (a webapp mostra-o no browser com PDF.js). `prefixo`, `cor`, `saltar`, `passo` e `sufixo`: como num pedido com series (ver series.py);
    `prefixos`: os de todas as series, para o logotipo e o QR ficarem onde ficam nos PDFs gerados. `textos`: os de `Trabalho.textos` (ve-se a lista toda,
    desenham-se os da 1.a folha)."""
    linhas = [numeros_da_previa(prep.por_pagina, inicio, digitos, fim, saltar, por_pilha, por_ficheiro, passo)]
    modulos = codigo_de_barras.modulos_do_pedido(prefixos or (prefixo,), len(linhas[0][0]), sufixo) if barras and linhas[0] else 0
    doc = _montar(linhas, prep, prefixo=prefixo, cor=cor, marca=marca, qr=qr, assinatura=assinatura, prefixos=prefixos, sufixo=sufixo, verso=preparar_verso(prep, verso),
                  barras=modulos)
    if textos is not None:
        from . import textos_bilhete
        arranjos = textos_bilhete.arranjar(textos, prep.info)
        ordens = ordens_da_previa(prep.por_pagina, inicio, fim, saltar, por_pilha, por_ficheiro, passo)
        doc.escrever_textos([[arranjos[i] if i < len(arranjos) else None for i in ordens]], cinzento_dos_textos(prep, arranjos))
    buf = io.BytesIO()
    doc.gravar(buf)
    return buf.getvalue()


def numeros_da_previa(n: int, inicio: int, digitos: int, fim: int | None = None, saltar: tuple = (), por_pilha: bool = False,
                      por_ficheiro: int | None = None, passo: int = 1) -> list[str]:
    """Os numeros (sem prefixo nem sufixo) que `pdf_da_previa` desenha numa folha de `n` rifas: os primeiros `n` que se imprimem ou, por pilha
    (que precisa do `fim`), o 1.o de cada posicao na 1.a folha do 1.o ficheiro. So contas: o intervalo pode ser enorme."""
    from . import series
    largura = series.largura(digitos, inicio, fim if fim is not None else inicio + n * passo, passo)
    return [f"{series.numero_na_ordem(inicio, saltar, i, passo):0{largura}d}" for i in ordens_da_previa(n, inicio, fim, saltar, por_pilha, por_ficheiro, passo)]


def ordens_da_previa(n: int, inicio: int, fim: int | None = None, saltar: tuple = (), por_pilha: bool = False, por_ficheiro: int | None = None,
                     passo: int = 1) -> list[int]:
    """Que bilhetes sao esses: a ordem (0 = o 1.o que se imprime) do de cada posicao da folha."""
    from . import series
    qtd = n if fim is None else series.quantos(inicio, fim, saltar, passo)
    if por_pilha and fim is not None:
        if por_ficheiro is not None and por_ficheiro > 0:
            qtd = min(qtd, por_ficheiro)
        return inicios_das_pilhas(qtd, n)
    return list(range(min(qtd, n)))


def pagina_template(caminho: Path, dpi: int = 90) -> bytes:
    return png_de_pagina(Path(caminho), dpi)
