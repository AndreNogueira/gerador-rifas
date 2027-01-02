"""Series, prefixos e numeros a saltar (M1): a logica pura, sem PDF.

Um pedido pode ter:
 - **prefixos**: texto desenhado ANTES dos algarismos (p.ex. «A-» -> A-0001). Com mais de um («A-, B-, C-») cada um e uma **serie**: o
   intervalo repete-se para cada serie, com o seu prefixo, e cada serie tem os seus ficheiros;
 - **sufixo**: texto desenhado DEPOIS dos algarismos (0001-A), com as mesmas regras, o tamanho e a cor do prefixo. E um so, igual em todas as series:
   nao as distingue, por isso nao entra no nome dos ficheiros nem na coluna «Serie» das listas;
 - **passo**: de quanto em quanto se conta a partir do primeiro numero (2 -> 0001, 0003, 0005...); o ultimo e o maior que nao passa do «Ate»;
 - **saltar**: numeros ou intervalos que nunca se imprimem («13, 100-110»);
 - **cor por serie**: com varias series, cada uma tem a sua cor (a do prefixo e a dos algarismos).

O prefixo desenha-se em Helvetica-Bold (os algarismos vem do ficheiro do utilizador e so tem 0-9), por isso so aceita letras,
espaco, ponto, hifen e barra, ate 6 caracteres, **sem algarismos** (a verificacao dos PDFs procura sequencias de algarismos e o
prefixo nao pode confundi-la). Tudo o que e invalido levanta `ErroRifas` (err_prefixo, err_saltar), traduzido so ao mostrar.
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

from .motor import ErroRifas, Trabalho, nome_seguro, validar

MAX_PREFIXO = 6
MAX_SERIES = 12
MAX_SALTAR = 50
MAX_PASSO = 1000
_PREFIXO_OK = re.compile(r"[A-Za-z .\-/]{1,%d}" % MAX_PREFIXO)
_SEPARADORES = " .-/"

# uma cor por serie (RGB 0..1): distintas entre si e legiveis sobre branco
PALETA = [(0.78, 0.16, 0.16), (0.08, 0.40, 0.75), (0.18, 0.49, 0.20), (0.93, 0.42, 0.00), (0.42, 0.11, 0.60), (0.00, 0.51, 0.56)]

# larguras (milesimos de em) da Helvetica-Bold nos caracteres que o prefixo aceita
_LARGURAS = {
    " ": 278, ".": 278, "-": 333, "/": 278,
    "A": 722, "B": 722, "C": 722, "D": 722, "E": 667, "F": 611, "G": 778, "H": 722, "I": 278, "J": 556, "K": 722, "L": 611,
    "M": 833, "N": 722, "O": 778, "P": 667, "Q": 778, "R": 722, "S": 667, "T": 611, "U": 722, "V": 667, "W": 944, "X": 667,
    "Y": 667, "Z": 611,
    "a": 556, "b": 611, "c": 556, "d": 611, "e": 556, "f": 333, "g": 611, "h": 611, "i": 278, "j": 278, "k": 556, "l": 278,
    "m": 889, "n": 611, "o": 611, "p": 611, "q": 611, "r": 389, "s": 556, "t": 333, "u": 611, "v": 556, "w": 778, "x": 556,
    "y": 556, "z": 500,
}


def largura_do_prefixo(texto: str, tamanho: float) -> float:
    """Largura (pt) do prefixo em Helvetica-Bold ao `tamanho` dado."""
    return sum(_LARGURAS.get(c, 556) for c in texto) / 1000 * tamanho


def ler_prefixos(txt: str) -> tuple[str, ...]:
    """«A-» -> ("A-",); «A-, B-, C-» -> ("A-", "B-", "C-"); vazio -> (). Levanta err_prefixo."""
    itens = [p.strip() for p in txt.split(",")]
    itens = [p for p in itens if p]
    if len(itens) > MAX_SERIES:
        raise ErroRifas("err_prefixo", max=MAX_PREFIXO, series=MAX_SERIES)
    for p in itens:
        if not _PREFIXO_OK.fullmatch(p):
            raise ErroRifas("err_prefixo", max=MAX_PREFIXO, series=MAX_SERIES)
    if _repetidas(itens):
        raise ErroRifas("err_prefixo", max=MAX_PREFIXO, series=MAX_SERIES)
    return tuple(itens)


def ler_sufixo(txt: str) -> str:
    """« -A » -> "-A"; vazio -> "". Levanta err_sufixo."""
    txt = txt.strip()
    if txt and not _PREFIXO_OK.fullmatch(txt):
        raise ErroRifas("err_sufixo", max=MAX_PREFIXO)
    return txt


def ler_passo(txt: str) -> int:
    """«2» -> 2; vazio -> 1. Levanta err_passo."""
    txt = txt.strip()
    if txt and not (re.fullmatch(r"[0-9]{1,9}", txt) and 1 <= int(txt) <= MAX_PASSO):
        raise ErroRifas("err_passo", max=MAX_PASSO)
    return int(txt or 1)


def ler_saltar(txt: str) -> tuple[tuple[int, int], ...]:
    """«13, 100-110, 666» -> ((13, 13), (100, 110), (666, 666)). Levanta err_saltar."""
    saida = []
    for parte in (p.strip() for p in txt.split(",")):
        if not parte:
            continue
        m = re.fullmatch(r"(\d{1,9})(?:\s*-\s*(\d{1,9}))?", parte)
        if not m:
            raise ErroRifas("err_saltar")
        a = int(m.group(1))
        b = int(m.group(2)) if m.group(2) else a
        if b < a:
            raise ErroRifas("err_saltar")
        saida.append((a, b))
    if len(saida) > MAX_SALTAR:
        raise ErroRifas("err_saltar")
    return tuple(saida)


def etiqueta(prefixo: str, indice: int) -> str:
    """O que identifica a serie nas listas e (ver `_no_nome`) no nome dos ficheiros: o prefixo sem os separadores nas pontas («A-» -> «A»)."""
    return prefixo.strip(_SEPARADORES) or f"serie{indice + 1}"


def _no_nome(prefixo: str, indice: int) -> str:
    """A `etiqueta` tal como entra no nome dos ficheiros («A/B» -> «AB»: a barra separava pastas)."""
    return nome_seguro(etiqueta(prefixo, indice))


def _repetidas(prefixos) -> bool:
    """Duas series dariam o mesmo nome de ficheiro («A-» e «A.»)? O Windows nao distingue maiusculas: «A-» e «a-» tambem."""
    return len({_no_nome(p, 0).casefold() for p in prefixos}) != len(prefixos)


def _saltos_em_ordens(inicio: int, saltar: tuple[tuple[int, int], ...], passo: int) -> list[tuple[int, int]]:
    """Os saltos em ordens da contagem (0 = o `inicio`, 1 = `inicio + passo`...), por ordem; os que caem entre dois numeros nao saltam nada."""
    ordens = ((-((inicio - a) // passo), (b - inicio) // passo) for a, b in saltar)
    return sorted((a, b) for a, b in ordens if a <= b)


def numeros(inicio: int, fim: int, saltar: tuple[tuple[int, int], ...] = (), passo: int = 1) -> list[int]:
    """Os numeros a imprimir, por ordem: de `passo` em `passo` a partir do `inicio`, sem os que se saltam (que nao mudam os seguintes) e sem passar do
    `fim`. Monta a lista toda: so depois de o limite de numeros ter sido verificado."""
    if not saltar:
        return list(range(inicio, fim + 1, passo))
    saida: list[int] = []
    proximo, ultimo = 0, (fim - inicio) // passo
    for a, b in _saltos_em_ordens(inicio, saltar, passo):                  # de salto em salto: nunca percorre os numeros saltados
        saida.extend(range(inicio + proximo * passo, inicio + min(a - 1, ultimo) * passo + 1, passo))
        proximo = max(proximo, b + 1)
    saida.extend(range(inicio + proximo * passo, inicio + ultimo * passo + 1, passo))
    return saida


def quantos(inicio: int, fim: int, saltar: tuple[tuple[int, int], ...] = (), passo: int = 1) -> int:
    """`len(numeros(...))` so com contas: nunca monta a lista (o intervalo pode ser enorme e ainda nao ter passado por nenhum limite)."""
    proximo, ultimo = 0, (fim - inicio) // passo
    total = max(0, ultimo + 1)
    for a, b in _saltos_em_ordens(inicio, saltar, passo):
        a, b = max(a, proximo), min(b, ultimo)
        if a <= b:
            total -= b - a + 1
            proximo = b + 1
    return total


def numero_na_ordem(inicio: int, saltar: tuple[tuple[int, int], ...], indice: int, passo: int = 1) -> int:
    """`numeros(inicio, ..., saltar, passo)[indice]` so com contas, como `quantos`."""
    proximo = 0
    for a, b in _saltos_em_ordens(inicio, saltar, passo):
        livres = max(0, a - proximo)
        if indice < livres:
            break
        indice -= livres
        proximo = max(proximo, b + 1)
    return inicio + (proximo + indice) * passo


def largura(digitos: int, inicio: int, fim: int, passo: int = 1) -> int:
    """Com quantos algarismos se escreve cada numero: os pedidos ou os do ultimo da contagem, se tiver mais (de 1 a 1000 de 2 em 2 e o 999)."""
    return max(digitos, len(str(fim - (fim - inicio) % passo)))


def amostra(tr: Trabalho) -> str:
    """«0001, 0003… 0999»: os dois primeiros numeros da 1.a serie e o ultimo que existe mesmo, como saem impressos (so contas)."""
    qtd, casas = quantos(tr.inicio, tr.fim, tr.saltar, tr.passo), largura(tr.digitos, tr.inicio, tr.fim, tr.passo)
    ordens = range(qtd) if qtd <= 3 else (0, 1, qtd - 1)
    nums = [f"{(tr.prefixos or ('',))[0]}{numero_na_ordem(tr.inicio, tr.saltar, i, tr.passo):0{casas}d}{tr.sufixo}" for i in ordens]
    return ", ".join(nums) if qtd <= 3 else f"{nums[0]}, {nums[1]}… {nums[2]}"


def contar(tr: Trabalho) -> int:
    """Quantos numeros (bilhetes) o pedido gera no total: os do intervalo sem os saltados, vezes o numero de series."""
    return quantos(tr.inicio, tr.fim, tr.saltar, tr.passo) * max(1, len(tr.prefixos))


def bilhetes(tr: Trabalho) -> list[tuple[str, str]]:
    """Todos os bilhetes do pedido, por serie e por ordem: [(serie, numero formatado)] com a serie vazia se nao ha prefixos
    e o numero ja com o prefixo e o sufixo («A-0001»). E o que as listas (CSV, folha de controlo) mostram."""
    casas = largura(tr.digitos, tr.inicio, tr.fim, tr.passo)
    nums = numeros(tr.inicio, tr.fim, tr.saltar, tr.passo)
    return [(etiqueta(p, i) if tr.prefixos else "", f"{p}{n:0{casas}d}{tr.sufixo}") for i, p in enumerate(tr.prefixos or ("",)) for n in nums]


def cor_da_serie(tr: Trabalho, indice: int) -> tuple | None:
    """A cor da serie `indice`, ou None (a do template) se nao ha varias series ou a cor por serie esta desligada."""
    if tr.cor_por_serie and len(tr.prefixos) > 1:
        return PALETA[indice % len(PALETA)]
    return None


def validar_extras(tr: Trabalho) -> None:
    """Prefixos, sufixo, passo e saltos: o que `motor.validar` nao conhece. Levanta ErroRifas."""
    if len(tr.prefixos) > MAX_SERIES or any(not _PREFIXO_OK.fullmatch(p) for p in tr.prefixos):
        raise ErroRifas("err_prefixo", max=MAX_PREFIXO, series=MAX_SERIES)
    if _repetidas(tr.prefixos):
        raise ErroRifas("err_prefixo", max=MAX_PREFIXO, series=MAX_SERIES)
    if tr.sufixo and not _PREFIXO_OK.fullmatch(tr.sufixo):
        raise ErroRifas("err_sufixo", max=MAX_PREFIXO)
    if not 1 <= tr.passo <= MAX_PASSO:
        raise ErroRifas("err_passo", max=MAX_PASSO)
    if len(tr.saltar) > MAX_SALTAR or any(b < a for a, b in tr.saltar):
        raise ErroRifas("err_saltar")
    if tr.saltar and not quantos(tr.inicio, tr.fim, tr.saltar, tr.passo):
        raise ErroRifas("err_saltar_tudo")                             # os saltos comem o intervalo todo


@dataclass
class Parte:
    """Um PDF a gerar: os numeros que leva, o prefixo e a cor (None = a do template)."""
    destino: Path
    numeros: list
    prefixo: str
    cor: tuple | None


def planear_partes(tr: Trabalho, por_pagina: int) -> list[Parte]:
    """O plano de ficheiros com series e saltos. Sem extras sai igual ao de `motor.planear` (mesmos nomes e intervalos)."""
    validar(tr, por_pagina)
    validar_extras(tr)
    casas = largura(tr.digitos, tr.inicio, tr.fim, tr.passo)
    nums = numeros(tr.inicio, tr.fim, tr.saltar, tr.passo)
    base = nome_seguro(tr.nome)
    series = tr.prefixos or ("",)
    com_serie = len(tr.prefixos) > 1
    partes: list[Parte] = []
    for i, prefixo in enumerate(series):
        cor = cor_da_serie(tr, i) or tr.cor_numeros
        blocos = [nums] if tr.por_ficheiro is None else [nums[k:k + tr.por_ficheiro] for k in range(0, len(nums), tr.por_ficheiro)]
        nome = f"{base} - {_no_nome(prefixo, i)}" if com_serie else base
        for bloco in blocos:
            partes.append(Parte(tr.saida / f"{nome} - {bloco[0]:0{casas}d} - {bloco[-1]:0{casas}d}.pdf", bloco, prefixo, cor))
    return partes
