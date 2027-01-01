"""As etiquetas (senhas) de levantamento do preçário (`docs/PLANO_PRECARIO.md`): numa festa paga-se num sítio e levanta-se noutro. Cada artigo do preçário vira uma senha com a imagem,
o nome, o preço (opcional) e **onde se levanta** (a zona de cada secção: «Bar», «Cozinha»…); imprimem-se `copias` senhas de cada artigo em folhas A4 (3 × 8) com guias de corte.

- **Combos:** um combo dá uma senha por cada artigo que o compõe, cada uma com a zona da sua secção (a bifana levanta-se na cozinha, a cerveja no bar) e o nome do combo por cima;
  é a ligação entre os combos entre secções e as zonas de levantamento.
- **Dois tamanhos:** cada tamanho tem as suas senhas, com o rótulo («P», «G») e o preço dele: ver `_tamanhos_de`. Vale também para os combos.
- **Zonas:** uma cor por zona (até 8 cores que se distinguem de longe) na faixa de baixo; as senhas saem agrupadas por zona e por artigo para cortar e entregar às equipas.
- **Sem numeração:** as senhas são iguais entre si (fotocopiam-se); para vales numerados e verificáveis, vales de fichas (`core/vales.py`).
Nada se guarda: os textos só entram no PDF. Os mesmos limites de letras do preçário (`core/letras.py`): um texto que o PDF não escreve dá `err_precario_texto`.

**Etiquetas numeradas (B8, no fim do ficheiro):** etiquetas de qualquer tamanho com um número diferente em cada uma (autocolantes de inventário, senhas de
vez, bengaleiro…). Daqui só sai o TEMPLATE de uma etiqueta com o número 0001 uma vez — uma sugestão desenhada a partir do tamanho, do estilo e dos textos
(`Numerada`), ou um desenho próprio do editor (`desenho_proprio`, as mesmas regras de `core/editor.py` com os limites de tamanho das etiquetas) — e os
algarismos da galeria. Quem numera e arruma é o motor das rifas, como nos vales: um template de uma só peça enche a folha com o máximo que couber
(`motor.disposicao_da_folha`, com rodadas quando ganham lugares; `escolha_folha` quando a pessoa pede outra coisa), séries, saltos, QR e PDF/ZIP.
"""
from __future__ import annotations

import io
from dataclasses import dataclass, field, replace
from pathlib import Path

from . import barras as codigo_de_barras
from . import editor, galeria, letras, moeda as mod_moeda, precario, precario_catalogo as cat
from .motor import MARGEM_MM, MM, PAPEIS, ErroRifas, InfoTemplate, Ret, disposicao_da_folha

MAX_COPIAS = 99                   # senhas de cada artigo
MAX_SENHAS = 1200                 # senhas por pedido (50 folhas): cada folha é um PDF mais pesado e mais papel
MAX_ZONA = 20                     # letras do nome de uma zona
COLUNAS, LINHAS = 3, 8            # senhas por folha: 24
MARGEM = 20.0
CORES_ZONA = ((0.12, 0.47, 0.71), (0.84, 0.15, 0.16), (0.17, 0.63, 0.17), (0.58, 0.40, 0.74), (0.89, 0.47, 0.05), (0.09, 0.62, 0.63), (0.55, 0.34, 0.29), (0.35, 0.35, 0.35))
CINZA = (0.45, 0.45, 0.45)


@dataclass(frozen=True)
class Etiquetas:
    precario: precario.Precario
    zonas: dict = field(default_factory=dict)      # id da secção -> nome da zona onde se levanta (vazio = sem zona)
    copias: int = 10                                # senhas de cada artigo (1 a `MAX_COPIAS`)
    preco: bool = True                              # mostrar o preço na senha


@dataclass(frozen=True)
class Senha:
    nome: str
    emoji: str = ""
    foto: bytes = b""
    preco: int | None = None
    zona: str = ""
    tamanho: str = ""                               # o rótulo do tamanho («P», «G»), num preçário com dois tamanhos
    menu: str = ""                                  # o nome do combo de que esta senha faz parte (vazio = artigo avulso)


def _zona_de(e: Etiquetas, categoria: str) -> str:
    return " ".join(str(e.zonas.get(categoria, "")).split())


def validar(e: Etiquetas) -> None:
    """Levanta `ErroRifas` (`err_etiquetas`, `err_etiquetas_limite`, e as do preçário) com o que não serve; nada se desenha antes disto."""
    precario.validar(e.precario)
    if not isinstance(e.copias, int) or isinstance(e.copias, bool) or not 1 <= e.copias <= MAX_COPIAS:
        raise ErroRifas("err_etiquetas", max=MAX_COPIAS)
    if not isinstance(e.zonas, dict) or len(e.zonas) > len(cat.CATEGORIAS) or any(k not in cat.CATEGORIAS or not isinstance(v, str) for k, v in e.zonas.items()):
        raise ErroRifas("err_etiquetas", max=MAX_COPIAS)
    for v in e.zonas.values():
        precario._texto_ok(" ".join(v.split()), MAX_ZONA)
    if len(senhas(e)) > MAX_SENHAS:
        raise ErroRifas("err_etiquetas_limite", max=MAX_SENHAS)


def _tamanhos_de(ln: precario.Linha, p: precario.Precario) -> list[tuple[str, int | None]]:
    """[(rótulo, preço)] de cada tamanho em que a linha se vende: os que têm preço ou, sem nenhum (escrevem-se à mão no preçário), os dois.
    Sem `tamanhos`, um só e sem rótulo. O site faz a mesma conta (`tamanhosDaLinha`, em `Precario.tsx`)."""
    if not p.tamanhos:
        return [("", ln.preco)]
    todos = [(r.strip(), v) for r, v in zip(p.rotulos, (ln.preco, ln.preco2), strict=True)]
    return [x for x in todos if x[1] is not None] or todos


def senhas(e: Etiquetas) -> list[Senha]:
    """As senhas pela ordem em que se imprimem: por zona (a ordem em que aparecem nas secções) e, dentro de cada uma, por artigo, com as `copias` de cada artigo (e tamanho) seguidas."""
    p = e.precario
    tipos: list[Senha] = []
    for c, linhas in precario._agrupar(p):
        for ln in linhas:
            nome = precario._nome_da_linha(ln, p.lingua)
            for tamanho, preco in _tamanhos_de(ln, p):
                if ln.combo:
                    for a in ln.combo:
                        art = cat.ARTIGOS[a]
                        tipos.append(Senha(cat.nome_imprimivel(art, p.lingua), art.emoji, b"", None, _zona_de(e, art.categoria), tamanho, nome))
                else:
                    emoji = ln.emoji or (cat.ARTIGOS[ln.artigo].emoji if ln.artigo else "")
                    tipos.append(Senha(nome, emoji, ln.foto, preco if e.preco else None, _zona_de(e, c), tamanho))
    ordem_zonas: dict[str, int] = {}
    for s in tipos:
        ordem_zonas.setdefault(s.zona, len(ordem_zonas))
    tipos.sort(key=lambda s: ordem_zonas[s.zona])                  # estável: dentro de cada zona, a ordem do preçário
    return [s for s in tipos for _ in range(e.copias)]


def zonas_em_uso(e: Etiquetas) -> list[str]:
    """Os nomes das zonas que as senhas levam, sem repetir, pela ordem das senhas (a legenda de cores)."""
    vistas: list[str] = []
    for s in senhas(e):
        if s.zona and s.zona not in vistas:
            vistas.append(s.zona)
    return vistas


def _linhas_do_nome(nome: str, negrito: bool, largura: float, max_linhas: int, grande: float, pequeno: float) -> tuple[list[str], float]:
    """O nome partido em até `max_linhas` linhas com a maior letra (entre `grande` e `pequeno`) em que cabe; o que não cabe corta-se com «…»."""
    tam = grande
    while True:
        palavras, linhas, atual = nome.split(), [], ""
        for w in palavras:
            teste = f"{atual} {w}".strip()
            if letras.largura(teste, negrito, tam) <= largura or not atual:
                atual = teste
            else:
                linhas.append(atual)
                atual = w
        linhas.append(atual)
        if len(linhas) <= max_linhas and all(letras.largura(x, negrito, tam) <= largura for x in linhas):
            return linhas, tam
        if tam <= pequeno:
            break
        tam -= 0.5
    linhas = linhas[:max_linhas]
    linhas[-1] = precario._ajustado(linhas[-1] + "…", negrito, tam, largura, tam)[0]
    return [precario._ajustado(x, negrito, tam, largura, tam)[0] for x in linhas], tam


def _senha(c, e: Etiquetas, d, s: Senha, x: float, y: float, w: float, h: float, cor_zona) -> None:
    """Uma senha com o canto inferior esquerdo em (x, y): faixa do evento em cima, a imagem e o nome ao meio e a zona de levantamento em baixo."""
    p = e.precario
    lg = p.lingua
    c.setFillColorRGB(*d.papel)
    c.rect(x, y, w, h, stroke=0, fill=1)
    alt_cab, alt_zona = h * 0.2, h * 0.26
    # a faixa de cima: o título do preçário (o do evento)
    c.setFillColorRGB(*d.principal)
    c.rect(x, y + h - alt_cab, w, alt_cab, stroke=0, fill=1)
    titulo = p.titulo.strip()
    if titulo:
        texto_cab = (0.12, 0.12, 0.12) if precario._luminancia(d.principal) >= 0.58 else (1.0, 1.0, 1.0)
        t, tam = precario._ajustado(titulo, True, 10, w - 14, 6)
        c.setFillColorRGB(*texto_cab)
        c.setFont(letras.fonte(t, True), tam)
        c.drawCentredString(x + w / 2, y + h - alt_cab / 2 - tam * 0.33, t)
    # a faixa de baixo: onde se levanta
    base = y
    if s.zona:
        c.setFillColorRGB(*cor_zona)
        c.rect(x, y, w, alt_zona, stroke=0, fill=1)
        texto_zona = (0.12, 0.12, 0.12) if precario._luminancia(cor_zona) >= 0.58 else (1.0, 1.0, 1.0)
        rotulo = f"{letras.rotulo('web_etiquetas_levantar', lg)}: {s.zona}"
        t, tam = precario._ajustado(rotulo, True, 12, w - 14, 6.5)
        c.setFillColorRGB(*texto_zona)
        c.setFont(letras.fonte(t, True), tam)
        c.drawCentredString(x + w / 2, y + alt_zona / 2 - tam * 0.33, t)
        base = y + alt_zona
    corpo_h = (y + h - alt_cab) - base
    # o corpo: imagem à esquerda, nome (até 2 linhas) e, se houver, o preço
    x0 = x + 9
    lado = min(corpo_h - 10, 46)
    centro_y = base + corpo_h / 2
    if p.imagens and s.foto:
        c.drawImage(precario._foto(s.foto), x0, centro_y - lado / 2, lado, lado, preserveAspectRatio=True, anchor="c", mask="auto")
        x0 += lado + 8
    elif p.imagens and s.emoji:
        c.drawImage(precario._imagem(s.emoji, precario._cor_texto(d)), x0, centro_y - lado / 2, lado, lado, mask="auto")
        x0 += lado + 8
    larg_texto = x + w - 9 - x0
    cor_texto = precario._cor_texto(d)
    linhas, tam = _linhas_do_nome(s.nome, True, larg_texto, 2, 17, 8)
    extra_menu = bool(s.menu)
    preco = mod_moeda.formatar(s.preco, p.moeda, lg) if s.preco is not None else ""
    pe = [x for x in ((s.tamanho, cor_texto), (preco, precario._cor_realce(d))) if x[0]]          # a linha do fundo: o rótulo do tamanho e o preço
    n_blocos = len(linhas) + (1 if pe else 0) + (1 if extra_menu else 0)
    altura_bloco = len(linhas) * tam * 1.12 + (16 if pe else 0) + (9 if extra_menu else 0)
    y_texto = centro_y + altura_bloco / 2 if n_blocos else centro_y
    if extra_menu:
        t, tam_m = precario._ajustado(f"{letras.rotulo('web_etiquetas_menu', lg)}: {s.menu}", False, 7.5, larg_texto, 5.5)
        c.setFillColorRGB(*(precario._cor_suave(d)))
        c.setFont(letras.fonte(t), tam_m)
        y_texto -= 7
        c.drawString(x0, y_texto, t)
        y_texto -= 2
    c.setFillColorRGB(*cor_texto)
    for ln in linhas:
        y_texto -= tam * 1.0
        c.setFont(letras.fonte(ln, True), tam)
        c.drawString(x0, y_texto, ln)
        y_texto -= tam * 0.12
    if pe:                                                                     # cada um na sua letra: juntos podiam não caber em nenhuma
        larguras = [letras.largura(t, True, 11.5) for t, _ in pe]
        k = min(1.0, larg_texto / (sum(larguras) + 7 * (len(pe) - 1))) if s.tamanho else 1.0
        for (t, cor), larg in zip(pe, larguras, strict=True):
            c.setFillColorRGB(*cor)
            c.setFont(letras.fonte(t, True), 11.5 * k)
            c.drawString(x0, y_texto - 13.5, t)
            x0 += (larg + 7) * k


def criar_pdf(e: Etiquetas) -> bytes:
    """O PDF das etiquetas (folhas A4 com 3 × 8 senhas e guias de corte). Levanta `ErroRifas` se algo não serve (ver `validar`)."""
    validar(e)
    from reportlab.pdfgen import canvas
    d = precario._desenho(e.precario)
    todas = senhas(e)
    zonas = zonas_em_uso(e)
    larg, alt = precario.FORMATOS["A4"]
    w, h = (larg - 2 * MARGEM) / COLUNAS, (alt - 2 * MARGEM) / LINHAS
    por_folha = COLUNAS * LINHAS
    creditos = cat.texto_creditos(cat.fontes_usadas(s.emoji for s in todas if e.precario.imagens and s.emoji and not s.foto), e.precario.lingua)
    saida = io.BytesIO()
    c = canvas.Canvas(saida, pagesize=(larg, alt), pageCompression=1, invariant=1)
    c.setTitle((e.precario.titulo.strip() or "Etiquetas") + " (etiquetas)")
    for inicio in range(0, len(todas), por_folha):
        for k, s in enumerate(todas[inicio:inicio + por_folha]):
            col, lin = k % COLUNAS, k // COLUNAS
            cor = CORES_ZONA[zonas.index(s.zona) % len(CORES_ZONA)] if s.zona else CINZA
            _senha(c, e, d, s, MARGEM + col * w, alt - MARGEM - (lin + 1) * h, w, h, cor)
        c.setStrokeColorRGB(0.55, 0.55, 0.55)                                  # as guias de corte, a tracejado, por cima de tudo
        c.setLineWidth(0.5)
        c.setDash(4, 3)
        for i in range(COLUNAS + 1):
            c.line(MARGEM + i * w, MARGEM - 6, MARGEM + i * w, alt - MARGEM + 6)
        for j in range(LINHAS + 1):
            c.line(MARGEM - 6, MARGEM + j * h, larg - MARGEM + 6, MARGEM + j * h)
        c.setDash()
        if creditos:
            c.setFillColorRGB(*CINZA)
            c.setFont(letras.fonte(creditos), 5.5)
            c.drawString(MARGEM - 6, 4, creditos)
        c.showPage()
    c.save()
    return saida.getvalue()


# ------------------------------------------------------------------ de dicionários (a API e a app Windows)
def de_dict(d: dict, lingua: str | None = None) -> Etiquetas:
    """As etiquetas de um dicionário (JSON): `precario` (o de `core.precario.de_dict`), `zonas` ({secção: nome}), `copias` e `preco`; tipos errados dão `ErroRifas`."""
    if not isinstance(d, dict) or not isinstance(d.get("precario"), dict):
        raise ErroRifas("err_etiquetas", max=MAX_COPIAS)
    copias = d.get("copias", 10)
    zonas = d.get("zonas") or {}
    if isinstance(copias, bool) or not isinstance(copias, int) or not isinstance(zonas, dict) or any(not isinstance(k, str) or not isinstance(v, str) for k, v in zonas.items()):
        raise ErroRifas("err_etiquetas", max=MAX_COPIAS)
    p = replace(precario.de_dict(d["precario"], lingua), formato="A4", orientacao="vertical")          # as senhas têm folha própria: o formato do preçário não conta
    return Etiquetas(p, {k: v for k, v in zonas.items() if v.strip()}, copias, bool(d.get("preco", True)))


# ------------------------------------------------------------------ B8: etiquetas numeradas (o template de UMA etiqueta; quem numera é o motor das rifas)
FORMATOS_NUMERADAS = {             # id -> (largura, altura) em mm; feitos para a margem por omissão (5 mm) numa A4: 75, 44, 24, 10 e 8 por folha
    "38x20": (38.0, 20.0),
    "48x25": (48.0, 25.0),
    "65x35": (65.0, 35.0),
    "90x50": (90.0, 50.0),
    "95x65": (95.0, 65.0),
    "pulseira": (256.0, 19.0),     # 10 por folha A4, deitada (ver `_desenho_pulseira`)
}
FORMATO_PULSEIRA = "pulseira"
# As medidas da pulseira (#516) são as da ID&C (fabricante), lidas em 2027-01-01:
#   https://www.idcband.com/en-us/tyvek-black-print/                                 -> pulseira de 19 mm × 256 mm
#   https://www.idcband.com/en-us/pub/media/PDF-USA/tyvek-black-print/3-4_Inch.pdf   -> o molde (desenho vetorial à escala 1:1)
# No molde, a contar da ponta da cola: a aba adesiva tem 38 mm, não se imprime até aos 58 mm, e dos 58 aos 158 mm (15 mm de altura) é a zona
# segura, a que se vê com a pulseira posta; dos 158 aos 226 mm imprime-se mas fica tapada ao fechar, e a ponta que sobra não se imprime.
# (O mesmo PDF escreve «19x220mm» no corpo, sem a aba; 220 + 38 dá os 256-258 mm do produto.)
PULSEIRA_VISIVEL_MM = (58.0, 158.0)
PULSEIRA_TAPADA_MM = (158.0, 226.0)
PULSEIRA_BORDA_MM = 2.0            # (19 - 15) / 2: em cima e em baixo
_PULSEIRA_NUMERO_MM = 34.0         # a coluna do número (a caixa de `lugares.caixa_do_numero` mede 92 pt: um prefixo de série encolhe até caber nela)
_PULSEIRA_BARRAS_MM = 32.0
_PULSEIRA_LUGAR_MM = 15.0          # o quadrado do logótipo ou do QR
FORMATO_LIVRE = "livre"
FORMATO_PADRAO = "65x35"
NUMERADA_MIN_MM = (20.0, 12.0)     # (largura, altura): mais pequeno, o número já não se lê
NUMERADA_MAX_MM = (200.0, 280.0)   # cabe numa A4 com 5 mm de margem
LIMITES_PT = ((NUMERADA_MIN_MM[0] * MM, NUMERADA_MAX_MM[0] * MM), (NUMERADA_MIN_MM[1] * MM, NUMERADA_MAX_MM[1] * MM))
ESTILOS_NUMERADAS = ("moldura", "faixa", "simples")
MAX_TITULO_NUMERADA, MAX_TEXTO_NUMERADA = 30, 40
COR_NUMERADA = "#1f6fb2"
FOLGA_PT = 2.0                     # a página do template à volta da etiqueta (a TrimBox marca a etiqueta)
_ALTURA_LINHA = 1.2                # cada linha de texto ocupa 1,2 × o tamanho da letra
_PESOS = {"titulo": 0.26, "numero": 0.52, "texto": 0.2}


@dataclass(frozen=True)
class Numerada:
    """A sugestão de template de uma etiqueta numerada: o tamanho (um dos `FORMATOS_NUMERADAS` ou «livre», com a largura e a altura em mm), o estilo
    (`ESTILOS_NUMERADAS`), um título em cima e uma linha pequena em baixo (ambos opcionais) e a cor de destaque; o número fica ao meio, o maior que couber."""
    formato: str = FORMATO_PADRAO
    largura_mm: float = 0.0
    altura_mm: float = 0.0
    estilo: str = "moldura"
    titulo: str = ""
    texto: str = ""
    cor: str = COR_NUMERADA
    barras: bool = False          # deixar por baixo do número o sítio do código de barras (`core/barras.py`)

    def tamanho_mm(self) -> tuple[float, float]:
        """(largura, altura) em mm: as do formato escolhido, ou as escritas quando é «livre»."""
        return FORMATOS_NUMERADAS[self.formato] if self.formato in FORMATOS_NUMERADAS else (self.largura_mm, self.altura_mm)


def _medida(v, nome: str, minimo: float, maximo: float) -> float:
    try:
        f = float(v)
    except (TypeError, ValueError):
        f = float("nan")
    if not minimo <= f <= maximo:                                   # NaN e infinitos também caem aqui
        raise ErroRifas("err_numeradas_tamanho", lmin=f"{NUMERADA_MIN_MM[0]:g}", amin=f"{NUMERADA_MIN_MM[1]:g}",
                        lmax=f"{NUMERADA_MAX_MM[0]:g}", amax=f"{NUMERADA_MAX_MM[1]:g}")
    return f


def validar_numerada(e: Numerada) -> None:
    """`ErroRifas` com o que não serve: formato, estilo ou cor desconhecidos e textos compridos (`err_editor_limite`), tamanho fora dos limites
    (`err_numeradas_tamanho`); as letras e os algarismos dos textos validam-se como no editor ao desenhar (`desenho_numerada`)."""
    if e.formato not in FORMATOS_NUMERADAS and e.formato != FORMATO_LIVRE:
        raise ErroRifas("err_editor_limite", campo="formato")
    if e.estilo not in ESTILOS_NUMERADAS:
        raise ErroRifas("err_editor_limite", campo="estilo")
    if not isinstance(e.cor, str) or not editor._COR.match(e.cor):
        raise ErroRifas("err_editor_limite", campo="cor")
    for texto, maximo, campo in ((e.titulo, MAX_TITULO_NUMERADA, "titulo"), (e.texto, MAX_TEXTO_NUMERADA, "texto")):
        if not isinstance(texto, str) or len(texto) > maximo or "\n" in texto or "\r" in texto:
            raise ErroRifas("err_editor_limite", campo=campo)
    if e.formato == FORMATO_PULSEIRA:                      # medidas fixas, mais compridas do que o tamanho livre permite
        return
    w, h = e.tamanho_mm()
    _medida(w, "largura", *(NUMERADA_MIN_MM[0], NUMERADA_MAX_MM[0]))
    _medida(h, "altura", *(NUMERADA_MIN_MM[1], NUMERADA_MAX_MM[1]))


def _luminancia_hex(cor: str) -> float:
    return precario._luminancia(editor._rgb(cor))


def _tamanho_que_cabe(texto: str, negrito: bool, desejado: float, largura: float) -> float:
    """O tamanho da letra (até `desejado` e `editor.TAMANHO_MAX`) com que `texto` cabe em `largura`; `err_numeradas_cabe` se nem com o mínimo cabe."""
    por_ponto = letras.largura(texto, negrito, 1.0) or 1.0
    tam = min(desejado, largura / por_ponto, editor.TAMANHO_MAX)
    if tam < editor.TAMANHO_MIN:
        raise ErroRifas("err_numeradas_cabe", texto=texto[:30])
    return tam


def desenho_numerada(e: Numerada) -> editor.Desenho:
    """O desenho (do editor) da etiqueta sugerida, já validado pelas regras do editor (letras que existem, nenhum «0» seguido de 2 algarismos
    nos textos, o número 0001 uma só vez). Coordenadas do editor: pt, y para baixo, textos ancorados na linha de base."""
    validar_numerada(e)
    if e.formato == FORMATO_PULSEIRA:
        return _desenho_pulseira(e)
    wm, hm = e.tamanho_mm()
    W, H = float(wm) * MM, float(hm) * MM
    folga = max(3.0, min(12.0, min(W, H) * 0.08))
    titulo, texto = " ".join(e.titulo.split()), " ".join(e.texto.split())
    elementos: list[dict] = []
    topo = folga
    cor_titulo = e.cor
    if e.estilo == "faixa":                                         # uma faixa da cor de destaque em cima, com o título lá dentro
        faixa = H * (0.28 if titulo else 0.12)
        elementos.append(dict(tipo="retangulo", x=0, y=0, w=W, h=faixa, cor=e.cor))
        if titulo:
            cor_faixa = "#1f1f1f" if _luminancia_hex(e.cor) >= 0.58 else "#ffffff"
            tam = _tamanho_que_cabe(titulo, True, faixa * 0.62, W - 2 * folga)
            elementos.append(dict(tipo="texto", x=W / 2, y=faixa / 2 + 0.36 * tam, texto=titulo, tamanho=tam, negrito=True, cor=cor_faixa, alinhamento="c"))
            titulo = ""                                             # já está desenhado: não entra na pilha do meio
        topo = faixa + folga * 0.6
    elif e.estilo == "moldura":                                     # um contorno arredondado da cor de destaque, a toda a volta
        esp = max(0.8, min(3.0, min(W, H) * 0.02))
        elementos.append(dict(tipo="retangulo", x=esp / 2 + 0.6, y=esp / 2 + 0.6, w=W - esp - 1.2, h=H - esp - 1.2, contorno=e.cor, espessura=esp,
                              raio=min(W, H) * 0.08))
        folga += esp                                                # os textos não encostam ao contorno
        topo = folga
    pilha = [(k, v) for k, v in (("titulo", titulo), ("numero", editor.NUMERO), ("texto", texto)) if v]
    disponivel = H - topo - folga
    altura_barras = 0.0
    if e.barras:                                                    # o código leva a sua altura antes de os textos repartirem o resto
        altura_barras = max(codigo_de_barras.ALTURA_MIN + 1.0, min(codigo_de_barras.ALTURA_MAX, disponivel * 0.3))
        if not codigo_de_barras.cabe(W - 2 * folga, altura_barras, codigo_de_barras.n_modulos(editor.NUMERO)) or altura_barras > disponivel / 2:
            raise ErroRifas("err_barras_nao_cabe")
        disponivel -= altura_barras + 1.0
    soma = sum(_PESOS[k] for k, _ in pilha)
    largura_util = W - 2 * folga
    tamanhos = []
    for k, v in pilha:
        desejado = _PESOS[k] / soma * disponivel / _ALTURA_LINHA
        if k == "numero":                                           # o número deixa folga dos lados para mais algarismos (00001)
            tamanhos.append(_tamanho_que_cabe(v, True, desejado, largura_util * 0.8))
        else:
            tamanhos.append(_tamanho_que_cabe(v, k == "titulo", desejado, largura_util))
    total = sum(t * _ALTURA_LINHA for t in tamanhos)
    y = topo + (disponivel - total) / 2
    zona_barras = None
    cores = {"titulo": cor_titulo, "numero": "#111111", "texto": "#444444"}
    for (k, v), tam in zip(pilha, tamanhos):
        linha = tam * _ALTURA_LINHA
        base = y + linha / 2 + 0.36 * tam                           # o meio da linha fica no meio das maiúsculas e dos algarismos
        if k == "numero":
            elementos.append(dict(tipo="numero", x=W / 2, y=base, tamanho=tam, cor=cores[k], alinhamento="c"))
        else:
            elementos.append(dict(tipo="texto", x=W / 2, y=base, texto=v, tamanho=tam, negrito=k == "titulo", cor=cores[k], alinhamento="c"))
        y += linha
        if k == "numero" and altura_barras:
            zona_barras = (folga, y + 0.5, W - folga, y + 0.5 + altura_barras)
            y += altura_barras + 1.0
    d = editor.de_dict(dict(largura=W, altura=H, fundo="#ffffff", elementos=elementos), LIMITES_PT)
    return replace(d, barras=zona_barras)


def _desenho_pulseira(e: Numerada) -> editor.Desenho:
    """A pulseira de papel: nada se escreve na ponta da cola (à esquerda) e tudo o que se lê fica na zona que se vê com a pulseira posta, em
    três colunas: título e linha de baixo, número e (se pedido) código de barras. O logótipo e o QR vão para a primeira coluna quando não há
    textos e, senão, para a parte que se tapa ao fechar (`lugares`): nunca para a ponta da cola."""
    W, H = (v * MM for v in FORMATOS_NUMERADAS[FORMATO_PULSEIRA])
    x0, x1 = (v * MM for v in PULSEIRA_VISIVEL_MM)
    y0, y1 = PULSEIRA_BORDA_MM * MM, H - PULSEIRA_BORDA_MM * MM
    titulo, texto = " ".join(e.titulo.split()), " ".join(e.texto.split())
    elementos: list[dict] = []
    if e.estilo == "moldura":
        elementos.append(dict(tipo="retangulo", x=x0 + 0.5, y=y0 + 0.5, w=x1 - x0 - 1.0, h=y1 - y0 - 1.0, contorno=e.cor, espessura=1.0, raio=2 * MM))
        x0, x1, y0, y1 = x0 + 1.5 * MM, x1 - 1.5 * MM, y0 + 1.0 * MM, y1 - 1.0 * MM
    alt = y1 - y0
    com_textos = bool(titulo or texto)
    coluna_n = _PULSEIRA_NUMERO_MM * MM
    coluna_b = _PULSEIRA_BARRAS_MM * MM if e.barras else 0.0
    if e.barras:
        centro_n = x1 - coluna_b - 1 * MM - coluna_n / 2
    else:
        centro_n = x1 - coluna_n / 2 if com_textos else (x0 + x1) / 2
    fim_esq = centro_n - coluna_n / 2 - 1 * MM                     # onde acaba a primeira coluna
    ini_esq, cor_titulo, cor_texto = x0, e.cor, "#444444"
    if e.estilo == "faixa":                                        # um bloco da cor de destaque: à volta dos textos, ou só um traço grosso sem eles
        elementos.append(dict(tipo="retangulo", x=x0, y=y0, w=fim_esq - x0 if com_textos else 4 * MM, h=alt, cor=e.cor))
        cor_titulo = cor_texto = "#1f1f1f" if _luminancia_hex(e.cor) >= 0.58 else "#ffffff"
        ini_esq = x0 + (1.5 if com_textos else 5) * MM
    linhas = [(v, negrito, peso, cor) for v, negrito, peso, cor in ((titulo, True, 0.55, cor_titulo), (texto, False, 0.4, cor_texto)) if v]
    if linhas:
        largura = fim_esq - ini_esq - (1.5 * MM if e.estilo == "faixa" else 0.0)
        tamanhos = [_tamanho_que_cabe(v, negrito, alt * peso / _ALTURA_LINHA, largura) for v, negrito, peso, _ in linhas]
        y = y0 + (alt - sum(t * _ALTURA_LINHA for t in tamanhos)) / 2
        for (v, negrito, _, cor), tam in zip(linhas, tamanhos, strict=True):
            elementos.append(dict(tipo="texto", x=ini_esq, y=y + tam * (_ALTURA_LINHA / 2 + 0.36), texto=v, tamanho=tam, negrito=negrito, cor=cor, alinhamento="e"))
            y += tam * _ALTURA_LINHA
    tam = _tamanho_que_cabe(editor.NUMERO, True, alt / _ALTURA_LINHA * 1.1, coluna_n * 0.9)
    elementos.append(dict(tipo="numero", x=centro_n, y=(y0 + y1) / 2 + 0.36 * tam, tamanho=tam, cor="#111111", alinhamento="c"))
    d = editor.de_dict(dict(largura=W, altura=H, fundo="#ffffff", elementos=elementos), ((LIMITES_PT[0][0], W), LIMITES_PT[1]))
    zona_barras = None
    if e.barras:
        alt_b = min(codigo_de_barras.ALTURA_MAX, alt)
        meio = (y0 + y1) / 2
        zona_barras = (x1 - coluna_b, meio - alt_b / 2, x1, meio + alt_b / 2)
    lado = _PULSEIRA_LUGAR_MM * MM
    xs = ([] if com_textos else [ini_esq]) + [(PULSEIRA_TAPADA_MM[0] + d_mm) * MM for d_mm in (2, 19)]
    zonas = tuple((quem, (x, (H - lado) / 2, x + lado, (H + lado) / 2)) for quem in ("logo", "qr") for x in xs)
    return replace(d, barras=zona_barras, zonas=zonas)


def desenho_proprio(d: dict) -> editor.Desenho:
    """O template próprio: um desenho do editor (`core/editor.py`, as mesmas regras e mensagens) com os limites de tamanho das etiquetas em vez dos das rifas."""
    return editor.de_dict(d, LIMITES_PT)


def cabem_barras(e: Numerada) -> bool:
    """Há sítio para o código de barras nesta etiqueta, com estes textos? (a opção só se oferece se houver)"""
    try:
        desenho_numerada(replace(e, barras=True))
    except ErroRifas:
        return False
    return True


def criar_template_numerada(desenho: editor.Desenho, amostra: bool = False) -> bytes:
    """O PDF do template: a etiqueta com o número 0001, marcada pela TrimBox numa página com `FOLGA_PT` a mais à volta, para o motor das rifas
    a arrumar com o tamanho escolhido (e não só com o da tinta: num estilo «simples» a tinta não chega aos cantos) e encher a folha."""
    return editor.criar_template(desenho, FOLGA_PT, amostra)


def criar_algarismos_numerada() -> bytes:
    """Os algarismos 0-9 na letra do número (a Vera negrito, a mesma da galeria e do editor)."""
    return galeria.criar_algarismos()


def por_folha(largura_pt: float, altura_pt: float, papel: str = "A4", margem_mm: float = MARGEM_MM) -> int:
    """Quantas etiquetas deste tamanho cabem numa folha `papel` com esta margem: a conta do próprio motor (`disposicao_da_folha`, com a folha
    ao alto ou deitada e etiquetas rodadas quando ganham lugares), sem ler nenhum PDF. 0 se nem uma cabe."""
    if papel not in PAPEIS:
        raise ErroRifas("err_editor_limite", campo="papel")
    info = InfoTemplate(caminho=Path("etiqueta.pdf"), slots=[], n_campos=1, fontes=[], largura=largura_pt, altura=altura_pt, n_paginas=1, primeiro=editor.NUMERO,
                        ultimo=editor.NUMERO, celula=Ret(0.0, 0.0, largura_pt, altura_pt))
    try:
        return disposicao_da_folha(info, papel, margem_mm).maximo
    except ErroRifas:
        return 0


def numeradas_de_dict(d: dict) -> tuple[str, editor.Desenho]:
    """(código, desenho) de um pedido (a API): `{"desenho": {…}}` é um template próprio desenhado no editor (código «proprio»); senão os campos de
    `Numerada` (código = o formato). O código é só para as métricas (nunca textos). `ErroRifas` se algo não presta."""
    if not isinstance(d, dict):
        raise ErroRifas("err_editor_limite", campo="etiqueta")
    if d.get("desenho") is not None:
        return "proprio", desenho_proprio(d["desenho"])
    e = _numerada_de_dict(d)
    return (e.formato if e.formato in FORMATOS_NUMERADAS else FORMATO_LIVRE), desenho_numerada(e)


def previa_numerada(d: dict) -> tuple[editor.Desenho, bool]:
    """(desenho, há sítio para o código de barras?) para a pré-visualização: sem sítio, desenha-se sem ele em vez de dar erro (a opção é que não se oferece)."""
    if not isinstance(d, dict) or d.get("desenho") is not None:
        return numeradas_de_dict(d)[1], False
    e = _numerada_de_dict(d)
    cabem = cabem_barras(e)
    return desenho_numerada(e if cabem else replace(e, barras=False)), cabem


def _numerada_de_dict(d: dict) -> Numerada:
    campos = {}
    for k in ("formato", "estilo", "titulo", "texto", "cor"):
        if k in d:
            if not isinstance(d[k], str):
                raise ErroRifas("err_editor_limite", campo=k)
            campos[k] = d[k]
    for k in ("largura_mm", "altura_mm"):
        if k in d:
            if isinstance(d[k], bool) or not isinstance(d[k], (int, float)):
                raise ErroRifas("err_editor_limite", campo=k)
            campos[k] = float(d[k])
    if "barras" in d:
        if not isinstance(d["barras"], bool):
            raise ErroRifas("err_editor_limite", campo="barras")
        campos["barras"] = d["barras"]
    return Numerada(**campos)


def ler_mm(texto: str) -> float:
    """Uma medida escrita à mão («50», «30,5»); o que não é número vira 0 (o aviso dos limites, `err_numeradas_tamanho`, diz o resto)."""
    try:
        return float(str(texto).strip().replace(",", "."))
    except ValueError:
        return 0.0


def numerada_de_campos(formato: str, largura: str, altura: str, estilo: str, titulo: str, texto: str, cor: str, barras: bool = False) -> Numerada:
    """A etiqueta dos campos de texto da app Windows (os mesmos do site): só com o formato «livre» contam a largura e a altura."""
    livre = formato == FORMATO_LIVRE
    return Numerada(formato, ler_mm(largura) if livre else 0.0, ler_mm(altura) if livre else 0.0, estilo, titulo, texto, (cor or "").lower(), barras)
