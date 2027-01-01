"""#510: sortear nomes. Os casos são os mesmos que o browser corre (`nomesSorteio.casos.json`, em `nomesSorteio.test.ts`); o algoritmo é o dos números."""
import hashlib
import json
from pathlib import Path

import pytest

from conftest import erro_de
from core import i18n, sorteio, sorteio_nomes as sn

CASOS = json.loads((Path(__file__).parents[1] / "src/web/frontend/src/nomesSorteio.casos.json").read_text(encoding="utf-8"))
TURMA = ("Ana", "Bruno", "Carla", "Diogo", "Eva")


@pytest.mark.parametrize("c", CASOS, ids=[c["caso"] for c in CASOS])
def test_os_mesmos_casos_do_browser(c):
    a = sn.apurar(sn.ler(c["texto"]), c["todas"])
    assert (list(a.nomes), a.repetidos, list(a.exemplos), sn.impressao(a.nomes)) == (c["nomes"], c["repetidos"], c["exemplos"], c["impressao"])
    assert sn.ler(sn.canonica(a.nomes)) == list(a.nomes)                              # ler outra vez não muda nada
    if "quantos" in c:
        assert sn.sortear(a.nomes, c["quantos"], c["codigo"]) == c["posicoes"]


def test_sao_as_posicoes_do_sorteio_de_numeros_e_a_ordem_conta():
    nomes = [f"Pessoa {i}" for i in range(1, 101)]
    assert sn.sortear(nomes, 3, "semente-um") == sorteio.sortear(1, 100, 3, "semente-um") == [29, 38, 74]
    assert sn.pedido(nomes, " 3 ", "semente-um") == ["Pessoa 29", "Pessoa 38", "Pessoa 74"]
    assert sn.impressao(TURMA) != sn.impressao(TURMA[::-1])
    assert sn.impressao(TURMA) == hashlib.sha256("Ana\nBruno\nCarla\nDiogo\nEva\n".encode()).hexdigest()       # o que `sha256sum` dá


def test_tirar_quem_saiu_tira_tambem_as_repeticoes():
    assert sn.tirar(["Ana", "Rui", "ANA", "Eva"], ["ana"]) == ["Rui", "Eva"]


def test_meio_emoji_nao_parte_a_impressao_digital():
    assert sn.ler("Ana \ud83d") == ["Ana \ufffd"] and sn.impressao(sn.ler("Ana \ud83d"))


@pytest.mark.parametrize(("nomes", "quantos", "codigo", "chave"), [
    ((), "1", "s", "web_nomes_erro"), (TURMA, "6", "s", "web_nomes_erro"), (TURMA, "0", "s", "web_nomes_erro"), (TURMA, "a", "s", "web_nomes_erro"),
    (["x"] * (sn.MAX_NOMES + 1), "1", "s", "web_nomes_erro"), (TURMA, "1", " ", "web_sorteio_erro_semente"), (TURMA, "1", "x" * 201, "web_sorteio_erro_semente")])
def test_o_que_nao_serve_da_um_erro_traduzido(nomes, quantos, codigo, chave):
    assert erro_de(sn.pedido, nomes, quantos, codigo)[1] == chave


def test_o_resumo_avisa_dos_repetidos():
    with i18n.com_lingua("pt"):
        frases = sn.resumo(sn.apurar(["Ana", "Rui", "ana"]))
        assert sn.resumo(sn.apurar([])) == []
    assert frases[0] == "Nomes que entram no sorteio: 2" and frases[2].startswith("Nomes repetidos (1): ana.")


@pytest.mark.parametrize("lingua", list(i18n.TEXTOS))
def test_o_tutorial_e_a_pagina_citam_os_botoes_tal_como_la_estao(lingua):
    textos = i18n.TEXTOS[lingua]
    assert textos["web_nomes_nomes"] in textos["tut_f_nomes_b"] and textos["web_nomes_nomes"] in textos["web_sorteio_para"]
