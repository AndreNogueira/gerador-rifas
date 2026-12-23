"""M4: a galeria de templates: cada desenho e uma rifa com talao que o motor aceita, e os textos sao validados contra a letra."""
import hashlib
import io
from dataclasses import replace
from pathlib import Path

import pypdfium2 as pdfium
import pytest
from pypdf import PdfReader

import core
from core import galeria, galeria_textos, i18n, letras
from conftest import erro_de, numeros_pdf

TEXTOS = galeria.Textos("Rifa de Natal", "Associação Cultural de Exemplo", ("1.º Prémio: Um cabaz", "2.º Prémio: Um vale"), "Sorteio: 24/12/26")


@pytest.fixture(scope="module")
def algarismos(tmp_path_factory):
    p = tmp_path_factory.mktemp("galeria") / "algarismos.pdf"
    p.write_bytes(galeria.criar_algarismos())
    return p


def _template(tmp_path, desenho, textos=TEXTOS) -> Path:
    p = tmp_path / f"{desenho}.pdf"
    p.write_bytes(galeria.criar_template(desenho, textos))
    return p


def _texto(pdf: bytes) -> str:
    doc = pdfium.PdfDocument(io.BytesIO(pdf))
    try:
        tp = doc[0].get_textpage()
        t = tp.get_text_range()
        tp.close()
        return t
    finally:
        doc.close()


@pytest.mark.parametrize("desenho", [d.id for d in galeria.DESENHOS])
def test_cada_desenho_e_uma_rifa_com_talao_que_o_motor_aceita_e_enche_a_folha(tmp_path, algarismos, desenho):
    logs = []
    prep = core.preparar(_template(tmp_path, desenho), algarismos, logs.append)
    assert prep.info.n_campos == 1 and prep.info.n_numeros == {1: 2} and prep.info.primeiro == "0001"
    assert not any("diferente" in str(m) for m in logs)                                     # os algarismos estao na mesma letra do numero
    folha = prep.com_folha("A4", 5)
    assert folha.por_pagina == 5
    r = core.gerar(core.Trabalho(tmp_path / "out", "R", 1, 10, digitos=4), folha)
    assert [x.ok for x in r] == [True]
    assert numeros_pdf(r[0].caminho, 4)[0] == sorted(f"{n:04d}" for n in range(1, 6) for _ in range(2))      # talao e parte principal


def test_os_textos_escritos_aparecem_no_pdf():
    t = _texto(galeria.criar_template("natal", TEXTOS))
    for esperado in ("Rifa de Natal", "Associação Cultural de Exemplo", "1.º Prémio: Um cabaz", "2.º Prémio: Um vale", "Sorteio: 24/12/26"):
        assert esperado in t
    assert "3.º" not in t and "EXEMPLO" not in t


def test_sem_nada_escrito_sai_o_texto_de_exemplo_e_so_o_que_se_escreve_aparece():
    assert "RIFA DE EXEMPLO" in _texto(galeria.criar_template("gala", galeria.Textos()))
    so_titulo = _texto(galeria.criar_template("gala", galeria.Textos(titulo="Só o título")))
    assert "Só o título" in so_titulo and "Sorteio" not in so_titulo and "Prémio" not in so_titulo


def test_um_titulo_muito_longo_encolhe_ate_caber():
    longo = "W" * galeria.MAX_TITULO
    assert longo in _texto(galeria.criar_template("bosque", galeria.Textos(titulo=longo))).replace("\n", "").replace("\r", "")


def test_os_mesmos_textos_dao_os_mesmos_bytes():
    assert galeria.criar_template("quermesse", TEXTOS) == galeria.criar_template("quermesse", TEXTOS)
    assert galeria.criar_template("quermesse", TEXTOS) != galeria.criar_template("natal", TEXTOS)


@pytest.mark.parametrize("textos,car", [
    (galeria.Textos(titulo="हिन्दी"), "ह"),                                                       # nenhuma letra tem devanagari (precisa de «shaping»)
    (galeria.Textos(organizacao="العربية"), "ا"),
    (galeria.Textos(titulo="日本語 हि"), "ह"),                                                       # tudo no mesmo texto tem de existir numa so familia
    (galeria.Textos(premios=("ok", "x\x00y")), "\x00"),
    (galeria.Textos(titulo="A" * (galeria.MAX_TITULO + 1)), "A" * 14 + "…"),                  # demasiado comprido
    (galeria.Textos(premios=tuple(str(i) for i in range(galeria.MAX_PREMIOS + 1))), "…"),                  # 11 premios: mais do que o maximo
])
def test_textos_que_a_letra_nao_tem_ou_que_nao_cabem_sao_um_erro(textos, car):
    e = erro_de(galeria.criar_template, "bosque", textos)
    assert e[:2] == ("ErroRifas", "err_galeria_texto") and e[2]["car"] == car


def test_desenho_desconhecido_e_acentos_e_simbolos_latinos():
    assert erro_de(galeria.criar_template, "nao-existe", TEXTOS)[1] == "err_galeria_texto"
    assert galeria.criar_template("bosque", galeria.Textos(titulo="Ação Ñandú Çéíóú Ø € ½ & % # (1)")).startswith(b"%PDF")


PREMIOS_10 = tuple(f"{i}.º Prémio: " + "Cabaz de mantimentos e vinhos"[: galeria.MAX_PREMIO - 14] for i in range(1, 11))     # o 10.º tem algarismos: o motor nao pode confundi-lo com o numero


@pytest.mark.parametrize("n", [3, 5, 6, 10])
@pytest.mark.parametrize("desenho", [d.id for d in galeria.DESENHOS])
def test_de_3_a_10_premios_em_todos_os_desenhos_o_motor_continua_a_ver_so_o_numero(tmp_path, algarismos, desenho, n):
    textos = galeria.Textos("RIFA GRANDE", "Associação de Exemplo · Festa Grande", PREMIOS_10[:n], "Sorteio: 31/12/2099")
    prep = core.preparar(_template(tmp_path, desenho, textos), algarismos)
    assert prep.info.n_campos == 1 and prep.info.n_numeros == {1: 2} and prep.info.primeiro == "0001"
    texto = _texto(galeria.criar_template(desenho, textos))
    assert all(f"{i}.º Prémio" in texto for i in range(1, n + 1))                           # todos os premios estao desenhados


def _letras(pdf: bytes) -> list[tuple[str, tuple, float]]:
    """Cada letra do template com a sua caixa (esquerda, baixo, direita, cima) e o tamanho, em pt."""
    doc = pdfium.PdfDocument(io.BytesIO(pdf))
    try:
        tp = doc[0].get_textpage()
        todas = [(tp.get_text_range(i, 1), tp.get_charbox(i), pdfium.raw.FPDFText_GetFontSize(tp.raw, i)) for i in range(tp.count_chars())]
        tp.close()
        return [x for x in todas if x[0].strip()]
    finally:
        doc.close()


ESQUERDA_DO_NUMERO = galeria.MARGEM + galeria.LARGURA - 148 - 6                                 # onde comeca o «Nº» da parte principal


@pytest.mark.parametrize("titulo", ["GRANDE RIFA SOLIDÁRIA DOS BOMBEIROS 2027", "Grande Rifa Solidária dos Bombeiros 2027", "M" * 40, "W" * 40, "A " + "M" * 38,
                                    "抽" * 40, "БОЛЬШАЯ БЛАГОТВОРИТЕЛЬНАЯ ЛОТЕРЕЯ ГОРОДА"])
def test_um_titulo_comprido_nunca_toca_no_numero(titulo):
    assert len(titulo) <= galeria.MAX_TITULO
    caixas = _letras(galeria.criar_template("bosque", galeria.Textos(titulo=titulo)))
    escrito = "".join(c for c, _, _ in caixas)
    inicio = escrito.index(titulo.replace(" ", ""))
    do_titulo = caixas[inicio:inicio + len(titulo.replace(" ", ""))]
    assert max(k[2] for _, k, _ in do_titulo) < ESQUERDA_DO_NUMERO - 4
    assert min(t for _, _, t in do_titulo) >= 8


def test_um_titulo_que_ja_cabia_continua_numa_linha_com_a_mesma_letra():
    galeria._registar()
    assert galeria._partir_titulo("Rifa de Natal", "VeraBd", 253) == (["Rifa de Natal"], 21.0)
    linhas, tam = galeria._partir_titulo("GRANDE RIFA SOLIDÁRIA DOS BOMBEIROS 2027", "VeraBd", 253)
    assert linhas == ["GRANDE RIFA SOLIDÁRIA", "DOS BOMBEIROS 2027"] and tam == 12


@pytest.mark.parametrize("n", range(1, galeria.MAX_PREMIOS + 1))
@pytest.mark.parametrize("texto", ["Cabaz de Natal com produtos regionais e vinhos", "Vale", "M" * 45, "抽" * 45])
def test_os_premios_tem_todos_a_mesma_letra_legivel_e_nao_saem_do_seu_espaco(n, texto):
    galeria._registar()
    premios = [(f"{i}.º " + texto)[:45] if i % 3 else "Livro" for i in range(1, n + 1)]
    tam, dispostos = galeria._dispor_premios(premios, 299)
    assert 6.5 <= tam <= galeria.PREMIO_MAX and [t for t, *_ in dispostos] == premios
    colunas = sorted({x for _, _, x, _ in dispostos})
    for t, f, x, y in dispostos:
        seguinte = next((c for c in colunas if c > x), 299 + 8)
        assert x + galeria._largura(t, f, tam) <= seguinte - 8 + 0.01
        assert 23 <= y - 0.24 * tam and y <= 91
    for x in colunas:                                                                           # as linhas de uma coluna nao se sobrepoem
        ys = [y for *_, cx, y in dispostos if cx == x]
        assert all(a - b >= tam * 1.1 for a, b in zip(ys, ys[1:], strict=False))


def test_seis_premios_compridos_ficam_com_letra_de_9_pt_no_pdf():
    premios = tuple(f"{i}.º Cabaz de Natal com produtos regionais e vinho" for i in range(1, 7))
    tamanhos = {round(t, 2) for c, k, t in _letras(galeria.criar_template("bosque", galeria.Textos(premios=premios)))
                if k[0] > galeria.TALAO + 10 and k[2] < ESQUERDA_DO_NUMERO - 1}
    assert tamanhos == {9.0}


def test_o_maximo_de_premios_e_10_e_o_minimo_pedido_3():
    assert (galeria.MIN_PREMIOS, galeria.MAX_PREMIOS) == (3, 10)
    assert galeria.criar_template("bosque", galeria.Textos(premios=PREMIOS_10)).startswith(b"%PDF")


def test_a_data_pode_ter_ate_60_letras_e_uma_data_comprida_cabe_na_rifa():
    assert galeria.MAX_DATA == 60
    comprida = "Sorteio: quinta-feira, 31 de dezembro de 2026 às 21h"
    assert len(comprida) <= galeria.MAX_DATA
    assert galeria.criar_template("gala", galeria.Textos(data=comprida)).startswith(b"%PDF")
    assert erro_de(galeria.criar_template, "gala", galeria.Textos(data="x" * (galeria.MAX_DATA + 1)))[1] == "err_galeria_texto"


@pytest.mark.parametrize("lg", list(i18n.LINGUAS))
def test_os_rotulos_e_o_exemplo_saem_na_lingua_e_o_motor_continua_a_ver_so_o_numero(tmp_path, algarismos, lg):
    assert lg in galeria_textos.BILHETES
    b = galeria_textos.bilhete(lg)
    escrito = _texto(galeria.criar_template("bosque", TEXTOS, lg))
    assert all(r in escrito for r in (b.numero, b.nome, b.telefone)) and "Rifa de Natal" in escrito       # o que a pessoa escreveu nao se traduz
    if b.nome != "Nome:":
        assert "Nome:" not in escrito
    vazio = galeria.criar_template("bosque", galeria.Textos(), lg)
    assert b.titulo in _texto(vazio) and b.data in _texto(vazio)
    p = tmp_path / "t.pdf"
    p.write_bytes(vazio)
    prep = core.preparar(p, algarismos)
    assert prep.info.n_campos == 1 and prep.info.n_numeros == {1: 2} and prep.info.primeiro == "0001"


def test_sem_letra_para_a_lingua_os_rotulos_sao_os_ingleses_e_lingua_desconhecida_e_portugues():
    assert galeria_textos.bilhete("hi") == galeria_textos.BILHETES["en"]                       # o reportlab nao desenha devanagari
    assert galeria_textos.bilhete("xx") == galeria_textos.BILHETES["pt"]
    assert [lg for lg in galeria_textos.BILHETES if lg != "hi" and galeria_textos.bilhete(lg) != galeria_textos.BILHETES[lg]] == []


@pytest.mark.parametrize("lg", list(galeria_textos.BILHETES))
def test_os_rotulos_cabem_antes_da_caixa_e_da_linha(lg):
    b = galeria_textos.bilhete(lg)
    for rotulo, tamanho, maximo in ((b.numero, 11, 18), (b.nome, 8, 33), (b.telefone, 8, 33)):
        f = letras.fonte(rotulo)
        assert galeria._largura(rotulo, f, galeria._ajustar(rotulo, f, tamanho, maximo, 5)) <= maximo + 0.01


# ------------------------------------------------------------------ o preço do bilhete (#350)
CHEIO = galeria.Textos("RIFA GRANDE", "Associação de Exemplo · Festa Grande", PREMIOS_10, "Sorteio: quinta-feira, 31 de dezembro de 2026 às 21h")


def _caixa_do_texto(pdf: bytes, texto: str) -> tuple:
    """(esquerda, baixo, direita, cima) de um texto escrito no template."""
    letras_ = _letras(pdf)
    procurado = texto.replace(" ", "")
    i = "".join(c for c, _, _ in letras_).index(procurado)
    caixas = [k for _, k, _ in letras_[i:i + len(procurado)]]
    return min(k[0] for k in caixas), min(k[1] for k in caixas), max(k[2] for k in caixas), max(k[3] for k in caixas)


@pytest.mark.parametrize("desenho", [d.id for d in galeria.DESENHOS])
def test_o_preco_aparece_em_todos_os_desenhos_sem_tocar_em_mais_nada(tmp_path, algarismos, desenho):
    sem, com = galeria.criar_template(desenho, CHEIO), galeria.criar_template(desenho, replace(CHEIO, preco="2 €"))
    esq, baixo, dir_, cima = _caixa_do_texto(com, "2 €")
    outras = [(c, k) for c, k, _ in _letras(sem)]
    assert not [c for c, k in outras if k[0] < dir_ + 1 and k[2] > esq - 1 and k[1] < cima + 1 and k[3] > baixo - 1]
    assert [(c, k) for c, k, _ in _letras(com) if (c, k) in outras] == outras                 # o resto fica no mesmo sitio
    assert baixo > galeria.MARGEM + 10 and dir_ < galeria.MARGEM + galeria.LARGURA - 24           # nem a faixa de baixo nem o losango do «Gala»
    p = tmp_path / "t.pdf"
    p.write_bytes(com)
    prep = core.preparar(p, algarismos)
    assert prep.info.n_campos == 1 and prep.info.n_numeros == {1: 2} and prep.info.primeiro == "0001"


@pytest.mark.parametrize("preco", ["0,01 €", "1 € / 6 por 5 €", "2.000 Kz", "1000 CFA", "R$ 10,00", "2 €", "0012 pts", "10000 Kč"])
def test_o_preco_pode_ter_algarismos_e_a_folha_sai_verificada(tmp_path, algarismos, preco):
    p = _template(tmp_path, "gala", galeria.Textos("Rifa", preco=preco))
    folha = core.preparar(p, algarismos).com_folha("A4", 5)
    assert [x.ok for x in core.gerar(core.Trabalho(tmp_path / "out", "R", 1, 15, digitos=4), folha)] == [True]


@pytest.mark.parametrize("campos", [dict(preco="0001"), dict(preco="001 €"), dict(preco="00001"), dict(preco="0002"), dict(titulo="Rifa 0001"), dict(data="n.º 0001"),
                                    dict(premios=("Cabaz 0001",)), dict(organizacao="Assoc. 0002")])
def test_um_numero_igual_ao_do_bilhete_e_recusado_com_a_razao(campos):
    e = erro_de(galeria.criar_template, "bosque", galeria.Textos(**{"titulo": "Rifa", **campos}))
    assert e[1] == "err_galeria_numero" and int(e[2]["texto"]) in (1, 2)


def test_um_titulo_partido_ao_meio_nunca_deixa_um_0001_por_apanhar(monkeypatch):
    """Mesmo que a leitura dos textos deixasse passar um, o PDF desenhado e lido pelo motor antes de sair."""
    monkeypatch.setattr(galeria, "_parece_o_numero", lambda texto: "")
    assert erro_de(galeria.criar_template, "bosque", galeria.Textos(titulo="Rifa 0001"))[1] == "err_galeria_numero"


def test_so_com_o_preco_escrito_ja_nao_sai_o_exemplo_e_o_preco_comprido_encolhe_ou_e_recusado():
    assert "EXEMPLO" not in _texto(galeria.criar_template("natal", galeria.Textos(preco="2 €")))
    assert min(t for c, k, t in _letras(galeria.criar_template("natal", galeria.Textos("R", preco="1 € cada, 6 por 5 €"))) if k[1] > 15) >= galeria.LETRA_MIN
    assert erro_de(galeria.criar_template, "natal", galeria.Textos(preco="M" * galeria.MAX_PRECO))[1] == "err_galeria_texto"
    assert erro_de(galeria.criar_template, "natal", galeria.Textos(preco="1" * (galeria.MAX_PRECO + 1)))[1] == "err_galeria_texto"


# Os 25 desenhos com dois pedidos (cheio e de exemplo), tal como saiam antes do preco (#350), da autorizacao (#370) e dos tamanhos (#368): SHA-256 dos operadores
# de desenho de todos. So muda se o bilhete de sempre mudar.
def test_sem_preco_o_bilhete_de_sempre_sai_igual():
    h = hashlib.sha256()
    for d in galeria.DESENHOS:
        for t in (CHEIO, galeria.Textos()):
            h.update(PdfReader(io.BytesIO(galeria.criar_template(d.id, t))).pages[0].get_contents().get_data())
    assert h.hexdigest() == DE_SEMPRE


DE_SEMPRE = "02b6018a9deba43203ab06bd1be0d666fba9b662cdb6be92370c0f8289817ccd"


# ------------------------------------------------------------------ o número da autorização (#370)
@pytest.mark.parametrize("lg", ["pt", "de", "ru", "ja", "hi", "el"])
@pytest.mark.parametrize("desenho", [d.id for d in galeria.DESENHOS])
def test_a_autorizacao_aparece_com_o_preco_em_todos_os_desenhos_sem_tocar_em_mais_nada(tmp_path, algarismos, desenho, lg):
    sem = _letras(galeria.criar_template(desenho, CHEIO, lg))
    com = galeria.criar_template(desenho, replace(CHEIO, preco="2,50 €", autorizacao="CM-0345/2026"), lg)
    rotulo = galeria._linha_autorizacao("x", lg)[0]
    assert rotulo and not letras.em_falta(rotulo)
    a, p = _caixa_do_texto(com, f"{rotulo} CM-0345/2026"), _caixa_do_texto(com, "2,50 €")
    assert a[3] < p[1]                                                                                 # a autorização fica por baixo do preço
    for esq, baixo, dir_, cima in (a, p):
        assert not [c for c, k, _ in sem if k[0] < dir_ + 1 and k[2] > esq - 1 and k[1] < cima + 0.5 and k[3] > baixo - 0.5]
        assert baixo > galeria.MARGEM + 10 and dir_ < galeria.MARGEM + galeria.LARGURA - 24
    f = tmp_path / "t.pdf"
    f.write_bytes(com)
    prep = core.preparar(f, algarismos)
    assert prep.info.n_campos == 1 and prep.info.n_numeros == {1: 2} and prep.info.primeiro == "0001"


def test_a_autorizacao_comprida_passa_a_duas_linhas_sem_letra_ilegivel():
    comprida = "DGAJ/2026/000345-A/Lisboa-Norte"[:galeria.MAX_AUTORIZACAO]
    pdf = galeria.criar_template("gala", galeria.Textos("Rifa", preco="2 €", autorizacao=comprida))
    rotulo, numero, preco = (_caixa_do_texto(pdf, x) for x in ("Autorização n.º", comprida, "2 €"))
    assert numero[3] < rotulo[1] and rotulo[3] < preco[1]
    assert min(t for _, k, t in _letras(pdf) if k[0] > ESQUERDA_DO_NUMERO - 1 and k[1] < 35) >= galeria.LETRA_MIN
    assert erro_de(galeria.criar_template, "gala", galeria.Textos("R", autorizacao="M" * galeria.MAX_AUTORIZACAO))[1] == "err_galeria_texto"


@pytest.mark.parametrize("escrito,sai", [("12/2026", "Autorização n.º 12/2026"), ("Autorização 12/2026", "Autorização 12/2026"), ("AUTORIZAÇÃO N.º 5", "AUTORIZAÇÃO N.º 5")])
def test_o_rotulo_da_autorizacao_nao_se_repete(escrito, sai):
    assert " ".join(galeria._linha_autorizacao(escrito, "pt")).strip() == sai


@pytest.mark.parametrize("autorizacao", ["0001/2026", "Autorização 0001/2026", "Autorização n.º 001", "2026/0002"])
def test_uma_autorizacao_igual_ao_numero_do_bilhete_e_recusada_com_a_razao(autorizacao):
    assert erro_de(galeria.criar_template, "bosque", galeria.Textos("Rifa", autorizacao=autorizacao))[1] == "err_galeria_numero"


@pytest.mark.parametrize("autorizacao", ["1/2026", "0345/2026", "000/2026", "Alvará 10001/26", "0003"])
def test_outros_numeros_na_autorizacao_nao_atrapalham_o_motor(tmp_path, algarismos, autorizacao):
    p = _template(tmp_path, "gala", galeria.Textos("Rifa", preco="0,01 €", autorizacao=autorizacao))
    folha = core.preparar(p, algarismos).com_folha("A4", 5)
    assert [x.ok for x in core.gerar(core.Trabalho(tmp_path / "out", "R", 1, 15, digitos=4), folha)] == [True]


@pytest.mark.parametrize("lg", list(i18n.LINGUAS))
def test_a_ajuda_da_autorizacao_nao_promete_que_a_rifa_fica_legal(lg):
    dica = i18n.TEXTOS[lg]["web_galeria_autorizacao_dica"].lower()
    assert not [p for p in ("legal", "legaal", "legale", "légal", "законн", "νόμιμ", "合法", "합법", "वैध", "yasal", "hợp pháp") if p in dica]


# ------------------------------------------------------------------ bilhetes mais pequenos (#368)
PEQUENOS = [t.id for t in galeria.TAMANHOS if t.id != "grande"]


def _pedido(lg: str, n: int) -> galeria.Textos:
    b = galeria_textos.bilhete(lg)
    return galeria.Textos(b.titulo, b.organizacao, tuple(f"{i}. {b.premios[1].split(':')[-1].split('：')[-1].strip()}" for i in range(1, n + 1)), b.data, "2 €", "0345/2026")


@pytest.mark.parametrize("t", galeria.TAMANHOS, ids=[t.id for t in galeria.TAMANHOS])
def test_cabem_na_a4_tantos_como_a_lista_diz(tmp_path, algarismos, t):
    p = tmp_path / "t.pdf"
    p.write_bytes(galeria.criar_template("gala", galeria.Textos(), tamanho=t.id))
    prep = core.preparar(p, algarismos)
    assert prep.com_folha("A4", 5).por_pagina == t.por_folha == prep.com_folha("A4", 5).disp.maximo
    assert galeria.id_do_rotulo(t.rotulo()) == t.id
    assert [x.rotulo() for x in galeria.TAMANHOS] == ["5 (189 × 54 mm)", "8 (98 × 70 mm)", "10 (98 × 56 mm)"]


@pytest.mark.parametrize("n", [0, 3, 10])
@pytest.mark.parametrize("tamanho", PEQUENOS)
@pytest.mark.parametrize("desenho", [d.id for d in galeria.DESENHOS])
def test_cada_desenho_pequeno_tem_talao_e_numero_e_a_folha_sai_verificada(tmp_path, algarismos, desenho, tamanho, n):
    p = tmp_path / "t.pdf"
    p.write_bytes(galeria.criar_template(desenho, _pedido("pt", n), "pt", tamanho))
    prep = core.preparar(p, algarismos)
    assert prep.info.n_campos == 1 and prep.info.n_numeros == {1: 2} and prep.info.primeiro == "0001"
    talao, principal = sorted(s.origem[0] for s in prep.info.slots)
    assert talao < galeria.MARGEM + galeria.TALAO_ESTREITO < principal                                    # um em cada parte
    r = core.gerar(core.Trabalho(tmp_path / "out", "R", 1, 20, digitos=4), prep.com_folha("A4", 5))
    assert [x.ok for x in r] == [True]


@pytest.mark.parametrize("n", [0, 3, 10])
@pytest.mark.parametrize("tamanho", PEQUENOS)
@pytest.mark.parametrize("lg", list(i18n.LINGUAS))
def test_nos_pequenos_nada_se_sobrepoe_nem_sai_do_bilhete_nem_fica_ilegivel(lg, tamanho, n):
    t = galeria.TAMANHO_POR_ID[tamanho]
    pedido = _pedido(lg, n)
    try:
        caixas = _letras(galeria.criar_template("gala", pedido, lg, tamanho))
    except core.ErroRifas as e:
        assert e.chave == "err_galeria_nao_cabe" and n == 10                                               # so se recusa quando ha muitos premios
        return
    escrito = "".join(c for c, _, _ in caixas)
    assert all(p.replace(" ", "") in escrito for p in pedido.premios) and "2€" in escrito and "0345/2026" in escrito
    assert min(tam for _, _, tam in caixas) >= 5.5 and (n == 0 or min(tam for c, _, tam in caixas[escrito.index(pedido.premios[0].replace(" ", "")):][:4]) >= galeria.LETRA_MIN)
    principal = [k for _, k, _ in caixas if k[0] > galeria.MARGEM + galeria.TALAO_ESTREITO]
    assert max(k[2] for k in principal) < galeria.MARGEM + t.largura - 8
    assert min(k[1] for k in principal) > galeria.MARGEM + 9.5 and max(k[3] for k in principal) < galeria.MARGEM + t.altura - 12
    for i, a in enumerate(principal):
        for b in principal[i + 1:]:
            assert min(a[2], b[2]) - max(a[0], b[0]) < 1.2 or min(a[3], b[3]) - max(a[1], b[1]) < 0.6, (a, b)


@pytest.mark.parametrize("tamanho", PEQUENOS)
def test_premios_que_nao_cabem_sao_recusados_e_nunca_encolhidos(tamanho):
    compridos = tuple(("Cabaz de Natal com produtos regionais, vinhos e doces ")[:47] + f"{i:03d}"[-3:] for i in range(11, 21))
    e = erro_de(galeria.criar_template, "bosque", galeria.Textos("RIFA GRANDE", "Associação", compridos, "Sorteio: 24/12/2026"), "pt", "pequeno")
    assert e[1] == "err_galeria_nao_cabe"
    for quantos in range(1, 11):                                                                        # ou cabem todos com letra que se le, ou nao sai bilhete
        try:
            caixas = _letras(galeria.criar_template("bosque", galeria.Textos("RIFA", premios=compridos[:quantos]), "pt", tamanho))
        except core.ErroRifas as x:
            assert x.chave == "err_galeria_nao_cabe" and quantos > 3
            continue
        assert "".join(c for c, _, _ in caixas).count("CabazdeNatal") == quantos
        assert min(t for c, _, t in caixas if c == "z") >= galeria.LETRA_MIN


@pytest.mark.parametrize("tamanho", PEQUENOS)
@pytest.mark.parametrize("lg", list(i18n.LINGUAS))
def test_o_bilhete_de_exemplo_cabe_em_todos_os_tamanhos_e_linguas(lg, tamanho):
    assert galeria_textos.bilhete(lg).data.replace(" ", "") in _texto(galeria.criar_template("natal", galeria.Textos(), lg, tamanho)).replace(" ", "")


def test_nos_pequenos_a_autorizacao_e_o_preco_seguem_as_mesmas_regras():
    assert erro_de(galeria.criar_template, "gala", galeria.Textos("R", preco="0001"), "pt", "medio")[1] == "err_galeria_numero"
    assert erro_de(galeria.criar_template, "gala", galeria.Textos("R", autorizacao="0001/2026"), "pt", "pequeno")[1] == "err_galeria_numero"
    em_duas = _letras(galeria.criar_template("gala", galeria.Textos("R", preco="M" * galeria.MAX_PRECO), "pt", "pequeno"))      # ao lado do numero ha duas linhas
    assert len({round(k[1]) for c, k, t in em_duas if c == "M"}) == 2 and min(t for c, _, t in em_duas if c == "M") >= galeria.LETRA_MIN
    assert erro_de(galeria.criar_template, "gala", TEXTOS, "pt", "gigante")[1] == "err_galeria_texto"
