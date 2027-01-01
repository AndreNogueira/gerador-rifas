"""O cartaz da festa (bloco B10 do plano 4.0, `docs/PLANO_PROXIMA_VERSAO.md`, `docs/PLANO_CARTAZ.md`): o anúncio de uma só página que se cola à porta, no
placard da junta de freguesia ou da escola — título, data/hora, local, um programa estruturado (hora + atividade) e/ou linhas livres, e um QR opcional
para qualquer ligação `https://` (o preçário partilhado, o Instagram, o grupo de WhatsApp).

**Composição própria** (decisão do dono, 2026-12-18): ao contrário do preçário e do calendário de atividades, que reaproveitam a «ficha emoldurada» da
galeria (`precario._cabecalho`/`_moldura`), o cartaz NÃO é um cartão à margem: o fundo é cheio (a cor principal do tema até ao bordo do papel), com uma
faixa larga e clara no topo (o título, um ícone grande do tema e o logótipo, se for no cabeçalho) e um painel claro ao centro com os detalhes. As cores
e os enfeites de cada tema são os dos 24 desenhos da galeria e do ícone (`galeria._enfeite`/`precario._icone`, reaproveitados como dados, não a disposição
da rifa): o que muda aqui é só a disposição da página, pensada de raiz para um cartaz.

Tal como o preçário e a galeria, **nada se guarda**: os textos só entram no PDF desenhado nessa chamada; o logótipo nunca vai para a ligação partilhada
nem para ficheiro nenhum. Formatos A4, A3 e A2, sempre verticais (um cartaz de porta é sempre de pé). O QR é genérico (`core.qr.modulos`, sem a
assinatura HMAC da verificação de bilhetes): não prova nada sobre o destino, só codifica a URL escrita.

**Imagem de fundo própria** (decisão do dono, 2026-12-18): em vez da cor cheia do tema, o `fundo` (uma foto própria, reduzida por `precario.fundo_de_bytes`,
nunca guardada) cobre a página toda (recortada ao centro, sem deformar: `_desenhar_fundo`). Como uma fotografia não garante contraste nenhum, o painel
central passa a ser um cartão opaco na cor do papel do tema (não mais texto direto sobre o fundo): o resto da disposição — faixa do topo, ícone, QR,
logótipo — não muda."""
from __future__ import annotations

import io
import json
from dataclasses import dataclass, replace
from urllib.parse import urlsplit

from . import agenda, galeria, letras, marca, precario, qr as mod_qr
from .motor import ErroRifas, png_de_pagina

DESENHOS = galeria.DESENHOS
POR_ID = galeria.POR_ID
LOGO_LUGARES = ("cabecalho", "rodape")
# A2 = a altura do A3 (1190.55) de largura e o dobro da largura do A3 (841.89 × 2) de altura: a mesma progressão ISO 216 do preçário.
FORMATOS = {"A4": precario.FORMATOS["A4"], "A3": precario.FORMATOS["A3"], "A2": (precario.FORMATOS["A3"][1], precario.FORMATOS["A3"][0] * 2)}
MAX_TITULO, MAX_SUBTITULO, MAX_DATA_HORA, MAX_LOCAL = 60, 80, 80, 80
MAX_LINHA, MAX_LINHAS = 60, 4
MAX_HORA, MAX_ATIVIDADE, MAX_PROGRAMA = 12, 60, 8
MAX_LEGENDA_LINK, MAX_LINK = 40, 300
MAX_DATA, MAX_HORA_AGENDA = 10, 5                             # «AAAA-MM-DD» e «HH:MM» (#517)
# #517: as imagens para o telemóvel (píxeis): a mesma composição numa página quadrada ou em 9:16. O PDF tem metade, a 144 ppp dá os píxeis certos.
IMAGENS = {"quadrada": (1080, 1080), "vertical": (1080, 1920)}
DPI_IMAGEM = 144
ESCALA_MAX, ESCALA_MIN, PASSO_ESCALA = 1.2, 0.6, 0.05
TITULO_MAX, TITULO_MIN = 44.0, 16.0                          # a letra do título (pt, no A4)
TITULO_UMA_LINHA, TITULO_DUAS_LINHAS = 30.0, 36.0            # abaixo do 1.º tenta-se em duas linhas; o 2.º é o máximo que duas linhas ocupam na faixa do topo
EXEMPLO = ("Festa de Verão", "Associação Imaginária", "Sábado, 12 de julho · a partir das 19h", "Largo da Igreja")


@dataclass(frozen=True)
class ItemPrograma:
    """Uma linha do programa estruturado: a hora (texto livre curto, «20h», «a partir das 21h») e a atividade («Jantar», «Sorteio da rifa»)."""
    hora: str = ""
    atividade: str = ""


@dataclass(frozen=True)
class Cartaz:
    titulo: str = ""                   # obrigatório
    subtitulo: str = ""
    data_hora: str = ""
    local: str = ""
    programa: tuple = ()               # até MAX_PROGRAMA `ItemPrograma`, todos com atividade
    linhas: tuple = ()                 # até MAX_LINHAS linhas livres («Entrada livre», «Haverá tômbola»)
    desenho: str = "quermesse"         # um id de `core.galeria.POR_ID`
    formato: str = "A4"                # A4 | A3 | A2, sempre vertical
    cores: tuple = ("", "", "")        # `#RRGGBB` que mudam a cor principal, de destaque e do papel; vazio = a do desenho
    logo: bytes = b""                  # o logótipo (PNG ou JPG já reduzidos por `precario.logo_de_bytes`); nunca se guarda
    logo_lugar: str = "cabecalho"      # um de `LOGO_LUGARES`
    fundo: bytes = b""                 # a imagem de fundo própria (PNG ou JPG já reduzidos por `precario.fundo_de_bytes`); nunca se guarda, como o logótipo
    link: str = ""                     # uma URL `https://` para o QR; vazio = sem QR
    link_legenda: str = ""
    data: str = ""                     # #517, só para a agenda (não se desenha; no cartaz vai o texto `data_hora`): «AAAA-MM-DD»
    hora_inicio: str = ""              # «HH:MM»; vazio = o dia inteiro
    hora_fim: str = ""                 # «HH:MM»; vazio = 3 horas

    def ou_exemplo(self) -> "Cartaz":
        """Sem nada escrito (nem no programa nem nas linhas livres), os textos de exemplo (a mesma festa inventada dos outros módulos), com o formato, as cores, as
        imagens e a ligação que se escolheram."""
        if any(x.strip() for x in (self.titulo, self.subtitulo, self.data_hora, self.local)) or self.programa or self.linhas:
            return self
        titulo, subtitulo, data_hora, local = EXEMPLO
        return replace(self, titulo=titulo, subtitulo=subtitulo, data_hora=data_hora, local=local, desenho=self.desenho or "quermesse")


# ------------------------------------------------------------------ validação
def _texto_ok(texto: str, maximo: int) -> None:
    if len(texto) > maximo:
        raise ErroRifas("err_cartaz_texto", car=texto[:14] + "…")
    falta = letras.em_falta(texto)
    if falta:
        raise ErroRifas("err_cartaz_texto", car=falta)


def validar_link(link: str) -> None:
    """`ErroRifas('err_cartaz_link')` se `link` (já sem espaços à volta) não é uma URL `https://` bem formada."""
    if not 1 <= len(link) <= MAX_LINK or any(c.isspace() or c == "\x00" for c in link):
        raise ErroRifas("err_cartaz_link")
    try:
        partes = urlsplit(link)
    except ValueError:                                                                    # «https://[a.b»: um endereço IPv6 por fechar
        raise ErroRifas("err_cartaz_link") from None
    if partes.scheme != "https" or not partes.netloc or "." not in partes.netloc:
        raise ErroRifas("err_cartaz_link")


def validar(c: Cartaz) -> None:
    """Levanta `ErroRifas` (`err_cartaz_titulo`, `err_cartaz_texto`, `err_cartaz_linhas`, `err_cartaz_programa`, `err_cartaz_link`, `err_cor`,
    `err_logotipo`) com o que não serve."""
    if c.desenho not in POR_ID or c.formato not in FORMATOS or c.logo_lugar not in LOGO_LUGARES:
        raise ErroRifas("err_cartaz_texto", car="?")
    if len(c.cores) != 3 or not all(isinstance(x, str) for x in c.cores):
        raise ErroRifas("err_cartaz_texto", car="?")
    for x in c.cores:
        marca.cor_de_hex(x)                                                               # `err_cor` se não é #RRGGBB
    letras.registar()
    if not c.titulo.strip():
        raise ErroRifas("err_cartaz_titulo")
    _texto_ok(c.titulo, MAX_TITULO)
    for texto, maximo in ((c.subtitulo, MAX_SUBTITULO), (c.data_hora, MAX_DATA_HORA), (c.local, MAX_LOCAL)):
        _texto_ok(texto, maximo)
    if (not isinstance(c.linhas, tuple) or len(c.linhas) > MAX_LINHAS
            or any(not isinstance(x, str) or not x.strip() for x in c.linhas)):
        raise ErroRifas("err_cartaz_linhas", max=MAX_LINHAS)
    for linha in c.linhas:
        _texto_ok(linha, MAX_LINHA)
    if (not isinstance(c.programa, tuple) or len(c.programa) > MAX_PROGRAMA
            or any(not isinstance(x, ItemPrograma) or not x.atividade.strip() for x in c.programa)):
        raise ErroRifas("err_cartaz_programa", max=MAX_PROGRAMA)
    for item in c.programa:
        _texto_ok(item.hora, MAX_HORA)
        _texto_ok(item.atividade, MAX_ATIVIDADE)
    if c.link.strip():
        validar_link(c.link.strip())
        _texto_ok(c.link_legenda, MAX_LEGENDA_LINK)


# ------------------------------------------------------------------ cores e medidas (como o preçário, dados diferentes: aqui não há «quadro negro»)
def _desenho(c: Cartaz):
    d = POR_ID[c.desenho]
    principal, destaque, papel = (marca.cor_de_hex(x) for x in c.cores)
    return replace(d, principal=principal or d.principal, destaque=destaque or d.destaque, papel=papel or d.papel)


def _cor_sobre(rgb_fundo):
    """Preto ou branco puro, o que tiver mais contraste: o maior dos dois nunca fica abaixo de uns 4,58:1 contra nenhum fundo (preto e branco são os
    dois extremos possíveis de luminância, por isso um deles está sempre a pelo menos metade do caminho até ao outro lado do fundo)."""
    branco, preto = (1.0, 1.0, 1.0), (0.0, 0.0, 0.0)
    return branco if precario._contraste(branco, rgb_fundo) >= precario._contraste(preto, rgb_fundo) else preto


def _cor_suave_sobre(rgb_fundo):
    """Um cinza (claro ou escuro, conforme o fundo) com pelo menos 4,5:1 de contraste (WCAG AA): para texto secundário sobre
    `rgb_fundo`. Um cartaz lê-se ao longe: o nome da associação e as linhas livres não se podem perder no fundo."""
    alvo, cor, k = _cor_sobre(rgb_fundo), (0.5, 0.5, 0.5), 0.0
    while precario._contraste(cor, rgb_fundo) < 4.5 and k < 1.0:
        k += 0.1
        cor = precario._misturar((0.5, 0.5, 0.5), alvo, k)
    return cor


def _legivel_sobre(base, rgb_fundo):
    """A cor `base` tal e qual se já tem 3:1 de contraste sobre `rgb_fundo` (o mínimo para texto grande); senão, uma aproximação dela ao preto ou ao
    branco (`_cor_sobre`), o que contrastar mais: chega sempre lá, mesmo com `base` igual ao fundo."""
    alvo, cor, k = _cor_sobre(rgb_fundo), base, 0.0
    while precario._contraste(cor, rgb_fundo) < 3.0 and k < 1.0:
        k += 0.1
        cor = precario._misturar(base, alvo, k)
    return cor


def _cor_realce_sobre(d, rgb_fundo):
    """A cor de destaque do tema (ou uma aproximação dela à cor do texto) com pelo menos 3:1 de contraste sobre `rgb_fundo`."""
    return _legivel_sobre(d.destaque, rgb_fundo)


def _cor_do_titulo(d):
    """A cor principal sobre a faixa clara do topo (a cor do papel): com cores próprias parecidas, ou iguais, o título desaparecia (#426)."""
    return _legivel_sobre(d.principal, d.papel)


def _dividir_duas_linhas(texto: str) -> tuple[str, str]:
    """O texto partido em duas metades o mais parecidas possível, a uma fronteira de palavra."""
    palavras = texto.split()
    if len(palavras) < 2:
        return texto, ""
    melhor, menor_dif, acumulado = 1, abs(len(palavras[0]) - (len(texto) - len(palavras[0]))), len(palavras[0])
    for i in range(1, len(palavras)):
        resto = sum(len(p) for p in palavras[i:]) + (len(palavras) - i - 1)
        dif = abs(acumulado - resto)
        if dif < menor_dif:
            menor_dif, melhor = dif, i
        acumulado += len(palavras[i]) + 1
    return " ".join(palavras[:melhor]), " ".join(palavras[melhor:])


def _titulo_grande(texto: str, negrito: bool, tamanho_max: float, largura_max: float, minimo: float) -> list[tuple[str, float]]:
    """O título em 1 ou 2 linhas, com a maior letra que cabe: numa linha só enquanto ficar com letra de título (`TITULO_UMA_LINHA`); abaixo disso compara
    com as duas linhas (as duas com o mesmo tamanho, até `TITULO_DUAS_LINHAS`, o que a faixa do topo aguenta) e fica com a letra maior."""
    t1, tam1 = precario._ajustado(texto, negrito, tamanho_max, largura_max, minimo)
    cortado = t1 != texto
    if tam1 >= TITULO_UMA_LINHA and not cortado:
        return [(t1, tam1)]
    a, b = _dividir_duas_linhas(texto.strip())
    if not b:
        return [(t1, tam1)]
    maximo = min(tamanho_max, TITULO_DUAS_LINHAS)
    tam2 = min(precario._ajustado(x, negrito, maximo, largura_max, minimo)[1] for x in (a, b))
    if tam2 <= tam1 and not cortado:
        return [(t1, tam1)]
    return [(precario._ajustado(x, negrito, tam2, largura_max, minimo)[0], tam2) for x in (a, b)]


# ------------------------------------------------------------------ o QR (genérico: só `core.qr.modulos`, sem HMAC)
def _desenhar_qr(cv, matriz: list, x: float, y: float, lado: float, silencio: int = 2) -> None:
    """O QR em vetor dentro de um quadrado branco (a zona de silêncio), como `core.qr.ops_pdf` mas com o `canvas` do reportlab."""
    n = len(matriz)
    m = lado / (n + 2 * silencio)
    cv.setFillColorRGB(1, 1, 1)
    cv.rect(x, y, lado, lado, stroke=0, fill=1)
    cv.setFillColorRGB(0.05, 0.05, 0.05)
    for r, linha in enumerate(matriz):
        yy = y + lado - (silencio + r + 1) * m
        col = 0
        while col < n:
            if linha[col]:
                fim = col
                while fim + 1 < n and linha[fim + 1]:
                    fim += 1
                cv.rect(x + (silencio + col) * m, yy, (fim - col + 1) * m, m, stroke=0, fill=1)
                col = fim + 1
            else:
                col += 1


# ------------------------------------------------------------------ a disposição (própria do cartaz: fundo cheio + faixa larga + painel central)
@dataclass
class _Bloco:
    altura: float
    desenhar: object      # callable(cv, x, y_topo, largura) -> None


def _bloco_texto(texto: str, negrito: bool, tamanho: float, cor, alinhamento: str = "esquerda") -> _Bloco:
    def desenhar(cv, x, y_topo, largura):
        t, tam = precario._ajustado(texto, negrito, tamanho, largura, max(tamanho * 0.5, 6.0))
        cv.setFillColorRGB(*cor)
        cv.setFont(letras.fonte(t, negrito), tam)
        baixo = y_topo - tam * 0.95
        if alinhamento == "centro":
            cv.drawCentredString(x + largura / 2, baixo, t)
        elif alinhamento == "direita":
            cv.drawRightString(x + largura, baixo, t)
        else:
            cv.drawString(x, baixo, t)
    return _Bloco(tamanho * 1.35, desenhar)


def _bloco_programa(item: ItemPrograma, tamanho: float, cor_hora, cor_texto) -> _Bloco:
    def desenhar(cv, x, y_topo, largura):
        baixo = y_topo - tamanho * 0.95
        larg_hora = 0.0
        if item.hora.strip():
            hora, tam_h = precario._ajustado(item.hora.strip(), True, tamanho, largura * 0.32, tamanho * 0.5)
            cv.setFillColorRGB(*cor_hora)
            cv.setFont(letras.fonte(hora, True), tam_h)
            cv.drawString(x, baixo, hora)
            larg_hora = letras.largura(hora, True, tam_h) + tamanho * 0.6
        ativ, tam_a = precario._ajustado(item.atividade.strip(), False, tamanho, largura - larg_hora, tamanho * 0.5)
        cv.setFillColorRGB(*cor_texto)
        cv.setFont(letras.fonte(ativ), tam_a)
        cv.drawString(x + larg_hora, baixo, ativ)
    return _Bloco(tamanho * 1.5, desenhar)


def _bloco_linha_livre(texto: str, tamanho: float, cor) -> _Bloco:
    def desenhar(cv, x, y_topo, largura):
        t, tam = precario._ajustado(f"• {texto.strip()}", False, tamanho, largura, tamanho * 0.5)
        cv.setFillColorRGB(*cor)
        cv.setFont(letras.fonte(t), tam)
        cv.drawString(x, y_topo - tam * 0.95, t)
    return _Bloco(tamanho * 1.4, desenhar)


def _blocos_do_painel(c: Cartaz, d, s: float, fundo_cor=None) -> list[_Bloco]:
    """Os blocos de texto do painel central. Sem imagem de fundo, o painel desenha-se diretamente sobre o fundo cheio (`d.principal`) e as cores de
    contraste calculam-se contra ele; com imagem de fundo (`fundo_cor`, o `d.papel` do cartão opaco que `criar_pdf` desenha por baixo), calculam-se
    contra essa cor."""
    fundo_cor = d.principal if fundo_cor is None else fundo_cor
    texto = _cor_sobre(fundo_cor)
    realce = _cor_realce_sobre(d, fundo_cor)
    suave = _cor_suave_sobre(fundo_cor)
    blocos = []
    if c.subtitulo.strip():
        blocos.append(_bloco_texto(c.subtitulo.strip(), False, 15 * s, suave, "centro"))
    if c.data_hora.strip():
        blocos.append(_bloco_texto(c.data_hora.strip(), True, 19 * s, realce, "centro"))
    if c.local.strip():
        blocos.append(_bloco_texto(c.local.strip(), False, 15 * s, texto, "centro"))
    for item in c.programa:
        blocos.append(_bloco_programa(item, 13 * s, realce, texto))
    for linha in c.linhas:
        blocos.append(_bloco_linha_livre(linha, 12.5 * s, suave))
    return blocos


def _altura_blocos(blocos: list[_Bloco], espaco: float) -> float:
    return sum(b.altura for b in blocos) + espaco * max(0, len(blocos) - 1)


def _desenhar_fundo(cv, dados: bytes, larg: float, alt: float) -> None:
    """A imagem de fundo (já reduzida por `precario.fundo_de_bytes`) a cobrir a página toda, recortada ao centro sem deformar (como
    `object-fit: cover`, nunca `contain`: nunca deixa tira em branco a aparecer)."""
    cv.saveState()
    precario._recorte(cv, 0, 0, larg, alt)
    img = precario._foto(dados)
    iw, ih = img.getSize()
    escala = max(larg / iw, alt / ih)
    w, h = iw * escala, ih * escala
    cv.drawImage(img, (larg - w) / 2, (alt - h) / 2, w, h, mask="auto")
    cv.restoreState()


def criar_pdf(c: Cartaz, imagem: str = "") -> bytes:
    """O PDF do cartaz (1 página). Com `imagem` (um de `IMAGENS`), a página tem a forma da imagem para o telemóvel em vez da do papel. Sem nada escrito, a festa de exemplo (`ou_exemplo`). Levanta `ErroRifas` se algo não serve (ver `validar`).
    A disposição faz-se sempre nas medidas do A4; no A3 e no A2 amplia-se a página inteira, por isso a composição é a mesma em todos os formatos."""
    c = c.ou_exemplo()
    validar(c)
    from reportlab.pdfgen import canvas
    d = _desenho(c)
    if imagem and imagem not in IMAGENS:
        raise ErroRifas("err_cartaz_texto", car="?")
    larg_papel, alt_papel = (x * 72 / DPI_IMAGEM for x in IMAGENS[imagem]) if imagem else FORMATOS[c.formato]
    ampliacao = larg_papel / precario.FORMATOS["A4"][0]
    larg, alt = larg_papel / ampliacao, alt_papel / ampliacao
    saida = io.BytesIO()
    cv = canvas.Canvas(saida, pagesize=(larg_papel, alt_papel), pageCompression=1, invariant=1)
    cv.setTitle(c.titulo.strip() or "Cartaz")
    if ampliacao != 1:
        cv.scale(ampliacao, ampliacao)

    # fundo cheio (sangria, sem margem branca à volta: é o que distingue o cartaz do preçário/calendário): a cor do tema, ou a imagem própria
    if c.fundo:
        _desenhar_fundo(cv, c.fundo, larg, alt)
    else:
        cv.setFillColorRGB(*d.principal)
        cv.rect(0, 0, larg, alt, stroke=0, fill=1)

    pad = 30
    banda = min(max(alt * 0.22, 150), 260)
    faixa_base = 18

    # a faixa larga e clara do topo: fundo, ícone grande do tema, título (1-2 linhas), logótipo (se no cabeçalho)
    cv.setFillColorRGB(*d.papel)
    cv.rect(0, alt - banda, larg, banda, stroke=0, fill=1)
    precario._faixa(cv, d, 0, larg, alt - banda, topo=False)
    icone_y = alt - banda * 0.24
    precario._icone(cv, d, larg / 2, icone_y, min(banda, larg) / 2.8 / 34)
    largura_titulo = larg - 2 * pad
    linhas_titulo = _titulo_grande(c.titulo.strip(), True, TITULO_MAX, largura_titulo, TITULO_MIN)
    y_titulo = alt - banda * 0.70 + (len(linhas_titulo) - 1) * linhas_titulo[0][1] * 0.56      # duas linhas ficam centradas no sítio de uma
    cv.setFillColorRGB(*_cor_do_titulo(d))
    for texto, tam in linhas_titulo:
        cv.setFont(letras.fonte(texto, True), tam)
        cv.drawCentredString(larg / 2, y_titulo - tam * 0.32, texto)
        y_titulo -= tam * 1.12
    if c.logo and c.logo_lugar == "cabecalho":
        lado_logo = min(56, banda * 0.3)
        cv.drawImage(precario._foto(c.logo), pad, alt - pad - lado_logo, lado_logo, lado_logo, preserveAspectRatio=True, anchor="c", mask="auto")

    # a faixa fina do bordo de baixo (sangria, como o preçário)
    precario._faixa(cv, d, 0, larg, faixa_base - 3, topo=False)

    link = c.link.strip()
    tem_qr = bool(link)
    zona_baixo = 104 if tem_qr else 24
    topo_painel = alt - banda - 16
    base_painel = faixa_base + zona_baixo
    altura_painel_disp = topo_painel - base_painel
    largura_painel = larg - 2 * pad

    # com imagem de fundo, um cartão opaco (a cor do papel do tema) atrás do painel E da zona do QR/logótipo: uma fotografia não garante
    # contraste nenhum para o texto, por isso desce até à faixa fina do bordo (nunca a cobre: para aqui mesmo acima dela)
    fundo_painel = d.papel if c.fundo else d.principal
    if c.fundo and topo_painel > faixa_base:
        cv.setFillColorRGB(*d.papel)
        cv.roundRect(pad, faixa_base, largura_painel, topo_painel - faixa_base, 12, stroke=0, fill=1)

    s = ESCALA_MAX
    blocos, espaco = _blocos_do_painel(c, d, s, fundo_painel), 8
    while s > ESCALA_MIN + 1e-9 and _altura_blocos(blocos, espaco * s / ESCALA_MAX) > altura_painel_disp:
        s = round(s - PASSO_ESCALA, 4)
        blocos = _blocos_do_painel(c, d, s, fundo_painel)
    espaco_real = espaco * max(s, ESCALA_MIN) / ESCALA_MAX
    altura_conteudo = _altura_blocos(blocos, espaco_real)
    if blocos:
        y = topo_painel - max(0.0, (altura_painel_disp - altura_conteudo) / 2)
        for b in blocos:
            b.desenhar(cv, pad, y, largura_painel)
            y -= b.altura + espaco_real

    # o QR (se houver ligação) e o logótipo no rodapé
    if tem_qr:
        lado_qr = min(76, zona_baixo - 10)
        qr_x, qr_y = larg - pad - lado_qr, faixa_base + (zona_baixo - lado_qr) / 2
        _desenhar_qr(cv, mod_qr.modulos(link), qr_x, qr_y, lado_qr)
        if c.link_legenda.strip():
            legenda, tam_l = precario._ajustado(c.link_legenda.strip(), False, 11, larg - 2 * pad - lado_qr - 14, 7)
            cv.setFillColorRGB(*_cor_sobre(fundo_painel))
            cv.setFont(letras.fonte(legenda), tam_l)
            cv.drawRightString(qr_x - 14, qr_y + lado_qr / 2 - tam_l * 0.35, legenda)
    if c.logo and c.logo_lugar == "rodape":
        lado_logo = min(50, zona_baixo - 10)
        x_logo = pad if tem_qr else (larg - lado_logo) / 2
        cv.drawImage(precario._foto(c.logo), x_logo, faixa_base + (zona_baixo - lado_logo) / 2, lado_logo, lado_logo,
                     preserveAspectRatio=True, anchor="c", mask="auto")

    cv.showPage()
    cv.save()
    return saida.getvalue()


def criar_imagem(c: Cartaz, forma: str) -> bytes:
    """O PNG de `IMAGENS[forma]` píxeis com o desenho do cartaz, para enviar pelo telemóvel (#517)."""
    return png_de_pagina(criar_pdf(c, forma), DPI_IMAGEM)


# ------------------------------------------------------------------ o ficheiro para a agenda (#517)
def criar_ics(c: Cartaz, desvio_inicio: int = 0, desvio_fim: int = 0, agora=None) -> bytes:
    """O `.ics` da festa (`core.agenda`): o título, o dia e as horas, o local e, na descrição, o resto do cartaz. Não usa os textos de exemplo nem as
    regras das letras do PDF: a agenda aceita qualquer escrita. `err_cartaz_titulo`, `err_agenda_data`, `err_agenda_hora` ou `err_cartaz_link`."""
    if not c.titulo.strip():
        raise ErroRifas("err_cartaz_titulo")
    link = c.link.strip()
    if link:
        validar_link(link)
    descricao = [c.subtitulo, c.data_hora]
    descricao += [f"{i.hora.strip()} {i.atividade.strip()}" for i in c.programa]
    descricao += list(c.linhas)
    if link:
        descricao.append(f"{c.link_legenda.strip()} {link}")
    return agenda.criar(c.titulo, c.data, c.hora_inicio, c.hora_fim, c.local, "\n".join(x.strip() for x in descricao if x.strip()), link,
                        desvio_inicio, desvio_fim, agora)


# ------------------------------------------------------------------ de e para dicionários (a API e o ficheiro `.cartaz` da app Windows)
def _texto(valor, padrao: str = "") -> str:
    if valor is None:
        return padrao
    if not isinstance(valor, str):
        raise ErroRifas("err_cartaz_texto", car="?")
    return valor


def _cores(valor) -> tuple:
    if valor is None:
        return ("", "", "")
    if not isinstance(valor, (list, tuple)) or len(valor) != 3 or any(not isinstance(x, str) for x in valor):
        raise ErroRifas("err_cartaz_texto", car="?")
    return tuple(x.strip() for x in valor)


def _programa(valor) -> tuple:
    if valor is None:
        return ()
    if not isinstance(valor, (list, tuple)):
        raise ErroRifas("err_cartaz_programa", max=MAX_PROGRAMA)
    saida = []
    for x in valor:
        if not isinstance(x, dict):
            raise ErroRifas("err_cartaz_programa", max=MAX_PROGRAMA)
        saida.append(ItemPrograma(_texto(x.get("hora")), _texto(x.get("atividade"))))
    return tuple(i for i in saida if i.hora.strip() or i.atividade.strip())          # uma linha acabada de acrescentar, ainda vazia, não conta


def _linhas(valor) -> tuple:
    if valor is None:
        return ()
    if not isinstance(valor, (list, tuple)) or any(not isinstance(x, str) for x in valor):
        raise ErroRifas("err_cartaz_linhas", max=MAX_LINHAS)
    return tuple(x for x in valor if x.strip())                                      # idem


def de_dict(d: dict) -> Cartaz:
    """O `Cartaz` de um dicionário (JSON): `titulo`, `subtitulo`, `data_hora`, `local`, `programa` ([{hora, atividade}]), `linhas` ([texto]),
    `data` (AAAA-MM-DD), `hora_inicio`/`hora_fim` (HH:MM, só para a agenda), `desenho`, `formato`, `cores` (3 `#RRGGBB`), `logotipo` (um `data:image/…`) com `logo_lugar`, `fundo` (um `data:image/…`, a imagem de fundo
    própria), `link`, `link_legenda`. As linhas do programa e as linhas livres vazias ignoram-se.
    Tipos errados e valores impossíveis dão `ErroRifas` (a validação completa é a de `validar`, que `criar_pdf` chama)."""
    if not isinstance(d, dict):
        raise ErroRifas("err_cartaz_texto", car="?")
    return Cartaz(
        titulo=_texto(d.get("titulo")), subtitulo=_texto(d.get("subtitulo")), data_hora=_texto(d.get("data_hora")), local=_texto(d.get("local")),
        programa=_programa(d.get("programa")), linhas=_linhas(d.get("linhas")), desenho=_texto(d.get("desenho"), "quermesse") or "quermesse",
        formato=_texto(d.get("formato"), "A4") or "A4", cores=_cores(d.get("cores")),
        logo=precario.logo_de_dados(d["logotipo"]) if d.get("logotipo") else b"", logo_lugar=_texto(d.get("logo_lugar"), "cabecalho") or "cabecalho",
        fundo=precario.fundo_de_dados(d["fundo"]) if d.get("fundo") else b"",
        link=_texto(d.get("link")), link_legenda=_texto(d.get("link_legenda")),
        data=_texto(d.get("data"))[:MAX_DATA], hora_inicio=_texto(d.get("hora_inicio"))[:MAX_HORA_AGENDA],
        hora_fim=_texto(d.get("hora_fim"))[:MAX_HORA_AGENDA])


def para_dict(c: Cartaz) -> dict:
    """O inverso de `de_dict` (sem o logótipo nem o fundo, que nunca se guardam): o que vai para o ficheiro `.cartaz` da app Windows."""
    return {"titulo": c.titulo, "subtitulo": c.subtitulo, "data_hora": c.data_hora, "local": c.local,
            "programa": [{"hora": i.hora, "atividade": i.atividade} for i in c.programa], "linhas": list(c.linhas),
            "desenho": c.desenho, "formato": c.formato, "cores": list(c.cores), "logo_lugar": c.logo_lugar,
            "link": c.link, "link_legenda": c.link_legenda, "data": c.data, "hora_inicio": c.hora_inicio, "hora_fim": c.hora_fim}


# ------------------------------------------------------------------ o ficheiro `.cartaz` (app Windows): só os campos, nunca o logótipo
FORMATO_FICHEIRO = "gerador-de-rifas-cartaz"
VERSAO_FICHEIRO = 1
EXTENSAO = ".cartaz"
MAX_BYTES = 20_000


def para_bytes(c: Cartaz) -> bytes:
    """O ficheiro (UTF-8) com o cartaz: o mesmo dicionário de `para_dict`, com o formato e a versão. Um cartaz que `de_bytes` não voltasse a abrir
    levanta já o erro (#447): nunca se escreve um ficheiro que não serve."""
    dados = (json.dumps({"formato": FORMATO_FICHEIRO, "versao": VERSAO_FICHEIRO, "cartaz": para_dict(c)}, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    de_bytes(dados)
    return dados


def de_bytes(dados: bytes) -> Cartaz:
    """O cartaz de um ficheiro `.cartaz`. `err_pedido_ficheiro` se não é um ficheiro nosso, é grande demais ou está estragado; os campos validam-se
    como em `de_dict`."""
    if not isinstance(dados, (bytes, bytearray)) or len(dados) > MAX_BYTES:
        raise ErroRifas("err_pedido_ficheiro", ext=EXTENSAO)
    try:
        d = json.loads(bytes(dados).decode("utf-8-sig"))
    except (UnicodeDecodeError, ValueError):
        raise ErroRifas("err_pedido_ficheiro", ext=EXTENSAO) from None
    if not isinstance(d, dict) or d.get("formato") != FORMATO_FICHEIRO or not isinstance(d.get("cartaz"), dict):
        raise ErroRifas("err_pedido_ficheiro", ext=EXTENSAO)
    c = de_dict(d["cartaz"])
    validar(c)
    return c
