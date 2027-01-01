"""Código de barras Code 128 no bilhete, com o número tal como vai impresso (prefixo, algarismos e sufixo), para quem tem um leitor à entrada ou no bar (#506).

Não é o QR (`core.qr`): o código de barras só leva o número, para o leitor o escrever por quem o lê; não leva endereço nem assinatura e não prova que o bilhete é verdadeiro.
Só se oferece onde há espaço reservado para ele: os desenhos da galeria e as etiquetas numeradas escrevem no PDF do modelo a zona «barras» (`lugares.texto_das_zonas`), um
sítio onde não há mais nada. Desenha-se em vetor (retângulos), preto sobre uma caixa branca que inclui a margem de silêncio, e nunca com o número escrito por baixo (já está no
bilhete, e a verificação dos PDFs procura algarismos).

Tamanhos (a barra mais fina, «módulo»): de `MODULO_MIN` (0,25 mm, o que os leitores de mão e os telemóveis leem à vontade numa impressão comum) a `MODULO_MAX`; altura de
`ALTURA_MIN` a `ALTURA_MAX`. Se o número mais comprido do pedido não cabe com o módulo mínimo, não se faz (`err_barras_nao_cabe`): nunca se encolhe até deixar de se ler.
"""
from __future__ import annotations

MM = 72 / 25.4
MODULO_MIN, MODULO_MAX = 0.25 * MM, 0.4 * MM
ALTURA_MIN, ALTURA_MAX = 6.0 * MM, 11.0 * MM
SILENCIO = 10                  # módulos brancos de cada lado (o mínimo da norma)


def desenho(texto: str) -> list[int]:
    """As larguras (em módulos) das barras e dos espaços de `texto` em Code 128, a começar numa barra: [2, 1, 1, 2, 3, 2, ...]. Sem as margens de silêncio."""
    from reportlab.graphics.barcode.code128 import Code128
    codigo = Code128(texto, barWidth=1, quiet=0)
    codigo.validate()
    codigo.encode()
    # o reportlab descreve-o em letras: maiúscula = barra, minúscula = espaço, e a letra é a largura («B» = 2 módulos); barras e espaços alternam
    return [ord(c.lower()) - ord("a") + 1 for c in codigo.decompose()]


def n_modulos(texto: str) -> int:
    """Largura total em módulos, com as duas margens de silêncio."""
    return sum(desenho(texto)) + 2 * SILENCIO


def modulos_do_pedido(prefixos: tuple, largura: int, sufixo: str = "") -> int:
    """Os módulos do código mais comprido de um pedido: o de qualquer prefixo, com `largura` algarismos (o comprimento de um código numérico não depende dos algarismos)."""
    return max(n_modulos(p + "0" * largura + sufixo) for p in (prefixos or ("",)))


def cabe(largura: float, altura: float, modulos: int) -> bool:
    return largura / modulos >= MODULO_MIN - 1e-6 and altura >= ALTURA_MIN - 1e-6


def ops_pdf(texto: str, ret: tuple, modulo: float) -> str:
    """Os operadores PDF do código de `texto` dentro de `ret` (x0, y0, x1, y1, y para cima): a caixa branca com as margens de silêncio, centrada na largura, e as barras pretas."""
    x0, y0, x1, y1 = ret
    larguras = desenho(texto)
    total = (sum(larguras) + 2 * SILENCIO) * modulo
    x = (x0 + x1 - total) / 2
    ops = [f"q 1 g {x:.3f} {y0:.3f} {total:.3f} {y1 - y0:.3f} re f 0 g"]
    x += SILENCIO * modulo
    for i, w in enumerate(larguras):
        if not i % 2:
            ops.append(f"{x:.3f} {y0:.3f} {w * modulo:.3f} {y1 - y0:.3f} re")
        x += w * modulo
    ops.append("f Q\n")
    return "\n".join(ops)
