"""#507: um texto diferente em cada bilhete. O que conta e o nome certo no bilhete certo: le-se nos PDFs onde ficou cada letra e confirma-se pelo numero impresso
mais proximo; e que um nome nunca aparece num erro, num registo nem em disco quando se gera em memoria."""
import io
import json
import re
from pathlib import Path

import pypdfium2 as pdfium
import pytest
from PIL import Image

import core
from conftest import erro_de
from core import escolha_folha, galeria, pedido, series, sorteio_lista
from core import textos_bilhete as tb

CASOS = json.loads((Path(__file__).resolve().parents[1] / "src/web/frontend/src/textosBilhete.casos.json").read_text(encoding="utf-8"))
A4 = (595.276, 841.89)


@pytest.fixture(scope="module")
def prep():
    textos = galeria.Textos("Rifa", "Escola", ("Cabaz",), "Sorteio a 20 de dezembro")
    return core.entradas.preparar_de_bytes(galeria.criar_template("bosque", textos, "pt", "grande"), galeria.criar_algarismos())


def _folha(prep, papel="A4", margem="5", porfolha="", picotada=()):
    return escolha_folha.preparado_com_folha(prep, escolha_folha.escolher_folha(prep.info, papel, margem, porfolha, False, *picotada).disp)


def _textos(nomes, **kw) -> tb.Textos:
    return tb.Textos(tuple((i + 2, n) for i, n in enumerate(nomes)), **kw)


def _gerar(tmp_path, prep, textos, **kw):
    campos = {"nome": "n", "inicio": 1, "fim": 12, "por_ficheiro": None, "digitos": 4} | kw
    r = core.gerar(core.Trabalho(tmp_path / "saida", textos=textos, **campos), prep, em_memoria=True)
    assert all(x.ok for x in r), [x.erros for x in r]
    assert not (tmp_path / "saida").exists() and all(isinstance(x.dados, bytes) for x in r)
    return r


def _palavras(dados: bytes, i: int, padrao: str) -> list:
    """[(texto, centro x, centro y)] do que casa com o `padrao` na pagina `i`, y para baixo."""
    doc = pdfium.PdfDocument(dados)
    pg = doc[i]
    tp, alt = pg.get_textpage(), pg.get_size()[1]
    letras = [tp.get_text_range(k, 1) or " " for k in range(tp.count_chars())]
    saida = []
    for m in re.finditer(padrao, "".join(letras)):
        caixas = [tp.get_charbox(k) for k in range(*m.span())]
        saida.append((m[0], sum(c[0] + c[2] for c in caixas) / 2 / len(caixas), alt - sum(c[1] + c[3] for c in caixas) / 2 / len(caixas)))
    tp.close(); pg.close(); doc.close()                                                # noqa: E702
    return saida


def _prova(dados: bytes, paginas: list, prep, dy: float = 0.0) -> None:
    """Cada «Nome0007x» esta no bilhete 0007: o numero impresso mais perto do nome (entre os do mesmo bilhete e dos vizinhos) e o dele."""
    vistos = []
    for i in paginas:
        numeros, nomes = _palavras(dados, i, r"(?<![\da-z])\d{4}(?!\d)"), _palavras(dados, i, r"Nome\d{4}x")
        for nome, x, y in nomes:
            perto = min(numeros, key=lambda n: (n[1] - x) ** 2 + (n[2] - y) ** 2)
            assert perto[0] == nome[4:8], (nome, perto)
            vistos.append(nome[4:8])
        assert sorted({n[0] for n in numeros}) == sorted(n[4:8] for n, *_ in nomes)
    return vistos


NOMES = [f"Nome{i:04d}x" for i in range(1, 41)]


@pytest.mark.parametrize("kw", [{}, {"por_pilha": True}, {"verso": "Regras 0001"}, {"por_ficheiro": 10}, {"por_ficheiro": 10, "por_pilha": True, "verso": "R"}])
def test_cada_nome_no_bilhete_da_sua_linha(tmp_path, prep, kw):
    folha = _folha(prep)
    faces, vistos = 2 if kw.get("verso") else 1, []
    for r in _gerar(tmp_path, folha, _textos(NOMES, x=85, y=35, tamanho=10), **kw):
        vistos += _prova(r.dados, list(range(0, r.paginas, faces)), folha)
    assert sorted(vistos) == [f"{i:04d}" for i in range(1, 13)]


@pytest.mark.parametrize("papel, porfolha, picotada", [("A4", "8", ()), ("A3", "", ()), ("A5", "", ()), ("A4", "", ("a4-148x105", "2", "-3"))])
def test_em_folhas_deitadas_rodadas_encolhidas_e_com_desvio(tmp_path, prep, papel, porfolha, picotada):
    folha = _folha(prep, papel, "5", porfolha, picotada)
    [r] = _gerar(tmp_path, folha, _textos(NOMES, x=85, y=35, tamanho=10), fim=max(12, folha.por_pagina))
    _prova(r.dados, list(range(r.paginas)), folha)


@pytest.mark.parametrize("modelo, algarismos", [("template_exemplo.pdf", "digitos_exemplo.png"), ("aleatorio_s1.pdf", "aleatorio_s1_algarismos.pdf"),
                                                ("aleatorio_s5.pdf", "aleatorio_s5_algarismos.png"), ("template_exemplo_1_rifa_a4.pdf", "digitos_exemplo.pdf")])
def test_nos_modelos_do_canva(tmp_path, fx, modelo, algarismos):
    p = core.preparar(fx(modelo), fx(algarismos))
    if escolha_folha.tem_folha(p.info):
        p = _folha(p)
    vistos = []
    [r] = _gerar(tmp_path, p, _textos(NOMES, tamanho=8))
    caixas = core.motor.caixas_na_frente(p)
    for i in range(r.paginas):
        for nome, x, y in _palavras(r.dados, i, r"Nome\d{4}x"):                         # ao meio da caixa do seu bilhete
            k = (int(nome[4:8]) - 1) % p.por_pagina
            (x0, y0, x1, y1), _ = caixas[k]
            assert abs(x - (x0 + x1) / 2) < 4 and abs(y - (y0 + y1) / 2) < 4
            vistos.append(nome)
    assert sorted(vistos) == NOMES[:12]


def test_as_series_seguem_se_umas_as_outras_e_os_saltos_nao_gastam_linhas(tmp_path, prep):
    folha = _folha(prep)
    a, b = _gerar(tmp_path, folha, _textos(NOMES, x=85, y=35), fim=6, saltar=((2, 3),), prefixos=("A-", "B-"))
    assert [n for n, *_ in _palavras(a.dados, 0, r"Nome\d{4}x")] == NOMES[:4]
    assert [n for n, *_ in _palavras(b.dados, 0, r"Nome\d{4}x")] == NOMES[4:8]
    assert [n for n, *_ in _palavras(a.dados, 0, r"(?<![\de])\d{4}(?!\d)")][::2] == ["0001", "0004", "0005", "0006"]


def test_linhas_a_menos_deixam_bilhetes_sem_texto_e_a_mais_nao_entram(tmp_path, prep):
    folha = _folha(prep)
    [r] = _gerar(tmp_path, folha, _textos(["Ana", "", "Rui"]))
    assert [n for i in range(r.paginas) for n, *_ in _palavras(r.dados, i, "Ana|Rui")] == ["Ana", "Rui"]
    [r] = _gerar(tmp_path, folha, _textos(NOMES), fim=2)
    assert [n for n, *_ in _palavras(r.dados, 0, r"Nome\d{4}x")] == NOMES[:2]


def test_um_texto_com_algarismos_nao_se_confunde_com_os_numeros_dos_bilhetes(tmp_path, prep):
    _gerar(tmp_path, _folha(prep), _textos(["0001", "0001 0002", "912345678", "Turma 2026"] * 3))           # `_gerar` confirma que a verificacao passa


def test_a_verificacao_da_por_textos_que_nao_entraram(tmp_path, prep, monkeypatch):
    monkeypatch.setattr(core.motor.Documento, "escrever_textos", lambda *a: None)
    [r] = core.gerar(core.Trabalho(tmp_path, "n", 1, 5, None, 4, textos=_textos(["Ana"])), _folha(prep), em_memoria=True)
    assert not r.ok


def test_sem_textos_nada_muda(tmp_path, prep, monkeypatch):
    """Nem um byte: o PDF de sempre, sem passar pelo codigo novo; e em memoria sai o mesmo que em disco."""
    monkeypatch.setattr(core.motor.Documento, "escrever_textos", lambda *a: pytest.fail("escreveu textos"))
    monkeypatch.setattr(tb, "arranjar", lambda *a: pytest.fail("arranjou textos"))
    folha = _folha(prep)
    tr = core.Trabalho(tmp_path, "n", 1, 12, None, 4, verso="Regras")
    [em_disco] = core.gerar(tr, folha)
    [em_memoria] = core.gerar(tr, folha, em_memoria=True)
    assert em_disco.dados is None and em_disco.caminho.read_bytes() == em_memoria.dados and b"/T0" not in em_memoria.dados


def test_a_previa_mostra_os_da_1a_folha(prep):
    folha = _folha(prep)
    pdf = core.pdf_da_previa(folha, 1, 4, 12, textos=_textos(NOMES, x=85, y=35, tamanho=10), por_pilha=True)
    assert _prova(pdf, [0], folha) == ["0001", "0004", "0007", "0009", "0011"]
    tr = core.Trabalho(Path(), "n", 1, 12, None, 4, textos=_textos(["Ana"]))
    sem = core.Trabalho(Path(), "n", 1, 12, None, 4)
    assert pedido.previa_png(folha, tr, 50) != pedido.previa_png(folha, sem, 50)


# ------------------------------------------------------------------ o texto que nao cabe ou nao tem letra
def test_um_nome_comprido_encolhe_passa_a_duas_linhas_e_nunca_sai_da_caixa(prep):
    w, h = core.verso.caixa_do_texto(prep.info)
    nomes = ["Ana", "Maria da Conceição Vasconcelos", "João Pedro de Vasconcelos e Sousa Albuquerque de Magalhães e Meneses", "王小明", "Ольга Иванова"]
    for x, y in ((50, 50), (80, 50), (43, 79), (50, 0), (50, 100), (8, 20)):
        for a in tb.arranjar(_textos(nomes[:2] if x == 8 else nomes, x=x, y=y), prep.info):
            x0, y0, x1, y1 = a.ret
            assert -0.01 <= x0 and x1 <= w + 0.01 and -0.01 <= y0 and y1 <= h + 0.01 and len(a.linhas) <= 2 and a.tamanho >= tb.TAMANHO_MIN
            assert abs((x0 + x1) / 2 - w * x / 100) < 0.01
    um, dois, tres, *_ = tb.arranjar(_textos(nomes, x=80, y=50), prep.info)
    assert um.tamanho == 14 > dois.tamanho > tres.tamanho and len(um.linhas) == 1 and len(tres.linhas) == 2
    assert " ".join(x[3] for x in tres.linhas) == nomes[2]


def test_os_erros_dizem_as_linhas_e_nunca_o_texto(prep):
    for nomes, chave, linhas in ((["Ana", "Segredo 🎉", "x", "محمد"], "err_textos_letra", "3, 5"), (["Ana"] + ["Segredo " * 60] * 12, "err_textos_comprido", "3, 4, 5, 6, 7, 8, 9, 10…")):
        with pytest.raises(core.ErroRifas) as e:
            tb.arranjar(_textos(nomes), prep.info)
        assert (e.value.chave, e.value.params) == (chave, {"linhas": linhas})
        assert linhas in str(e.value) and "Segredo" not in str(e.value) and "?" not in str(e.value)
    assert erro_de(tb.arranjar, _textos(["a"] * (tb.MAX_BILHETES + 1)), prep.info)[1:] == ("err_textos_muitos", {"max": tb.MAX_BILHETES})


def test_um_modelo_em_que_nao_se_percebe_o_bilhete_recusa_se(prep):
    from dataclasses import replace
    assert erro_de(tb.arranjar, _textos(["Ana"]), replace(prep.info, versos=()))[1] == "err_textos_modelo"


def test_avisa_se_um_texto_tapa_o_numero(tmp_path, prep):
    folha = _folha(prep)
    tr = core.Trabalho(tmp_path, "n", 1, 5, None, 4)

    def tapam(x, y, **kw):
        t = _textos(["Ana Silva"], x=x, y=y)
        logs = []
        tr_ = core.Trabalho(tmp_path, "n", 1, 5, None, 4, textos=t, **kw)
        core.gerar(tr_, folha, lambda m: logs.append(m.chave), em_memoria=True)
        assert ("aviso_textos_tapam" in logs) == core.motor.textos_tapam(folha, tr_, tb.arranjar(t, folha.info), kw.get("qr"), 4)
        return "aviso_textos_tapam" in logs
    assert tapam(83, 20) and not tapam(*tb.sugestao(folha.info)) and not tapam(87, 50)
    assert not tapam(80, 83) and tapam(80, 83, qr=core.qr.Qr("https://e.pt", b"x" * 16, "n", core.lugares.AUTO))
    assert not core.motor.textos_tapam(folha, tr, [None])


def test_escreve_a_branco_sobre_um_fundo_escuro(prep):
    arranjos = tb.arranjar(_textos(["Ana"]), prep.info)
    tamanho = (round(prep.info.largura), round(prep.info.altura))
    assert tb.cor(prep.info, arranjos, Image.new("L", tamanho, 30), 1.0) == 1.0
    assert tb.cor(prep.info, arranjos, Image.new("L", tamanho, 230), 1.0) == 0.0 == tb.cor(prep.info, [None], Image.new("L", tamanho, 0), 1.0)


def test_o_pdf_nao_diz_os_nomes_nos_metadados_e_repete_a_letra_uma_so_vez(tmp_path, prep):
    from pypdf import PdfReader
    [r] = _gerar(tmp_path, _folha(prep), _textos(NOMES))
    leitor = PdfReader(io.BytesIO(r.dados))
    assert "Nome" not in str(leitor.metadata)
    letras = {str(f["/BaseFont"]): f.indirect_reference.idnum for p in leitor.pages for k, x in p["/Resources"]["/XObject"].items() if k.startswith("/T")
              for f in (y.get_object() for y in x["/Resources"]["/Font"].values())}
    [sem] = core.gerar(core.Trabalho(tmp_path, "n", 1, 12, None, 4), _folha(prep), em_memoria=True)
    assert len(letras) <= 2 and r.dados.count(b"/FontFile2") == sem.dados.count(b"/FontFile2") + 1


# ------------------------------------------------------------------ a lista
@pytest.mark.parametrize("caso", CASOS, ids=[c["nome"] for c in CASOS])
def test_a_lista_le_se_como_no_site(caso):
    espera, t = caso["espera"], tb.ler_tabela(caso["texto"], caso["cabecalho"])
    assert t.cabecalho == espera["cabecalho"] and [list(c) for c in t.colunas] == espera["colunas"]
    assert [list(x) for x in t.coluna(espera["coluna"])] == espera["linhas"]


def test_uma_lista_estragada_da_erro():
    with pytest.raises(sorteio_lista.ErroLista):
        tb.ler_tabela('Nome;Mesa\n"Ana;1\n')


def test_a_contagem_avisa_e_diz_o_ate_certo():
    assert tb.contagem(8, 8) is None
    assert tb.contagem(8, 10) == ("web_textos_a_mais", {"linhas": 10, "bilhetes": 8, "n": 2})
    assert tb.contagem(8, 5) == ("web_textos_a_menos", {"linhas": 5, "bilhetes": 8, "n": 3})
    for passo in (1, 2, 5):
        for prefixos in ((), ("A-", "B-")):
            for linhas in (1, 2, 7, 30):
                t = core.Trabalho(Path(), "n", 1, 10, None, 4, saltar=((2, 3), (9, 9)), passo=passo, prefixos=prefixos)
                t.fim = tb.fim_certo(t, linhas)
                sobra = series.contar(t) - linhas
                assert 0 <= sobra < max(1, len(prefixos))
