"""B11.6: a ficha de encomenda para a grafica - um PDF de 1 pagina (A4) com as especificacoes do lote (quantidade,
paginas, tamanho do papel, cor dos numeros e acabamento sugerido) para entregar a uma grafica local, a par do PDF
das proprias rifas.

So texto: a quantidade e as paginas saem do mesmo calculo do resumo do pedido (`pedido.resumo_do_pedido`, duplicado
de proposito - sao so 4 linhas, nao vale a pena extrair uma funcao partilhada so para isto) e o desenho reaproveita
as cores da galeria, como o cartao do vencedor (`cartao_vencedor.py`).

Se o lote e a cores (`a_cores`) decide-se por tres coisas: o fundo do modelo (`pdf_tem_cor`, que usa o PDFium e por
isso so corre no processo do motor, ao analisar o template), a cor dos numeros e o logotipo. Em duvida, a cores: uma
grafica que receba «so a preto» pode imprimir o lote inteiro sem cor.
"""
from __future__ import annotations

import io
import math
from dataclasses import dataclass

from . import cartao_vencedor, galeria, letras, series
from .motor import ErroRifas, Trabalho, png_de_pagina

LARGURA, ALTURA = 595.3, 841.9    # A4 (pt), de pe
MARGEM = 56.0

LIMIAR_COR = 12        # diferenca entre o maior e o menor de R, G, B (0..255) a partir da qual um pixel tem cor: acima do
                       # desvio de um preto CMYK convertido (≈ 8) e do ruido de um JPEG cinzento, abaixo de um fundo pastel
MIN_PIXEIS_COR = 8     # pixeis com cor a partir dos quais a imagem e a cores (a 72 dpi: um ponto ja conta)
DPI_COR = 72


def imagem_tem_cor(imagem) -> bool:
    """True se a imagem RGB (PIL) tem cor, ou seja, se nao se perde nada ao imprimi-la so a preto e cinzentos: False."""
    from PIL import ImageChops
    r, g, b = imagem.convert("RGB").split()
    maior = ImageChops.lighter(ImageChops.lighter(r, g), b)
    menor = ImageChops.darker(ImageChops.darker(r, g), b)
    return sum(ImageChops.subtract(maior, menor).histogram()[LIMIAR_COR + 1:]) >= MIN_PIXEIS_COR


def pdf_tem_cor(pdf: bytes) -> bool:
    """`imagem_tem_cor` da 1.a pagina de um PDF. Usa o PDFium (que nao e thread-safe): no servidor, so no processo do motor."""
    from PIL import Image
    return imagem_tem_cor(Image.open(io.BytesIO(png_de_pagina(pdf, DPI_COR))))


def _rgb_tem_cor(cor: tuple) -> bool:
    return (max(cor) - min(cor)) * 255 > LIMIAR_COR


def _logotipo_tem_cor(marca) -> bool:
    """A cor do que se ve do logotipo (`core.marca.Marca`): sobre branco, para os pixeis transparentes nao contarem."""
    from PIL import Image
    tamanho = (marca.largura, marca.altura)
    imagem = Image.frombytes("RGB", tamanho, marca.rgb)
    if marca.alfa is not None:
        branco = Image.new("RGB", tamanho, (255, 255, 255))
        branco.paste(imagem, mask=Image.frombytes("L", tamanho, marca.alfa))
        imagem = branco
    return imagem_tem_cor(imagem)


def a_cores(info, tr: Trabalho, marca=None) -> bool:
    """Se o lote se imprime a cores. `info`: a analise do template (`tem_cor` = o fundo sem numeros); `marca`: o logotipo
    que vai mesmo para a folha, ou None. A cor por serie conta sempre; a cor dos numeros pedida substitui a do modelo."""
    cores = (tr.cor_numeros,) if tr.cor_numeros else tuple(s.cor for s in info.slots)
    return (info.tem_cor or tr.cor_por_serie or any(_rgb_tem_cor(c) for c in cores)
            or (marca is not None and _logotipo_tem_cor(marca)))


@dataclass(frozen=True)
class Pedido:
    quantidade: int
    paginas: int    # do PDF: com texto no verso, duas por folha de papel
    tamanho: str    # formato de papel (p.ex. "A4"), so no modo folha; vazio = conforme o modelo carregado
    cor: bool       # True = o lote e a cores (`a_cores`); False = so a preto
    marcas: bool    # True = a folha tem marcas de corte impressas; False = corte reto pela grelha
    picotada: bool = False    # True = folha ja picotada (core.picotadas): nao se corta


def quantidade_e_paginas(tr: Trabalho, n: int) -> tuple:
    """(quantidade, paginas) do lote, com o mesmo calculo do resumo (`pedido.resumo_do_pedido`). `n`: bilhetes por
    pagina de saida (`pedido.rifas_por_pagina`). Levanta ErroRifas (err_intervalo) se o intervalo nao serve ou os
    numeros a saltar o esvaziarem por completo."""
    if tr.fim < tr.inicio:
        raise ErroRifas("err_intervalo")
    por_serie = series.quantos(tr.inicio, tr.fim, tr.saltar, tr.passo)
    if por_serie < 1:
        raise ErroRifas("err_intervalo")
    n_series = max(1, len(tr.prefixos))
    return por_serie * n_series, math.ceil(por_serie / n) * n_series * tr.faces


def _linhas(texto: str, fonte: str, tamanho: float) -> list:
    """O texto em linhas que cabem entre as margens (parte entre palavras; chines e japones, sem espacos, por letra)."""
    return cartao_vencedor._partir(texto, fonte, tamanho, LARGURA - 2 * MARGEM, cortar=True)


def _escrever(c, texto: str, y: float, tamanho: float, negrito: bool) -> float:
    """Escreve o texto a partir da margem esquerda, com as linhas que precisar; devolve o y da ultima."""
    fonte = letras.fonte(texto, negrito)
    c.setFont(fonte, tamanho)
    for i, linha in enumerate(_linhas(texto, fonte, tamanho)):
        y -= (tamanho * 1.25) if i else 0
        c.drawString(MARGEM, y, linha)
    return y


def _caixas(c, opcoes: tuple, y: float) -> float:
    """Quadrados por assinalar, cada um com a sua legenda, lado a lado (desenhados: nem todas as letras tem «☐»)."""
    x = MARGEM
    for texto in opcoes:
        c.setLineWidth(1)
        c.setStrokeColorRGB(0.15, 0.15, 0.15)
        c.rect(x, y - 1, 13, 13, stroke=1, fill=0)
        fonte = letras.fonte(texto, True)
        c.setFont(fonte, 17)
        c.drawString(x + 20, y, texto)
        x += 20 + letras.largura(texto, True, 17) + 36
    return y


def gerar(p: Pedido, rotulos: dict) -> bytes:
    """O PDF de 1 pagina (A4) com as especificacoes do lote. `rotulos`: as legendas e os valores ja traduzidos
    (chaves: titulo, quantidade, paginas, tamanho, tamanho_modelo, cor, cor_sim, cor_nao, numeracao,
    numeracao_valor, picote, sim, nao, blocos, blocos_valor, acabamento, acabamento_marcas, acabamento_reto).
    O picotado e o numero de bilhetes por bloco ficam por preencher a mao. Nao se promete sangria nem PDF/X.
    `rotulos["ordem"]` e `["ordem_pilha"]` (opcionais): a linha de um lote numerado por pilha, que se corta com cada PDF todo junto.
    `rotulos["verso"]` (opcional): a linha de um lote com texto no verso, que se vira pela margem comprida.
    `rotulos["rodape"]` (opcional): uma linha pequena no fundo, com o endereco do guia para graficas."""
    from reportlab.pdfgen import canvas
    letras.registar()
    d = galeria.POR_ID["bosque"]
    saida = io.BytesIO()
    c = canvas.Canvas(saida, pagesize=(LARGURA, ALTURA), pageCompression=1, invariant=1)
    c.setTitle(rotulos["titulo"])

    c.setFillColorRGB(*d.principal)
    y = _escrever(c, rotulos["titulo"], ALTURA - MARGEM - 22, 22, True) - 30

    linhas = (
        (rotulos["quantidade"], str(p.quantidade)),
        (rotulos["paginas"], str(p.paginas)),
        (rotulos["tamanho"], p.tamanho or rotulos["tamanho_modelo"]),
        (rotulos["cor"], rotulos["cor_sim"] if p.cor else rotulos["cor_nao"]),
        (rotulos["numeracao"], rotulos["numeracao_valor"]),
        *(((rotulos["ordem"], rotulos["ordem_pilha"]),) if rotulos.get("ordem") else ()),
        *(((rotulos["frente_verso"], rotulos["verso"]),) if rotulos.get("verso") else ()),
        (rotulos["picote"], (rotulos["sim"], rotulos["nao"])),
        (rotulos["blocos"], rotulos["blocos_valor"]),
        (rotulos["acabamento"], rotulos["acabamento_picotada"] if p.picotada else
         rotulos["acabamento_marcas"] if p.marcas else rotulos["acabamento_reto"]),
    )
    for rotulo, valor in linhas:
        c.setStrokeColorRGB(*d.destaque)
        c.setLineWidth(0.6)
        c.line(MARGEM, y, LARGURA - MARGEM, y)
        c.setFillColorRGB(*d.destaque)
        y = _escrever(c, rotulo.upper(), y - 19, 11, False) - 22
        c.setFillColorRGB(*d.principal)
        y = _caixas(c, valor, y) if isinstance(valor, tuple) else _escrever(c, valor, y, 17, True)
        y -= 18
    if rotulos.get("rodape"):
        c.setFillColorRGB(*d.destaque)
        _escrever(c, rotulos["rodape"], MARGEM / 2, 10, False)

    c.showPage()
    c.save()
    return saida.getvalue()
