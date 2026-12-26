"""#498: numerar por pilha. Cada posicao da folha leva numeros seguidos da primeira a ultima folha de CADA ficheiro, para os montes sairem por ordem
depois de cortar. Um erro aqui sai impresso: le-se no PDF gerado onde esta cada numero, em vez de se confiar na conta que o motor fez."""
import io
import math
import re
from collections import defaultdict
from pathlib import Path

import pypdfium2 as pdfium
import pytest

import core
from core import controlo, guardados, guardados_armazem, pedido, pedido_ficheiro, qr, series
from core.motor import em_linhas, inicios_das_pilhas, linhas_de_numeros, numeros_da_previa


@pytest.fixture(scope="module")
def prep5(fx):
    """O modelo ja traz 5 bilhetes por pagina, cada um com o numero duas vezes (talao e bilhete)."""
    return core.preparar(fx("template_exemplo.pdf"), fx("digitos_exemplo.pdf"))


@pytest.fixture(scope="module")
def folha5(fx):
    """Uma so rifa no modelo: a app enche a folha com 5."""
    return core.preparar(fx("template_exemplo_1_rifa.pdf"), fx("digitos_exemplo.pdf")).com_folha("A4", 5)


def _posicoes(pdf, digitos: int = 4) -> list[dict]:
    """Por pagina, {sitio (x, y arredondados): numero}: o centro da caixa de cada numero desenhado."""
    doc, saida = pdfium.PdfDocument(pdf if isinstance(pdf, bytes) else str(pdf)), []
    for pagina in doc:
        tp, sitios = pagina.get_textpage(), {}
        texto = "".join(tp.get_text_range(i, 1) or " " for i in range(tp.count_chars()))
        for m in re.finditer(rf"(?<!\d)\d{{{digitos}}}(?!\d)", texto):
            if m[0] == "2099":                                                      # o ano do sorteio, no proprio modelo
                continue
            caixas = [tp.get_charbox(i) for i in range(*m.span())]
            x = (min(c[0] for c in caixas) + max(c[2] for c in caixas)) / 2
            y = (min(c[1] for c in caixas) + max(c[3] for c in caixas)) / 2
            sitios[round(x / 6), round(y / 6)] = m[0]
        tp.close()
        pagina.close()
        saida.append(sitios)
    doc.close()
    return saida


def _montes(paginas: list[dict]) -> list[list[str]]:
    """O que a guilhotina faz: para cada sitio da folha, os numeros de cima para baixo. Junta os sitios vizinhos (os algarismos nao tem todos a mesma largura)."""
    montes: dict = defaultdict(list)
    for f, sitios in enumerate(paginas):
        for (x, y), n in sitios.items():
            chave = next((k for k in montes if abs(k[0] - x) <= 1 and abs(k[1] - y) <= 1), (x, y))
            montes[chave].append((f, n))
    for folhas in montes.values():
        assert [f for f, _ in folhas] == list(range(len(folhas)))                   # sem buracos: um monte so acaba mais cedo no fim
    return [[n for _, n in folhas] for folhas in montes.values()]


# ------------------------------------------------------------------ a conta
@pytest.mark.parametrize("qtd", [1, 2, 4, 5, 6, 9, 10, 11, 23, 25, 96, 97])
@pytest.mark.parametrize("n", [1, 2, 5, 24])
def test_montes_seguidos_e_so_a_ultima_folha_incompleta(qtd, n):
    nums = list(range(100, 100 + qtd))
    linhas = em_linhas(nums, n, True)
    assert len(linhas) == math.ceil(qtd / n) == len(em_linhas(nums, n))
    assert [len(x) for x in linhas] == [len(x) for x in em_linhas(nums, n)]          # as folhas ficam tao cheias como folha a folha
    montes = [[linha[k] for linha in linhas if k < len(linha)] for k in range(len(linhas[0]))]
    assert [x for monte in montes for x in monte] == nums                            # um monte a seguir ao outro da a lista inteira, sem faltas nem repetidos
    assert linhas[0] == [nums[i] for i in inicios_das_pilhas(qtd, n)]


def test_casos_feitos_a_mao():
    assert linhas_de_numeros(1, 7, 3, 1, True) == [["1", "4", "6"], ["2", "5", "7"], ["3"]]
    assert linhas_de_numeros(1, 6, 3, 1, True) == [["1", "3", "5"], ["2", "4", "6"]]
    assert linhas_de_numeros(1, 2, 3, 1, True) == linhas_de_numeros(1, 2, 3, 1) == [["1", "2"]]
    assert linhas_de_numeros(5, 4, 3, 2, True) == []


@pytest.mark.parametrize("saltar", [(), ((3, 3),), ((1, 4), (2, 9), (12, 12)), ((5, 9), (7, 12), (1, 2), (20, 30), (22, 25)), ((0, 0), (40, 50))])
def test_numero_na_ordem_e_o_da_lista(saltar):
    lista = series.numeros(1, 60, saltar)
    assert [series.numero_na_ordem(1, saltar, i) for i in range(len(lista))] == lista


def test_a_previa_de_um_intervalo_enorme_nao_o_percorre(monkeypatch):
    def recusa(*a):
        raise AssertionError("montou a lista toda")
    monkeypatch.setattr(series, "numeros", recusa)
    # 998 999 997 numeros em 4 montes: 249 750 000 no 1.o e 249 749 999 nos outros; do 2.o numero em diante somam-se os 999 999 saltados
    assert numeros_da_previa(4, 1, 4, 999_999_996, ((2, 1_000_000),), True) == ["000000001", "250750000", "500499999", "750249998"]


# ------------------------------------------------------------------ no PDF
@pytest.mark.parametrize("modelo", ["prep5", "folha5"])
@pytest.mark.parametrize("kw", [
    dict(fim=25), dict(fim=23), dict(fim=21), dict(fim=4), dict(inicio=7, fim=48, por_ficheiro=20),
    dict(fim=30, saltar=((13, 13), (20, 22)), por_ficheiro=15), dict(fim=17, prefixos=("A-", "B-"), cor_por_serie=True),
])
def test_cada_sitio_da_folha_tem_numeros_seguidos_em_cada_ficheiro(request, tmp_path, modelo, kw):
    prep = request.getfixturevalue(modelo)
    tr = core.Trabalho(tmp_path, "R", por_pilha=True, **{"inicio": 1, "digitos": 4, **kw})
    partes, res = series.planear_partes(tr, 5), core.gerar(tr, prep)
    assert len(partes) == len(res) and all(r.ok for r in res), [r.erros for r in res]
    for parte, r in zip(partes, res):
        nums = [f"{x:04d}" for x in parte.numeros]
        assert r.caminho == parte.destino and r.paginas == math.ceil(len(nums) / 5)
        montes = _montes(_posicoes(r.caminho))
        por_bilhete = defaultdict(int)
        for monte in montes:
            i = nums.index(monte[0])
            assert monte == nums[i:i + len(monte)]                                   # seguidos na lista do ficheiro (sem os saltados)
            por_bilhete[tuple(monte)] += 1
        assert sorted(x for monte in por_bilhete for x in monte) == nums              # sem faltas nem repetidos
        assert set(por_bilhete.values()) == {prep.info.n_numeros[1]}                  # o talao leva o mesmo numero que o bilhete


def test_verificar_recusa_a_outra_ordem(tmp_path, prep5):
    seguido = core.gerar(core.Trabalho(tmp_path / "a", "R", 1, 23), prep5)[0].caminho
    pilha = core.gerar(core.Trabalho(tmp_path / "b", "R", 1, 23, por_pilha=True), prep5)[0].caminho
    normais, por_pilha = linhas_de_numeros(1, 23, 5, 4), linhas_de_numeros(1, 23, 5, 4, True)
    assert core.verificar(seguido, normais, prep5, 4) == [] == core.verificar(pilha, por_pilha, prep5, 4)
    assert len(core.verificar(seguido, por_pilha, prep5, 4)) == 5 == len(core.verificar(pilha, normais, prep5, 4))


@pytest.mark.parametrize("modelo", ["prep5", "folha5"])
@pytest.mark.parametrize("kw", [
    dict(fim=23), dict(fim=1000, por_ficheiro=300), dict(inicio=1, fim=500, saltar=((1, 100), (150, 160)), prefixos=("A-", "B-")), dict(fim=3),
])
def test_a_previa_e_a_primeira_folha_do_primeiro_ficheiro(request, tmp_path, modelo, kw):
    prep = request.getfixturevalue(modelo)
    tr = core.Trabalho(tmp_path, "R", por_pilha=True, **{"inicio": 1, "digitos": 4, **kw})
    primeira = _posicoes(core.gerar(tr, prep)[0].caminho)[0]
    previa = core.pdf_da_previa(prep, tr.inicio, tr.digitos, tr.fim, tr.prefixos[0] if tr.prefixos else "", None, tr.saltar, prefixos=tr.prefixos,
                                por_pilha=True, por_ficheiro=tr.por_ficheiro)
    assert _posicoes(previa) == [primeira]
    assert pedido.previa_png(prep, tr, dpi=60) == core.png_de_pagina(previa, 60)


def test_o_titulo_da_previa_diz_os_primeiros_montes(tmp_path):
    tr = core.Trabalho(tmp_path, "R", 1, 1000, por_ficheiro=300, por_pilha=True, prefixos=("A-", "B-"))
    assert pedido.titulo_da_previa(tr, 5) == ("previa_titulo_pilha", {"numeros": "A-0001, A-0061, A-0121…"})
    assert pedido.titulo_da_previa(core.Trabalho(tmp_path, "R", 1, 3, por_pilha=True), 5) == ("previa_titulo_pilha", {"numeros": "0001, 0002, 0003"})


def test_o_qr_segue_o_numero_da_sua_rifa(tmp_path, folha5):
    pytest.importorskip("segno")
    from pypdf import PdfReader
    q = qr.Qr("https://exemplo.pt", b"chave-de-teste-comprida", "Rifa")
    r = core.gerar(core.Trabalho(tmp_path, "R", 1, 12, prefixos=("A-",), por_pilha=True, qr=q, assinatura="exemplo.pt"), folha5)[0]
    doc = core.Documento(folha5, None, q, "", ("A-",))
    for pagina, linha in zip(PdfReader(str(r.caminho)).pages, linhas_de_numeros(1, 12, 5, 4, True), strict=True):
        rifas = pagina.get_contents().get_data().decode("latin-1").split("/Bg Do\n")[1:]
        assert len(rifas) == len(linha)
        assert all(doc._ops_qr("A-", n) in rifa for rifa, n in zip(rifas, linha))


def test_as_listas_continuam_crescentes(tmp_path):
    kw = dict(prefixos=("A-", "B-"), saltar=((3, 3),))
    normal, pilha = core.Trabalho(tmp_path, "R", 1, 40, **kw), core.Trabalho(tmp_path, "R", 1, 40, por_pilha=True, **kw)
    assert series.bilhetes(pilha) == series.bilhetes(normal) and [n for s, n in series.bilhetes(pilha) if s == "A"] == [f"A-{i:04d}" for i in range(1, 41) if i != 3]
    assert controlo.exportar_csv(pilha, series.bilhetes(pilha), "pt") == controlo.exportar_csv(normal, series.bilhetes(normal), "pt")


def test_sem_a_opcao_o_conteudo_e_o_de_sempre(tmp_path, prep5):
    a = core.gerar(core.Trabalho(tmp_path / "a", "R", 1, 23), prep5)[0].caminho
    b = core.gerar(core.Trabalho(tmp_path / "b", "R", 1, 23, por_pilha=False), prep5)[0].caminho
    assert a.read_bytes() == b.read_bytes()
    assert [sorted(set(p.values())) for p in _posicoes(a)] == linhas_de_numeros(1, 23, 5, 4)


# ------------------------------------------------------------------ guardar e repor
def test_o_ficheiro_de_pedido_leva_a_ordem():
    campos = {"inicio": "1", "fim": "9", "por_pilha": True}
    assert pedido_ficheiro.de_bytes(pedido_ficheiro.para_bytes(campos)) == campos
    assert "por_pilha" not in pedido_ficheiro.de_bytes(pedido_ficheiro.para_bytes({**campos, "por_pilha": "1"}))      # so um booleano serve


def test_um_guardado_leva_a_ordem_e_um_antigo_nao_a_inventa(tmp_path):
    g = guardados_armazem.de_pedido("R", {"inicio": "1", "fim": "9", "por_pilha": True}, "", "", 1)
    assert g.guardado.por_pilha == "1" and guardados_armazem.para_pedido(g)["por_pilha"] is True
    assert guardados_armazem.de_pedido("R", {"por_pilha": False}, "", "", 1).guardado.por_pilha == ""
    assert "por_pilha" not in guardados.opcoes(guardados.Guardado("velho"))
    (Path(tmp_path) / guardados_armazem.NOME_FICHEIRO).write_text('[{"nome": "velho", "fim": "9"}]', encoding="utf-8")
    assert "por_pilha" not in guardados_armazem.para_pedido(guardados_armazem.ler(tmp_path)[0])          # quem o usa repoe folha a folha (test_windows_janelas)


# ------------------------------------------------------------------ a ficha de encomenda, em todas as linguas
def test_a_ficha_com_a_ordem_cabe_numa_pagina_em_todas_as_linguas():
    pytest.importorskip("fastapi", reason="a webapp precisa do grupo `web` (uv sync)")
    from pypdf import PdfReader
    from web import rotas
    from core import ficha_encomenda, i18n
    for lg in i18n.LINGUAS:
        for marcas in (False, True):
            p = ficha_encomenda.Pedido(30000, 6000, "", True, marcas)
            rotulos = {**rotas._rotulos_ficha(lg, True), "rodape": "RODAPE"}
            paginas = PdfReader(io.BytesIO(ficha_encomenda.gerar(p, rotulos))).pages
            alturas = {}
            paginas[0].extract_text(visitor_text=lambda t, _cm, tm, _f, _s: alturas.setdefault(tm[5], t) if t.strip() else None)
            *corpo, rodape = sorted((y for y, t in alturas.items()), reverse=True)
            assert len(paginas) == 1 and corpo[-1] > rodape + 14, (lg, corpo[-1])
            texto = paginas[0].extract_text().replace("\n", "").replace(" ", "")
            assert rotulos["ordem_pilha"].replace(" ", "") in texto
        assert "ordem" not in rotas._rotulos_ficha(lg)
