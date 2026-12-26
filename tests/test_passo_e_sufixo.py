"""#503: contar de N em N («De quanto em quanto») e acrescentar um sufixo. O que se conta, se lista e se assina tem de ser o que se imprime: le-se no PDF."""
import io
import json
import re
from pathlib import Path

import pypdfium2 as pdfium
import pytest

import core
from conftest import erro_de, numeros_pdf
from core import controlo, ficha_encomenda, galeria, guardados_armazem, i18n, lugares, marca, moeda, pedido, pedido_ficheiro, qr, series, sorteio, sorteio_lista
from core.motor import em_linhas

SALTOS = [(), ((3, 3),), ((1, 4), (2, 9), (12, 12)), ((5, 9), (7, 12), (1, 2), (20, 30), (22, 25)), ((0, 0), (40, 50)), ((4, 4), (6, 6), (60, 90))]


def _t(**kw):
    return core.Trabalho(**{"saida": Path("."), "nome": "R", "inicio": 1, "fim": 10, "digitos": 4, **kw})


@pytest.fixture(scope="module")
def preps(fx):
    textos = galeria.Textos("Rifa", "Escola", ("Cabaz", "Bola", "Livro"), "Sorteio a 20 de dezembro")
    da_galeria = lambda desenho, tamanho: core.entradas.preparar_de_bytes(  # noqa: E731
        galeria.criar_template(desenho, textos, "pt", tamanho), galeria.criar_algarismos()).com_folha("A4", 5)
    return {"cinco": core.preparar(fx("template_exemplo.pdf"), fx("digitos_exemplo.pdf")),
            "folha_png": core.preparar(fx("template_exemplo_1_rifa.pdf"), fx("digitos_exemplo.png")).com_folha("A4", 5),
            "a_descer": core.preparar(fx("aleatorio_s9.pdf"), fx("aleatorio_s9_algarismos.png")),
            "encostado": core.preparar(fx("aleatorio_s3.pdf"), fx("aleatorio_s3_algarismos.pdf")),
            **{f"galeria_{t}": da_galeria(d, t) for d, t in (("natal", "grande"), ("gala", "medio"), ("bosque", "pequeno"))}}


# ------------------------------------------------------------------ a conta
@pytest.mark.parametrize("saltar", SALTOS)
@pytest.mark.parametrize("passo", [1, 2, 3, 7, 1000])
@pytest.mark.parametrize("inicio, fim", [(1, 60), (0, 59), (2, 3), (5, 5), (7, 6), (1, 1)])
def test_as_tres_contas_dizem_o_mesmo_que_contar_a_mao(inicio, fim, passo, saltar):
    a_mao = [n for n in range(inicio, fim + 1) if (n - inicio) % passo == 0 and not any(a <= n <= b for a, b in saltar)]
    assert series.numeros(inicio, fim, saltar, passo) == a_mao
    assert series.quantos(inicio, fim, saltar, passo) == len(a_mao)
    assert [series.numero_na_ordem(inicio, saltar, i, passo) for i in range(len(a_mao))] == a_mao


def test_um_intervalo_enorme_conta_se_sem_se_percorrer(monkeypatch):
    def recusa(*a):
        raise AssertionError("montou a lista toda")
    monkeypatch.setattr(series, "numeros", recusa)
    tr = _t(fim=10**15, passo=2, saltar=((2, 10**12),), por_pilha=True)
    assert series.contar(tr) == (10**15 - 10**12) // 2 + 1
    assert core.motor.numeros_da_previa(2, 1, 4, 999_999_999, (), True, None, 1000) == ["000000001", "500000001"]
    assert pedido.resumo_do_pedido(tr, 5, True)[0].endswith(" · 000000000000001, 001000000000001… 999999999999999")


@pytest.mark.parametrize("txt, passo", [("", 1), (" ", 1), ("1", 1), (" 2 ", 2), ("007", 7), ("1000", 1000)])
def test_ler_o_passo(txt, passo):
    assert series.ler_passo(txt) == passo


@pytest.mark.parametrize("txt", ["0", "-2", "1001", "1.5", "x", "²", "2 3", "1_0", "9" * 10])
def test_um_passo_que_nao_serve(txt):
    assert erro_de(series.ler_passo, txt)[1] == "err_passo"


def test_o_sufixo_tem_as_regras_do_prefixo():
    assert [series.ler_sufixo(x) for x in ("", "  ", " -A ", "/Natal"[:6])] == ["", "", "-A", "/Natal"]
    for mau in ("A1", "-A, -B", "ABCDEFG", "Ç", "(A)", "A\nB"):
        assert erro_de(series.ler_sufixo, mau)[1] == "err_sufixo", mau
    assert erro_de(core.validar, _t(sufixo="A1"), 5)[1] == "err_sufixo" and erro_de(core.validar, _t(passo=0), 5)[1] == "err_passo"
    assert erro_de(series.planear_partes, _t(fim=9, passo=4, saltar=((1, 1), (5, 5), (9, 9))), 5)[1] == "err_intervalo"        # os saltos comem os que ha


# ------------------------------------------------------------------ o ultimo que existe: ficheiros, resumo, titulo, preco, ficha
def test_os_ficheiros_e_o_resumo_dizem_o_ultimo_que_existe():
    tr = _t(fim=100, passo=2, por_ficheiro=20)
    assert [p.destino.name for p in series.planear_partes(tr, 5)] == ["R - 0001 - 0039.pdf", "R - 0041 - 0079.pdf", "R - 0081 - 0099.pdf"]
    with i18n.com_lingua("pt"):
        assert pedido.resumo_do_pedido(tr, 5, True) == ("50 números · 3 PDFs · 10 páginas no total · 0001, 0003… 0099", False)
        assert pedido.resumo_do_pedido(_t(fim=100, por_ficheiro=20), 5, True)[0] == "100 números · 5 PDFs · 20 páginas no total"         # como sempre
        assert pedido.resumo_do_pedido(_t(fim=6, passo=2, prefixos=("A-",), sufixo="/X"), 5, True)[0].endswith(" · A-0001/X, A-0003/X, A-0005/X")
    assert pedido.titulo_da_previa(_t(fim=8, passo=2, prefixos=("A-",), sufixo="/X"), 5) == ("previa_titulo_n", {"de": "A-0001/X", "ate": "A-0007/X"})
    assert ficha_encomenda.quantidade_e_paginas(_t(fim=100, passo=2, prefixos=("A-", "B-")), 5) == (100, 20)
    euro = moeda.moeda_por_omissao("pt")
    assert "50" in pedido.texto_da_receita(tr, (1000, euro), "pt") and "100" not in pedido.texto_da_receita(tr, (1000, euro), "pt")


def test_os_algarismos_sao_os_do_ultimo_que_existe():
    assert series.bilhetes(_t(fim=1000, digitos=3, passo=2))[-1] == ("", "999")           # o 1000 nao se imprime: nao pede um quarto algarismo
    assert series.bilhetes(_t(fim=1001, digitos=3, passo=2))[0] == ("", "0001")
    assert series.bilhetes(_t(fim=1000, digitos=3))[0] == ("", "0001")


def test_o_sufixo_e_de_todas_as_series_e_nao_entra_nos_ficheiros():
    tr = _t(fim=5, passo=2, prefixos=("A-", "B-"), sufixo="-X")
    assert [p.destino.name for p in series.planear_partes(tr, 5)] == ["R - A - 0001 - 0005.pdf", "R - B - 0001 - 0005.pdf"]
    assert series.bilhetes(tr)[2:4] == [("A", "A-0005-X"), ("B", "B-0001-X")]


# ------------------------------------------------------------------ no PDF, nas listas e no QR
@pytest.mark.parametrize("modelo", ["cinco", "folha_png", "a_descer", "galeria_medio"])
@pytest.mark.parametrize("kw", [dict(passo=2), dict(passo=3, sufixo="-A", saltar=((4, 4), (6, 11))), dict(inicio=2, passo=2, prefixos=("A-", "B-"), sufixo="/jg", por_pilha=True)])
def test_o_pdf_a_previa_e_a_lista_levam_os_mesmos_numeros(preps, tmp_path, modelo, kw):
    prep = preps[modelo]
    tr = _t(saida=tmp_path, **{"fim": 60, "por_ficheiro": 2 * prep.por_pagina, **kw})
    partes, res = series.planear_partes(tr, prep.por_pagina), core.gerar(tr, prep)
    assert all(r.ok for r in res) and [p.destino for p in partes] == [r.caminho for r in res]
    impressos = []
    for parte, r in zip(partes, res):
        folhas = [sorted({n for n in folha if int(n) <= 60}) for folha in numeros_pdf(r.caminho, 4)]
        esperado = [sorted(linha) for linha in em_linhas([f"{n:04d}" for n in parte.numeros], prep.por_pagina, tr.por_pilha)]
        assert folhas == esperado
        impressos += [f"{parte.prefixo}{n}{tr.sufixo}" for folha in folhas for n in folha]
        texto = "".join(p.get_textpage().get_text_range() for p in pdfium.PdfDocument(str(r.caminho)))
        juntos = re.sub(r"\s", "", texto)
        assert all(juntos.count(f"{int(n):04d}{tr.sufixo}") >= 1 for n in parte.numeros)
    lista = [n for _, n in series.bilhetes(tr)]
    assert sorted(impressos) == sorted(lista) and len(lista) == series.contar(tr)
    csv = controlo.exportar_csv(tr, series.bilhetes(tr), "pt")[1].decode("utf-8-sig").splitlines()[1:]
    assert [linha.split(";")[1] for linha in csv] == lista
    folha = "".join(p.get_textpage().get_text_range() for p in pdfium.PdfDocument(controlo.exportar_folha(tr, series.bilhetes(tr), "pt")[1]))
    assert all(n in folha for n in lista)
    previa = core.pdf_da_previa(prep, tr.inicio, 4, tr.fim, (tr.prefixos or ("",))[0], None, tr.saltar, None, None, "", tr.prefixos, tr.por_pilha, tr.por_ficheiro,
                                tr.passo, tr.sufixo)
    pagina = lambda pdf: core.png_de_pagina(pdf, 60)  # noqa: E731
    assert pagina(previa) == pagina(res[0].caminho) == pedido.previa_png(prep, tr, 60)


def test_o_qr_assina_o_numero_com_o_sufixo(preps, tmp_path):
    pytest.importorskip("segno")
    from pypdf import PdfReader
    chave = b"chave-de-teste-comprida"
    q = qr.Qr("https://exemplo.pt", chave, "Rifa de Natal 20", "", identificador="K7QM2XWP")
    codigo = qr.url(q, "A-", "0003-X").rpartition("/V/")[2]
    assert qr.ler(chave, codigo) == ("Rifa de Natal 20", "A-", "0003-X", "K7QM2XWP")
    assert qr.codigo(chave, "Rifa", "A-", "0003") != qr.codigo(chave, "Rifa", "A-", "0003-X")
    assert qr.ler(chave, qr.codigo(chave, "R", "", "0003-1")) is None and qr.ler(chave, qr.codigo(chave, "R", "", "0003ABCDEFG")) is None
    maior = qr.url(qr.Qr("https://exemplo.pt", chave, "W" * 20, identificador="K7QM2XWP"), "ABCDE-", "123456789012ABCDEF").rpartition("/V/")[2]
    assert qr.ler(chave, maior).numero == "123456789012ABCDEF"                             # o maior possivel ainda se le
    prep = preps["galeria_grande"]
    r = core.gerar(_t(saida=tmp_path, fim=9, passo=2, prefixos=("A-",), sufixo="-X", qr=q), prep)[0]
    doc = core.Documento(prep, None, q, "", ("A-",), "-X")
    rifas = PdfReader(str(r.caminho)).pages[0].get_contents().get_data().decode("latin-1").split("/Bg Do\n")[1:]
    esperados = [qr.ops_pdf(qr.modulos(qr.url(q, "A-", f"{n:04d}-X")), *doc.lugar_qr[:2], doc.lugar_qr[2] - doc.lugar_qr[0]) for n in (1, 3, 5, 7, 9)]
    assert all(e in rifa for e, rifa in zip(esperados, rifas, strict=True))


# ------------------------------------------------------------------ onde fica o sufixo
def _letras(pdf: bytes) -> list:
    tp = pdfium.PdfDocument(pdf)[0].get_textpage()
    return [(tp.get_text_range(i, 1), tp.get_charbox(i)) for i in range(tp.count_chars()) if tp.get_text_range(i, 1).strip()]


def _logo():
    from PIL import Image
    b = io.BytesIO()
    Image.new("RGB", (300, 200), (20, 80, 200)).save(b, "PNG")
    return marca.ler_logotipo(b.getvalue(), lugares.AUTO, marca.TAMANHO_MAX)


@pytest.mark.parametrize("prefixo, sufixo, digitos", [("", "-A", 4), ("", "WWWWWW", 4), ("A-", "/B", 4), ("WWWWWW", "WWWWWW", 4), ("", "jgyqp", 6), ("j", "-f", 9), ("", ".", 2)])
@pytest.mark.parametrize("modelo", ["folha_png", "galeria_grande", "galeria_medio", "galeria_pequeno"])
def test_o_sufixo_vem_logo_depois_dos_algarismos_e_nada_o_tapa(preps, modelo, prefixo, sufixo, digitos):
    prep = preps[modelo].com_folha("A4", 5, 1)
    q = qr.Qr("https://exemplo.pt", b"chave-de-teste-comprida", "Rifa", lugares.AUTO)
    x, y, rot = prep.disp.posicoes[0]
    assert rot == 0
    rx0, _, _, ry1 = prep.caixa_da_rifa
    dx, dy = rx0 - x, ry1 - (prep.disp.altura - y)                                           # da folha para o modelo
    fundo = [(ch, round(c[0]), round(c[1])) for ch, c in _letras(core.pdf_da_previa(prep, 8, digitos, 8))]
    com = [(ch, (c[0] + dx, c[1] + dy, c[2] + dx, c[3] + dy)) for ch, c in _letras(core.pdf_da_previa(prep, 8, digitos, 8, prefixo, sufixo=sufixo, prefixos=(prefixo,)))
           if ch in sufixo and (ch, round(c[0]), round(c[1])) not in fundo]
    caixas = lugares.caixas_dos_numeros(prep.info, (prefixo,), sufixo, prep.caixa_da_rifa)
    rifa = prep.caixa_da_rifa
    for caixa in caixas:
        assert rifa[0] <= caixa[0] and rifa[1] <= caixa[1] and caixa[2] <= rifa[2] and caixa[3] <= rifa[3], (caixa, rifa)
    dentro = [c for _, c in com if any(k[0] - 1 <= c[0] and k[1] - 1 <= c[1] and c[2] <= k[2] + 1 and c[3] <= k[3] + 1 for k in caixas)]
    assert len(dentro) >= 2 * len(sufixo)                                                     # no bilhete e no talao, dentro do que o logotipo e o QR evitam
    assert not lugares.tapa_numero(prep, _logo(), q, (prefixo,), sufixo)


def test_nos_outros_modelos_o_numero_recua_para_o_sufixo_nao_sair_da_rifa(preps):
    prep = preps["folha_png"]
    s, rifa = next(s for s in prep.info.slots if s.rot == 0), prep.caixa_da_rifa
    assert lugares.encaixe(prep.info, s, "0001", "", "-A", rifa) is None                      # ha espaco: os algarismos nao se mexem
    escala, desvio = lugares.encaixe(prep.info, s, "0001", "", "WWWWWW", rifa)
    fim = escala * (s.avanco + 0.15 * s.tamanho + series.largura_do_prefixo("WWWWWW", s.tamanho)) + desvio
    assert escala == 1 and desvio < 0 and prep.info.caixa[0] + s.origem[0] + fim == pytest.approx(rifa[2] - lugares.FOLGA_BORDO)


@pytest.mark.parametrize("rot", [0, 90, 180, 270])
def test_o_espaco_ate_ao_bordo_em_qualquer_sentido(preps, rot):
    from dataclasses import replace
    from core.motor import EIXOS
    prep = preps["folha_png"]
    info, rifa = prep.info, prep.caixa_da_rifa
    s = replace(info.slots[0], rot=rot, origem=(info.largura / 2, info.altura / 2))
    (a, b), (eu, _) = lugares._espaco_do_numero(info, s, rifa), EIXOS[rot]
    assert a < 0 < b
    pontos = [(info.caixa[0] + s.origem[0] + eu[0] * u, info.caixa[3] - s.origem[1] - eu[1] * u) for u in (a, b)]
    assert all(rifa[0] < x < rifa[2] and rifa[1] < y < rifa[3] for x, y in pontos)
    eixo = 0 if rot in (0, 180) else 1
    assert sorted(p[eixo] for p in pontos) == pytest.approx([rifa[eixo] + lugares.FOLGA_BORDO, rifa[eixo + 2] - lugares.FOLGA_BORDO])


def test_na_folha_de_controlo_um_numero_comprido_cabe_na_coluna():
    pdf = controlo.exportar_folha(_t(), [("", "WWWWWW123456789012WWWWWW"), ("", "0001")], "pt")[1]
    letras = [c for ch, c in _letras(pdf) if ch in "W1234567890" and c[3] < controlo._CONTROLO.topo - controlo._CONTROLO.altura_linha]
    assert max(c[2] for c in letras) < controlo.MARGEM + controlo._LARGURAS[0]


def test_a_folha_de_entrega_conta_os_bilhetes_que_existem_e_diz_os_como_estao_impressos():
    tr = _t(fim=100, passo=2, saltar=((3, 3), (99, 99)), prefixos=("A-", "B-"), sufixo="/X")                     # 48 por serie: 1, 5, 7... 97
    blocos = controlo.blocos_de_entrega(series.bilhetes(tr), 20)
    assert blocos == [("A-0001/X", "A-0041/X", 20), ("A-0043/X", "A-0081/X", 20), ("A-0083/X", "A-0097/X", 8),
                      ("B-0001/X", "B-0041/X", 20), ("B-0043/X", "B-0081/X", 20), ("B-0083/X", "B-0097/X", 8)]
    assert sum(n for *_, n in blocos) == series.contar(tr)
    letras = _letras(controlo.exportar_entrega(tr, series.bilhetes(tr), "pt", 20)[1])
    texto = "".join(ch for ch, _ in letras)
    assert all(f"{a}{b}{n}" in texto for a, b, n in blocos)


def test_na_folha_de_entrega_o_maior_numero_cabe_na_coluna():
    tr = _t(fim=3, passo=2, digitos=12, prefixos=("WWWWWW",), sufixo="WWWWWW")
    letras = _letras(controlo.exportar_entrega(tr, series.bilhetes(tr), "pt", 2)[1])
    texto, maior = "".join(ch for ch, _ in letras), "WWWWWW000000000001WWWWWW"
    fim = letras[texto.index(maior) + len(maior) - 1][1][2]
    assert fim < controlo.MARGEM + controlo._ENTREGA.larguras[0]


# ------------------------------------------------------------------ o sorteio nunca escolhe um numero que nao existe
def test_o_sorteio_so_tem_os_numeros_que_se_imprimem():
    # o mesmo vetor esta em src/web/frontend/src/sorteador.test.ts e Sorteio.test.tsx
    assert sorteio.pedido("1", "1000", "5", "semente-um", "13", passo="2") == [663, 443, 191, 207, 309]
    for inicio, fim, passo, saltar in ((1, 1000, 2, "13, 100-110"), (2, 500, 5, ""), (0, 99, 7, "7")):
        existem = series.numeros(inicio, fim, series.ler_saltar(saltar), passo)
        q = min(100, len(existem))
        saidos = sorteio.pedido(str(inicio), str(fim), str(q), "abc", saltar, passo=str(passo))
        assert len(set(saidos)) == q and set(saidos) <= set(existem)
        fora = tuple((n, n) for n in range(inicio, fim + 1) if n not in set(existem))
        assert saidos == sorteio.sortear(inicio, fim, q, "abc", fora)                         # e o mesmo que saltar todos os outros
    assert sorteio.pedido("1", "100", "3", "semente-um", passo="1") == sorteio.pedido("1", "100", "3", "semente-um") == [29, 38, 74]
    assert erro_de(sorteio.pedido, "1", "10", "6", "a", "", passo="2")[1] == "web_sorteio_erro_numeros"      # so ha 5
    assert erro_de(sorteio.pedido, "1", "9" * 12, "1", "a", "", passo="2")[1] == "web_sorteio_erro_numeros"
    assert erro_de(sorteio.pedido, "1", "10", "1", "a", "", passo="0")[1] == "err_passo"


@pytest.mark.parametrize("lingua", i18n.LINGUAS)
@pytest.mark.parametrize("prefixo, sufixo", [("", "-A"), ("A-", "/B c"), ("-", "X"), ("", ".")])
def test_o_csv_de_uma_rifa_com_sufixo_abre_se_no_sorteio(lingua, prefixo, sufixo):
    tr = _t(fim=9, passo=2, prefixos=(prefixo,) if prefixo else (), sufixo=sufixo)
    linhas = controlo.exportar_csv(tr, series.bilhetes(tr), lingua)[1].decode("utf-8").splitlines()
    vendidos = [linha.replace(";;;", ";Ana;900000001;", 1) if i in (1, 3, 5) else linha for i, linha in enumerate(linhas)]
    x = sorteio_lista.ler("\r\n".join(vendidos), i18n.traduzir("web_csv_cabecalho", lingua))
    assert (x.lidos, x.series, x.ilegiveis, x.falta) == ((1, 5, 9), (), (), "")


# ------------------------------------------------------------------ guardar e repor
def test_o_ficheiro_de_pedido_e_o_guardado_levam_os_dois(tmp_path):
    campos = {"inicio": "1", "fim": "9", "passo": "2", "sufixo": "-A"}
    assert pedido_ficheiro.de_bytes(pedido_ficheiro.para_bytes(campos)) == campos
    assert pedido_ficheiro.normalizar({"passo": " 05 ", "sufixo": "  -A      "}) == {"passo": "5", "sufixo": "-A"}
    assert pedido_ficheiro.normalizar({"passo": ""}) == {"passo": "1"}
    assert erro_de(pedido_ficheiro.normalizar, {"passo": "0"})[1] == "err_passo" and erro_de(pedido_ficheiro.normalizar, {"sufixo": "ABCDEFG"})[1] == "err_sufixo"
    alterado = json.loads(pedido_ficheiro.para_bytes(campos))
    alterado["campos"] |= {"passo": "0", "sufixo": 7}
    assert pedido_ficheiro.de_bytes(json.dumps(alterado).encode()) == {"inicio": "1", "fim": "9"}
    g = guardados_armazem.de_pedido("R", campos, "", "", 1)
    guardados_armazem.guardar(tmp_path, g)
    assert guardados_armazem.para_pedido(guardados_armazem.ler(tmp_path)[0]) | campos == guardados_armazem.para_pedido(g)
    antigo = guardados_armazem.para_pedido(guardados_armazem.de_pedido("velho", {"inicio": "1"}, "", "", 1))
    assert "passo" not in antigo and "sufixo" not in antigo
