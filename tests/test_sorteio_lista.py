"""#500: sortear só entre os números de uma lista. A leitura e a impressão digital têm os mesmos casos que o browser (`listaSorteio.casos.json`, que
`listaSorteio.test.ts` também corre); o algoritmo do sorteio não muda, e os vetores com lista estão também em `sorteador.test.ts`."""
import hashlib
import json
import re
from pathlib import Path

import pytest

from core import controlo, i18n, series, sorteio, sorteio_lista as sl
from test_sorteio import VETORES, VETORES_PREMIOS
from test_windows_extras import _tr

CASOS = json.loads((Path(__file__).parents[1] / "src/web/frontend/src/listaSorteio.casos.json").read_text(encoding="utf-8"))
PT = i18n.traduzir("web_csv_cabecalho", "pt")


def _par(a: sl.Aviso) -> list:
    return [a.n, list(a.exemplos)]


@pytest.mark.parametrize("caso", CASOS, ids=lambda c: c["nome"])
def test_casos_comuns_ao_browser(caso):
    esperado = caso["esperado"]
    if esperado == "erro":
        with pytest.raises(sl.ErroLista):
            sl.ler(caso["texto"], caso["cabecalho"], caso["coluna"], caso["linhas"])
        return
    x = sl.ler(caso["texto"], caso["cabecalho"], caso["coluna"], caso["linhas"])
    a = sl.apurar(x, caso["de"], caso["ate"], tuple(map(tuple, caso["excluir"])))
    assert {"colunas": [list(c) for c in x.colunas], "coluna": x.coluna, "todas": x.todas, "opcoes": [[o.id, o.valor, o.n] for o in x.opcoes],
            "linhas": x.linhas, "falta": x.falta, "series": list(x.series), "numeros": list(a.numeros), "repetidos": _par(a.repetidos),
            "fora": _par(a.fora), "ilegiveis": _par(a.ilegiveis), "impressao": sl.impressao(a.numeros)} == esperado


# ------------------------------------------------------------------ o sorteio
@pytest.mark.parametrize("args,esperado", VETORES)
def test_uma_lista_com_todos_os_numeros_da_o_mesmo_sorteio(args, esperado):
    de, ate, *_ = args
    assert sorteio.sortear(*args, lista=range(de, ate + 1)) == esperado
    assert sorteio.sortear(*args, lista=[*range(ate + 5, de - 5, -1), de, ate]) == esperado           # por ordem, sem repetidos e só no intervalo


@pytest.mark.parametrize("args,esperado", VETORES_PREMIOS)
def test_os_varios_premios_com_todos_os_numeros_na_lista_tambem(args, esperado):
    assert sorteio.sortear_premios(*args, lista=range(args[0], args[1] + 1)) == esperado


IMPARES = tuple(range(1, 5000, 2))
# os mesmos vetores estão em src/web/frontend/src/sorteador.test.ts
VETORES_LISTA = [
    ((1, 100, 3, "semente-um", (), (3, 14, 15, 92, 65, 35, 89, 79)), [65, 14, 79]),
    ((1, 5000, 5, "drand:5000000:abcdef", ((13, 13), (100, 2000)), IMPARES), [3723, 3879, 2497, 3901, 3477]),
]


@pytest.mark.parametrize("args,esperado", VETORES_LISTA)
def test_vetores_com_lista(args, esperado):
    assert sorteio.sortear(*args) == esperado
    de, ate, quantos, semente, excluir, lista = args
    fora = tuple((n, n) for n in range(de, ate + 1) if n not in set(lista))
    assert sorteio.sortear(de, ate, quantos, semente, (*excluir, *fora)) == esperado                  # o mesmo que saltar todos os outros


def test_varios_premios_so_com_a_lista_ate_a_esgotar():
    assert sorteio.sortear_premios(1, 100, ["a", "b", "c"], (), VETORES_LISTA[0][0][5]) == [3, 14, 35]   # também em sorteador.test.ts
    lista = (3, 14, 15)
    assert sorted(sorteio.sortear_premios(1, 100, ["a", "b", "c"], (), lista)) == [3, 14, 15]
    with pytest.raises(ValueError):
        sorteio.sortear_premios(1, 100, ["a", "b", "c", "d"], (), lista)
    for vazia in ((), (500,)):
        with pytest.raises(ValueError):
            sorteio.sortear(1, 100, 1, "s", (), vazia)


def test_os_saltos_numa_so_passagem_dao_o_mesmo_que_ver_um_a_um():
    saltos = ((50, 60), (1, 3), (55, 70), (2, 2), (90, 200))
    assert sorteio.numeros_possiveis(0, 100, saltos) == [n for n in range(101) if not any(a <= n <= b for a, b in saltos)]


# ------------------------------------------------------------------ a lista que nós próprios fazemos
@pytest.mark.parametrize("lingua", i18n.LINGUAS)
def test_a_nossa_lista_le_se_em_todas_as_linguas(lingua):
    tr = _tr(fim=200, saltar=((13, 13),))
    _, dados = controlo.exportar_csv(tr, series.bilhetes(tr), lingua)
    cabecalho = i18n.traduzir("web_csv_cabecalho", lingua)
    assert sl.ler(sl.texto_de_bytes(dados), cabecalho).falta == "linhas"                              # ninguém comprou: nunca entram todos em silêncio
    vendida = dados.decode("utf-8-sig").replace(";007;;;", ";007;Nome;;").replace(";014;;;", ";014;Nome;;")
    assert sl.ler(vendida, cabecalho).lidos == (7, 14)
    assert len(sl.ler(vendida, cabecalho, linhas="").lidos) == 199


@pytest.mark.parametrize("codificacao", ["utf-8", "utf-8-sig", "utf-16", "cp1252"])
def test_as_codificacoes_do_excel(codificacao):
    texto = sl.texto_de_bytes(f"{PT}\r\n;0001;João;;\r\n;0002;;;\r\n".encode(codificacao))
    assert sl.ler(texto, PT).lidos == (1,)


@pytest.mark.parametrize("dados", [b"PK\x03\x04\x00\x00", b"%PDF-1.7\n", b"1\n" * (sl.MAX_MB * 500_000 + 1)], ids=["xlsx", "pdf", "grande"])
def test_o_que_nao_e_uma_lista_e_um_erro(dados):
    with pytest.raises(sl.ErroLista):
        sl.texto_de_bytes(dados)


# ------------------------------------------------------------------ a impressão digital e a privacidade
def test_a_impressao_digital_e_o_sha256_do_ficheiro_so_numeros():
    assert sl.canonica([12, 3, 3, 7]) == "3\n7\n12\n"
    assert sl.impressao((12, 3, 7)) == hashlib.sha256(b"3\n7\n12\n").hexdigest()
    assert re.fullmatch(r"([0-9a-f]{8} ){7}[0-9a-f]{8}", sl.legivel(sl.impressao((3, 7, 12))))
    assert sl.ler(sl.canonica(IMPARES), PT).lidos == IMPARES                                          # o ficheiro volta a dar a mesma lista


def test_do_que_a_lista_tem_so_os_numeros_ficam():
    texto = f"{PT}\n;0001;Ana Exemplo;900000001;sim\n;0002;;;\n;0003;Rui Exemplo;rui@example.com;não\n"
    a = sl.apurar(sl.ler(texto, PT), 1, 100)
    assert sl.canonica(a.numeros) == "1\n3\n"
    assert not re.search(r"Exemplo|900000001|example", repr(a))
