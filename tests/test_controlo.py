"""M2: o CSV da lista e a folha de controlo de vendas (PDF), sem web."""
import io
import time
from pathlib import Path

import pypdfium2 as pdfium
import pytest
from pypdf import PdfReader

import core
from core import controlo, series


def _t(**kw):
    kw.setdefault("saida", Path("out"))
    kw.setdefault("nome", "R")
    return core.Trabalho(**kw)


# ------------------------------------------------------------------ os bilhetes
def test_bilhetes_sem_prefixo_com_prefixo_e_com_series():
    assert series.bilhetes(_t(inicio=1, fim=3, digitos=3)) == [("", "001"), ("", "002"), ("", "003")]
    assert series.bilhetes(_t(inicio=1, fim=2, digitos=2, prefixos=("A-",))) == [("A", "A-01"), ("A", "A-02")]
    assert series.bilhetes(_t(inicio=1, fim=3, digitos=2, prefixos=("A-", "B-"), saltar=((2, 2),))) == [
        ("A", "A-01"), ("A", "A-03"), ("B", "B-01"), ("B", "B-03")]
    assert series.bilhetes(_t(inicio=1, fim=12000, digitos=2))[-1] == ("", "12000")        # a largura cresce com o fim


# ------------------------------------------------------------------ CSV
def test_csv_utf8_com_bom_ponto_e_virgula_e_colunas_em_branco():
    dados = controlo.csv_da_lista([("A", "A-0001"), ("B", "B-0001")], ("Série", "Número", "Nome", "Contacto", "Pago"))
    assert dados.startswith("﻿".encode())
    linhas = dados.decode("utf-8-sig").split("\r\n")
    assert linhas == ["Série;Número;Nome;Contacto;Pago", "A;A-0001;;;", "B;B-0001;;;", ""]


def test_csv_nao_deixa_o_prefixo_virar_formula():
    linhas = controlo.csv_da_lista([("", "-X0001"), ("", "=1+1"), ("", "0001")], ("a", "b", "c", "d", "e")).decode("utf-8-sig").split("\r\n")
    assert linhas[1].startswith(";'-X0001") and linhas[2].startswith(";'=1+1") and linhas[3].startswith(";0001")


def test_csv_de_30000_bilhetes_e_rapido():
    t0 = time.perf_counter()
    dados = controlo.csv_da_lista([("", f"{i:05d}") for i in range(1, 30001)], ("a", "b", "c", "d", "e"))
    assert dados.count(b"\r\n") == 30001 and time.perf_counter() - t0 < 2


# ------------------------------------------------------------------ texto_cabe
def test_texto_cabe_na_helvetica_so_com_letras_do_windows_ocidental():
    assert controlo.texto_cabe("Série Número Contacto Pagó ñ ç") and controlo.texto_cabe("")
    assert not controlo.texto_cabe("Σειρά") and not controlo.texto_cabe("系列") and not controlo.texto_cabe("Zapłacono") and not controlo.texto_cabe("Číslo")


# ------------------------------------------------------------------ folha de controlo
def _textos(pdf: bytes) -> list:
    doc = pdfium.PdfDocument(io.BytesIO(pdf))
    try:
        saida = []
        for pg in doc:
            tp = pg.get_textpage()
            saida.append(tp.get_text_range())
            tp.close()
        return saida
    finally:
        doc.close()


def test_folha_com_o_titulo_cabecalhos_numeros_e_paginas():
    nums = [f"A-{i:04d}" for i in range(1, 76)]                                        # 75 -> 3 paginas de 36 (36 + 36 + 3)
    pdf = controlo.folha_de_controlo("Rifa de Natal: Controlo", nums, ("Número", "Nome", "Contacto", "Pago"))
    paginas = _textos(pdf)
    assert len(paginas) == 3
    p1, p2, p3 = paginas
    assert "Rifa de Natal: Controlo" in p1 and "1 / 3" in p1 and "3 / 3" in p3
    for cab in ("Número", "Nome", "Contacto", "Pago"):
        assert cab in p1 and cab in p3
    assert "A-0001" in p1 and "A-0036" in p1 and "A-0037" not in p1 and "A-0037" in p2 and "A-0075" in p3 and "A-0076" not in p3
    doc = pdfium.PdfDocument(io.BytesIO(pdf))
    try:
        assert [round(v) for v in doc[0].get_size()] == [595, 842]                       # A4
    finally:
        doc.close()


def test_folha_vazia_tem_uma_pagina_e_o_texto_perigoso_nao_parte_o_pdf():
    assert len(_textos(controlo.folha_de_controlo("x", [], ("a", "b", "c", "d")))) == 1
    pdf = controlo.folha_de_controlo("Rifa (2026) \\ 系列", ["A)-1", "(B"], ("N", "Nome", "C", "P"))   # parenteses, barra e chines
    texto = _textos(pdf)[0]
    assert "Rifa (2026) \\ 系列" in texto and "A)-1" in texto and "(B" in texto and "?" not in texto


def test_folha_de_30000_bilhetes_e_rapida_e_tem_834_paginas():
    t0 = time.perf_counter()
    pdf = controlo.folha_de_controlo("T", [f"{i:05d}" for i in range(1, 30001)], ("N", "Nome", "C", "P"))
    doc = pdfium.PdfDocument(io.BytesIO(pdf))
    try:
        assert len(doc) == 834 and time.perf_counter() - t0 < 15                         # 30 000 / 36 = 833,3
    finally:
        doc.close()


# ------------------------------------------------------------------ nomes e línguas fora da Europa Ocidental (#425)
def _folha(nome: str, lingua: str = "pt", n: int = 40) -> tuple[bytes, list]:
    """(PDF, texto de cada página lido pelo pypdf)."""
    pdf = controlo.exportar_folha(_t(nome=nome), [("", f"{i:05d}") for i in range(1, n + 1)], lingua)[1]
    return pdf, [p.extract_text() for p in PdfReader(io.BytesIO(pdf)).pages]


@pytest.mark.parametrize("lingua, titulo", [
    ("pt", "Лотерея Łódź: Controlo de vendas"), ("ru", "Новогодняя лотерея: Контроль продаж"), ("pl", "Loteria Żółć: Kontrola sprzedaży"),
    ("cs", "Příšerně žluťoučký kůň: Kontrola prodeje"), ("ja", "夏祭り抽選会: 販売管理表"), ("pt", "夏祭り抽選会: Controlo de vendas"),
    ("vi", "축제 복권: Phiếu kiểm soát bán vé"), ("el", "Λαχείο: Έλεγχος πωλήσεων"), ("ru", "Rifa: Контроль продаж")])
def test_o_nome_e_a_lingua_saem_com_as_suas_letras_em_todas_as_paginas(lingua, titulo):
    pdf, paginas = _folha(titulo.split(":")[0], lingua)
    lido = _textos(pdf)                                            # e também pelo PDFium
    assert len(paginas) == len(lido) == 2
    for texto in (*paginas, *lido):
        assert titulo in texto and "?" not in texto


@pytest.mark.parametrize("lingua", core.i18n.LINGUAS)
def test_a_folha_sai_na_lingua_da_pessoa_e_so_em_ingles_se_nao_houver_letra(lingua):
    _pdf, (texto,) = _folha("Łódź", lingua, 3)
    usada = "en" if lingua == "hi" else lingua
    for chave in core.i18n.traduzir("web_csv_cabecalho", usada).split(";")[1:]:
        assert chave in texto
    assert f"Łódź: {core.i18n.traduzir('web_folha_titulo', usada)}" in texto and "?" not in texto


@pytest.mark.parametrize("nome", ["दिवाली", "يانصيب", "הגרלה", "Rifa दिवाली", "🎉"])
def test_um_nome_sem_letra_fica_fora_do_titulo(nome):
    _pdf, (texto,) = _folha(nome, "pt", 3)
    assert texto.startswith("Controlo de vendas") and "?" not in texto


@pytest.mark.parametrize("nome, escrito", [
    ("Festa 🎉 2️⃣", "Festa 2"), ("Ło\u0301dz\u0301", "Łódź"), ("Festa\tde\x00 Verão", "Festa de Verão"), ("Quem ganha?", "Quem ganha?")])
def test_os_emojis_saem_do_nome_e_o_ponto_de_interrogacao_da_pessoa_fica(nome, escrito):
    _pdf, (texto,) = _folha(nome, "pt", 3)
    assert f"{escrito}: Controlo de vendas" in texto


@pytest.mark.parametrize("nome, lingua", [("W" * 200, "pt"), ("Ж" * 200, "ru"), ("抽" * 200, "ja"), ("Associação de Moradores do Bairro Alto e Arredores", "vi")])
def test_um_nome_comprido_nao_tapa_o_numero_da_pagina_nem_o_titulo(nome, lingua):
    pdf, (texto,) = _folha(nome, lingua, 3)
    assert core.i18n.traduzir("web_folha_titulo", lingua) in texto and nome[0] in texto
    doc = pdfium.PdfDocument(pdf)
    try:
        tp = doc[0].get_textpage()
        lido = tp.get_text_range()
        fim = lido.index(core.i18n.traduzir("web_folha_titulo", lingua)) + len(core.i18n.traduzir("web_folha_titulo", lingua)) - 1
        assert tp.get_charbox(fim)[2] <= tp.get_charbox(lido.index("1 / 1"))[0]
    finally:
        doc.close()


def test_a_letra_entra_uma_so_vez_e_so_com_os_carateres_usados():
    pequena, grande = (len(_folha("Лотерея", "ru", n)[0]) for n in (36, 36 * 50))
    latina = len(_folha("Rifa", "pt", 36 * 50)[0])
    assert pequena < 40_000                                        # a DejaVu inteira tem 700 KB
    assert grande < latina + 40_000                                # 50 páginas não levam 50 letras
    assert len(_folha("夏祭り抽選会", "ja", 36)[0]) < 40_000       # e a Noto japonesa, 2 MB


def test_uma_folha_so_com_letras_ocidentais_continua_sem_letras_embebidas():
    pdf, _ = _folha("Rifa de São João", "pt")
    assert b"FontFile" not in pdf and len(pdf) < 5000


def test_um_nome_maior_do_que_o_maximo_acaba_em_reticencias():
    """Cortado a meio sem nada, parecia outro nome (#425)."""
    pdf = controlo.folha_de_controlo("Controlo de vendas", ["0001"], ("Número", "Nome", "Contacto", "Pago"), "Rifa " + "ab " * 40)
    texto = PdfReader(io.BytesIO(pdf)).pages[0].extract_text()
    assert "ab…: Controlo de vendas" in texto
