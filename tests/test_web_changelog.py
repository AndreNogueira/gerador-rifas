"""O changelog do site: o formato do ficheiro, a API e a regra de que a 1.a versao e a que esta em producao."""
import re
from pathlib import Path

import pytest

pytest.importorskip("fastapi", reason="a webapp precisa do grupo `web` (uv sync)")
from core import i18n
from fastapi.testclient import TestClient
from web import VERSAO, changelog, seo
from web.app import criar_app


def test_le_versoes_seccoes_e_itens_com_continuacao():
    texto = ("# T\n\nintro\n\n## 1.2.0 — 2026-01-02\n\n### Novo\n- um\n- dois que continua\n  na linha seguinte\n\n### Corrigido\n- tres\n\n"
             "## 1.1.0 - 2025-12-31\n\n### Melhorado\n- quatro\n")
    e = changelog.ler(texto)
    assert [(x.versao, x.data) for x in e] == [("1.2.0", "2026-01-02"), ("1.1.0", "2025-12-31")]
    assert [(s.titulo, s.itens) for s in e[0].seccoes] == [("Novo", ["um", "dois que continua na linha seguinte"]), ("Corrigido", ["tres"])]
    assert e[1].seccoes[0].itens == ["quatro"]


def test_le_o_resumo_antes_da_primeira_seccao():
    e = changelog.ler("## 2.0.0 — 2026-01-02\n\n- Agora pode [isto](/criar)\n  e mais.\n\n### Novo\n- um\n\n## 1.0.0 — 2025-01-01\n\n### Novo\n- dois\n")
    assert e[0].resumo == ["Agora pode [isto](/criar) e mais."] and e[0].seccoes[0].itens == ["um"] and e[1].resumo == []


@pytest.mark.parametrize("lg", i18n.LINGUAS)
def test_o_resumo_da_4_0_liga_a_paginas_que_existem_em_todas_as_linguas(lg):
    (quatro,) = [e for e in changelog.entradas(lg) if e.versao == "4.0.0"]
    destinos = [changelog.LIGACAO.findall(i) for i in quatro.resumo]
    assert [[c for _, c in d] for d in destinos] == [["/sorteio"], ["/cartaz"], ["/calendario-de-atividades"], ["/criar"], ["/criar"]]
    assert {c for d in destinos for _, c in d} <= set(seo.ROTAS)


def test_o_resumo_do_pt_br_deriva_tambem_o_texto_das_ligacoes():
    resumo = " ".join(changelog.entradas("pt-br")[0].resumo)
    assert "[salvar o modelo" in resumo and "Os meus salvos" in resumo and "guardar" not in resumo


@pytest.mark.parametrize("lg", ["pt", "pt-br", "en", "de", "ja"])
def test_o_html_inicial_traz_o_resumo_com_o_prefixo_da_lingua(tmp_path, lg):
    casca = tmp_path / "dist"
    casca.mkdir()
    (casca / "index.html").write_text('<html lang="pt"><head><!--seo:cabecalho--></head><body><div id="raiz"><!--seo:corpo--></div></body></html>', encoding="utf-8")
    with TestClient(criar_app(armazenamento=tmp_path / "s", frontend=casca)) as c:
        pagina = c.get(seo.caminho_na_lingua("/changelog", lg)).text
    versao = pagina.split('<section id="4.0.0">')[1].split("</section>")[0]
    resumo = versao.split("<h3>")[0]
    prefixo = "" if lg == "pt" else f"/{lg}"
    assert re.findall(r'<a href="([^"]+)">', resumo) == [prefixo + c for c in ("/sorteio", "/cartaz", "/calendario-de-atividades", "/criar", "/criar")]
    assert "](/" not in pagina


@pytest.mark.parametrize("lg", list(i18n.LINGUAS))
def test_o_html_do_changelog_fica_abaixo_de_15_kb(lg, monkeypatch):
    """#417: medido com a casca do frontend (`index.html`), em bytes e sem compressao."""
    casca = (Path(__file__).resolve().parents[1] / "src/web/frontend/index.html").read_text(encoding="utf-8")
    render = lambda: seo.renderizar(casca, seo.ROTAS["/changelog"], "https://gerador-rifas-cv35.onrender.com", lg)
    pagina = render()
    assert len(pagina.encode()) < 15_000, len(pagina.encode())
    reais = changelog.entradas(lg)
    assert all(f'<section id="{e.versao}">' in pagina for e in reais[:6])
    # o pior caso: a versao mais recente vai por inteiro mesmo no limite do orcamento (a folga de 200 bytes e a das etiquetas)
    cheia = changelog.Entrada("9.0.0", "2026-01-01", [changelog.Seccao("x", ["y" * (seo.MAX_CHANGELOG_POR_INTEIRO - 200)])], [])
    monkeypatch.setattr(changelog, "entradas", lambda _: (cheia, *reais))
    pagina = render()
    assert "y" * 100 in pagina and len(pagina.encode()) < 15_000, len(pagina.encode())


def test_a_versao_mais_recente_so_vai_por_inteiro_se_couber(monkeypatch):
    """#417: por grande que a secção cresça, fica o resumo; das versões antigas nunca vão as secções."""
    def entrada(versao, itens):
        return changelog.Entrada(versao, "2026-01-01", [changelog.Seccao("Novo", [f"item {versao} {n}" for n in range(itens)])], [f"resumo {versao}"])

    for itens, inteira in ((3, True), (5000, False)):
        monkeypatch.setattr(changelog, "entradas", lambda lg, itens=itens: (entrada("2.0.0", itens), entrada("1.0.0", 1)))
        corpo = seo._body_changelog("pt")
        assert ("item 2.0.0 2" in corpo) is inteira and "resumo 2.0.0" in corpo and "resumo 1.0.0" in corpo and "item 1.0.0" not in corpo


def test_o_html_do_changelog_escapa_o_texto_e_so_liga_caminhos_do_site():
    saida = seo._em_linha('<script> [x](//fora) [y](javascript:a) [<i>](/criar)', "en")
    assert "<script>" not in saida and "<i>" not in saida and saida.count("<a ") == 1 and '<a href="/en/criar">&lt;i&gt;</a>' in saida


def test_o_ficheiro_real_esta_bem_formado_e_a_1a_versao_e_a_do_servico():
    todas = changelog.entradas()
    assert todas and todas[0].versao == VERSAO, "acrescenta uma entrada ao src/web/CHANGELOG.md por cada versao nova"
    versoes = [e.versao for e in todas]
    chaves = [tuple(int(p) for p in v.split(".")) for v in versoes]
    assert chaves == sorted(chaves, reverse=True) and len(set(versoes)) == len(versoes)     # da mais recente para a mais antiga, sem repetidas
    for e in todas:
        assert re.fullmatch(r"\d{4}-\d{2}-\d{2}", e.data)
        assert e.seccoes and all(s.itens for s in e.seccoes), e.versao
        assert {s.titulo for s in e.seccoes} <= {"Novo", "Melhorado", "Corrigido"}, e.versao


def test_a_api_devolve_o_changelog_e_nao_se_indexa(tmp_path):
    with TestClient(criar_app(armazenamento=tmp_path)) as c:
        r = c.get("/api/changelog")
        assert r.status_code == 200 and r.headers["x-robots-tag"] == "noindex, nofollow"
        d = r.json()
        assert d["entradas"][0]["versao"] == VERSAO
        assert d["entradas"][0]["seccoes"][0]["itens"]
