"""Os erros de JavaScript dos visitantes (#346): só códigos de listas fechadas, um por linha, sem a mensagem, a pilha, o IP nem o User-Agent."""
import json
import re
from pathlib import Path

import pytest

pytest.importorskip("fastapi", reason="a webapp precisa do grupo `web` (uv sync)")
from core import i18n
from fastapi.testclient import TestClient
from web import textos_legais
from web.app import criar_app
from web.modelos import CLASSES_DE_ERRO

INDEX = '<!doctype html><html lang="pt"><head><!--seo:cabecalho--></head><body><div id="raiz"><!--seo:corpo--></div></body></html>'
PC = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/150 Safari/537.36"
FONTE = Path(__file__).resolve().parents[1] / "src" / "web" / "frontend" / "src" / "erroCliente.ts"


@pytest.fixture
def c(tmp_path, monkeypatch):
    for nome in ("ADMIN_TOKEN", "CLAUDE_TOKEN", "DATABASE_URL"):
        monkeypatch.delenv(nome, raising=False)
    dist = tmp_path / "dist"
    dist.mkdir()
    (dist / "index.html").write_text(INDEX, encoding="utf-8")
    return TestClient(criar_app(frontend=dist, armazenamento=tmp_path / "dados"), headers={"X-Lingua": "pt"})


def avisar(c, ua=PC, **corpo):
    return c.post("/api/erro-cliente", json={"tipo": "erro", "pagina": "/sorteio", "classe": "TypeError", **corpo}, headers={"User-Agent": ua}).status_code


def eventos(c):
    m = c.app.state.servico.metricas
    m.descarregar(tudo=True)
    return m._consultar("SELECT a, b, c, v1, v2, v3 FROM eventos WHERE tipo = 'erro_cliente' ORDER BY a, b", atualizar=False)


def test_guarda_so_o_tipo_a_pagina_e_a_classe_e_mostra_os_por_dia_na_saude(c):
    assert avisar(c) == 204
    assert avisar(c, tipo="promessa", classe="outra", pagina="/") == 204
    assert avisar(c, tipo="carregamento", classe="", pagina="/rifas-para-escolas") == 204
    assert eventos(c) == [("carregamento", "/rifas-para-escolas", "", 0, 0, 0), ("erro", "/sorteio", "TypeError", 0, 0, 0), ("promessa", "/", "outra", 0, 0, 0)]
    d = c.app.state.servico.metricas.evolucao(1)
    por = {p["id"]: p for p in d["paineis"]}
    assert por["erros_browser"]["grupo"] == por["erros_browser_paginas"]["grupo"] == "Saúde"
    assert {s["nome"]: s["valores"] for s in por["erros_browser"]["series"]} == {"Erro (TypeError)": [1], "Promessa rejeitada (outra)": [1], "Ficheiro que não carregou": [1]}
    assert {s["nome"]: s["valores"] for s in por["erros_browser_paginas"]["series"]} == {"/sorteio": [1], "/": [1], "/rifas-para-escolas": [1]}


@pytest.mark.parametrize("corpo", [{"mensagem": "segredo da Maria"}, {"pilha": "at segredo"}, {"classe": "segredo da Maria"}, {"tipo": "segredo"}, {"pagina": "/" + "x" * 200}])
def test_o_que_nao_e_um_codigo_conhecido_recusa_se_sem_o_guardar_nem_devolver(c, corpo):
    r = c.post("/api/erro-cliente", json={"tipo": "erro", "pagina": "/sorteio", "classe": "Error", **corpo}, headers={"User-Agent": PC})
    assert r.status_code == 422 and "segredo" not in r.text
    assert eventos(c) == []


def test_uma_pagina_que_nao_existe_conta_como_outra_e_nada_identifica_quem_visita(c):
    assert avisar(c, pagina="/a-minha-rifa-secreta") == 204
    assert eventos(c) == [("erro", "outra", "TypeError", 0, 0, 0)]
    tudo = json.dumps(eventos(c)) + json.dumps(c.app.state.servico.metricas.evolucao(1))
    for segredo in ("secreta", "testclient", "Chrome", "Mozilla"):
        assert segredo not in tudo


def test_os_robos_nao_contam_e_ha_um_limite_por_ip_so_para_isto(c):
    assert avisar(c, ua="Googlebot/2.1 (+http://www.google.com/bot.html)") == 204
    assert eventos(c) == []
    assert [avisar(c) for _ in range(12)].count(429) == 3                       # 10 por minuto, com o do robô
    assert c.post("/api/desempenho", json={"lcp": 1, "cls": 0, "inp": 0}).status_code == 204        # o resto do site não fica preso


def test_as_classes_do_browser_sao_as_do_servidor():
    lista = re.search(r"export const CLASSES = \[(.*?)\];", FONTE.read_text(encoding="utf-8"), re.S)[1]
    assert tuple(re.findall(r'"(\w+)"', lista)) == CLASSES_DE_ERRO


@pytest.mark.parametrize("lg", list(i18n.LINGUAS))
def test_a_privacidade_explica_os_erros_em_cada_lingua(lg):
    paragrafos = [p for s in textos_legais.privacidade(lg)["seccoes"] for p in s["paragrafos"]]
    assert [("IP" in p) for p in paragrafos if "TypeError" in p] == [True]
