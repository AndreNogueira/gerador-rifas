"""#505: folhas ja picotadas. Os sitios confirmam-se lendo os PDFs gerados (onde caiu cada numero), nao pelas contas que os puseram la."""
import re
from pathlib import Path

import pytest

import core
from conftest import erro_de
from core import escolha_folha, galeria, i18n, picotadas
from core.motor import MM
from test_verso import _letras, _numeros

RAIZ = Path(__file__).resolve().parent.parent


@pytest.fixture(scope="module")
def prep():
    textos = galeria.Textos("Rifa", "Escola", ("Cabaz", "Bola"), "Sorteio a 20 de dezembro")
    return core.entradas.preparar_de_bytes(galeria.criar_template("natal", textos, "pt", "medio"), galeria.criar_algarismos())


def _com(prep, id_, x="", y=""):
    return escolha_folha.preparado_com_folha(prep, escolha_folha.escolher_folha(prep.info, "A4", "5", "", False, id_, x, y).disp)


@pytest.mark.parametrize("id_", picotadas.FORMATOS)
def test_formato_cabe_na_folha_e_fica_simetrico(id_):
    f = picotadas.FORMATOS[id_]
    W, H = f.pagina
    cartoes = f.cartoes()
    assert len(cartoes) == f.n
    direita = max(x for x, _ in cartoes) + f.largura * MM
    baixo = max(y for _, y in cartoes) + f.altura * MM
    assert direita <= W + 0.3 and baixo <= H + 0.3                       # o papel em pt e arredondado
    assert abs(W - direita - f.esquerda * MM) < 0.8 and abs(H - baixo - f.topo * MM) < 0.8


@pytest.mark.parametrize("id_", picotadas.FORMATOS)
def test_cada_rifa_fica_ao_meio_do_cartao(prep, id_):
    f = picotadas.FORMATOS[id_]
    d = _com(prep, id_).disp
    assert d.n == f.n and d.papel == f.papel and not d.marcas and d.escala > 0
    for (x, y), (px, py, rot) in zip(f.cartoes(), d.posicoes):
        cw, ch = d.celula.width * d.escala, d.celula.height * d.escala
        w, h = (ch, cw) if rot else (cw, ch)
        assert w <= f.largura * MM + 0.01 and h <= f.altura * MM + 0.01
        assert abs((px - x) - (f.largura * MM - w) / 2) < 0.01 and abs((py - y) - (f.altura * MM - h) / 2) < 0.01
    assert max(cw / (f.largura * MM), ch / (f.altura * MM)) > 0.99 or max(cw / (f.altura * MM), ch / (f.largura * MM)) > 0.99      # toca no cartao


def test_papel_margem_por_folha_e_marcas_nao_contam(prep):
    a = escolha_folha.escolher_folha(prep.info, "A4", "5", "", False, "a4-85x54").disp
    b = escolha_folha.escolher_folha(prep.info, "A3", "isto", "3", True, "a4-85x54").disp
    assert a == b


def _pontos(pdf, pagina):
    (larg, alt), letras = _letras(pdf, pagina)
    return larg, alt, sorted((n, x, y) for n, ps in _numeros(letras).items() for x, y in ps)


@pytest.mark.parametrize("id_", ["a4-85x54", "carta-140x43"])
def test_o_desvio_move_a_frente_e_o_verso_para_o_mesmo_lado(prep, id_):
    def pdf(x, y):
        return core.pdf_da_previa(_com(prep, id_, x, y), 1, 4, 100, verso="Regras no verso 0007")
    sem, com = pdf("", ""), pdf("2", "-1,5")
    for pagina in (0, 1):
        (_, a), (_, b) = _letras(sem, pagina), _letras(com, pagina)
        assert len(a) == len(b) > 10
        for (ca, xa, ya), (cb, xb, yb) in zip(a, b):
            if ca.strip():
                assert ca == cb and abs(xb - xa - 2 * MM) < 0.05 and abs(yb - ya + 1.5 * MM) < 0.05


def test_gerar_confirma_os_numeros_em_todas_as_paginas(prep, tmp_path):
    for id_ in picotadas.FORMATOS:
        tr = core.Trabalho(saida=tmp_path / id_, nome="r", inicio=1, fim=23, por_ficheiro=None, verso="Regras")
        r = core.gerar(tr, _com(prep, id_, "1", "1"))
        assert r[0].ok, r[0].erros
        assert r[0].paginas == 2 * -(-23 // picotadas.FORMATOS[id_].n)


def test_numeros_dentro_dos_cartoes(prep):
    f = picotadas.FORMATOS["a4-85x54"]
    _, _, pontos = _pontos(core.pdf_da_previa(_com(prep, f.id), 1, 4, 100), 0)
    assert len(pontos) == 2 * f.n
    for n, x, y in pontos:
        i = int(n) - 1
        cx, cy = f.cartoes()[i]
        assert cx < x < cx + f.largura * MM and cy < y < cy + f.altura * MM


@pytest.mark.parametrize("txt,valor", [("", 0), (" 1,5 ", 1.5), ("-10", -10), ("+2.25", 2.25), ("−3", -3)])
def test_ler_desvio(txt, valor):
    assert picotadas.ler_desvio(txt) == valor


@pytest.mark.parametrize("txt", ["10,5", "nan", "inf", "1e1", "1 000", "abc", "١"])
def test_ler_desvio_recusa(txt):
    assert erro_de(lambda: picotadas.ler_desvio(txt))[1] == "err_desvio"


def test_formato_desconhecido(prep):
    assert erro_de(lambda: escolha_folha.escolher_folha(prep.info, "A4", "5", "", False, "x"))[1] == "err_picotada"


def test_texto_da_folha(prep):
    for lg in i18n.LINGUAS:
        with i18n.com_lingua(lg):
            for id_, f in picotadas.FORMATOS.items():
                txt, aviso = escolha_folha.texto_da_folha(_com(prep, id_).disp, False)
                assert "{" not in txt and str(f.n) in txt and aviso == (f.topo == 0)
    with i18n.com_lingua("pt"):
        txt = escolha_folha.texto_da_folha(_com(prep, "carta-140x43").disp, False)[0]
        assert "139,7 × 43,2" in txt and "38 mm" in txt


@pytest.mark.parametrize("id_", picotadas.FORMATOS)
def test_pagina_de_teste(id_):
    f = picotadas.FORMATOS[id_]
    for lg in i18n.LINGUAS:
        pdf = picotadas.pagina_de_teste(id_, 1.5, -2.25, lg, verso=True)
        (larg, alt), letras = _letras(pdf, 0)
        assert (round(larg), round(alt)) == tuple(round(v) for v in f.pagina)
        assert _letras(pdf, 1)[1] == letras
        junto = "".join(c for c, *_ in letras)
        assert "1.5" in junto or "1,5" in junto or "1٫5" in junto
        assert len(re.findall(r"\+10", junto)) == 4


def test_pagina_de_teste_com_desvios_negativos():
    (_, _), letras = _letras(picotadas.pagina_de_teste("a4-85x54", -1.5, -10, "pt"), 0)
    junto = " ".join("".join(c for c, *_ in letras).split())
    assert "-1,5 mm à direita, -10 mm abaixo" in junto


def test_o_formato_vai_no_pedido_e_o_desvio_fica_na_impressora(tmp_path):
    from core import config, pedido_ficheiro
    campos = {"picotada": "a4-85x54", "desvio_x": "1", "modo": "varios"}
    lido = pedido_ficheiro.de_bytes(pedido_ficheiro.para_bytes(pedido_ficheiro.normalizar(campos)))
    assert lido["picotada"] == "a4-85x54" and "desvio_x" not in lido
    d = config.para_gravar("pt", "claro", "", "", "1", "2", "4", "300", "varios", "A4", "5", picotada="a4-85x54", desvio_x="1,5")
    assert {"picotada": "a4-85x54", "desvio_x": "1,5"}.items() <= config.preferencias(d).items() and "desvio_y" not in d
    assert "picotada" not in config.preferencias({"picotada": ["x"]})


def test_a_lista_do_site_e_a_do_motor():
    ts = (RAIZ / "src/web/frontend/src/formulario.ts").read_text(encoding="utf-8")
    lidos = re.findall(r'\{ id: "([^"]+)", w: ([\d.]+), h: ([\d.]+), n: (\d+), papel: "(\w+)", talao: (true|false) \}', ts)
    assert lidos == [(f.id, f"{picotadas.medida(f.largura):g}", f"{picotadas.medida(f.altura):g}", str(f.n), f.papel, "true" if f.talao else "false")
                     for f in picotadas.FORMATOS.values()]
