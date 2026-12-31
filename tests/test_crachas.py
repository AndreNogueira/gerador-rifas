"""Crachás, certificados e marcadores (`core/crachas.py`, #514)."""
import io

import pytest
from pypdf import PdfReader

from core import crachas, i18n
from core.motor import ErroRifas


def _paginas(x, lingua="pt"):
    return PdfReader(io.BytesIO(crachas.criar_pdf(x, lingua))).pages


def _erro(**campos):
    with pytest.raises(ErroRifas) as e:
        crachas.criar_pdf(crachas.Lista(**campos), "pt")
    return e.value


def test_as_linhas_vazias_saltam_se_e_contam_para_o_numero_da_linha():
    assert crachas.ler_nomes("\ufeff  Ana   Sá \r\n\r\nRui\tGomes\n") == [(1, "Ana Sá"), (3, "Rui Gomes")]
    assert crachas.ler_nomes("Jose\u0301") == [(1, "José")]                     # NFC: o acento solto junta-se à letra


@pytest.mark.parametrize("tipo, paginas, tamanho", [("cracha", 3, (210, 297)), ("certificado", 21, (297, 210)), ("mesa", 4, (210, 297))])
def test_uma_folha_a4_por_grupo_de_nomes(tipo, paginas, tamanho):
    x = crachas.Lista(tipo=tipo, nomes="\n".join(f"Pessoa {i}" for i in range(21)))
    pdf = _paginas(x)
    assert len(pdf) == paginas
    assert [round(float(v) / crachas.MM) for v in (pdf[0].mediabox.width, pdf[0].mediabox.height)] == list(tamanho)
    assert len(PdfReader(io.BytesIO(crachas.criar_pdf(x, "pt", so_primeira=True))).pages) == 1
    assert "Pessoa 20" in pdf[-1].extract_text()


def test_o_marcador_de_mesa_leva_o_nome_dos_dois_lados_e_o_certificado_a_frase_por_omissao():
    assert _paginas(crachas.Lista(tipo="mesa", nomes="Zé"))[0].extract_text().count("Zé") == 2
    texto = _paginas(crachas.Lista(tipo="certificado", nomes="Zé", data="24 de junho"))[0].extract_text()
    assert all(s in texto for s in ("Certificado", "Zé", "24 de junho", "Assinatura", i18n.traduzir("web_crachas_frase_padrao", "pt")))
    assert "Obrigado a todos" in _paginas(crachas.Lista(tipo="certificado", nomes="Zé", frase="Obrigado a todos"))[0].extract_text()
    assert "Certificate" in _paginas(crachas.Lista(tipo="certificado", nomes="Ana"), "hi")[0].extract_text()      # sem letra em hindi: em inglês


@pytest.mark.parametrize("nome", ["Ana", "Maria da Conceição Albuquerque de Vasconcelos e Sousa", "W" * 60, "王" * 60, "Ab " * 19 + "Abc"])
def test_um_nome_comprido_encolhe_e_cabe_sem_se_cortar(nome):
    from core import letras
    nome = " ".join(nome.split())[:60].strip()
    largura, altura = 82 * crachas.MM, 100.0
    linhas, tam = crachas.ajustar_nome(nome, largura, altura, 30)
    assert "".join(linhas).replace(" ", "") == nome.replace(" ", "") and len(linhas) <= 2
    assert all(letras.largura(t, True, tam) <= largura + 0.01 for t in linhas) and tam * (1 if len(linhas) == 1 else 2.3) <= altura + 0.01
    assert tam == 30 if nome == "Ana" else tam > 3


def test_os_erros_dizem_as_linhas_e_nunca_o_nome():
    e = _erro(nomes="Ana\n\nशर्मा\nשלום")
    assert e.chave == "err_crachas_letra" and e.params == {"linhas": "3, 4"}
    e = _erro(nomes="Ana\n" + "x" * 61)
    assert e.chave == "err_crachas_comprido" and e.params == {"linhas": "2", "max": 60} and "xxx" not in str(e)
    assert _erro(nomes="ש\n" * 20).params["linhas"] == "1, 2, 3, 4, 5, 6, 7, 8…"
    assert _erro(nomes="").chave == "err_crachas_vazia"
    assert _erro(nomes="a\n" * 301).chave == "err_crachas_muitos"
    assert _erro(nomes="Ana", evento="שלום").chave == "err_crachas_texto"
    assert _erro(nomes="Ana", tipo="outro").chave == "err_crachas_texto"


@pytest.mark.parametrize("d", [None, [], {"nomes": 3}, {"tipo": []}])
def test_tipos_errados_sao_um_erro_do_programa(d):
    with pytest.raises(ErroRifas):
        crachas.de_dict(d)
