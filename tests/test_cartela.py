"""A cartela de 100 números (`core/cartela.py`, #371): uma folha A4 com 100 quadrados onde cabe um nome escrito à mão, com o cabeçalho opcional que
nunca sai da folha, e o intervalo que o sorteio recebe."""
import io

import pytest
from pypdf import PdfReader

from core import cartela, i18n, sorteio
from core.motor import ErroRifas

CHEIA = {"titulo": "Rifa da Turma", "premio": "Cabaz de Natal", "preco": "1,50", "data": "Sábado, 19 de dezembro"}


def _pdf(d: dict, lingua: str = "pt") -> PdfReader:
    return PdfReader(io.BytesIO(cartela.criar_pdf(cartela.de_dict(d), lingua)))


def _palavras(d: dict, lingua: str = "pt") -> list[tuple[str, float, float]]:
    """(texto, x, y) de cada troço escrito na página."""
    saida = []
    _pdf(d, lingua).pages[0].extract_text(visitor_text=lambda t, cm, tm, *_: t.strip() and saida.append((t.strip(), tm[4], tm[5])))
    return saida


@pytest.mark.parametrize("inicio, primeiro, ultimo", [(0, "00", "99"), (1, "1", "100")])
def test_uma_folha_a4_com_os_100_numeros_uma_vez_cada(inicio, primeiro, ultimo):
    leitor = _pdf({"inicio": inicio})
    assert len(leitor.pages) == 1
    assert [round(float(v) * 25.4 / 72) for v in leitor.pages[0].mediabox[2:]] == [210, 297]
    escritos = leitor.pages[0].extract_text().split()
    esperados = cartela.numeros(cartela.Cartela(inicio=inicio))
    assert sorted(escritos) == sorted(esperados) and len(set(esperados)) == 100
    assert (esperados[0], esperados[-1]) == (primeiro, ultimo)


def test_cabe_um_nome_escrito_a_mao_em_cada_quadrado_e_a_grelha_fica_na_folha():
    livre = cartela.QUADRADO_A - cartela.FOLGA_NUMERO - cartela.LETRA_NUMERO * 0.73              # por baixo do número
    assert cartela.QUADRADO_L / cartela.MM >= 18 and livre / cartela.MM >= 20
    assert 2 * cartela.MARGEM + cartela.COLUNAS * cartela.QUADRADO_L <= cartela.LARGURA + 0.01
    assert 2 * cartela.MARGEM + cartela.LINHAS * cartela.QUADRADO_A < cartela.ALTURA


def test_o_cabecalho_leva_o_titulo_o_premio_o_preco_na_moeda_da_lingua_e_a_data():
    texto = _pdf(CHEIA).pages[0].extract_text()
    for trecho in ("Rifa da Turma", "Prémio:", "Cabaz de Natal", "Preço por número:", "1,50 €", "Data do sorteio:", "Sábado, 19 de dezembro"):
        assert trecho in texto
    so_titulo = _pdf({"titulo": "Rifa"}).pages[0].extract_text()
    assert "Rifa" in so_titulo and "Prémio" not in so_titulo and "Preço" not in so_titulo and "Data" not in so_titulo


@pytest.mark.parametrize("lingua, titulo", [("ru", "Лотерея школы"), ("el", "Λαχειοφόρος"), ("zh", "夏日抽奖"), ("ja", "夏祭りの抽選会"), ("ko", "여름 추첨"), ("vi", "Bốc thăm")])
def test_le_se_nas_letras_de_cada_lingua(lingua, titulo):
    texto = _pdf({"titulo": titulo, "premio": titulo, "preco": "5"}, lingua).pages[0].extract_text()
    assert texto.count(titulo) == 2 and i18n.traduzir("web_cartela_preco", lingua) in texto


def test_em_hindi_as_legendas_saem_em_ingles():
    assert "Price per number:" in _pdf({"preco": "50"}, "hi").pages[0].extract_text()


@pytest.mark.parametrize("letra", ["W", "夏", "Щ"])
def test_textos_no_limite_ficam_inteiros_e_entre_a_margem_e_a_grelha(letra):
    d = {"titulo": letra * cartela.MAX_TITULO, "premio": letra * cartela.MAX_PREMIO, "preco": "9999999,99", "data": letra * cartela.MAX_DATA}
    from reportlab.pdfbase.pdfmetrics import stringWidth
    from core import letras
    base_grelha = cartela.MARGEM + cartela.LINHAS * cartela.QUADRADO_A
    trocos = [t for t in _palavras(d) if t[2] > base_grelha]
    assert sum(t.count(letra) for t, *_ in trocos) == cartela.MAX_TITULO + cartela.MAX_PREMIO + cartela.MAX_DATA
    assert all(x >= cartela.MARGEM - 0.5 and y <= cartela.ALTURA - cartela.MARGEM for _, x, y in trocos)
    # e nenhuma linha passa da largura útil
    util = cartela.LARGURA - 2 * cartela.MARGEM
    for tamanho in (6.0, 14.0, 26.0):
        for linha in cartela._partir([(d["premio"], True, (0, 0, 0))], tamanho, util):
            assert sum(stringWidth(t, f, tamanho) for t, f, _ in linha) <= util + 0.01
    assert letras.em_falta(letra) == ""


@pytest.mark.parametrize("mudanca, chave", [
    ({"titulo": "x" * 61}, "err_cartela_texto"), ({"premio": "x" * 121}, "err_cartela_texto"), ({"data": "x" * 61}, "err_cartela_texto"),
    ({"titulo": "नमस्ते"}, "err_cartela_texto"), ({"premio": "🎁"}, "err_cartela_texto"), ({"titulo": 3}, "err_cartela_texto"),
    ({"inicio": 2}, "err_cartela_texto"), ({"inicio": True}, "err_cartela_texto"), ({"inicio": "0"}, "err_cartela_texto"),
    ({"preco": "barato"}, "web_calc_valor_invalido")])
def test_o_que_nao_serve_e_um_erro_com_chave(mudanca, chave):
    with pytest.raises(ErroRifas) as e:
        cartela.criar_pdf(cartela.de_dict({**CHEIA, **mudanca}), "pt")
    assert e.value.chave == chave


@pytest.mark.parametrize("inicio", cartela.INICIOS)
def test_o_sorteio_aceita_o_intervalo_da_cartela_e_todos_os_numeros_podem_sair(inicio):
    de, ate = cartela.intervalo(cartela.Cartela(inicio=inicio))
    assert (de, ate) == ((0, 99) if inicio == 0 else (1, 100))
    assert sorted(sorteio.pedido(str(de), str(ate), "100", "codigo publico")) == list(range(de, ate + 1))
