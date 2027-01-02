"""Testes de core.pedido: o pedido (campos de texto -> Trabalho) e o resumo. Logica que antes vivia em app.py (App._trabalho, _resumo)."""
from pathlib import Path

import pytest

import core
from core import pedido
from conftest import erro_de


def _campos(**kw):
    base = dict(saida="C:/x", nome=" Rifa ", inicio="1", fim="100", max_ficheiro="50", digitos="4", modo="varios")
    base.update(kw)
    return base


# ------------------------------------------------------------------ ler_inteiro
@pytest.mark.parametrize("txt, valor", [("5", 5), (" 12 ", 12), ("+5", 5), ("-3", -3), ("1_000", 1000), ("007", 7), ("\t9\n", 9)])
def test_ler_inteiro_aceita_o_que_o_int_aceita(txt, valor):
    assert pedido.ler_inteiro(txt, "De") == valor


@pytest.mark.parametrize("txt", ["", "  ", "1.0", "1,5", "abc", "1 2", "0x10", "٣٣٣x"])
def test_ler_inteiro_recusa_o_resto(txt):
    assert erro_de(pedido.ler_inteiro, txt, "De") == ("ErroRifas", "int_invalido", {"campo": "De"})


def test_ler_inteiro_aceita_algarismos_unicode():
    assert pedido.ler_inteiro("٣٣", "x") == 33        # quirk herdado do int(): digitos arabes tambem servem


# ------------------------------------------------------------------ inteiro_ou_nada (#436)
@pytest.mark.parametrize("txt, valor", [("5", 5), ("007", 7), ("9" * 12, 999_999_999_999), ("9" * 13, None), ("9" * 5000, None), ("", None), ("²", None), ("1²", None), ("٣", None),
                                        ("-1", None), ("+1", None), (" 1", None), ("1_0", None), ("1.0", None)])
def test_inteiro_ou_nada_so_aceita_algarismos_ascii_e_poucos(txt, valor):
    assert pedido.inteiro_ou_nada(txt) == valor


# ------------------------------------------------------------------ trabalho_de_campos
def test_trabalho_de_campos_varios():
    tr = pedido.trabalho_de_campos(**_campos())
    assert tr == core.Trabalho(saida=Path("C:/x"), nome="Rifa", inicio=1, fim=100, por_ficheiro=50, digitos=4)


def test_trabalho_de_campos_unico_ignora_o_maximo():
    tr = pedido.trabalho_de_campos(**_campos(modo="unico", max_ficheiro="lixo"))
    assert tr.por_ficheiro is None and (tr.inicio, tr.fim) == (1, 100)


def test_trabalho_de_campos_pasta_vazia_vira_path_vazio_e_nome_sem_espacos():
    tr = pedido.trabalho_de_campos(**_campos(saida="   ", nome="  A  B  "))
    assert tr.saida == Path("") and tr.nome == "A  B"
    # o nome NAO passa por nome_seguro aqui (so no validar/planear)
    assert pedido.trabalho_de_campos(**_campos(nome="a/b")).nome == "a/b"


@pytest.mark.parametrize("campos, rotulo", [
    (dict(inicio="x"), "De"),
    (dict(fim="x"), "Até"),
    (dict(max_ficheiro="x"), "Máximo de números por ficheiro"),
    (dict(digitos="x"), "Algarismos"),
])
def test_trabalho_de_campos_erro_com_o_rotulo_traduzido(campos, rotulo):
    e = erro_de(pedido.trabalho_de_campos, **_campos(**campos))
    assert e[:2] == ("ErroRifas", "int_invalido") and e[2]["campo"].startswith(rotulo)


def test_trabalho_de_campos_ordem_dos_erros():
    # o 1.o campo mal escrito (De, Ate, Maximo, Algarismos) e o que se reporta
    e = erro_de(pedido.trabalho_de_campos, **_campos(inicio="x", fim="y", max_ficheiro="z", digitos="w"))
    assert e[2]["campo"].startswith("De")
    e = erro_de(pedido.trabalho_de_campos, **_campos(fim="y", max_ficheiro="z", digitos="w"))
    assert e[2]["campo"].startswith("Até")
    e = erro_de(pedido.trabalho_de_campos, **_campos(max_ficheiro="z", digitos="w"))
    assert e[2]["campo"].startswith("Máximo")
    # no modo «unico» o maximo nem se le
    e = erro_de(pedido.trabalho_de_campos, **_campos(modo="unico", max_ficheiro="z", digitos="w"))
    assert e[2]["campo"].startswith("Algarismos")


def test_trabalho_de_campos_rotulo_muda_com_a_lingua():
    from core import i18n
    i18n.definir("en")
    e = erro_de(pedido.trabalho_de_campos, **_campos(inicio="x"))
    assert e[2]["campo"] == i18n.t("de") and e[2]["campo"] != "De"


# ------------------------------------------------------------------ rifas_por_pagina
def test_rifas_por_pagina(fx):
    info5 = core.analisar_template(fx("template_exemplo.pdf"))
    info1 = core.analisar_template(fx("template_exemplo_1_rifa.pdf"))
    assert pedido.rifas_por_pagina(None, None) == 1
    assert pedido.rifas_por_pagina(None, info5) == 5
    assert pedido.rifas_por_pagina(None, info1) == 1
    disp = core.disposicao_da_folha(info1, "A4", 5)
    assert pedido.rifas_por_pagina(disp, info1) == 5                 # a folha escolhida manda
    assert pedido.rifas_por_pagina(disp, None) == 5


# ------------------------------------------------------------------ resumo_do_pedido
def _tr(**kw):
    base = dict(saida=Path("x"), nome="n", inicio=1, fim=100, por_ficheiro=None, digitos=4)
    base.update(kw)
    return core.Trabalho(**base)


def test_resumo_ficheiro_unico():
    assert pedido.resumo_do_pedido(_tr(), 5, True) == ("100 números · 1 PDF com 20 páginas", False)
    assert pedido.resumo_do_pedido(_tr(fim=12), 5, True) == ("12 números · 1 PDF com 3 páginas", False)   # arredonda para cima


def test_resumo_varios_ficheiros():
    assert pedido.resumo_do_pedido(_tr(por_ficheiro=50), 5, True) == ("100 números · 2 PDFs · 20 páginas no total", False)
    assert pedido.resumo_do_pedido(_tr(fim=101, por_ficheiro=50), 1, True)[0] == "101 números · 3 PDFs · 101 páginas no total"


def test_resumo_aviso_de_multiplo_so_com_template():
    assert pedido.resumo_do_pedido(_tr(por_ficheiro=12), 5, True) == (
        "O máximo por ficheiro tem de ser múltiplo de 5.", True)
    # sem template carregado nao ha aviso (n vale 1 por defeito) e mostra-se o resumo normal
    assert pedido.resumo_do_pedido(_tr(por_ficheiro=12), 5, False) == ("100 números · 9 PDFs · 20 páginas no total", False)


def test_resumo_erros_e_a_ordem():
    assert erro_de(pedido.resumo_do_pedido, _tr(inicio=9, fim=1), 5, True) == ("ErroRifas", "err_intervalo", {})
    assert erro_de(pedido.resumo_do_pedido, _tr(por_ficheiro=0), 5, True) == ("ErroRifas", "err_max", {})
    assert erro_de(pedido.resumo_do_pedido, _tr(por_ficheiro=-1), 5, True) == ("ErroRifas", "err_max", {})
    # o intervalo e verificado antes do maximo por ficheiro
    assert erro_de(pedido.resumo_do_pedido, _tr(inicio=9, fim=1, por_ficheiro=0), 5, True)[1] == "err_intervalo"


def test_resumo_nao_chama_validar():
    # o resumo nao valida o nome nem inicio < 0: so o intervalo, os algarismos e o maximo
    texto, aviso = pedido.resumo_do_pedido(_tr(nome="", inicio=-5, fim=4), 5, True)
    assert texto == "10 números · 1 PDF com 2 páginas" and not aviso
    assert erro_de(core.validar, _tr(nome="", inicio=-5, fim=4), 5)[1] == "err_nome"


@pytest.mark.parametrize("digitos", [0, 13, 20])
def test_o_resumo_avisa_dos_algarismos_fora_dos_limites(digitos):
    assert erro_de(pedido.resumo_do_pedido, _tr(digitos=digitos), 5, True) == ("ErroRifas", "err_digitos", {"max": 12})


def test_resumo_um_numero_so():
    assert pedido.resumo_do_pedido(_tr(inicio=7, fim=7), 5, True)[0] == "1 número · 1 PDF com 1 página"
    assert pedido.resumo_do_pedido(_tr(inicio=7, fim=7, por_ficheiro=1), 1, False)[0] == "1 número · 1 PDF · 1 página no total"
    assert pedido.resumo_do_pedido(_tr(inicio=7, fim=7), 1, False, papel="A4")[0] == "1 número · 1 PDF com 1 folha de papel A4"


def test_resumo_no_singular_nas_outras_linguas():
    esperado = {"en": "1 number · 1 PDF with 1 page", "de": "1 Nummer · 1 PDF mit 1 Seite", "fr": "1 numéro · 1 PDF de 1 page", "ru": "Номера: 1 · 1 PDF · страницы: 1",
                "pt-br": "1 número · 1 PDF com 1 página", "ja": "1 個の番号 · 1 ページの PDF 1 つ"}
    for lg, texto in esperado.items():
        with core.i18n.com_lingua(lg):
            assert pedido.resumo_do_pedido(_tr(inicio=7, fim=7), 5, True)[0] == texto


# ------------------------------------------------------------------ B11.2: estimativa de folhas de papel
def test_resumo_com_papel_diz_folhas_em_vez_de_paginas():
    assert pedido.resumo_do_pedido(_tr(), 5, False, papel="A4") == ("100 números · 1 PDF com 20 folhas de papel A4", False)


def test_resumo_com_papel_e_varios_ficheiros():
    assert pedido.resumo_do_pedido(_tr(por_ficheiro=50), 5, False, papel="A4") == (
        "100 números · 2 PDFs · 20 folhas de papel A4 no total", False)


def test_resumo_sem_papel_mantem_paginas():
    # omitir `papel` (ou "") mantem exatamente o texto de antes do B11.2
    assert pedido.resumo_do_pedido(_tr(), 5, False, papel="") == pedido.resumo_do_pedido(_tr(), 5, False)


def test_resumo_aviso_de_multiplo_ignora_papel():
    # o aviso de multiplo so acontece com template, onde nao ha formato de papel escolhido
    assert pedido.resumo_do_pedido(_tr(por_ficheiro=12), 5, True, papel="A4") == (
        "O máximo por ficheiro tem de ser múltiplo de 5.", True)


# ------------------------------------------------------------------ #272: o erro diz a que campo pertence
@pytest.mark.parametrize("campos, onde", [
    (dict(inicio="abc"), "inicio"), (dict(fim=""), "fim"), (dict(max_ficheiro="x"), "max_ficheiro"), (dict(digitos="1.5"), "digitos"),
    (dict(prefixos="A1"), "prefixos"), (dict(saltar="treze"), "saltar")])
def test_trabalho_de_campos_diz_o_campo_do_erro(campos, onde):
    with pytest.raises(core.ErroRifas) as e:
        pedido.trabalho_de_campos(**_campos(**campos))
    assert e.value.onde == onde


@pytest.mark.parametrize("tr, onde", [
    (dict(inicio=9, fim=3), "fim"), (dict(inicio=1, fim=3, saltar=((1, 3),)), "saltar"), (dict(por_ficheiro=0), "max_ficheiro")])
def test_resumo_diz_o_campo_do_erro(tr, onde):
    with pytest.raises(core.ErroRifas) as e:
        pedido.resumo_do_pedido(_tr(**tr), 5, True)
    assert e.value.onde == onde


# ------------------------------------------------------------------ #369: quanto se angaria se tudo for vendido
@pytest.mark.parametrize("txt, lingua, preco", [
    ("1", "pt", "1,00 €"), ("1.500", "pt", "1500,00 €"), ("1.500", "en", "$1.50"), ("2,5 €", "pt", "2,50 €"), ("1 euro", "pt", "1,00 €"), ("£1", "en", "£1.00"),
    ("R$ 2", "pt", "2,00 R$"), ("2", "pt-br", "R$ 2,00"), ("$3", "pt", "3,00 $"), ("5000", "vi", "5.000 ₫"), ("1,005", "pt", "1,01 €")])
def test_ler_preco_na_moeda_e_no_formato_da_lingua(txt, lingua, preco):
    valor, m = pedido.ler_preco(txt, lingua)
    assert core.moeda.formatar(valor, m, lingua) == preco


@pytest.mark.parametrize("txt", ["", "  ", "0", "0,00 €", "0,001"])
def test_sem_preco_nao_ha_conta(txt):
    assert pedido.ler_preco(txt, "pt") is None


@pytest.mark.parametrize("txt", ["abc", "-1", "2x1", "1e3", "3 fichas", "99999999999", "9999999,999", "2abc", "1.5.0"])
def test_um_preco_que_nao_se_percebe_diz_o_campo_e_da_um_exemplo(txt):
    with pytest.raises(core.ErroRifas) as e:
        pedido.ler_preco(txt, "pt")
    assert e.value.onde == "preco" and "1,50 €" in e.value.em("pt")


def test_a_receita_conta_as_series_e_deixa_de_fora_os_saltados():
    tr = _tr(inicio=1, fim=1000, prefixos=("A-", "B-"), saltar=((13, 13), (101, 109)))
    assert pedido.texto_da_receita(tr, pedido.ler_preco("1,50", "pt"), "pt") == "1980 bilhetes a 1,50 € = 2970,00 € se vender todos."
    assert pedido.texto_da_receita(_tr(fim=30_000), pedido.ler_preco("0,10", "pt"), "pt") == "30 000 bilhetes a 0,10 € = 3000,00 € se vender todos."


def test_a_receita_pode_passar_do_maior_preco():
    """30 000 bilhetes a 50 000 dongs passam do teto de UM preco (`moeda.MAX_VALOR`), que e do cartaz e nao da soma."""
    assert "1.500.000.000 ₫" in pedido.texto_da_receita(_tr(fim=30_000), pedido.ler_preco("50000", "vi"), "vi")


def test_a_receita_diz_sempre_se_vender_todos_em_cada_lingua():
    for lg in core.i18n.LINGUAS:
        txt = pedido.texto_da_receita(_tr(), pedido.ler_preco("2", lg), lg)
        assert "{" not in txt and core.moeda.formatar(200_000, core.moeda.moeda_por_omissao(lg), lg) in txt
