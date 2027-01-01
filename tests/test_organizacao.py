"""Folhas de organização de uma festa (#515): presenças, tarefas e quem leva o quê, num PDF A4. Os textos dos testes são inventados."""
from __future__ import annotations

import json
from pathlib import Path

import pypdfium2 as pdfium
import pytest
from core import i18n, organizacao
from core.motor import ErroRifas

RAIZ = Path(__file__).resolve().parent.parent


def paginas(pdf: bytes) -> list[str]:
    doc = pdfium.PdfDocument(pdf)
    return [doc[i].get_textpage().get_text_range() for i in range(len(doc))]


def folha(tipo="tarefas", linhas=(), **k):
    return organizacao.Folha(tipo, linhas=tuple(tuple(li) for li in linhas), **k)


def test_os_exemplos_do_site_sao_os_mesmos_do_core():
    site = json.loads((RAIZ / "src/web/frontend/src/organizacao.json").read_text(encoding="utf-8"))
    assert {t: tuple(map(tuple, site[t])) for t in site} == organizacao.EXEMPLOS
    assert tuple(organizacao.EXEMPLOS) == organizacao.TIPOS == tuple(organizacao.COLUNAS)
    assert all(sum(mm for _, mm in c) == 180 for c in organizacao.COLUNAS.values())


@pytest.mark.parametrize("tipo", organizacao.TIPOS)
def test_em_branco_sai_uma_folha_sem_nada_do_que_se_escreveu(tipo):
    texto = paginas(organizacao.criar_pdf(folha(tipo, [("Segredo", "Pessoa Inventada", "9")], evento="Festa X", em_branco=True), "pt"))
    assert len(texto) == 1 and "Segredo" not in texto[0] and "Inventada" not in texto[0]
    assert i18n.traduzir(f"web_org_{tipo}", "pt") in texto[0]
    assert "Festa X" in texto[0]                                    # o nome da festa e a data não são linhas: ficam


@pytest.mark.parametrize("lingua", i18n.LINGUAS)
def test_os_exemplos_imprimem_em_todas_as_linguas_sem_cortar(lingua):
    for tipo in organizacao.TIPOS:
        linhas = organizacao.exemplos(tipo, lingua)
        pdf = organizacao.criar_pdf(folha(tipo, linhas), lingua)
        assert len(paginas(pdf)) == 1
        texto = "".join(paginas(pdf)[0].split())
        # em hindi os exemplos saem em inglês (o PDF não tem devanágari); nas outras línguas, tal e qual, letra a letra
        esperado = organizacao.exemplos(tipo, "en") if lingua == "hi" else linhas
        for linha in esperado:
            for celula in linha:
                assert "".join(celula.split()) in texto, (lingua, tipo, celula)


def test_um_texto_comprido_passa_a_varias_linhas_e_nao_se_corta():
    comprido = "Arranjar quem monte e desmonte o palco"                                   # várias palavras
    sem_espacos = "Q" * organizacao.MAX_CELULA                                            # uma palavra maior do que a coluna (um Q não aparece nos cabeçalhos)
    texto = "".join(paginas(organizacao.criar_pdf(folha(linhas=[(comprido, sem_espacos, sem_espacos)]), "de"))[0].split())
    assert "".join(comprido.split()) in texto and texto.count("Q") == 2 * len(sem_espacos)
    assert len(organizacao.partir(sem_espacos, False, 11, 100)) > 1


def test_muitas_linhas_passam_de_pagina_com_o_cabecalho_repetido_e_a_previa_e_so_a_primeira():
    x = folha(linhas=[(f"Tarefa {i}", "", "") for i in range(organizacao.MAX_LINHAS)])
    todas = paginas(organizacao.criar_pdf(x, "pt"))
    assert len(todas) > 1 and all("Até quando" in p for p in todas) and f"{len(todas)}/{len(todas)}" in todas[-1]
    assert "Tarefa 99" in todas[-1]
    assert len(paginas(organizacao.criar_pdf(x, "pt", so_primeira=True))) == 1


def test_letras_que_o_pdf_nao_tem_dizem_a_linha_e_nunca_o_texto():
    with pytest.raises(ErroRifas) as e:
        organizacao.criar_pdf(folha(linhas=[("a", "", ""), ("b", "שלום", "")]), "pt")
    assert e.value.chave == "err_org_letra" and e.value.params == {"linhas": "2"} and "שלום" not in str(e.value)


@pytest.mark.parametrize("d", [
    None, {"tipo": "outra"}, {"linhas": [["a", "b"]]}, {"linhas": [["a", "b", 3]]}, {"linhas": "abc"}, {"evento": 3},
    {"evento": "x" * 61}, {"data": "שלום"}, {"linhas": [["x" * 61, "", ""]]}, {"linhas": [["", "", ""]] * 101},
])
def test_dados_errados_dao_aviso(d):
    with pytest.raises(ErroRifas) as e:
        organizacao.criar_pdf(organizacao.de_dict(d), "pt")
    assert e.value.chave == "err_org_texto"
