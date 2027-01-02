"""Amigo secreto, equipas e pares (#519) sobre uma lista de nomes (lida como em `sorteio_nomes`).

Ao contrário dos outros sorteios, este é ao acaso e não se repete com um código público: no amigo secreto, quem tivesse o código e a lista
descobria todos os pares. É a referência de `web/frontend/src/grupos.ts`; os casos de `grupos.casos.json` correm nos dois lados, com um
«acaso» fixo (`abaixo`). Os nomes nunca saem do aparelho. Ver docs/SORTEIO.md.
"""
from __future__ import annotations

import secrets
from dataclasses import dataclass

MAX_AMIGO = 200                  # cada pessoa tem uma ligação e as regras escolhem-se em listas: mais do que isto não se usa
MIN_EQUIPAS = 2
MIN_AMIGO = 3                    # com duas pessoas não há segredo
TENTATIVAS = 200


@dataclass(frozen=True)
class Impossivel:
    """Porque é que não há amigo secreto com estas regras: `quem` só pode oferecer a `podem` (posições na lista), que são menos.
    `tipo`: «dar» (uma pessoa sem ninguém a quem oferecer), «receber» (ninguém lhe pode oferecer) ou «grupo»."""
    tipo: str
    quem: tuple
    podem: tuple = ()


def baralhar(lista, abaixo=secrets.randbelow) -> list:
    """Uma cópia de `lista` baralhada (Fisher-Yates); `abaixo(m)` dá um inteiro em [0, m)."""
    saida = list(lista)
    for i in range(len(saida) - 1):
        j = i + abaixo(len(saida) - i)
        saida[i], saida[j] = saida[j], saida[i]
    return saida


def equipas(nomes, quantas: int, abaixo=secrets.randbelow) -> list[list]:
    """`quantas` equipas com tamanhos que diferem no máximo em 1. ValueError se não houver um nome para cada."""
    if not MIN_EQUIPAS <= quantas <= len(nomes):
        raise ValueError("numero de equipas invalido")
    baralhados = baralhar(nomes, abaixo)
    return [baralhados[i::quantas] for i in range(quantas)]


def pares(nomes, abaixo=secrets.randbelow) -> list[list]:
    """Pares; com um número ímpar de nomes o último grupo fica com três."""
    if len(nomes) < 2:
        raise ValueError("nomes a menos")
    b = baralhar(nomes, abaixo)
    grupos = [b[i:i + 2] for i in range(0, len(b) - 1, 2)]
    if len(b) % 2:
        grupos[-1].append(b[-1])
    return grupos


def _emparelhar(ordem, podem):
    """Emparelhamento máximo (Kuhn): devolve `de` (quem recebe -> quem oferece) e, se alguém ficar de fora, quem foi visto a partir dele."""
    de: dict[int, int] = {}
    for a in ordem:
        vistos: list[int] = [a]
        recebem: set[int] = set()
        anterior: dict[int, int] = {}                       # quem recebe -> quem lá chegou
        pilha = [a]
        livre = None
        while pilha and livre is None:
            p = pilha.pop()
            for r in podem[p]:
                if r in recebem:
                    continue
                recebem.add(r)
                anterior[r] = p
                if r not in de:
                    livre = r
                    break
                vistos.append(de[r])
                pilha.append(de[r])
        if livre is None:
            return de, (vistos, recebem)
        while livre is not None:                             # troca o caminho: cada um passa para o seguinte
            p = anterior[livre]
            seguinte = next((r for r, q in de.items() if q == p), None)
            de[livre] = p
            livre = seguinte
    return de, None


def _podem(n: int, proibidos) -> list[list[int]]:
    return [[j for j in range(n) if j != i and (i, j) not in proibidos] for i in range(n)]


def impossivel(n: int, proibidos) -> Impossivel | None:
    """None se há pelo menos um sorteio em que ninguém calha a si próprio nem a quem não pode."""
    podem = _podem(n, proibidos)
    for i in range(n):
        if not podem[i]:
            return Impossivel("dar", (i,))
    for j in range(n):
        if not any(j in p for p in podem):
            return Impossivel("receber", (j,))
    _, preso = _emparelhar(range(n), podem)
    if preso is None:
        return None
    quem, recebem = preso
    return Impossivel("grupo", tuple(sorted(quem)), tuple(sorted(recebem)))


def amigo_secreto(n: int, proibidos=frozenset(), abaixo=secrets.randbelow) -> list[int] | Impossivel:
    """Para cada posição i, a posição de quem lhe calha. Baralha até sair um sorteio que cumpra as regras (cada um com a mesma
    probabilidade); com regras tão apertadas que não saia em `TENTATIVAS`, constrói um. `proibidos`: {(quem, a quem não pode calhar)}."""
    if not MIN_AMIGO <= n <= MAX_AMIGO:
        raise ValueError("numero de pessoas invalido")
    porque = impossivel(n, proibidos)
    if porque:
        return porque
    for _ in range(TENTATIVAS):
        calha = baralhar(range(n), abaixo)
        if all(i != j and (i, j) not in proibidos for i, j in enumerate(calha)):
            return calha
    podem = [baralhar(p, abaixo) for p in _podem(n, proibidos)]
    de, _ = _emparelhar(baralhar(range(n), abaixo), podem)
    calha = [0] * n
    for r, p in de.items():
        calha[p] = r
    return calha


def explicar(porque: Impossivel, nomes) -> str:
    """A razão de um sorteio impossível, na língua em uso (a app Windows; a página faz o mesmo em `Grupos.tsx`)."""
    from .i18n import t
    quem, podem = ", ".join(nomes[i] for i in porque.quem), ", ".join(nomes[i] for i in porque.podem)
    if porque.tipo == "grupo":
        return t("web_grupos_sem_grupo", quem=quem, a=len(porque.quem), podem=podem, b=len(porque.podem))
    return t("web_grupos_sem_dar" if porque.tipo == "dar" else "web_grupos_sem_receber", nome=quem)
