"""O histórico permanente por dia: uma linha-resumo por dia na base, para ver a evolução de meses e anos.

PORQUÊ: os eventos brutos apagam-se aos 90 dias e os pedidos/sistema aos 35 (`metricas.py`). Depois da meia-noite (00:05, `RELATORIO_FUSO`) grava-se o que a vista
«Evolução diária» mostra para o dia que acabou (cada série do dia, só valores diferentes de zero) na tabela `historico_diario`; na primeira vez grava também os dias
que ainda estão na base (até 90). Cresce ~3 KB por dia (≈ 1 MB por ano). A vista com mais de 90 dias lê daqui (`GET /api/admin/evolucao?dias=365`).

NOTAS: os dias são os do fuso do relatório (não os do browser); o dia em curso não aparece; só há dias desde que o histórico existe; a janela de 90 dias do início usa
o desvio horário de ontem (um dia de mudança de hora fica uma hora desfasado). Só agregados, como o resto do painel. Sem `DATABASE_URL` vive no disco efémero.
"""
from __future__ import annotations

import json
import logging
import time
from datetime import date, datetime, timedelta
from datetime import time as hora_do_dia
from zoneinfo import ZoneInfo

from .bd_simples import BaseSql
from .metricas import _CONCLUIDAS, DIAS_MAXIMOS, RAZOES, juntar_resumos, novo_painel, razao
from .relatorio import DEPOIS_DAS, janela_do_dia

log = logging.getLogger("rifas.historico")

DIAS_HISTORICO_MAX = 730                     # dois anos
ESPERA_REPETIR_S = 300.0                     # depois de uma falha, a dobrar de cada vez…
ESPERA_MAXIMA_S = 3600.0                     # …até aqui: uma falha que não passa não pode manter o Neon acordado


class DadosEmFalta(Exception):
    """A base não respondeu a alguma das consultas do dia."""


class HistoricoDiario(BaseSql):
    feito_ate = ""                       # o último dia («aaaa-mm-dd») já tratado, em memória: depois disso as rondas de 5 minutos nem tocam na base (o Neon pode adormecer)
    falhas = 0                           # quantas vezes seguidas não se conseguiu gravar o dia
    proxima_tentativa = 0.0
    ESQUEMA = ("CREATE TABLE IF NOT EXISTS historico_diario(dia TEXT PRIMARY KEY, dados TEXT NOT NULL, criado BIGINT NOT NULL)",)

    def gravar(self, dia: str, dados: dict, agora: float) -> None:
        self._executar("INSERT INTO historico_diario(dia, dados, criado) VALUES (%s, %s, %s) "
                       "ON CONFLICT (dia) DO UPDATE SET dados = excluded.dados, criado = excluded.criado",
                       (dia, json.dumps(dados, separators=(",", ":"), ensure_ascii=False), int(agora)))

    def dias(self, desde: str, ate: str) -> set[str]:
        return {r[0] for r in self._executar("SELECT dia FROM historico_diario WHERE dia >= %s AND dia <= %s", (desde, ate))}

    def ler(self, desde: str, ate: str) -> list[tuple[str, dict]]:
        return [(r[0], json.loads(r[1])) for r in self._executar(
            "SELECT dia, dados FROM historico_diario WHERE dia >= %s AND dia <= %s ORDER BY dia", (desde, ate))]

    def sem_tamanhos(self, desde: str, ate: str) -> list[tuple[str, dict]]:
        """Os dias com gerações concluídas gravados antes de existir o painel «Rifas por tamanho»."""
        return [(r[0], json.loads(r[1])) for r in self._executar(
            "SELECT dia, dados FROM historico_diario WHERE dia >= %s AND dia <= %s AND dados NOT LIKE %s AND (dados LIKE %s OR dados LIKE %s)",
            (desde, ate, '%"rifas_tamanho"%', *(f'%"{nome}"%' for _, nome in _CONCLUIDAS)))]

    def total(self) -> int:
        return int(self._executar("SELECT COUNT(*) FROM historico_diario")[0][0])

    def primeiro(self) -> str | None:
        r = self._executar("SELECT MIN(dia) FROM historico_diario")
        return r[0][0] if r and r[0][0] else None


def resumo_do_dia(ev: dict, i: int) -> dict:
    """`{painel: {série: valor}}` do dia de índice `i` de uma `evolucao`, sem os «sem dados». Os zeros das contagens não se gravam (uma contagem em falta É zero); os dos painéis de
    linhas (tempos, percentagens, picos) gravam-se, porque aí uma falta quer dizer «sem dados»."""
    saida: dict[str, dict[str, float]] = {}
    for p in ev["paineis"]:
        valores = {s["nome"]: s["valores"][i] for s in p["series"] if s["valores"][i] or (p["tipo"] == "linhas" and s["valores"][i] is not None)}
        if valores:
            saida[p["id"]] = valores
    versoes = [v["versao"] for v in ev.get("versoes", []) if v["dia"] == ev["dias_lista"][i]]
    if versoes:
        saida["_versoes"] = versoes                                # as versoes que chegaram nesse dia (para as marcas nos graficos da vista de meses)
    ate = ev.get("robos_incluidos_ate")
    if ate is None or ev["dias_lista"][i] > ate:
        saida["_robos_a_parte"] = 1                                # as sessões, línguas e países deste dia já não contam robôs (os dias mais antigos não têm esta marca)
    return saida


def soma_do_historico(linhas: dict[str, dict], dias: list[str]):
    """O `soma` de `metricas.razao` para os resumos gravados: o total de uma série (None = todas) nos `dias`."""
    def soma(painel: str, serie: str | None) -> float:
        return sum(v or 0 for d in dias for n, v in linhas.get(d, {}).get(painel, {}).items() if serie is None or n == serie)
    return soma


def _completar_tamanhos(historico, ev: dict, agora: float) -> None:
    """Junta «Rifas por tamanho» aos dias já gravados sem ele, enquanto os eventos ainda estão na base (apagam-se aos 90 dias). Só se a soma bater certo com as gerações
    concluídas desse dia: um dia a meio de se apagar ficaria com números errados. Depois de completos é uma consulta por dia que não devolve nada."""
    lista = ev["dias_lista"]
    for dia, dados in historico.sem_tamanhos(lista[0], lista[-1]):
        tamanhos = resumo_do_dia(ev, lista.index(dia)).get("rifas_tamanho", {})
        if tamanhos and sum(tamanhos.values()) == sum(soma_do_historico({dia: dados}, [dia])(p, s) for p, s in _CONCLUIDAS):
            historico.gravar(dia, {**dados, "rifas_tamanho": tamanhos}, agora)


def _inicio_do_dia(dia: date, fuso: ZoneInfo) -> int:
    return int(datetime.combine(dia, hora_do_dia(0), tzinfo=fuso).timestamp())


def gravar_pendentes(historico, metricas, extras, fuso: ZoneInfo, agora: float | None = None) -> int:
    """Depois das 00:05 grava o dia de ontem (e, na 1.ª vez, os dias que ainda estão na base). Devolve quantos dias gravou. Se a base falhar, nenhum dia fica gravado com
    números a menos: volta-se a tentar daí a 5 minutos, depois 10, 20… até 1 hora (nada se perde: os eventos ficam 90 dias na base e as amostras do sistema 35)."""
    agora = time.time() if agora is None else agora
    local = datetime.fromtimestamp(agora, fuso)
    if historico is None or local.time() < DEPOIS_DAS:
        return 0
    ontem = local.date() - timedelta(days=1)
    if historico.feito_ate == ontem.isoformat() or agora < historico.proxima_tentativa:
        return 0                                                   # já tratado (ou falhou há pouco): nenhuma consulta
    try:
        n = _gravar_ate(historico, metricas, extras, fuso, ontem, agora)
    except Exception as e:  # noqa: BLE001 - só a classe: a mensagem pode ter o endereço da base
        historico.falhas += 1
        historico.proxima_tentativa = agora + min(ESPERA_MAXIMA_S, ESPERA_REPETIR_S * 2 ** min(historico.falhas - 1, 10))
        log.warning("historico: o dia %s ficou por gravar (%s)", ontem.isoformat(), type(e).__name__)
        return 0
    historico.falhas = 0
    historico.feito_ate = ontem.isoformat()                        # (um dia anterior ao 1.º registo não tem nada para gravar: também é «tratado»)
    return n


def _gravar_ate(historico, metricas, extras, fuso: ZoneInfo, ontem: date, agora: float) -> int:
    existentes = historico.dias((ontem - timedelta(days=DIAS_MAXIMOS)).isoformat(), ontem.isoformat())
    if ontem.isoformat() in existentes:
        return 0
    desvio, _, fim = janela_do_dia(ontem, fuso)
    antes = metricas.sem_resposta
    ev = metricas.evolucao(DIAS_MAXIMOS, desvio, extras, fim)
    if metricas.erro_bd or metricas.sem_resposta != antes:
        raise DadosEmFalta                                         # uma consulta sem resposta daria zeros falsos
    n = 0
    for i, dia in enumerate(ev["dias_lista"]):
        if dia in existentes or _inicio_do_dia(date.fromisoformat(dia), fuso) < ev["dados_desde"]:      # antes do 1.º registo está vazio por não haver dados
            continue
        historico.gravar(dia, resumo_do_dia(ev, i), agora)
        n += 1
    _completar_tamanhos(historico, ev, agora)
    return n


def evolucao_historica(historico, metricas, extras, fuso: ZoneInfo, dias: int, agora: float | None = None) -> dict:
    """A mesma estrutura de `Metricas.evolucao`, mas lida do histórico (os últimos `dias` dias até ontem): painéis, séries por dia, `origem: «historico»`."""
    agora = time.time() if agora is None else agora
    dias = max(1, min(int(dias), DIAS_HISTORICO_MAX))
    ontem = datetime.fromtimestamp(agora, fuso).date() - timedelta(days=1)
    primeiro = ontem - timedelta(days=dias - 1)
    linhas = dict(historico.ler(primeiro.isoformat(), ontem.isoformat()))
    lista = [(primeiro + timedelta(days=i)).isoformat() for i in range(dias)]
    meta = metricas.evolucao(1, 0, extras)["paineis"]              # os títulos, as explicações e os tipos de hoje
    paineis = []
    for p in meta:
        total: dict[str, float] = {}
        for d in lista:
            for nome, v in linhas.get(d, {}).get(p["id"], {}).items():
                total[nome] = total.get(nome, 0) + v
        em_falta = None if p["tipo"] == "linhas" else 0               # um tempo ou uma percentagem que não está gravado é «sem dados»; uma contagem é zero
        nomes = [s["nome"] for s in p["series"]] if p["id"] == "rifas_tamanho" else sorted(total, key=lambda n: -total[n])       # os escalões ficam por ordem de tamanho
        series = {n: [linhas[d].get(p["id"], {}).get(n, em_falta) if d in linhas else None for d in lista]
                  for n in nomes}
        for n in series:
            if (p["id"], n) in RAZOES:                                 # as percentagens refazem-se das contagens: os dias antigos gravaram 0 % como «sem dados»
                series[n] = [razao(p["id"], n, soma_do_historico(linhas, [d])) if d in linhas else None for d in lista]
        agregados = {s["nome"]: s["agregado"] for s in p["series"]}
        paineis.append(novo_painel(p["grupo"], p["id"], p["titulo"], series, p["explica"], p["tipo"], p["unidade"], p["agregado"], p["rotulos"], agregados))
    juntar_resumos(paineis)
    misturados = [d for d in linhas if "_robos_a_parte" not in linhas[d]]
    primeiro_dia = historico.primeiro()
    versoes = [{"dia": d, "versao": v} for d in lista for v in linhas.get(d, {}).get("_versoes", [])]
    return {"dias": dias, "fuso_min": 0, "dias_lista": lista, "origem": "historico", "dias_com_dados": len(linhas), "versoes": versoes,
            "robos_incluidos_ate": max(misturados, default=None),
            "retencao": {"eventos_dias": DIAS_HISTORICO_MAX, "sistema_dias": DIAS_HISTORICO_MAX},
            "dados_desde": _inicio_do_dia(date.fromisoformat(primeiro_dia), fuso) if primeiro_dia else int(agora), "paineis": paineis}
