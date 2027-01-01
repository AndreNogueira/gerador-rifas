"""Cartões de bingo (`core/bingo.py`, #513). Os casos de `bingo.casos.json` são os mesmos que o browser confere em `bingo.test.ts`: se mudarem, os cartões já
impressos deixam de se poder conferir."""
import io
import itertools
import json
import re
from pathlib import Path

import pytest
from pypdf import PdfReader

from core import bingo, i18n
from core.motor import ErroRifas

FICHEIRO = Path(__file__).parents[1] / "src/web/frontend/src/bingo.casos.json"
PALAVRAS = "\n".join(f"Palavra {i}" for i in range(1, 41))


def _pedido(tipo="75", palavras="", tamanho=5, **mais):
    return bingo.Bingo(tipo, palavras, tamanho, codigo=bingo.novo_codigo(tipo, tamanho, bingo.ler_palavras(palavras) if tipo == "palavras" else []), **mais)


def _erro(x):
    with pytest.raises(ErroRifas) as e:
        bingo.criar_pdf(x, "pt")
    return e.value


@pytest.mark.skipif(not FICHEIRO.exists(), reason="o código do frontend não está nesta cópia (imagem Docker de testes)")
def test_os_mesmos_cartoes_que_o_browser():
    for c in json.loads(FICHEIRO.read_text(encoding="utf-8")):
        palavras = bingo.ler_palavras(c["lista"])
        assert palavras == c["palavras"]
        assert bingo.codigo_de(c["tipo"], c["tamanho"], palavras, c["semente"]) == c["codigo"]
        assert bingo.semente_de(c["tipo"], c["tamanho"], palavras, c["codigo"].lower()) == c["semente"]
        assert bingo.maximo(c["tipo"], c["tamanho"], len(palavras)) == c["maximo"]
        todos = list(itertools.islice(bingo.cartoes(c["tipo"], c["tamanho"], len(palavras), c["semente"]), max(map(int, c["cartoes"]))))
        for n, cartao in c["cartoes"].items():
            assert todos[int(n) - 1] == cartao, (c["tipo"], n)


@pytest.mark.parametrize("tipo, tamanho, n", [("75", 5, 0), ("90", 5, 0), ("palavras", 5, 30), ("palavras", 4, 40)])
def test_nao_ha_cartoes_repetidos_na_mesma_encomenda(tipo, tamanho, n):
    todos = list(itertools.islice(bingo.cartoes(tipo, tamanho, n, "ABCDEF"), bingo.MAX_CARTOES))
    numeros = [frozenset(x for linha in c for x in linha if x) for c in todos]
    assert len(set(numeros)) == bingo.MAX_CARTOES and {len(s) for s in numeros} == {bingo.casas(tipo, tamanho)}


def test_mesmo_com_poucas_palavras_saem_todos_os_cartoes_possiveis_sem_repetir():
    assert bingo.maximo("palavras", 3, 9) == 9 and bingo.maximo("palavras", 3, 7) == 0
    todos = list(itertools.islice(bingo.cartoes("palavras", 3, 9, "ABCDEF"), 9))
    assert len({frozenset(x for linha in c for x in linha if x) for c in todos}) == 9


def test_as_regras_de_cada_cartao():
    for c in itertools.islice(bingo.cartoes("75", 5, 0, "ABCDEF"), 200):
        assert c[2][2] is None and sum(x is None for linha in c for x in linha) == 1
        assert all(15 * col < x <= 15 * (col + 1) for linha in c for col, x in enumerate(linha) if x)
    for c in itertools.islice(bingo.cartoes("90", 5, 0, "ABCDEF"), 200):
        assert [sum(x is not None for x in linha) for linha in c] == [5, 5, 5]
        for col in range(9):
            coluna = [linha[col] for linha in c if linha[col]]
            assert coluna and coluna == sorted(coluna) and all(min(x // 10, 8) == col for x in coluna)


@pytest.mark.parametrize("tipo, por_folha, paginas", [("75", 1, 13), ("75", 2, 7), ("90", 4, 4), ("palavras", 6, 3)])
def test_cada_cartao_leva_o_seu_numero_e_o_codigo(tipo, por_folha, paginas):
    x = _pedido(tipo, PALAVRAS, quantos=13, por_folha=por_folha, evento="Festa de São João")
    folhas = PdfReader(io.BytesIO(bingo.criar_pdf(x, "pt"))).pages
    texto = "\n".join(f.extract_text() for f in folhas)
    assert len(folhas) == paginas and texto.count(x.codigo) == 13 and texto.count("Festa de São João") == 13
    assert [int(n) for n in re.findall(r"Cartão n\.º (\d+)\b", texto)] == list(range(1, 14))
    assert len(PdfReader(io.BytesIO(bingo.criar_pdf(x, "pt", so_primeira=True))).pages) == 1
    assert "€" not in texto and bingo.criar_pdf(x, "hi").startswith(b"%PDF")


def test_o_que_nao_serve():
    assert _erro(_pedido(quantos=601)).chave == "err_bingo_quantos" and _erro(_pedido(quantos=0)).params == {"max": bingo.MAX_CARTOES}
    e = _erro(_pedido("palavras", "\n".join(f"p{i}" for i in range(25)), quantos=26))
    assert e.chave == "err_bingo_poucas" and e.params == {"n": 25, "max": 25}
    assert _erro(_pedido("palavras", "a\nb", quantos=1)).params == {"n": 2, "max": 0}
    assert _erro(_pedido("palavras", "\n".join(f"p{i}" for i in range(101)))).chave == "err_bingo_palavras"
    assert _erro(_pedido("palavras", PALAVRAS + "\n" + "x" * 31)).chave == "err_bingo_palavras"
    e = _erro(_pedido("palavras", PALAVRAS + "\nשלום"))
    assert e.chave == "err_crachas_letra" and e.params == {"linhas": "41"}
    assert _erro(_pedido(evento="שלום")).chave == "err_crachas_texto"
    assert _erro(bingo.Bingo(codigo="ABCD-EFGH")).chave == "err_bingo_codigo"
    outro = _pedido("90")
    assert _erro(bingo.Bingo("75", codigo=outro.codigo)).chave == "err_bingo_codigo"


@pytest.mark.parametrize("d", [None, [], {"palavras": 3}, {"tipo": []}, {"quantos": "30"}])
def test_tipos_errados_sao_um_erro_do_programa(d):
    with pytest.raises(ErroRifas):
        bingo.de_dict(d)


def test_o_aviso_da_autorizacao_existe_em_todas_as_linguas():
    avisos = {i18n.traduzir("web_bingo_aviso", lg) for lg in i18n.LINGUAS}
    assert len(avisos) == len(i18n.LINGUAS) and "autorização" in i18n.traduzir("web_bingo_aviso", "pt")
