"""#519: amigo secreto, equipas e pares. Os casos de `grupos.casos.json` também correm no browser (`grupos.test.ts`)."""
import json
from itertools import permutations
from pathlib import Path

import pytest

from core import grupos, sorteio

CASOS = json.loads((Path(__file__).parents[1] / "src/web/frontend/src/grupos.casos.json").read_text(encoding="utf-8"))


def acaso(semente):
    contador = [0]

    def abaixo(m):
        contador[0] += 1
        return sorteio._abaixo_de(m, semente.encode(), contador[0] - 1)
    return abaixo


def test_casos_comuns():
    for c in CASOS["equipas"]:
        assert grupos.equipas(c["nomes"], c["quantas"], acaso(c["semente"])) == c["grupos"]
    for c in CASOS["pares"]:
        assert grupos.pares(c["nomes"], acaso(c["semente"])) == c["grupos"]
    for c in CASOS["amigo"]:
        r = grupos.amigo_secreto(c["n"], {tuple(x) for x in c["regras"]}, acaso(c["semente"]))
        if "calha" in c:
            assert r == c["calha"], c["nome"]
        else:
            assert {"tipo": r.tipo, "quem": list(r.quem), "podem": list(r.podem)} == c["impossivel"], c["nome"]


def test_equipas_e_pares_usam_toda_a_gente():
    for n in range(2, 12):
        nomes = [str(i) for i in range(n)]
        p = grupos.pares(nomes)
        assert sorted(sum(p, [])) == sorted(nomes) and all(len(g) == 2 for g in p[:-1]) and len(p[-1]) == 2 + n % 2
        for k in range(2, n + 1):
            e = grupos.equipas(nomes, k)
            assert len(e) == k and sorted(sum(e, [])) == sorted(nomes) and max(map(len, e)) - min(map(len, e)) <= 1
    for mau in (1, 5):
        with pytest.raises(ValueError):
            grupos.equipas(["a", "b", "c", "d"], mau)


def test_amigo_secreto_nunca_a_si_proprio_nem_contra_as_regras():
    for _ in range(300):
        r = grupos.amigo_secreto(5, {(0, 1), (1, 0)})
        assert sorted(r) == list(range(5)) and all(i != j for i, j in enumerate(r)) and r[0] != 1 and r[1] != 0
    for mau in (2, grupos.MAX_AMIGO + 1):
        with pytest.raises(ValueError):
            grupos.amigo_secreto(mau)


def test_impossivel_coincide_com_a_forca_bruta():
    """Em todos os conjuntos de regras com 4 pessoas: explica exatamente quando não há nenhum sorteio, e a explicação é verdadeira."""
    arcos = [(i, j) for i in range(4) for j in range(4) if i != j]
    for mascara in range(1 << len(arcos)):
        proibidos = {a for k, a in enumerate(arcos) if mascara >> k & 1}
        ha = any(all(i != j and (i, j) not in proibidos for i, j in enumerate(p)) for p in permutations(range(4)))
        porque = grupos.impossivel(4, proibidos)
        assert (porque is None) == ha, proibidos
        if porque and porque.tipo == "grupo":
            assert len(porque.quem) > len(porque.podem)
            assert all((i, j) in proibidos or i == j or j in porque.podem for i in porque.quem for j in range(4))
