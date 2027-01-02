"""M7: o sorteio verificavel (referencia em Python; o do browser tem os mesmos vetores em src/sorteio.test.ts)."""
import hashlib
from collections import Counter
from datetime import datetime

import pytest

from core import sorteio

# os mesmos vetores estao em src/web/frontend/src/sorteador.test.ts: se um mudar, o outro tem de mudar
VETORES = [
    ((1, 100, 3, "semente-um", ()), [29, 38, 74]),
    ((1, 1000, 5, "drand:5000000:abcdef", ()), [401, 161, 907, 932, 644]),
    ((0, 9, 10, "todos", ()), [5, 3, 9, 6, 1, 8, 2, 4, 0, 7]),
    ((1, 500, 4, "Lotaria 2026-12-24 12 34 45", ((13, 13), (100, 110))), [495, 382, 7, 329]),
    ((100, 199, 2, "açúcar ∑ 日本", ()), [109, 170]),
    ((1, 7, 1, "x", ((1, 6),)), [7]),
]


@pytest.mark.parametrize("args,esperado", VETORES)
def test_vetores_de_referencia(args, esperado):
    assert sorteio.sortear(*args) == esperado


def test_determinista_e_a_semente_sem_espacos_nas_pontas_e_a_mesma():
    a = sorteio.sortear(1, 1000, 5, "abc")
    assert a == sorteio.sortear(1, 1000, 5, "  abc \n") and a != sorteio.sortear(1, 1000, 5, "abd")


def test_sem_repeticoes_dentro_do_intervalo_e_sem_os_excluidos():
    for semente in ("a", "b", "c", "d"):
        r = sorteio.sortear(1, 50, 20, semente, ((10, 20),))
        assert len(set(r)) == 20 and all(1 <= n <= 50 and not 10 <= n <= 20 for n in r)
    assert sorted(sorteio.sortear(5, 14, 10, "todos")) == list(range(5, 15))         # sortear todos = uma permutacao


def test_mais_numeros_nao_mudam_os_primeiros_sorteados():
    # o i-esimo numero so depende dos anteriores: pedir mais premios nao muda os que ja saiam
    assert sorteio.sortear(1, 1000, 10, "s")[:3] == sorteio.sortear(1, 1000, 3, "s")


def test_sem_enviesamento_visivel():
    """O 1.o sorteado de 10 numeros, com 5 000 sementes diferentes: cada numero sai ~10 % das vezes."""
    contagem = Counter(sorteio.sortear(0, 9, 1, f"semente-{i}")[0] for i in range(5000))
    assert set(contagem) == set(range(10))
    assert all(400 <= v <= 600 for v in contagem.values()), contagem                  # +-20 % de 500: de sobra para um acaso honesto


def test_a_rejeicao_evita_o_enviesamento_com_intervalos_grandes():
    m = (1 << 63) + 12345                                                              # perto de 2^64/2: a rejeicao dispara muitas vezes
    for c in range(50):
        assert 0 <= sorteio._abaixo_de(m, b"s", c) < m
    # a mesma conta feita a mao, para o contador 0
    base = b"s"
    j = 0
    while True:
        x = int.from_bytes(hashlib.sha256(base + b":0:" + str(j).encode()).digest()[:8], "big")
        if x < (1 << 64) - ((1 << 64) % m):
            break
        j += 1
    assert sorteio._abaixo_de(m, base, 0) == x % m


@pytest.mark.parametrize("args", [
    (5, 1, 1, "s", ()), (1, 10, 0, "s", ()), (1, 10, 11, "s", ()), (1, 10, 1, "", ()), (1, 10, 1, "  ", ()), (1, 10, 1, "x" * 201, ()),
    (1, 10, 1, "s", ((1, 10),)), (1, sorteio.MAX_NUMEROS + 1, 1, "s", ()), (1, 500, sorteio.MAX_QUANTOS + 1, "s", ()),
])
def test_dados_que_nao_servem_sao_um_erro(args):
    with pytest.raises(ValueError):
        sorteio.sortear(*args)


# B11.5: varios premios independentes (cada um com a sua semente), sobre o mesmo lote; os mesmos vetores estao em
# src/web/frontend/src/sorteador.test.ts
VETORES_PREMIOS = [
    ((1, 100, ["a", "b", "c"]), [13, 81, 67]),
    ((1, 1000, ["drand:5000000:abcdef", "drand:5000001:ghijkl"]), [401, 327]),
    ((1, 500, ["Lotaria 2026-12-24 12 34 45", "Lotaria 2026-12-31 20 10 05"], ((13, 13), (100, 110))), [495, 249]),
    ((1, 7, ["x"]), [2]),
    ((1, 3, ["a", "b", "c"]), [1, 2, 3]),
]


@pytest.mark.parametrize("args,esperado", VETORES_PREMIOS)
def test_sortear_premios_vetores_de_referencia(args, esperado):
    assert sorteio.sortear_premios(*args) == esperado


def test_sortear_premios_e_o_primeiro_premio_sozinho():
    # o 1.o premio sorteia-se exatamente como um sorteio.sortear(..., 1, semente1, excluir) comum
    assert sorteio.sortear_premios(1, 100, ["a"]) == [sorteio.sortear(1, 100, 1, "a")[0]]


def test_sortear_premios_nunca_repete_um_numero_entre_premios():
    r = sorteio.sortear_premios(1, 10, [f"s{i}" for i in range(10)])
    assert len(set(r)) == 10 and sorted(r) == list(range(1, 11))


def test_sortear_premios_o_segundo_premio_exclui_o_primeiro():
    r = sorteio.sortear_premios(1, 100, ["a", "b"])
    assert r[1] == sorteio.sortear(1, 100, 1, "b", ((r[0], r[0]),))[0]


@pytest.mark.parametrize("args", [
    (1, 10, []), (1, 10, ["s"] * (sorteio.MAX_PREMIOS + 1)), (1, 1, ["a", "b"]), (1, 10, ["s", ""]), (1, 10, ["s", "x" * 201]),
])
def test_sortear_premios_dados_que_nao_servem_sao_um_erro(args):
    with pytest.raises(ValueError):
        sorteio.sortear_premios(*args)


# #615: a ronda anunciada (os mesmos casos em src/web/frontend/src/drand.test.ts)
@pytest.mark.parametrize("momento,ronda", [(1595431050, 1), (1595431051, 2), (1595431080, 2), (1595431081, 3), (1798923600, 6783086), (0, 1)])
def test_ronda_do_drand_e_a_primeira_publicada_a_partir_da_hora(momento, ronda):
    assert sorteio.ronda_do_drand(momento) == ronda
    assert sorteio.hora_da_ronda(ronda) >= momento


def test_ronda_anunciada_aceita_numero_ou_data_e_hora():
    assert sorteio.ronda_anunciada("  ") is None
    assert sorteio.ronda_anunciada("12345") == 12345
    local = datetime(2027, 1, 2, 21, 0).timestamp()
    assert sorteio.ronda_anunciada("2027-01-02 21:00") == sorteio.ronda_do_drand(local)
    for mau in ("0", "amanhã", "2027-13-01 10:00"):
        with pytest.raises(ValueError):
            sorteio.ronda_anunciada(mau)
