"""O relatório diário por e-mail: tudo o que se gravou no dia que acabou, para acompanhar a app sem abrir o painel (`docs/ADMIN.md`).

COMO FUNCIONA
 - O serviço acorda de poucos em poucos minutos (`app._relatorio_diario`). Depois das 00:05 (hora do `RELATORIO_FUSO`) vê se o relatório de ONTEM já foi enviado;
   se não, **reserva o dia na base** (`RelatoriosEnviados.reservar`: um `INSERT … ON CONFLICT DO NOTHING`, só quem o consegue envia) e manda o e-mail.
   Por isso um arranque ou uma atualização a meio da noite não o duplica, e se o serviço estava a dormir à meia-noite o relatório sai assim que acorda.
   Se o envio falha, a reserva desfaz-se e tenta-se outra vez daí a uma hora.
 - O relatório usa a mesma vista da «Evolução diária» (`Metricas.evolucao`, com uma janela que acaba no fim desse dia): o dia, a média dos 7 dias anteriores, a
   variação e uma miniatura dos 8 dias de cada série. O e-mail é só HTML em tabelas com estilos «inline» (o Gmail ignora `<style>`, SVG e scripts), por isso sem
   *media queries*: a mesma disposição tem de caber num telemóvel de 360 px (dois quadros por linha, a miniatura por baixo do nome). Traz também a versão em texto simples.
 - Dias de mudança de hora (março e outubro): a janela fica uma hora desfasada nesse dia. Aceita-se.

PRIVACIDADE: só os agregados do painel (contagens e códigos de país de duas letras). Nunca IPs, nomes, ficheiros, o texto dos comentários nem textos de erro.
O fornecedor de e-mail (Resend) vê o relatório e o endereço do dono; é o único terceiro a quem isto chega (a Política de privacidade fala só dos visitantes).
"""
from __future__ import annotations

import html
import logging
import re
import time
import urllib.request
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta
from datetime import time as hora_do_dia
from zoneinfo import ZoneInfo

from . import config, email_envio
from .bd_simples import BaseSql
from .metricas import RAZOES, razao, soma_dos_paineis
from .objetivos import avaliar as avaliar_objetivos

log = logging.getLogger("rifas.relatorio")

JANELA_DIAS = 8                      # o dia do relatório + os 7 anteriores (a média de comparação)
DEPOIS_DAS = hora_do_dia(0, 5)       # um pouco depois da meia-noite: o buffer da base já foi descarregado (`evolucao` descarrega-o na mesma)
ESPERA_APOS_FALHA_S = 3600.0
MEMORIA_AVISO_MB = 400               # o Render gratuito tem 512 MB
LATENCIA_AVISO_MS = 1500
BARRAS = "▁▂▃▄▅▆▇█"
BARRAS_MAX = 10                       # as barras de uma miniatura: um mês com uma por dia não cabia num telemóvel
MESES = ("janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro")
SEMANA = ("segunda-feira", "terça-feira", "quarta-feira", "quinta-feira", "sexta-feira", "sábado", "domingo")

# (painel, série ou None = a soma das séries, rótulo): os números grandes do topo
DESTAQUES = (
    ("sessoes", "Sessões", "Sessões"), ("geracoes", None, "Gerações pedidas"), ("numeros", None, "Números gerados"), ("descargas", None, "Descargas"),
    ("paginas_vistas", "Pessoas", "Páginas vistas (pessoas)"), ("comentarios", None, "Comentários"), ("problemas", None, "Problemas reportados"),
    ("pedidos", "Erros do servidor (5xx)", "Erros 5xx"),
)


class ErroRelatorio(Exception):
    """Não foi possível montar o relatório (a base está em baixo, ou o dia pedido não está na janela)."""


class RelatoriosEnviados(BaseSql):
    """Os dias cujo relatório já foi reservado/enviado: é o que impede dois envios do mesmo dia (dois arranques sobrepostos, uma atualização a meio da noite)."""
    ESQUEMA = ("CREATE TABLE IF NOT EXISTS relatorios(dia TEXT PRIMARY KEY, enviado BIGINT NOT NULL)",)

    def reservar(self, dia: str, agora: float, validade_s: float | None = None) -> bool:
        """True só para quem consegue a reserva (a primeira): esse é quem envia. Com `validade_s`, uma reserva mais velha do que isso já não conta."""
        conflito, args = ("NOTHING", ()) if validade_s is None else ("UPDATE SET enviado = excluded.enviado WHERE relatorios.enviado <= %s", (int(agora - validade_s),))
        return bool(self._executar(f"INSERT INTO relatorios(dia, enviado) VALUES (%s, %s) ON CONFLICT (dia) DO {conflito} RETURNING dia",  # noqa: S608 - `conflito` e uma constante
                                   (dia, int(agora), *args)))

    def existe(self, dia: str) -> bool:
        return bool(self._executar("SELECT 1 FROM relatorios WHERE dia = %s", (dia,)))

    def libertar(self, dia: str) -> None:
        self._executar("DELETE FROM relatorios WHERE dia = %s", (dia,))

    def ultimo(self, tipo: str = "dia") -> dict | None:
        """O último envio: `dia` (as chaves são datas) ou um resumo `semana` / `mes` (chaves `semana:2026-11-09`, `mes:2026-10`)."""
        if tipo == "dia":
            linhas = self._executar("SELECT dia, enviado FROM relatorios WHERE dia NOT LIKE %s ORDER BY dia DESC LIMIT 1", ("%:%",))
        else:
            linhas = self._executar("SELECT dia, enviado FROM relatorios WHERE dia LIKE %s ORDER BY dia DESC LIMIT 1", (f"{tipo}:%",))
        return {"dia": linhas[0][0], "enviado": int(linhas[0][1])} if linhas else None


@dataclass
class EstadoRelatorio:
    """O que o painel mostra do envio (em memória: o `ultimo` verdadeiro está na base)."""
    proxima_tentativa: float = 0.0
    proximos_resumos: dict[str, float] = field(default_factory=dict)         # `semana` / `mes` -> quando se volta a tentar: um resumo que falhe não atrasa o diário nem o outro
    ultimo_erro: str = ""
    ultimo_erro_em: float = 0.0
    ultimo_erro_de: str = ""                                 # `dia`, `semana` ou `mes`: só um envio certo do mesmo relatório apaga o erro
    dia_tratado: str = ""                                    # o último relatório diário já enviado (ou visto como enviado): sem consultas até à meia-noite seguinte
    periodicos_tratados: set[str] = field(default_factory=set)       # chaves dos resumos semanal/mensal já decididos (`relatorio_periodo.py`)

    def falhou(self, tipo: str, motivo: str, agora: float) -> None:
        self.ultimo_erro, self.ultimo_erro_em, self.ultimo_erro_de = motivo, agora, tipo

    def correu_bem(self, tipo: str) -> None:
        if self.ultimo_erro_de == tipo:
            self.ultimo_erro = self.ultimo_erro_de = ""


# ------------------------------------------------------------------ o dia e o fuso
def dia_de_ontem(agora: float, fuso: ZoneInfo) -> date:
    return datetime.fromtimestamp(agora, fuso).date() - timedelta(days=1)


def _meia_noite(dia: date, fuso: ZoneInfo) -> datetime:
    return datetime.combine(dia, hora_do_dia(0), tzinfo=fuso)


def janela_do_dia(dia: date, fuso: ZoneInfo) -> tuple[int, int, float]:
    """`(desvio_min, inicio_ts, fim_ts)`: o desvio do fuso nesse dia (ao meio-dia), o instante em que começa e o último segundo."""
    desvio = int(datetime.combine(dia, hora_do_dia(12), tzinfo=fuso).utcoffset().total_seconds() // 60)
    return desvio, int(_meia_noite(dia, fuso).timestamp()), _meia_noite(dia + timedelta(days=1), fuso).timestamp() - 1


def mascarar(email: str) -> str:
    """`ana@exemplo.pt` -> `a**@exemplo.pt`: o painel mostra para onde vai sem expor o endereço inteiro."""
    nome, _, resto = email.partition("@")
    return f"{nome[:1]}{'*' * max(2, len(nome) - 1)}@{resto}"


# ------------------------------------------------------------------ os números
def _num(v: float | None, unidade: str = "") -> str:
    if v is None:
        return "—"
    if 0.0005 <= abs(v) < 0.9995:                                # abaixo de 1 uma casa não chega: um CLS de 0,05 (bom) e um de 0,149 (a melhorar) liam-se ambos «0,1»
        return f"{v:.3f}".rstrip("0").replace(".", ",") + unidade
    texto = f"{round(v):,}".replace(",", " ") if abs(v - round(v)) < 0.05 or abs(v) >= 1000 else f"{v:,.1f}".replace(",", " ").replace(".", ",")
    return f"{texto}{unidade}"


def _variacao(valor: float | None, media: float | None) -> tuple[str, str]:
    """`(seta, texto)` face à média dos dias anteriores."""
    if valor is None or media is None:
        return "", "—"
    if media == 0:
        return ("▲", "novo") if valor > 0 else ("", "—")
    p = round((valor - media) / media * 100)
    if p == 0:
        return "", "igual"
    return ("▲" if p > 0 else "▼"), f"{abs(p)} %"


def _pl(n: float, um: str, varios: str) -> str:
    return f"{_num(n)} {um if round(n) == 1 else varios}"


def _junta(v: tuple[str, str]) -> str:
    return f"{v[0]} {v[1]}".strip()


def miniatura(valores: list[float | None]) -> str:
    reais = [v for v in valores if v is not None]
    topo = max(reais, default=0)
    if topo <= 0:
        return "".join("▁" if v is not None else "·" for v in valores)
    return "".join("·" if v is None else BARRAS[min(len(BARRAS) - 1, round(v / topo * (len(BARRAS) - 1)))] for v in valores)


def dias_por_barra(n: int) -> int:
    """Quantos dias junta cada barra da miniatura de um período de `n` dias (1 até `BARRAS_MAX` dias)."""
    return -(-n // BARRAS_MAX)


def miniatura_do_periodo(valores: list[float | None], como: str = "soma") -> str:
    """A miniatura com `BARRAS_MAX` barras no máximo: cada uma é a média por dia do seu bloco (o último pode ser mais curto) ou, nos picos, o máximo."""
    passo = dias_por_barra(len(valores))
    blocos = [[v for v in valores[i:i + passo] if v is not None] for i in range(0, len(valores), passo)]
    return miniatura([None if not b else max(b) if como == "max" else sum(b) / len(b) for b in blocos])


# Todos os códigos ISO 3166-1 alfa-2 (países e territórios), em português (pt-PT): nenhum fica só com o código (como já faz o
# `Intl.DisplayNames` do frontend em `Admin.tsx`). "EU" não é ISO mas a rede do alojamento usa-o por vezes para tráfego pan-europeu.
PAISES = {
    "AD": "Andorra", "AE": "Emirados Árabes Unidos", "AF": "Afeganistão", "AG": "Antígua e Barbuda", "AI": "Anguilla", "AL": "Albânia",
    "AM": "Arménia", "AO": "Angola", "AQ": "Antártida", "AR": "Argentina", "AS": "Samoa Americana", "AT": "Áustria", "AU": "Austrália",
    "AW": "Aruba", "AX": "Ilhas Åland", "AZ": "Azerbaijão", "BA": "Bósnia e Herzegovina", "BB": "Barbados", "BD": "Bangladeche",
    "BE": "Bélgica", "BF": "Burquina Faso", "BG": "Bulgária", "BH": "Barém", "BI": "Burundi", "BJ": "Benim", "BL": "São Bartolomeu",
    "BM": "Bermudas", "BN": "Brunei", "BO": "Bolívia", "BQ": "Países Baixos Caribenhos", "BR": "Brasil", "BS": "Baamas", "BT": "Butão",
    "BV": "Ilha Bouvet", "BW": "Botsuana", "BY": "Bielorrússia", "BZ": "Belize", "CA": "Canadá", "CC": "Ilhas Cocos (Keeling)",
    "CD": "República Democrática do Congo", "CF": "República Centro-Africana", "CG": "Congo", "CH": "Suíça", "CI": "Costa do Marfim",
    "CK": "Ilhas Cook", "CL": "Chile", "CM": "Camarões", "CN": "China", "CO": "Colômbia", "CR": "Costa Rica", "CU": "Cuba",
    "CV": "Cabo Verde", "CW": "Curaçao", "CX": "Ilha Christmas", "CY": "Chipre", "CZ": "Chéquia", "DE": "Alemanha", "DJ": "Djibuti",
    "DK": "Dinamarca", "DM": "Dominica", "DO": "República Dominicana", "DZ": "Argélia", "EC": "Equador", "EE": "Estónia", "EG": "Egito",
    "EH": "Saara Ocidental", "ER": "Eritreia", "ES": "Espanha", "ET": "Etiópia", "EU": "União Europeia", "FI": "Finlândia", "FJ": "Fiji",
    "FK": "Ilhas Falkland", "FM": "Micronésia", "FO": "Ilhas Faroé", "FR": "França", "GA": "Gabão", "GB": "Reino Unido", "GD": "Granada",
    "GE": "Geórgia", "GF": "Guiana Francesa", "GG": "Guernsey", "GH": "Gana", "GI": "Gibraltar", "GL": "Groenlândia", "GM": "Gâmbia",
    "GN": "Guiné", "GP": "Guadalupe", "GQ": "Guiné Equatorial", "GR": "Grécia", "GS": "Ilhas Geórgia do Sul e Sandwich do Sul",
    "GT": "Guatemala", "GU": "Guam", "GW": "Guiné-Bissau", "GY": "Guiana", "HK": "Hong Kong", "HM": "Ilhas Heard e McDonald",
    "HN": "Honduras", "HR": "Croácia", "HT": "Haiti", "HU": "Hungria", "ID": "Indonésia", "IE": "Irlanda", "IL": "Israel",
    "IM": "Ilha de Man", "IN": "Índia", "IO": "Território Britânico do Oceano Índico", "IQ": "Iraque", "IR": "Irão", "IS": "Islândia",
    "IT": "Itália", "JE": "Jersey", "JM": "Jamaica", "JO": "Jordânia", "JP": "Japão", "KE": "Quénia", "KG": "Quirguistão",
    "KH": "Camboja", "KI": "Quiribati", "KM": "Comores", "KN": "São Cristóvão e Neves", "KP": "Coreia do Norte", "KR": "Coreia do Sul",
    "KW": "Kuwait", "KY": "Ilhas Caimão", "KZ": "Cazaquistão", "LA": "Laos", "LB": "Líbano", "LC": "Santa Lúcia", "LI": "Listenstaine",
    "LK": "Sri Lanka", "LR": "Libéria", "LS": "Lesoto", "LT": "Lituânia", "LU": "Luxemburgo", "LV": "Letónia", "LY": "Líbia",
    "MA": "Marrocos", "MC": "Mónaco", "MD": "Moldávia", "ME": "Montenegro", "MF": "São Martinho (parte francesa)", "MG": "Madagáscar",
    "MH": "Ilhas Marshall", "MK": "Macedónia do Norte", "ML": "Mali", "MM": "Myanmar", "MN": "Mongólia", "MO": "Macau",
    "MP": "Ilhas Marianas do Norte", "MQ": "Martinica", "MR": "Mauritânia", "MS": "Monserrate", "MT": "Malta", "MU": "Maurícia",
    "MV": "Maldivas", "MW": "Malávi", "MX": "México", "MY": "Malásia", "MZ": "Moçambique", "NA": "Namíbia", "NC": "Nova Caledónia",
    "NE": "Níger", "NF": "Ilha Norfolk", "NG": "Nigéria", "NI": "Nicarágua", "NL": "Países Baixos", "NO": "Noruega", "NP": "Nepal",
    "NR": "Nauru", "NU": "Niue", "NZ": "Nova Zelândia", "OM": "Omã", "PA": "Panamá", "PE": "Peru", "PF": "Polinésia Francesa",
    "PG": "Papua-Nova Guiné", "PH": "Filipinas", "PK": "Paquistão", "PL": "Polónia", "PM": "São Pedro e Miquelon",
    "PN": "Ilhas Pitcairn", "PR": "Porto Rico", "PS": "Palestina", "PT": "Portugal", "PW": "Palau", "PY": "Paraguai", "QA": "Catar",
    "RE": "Reunião", "RO": "Roménia", "RS": "Sérvia", "RU": "Rússia", "RW": "Ruanda", "SA": "Arábia Saudita", "SB": "Ilhas Salomão",
    "SC": "Seicheles", "SD": "Sudão", "SE": "Suécia", "SG": "Singapura", "SH": "Santa Helena, Ascensão e Tristão da Cunha",
    "SI": "Eslovénia", "SJ": "Svalbard e Jan Mayen", "SK": "Eslováquia", "SL": "Serra Leoa", "SM": "São Marinho", "SN": "Senegal",
    "SO": "Somália", "SR": "Suriname", "SS": "Sudão do Sul", "ST": "São Tomé e Príncipe", "SV": "El Salvador",
    "SX": "São Martinho (parte neerlandesa)", "SY": "Síria", "SZ": "Essuatíni", "TC": "Ilhas Turcas e Caicos", "TD": "Chade",
    "TF": "Terras Austrais e Antárticas Francesas", "TG": "Togo", "TH": "Tailândia", "TJ": "Tajiquistão", "TK": "Toquelau",
    "TL": "Timor-Leste", "TM": "Turquemenistão", "TN": "Tunísia", "TO": "Tonga", "TR": "Turquia", "TT": "Trindade e Tobago",
    "TV": "Tuvalu", "TW": "Taiwan", "TZ": "Tanzânia", "UA": "Ucrânia", "UG": "Uganda", "UM": "Ilhas Menores Distantes dos EUA",
    "US": "EUA", "UY": "Uruguai", "UZ": "Usbequistão", "VA": "Vaticano", "VC": "São Vicente e Granadinas", "VE": "Venezuela",
    "VG": "Ilhas Virgens Britânicas", "VI": "Ilhas Virgens Americanas", "VN": "Vietname", "VU": "Vanuatu", "WF": "Wallis e Futuna",
    "WS": "Samoa", "XK": "Kosovo", "YE": "Iémen", "YT": "Mayotte", "ZA": "África do Sul", "ZM": "Zâmbia", "ZW": "Zimbabué",
    "??": "Desconhecido",
}


def _serie(s: dict, pais: bool = False, media_certa: float | None = None) -> dict:
    """`media_certa`: a dos dias anteriores, quando não é a média simples (as percentagens: `metricas.RAZOES`)."""
    valores = s["valores"]
    ontem = valores[-1]
    antes = [v for v in valores[:-1] if v is not None]
    media = media_certa if media_certa is not None else sum(antes) / len(antes) if antes else None
    nome = s["nome"]
    if pais and nome in PAISES:
        nome = PAISES[nome] if nome == "??" else f"{PAISES[nome]} ({nome})"
    return {"nome": nome, "valor": ontem, "media": media, "variacao": _variacao(ontem, media), "miniatura": miniatura(valores),
            "ativa": bool(ontem) or bool(media)}


def _destaque(paineis: dict[str, dict], painel: str, serie: str | None) -> tuple[float | None, float | None]:
    p = paineis.get(painel)
    if p is None:
        return None, None
    escolhidas = [s for s in p["series"] if serie is None or s["nome"] == serie]
    if not escolhidas:
        return (0.0, 0.0) if serie is None else (None, None)           # um painel sem nenhuma série (nunca houve um evento desse tipo) é «zero», não «sem dados»
    dias = len(escolhidas[0]["valores"])
    total = [sum((s["valores"][i] or 0) for s in escolhidas) for i in range(dias)]
    antes = total[:-1]
    return total[-1], (sum(antes) / len(antes) if antes else None)


def alertas(ev: dict, paineis: dict[str, dict], dia: date, inicio_ts: int) -> list[tuple[str, str]]:
    """O que merece atenção: `(nivel, texto)`, nivel «aviso» ou «info»."""
    def hoje(painel: str, serie: str | None = None) -> float:
        return _destaque(paineis, painel, serie)[0] or 0

    saida: list[tuple[str, str]] = []
    if ev["dados_desde"] > inicio_ts:
        desde = datetime.fromtimestamp(ev["dados_desde"], ZoneInfo(config.relatorio_fuso())).strftime("%d/%m às %H:%M")
        saida.append(("aviso", f"Só há registos desde {desde}: os números deste dia podem estar incompletos (serviço reiniciado ou base de dados temporária)."))
    if (n := hoje("pedidos", "Erros do servidor (5xx)")):
        saida.append(("aviso", f"{_pl(n, 'pedido acabou', 'pedidos acabaram')} em erro do servidor (5xx). Ver a secção «Erros» do painel."))
    if (n := hoje("geracoes", "Falhou")):
        saida.append(("aviso", f"{_pl(n, 'geração falhou', 'gerações falharam')}."))
    if (n := hoje("motor", "Reinícios do motor")):
        saida.append(("aviso", f"O motor reiniciou {_pl(n, 'vez', 'vezes')} (memória, tempo ou cancelamento)."))
    if (n := hoje("problemas", "Falharam")):
        saida.append(("aviso", f"{_pl(n, 'problema reportado não chegou', 'problemas reportados não chegaram')} ao GitHub."))
    if (n := hoje("problemas", "Registados no GitHub")):
        saida.append(("info", f"{_pl(n, 'problema novo reportado', 'problemas novos reportados')} por visitantes: ver os issues do GitHub."))
    memoria = max(((s["valores"][-1] or 0) for s in paineis.get("memoria", {"series": []})["series"]), default=0)
    if memoria >= MEMORIA_AVISO_MB:
        saida.append(("aviso", f"A memória chegou a {_num(memoria)} MB (o Render gratuito tem 512 MB)."))
    p95 = next((s["valores"][-1] for s in paineis.get("latencia", {"series": []})["series"] if s["nome"] == "95 % até"), None)
    if p95 and p95 >= LATENCIA_AVISO_MS:
        saida.append(("aviso", f"Em 5 % dos pedidos a resposta demorou {_num(p95)} ms ou mais."))
    if (n := hoje("motor", "Arranques do serviço")) > 1:
        saida.append(("info", f"O serviço arrancou {_pl(n, 'vez', 'vezes')} (atualizações ou adormecer/acordar)."))
    if (n := hoje("limites")):
        saida.append(("info", f"{_pl(n, 'pedido foi recusado', 'pedidos foram recusados')} por limites (pedidos por minuto, geração em curso…)."))
    novas = [v["versao"] for v in ev.get("versoes", []) if v["dia"] == dia.isoformat()]
    if novas:
        saida.append(("info", f"{'Chegou a versão' if len(novas) == 1 else 'Chegaram as versões'} {', '.join(novas)} neste dia."))
    if hoje("sessoes", "Sessões") == 0:
        saida.append(("info", "Ninguém abriu o gerador neste dia."))
    return saida


# ------------------------------------------------------------------ montar o relatório
def _avisos_de_objetivos(avaliados: list[dict]) -> list[tuple[str, str]]:
    """Os objetivos diários que não se cumpriram neste dia (só informativo)."""
    falhados = [o for o in avaliados if o["atingido"] is False]
    if not falhados:
        return []
    return [("info", "Abaixo do objetivo: " + "; ".join(f"{o['rotulo']} {_num(o['ontem'])} de {_num(o['meta'])}" for o in falhados) + ".")]


def _avisos_de_quotas(metricas, agora: float) -> list[tuple[str, str]]:
    """Os avisos das quotas do alojamento (horas do Render, espaço do Neon): ver `quotas.py`. Nunca estragam o relatório."""
    try:
        from . import quotas

        return [("aviso", t) for t in quotas.estado(metricas, agora)["avisos"]]
    except Exception:  # noqa: BLE001
        return []


def montar(metricas, extras, dia: date, fuso: ZoneInfo, objetivos: dict | None = None) -> dict:
    """Os dados do relatório do `dia` (já calculados: as séries, os destaques e os alertas)."""
    desvio, inicio, fim = janela_do_dia(dia, fuso)
    ev = metricas.evolucao(JANELA_DIAS, desvio, extras, fim)
    if getattr(metricas, "erro_bd", False):
        raise ErroRelatorio("base_de_dados")                    # números a zero por a base estar em baixo seriam mentira: tenta-se mais tarde
    if ev["dias_lista"][-1] != dia.isoformat():
        raise ErroRelatorio("janela")
    paineis = {p["id"]: p for p in ev["paineis"]}
    anteriores = soma_dos_paineis(ev["paineis"], slice(None, -1))
    grupos: dict[str, list[dict]] = {}
    inativos: list[str] = []
    for p in ev["paineis"]:
        series = [_serie(s, p.get("rotulos") == "pais", razao(p["id"], s["nome"], anteriores) if (p["id"], s["nome"]) in RAZOES else None) for s in p["series"]]
        if not any(s["ativa"] for s in series):
            inativos.append(p["titulo"])
            continue
        grupos.setdefault(p["grupo"], []).append({"titulo": p["titulo"], "unidade": p["unidade"], "series": [s for s in series if s["ativa"]]})
    destaques = []
    for painel, serie, rotulo in DESTAQUES:
        valor, media = _destaque(paineis, painel, serie)
        unidade = paineis.get(painel, {}).get("unidade", "")
        destaques.append({"rotulo": rotulo, "valor": valor, "media": media, "variacao": _variacao(valor, media), "unidade": unidade})
    avaliados = [o for o in avaliar_objetivos(ev, objetivos) if o["meta"] is not None] if objetivos else []
    return {"dia": dia, "dias_lista": ev["dias_lista"], "grupos": grupos, "inativos": inativos, "destaques": destaques,
            "alertas": alertas(ev, paineis, dia, inicio) + _avisos_de_quotas(metricas, fim) + _avisos_de_objetivos(avaliados),
            "objetivos": avaliados, "fuso": fuso.key, "nome": "relatório diário", "titulo": titulo_do_dia(dia), "curto": titulo_do_dia(dia, True),
            "colunas": ("Dia", "Média 7 d", "Variação", "8 dias"),
            "legenda": "«Média 7 d» é a média dos 7 dias anteriores; a miniatura mostra os 8 dias, o último é este."}


def titulo_do_dia(dia: date, curto: bool = False) -> str:
    if curto:
        return f"{dia.day} de {MESES[dia.month - 1][:3]}"
    return f"{SEMANA[dia.weekday()]}, {dia.day} de {MESES[dia.month - 1]} de {dia.year}"


def assunto(d: dict) -> str:
    sessoes = next((x["valor"] for x in d["destaques"] if x["rotulo"] == "Sessões"), 0) or 0
    geracoes = next((x["valor"] for x in d["destaques"] if x["rotulo"] == "Gerações pedidas"), 0) or 0
    avisos = sum(1 for n, _ in d["alertas"] if n == "aviso")
    return f"Gerador de Rifas · {d['curto']}: {_num(sessoes)} sessões, {_num(geracoes)} gerações" + (f" · ⚠ {avisos} aviso(s)" if avisos else "")


def em_texto(d: dict, link: str = "") -> str:
    linhas = [f"GERADOR DE RIFAS — {d['titulo']}", ""]
    if d["alertas"]:
        linhas += ["ATENÇÃO", *[f"  {'!' if n == 'aviso' else '-'} {t}" for n, t in d["alertas"]], ""]
    linhas += [f"EM RESUMO ({d['colunas'][0].lower()} · {d['colunas'][1].lower()})"]
    for x in d["destaques"]:
        linhas.append(f"  {x['rotulo']}: {_num(x['valor'], x['unidade'])} · {d['colunas'][1].lower()} {_num(x['media'], x['unidade'])} · {_junta(x['variacao'])}")
    if d.get("objetivos"):
        linhas += ["", "OBJETIVOS DO DIA"] + [f"  {'✔' if o['atingido'] else '✘'} {o['rotulo']}: {_num(o['ontem'])} de {_num(o['meta'])} ({o['pct']} %) · média 7 d {_num(o['media7'])} · "
                                              f"{o['dias_cumpridos']}/{o['dias']} dias cumpridos" for o in d["objetivos"]]
    for grupo, paineis in d["grupos"].items():
        linhas += ["", grupo.upper()]
        for p in paineis:
            linhas.append(f"  {p['titulo']}")
            for s in p["series"]:
                linhas.append(f"    {s['nome']}: {_num(s['valor'], p['unidade'])} ({d['colunas'][1].lower()} {_num(s['media'], p['unidade'])}, {_junta(s['variacao'])}) {s['miniatura']}")
    if d["inativos"]:
        linhas += ["", "Sem atividade: " + ", ".join(d["inativos"]) + "."]
    linhas += ["", f"Dias do fuso {d['fuso']}. Só contagens: nunca IPs, nomes, ficheiros nem textos."]
    if link:
        linhas.append(f"Painel: {link}/admin")
    return "\n".join(linhas) + "\n"


_E = html.escape


def _H(texto: str) -> str:
    """O texto escapado para o HTML, com espaços não separáveis nos milhares: um número nunca se parte em duas linhas."""
    return re.sub(r"(?<=\d) (?=\d{3}(?!\d))", "\u00a0", _E(texto))


def _nome_repete_o_titulo(nome: str, titulo: str) -> bool:
    """«Números gerados» / «Números»: escrever os dois não diz mais nada. (Um código curto, como «pt», nunca se omite.)"""
    return len(nome) > 3 and re.search(rf"(?<!\w){re.escape(nome)}(?!\w)", titulo, re.I) is not None


_FONTE = "font-family:-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif"
_CINZA, _TINTA, _LINHA, _MARCA = "#5b6472", "#1d2430", "#e3e6ec", "#7a1fa2"


def _cor_aviso(nivel: str) -> tuple[str, str]:
    return ("#fff4e0", "#8a5300") if nivel == "aviso" else ("#eaf2ff", "#1d4f91")


def envelope(titulo_pequeno: str, titulo_grande: str, corpo: str) -> str:
    """A casca HTML comum a TODOS os e-mails do serviço (relatório diário, resumos semanal/mensal e alertas imediatos): fundo cinza, cartão branco
    com cabeçalho na cor da marca, tudo em tabelas com estilos «inline» (o Gmail ignora `<style>`, SVG e scripts). `corpo` são as linhas `<tr>…</tr>`
    próprias de cada e-mail (destaques, grupos, alertas…), já fechadas; esta função só acrescenta a moldura à volta."""
    return (
        f"<!doctype html><html lang='pt'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>"
        f"<title>{_E(titulo_grande)}</title></head>"
        f"<body style=\"margin:0;padding:0;background:#f3f4f7;{_FONTE};color:{_TINTA}\">"
        f"<table role='presentation' width='100%' cellpadding='0' cellspacing='0' style='background:#f3f4f7'><tr><td align='center' style='padding:16px 8px'>"
        f"<table role='presentation' width='640' cellpadding='0' cellspacing='0' style='width:100%;max-width:640px;background:#ffffff;border-radius:8px'>"
        f"<tr><td style='padding:20px 24px;background:{_MARCA};color:#ffffff;border-radius:8px 8px 0 0'>"
        f"<div style='font-size:13px;letter-spacing:.04em;text-transform:uppercase;opacity:.9'>Gerador de Rifas · {_E(titulo_pequeno)}</div>"
        f"<div style='font-size:22px;font-weight:700;margin-top:4px'>{_E(titulo_grande)}</div></td></tr>"
        f"{corpo}</table></td></tr></table></body></html>")


def em_html(d: dict, link: str = "") -> str:
    def variacao(v: tuple[str, str]) -> str:
        return _H(_junta(v))

    p: list[str] = []
    if d["alertas"]:
        p.append("<tr><td style='padding:16px 16px 0'>")
        for nivel, texto in d["alertas"]:
            fundo, cor = _cor_aviso(nivel)
            p.append(f"<div style='background:{fundo};color:{cor};padding:8px 12px;border-radius:6px;margin-bottom:6px;font-size:14px'>"
                     f"{'⚠ ' if nivel == 'aviso' else 'ℹ '}{_H(texto)}</div>")
        p.append("</td></tr>")
    p.append("<tr><td style='padding:16px 16px 0'><table role='presentation' width='100%' cellpadding='0' cellspacing='6'>")
    for i in range(0, len(d["destaques"]), 2):                          # dois por linha: quatro ficavam com 80 px cada um num telemóvel
        p.append("<tr>")
        for x in d["destaques"][i:i + 2]:
            p.append(f"<td width='50%' valign='top' style='background:#f6f1fa;border-radius:6px;padding:10px'>"
                     f"<div style='font-size:12px;color:{_CINZA}'>{_E(x['rotulo'])}</div>"
                     f"<div style='font-size:24px;font-weight:700;white-space:nowrap'>{_H(_num(x['valor'], x['unidade']))}</div>"
                     f"<div style='font-size:12px;color:{_CINZA}'>{_E(d['colunas'][1].lower())} {_H(_num(x['media'], x['unidade']))} · {variacao(x['variacao'])}</div></td>")
        p.append("</tr>")
    p.append("</table></td></tr>")
    if d.get("objetivos"):
        p.append(f"<tr><td style='padding:18px 16px 0'><div style='font-size:16px;font-weight:700;color:{_MARCA};margin-bottom:6px'>Objetivos do dia</div>"
                 "<table role='presentation' width='100%' cellpadding='0' cellspacing='0' style='font-size:13px'>")
        for o in d["objetivos"]:
            cor = "#1b7a3a" if o["atingido"] else "#b3261e"
            p.append(f"<tr><td style='padding:4px 6px;border-bottom:1px solid {_LINHA}'>{_E(o['rotulo'])}</td>"
                     f"<td style='text-align:right;padding:4px 6px;border-bottom:1px solid {_LINHA};font-weight:600;color:{cor}'>{'✔' if o['atingido'] else '✘'} {_H(_num(o['ontem']))} de {_H(_num(o['meta']))} ({o['pct']} %)</td>"
                     f"<td style='text-align:right;padding:4px 6px;border-bottom:1px solid {_LINHA};color:{_CINZA}'>média 7 d {_H(_num(o['media7']))} · {o['dias_cumpridos']}/{o['dias']} dias</td></tr>")
        p.append("</table></td></tr>")
    cab = f"font-size:12px;color:{_CINZA};text-align:right;padding:4px;border-bottom:1px solid {_LINHA};white-space:nowrap"
    celula = f"text-align:right;padding:4px;border-bottom:1px solid {_LINHA};white-space:nowrap"
    for grupo, paineis in d["grupos"].items():
        p.append(f"<tr><td style='padding:18px 16px 0'><div style='font-size:16px;font-weight:700;color:{_MARCA};margin-bottom:6px'>{_E(grupo)}</div>"
                 f"<table role='presentation' width='100%' cellpadding='0' cellspacing='0' style='font-size:13px'>"
                 f"<tr><td style='{cab};text-align:left'>▁▄█ {_E(d['colunas'][3])}</td>" + "".join(f"<td style='{cab}'>{_E(c)}</td>" for c in d["colunas"][:3]) + "</tr>")
        for painel in paineis:
            varias = len(painel["series"]) > 1
            if varias:
                p.append(f"<tr><td colspan='4' style='padding:8px 4px 2px;font-weight:600'>{_E(painel['titulo'])}</td></tr>")
            for s in painel["series"]:
                nome = s["nome"] if varias else painel["titulo"] if _nome_repete_o_titulo(s["nome"], painel["titulo"]) else f"{painel['titulo']}: {s['nome']}"
                p.append(f"<tr><td style='padding:4px 4px 4px {14 if varias else 4}px;border-bottom:1px solid {_LINHA};word-break:break-word'>{_H(nome)}"
                         f"<div style='color:{_MARCA};font-size:11px;letter-spacing:1px;font-family:monospace;white-space:nowrap'>{s['miniatura']}</div></td>"
                         f"<td style='{celula};font-weight:600'>{_H(_num(s['valor'], painel['unidade']))}</td>"
                         f"<td style='{celula};color:{_CINZA}'>{_H(_num(s['media'], painel['unidade']))}</td>"
                         f"<td style='{celula};color:{_CINZA}'>{variacao(s['variacao'])}</td></tr>")
        p.append("</table></td></tr>")
    if d["inativos"]:
        p.append(f"<tr><td style='padding:16px 16px 0;font-size:13px;color:{_CINZA}'>Sem atividade neste período: {_E(', '.join(d['inativos']))}.</td></tr>")
    p.append(f"<tr><td style='padding:18px 16px 22px;font-size:12px;color:{_CINZA}'>Os dias são os do fuso {_E(d['fuso'])}. {_E(d['legenda'])} "
             f"Só contagens: nunca IPs, nomes, ficheiros nem textos de visitantes.")
    if link:
        p.append(f" <a href='{_E(link, quote=True)}/admin' style='color:{_MARCA}'>Abrir o painel</a>.")
    p.append("</td></tr>")
    return envelope(d["nome"], d["titulo"], "".join(p))


def construir(metricas, extras, dia: date, fuso: ZoneInfo, objetivos: dict | None = None) -> dict:
    """`{assunto, html, texto}` do relatório do `dia`."""
    d = montar(metricas, extras, dia, fuso, objetivos)
    link = config.url_publica()
    return {"assunto": assunto(d), "html": em_html(d, link), "texto": em_texto(d, link), "dia": dia.isoformat(), "alertas": len(d["alertas"])}


# ------------------------------------------------------------------ enviar
def ativo() -> bool:
    return bool(config.email_chave() and config.relatorio_destinos())


def enviar_relatorio(metricas, extras, dia: date, fuso: ZoneInfo, abrir=urllib.request.urlopen, teste: bool = False, objetivos: dict | None = None) -> str:
    """Monta e envia o relatório de `dia`; devolve o id do e-mail. `teste` põe «[Teste]» no assunto."""
    r = construir(metricas, extras, dia, fuso, objetivos)
    return email_envio.enviar(config.email_chave(), config.relatorio_remetente(), config.relatorio_destinos(),
                              ("[Teste] " if teste else "") + r["assunto"], r["html"], r["texto"], abrir,
                              unico="" if teste else f"relatorio:dia:{dia.isoformat()}")


def _metas(objetivos) -> dict:
    """As metas do dono (lidas da base só quando se vai enviar o relatório); uma base em baixo não impede o relatório: sai sem a secção de objetivos."""
    try:
        return objetivos.todos() if objetivos is not None else {}
    except Exception:  # noqa: BLE001
        return {}


def enviar_se_devido(relatorios, metricas, extras, estado: EstadoRelatorio, agora: float | None = None, abrir=urllib.request.urlopen, objetivos=None) -> str:
    """Chamado de poucos em poucos minutos. Devolve o que fez: `desligado`, `cedo` (ainda antes das 00:05), `espera` (falhou há pouco), `ja_enviado`, `enviado` ou `falhou`."""
    if not ativo() or relatorios is None:
        return "desligado"
    agora = time.time() if agora is None else agora
    fuso = ZoneInfo(config.relatorio_fuso())
    local = datetime.fromtimestamp(agora, fuso)
    if local.time() < DEPOIS_DAS:
        return "cedo"
    if agora < estado.proxima_tentativa:
        return "espera"
    dia = local.date() - timedelta(days=1)
    chave = dia.isoformat()
    if estado.dia_tratado == chave:
        return "ja_enviado"                                  # já tratado: nem consulta a base (o Neon pode adormecer entre uma meia-noite e a seguinte)
    try:
        if not relatorios.reservar(chave, agora):
            estado.dia_tratado = chave
            return "ja_enviado"
    except Exception as e:  # noqa: BLE001 - a base de dados em baixo: tenta-se daqui a pouco
        estado.falhou("dia", f"base: {type(e).__name__}", agora)
        estado.proxima_tentativa = agora + 300
        return "falhou"
    try:
        enviar_relatorio(metricas, extras, dia, fuso, abrir, objetivos=_metas(objetivos))
    except (email_envio.ErroEmail, ErroRelatorio) as e:
        motivo = str(e) or type(e).__name__
    except Exception as e:  # noqa: BLE001 - nada pode derrubar o ciclo do serviço
        motivo = type(e).__name__
    else:
        estado.correu_bem("dia")
        estado.dia_tratado = chave
        log.info("relatorio diario enviado: %s", chave)
        return "enviado"
    try:
        relatorios.libertar(chave)                             # desfaz a reserva: a próxima tentativa volta a enviar
    except Exception:  # noqa: BLE001
        log.warning("relatorio: nao consegui desfazer a reserva de %s", chave)
    estado.falhou("dia", motivo, agora)
    estado.proxima_tentativa = agora + ESPERA_APOS_FALHA_S
    log.warning("relatorio diario falhou (%s)", motivo)
    return "falhou"
