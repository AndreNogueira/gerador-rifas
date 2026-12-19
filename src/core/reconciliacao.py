"""B11.1: reconciliar vendas em numerario — comparar quanto o vendedor entregou com quanto devia ter, a partir do
preco de cada bilhete e de quantos foram vendidos (a folha de controlo ja exportada, `controlo.py`, diz quantos
estao marcados como pagos). So inteiros (a unidade mais pequena da moeda, p.ex. centimos): nunca float, para o
euro entregue bater sempre certo.
"""
from __future__ import annotations

from dataclasses import dataclass

from .moeda import ErroMoeda


@dataclass(frozen=True)
class Reconciliacao:
    """`esperado` = preco_bilhete * vendidos. `diferenca` = entregue - esperado: negativo e falta, positivo e sobra."""
    esperado: int
    diferenca: int


def reconciliar(preco_bilhete: int, vendidos: int, entregue: int) -> Reconciliacao:
    """Os tres valores na mesma unidade inteira (p.ex. centimos); nenhum pode ser negativo."""
    if preco_bilhete < 0 or vendidos < 0 or entregue < 0:
        raise ErroMoeda("valor negativo")
    esperado = preco_bilhete * vendidos
    return Reconciliacao(esperado=esperado, diferenca=entregue - esperado)
