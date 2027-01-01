"""Sortear nomes (#510): ler uma lista de nomes, um por linha, e sorteá-los com o mesmo algoritmo dos números (`sorteio.sortear`).

É a referência de `web/frontend/src/nomesSorteio.ts` (na página a lista fica no browser); os casos de teste são os mesmos, em
`web/frontend/src/nomesSorteio.casos.json`. Cada nome vale a sua posição na lista (1, 2, 3…): sorteiam-se posições de 1 a N, como numa rifa.
As regras estão em docs/SORTEIO.md.
"""
from __future__ import annotations

import hashlib
import re
import unicodedata
from dataclasses import dataclass

from . import sorteio

MAX_NOMES = 10_000
MAX_EXEMPLOS = 5
_INVISIVEIS = re.compile("[\u200b\u200e\u200f\u202a-\u202e\u2060\u2066-\u2069]")          # vêm agarrados ao copiar de apps de mensagens
_ESPACOS = re.compile("[\x00-\x20\x7f-\xa0\u1680\u2000-\u200a\u2028\u2029\u202f\u205f\u3000\ufeff]+")
_MEIO_PAR = re.compile("[\ud800-\udfff]")                                                    # metade de um emoji cortado: não tem UTF-8


@dataclass(frozen=True)
class Apurados:
    """Os nomes que entram, pela ordem da lista; quantas linhas repetem um nome anterior e os primeiros desses nomes."""
    nomes: tuple
    repetidos: int
    exemplos: tuple


def ler(texto: str) -> list[str]:
    """Os nomes do texto, um por linha, sem linhas vazias nem espaços a mais. O mesmo nome dá sempre os mesmos bytes (NFC)."""
    linhas = (_INVISIVEIS.sub("", _MEIO_PAR.sub("\ufffd", linha)) for linha in re.split("\r\n|\r|\n", texto))
    return [n for linha in linhas if (n := _ESPACOS.sub(" ", unicodedata.normalize("NFC", linha)).strip(" "))]


def chave(nome: str) -> str:
    """Dois nomes com a mesma chave são o mesmo: «ana» repete «Ana»."""
    return nome.lower()


def apurar(lidos: list[str], todas_as_vezes: bool = False) -> Apurados:
    """Cada nome entra uma só vez, na posição da primeira; com `todas_as_vezes` entram as linhas todas. Os repetidos contam-se sempre, para avisar."""
    vistos, unicos, exemplos = set(), [], {}
    for nome in lidos:
        c = chave(nome)
        if c in vistos:
            exemplos.setdefault(c, nome)
        else:
            vistos.add(c)
            unicos.append(nome)
    return Apurados(tuple(lidos if todas_as_vezes else unicos), len(lidos) - len(unicos), tuple(exemplos.values())[:MAX_EXEMPLOS])


def canonica(nomes) -> str:
    """A lista em texto: um nome por linha, cada linha acabada em LF."""
    return "".join(f"{n}\n" for n in nomes)


def impressao(nomes) -> str:
    """A impressão digital da lista: o SHA-256 (hexadecimal) de `canonica`, em UTF-8. A ordem conta."""
    return hashlib.sha256(canonica(nomes).encode("utf-8")).hexdigest()


def sortear(nomes, quantos: int, semente: str) -> list[int]:
    """As posições (de 1 a N) dos nomes sorteados, pela ordem em que saem. ValueError se os dados não servem."""
    if len(nomes) > MAX_NOMES:
        raise ValueError("nomes a mais")
    return sorteio.sortear(1, len(nomes), quantos, semente)


def tirar(lidos: list[str], sairam) -> list[str]:
    """A lista sem quem já saiu, com todas as repetições desses nomes."""
    fora = {chave(n) for n in sairam}
    return [n for n in lidos if chave(n) not in fora]


def pedido(nomes, quantos: str, semente: str) -> list[str]:
    """Os nomes sorteados a partir dos campos de texto da app Windows; os erros são os da página, em `ErroRifas`."""
    from .motor import ErroRifas
    semente = semente.strip()
    if not semente or len(semente) > sorteio.MAX_SEMENTE:
        raise ErroRifas("web_sorteio_erro_semente", max=sorteio.MAX_SEMENTE)
    try:
        return [nomes[p - 1] for p in sortear(nomes, int(quantos.strip()), semente)]
    except ValueError:
        raise ErroRifas("web_nomes_erro", max=f"{MAX_NOMES:,}".replace(",", " "), quantos=sorteio.MAX_QUANTOS) from None


def resumo(a: Apurados) -> list[str]:
    """As frases por baixo da lista: quantos nomes entram, a impressão digital e o aviso dos repetidos."""
    from .i18n import t
    from .sorteio_lista import legivel
    frases = []
    if a.nomes:
        frases = [t("web_nomes_entram", n=len(a.nomes)), f"{t('web_sorteio_lista_impressao')} {legivel(impressao(a.nomes))}"]
    if a.repetidos:
        frases.append(t("web_nomes_repetidos", n=a.repetidos, exemplos=", ".join(a.exemplos)))
    return frases
