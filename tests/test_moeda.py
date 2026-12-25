"""`core/moeda.py`: valores em inteiros (milésimos), a moeda do país, a escrita de cada língua, a leitura tolerante e a moeda inventada."""
import re
from pathlib import Path

import pytest
from core import i18n, letras, moeda
from core.moeda import ErroMoeda, MoedaInventada, formatar, valor_de_texto


@pytest.mark.parametrize("texto, lingua, esperado", [
    ("1,5", "pt", 1500), ("1.5", "en", 1500), ("1,50", "pt", 1500), ("0,10", "pt", 100), ("0.1", "en", 100), (".5", "en", 500), (",5", "pt", 500),
    ("€ 1 234,50", "pt", 1_234_500), ("1.234,50", "pt", 1_234_500), ("1,234.50", "en", 1_234_500), ("R$ 12,90", "pt-br", 12_900),
    ("1.500", "pt", 1_500_000), ("1.500", "id", 1_500_000), ("1,500", "en", 1_500_000), ("1.500", "en", 1500), ("1,500", "pt", 1500),
    ("1.234.567", "pt", 1_234_567_000), ("3", "pt", 3000), ("0", "pt", 0), ("  2 ", "en", 2000), ("2 fichas", "pt", 2000), ("1,5 €", "fr", 1500),
    ("0,005", "pt", 5), ("0,0004", "pt", 0), ("1,2345", "pt", 1235),            # meio para cima nos milésimos
])
def test_valor_de_texto(texto, lingua, esperado):
    assert valor_de_texto(texto, lingua) == esperado


@pytest.mark.parametrize("texto", ["", "   ", "abc", "-1", "€", ".", ",", "1,2,3x?-", "99999999999", None])
def test_o_que_nao_e_preco_da_none(texto):
    assert valor_de_texto(texto or "", "pt") is None


# os mesmos casos de `rentabilidade.test.ts` (`lerDinheiro`, em cêntimos): se um mudar, o outro tem de mudar
@pytest.mark.parametrize("texto, lingua, centimos", [
    ("1.000", "pt", 100_000), ("1.000,50", "pt", 100_050), ("1 000", "pt", 100_000), ("1\u00a0000,50\u00a0€", "fr", 100_050), ("1\u202f000,50\u00a0€", "fr", 100_050),
    ("2 €", "pt", 200), ("€2.50", "en", 250), ("R$ 1.500,00", "pt-br", 150_000), ("1,000", "en", 100_000), ("1,000.5", "en", 100_050), ("1.500", "en", 150), ("1,500", "de", 150),
    ("1.500", "de", 150_000), ("1'500.00", "de", 150_000), ("1’500.00", "de", 150_000), ("1,00,000", "hi", 10_000_000), ("1,00,000.50", "hi", 10_000_050), ("1.234.567", "pt", 123_456_700),
    ("1,5", "pt", 150), ("1.50", "pt", 150), ("1,5", "en", 150), ("0.500", "pt", 50), ("0,500", "en", 50), (".500", "pt", 50), (",5", "pt", 50), ("12.", "en", 1200),
    ("2 euros", "pt", 200), ("2euros", "pt", 200), ("US$ 5", "en", 500), ("5 Ft", "hu", 500), ("1500Kč", "cs", 150_000), ("2 zl", "pl", 200), ("5 eur", "pt", 500), ("1500円", "ja", 150_000),
    # as abreviaturas correntes, com ou sem ponto; depois de um código o ponto é o decimal
    ("50.000đ", "vi", 5_000_000), ("50.000 VNĐ", "vi", 5_000_000), ("50.000₫", "vi", 5_000_000), ("5грн", "uk", 500), ("5 грн.", "uk", 500), ("150руб.", "ru", 15_000), ("150 р.", "ru", 15_000), ("1 500,50руб", "ru", 150_050), ("15kc", "cs", 1_500), ("15 Kč.", "cs", 1_500), ("50TL", "tr", 5_000),
    ("5zł", "pl", 500), ("2,50ευρώ", "el", 250), ("5kr.", "sv", 500), ("kr. 5", "sv", 500), ("Rs.500", "hi", 50_000), ("500रु", "hi", 50_000), ("Rp.50.000", "id", 5_000_000), ("S/.5", "es", 500), ("Fr. 5", "de", 500), ("EUR .50", "en", 50), ("EUR.50", "en", 50),
])
def test_o_mesmo_texto_vale_o_mesmo_que_na_calculadora(texto, lingua, centimos):
    assert valor_de_texto(texto, lingua) == centimos * 10


@pytest.mark.parametrize("texto", ["2abc", "abc2", "2x1", "2x", "abc", "-5", "2 ou 3", "1.5.0", "1,2,3", "2 5", "1500.000", "1.000,5,0", "0.500.000", "1.50.000,5", "€", "1e3", ".", "5 %", "2²", "1" * 5000])
def test_o_que_esta_mal_escrito_nao_se_adivinha(texto):
    """#393: um engano não pode sair impresso com outro valor."""
    assert valor_de_texto(texto, "pt") is None


@pytest.mark.parametrize("texto, esperado", [
    ("2 fichas", 2000), ("fichas 2", 2000), ("1.500 fichas verdes", 1_500_000), ("2 жетони", 2000), ("3 चिप", 3000), ("S/. 5", 5000), ("2fichas", None), ("2 fichas 3", None), ("२,५", 2500)])
def test_o_nome_da_moeda_inventada_aceita_se_separado_por_um_espaco(texto, esperado):
    assert valor_de_texto(texto, "pt") == esperado


def test_o_que_se_formata_le_se_de_volta_em_todas_as_linguas_e_moedas():
    for lg in i18n.LINGUAS:
        for m in moeda.MOEDAS.values():
            valor = 1_234_567_000 if m.decimais == 0 else 1_234_567_500
            escrito = formatar(valor, m, lg)
            assert valor_de_texto(escrito, lg) == valor, (lg, m.codigo, escrito)


def test_nunca_se_usa_float_nos_valores():
    assert valor_de_texto("0,10", "pt") + valor_de_texto("0,20", "pt") == valor_de_texto("0,30", "pt") == 300     # 0,1 + 0,2 em float dava 0,30000000000000004
    assert isinstance(valor_de_texto("1,5", "pt"), int) and isinstance(moeda.numero(1500, 2, "pt"), str)


@pytest.mark.parametrize("valor, cod, lingua, esperado", [
    (1500, "EUR", "pt", "1,50 €"), (1500, "EUR", "en", "€1.50"), (1500, "EUR", "de", "1,50 €"), (1500, "EUR", "fr", "1,50 €"), (1500, "EUR", "nl", "€ 1,50"),
    (1500, "BRL", "pt-br", "R$ 1,50"), (12_900, "BRL", "pt-br", "R$ 12,90"), (1_234_500, "BRL", "pt-br", "R$ 1.234,50"), (1_234_500, "EUR", "pt", "1234,50 €"), (12_345_500, "EUR", "pt", "12 345,50 €"),
    (1500, "USD", "en", "$1.50"), (1500, "GBP", "en", "£1.50"), (1500, "CHF", "de", "1,50 CHF"), (1500, "CHF", "en", "CHF 1.50"),
    (1500, "PLN", "pl", "1,50 zł"), (1500, "CZK", "cs", "1,50 Kč"), (1500, "SEK", "sv", "1,50 kr"), (1500, "RON", "ro", "1,50 lei"),
    (1500, "RUB", "ru", "1,50 ₽"), (1500, "TRY", "tr", "₺1,50"), (1500, "UAH", "uk", "1,50 ₴"),
    (1500, "JPY", "ja", "¥2"), (150_000, "JPY", "ja", "¥150"), (1_500_000, "KRW", "ko", "₩1,500"), (1500, "INR", "hi", "₹1.50"), (1500, "CNY", "zh", "¥1.50"),
    (1_500_000, "IDR", "id", "Rp1.500"), (1_500_000, "VND", "vi", "1.500 ₫"), (1500, "EUR", "xx", "€1.50"),
    (0, "EUR", "pt", "0,00 €"), (5, "EUR", "pt", "0,01 €"), (4, "EUR", "pt", "0,00 €"), (995, "EUR", "pt", "1,00 €"), (999, "EUR", "pt", "1,00 €"), (1000, "EUR", "en", "€1.00"),
])
def test_formatar(valor, cod, lingua, esperado):
    assert formatar(valor, moeda.MOEDAS[cod], lingua) == esperado


def test_a_moeda_inventada_escreve_se_antes_ou_depois_com_as_casas_que_se_escolhem():
    fichas = moeda.validar_inventada(MoedaInventada("fichas"))
    assert formatar(3000, fichas, "pt") == "3 fichas" and formatar(1500, MoedaInventada("fichas", False, 1), "pt") == "1,5 fichas"
    assert formatar(2000, MoedaInventada("Tostões", True, 0), "pt") == "Tostões 2" and formatar(2500, MoedaInventada("tokens", False, 2), "en") == "2.50 tokens"
    assert formatar(1_234_000, MoedaInventada("bolotas"), "pt-br") == "1.234 bolotas"


@pytest.mark.parametrize("m", [MoedaInventada(""), MoedaInventada("   "), MoedaInventada("x" * 15), MoedaInventada("fichas2"), MoedaInventada("a\x01b"), MoedaInventada("fichas", False, 3),
                               MoedaInventada("चिप")])
def test_a_moeda_inventada_invalida_recusa_se(m):
    with pytest.raises(ErroMoeda):
        moeda.validar_inventada(m)


def test_a_moeda_inventada_valida_arruma_os_espacos_e_aceita_letras_de_varias_linguas():
    assert moeda.validar_inventada(MoedaInventada("  fichas   verdes ")).nome == "fichas verdes"
    for nome in ("жетони", "φύλλα", "筹码", "チップ", "칩", "żetony", "fişe", "tokens"):
        assert moeda.validar_inventada(MoedaInventada(nome)).nome == nome


def test_cada_pais_tem_uma_moeda_conhecida_e_cada_lingua_um_pais_com_moeda():
    assert all(c in moeda.MOEDAS for c in moeda.PAIS_MOEDA.values())
    for lg in i18n.LINGUAS:
        pais = moeda.pais_por_omissao(lg)
        assert moeda.moeda_do_pais(pais) is not None and pais == moeda.PAIS_DA_LINGUA[lg], lg
        assert lg in moeda.CONVENCOES, lg
    assert moeda.moeda_por_omissao("pt").codigo == "EUR" and moeda.moeda_por_omissao("pt-br").codigo == "BRL" and moeda.moeda_por_omissao("en").codigo == "USD"
    assert moeda.moeda_por_omissao("pl").codigo == "PLN" and moeda.moeda_por_omissao("ja").codigo == "JPY" and moeda.moeda_por_omissao("xx").codigo == "USD"


def test_moeda_por_pais_e_nao_so_por_lingua():
    assert moeda.moeda_do_pais("br").codigo == "BRL" and moeda.moeda_do_pais("MX").codigo == "MXN" and moeda.moeda_do_pais("gb").codigo == "GBP"
    assert moeda.moeda_do_pais("AO").codigo == "AOA" and moeda.moeda_do_pais("MZ").codigo == "MZN" and moeda.moeda_do_pais("CV").codigo == "CVE"
    assert moeda.moeda_do_pais("CH").codigo == "CHF" and moeda.moeda_do_pais("XX") is None and moeda.moeda_do_pais("") is None
    assert moeda.moeda_de_codigo("eur").simbolo == "€"
    with pytest.raises(ErroMoeda):
        moeda.moeda_de_codigo("XYZ")


def test_todos_os_simbolos_tem_letra_no_pdf():
    for m in moeda.MOEDAS.values():
        assert not letras.em_falta(m.simbolo), (m.codigo, m.simbolo)
    for lg in i18n.LINGUAS:                                         # e os números formatados em todas as línguas (separadores incluídos)
        for m in moeda.MOEDAS.values():
            assert not letras.em_falta(formatar(1_234_560, m, lg)), (lg, m.codigo)


def test_fora_dos_limites_levanta_erro():
    with pytest.raises(ErroMoeda):
        formatar(-1, moeda.MOEDAS["EUR"], "pt")
    with pytest.raises(ErroMoeda):
        formatar(moeda.MAX_VALOR + 1, moeda.MOEDAS["EUR"], "pt")


def test_a_calculadora_do_site_usa_as_mesmas_linguas_com_ponto_decimal():
    """`rentabilidade.ts` tem a sua lista (corre no browser): se uma mudar, a outra tem de mudar. O teste está aqui porque o do frontend não vê o `core` na imagem Docker."""
    codigo = (Path(__file__).parents[1] / "src/web/frontend/src/rentabilidade.ts").read_text(encoding="utf-8")
    lista = re.search(r"DECIMAL_COM_PONTO[^=]*= new Set\(\[([^\]]*)\]\)", codigo).group(1)
    assert set(re.findall(r'"([a-z-]+)"', lista)) == {lg for lg, c in moeda.CONVENCOES.items() if c.decimal == "."}


def test_a_calculadora_do_site_conhece_as_mesmas_moedas():
    codigo = (Path(__file__).parents[1] / "src/web/frontend/src/rentabilidade.ts").read_text(encoding="utf-8")
    lista = set(re.search(r'MOEDAS_ESCRITAS =\s*"([^"]*)"', codigo).group(1).split())
    assert lista == set(moeda.ESCRITAS)


@pytest.mark.parametrize("texto, codigo", [("50.000đ", "VND"), ("5 грн.", "UAH"), ("150руб", "RUB"), ("15 kc", "CZK"), ("50TL", "TRY"), ("2 ευρώ", "EUR"), ("Rs. 500", "INR"), ("S/. 5", "PEN"),
                                           ("5 zl", "PLN"), ("Fr. 5", "CHF"), ("1500円", "JPY"), ("5 fichas", None)])
def test_a_abreviatura_diz_a_moeda(texto, codigo):
    m = moeda.moeda_escrita(texto, "pt")
    assert (m and m.codigo) == codigo
