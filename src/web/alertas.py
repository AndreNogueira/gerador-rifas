"""Alertas imediatos por e-mail: o serviço avisa assim que algo corre mal, sem esperar pelo relatório diário.

REGRAS (avaliadas de minuto a minuto sobre o que o servidor viu nos últimos 15 minutos, em memória: não dependem da base):
 - `erros5xx`: 5 ou mais pedidos com erro do servidor (5xx), da API ou das páginas;
 - `geracoes_falhadas`: 3 ou mais gerações falhadas e nenhuma concluída (as canceladas não contam para nenhum dos lados);
 - `reinicios`: o motor reiniciou 2 ou mais vezes (memória, tempo ou cancelamento);
 - `memoria`: o contentor passou de 460 MB (o Render gratuito tem 512 MB);
 - `base_de_dados`: a base das métricas não responde há 2 verificações seguidas;
 - `csp_violacoes`: 30 ou mais violações da CSP (`csp_violacao`, issue #235) — acima do ruído de fundo já esperado, sinal de um script de
   terceiros novo (ou mudado) a violar a política.
 - `sessoes_sem_geracao`: 100 ou mais sessões novas na última hora sem nenhuma geração tentada (nem sequer falhada) — perfil de um
   robô/scan a criar sessões sem nunca avançar no fluxo, não de tráfego real (issue #237, confirmado em 11/12: 676 sessões numa janela
   de 3 h, 97% identificadas como robô, 0 gerações).
Cada alerta só se repete passadas 6 horas (a reserva está na tabela `alertas`, na base: um arranque novo não o repete; com a base em baixo a espera conta-se só em
memória e o alerta sai na mesma: um arranque novo pode repeti-lo, o que é melhor do que o silêncio) e as condições que aparecem juntas vão num
só e-mail. Usa o mesmo Resend e o mesmo destinatário do relatório (`RESEND_API_KEY` + `RELATORIO_EMAIL_PARA`); `ALERTAS_EMAIL=0` desliga-os.

PRIVACIDADE: só contagens e a hora; nunca IPs, rotas com valores nem textos de erro.
"""
from __future__ import annotations

import html
import time
import urllib.request
from dataclasses import dataclass, field

from . import config, email_envio
from .bd_simples import BaseSql
from .relatorio import _CINZA, _MARCA, envelope

JANELA_S = 900
LIMITE_5XX = 5
LIMITE_GERACOES_FALHADAS = 3
LIMITE_REINICIOS = 2
LIMITE_MEMORIA_MB = 460
LIMITE_CSP_VIOLACOES = 30
JANELA_SESSOES_S = 3600
LIMITE_SESSOES_SEM_GERACAO = 100
ESPERA_ENTRE_REPETICOES_S = 6 * 3600
ESPERA_APOS_FALHA_S = 900
VERIFICACOES_BD = 2

TITULOS = {"teste": "Teste de alerta", "erros5xx": "Erros do servidor (5xx)", "geracoes_falhadas": "Todas as gerações a falhar", "reinicios": "Reinícios do motor", "memoria": "Memória quase no limite",
           "base_de_dados": "Base de dados sem resposta", "csp_violacoes": "Violações da CSP a subir",
           "sessoes_sem_geracao": "Pico de sessões sem gerações (robô?)"}


class AlertasEnviados(BaseSql):
    """Quando se avisou de cada condição pela última vez: impede a repetição durante `ESPERA_ENTRE_REPETICOES_S` (mesmo com arranques novos)."""
    ESQUEMA = ("CREATE TABLE IF NOT EXISTS alertas(chave TEXT PRIMARY KEY, ultimo BIGINT NOT NULL)",)

    def reservar(self, chave: str, agora: float, espera_s: float = ESPERA_ENTRE_REPETICOES_S) -> bool:
        """True só se ainda não se avisou desta condição nas últimas `espera_s` (e fica registado agora)."""
        return bool(self._executar("INSERT INTO alertas(chave, ultimo) VALUES (%s, %s) ON CONFLICT (chave) DO UPDATE SET ultimo = excluded.ultimo "
                                   "WHERE alertas.ultimo <= %s RETURNING chave", (chave, int(agora), int(agora - espera_s))))

    def libertar(self, chave: str) -> None:
        self._executar("DELETE FROM alertas WHERE chave = %s", (chave,))

    def ultimos(self) -> dict[str, int]:
        return {c: int(t) for c, t in self._executar("SELECT chave, ultimo FROM alertas")}


@dataclass
class EstadoAlertas:
    bd_falhas_seguidas: int = 0
    proxima_tentativa: float = 0.0
    ultimo_erro: str = ""
    avisados: dict[str, float] = field(default_factory=dict)              # quando se avisou (ou se soube que se avisou) de cada condição: sem consultas à base durante a espera
    enviados: list[tuple[float, str]] = field(default_factory=list)       # (quando, chave) desde o arranque, para o painel


def ativos() -> bool:
    import os

    desligado = os.environ.get("ALERTAS_EMAIL", "").strip().lower() in ("0", "nao", "não", "false", "off")
    return bool(config.email_chave() and config.relatorio_destinos()) and not desligado


def condicoes(metricas, estado: EstadoAlertas, agora: float) -> dict[str, str]:
    """As condições de alerta verdadeiras AGORA: `{chave: detalhe}`."""
    saida: dict[str, str] = {}
    n = metricas.recentes("5xx", JANELA_S, agora)
    if n >= LIMITE_5XX:
        saida["erros5xx"] = f"{n} pedidos acabaram em erro do servidor (5xx) nos últimos {JANELA_S // 60} minutos."
    n = metricas.recentes("geracao_falhou", JANELA_S, agora)
    if n >= LIMITE_GERACOES_FALHADAS and metricas.recentes("geracao_concluida", JANELA_S, agora) == 0:
        saida["geracoes_falhadas"] = f"{n} gerações falharam nos últimos {JANELA_S // 60} minutos e nenhuma chegou ao fim: ver «Gerações falhadas, por motivo» no painel."
    n = metricas.recentes("reinicio", JANELA_S, agora)
    if n >= LIMITE_REINICIOS:
        saida["reinicios"] = f"O motor reiniciou {n} vezes nos últimos {JANELA_S // 60} minutos (memória, tempo ou cancelamento)."
    mem = metricas.memoria_recente(JANELA_S, agora)
    if mem is not None and mem >= LIMITE_MEMORIA_MB:
        saida["memoria"] = f"O contentor está a usar {mem:.0f} MB (o Render gratuito tem 512 MB): perto do limite, o motor pode ser morto."
    n = metricas.recentes("csp_violacao", JANELA_S, agora)
    if n >= LIMITE_CSP_VIOLACOES:
        saida["csp_violacoes"] = f"{n} violações da CSP (Report-Only) nos últimos {JANELA_S // 60} minutos — provavelmente um script de terceiros novo ou mudado."
    n = metricas.recentes("sessao", JANELA_SESSOES_S, agora)
    if n >= LIMITE_SESSOES_SEM_GERACAO and metricas.recentes("geracao", JANELA_SESSOES_S, agora) == 0:
        saida["sessoes_sem_geracao"] = f"{n} sessões novas na última hora e nenhuma geração tentada — provavelmente um robô/scan, não tráfego real."
    em_baixo = getattr(metricas, "erro_bd", False) and getattr(metricas, "falhas_bd", 0) != 1      # uma falha só, ainda por repetir, pode ser um instante
    estado.bd_falhas_seguidas = estado.bd_falhas_seguidas + 1 if em_baixo else 0
    if estado.bd_falhas_seguidas >= VERIFICACOES_BD:
        saida["base_de_dados"] = "A base de dados das métricas não responde (o painel pode mostrar dados antigos; as gravações ficam à espera no buffer)."
    return saida


def montar(novos: dict[str, str], agora: float, link: str = "") -> tuple[str, str, str]:
    """`(assunto, html, texto)` do e-mail com os alertas novos. O HTML usa a mesma casca (`relatorio.envelope`) do relatório diário e dos
    resumos periódicos: só o conteúdo (as caixas de alerta) é próprio deste e-mail."""
    quando = time.strftime("%d/%m/%Y %H:%M UTC", time.gmtime(agora))
    nomes = [TITULOS.get(c, c) for c in novos]
    assunto = f"⚠ Gerador de Rifas: {', '.join(nomes)}"
    painel = f"{link}/admin" if link else ""
    linhas = [f"Gerador de Rifas — alerta ({quando})", ""] + [f"! {TITULOS.get(c, c)}: {t}" for c, t in novos.items()]
    linhas += ["", "Só se repete passadas 6 horas se a condição continuar."] + ([f"Painel: {painel}"] if painel else [])
    itens = "".join(f"<div style='background:#fff4e0;color:#8a5300;padding:10px 12px;border-radius:6px;margin-bottom:8px;font-size:14px'>"
                    f"<b>{html.escape(TITULOS.get(c, c))}</b><br>{html.escape(t)}</div>" for c, t in novos.items())
    corpo = [f"<tr><td style='padding:16px 24px 0'>{itens}</td></tr>",
             f"<tr><td style='padding:18px 24px 22px;font-size:12px;color:{_CINZA}'>Só se repete passadas 6 horas se a condição continuar."]
    if painel:
        corpo.append(f" <a href='{html.escape(painel, quote=True)}' style='color:{_MARCA}'>Abrir o painel</a>.")
    corpo.append("</td></tr>")
    return assunto, envelope("alerta imediato", ", ".join(nomes), "".join(corpo)), "\n".join(linhas) + "\n"


def verificar_e_enviar(alertas, metricas, estado: EstadoAlertas, agora: float | None = None, abrir=urllib.request.urlopen) -> str:
    """Chamado de minuto a minuto. Devolve `desligado`, `espera` (falhou há pouco), `nada`, `enviado` ou `falhou`."""
    if alertas is None or not ativos():
        return "desligado"
    agora = time.time() if agora is None else agora
    if agora < estado.proxima_tentativa:
        return "espera"
    ativas = condicoes(metricas, estado, agora)
    if not ativas:
        return "nada"
    novos: dict[str, str] = {}
    reservados: list[str] = []
    for chave, detalhe in ativas.items():
        if agora - estado.avisados.get(chave, -1e18) < ESPERA_ENTRE_REPETICOES_S:
            continue                                               # uma condição que continua má não faz uma consulta por minuto (o Neon pode adormecer)
        try:
            reservado = alertas.reservar(chave, agora)
        except Exception:  # noqa: BLE001 - a base em baixo não cala o alerta (o de «base de dados» precisa disto): a espera fica só em `estado.avisados`
            novos[chave] = detalhe
            continue
        if reservado:
            novos[chave] = detalhe
            reservados.append(chave)
        else:
            estado.avisados[chave] = agora - ESPERA_ENTRE_REPETICOES_S + 3600              # outro arranque já avisou: volta-se a ver daqui a 1 hora
    if not novos:
        return "nada"
    assunto, corpo, texto = montar(novos, agora, config.url_publica())
    try:
        email_envio.enviar(config.email_chave(), config.relatorio_remetente(), config.relatorio_destinos(), assunto, corpo, texto, abrir)
    except Exception as e:  # noqa: BLE001 - nada derruba o ciclo; só a classe fica
        for chave in novos:
            estado.avisados.pop(chave, None)                    # a próxima tentativa volta a avisar
        for chave in reservados:
            try:
                alertas.libertar(chave)
            except Exception:  # noqa: BLE001
                pass
        estado.ultimo_erro = str(e) if isinstance(e, email_envio.ErroEmail) else type(e).__name__
        estado.proxima_tentativa = agora + ESPERA_APOS_FALHA_S
        return "falhou"
    estado.ultimo_erro = ""
    estado.avisados.update({c: agora for c in novos})
    estado.enviados += [(agora, c) for c in novos]
    del estado.enviados[:-20]
    return "enviado"
