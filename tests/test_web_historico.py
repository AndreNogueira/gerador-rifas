"""O histórico permanente por dia (`web/historico.py`): grava o que acabou, preenche o passado que ainda há, e serve a vista de mais de 90 dias."""
import os
from datetime import date

import pytest

pytest.importorskip("fastapi", reason="a webapp precisa do grupo `web` (uv sync)")
from fastapi.testclient import TestClient
from test_web_relatorio import INDEX, LISBOA, TOKEN, metricas_com_dados, ts
from web import historico
from web.app import criar_app
from web.historico import HistoricoDiario


@pytest.fixture(autouse=True)
def _ambiente(monkeypatch):
    for nome in ("ADMIN_TOKEN", "CLAUDE_TOKEN", "RELATORIO_FUSO", "DATABASE_URL", "RESEND_API_KEY", "RELATORIO_EMAIL_PARA"):
        monkeypatch.delenv(nome, raising=False)


def preparar(tmp_path):
    m, _ = metricas_com_dados(tmp_path)
    return m, HistoricoDiario(caminho=tmp_path / "h.sqlite3")


def test_grava_o_que_ha_na_base_e_so_depois_dos_dados_existirem(tmp_path):
    m, h = preparar(tmp_path)
    assert historico.gravar_pendentes(h, m, None, LISBOA, ts(2026, 11, 19, 1)) == 9        # de 10 a 18 de novembro (o dia 9 é parcial: o 1.º registo é às 8h)
    dias = sorted(h.dias("2026-01-01", "2026-12-31"))
    assert dias[0] == "2026-11-10" and dias[-1] == "2026-11-18" and "2026-11-19" not in dias and "2026-11-09" not in dias
    ler = dict(h.ler("2026-11-18", "2026-11-18"))["2026-11-18"]
    assert ler["sessoes"] == {"Sessões": 5} and ler["numeros"] == {"Números": 6000.0}
    assert "comentarios" not in ler                                  # só o que não é zero


def test_nao_grava_antes_das_zero_e_cinco_nem_duas_vezes(tmp_path):
    m, h = preparar(tmp_path)
    assert historico.gravar_pendentes(h, m, None, LISBOA, ts(2026, 11, 19, 0, 2)) == 0
    assert historico.gravar_pendentes(h, m, None, LISBOA, ts(2026, 11, 19, 0, 6)) == 9
    assert historico.gravar_pendentes(h, m, None, LISBOA, ts(2026, 11, 19, 9)) == 0          # ontem já está: nem consulta a base
    assert historico.gravar_pendentes(None, m, None, LISBOA, ts(2026, 11, 19, 9)) == 0


def test_a_base_em_baixo_nao_grava_zeros_falsos(tmp_path):
    m, h = preparar(tmp_path)
    m._consultar = lambda *a, **k: (setattr(m, "erro_bd", True), [])[1]
    assert historico.gravar_pendentes(h, m, None, LISBOA, ts(2026, 11, 19, 1)) == 0 and h.total() == 0


class TabelaDaApi:
    """`Chaves.uso_por_dia` e `Partilhas.criadas_por_dia`: falham as primeiras `falhas` vezes."""
    def __init__(self, falhas):
        self.falhas, self.chamadas = falhas, 0

    def _ler(self, linhas):
        self.chamadas += 1
        if self.falhas > 0:
            self.falhas -= 1
            raise RuntimeError("a base nao respondeu")
        return linhas

    def uso_por_dia(self, desde):
        return self._ler([((date(2026, 11, 18) - date(1970, 1, 1)).days, 700, 3, 1)])

    def criadas_por_dia(self, desde, desvio_s=0):
        return self._ler([((date(2026, 11, 18) - date(1970, 1, 1)).days, 4)])


@pytest.mark.parametrize("em_baixo", ["chaves", "partilhas"])
def test_um_dia_a_que_faltam_numeros_nao_se_grava_e_corrige_se_a_seguir(tmp_path, em_baixo, caplog):
    """Uma falha às 00:10 deixava o dia sem `api_numeros` para sempre (#454)."""
    from types import SimpleNamespace

    from web import admin

    m, h = preparar(tmp_path)
    tabelas = {"chaves": TabelaDaApi(0), "partilhas": TabelaDaApi(0)} | {em_baixo: TabelaDaApi(1)}
    extras = admin.paineis_de_outras_tabelas(SimpleNamespace(**tabelas), exigir=True)
    assert historico.gravar_pendentes(h, m, extras, LISBOA, ts(2026, 11, 19, 0, 10)) == 0 and h.total() == 0
    outro = HistoricoDiario(caminho=tmp_path / "h.sqlite3")                                         # mesmo depois de reiniciar
    assert historico.gravar_pendentes(outro, m, extras, LISBOA, ts(2026, 11, 19, 0, 15)) == 9
    dia = dict(outro.ler("2026-11-18", "2026-11-18"))["2026-11-18"]
    assert dia["api_numeros"] == {"Números": 700} and dia["partilhas"] == {"Criados": 4}
    assert "RuntimeError" in caplog.text and "nao respondeu" not in caplog.text                       # só a classe


def test_uma_falha_que_nao_passa_nao_mantem_a_base_acordada(tmp_path):
    from types import SimpleNamespace

    from web import admin

    m, h = preparar(tmp_path)
    chaves = TabelaDaApi(10**6)
    extras = admin.paineis_de_outras_tabelas(SimpleNamespace(chaves=chaves, partilhas=None), exigir=True)
    for ronda in range(23 * 12):                                                                    # um dia de rondas de 5 em 5 minutos
        historico.gravar_pendentes(h, m, extras, LISBOA, ts(2026, 11, 19, 0, 10) + ronda * 300)
    assert chaves.chamadas <= 27 and h.total() == 0 and h.feito_ate == ""


def test_uma_consulta_sem_resposta_a_meio_tambem_conta(tmp_path):
    """As primeiras consultas ainda na pausa de uma falha e as últimas já com resposta: `erro_bd` acaba em falso, mas o dia tinha zeros falsos."""
    m, h = preparar(tmp_path)
    original, vezes = m._consultar, []

    def consultar(*a, **k):
        vezes.append(1)
        if len(vezes) == 1:
            m.sem_resposta += 1
            return []
        return original(*a, **k)
    m._consultar = consultar
    assert historico.gravar_pendentes(h, m, None, LISBOA, ts(2026, 11, 19, 1)) == 0 and m.erro_bd is False and h.total() == 0
    assert historico.gravar_pendentes(h, m, None, LISBOA, ts(2026, 11, 19, 1, 5)) == 9


def test_regravar_um_dia_substitui_o_resumo(tmp_path):
    _, h = preparar(tmp_path)
    h.gravar("2026-11-18", {"sessoes": {"Sessões": 1}}, 1)
    h.gravar("2026-11-18", {"sessoes": {"Sessões": 9}}, 2)
    assert h.total() == 1 and h.ler("2026-11-18", "2026-11-18") == [("2026-11-18", {"sessoes": {"Sessões": 9}})]


def test_a_vista_historica_tem_a_mesma_forma_e_marca_os_dias_sem_registo(tmp_path):
    m, h = preparar(tmp_path)
    historico.gravar_pendentes(h, m, None, LISBOA, ts(2026, 11, 19, 1))
    ev = historico.evolucao_historica(h, m, None, LISBOA, 200, ts(2026, 11, 19, 12))
    assert ev["origem"] == "historico" and ev["dias"] == 200 and len(ev["dias_lista"]) == 200 and ev["dias_lista"][-1] == "2026-11-18"
    sessoes = next(p for p in ev["paineis"] if p["id"] == "sessoes")["series"][0]["valores"]
    assert sessoes[-1] == 5 and sessoes[-2] == 2 and sessoes[0] is None and ev["dias_com_dados"] == 9      # o passado sem registo é «sem dados», não zero
    assert all({"id", "grupo", "titulo", "series", "tipo", "unidade", "agregado", "rotulos", "explica"} <= set(p) for p in ev["paineis"])
    assert date.fromisoformat(ev["dias_lista"][0]) < date(2026, 5, 4)


# ------------------------------------------------------------------ as duas vistas (base e histórico) dão os mesmos números (#345)
def _series(ev, id_):
    return {s["nome"]: s for s in next(p for p in ev["paineis"] if p["id"] == id_)["series"]}


def _media(valores):
    reais = [v for v in valores if v is not None]
    return sum(reais) / len(reais)


def metricas_com_dias_vazios(tmp_path):
    """Um dia com medições (LCP 4000 ms, uma geração de 20 s, 1 geração em 4 sessões), um com sessões e nenhuma geração, e dias sem nada."""
    from test_web_relatorio import Relogio
    from web.metricas import Metricas

    rel = Relogio(ts(2026, 11, 9, 8))
    m = Metricas(tmp_path / "m.sqlite3", relogio=rel)
    rel.t = ts(2026, 11, 12, 10)
    for _ in range(4):
        m.evento("sessao", "pt", "premiado", "computador")
    m.evento("geracao", "ok", v1=20.0, v2=100.0, v3=5.0)
    m.evento("desempenho", "movel", v1=4000, v2=50, v3=100)
    rel.t = ts(2026, 11, 14, 10)
    for _ in range(4):
        m.evento("sessao", "pt", "premiado", "computador")
    rel.t = ts(2026, 11, 19, 0, 30)
    return m


def test_o_historico_da_os_mesmos_numeros_que_a_base_nos_dias_sem_medicoes(tmp_path):
    m, h = metricas_com_dias_vazios(tmp_path), HistoricoDiario(caminho=tmp_path / "h.sqlite3")
    historico.gravar_pendentes(h, m, None, LISBOA, ts(2026, 11, 19, 1))
    base = m.evolucao(90, 0, None, ts(2026, 11, 18, 23))
    hist = historico.evolucao_historica(h, m, None, LISBOA, 90, ts(2026, 11, 19, 12))
    assert base["dias_lista"] == hist["dias_lista"]
    for painel, serie, certo in (("lcp", "Telemóvel", 4000.0), ("duracao", "Mediana", 20.0)):
        a, b = _series(base, painel)[serie]["valores"], _series(hist, painel)[serie]["valores"]
        assert a == b and _media(b) == certo                              # antes, o histórico fazia a média com zeros
    a, b = _series(base, "funil")["Sessões que geraram"], _series(hist, "funil")["Sessões que geraram"]
    assert a["resumo"] == b["resumo"] == 12.5 and a["valores"] == b["valores"] and [v for v in b["valores"] if v is not None] == [25.0, 0.0]


def test_os_dias_gravados_a_antiga_nao_viram_zeros_e_marcam_ate_quando_incluem_robos(tmp_path):
    m, h = metricas_com_dias_vazios(tmp_path), HistoricoDiario(caminho=tmp_path / "h.sqlite3")
    h.gravar("2026-11-10", {"sessoes": {"Sessões": 676}}, 1)               # como se gravava: sem a marca, sem os zeros
    h.gravar("2026-11-11", {"sessoes": {"Sessões": 1}, "geracoes": {"Concluída": 1}, "funil": {"Sessões que geraram": 100.0}, "lcp": {"Telemóvel": 3000}}, 1)
    historico.gravar_pendentes(h, m, None, LISBOA, ts(2026, 11, 19, 1))
    ev = historico.evolucao_historica(h, m, None, LISBOA, 200, ts(2026, 11, 19, 12))
    assert ev["robos_incluidos_ate"] == "2026-11-11"
    assert [v for v in _series(ev, "lcp")["Telemóvel"]["valores"] if v is not None] == [3000, 4000.0]
    s = _series(ev, "funil")["Sessões que geraram"]
    assert [v for v in s["valores"] if v is not None] == [0.0, 100.0, 25.0, 0.0] and s["resumo"] == 0.3        # 2 em 685
    assert _series(ev, "sessoes")["Sessões"]["valores"][-1] == 0           # uma contagem que não se gravou continua a ser zero


def test_as_rifas_por_tamanho_entram_no_historico_e_completam_os_dias_ja_gravados(tmp_path):
    m, h = metricas_com_dias_vazios(tmp_path), HistoricoDiario(caminho=tmp_path / "h.sqlite3")
    h.gravar("2026-11-12", {"geracoes": {"Concluída": 1}, "sessoes": {"Sessões": 4}}, 1)        # gravado antes de existir o painel, com os eventos ainda na base
    h.gravar("2026-11-13", {"geracoes": {"Concluída": 7}}, 1)                                   # os eventos deste dia já não estão todos: não se inventa
    historico.gravar_pendentes(h, m, None, LISBOA, ts(2026, 11, 19, 1))
    dias = dict(h.ler("2026-11-12", "2026-11-13"))
    assert dias["2026-11-12"] == {"geracoes": {"Concluída": 1}, "sessoes": {"Sessões": 4}, "rifas_tamanho": {"até 100": 1}}
    assert "rifas_tamanho" not in dias["2026-11-13"]
    assert [d for d, _ in h.sem_tamanhos("2026-01-01", "2026-12-31")] == ["2026-11-13"]
    ev = historico.evolucao_historica(h, m, None, LISBOA, 200, ts(2026, 11, 19, 12))
    s = _series(ev, "rifas_tamanho")
    assert list(s)[:2] == ["até 100", "101–500"] and sum(s["até 100"]["valores"][-9:]) == 1


@pytest.fixture
def admin(tmp_path, monkeypatch):
    monkeypatch.setenv("ADMIN_TOKEN", TOKEN)
    dist = tmp_path / "dist"
    dist.mkdir()
    (dist / "index.html").write_text(INDEX, encoding="utf-8")
    c = TestClient(criar_app(frontend=dist, armazenamento=tmp_path / "dados"), headers={"X-Lingua": "pt"})
    c.post("/api/admin/entrar", json={"token": TOKEN})
    return c


def test_o_painel_serve_mais_de_90_dias_a_partir_do_historico(admin):
    admin.app.state.servico.historico.gravar("2026-01-05", {"sessoes": {"Sessões": 12}}, 1)
    assert admin.get("/api/admin/evolucao", params={"dias": 90}).json().get("origem") is None             # até 90 dias: a vista de sempre
    r = admin.get("/api/admin/evolucao", params={"dias": 730})
    assert r.status_code == 200 and r.json()["origem"] == "historico" and r.json()["dias"] == 730
    assert admin.get("/api/admin/evolucao", params={"dias": 731}).status_code == 422


# ------------------------------------------------------------------ o upsert a sério, no Postgres (TEST_DATABASE_URL: um Postgres descartável)
URL_PG = os.environ.get("TEST_DATABASE_URL", "")


@pytest.mark.skipif(not URL_PG, reason="sem TEST_DATABASE_URL")
def test_postgres_grava_le_e_substitui():
    import psycopg

    with psycopg.connect(URL_PG, autocommit=True) as lig:
        lig.execute("DROP TABLE IF EXISTS historico_diario")
    h = HistoricoDiario(url_bd=URL_PG)
    h.gravar("2026-11-01", {"geracoes": {"Concluída": 1}}, 1)
    h.gravar("2026-11-02", {"geracoes": {"Com avisos": 1}, "rifas_tamanho": {"até 100": 1}}, 1)
    assert h.sem_tamanhos("2026-11-01", "2026-11-30") == [("2026-11-01", {"geracoes": {"Concluída": 1}})]
    h._executar("DELETE FROM historico_diario")
    h.gravar("2026-11-18", {"sessoes": {"Sessões": 1}}, 1)
    h.gravar("2026-11-18", {"sessoes": {"Sessões": 9}}, 2)
    h.gravar("2026-11-17", {"sessoes": {"Sessões": 3}}, 2)
    assert h.total() == 2 and h.primeiro() == "2026-11-17"
    assert h.ler("2026-11-17", "2026-11-18") == [("2026-11-17", {"sessoes": {"Sessões": 3}}), ("2026-11-18", {"sessoes": {"Sessões": 9}})]


# ------------------------------------------------------------------ as marcas de versão nos gráficos
def test_cada_versao_marca_o_dia_em_que_arrancou_pela_primeira_vez(tmp_path):
    from web import VERSAO

    m, rel = metricas_com_dados(tmp_path)
    rel.t = ts(2026, 11, 15, 10)
    m.evento("arranque", "3.99.0")
    rel.t = ts(2026, 11, 17, 10)
    m.evento("arranque", "3.99.0")                                    # outro arranque da mesma versão (adormecer/acordar): não é uma versão nova
    m.evento("arranque", "")                                           # arranques antigos sem versão: ignoram-se
    assert m.evolucao(15, 0, None, ts(2026, 11, 18, 23))["versoes"] == [{"dia": "2026-11-09", "versao": VERSAO}, {"dia": "2026-11-15", "versao": "3.99.0"}]
    assert m.evolucao(5, 0, None, ts(2026, 11, 18, 23))["versoes"] == [{"dia": "2026-11-15", "versao": "3.99.0"}]       # fora da janela, fora das marcas


def test_o_historico_guarda_as_versoes_do_dia_e_a_vista_longa_devolve_as(tmp_path):
    m, rel = metricas_com_dados(tmp_path)
    rel.t = ts(2026, 11, 15, 10)
    m.evento("arranque", "3.99.0")
    rel.t = ts(2026, 11, 19, 0, 30)
    h = HistoricoDiario(caminho=tmp_path / "h.sqlite3")
    historico.gravar_pendentes(h, m, None, LISBOA, ts(2026, 11, 19, 1))
    assert dict(h.ler("2026-11-15", "2026-11-15"))["2026-11-15"]["_versoes"] == ["3.99.0"]
    ev = historico.evolucao_historica(h, m, None, LISBOA, 200, ts(2026, 11, 19, 12))
    assert {"dia": "2026-11-15", "versao": "3.99.0"} in ev["versoes"]
    assert all("_versoes" != p["id"] for p in ev["paineis"])


def test_o_relatorio_diario_diz_que_versao_chegou_nesse_dia(tmp_path):
    from web import relatorio

    m, rel = metricas_com_dados(tmp_path)
    rel.t = ts(2026, 11, 18, 10)
    m.evento("arranque", "3.99.0")
    rel.t = ts(2026, 11, 19, 0, 30)
    d = relatorio.montar(m, None, date(2026, 11, 18), LISBOA)
    assert any("Chegou a versão 3.99.0" in t for _, t in d["alertas"])
