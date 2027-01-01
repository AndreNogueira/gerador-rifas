"""O ficheiro para a agenda (#517): um `.ics` (RFC 5545) com um só evento, que o Google Calendar, o Calendário da Apple e o Outlook sabem abrir. Só biblioteca
padrão, sem ficheiros nem rede.

**A hora:** quem organiza escreve a hora do relógio do sítio da festa; o ficheiro leva-a em **UTC** (com `Z`), convertida com o desvio que o aparelho dessa
pessoa tem **nesse dia** (`desvio`, minutos a leste de UTC: +60 em Lisboa no verão, 0 no inverno). Assim não há dúvidas em nenhuma agenda e não é preciso
`VTIMEZONE` (uma hora com `TZID` obrigava a escrevê-lo, e uma hora «solta», sem `Z` nem fuso, cada agenda lê à sua maneira). Sem hora de início, o evento
é o dia inteiro (`VALUE=DATE`, sem fusos)."""
from __future__ import annotations

import hashlib
import re
from datetime import date, datetime, time, timedelta, timezone

from .motor import ErroRifas

DURACAO_OMISSAO = timedelta(hours=3)                      # sem hora de fim
ANO_MIN, ANO_MAX = 2000, 2100
DESVIO_MAX = 14 * 60                                      # os fusos vão de -12:00 a +14:00
_DATA = re.compile(r"\d{4}-\d{2}-\d{2}")
_HORA = re.compile(r"([01]\d|2[0-3]):[0-5]\d")
# controlos que o TEXT não admite (o TAB admite-se; as mudanças de linha escrevem-se `\n`)
_CONTROLO = re.compile(r"[\x00-\x08\x0b-\x1f\x7f-\x9f\ud800-\udfff]")


def ler_data(texto: str) -> date:
    """A data `AAAA-MM-DD` (o que o `<input type=date>` envia). `err_agenda_data` se falta ou não existe."""
    texto = texto.strip()
    if _DATA.fullmatch(texto):
        try:
            d = date.fromisoformat(texto)
        except ValueError:                                # 30 de fevereiro
            pass
        else:
            if ANO_MIN <= d.year <= ANO_MAX:
                return d
    raise ErroRifas("err_agenda_data")


def ler_hora(texto: str) -> time | None:
    """A hora `HH:MM`, ou None se não se escreveu. `err_agenda_hora` se não é uma hora."""
    texto = texto.strip()
    if not texto:
        return None
    if not _HORA.fullmatch(texto):
        raise ErroRifas("err_agenda_hora")
    return time.fromisoformat(texto)


def momentos(data: str, inicio: str = "", fim: str = "") -> tuple:
    """O começo e o fim na hora do relógio: duas `date` (dia inteiro; o fim é o dia seguinte, que já não conta) ou dois `datetime` sem fuso. Um fim igual
    ou anterior ao começo é no dia seguinte (a festa passa da meia-noite). Sem hora de fim, `fim` fica None (quem converte para UTC soma-lhe a duração,
    para uma mudança da hora pelo meio não a encolher)."""
    dia = ler_data(data)
    h_inicio, h_fim = ler_hora(inicio), ler_hora(fim)
    if h_inicio is None:
        if h_fim is not None:
            raise ErroRifas("err_agenda_hora")
        return dia, dia + timedelta(days=1)
    comeco = datetime.combine(dia, h_inicio)
    if h_fim is None:
        return comeco, None
    fecho = datetime.combine(dia, h_fim)
    return comeco, fecho if fecho > comeco else fecho + timedelta(days=1)


def desvio_local(momento: datetime) -> int:
    """Os minutos a leste de UTC que este computador tem em `momento` (uma hora do relógio): o que a app Windows passa a `criar`."""
    return int(momento.astimezone().utcoffset().total_seconds() // 60)


def _utc(momento: datetime, desvio: int) -> datetime:
    if not -DESVIO_MAX <= desvio <= DESVIO_MAX:
        raise ErroRifas("err_agenda_hora")
    return momento - timedelta(minutes=desvio)


def _carimbo(momento: datetime) -> str:
    return momento.strftime("%Y%m%dT%H%M%SZ")


def escapar(texto: str) -> str:
    """Um valor TEXT (RFC 5545, 3.3.11): `\\`, `;`, `,` e as mudanças de linha escapados; os outros controlos saem."""
    texto = re.sub(r"\r\n|[\r\n\u2028\u2029]", "\n", texto)
    texto = _CONTROLO.sub("", texto)
    return texto.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\n", "\\n")


def dobrar(linha: str) -> str:
    """A linha partida em bocados de 75 octetos no máximo (RFC 5545, 3.1), sem cortar uma letra UTF-8 ao meio; a continuação começa por um espaço."""
    partes, atual, octetos = [], "", 0
    for letra in linha:
        n = len(letra.encode("utf-8"))
        if octetos + n > 75:
            partes.append(atual)
            atual, octetos = " ", 1
        atual += letra
        octetos += n
    partes.append(atual)
    return "\r\n".join(partes)


def criar(titulo: str, data: str, inicio: str = "", fim: str = "", local: str = "", descricao: str = "", ligacao: str = "",
          desvio_inicio: int = 0, desvio_fim: int = 0, agora: datetime | None = None) -> bytes:
    """O `.ics` (UTF-8, CRLF) com o evento. `data` é `AAAA-MM-DD`, `inicio` e `fim` são `HH:MM` ou vazios; `desvio_inicio`/`desvio_fim` são os minutos a
    leste de UTC no começo e no fim. A `ligacao` tem de vir já validada (é um valor URI, não se escapa). O `UID` depende só do título, do dia e do local:
    descarregar de novo, com outra hora, é o mesmo evento."""
    comeco, fecho = momentos(data, inicio, fim)
    agora = (agora or datetime.now(timezone.utc)).astimezone(timezone.utc)
    uid = hashlib.sha256("\n".join((titulo.strip(), data.strip(), local.strip())).encode("utf-8", "replace")).hexdigest()[:32]
    if isinstance(comeco, datetime):
        de = _utc(comeco, desvio_inicio)
        ate = de + DURACAO_OMISSAO if fecho is None else _utc(fecho, desvio_fim)
        if ate <= de:                                     # uma mudança da hora engoliu o evento
            ate = de + DURACAO_OMISSAO
        quando = [f"DTSTART:{_carimbo(de)}", f"DTEND:{_carimbo(ate)}"]
    else:
        quando = [f"DTSTART;VALUE=DATE:{comeco:%Y%m%d}", f"DTEND;VALUE=DATE:{fecho:%Y%m%d}"]
    linhas = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Gerador de Rifas//Cartaz//PT", "CALSCALE:GREGORIAN", "BEGIN:VEVENT",
              f"UID:{uid}@gerador-de-rifas", f"DTSTAMP:{_carimbo(agora)}", *quando, f"SUMMARY:{escapar(titulo.strip())}"]
    if local.strip():
        linhas.append(f"LOCATION:{escapar(local.strip())}")
    if descricao.strip():
        linhas.append(f"DESCRIPTION:{escapar(descricao.strip())}")
    if ligacao.strip():
        linhas.append(f"URL:{_CONTROLO.sub('', ligacao.strip())}")
    linhas += ["END:VEVENT", "END:VCALENDAR"]
    return ("\r\n".join(dobrar(x) for x in linhas) + "\r\n").encode("utf-8")
