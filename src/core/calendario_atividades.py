"""O calendário de atividades (bloco B7 do plano 4.0, `docs/PLANO_PROXIMA_VERSAO.md`): o programa de uma festa, de uma semana de campo de férias ou de um
horário semanal de atividades, pronto a imprimir e afixar. Vários dias (dias da semana de uma «semana tipo», sem datas, ou dias com data de um evento) e
atividades que **se repetem** em vários desses dias (a «aula de zumba» à segunda e à quarta escreve-se uma só vez).

- **Duas disposições:** `lista` (o programa dia a dia, com a hora, o nome e o local de cada atividade, em 1 a 3 colunas) e `grelha` (a grelha horária:
  um dia por coluna e as horas em linhas, cada atividade um bloco com a altura da duração; as que se sobrepõem no mesmo dia ficam lado a lado).
- **Configurações:** A5, A4 ou A3, vertical ou horizontal; mostrar ou não a hora de fim e o local; a semana começa à segunda ou ao domingo (só conta sem
  datas: com datas, os dias vão pela ordem do calendário); o desenho (cores e enfeites) é um dos do preçário (`core/precario.py`), com o mesmo cabeçalho,
  moldura e faixas — reaproveita-se o desenho do preçário em vez de um motor novo.
- **Horas:** `HH:MM` de 00:00 a 23:59; uma hora de fim menor do que a de início acaba no dia seguinte (o arraial das 22:00 às 02:00). Sem hora de fim, a
  atividade ocupa `DURACAO_SEM_FIM` minutos na grelha (na lista só se escreve o início). Em vez de uma hora exata, uma atividade pode ter só `periodo`
  (`"manha"` ou `"tarde"`, como um horário escolar de interrupção letiva): usa `PERIODOS` como intervalo fixo e escreve-se «Manhã»/«Tarde» em vez da hora.
- **Dias que não contam:** `Dia.conta = False` marca um feriado ou interrupção dentro de uma série de datas contínua (24 e 25 de dezembro, por exemplo):
  aparece em branco (sem «—» nem atividades) em vez de um dia normal sem nada; nenhuma atividade pode acontecer nesse dia (`validar` recusa-o).
- **Sobreposições:** duas atividades no mesmo dia e no mesmo local com horas que se cruzam são quase sempre um engano: `sobreposicoes` devolve-as (a interface
  avisa), mas o PDF desenha-se na mesma (pode ser de propósito).
Nada se guarda: os textos só entram no PDF. Os nomes dos dias saem da tabela `DIAS_SEMANA` (22 línguas; o PDF cai para o inglês se as letras da língua não
existirem nas fontes do PDF, como o hindi); um texto escrito pela pessoa que o PDF não consegue escrever dá `err_precario_texto` (as regras do preçário).
"""
from __future__ import annotations

import datetime as _dt
import io
import re
from dataclasses import dataclass, replace

from . import letras, precario
from .motor import ErroRifas

DISPOSICOES = ("lista", "grelha")
FORMATOS = ("A5", "A4", "A3")                       # os do preçário, menos os cartões de mesa
ORIENTACOES = precario.ORIENTACOES
MAX_DIAS = 14
MAX_ATIVIDADES = 150
MAX_TITULO, MAX_SUBTITULO, MAX_RODAPE = precario.MAX_TITULO, precario.MAX_SUBTITULO, precario.MAX_RODAPE
MAX_NOME, MAX_LOCAL, MAX_DIA = 50, 30, 30
MAX_PAGINAS = 5
DURACAO_SEM_FIM = 60                                # minutos que uma atividade sem hora de fim ocupa na grelha
DIAS_POR_PAGINA = 7                                 # na grelha: mais dias do que isto passam à página seguinte
PERIODOS = {"manha": (8 * 60, 13 * 60), "tarde": (13 * 60, 18 * 60)}    # intervalo fixo de cada período (em vez de uma hora exata)
ESCALA_MAX, ESCALA_MIN, PASSO_ESCALA = 1.4, 0.6, 0.05
_HORA = re.compile(r"([01]?\d|2[0-3]):([0-5]\d)")
_DATA = re.compile(r"\d{4}-\d{2}-\d{2}")

# Os nomes dos dias da semana (segunda-feira primeiro, como `date.weekday()`). O português do Brasil usa os de Portugal (são os mesmos).
DIAS_SEMANA: dict[str, tuple[str, ...]] = {
    "pt": ("Segunda-feira", "Terça-feira", "Quarta-feira", "Quinta-feira", "Sexta-feira", "Sábado", "Domingo"),
    "en": ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"),
    "es": ("Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"),
    "fr": ("Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi", "Samedi", "Dimanche"),
    "de": ("Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"),
    "it": ("Lunedì", "Martedì", "Mercoledì", "Giovedì", "Venerdì", "Sabato", "Domenica"),
    "nl": ("Maandag", "Dinsdag", "Woensdag", "Donderdag", "Vrijdag", "Zaterdag", "Zondag"),
    "pl": ("Poniedziałek", "Wtorek", "Środa", "Czwartek", "Piątek", "Sobota", "Niedziela"),
    "sv": ("Måndag", "Tisdag", "Onsdag", "Torsdag", "Fredag", "Lördag", "Söndag"),
    "cs": ("Pondělí", "Úterý", "Středa", "Čtvrtek", "Pátek", "Sobota", "Neděle"),
    "ro": ("Luni", "Marți", "Miercuri", "Joi", "Vineri", "Sâmbătă", "Duminică"),
    "el": ("Δευτέρα", "Τρίτη", "Τετάρτη", "Πέμπτη", "Παρασκευή", "Σάββατο", "Κυριακή"),
    "ru": ("Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота", "Воскресенье"),
    "tr": ("Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma", "Cumartesi", "Pazar"),
    "zh": ("星期一", "星期二", "星期三", "星期四", "星期五", "星期六", "星期日"),
    "ja": ("月曜日", "火曜日", "水曜日", "木曜日", "金曜日", "土曜日", "日曜日"),
    "ko": ("월요일", "화요일", "수요일", "목요일", "금요일", "토요일", "일요일"),
    "hi": ("सोमवार", "मंगलवार", "बुधवार", "गुरुवार", "शुक्रवार", "शनिवार", "रविवार"),
    "ca": ("Dilluns", "Dimarts", "Dimecres", "Dijous", "Divendres", "Dissabte", "Diumenge"),
    "uk": ("Понеділок", "Вівторок", "Середа", "Четвер", "П'ятниця", "Субота", "Неділя"),
    "id": ("Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"),
    "vi": ("Thứ Hai", "Thứ Ba", "Thứ Tư", "Thứ Năm", "Thứ Sáu", "Thứ Bảy", "Chủ Nhật"),
}
# Como se escreve o dia e o mês de uma data curta (sem ano: o programa é de uma festa, o ano vê-se no subtítulo se for preciso)
_DATA_CURTA = {"zh": "{m}月{d}日", "ja": "{m}月{d}日", "ko": "{m}월 {d}일", "de": "{d}.{m}.", "cs": "{d}. {m}.", "pl": "{d:02}.{m:02}", "ru": "{d:02}.{m:02}",
               "uk": "{d:02}.{m:02}", "ro": "{d:02}.{m:02}", "tr": "{d:02}.{m:02}", "nl": "{d}-{m}", "sv": "{d}/{m}"}

# O que se escreve em vez da hora quando a atividade tem só o período do dia (manhã/tarde, como um horário de interrupção letiva).
NOMES_PERIODO: dict[str, tuple[str, str]] = {
    "pt": ("Manhã", "Tarde"),
    "en": ("Morning", "Afternoon"),
    "es": ("Mañana", "Tarde"),
    "fr": ("Matin", "Après-midi"),
    "de": ("Vormittag", "Nachmittag"),
    "it": ("Mattina", "Pomeriggio"),
    "nl": ("Ochtend", "Middag"),
    "pl": ("Rano", "Popołudnie"),
    "sv": ("Förmiddag", "Eftermiddag"),
    "cs": ("Dopoledne", "Odpoledne"),
    "ro": ("Dimineață", "După-amiază"),
    "el": ("Πρωί", "Απόγευμα"),
    "ru": ("Утро", "День"),
    "tr": ("Sabah", "Öğleden sonra"),
    "zh": ("上午", "下午"),
    "ja": ("午前", "午後"),
    "ko": ("오전", "오후"),
    "hi": ("सुबह", "दोपहर"),
    "ca": ("Matí", "Tarda"),
    "uk": ("Ранок", "День"),
    "id": ("Pagi", "Siang"),
    "vi": ("Sáng", "Chiều"),
}


@dataclass(frozen=True)
class Dia:
    """Um dia do calendário: um dia da semana (`semana`, 0 = segunda … 6 = domingo) de uma semana tipo, ou um dia com `data` (`aaaa-mm-dd`; o dia da
    semana é o da data). `titulo` (opcional) troca o nome automático («Sábado», «Sábado, 12/7») por outro («Dia da abertura»). `conta = False` marca um
    feriado ou interrupção dentro de uma série de datas contínua: o dia aparece (o título vê-se), mas em branco, e nenhuma atividade pode acontecer nele."""
    semana: int = 0
    data: str = ""
    titulo: str = ""
    conta: bool = True


@dataclass(frozen=True)
class Atividade:
    """Uma atividade: o nome, a hora de início e (opcional) a de fim, o local (opcional) e os dias (índices de `Calendario.dias`) em que acontece.
    `destaque` põe-na na cor de realce (o concerto principal, a missa da festa). Em vez de `inicio`/`fim`, pode ter só `periodo` (`"manha"` ou `"tarde"`,
    ver `PERIODOS`) — as duas coisas são alternativas: com `periodo`, `inicio` e `fim` ficam vazios."""
    nome: str = ""
    inicio: str = ""
    fim: str = ""
    local: str = ""
    dias: tuple = (0,)
    destaque: bool = False
    periodo: str = ""


@dataclass(frozen=True)
class Calendario:
    dias: tuple = ()
    atividades: tuple = ()
    titulo: str = ""
    subtitulo: str = ""
    rodape: str = ""
    desenho: str = "quermesse"                      # um id de `core.precario.POR_ID` (os 24 desenhos da galeria e o quadro negro)
    cores: tuple = ("", "", "")                     # como no preçário: `#RRGGBB` (principal, destaque, papel); vazio = a do desenho
    formato: str = "A4"
    orientacao: str = "horizontal"                  # o normal para afixar um calendário de parede; vertical fica como opção extra
    disposicao: str = "lista"
    mostrar_fim: bool = True
    mostrar_local: bool = True
    domingo_primeiro: bool = False
    lingua: str = "pt"


# ------------------------------------------------------------------ horas, dias e a ordem do programa
def minutos(hora: str) -> int:
    """`HH:MM` (ou `H:MM`) em minutos desde a meia-noite; `err_calendario_hora` se não é uma hora de 00:00 a 23:59."""
    m = _HORA.fullmatch(hora.strip()) if isinstance(hora, str) else None
    if not m:
        raise ErroRifas("err_calendario_hora", hora=str(hora)[:8])
    return int(m.group(1)) * 60 + int(m.group(2))


def texto_hora(mins: int) -> str:
    """Minutos (podem passar da meia-noite: 26:00) como `HH:MM` do relógio (02:00)."""
    mins %= 24 * 60
    return f"{mins // 60:02d}:{mins % 60:02d}"


def intervalo(a: Atividade) -> tuple[int, int]:
    """(início, fim) em minutos; uma hora de fim menor do que a de início acaba no dia seguinte (fim > 24:00); sem fim, `DURACAO_SEM_FIM` minutos. Com
    `periodo` (em vez de hora exata), o intervalo fixo de `PERIODOS`."""
    if a.periodo:
        return PERIODOS[a.periodo]
    i = minutos(a.inicio)
    if not a.fim.strip():
        return i, i + DURACAO_SEM_FIM
    f = minutos(a.fim)
    return i, f if f > i else f + 24 * 60


def _data(dia: Dia) -> _dt.date | None:
    if not dia.data:
        return None
    if not _DATA.fullmatch(dia.data):
        raise ErroRifas("err_calendario_dias", max=MAX_DIAS)
    try:
        return _dt.date.fromisoformat(dia.data)
    except ValueError:
        raise ErroRifas("err_calendario_dias", max=MAX_DIAS) from None


def dia_da_semana(dia: Dia) -> int:
    """0 (segunda) a 6 (domingo): o da data, se a tem; senão `dia.semana`."""
    d = _data(dia)
    return d.weekday() if d else dia.semana


def ordem_dos_dias(c: Calendario) -> list[int]:
    """Os índices de `c.dias` pela ordem do programa: com datas, a do calendário; sem datas, a da semana (a começar à segunda ou ao domingo)."""
    def chave(i: int):
        dia = c.dias[i]
        d = _data(dia)
        if d:
            return (d.toordinal(), i)
        return ((dia.semana + (1 if c.domingo_primeiro else 0)) % 7, i)
    return sorted(range(len(c.dias)), key=chave)


def programa(c: Calendario) -> list[tuple[int, list[Atividade]]]:
    """[(índice do dia, as atividades desse dia por hora de início)] pela ordem dos dias. Uma atividade de vários dias aparece em cada um deles."""
    saida = []
    for i in ordem_dos_dias(c):
        doDia = [a for a in c.atividades if i in a.dias]
        doDia.sort(key=lambda a: (intervalo(a)[0], intervalo(a)[1], a.nome.casefold()))
        saida.append((i, doDia))
    return saida


def faixas(atividades: list[Atividade]) -> list[tuple[int, int]]:
    """Para a grelha: (faixa, nº de faixas do grupo) de cada atividade, na mesma ordem. Atividades que se cruzam ficam lado a lado (cada uma na primeira faixa
    livre); as que não se cruzam com nenhuma ocupam a largura toda. Um «grupo» é um conjunto de atividades ligadas por cruzamentos."""
    ordem = sorted(range(len(atividades)), key=lambda k: intervalo(atividades[k]))
    faixa_de: dict[int, int] = {}
    grupos: list[list[int]] = []
    fim_do_grupo = -1
    fins_das_faixas: list[int] = []
    for k in ordem:
        ini, fim = intervalo(atividades[k])
        if ini >= fim_do_grupo:                              # começa um grupo novo: nada do anterior ainda está a decorrer
            grupos.append([])
            fins_das_faixas = []
        livre = next((n for n, f in enumerate(fins_das_faixas) if f <= ini), None)
        if livre is None:
            fins_das_faixas.append(fim)
            livre = len(fins_das_faixas) - 1
        else:
            fins_das_faixas[livre] = fim
        faixa_de[k] = livre
        grupos[-1].append(k)
        fim_do_grupo = max(fim_do_grupo, fim) if grupos[-1][:-1] else fim
    total_de: dict[int, int] = {}
    for g in grupos:
        n = max(faixa_de[k] for k in g) + 1
        for k in g:
            total_de[k] = n
    return [(faixa_de[k], total_de[k]) for k in range(len(atividades))]


def primeiro_dia_que_conta(contam) -> tuple:
    """Os dias com que uma atividade nova começa: o primeiro que conta (um feriado não tem atividades, #544); nenhum, se nenhum conta."""
    return next(((i,) for i, conta in enumerate(contam) if conta), ())


def sobreposicoes(c: Calendario) -> list[tuple[int, str, str]]:
    """As atividades que se cruzam no mesmo dia **e no mesmo local** (escrito igual, sem contar maiúsculas): [(índice do dia, nome, nome)]. Sem local não conta
    (duas coisas ao mesmo tempo em sítios diferentes é normal numa festa)."""
    achadas = []
    for i, doDia in programa(c):
        for x, a in enumerate(doDia):
            for b in doDia[x + 1:]:
                la, lb = " ".join(a.local.split()).casefold(), " ".join(b.local.split()).casefold()
                if not la or la != lb:
                    continue
                (ia, fa), (ib, fb) = intervalo(a), intervalo(b)
                if ia < fb and ib < fa:
                    achadas.append((i, a.nome, b.nome))
    return achadas


def horas_da_grelha(c: Calendario) -> tuple[int, int]:
    """A primeira e a última hora (inteiras, a última pode passar de 24) que a grelha mostra: da hora cheia antes da primeira atividade à hora cheia depois da
    última a acabar; pelo menos 2 horas."""
    todos = [intervalo(a) for a in c.atividades]
    h0 = min(i for i, _ in todos) // 60
    h1 = -(-max(f for _, f in todos) // 60)
    return h0, max(h1, h0 + 2)


# ------------------------------------------------------------------ os nomes que se escrevem
def _lingua_do_pdf(lingua: str) -> str:
    base = "pt" if lingua == "pt-br" else lingua
    return base if base in DIAS_SEMANA and not any(letras.em_falta(n) for n in DIAS_SEMANA[base]) else "en"


def _lingua_periodo_pdf(lingua: str) -> str:
    """Como `_lingua_do_pdf`, mas para `NOMES_PERIODO` (cai para inglês se as letras da língua não existirem nas fontes do PDF)."""
    base = "pt" if lingua == "pt-br" else lingua
    return base if base in NOMES_PERIODO and not any(letras.em_falta(n) for n in NOMES_PERIODO[base]) else "en"


def nome_da_semana(semana: int, lingua: str) -> str:
    """O nome do dia da semana na língua (o do Brasil é o de Portugal; uma língua desconhecida dá o inglês)."""
    base = "pt" if lingua == "pt-br" else lingua
    return DIAS_SEMANA.get(base, DIAS_SEMANA["en"])[semana]


def nome_periodo(periodo: str, lingua: str) -> str:
    """«Manhã» ou «Tarde» na língua (o do Brasil é o de Portugal; uma língua desconhecida dá o inglês)."""
    base = "pt" if lingua == "pt-br" else lingua
    return NOMES_PERIODO.get(base, NOMES_PERIODO["en"])[0 if periodo == "manha" else 1]


def data_curta(data: str, lingua: str) -> str:
    """`aaaa-mm-dd` como o dia e o mês na língua («12/7», «12.7.», «7月12日»)."""
    d = _dt.date.fromisoformat(data)
    base = "pt" if lingua == "pt-br" else lingua
    return _DATA_CURTA.get(base, "{d}/{m}").format(d=d.day, m=d.month)


def nome_do_dia(dia: Dia, lingua: str) -> str:
    """O nome que o dia leva: o `titulo` escrito pela pessoa, ou o dia da semana (e a data curta, se a tem)."""
    if dia.titulo.strip():
        return " ".join(dia.titulo.split())
    nome = nome_da_semana(dia_da_semana(dia), lingua)
    return f"{nome}, {data_curta(dia.data, lingua)}" if dia.data else nome


# ------------------------------------------------------------------ validação
def validar(c: Calendario) -> None:
    """Levanta `ErroRifas` (`err_calendario_dias`, `err_calendario_atividades`, `err_calendario_hora` e `err_precario_texto` dos textos) com o que não serve."""
    if (c.desenho not in precario.POR_ID or c.formato not in FORMATOS or c.orientacao not in ORIENTACOES or c.disposicao not in DISPOSICOES
            or len(c.cores) != 3 or not all(isinstance(x, str) for x in c.cores)):
        raise ErroRifas("err_precario_texto", car="?")
    for x in c.cores:
        precario.marca.cor_de_hex(x)                                         # `err_cor` se não é #RRGGBB
    if not isinstance(c.dias, tuple) or not 1 <= len(c.dias) <= MAX_DIAS or not all(isinstance(d, Dia) for d in c.dias):
        raise ErroRifas("err_calendario_dias", max=MAX_DIAS)
    com_data = [bool(d.data) for d in c.dias]
    if any(com_data) and not all(com_data):                                  # ou todos com data (um evento) ou nenhum (uma semana tipo)
        raise ErroRifas("err_calendario_dias", max=MAX_DIAS)
    vistos = set()
    letras.registar()
    for d in c.dias:
        if (isinstance(d.semana, bool) or not isinstance(d.semana, int) or not 0 <= d.semana <= 6 or not isinstance(d.titulo, str)
                or not isinstance(d.data, str) or not isinstance(d.conta, bool)):
            raise ErroRifas("err_calendario_dias", max=MAX_DIAS)
        _data(d)
        chave = d.data or (d.semana, " ".join(d.titulo.split()).casefold())
        if chave in vistos:                                                  # o mesmo dia duas vezes (o mesmo dia da semana só com títulos diferentes)
            raise ErroRifas("err_calendario_dias", max=MAX_DIAS)
        vistos.add(chave)
        precario._texto_ok(d.titulo, MAX_DIA)
    for t, m in ((c.titulo, MAX_TITULO), (c.subtitulo, MAX_SUBTITULO), (c.rodape, MAX_RODAPE)):
        precario._texto_ok(t, m)
    if not isinstance(c.atividades, tuple) or not 1 <= len(c.atividades) <= MAX_ATIVIDADES:
        raise ErroRifas("err_calendario_atividades", max=MAX_ATIVIDADES)
    for n, a in enumerate(c.atividades, 1):
        if isinstance(a, Atividade) and isinstance(a.nome, str) and isinstance(a.dias, tuple) and (
                not a.nome.strip() or not a.dias or any(isinstance(i, int) and 0 <= i < len(c.dias) and not c.dias[i].conta for i in a.dias)):
            raise ErroRifas("err_calendario_incompleta", n=n)                # diz qual está por completar (#527)
        if (not isinstance(a, Atividade) or not isinstance(a.nome, str) or not a.nome.strip() or not isinstance(a.dias, tuple) or not a.dias
                or len(set(a.dias)) != len(a.dias) or any(isinstance(i, bool) or not isinstance(i, int) or not 0 <= i < len(c.dias) for i in a.dias)):
            raise ErroRifas("err_calendario_atividades", max=MAX_ATIVIDADES)
        precario._texto_ok(a.nome, MAX_NOME)
        precario._texto_ok(a.local, MAX_LOCAL)
        if not isinstance(a.periodo, str) or a.periodo not in ("", *PERIODOS):
            raise ErroRifas("err_calendario_atividades", max=MAX_ATIVIDADES)
        if a.periodo:
            if a.inicio.strip() or a.fim.strip():                           # período e hora exata são alternativas
                raise ErroRifas("err_calendario_atividades", max=MAX_ATIVIDADES)
        else:
            minutos(a.inicio)
            if a.fim.strip() and minutos(a.fim) == minutos(a.inicio):       # 0 minutos não é uma duração (e 24 h seria engano)
                raise ErroRifas("err_calendario_hora", hora=a.fim.strip()[:8])


# ------------------------------------------------------------------ o desenho
def _como_precario(c: Calendario) -> precario.Precario:
    """O «preçário» só com o que o cabeçalho, a moldura e as cores do preçário precisam: reaproveita-se o desenho dele."""
    return precario.Precario(titulo=c.titulo, subtitulo=c.subtitulo, rodape=c.rodape, desenho=c.desenho, cores=c.cores, formato=c.formato,
                             orientacao=c.orientacao, lingua=c.lingua if c.lingua in precario.cat.LINGUAS else "en")


@dataclass(frozen=True)
class _Pagina:
    larg: float
    alt: float
    f: float
    quadro: tuple
    cab1: float
    cab2: float
    rodape_h: float
    pad: float
    espaco_cab: float

    def corpo(self, primeira: bool) -> tuple[float, float, float, float]:
        """(x, y de baixo, largura, altura) da área do conteúdo."""
        qx, qy, qw, qh = self.quadro
        cab = self.cab1 if primeira else self.cab2
        topo = qy + qh - cab - self.espaco_cab
        base = qy + self.rodape_h
        return qx + self.pad, base, qw - 2 * self.pad, topo - base


def _medidas(c: Calendario) -> _Pagina:
    larg, alt = precario.FORMATOS[c.formato]
    if c.orientacao == "horizontal":
        larg, alt = alt, larg
    f = min(larg, alt) / 595.28
    margem = 22 * f
    quadro = (margem, margem, larg - 2 * margem, alt - 2 * margem)
    qh = quadro[3]
    cab1 = min(max(qh * 0.15, 70 * f), 120 * f) if c.orientacao == "vertical" else min(max(qh * 0.18, 60 * f), 100 * f)
    rodape_h = (34 if c.rodape.strip() else 16) * f + 20 * f
    return _Pagina(larg, alt, f, quadro, cab1, 46 * f, rodape_h, 16 * f, 22 * f)


def _moldura(cv, p: precario.Precario, d, m: _Pagina, primeira: bool, n: int, total: int) -> None:
    """O fundo, a moldura, o cabeçalho, as faixas e o rodapé: os do preçário (`precario._cabecalho`, `precario._faixa`)."""
    qx, qy, qw, qh = m.quadro
    f = m.f
    cv.setFillColorRGB(*d.papel)
    cv.rect(0, 0, m.larg, m.alt, stroke=0, fill=1)
    cv.setStrokeColorRGB(*d.principal)
    cv.setLineWidth(3 * f)
    cv.roundRect(qx, qy, qw, qh, 14 * f, stroke=1, fill=0)
    cv.setStrokeColorRGB(*d.destaque)
    cv.setLineWidth(0.9 * f)
    cv.roundRect(qx + 5 * f, qy + 5 * f, qw - 10 * f, qh - 10 * f, 10 * f, stroke=1, fill=0)
    precario._cabecalho(cv, p, d, m.quadro, m.cab1 if primeira else m.cab2, f, completo=primeira)
    precario._faixa(cv, d, qx + 12 * f, qx + qw - 12 * f, qy + 9 * f, topo=False)
    if p.rodape.strip():
        t, tam = precario._ajustado(p.rodape.strip(), False, 10.5 * f, qw - 2 * m.pad - 60 * f, 6.5 * f)
        cv.setFillColorRGB(*precario._cor_rodape(d))
        cv.setFont(letras.fonte(t), tam)
        cv.drawCentredString(qx + qw / 2, qy + 30 * f, t)
    if total > 1:
        cv.setFillColorRGB(*precario._cor_rodape(d))
        cv.setFont("Vera", 9 * f)
        cv.drawRightString(qx + qw - 14 * f, qy + 14 * f, f"{n + 1}/{total}")


def _texto_das_horas(c: Calendario, a: Atividade) -> str:
    if a.periodo:
        return nome_periodo(a.periodo, _lingua_periodo_pdf(c.lingua))
    ini, fim = intervalo(a)
    if c.mostrar_fim and a.fim.strip():
        return f"{texto_hora(ini)}–{texto_hora(fim)}"
    return texto_hora(ini)


# ---- a lista (o programa dia a dia)
@dataclass(frozen=True)
class _Bloco:
    tipo: str                           # "dia" | "ativ"
    altura: float
    dia: int = 0
    atividade: Atividade | None = None


def _blocos_da_lista(c: Calendario, f: float, s: float) -> list[_Bloco]:
    blocos = []
    for i, doDia in programa(c):
        blocos.append(_Bloco("dia", 30 * f * s, i))
        for a in doDia:
            com_local = c.mostrar_local and a.local.strip()
            blocos.append(_Bloco("ativ", (19 + (11 if com_local else 0)) * f * s, i, a))
        if not doDia and c.dias[i].conta:
            blocos.append(_Bloco("ativ", 19 * f * s, i, None))                # um dia sem nada: uma linha com «—»
        # um dia que não conta (feriado/interrupção) fica só com o título: nem atividades nem «—»
    return blocos


def _paginar_lista(blocos: list[_Bloco], ncol: int, alturas: tuple[float, float], folga: float) -> list[list[list[_Bloco]]]:
    """Os blocos em colunas e páginas, por ordem. O título de um dia nunca fica sozinho no fim de uma coluna; um dia que continua noutra coluna repete o título."""
    paginas: list[list[list[_Bloco]]] = [[[]]]
    usado = 0.0

    def altura_util() -> float:
        return alturas[0] if len(paginas) == 1 else alturas[1]

    def nova_coluna() -> None:
        nonlocal usado
        if len(paginas[-1]) < ncol:
            paginas[-1].append([])
        else:
            paginas.append([[]])
        usado = 0.0

    k = 0
    while k < len(blocos):
        b = blocos[k]
        col = paginas[-1][-1]
        antes = folga if (b.tipo == "dia" and col) else 0.0
        precisa = antes + b.altura + (blocos[k + 1].altura if b.tipo == "dia" and k + 1 < len(blocos) else 0.0)
        if col and usado + precisa > altura_util():
            nova_coluna()
            if b.tipo == "ativ":                                              # continua o dia numa coluna nova: repete o título dele
                titulo = next(x for x in reversed(blocos[:k]) if x.tipo == "dia" and x.dia == b.dia)
                paginas[-1][-1].append(titulo)
                usado = titulo.altura
            continue
        if not col and b.altura > altura_util():                             # nem numa coluna vazia cabe: a escala é grande demais
            return [[[]]] * (MAX_PAGINAS + 1)
        col.append(b)
        usado += antes + b.altura
        k += 1
    return paginas


def _desenhar_lista(cv, c: Calendario, d, m: _Pagina, colunas: list[list[_Bloco]], ncol: int, s: float, x0: float, topo: float, largura: float) -> None:
    f = m.f
    gap = 18 * f
    col_larg = (largura - gap * (ncol - 1)) / ncol
    realce, texto, suave = precario._cor_realce(d), precario._cor_texto(d), precario._cor_suave(d)
    claro = precario._luminancia(d.principal) >= 0.58
    no_titulo = (0.12, 0.12, 0.12) if claro else (1.0, 1.0, 1.0)
    textos_horas = [_texto_das_horas(c, a) for a in c.atividades] or ["00:00"]
    larg_hora = max(letras.largura(t, True, 10.5 * f * s) for t in textos_horas) + 10 * f * s
    for k, coluna in enumerate(colunas):
        x = x0 + k * (col_larg + gap)
        y = topo
        for j, b in enumerate(coluna):
            if b.tipo == "dia":
                y -= (8 * f * s) if j else 0
                h = b.altura - 6 * f * s
                cv.setFillColorRGB(*d.principal)
                cv.roundRect(x, y - h, col_larg, h, 6 * f, stroke=0, fill=1)
                nome = nome_do_dia(c.dias[b.dia], _lingua_do_pdf(c.lingua)) if not c.dias[b.dia].titulo.strip() else nome_do_dia(c.dias[b.dia], c.lingua)
                t, tam = precario._ajustado(nome, True, 13.5 * f * s, col_larg - 16 * f, 7 * f)
                cv.setFillColorRGB(*no_titulo)
                cv.setFont(letras.fonte(t, True), tam)
                cv.drawString(x + 8 * f, y - h / 2 - tam * 0.34, t)
                y -= b.altura
                continue
            a = b.atividade
            if a is None:
                cv.setFillColorRGB(*precario._cor_suave_texto(d))
                cv.setFont("Vera", 10.5 * f * s)
                cv.drawString(x + 6 * f, y - 13.5 * f * s, "—")
                y -= b.altura
                continue
            base = y - 13.5 * f * s
            horas = _texto_das_horas(c, a)
            cv.setFillColorRGB(*(realce if a.destaque else texto))
            cv.setFont(letras.fonte(horas, True), 10.5 * f * s)
            cv.drawString(x + 6 * f, base, horas)
            xn = x + 6 * f + larg_hora
            nome, tam = precario._ajustado(" ".join(a.nome.split()), True, 11 * f * s, x + col_larg - 4 * f - xn, 6.5 * f)
            cv.setFillColorRGB(*(realce if a.destaque else texto))
            cv.setFont(letras.fonte(nome, True), tam)
            cv.drawString(xn, base, nome)
            if c.mostrar_local and a.local.strip():
                local, tam2 = precario._ajustado(" ".join(a.local.split()), False, 8.5 * f * s, x + col_larg - 4 * f - xn, 6 * f)
                cv.setFillColorRGB(*precario._cor_suave_texto(d))
                cv.setFont(letras.fonte(local), tam2)
                cv.drawString(xn, base - 11 * f * s, local)
            cv.setStrokeColorRGB(*suave)                                       # um fio pontilhado entre atividades
            cv.setLineWidth(0.4 * f)
            cv.setDash(1, 2.5)
            cv.line(x + 4 * f, y - b.altura + 2 * f * s, x + col_larg - 4 * f, y - b.altura + 2 * f * s)
            cv.setDash()
            y -= b.altura


def _ncol_da_lista(c: Calendario, m: _Pagina) -> int:
    maximo = 3 if m.larg > m.alt else (2 if m.larg >= 500 else 1)
    return max(1, min(maximo, len(c.dias)))


def _plano_da_lista(c: Calendario, m: _Pagina) -> tuple[int, float, list]:
    """(colunas, escala, páginas): a maior letra com que o programa cabe numa página; se não cabe com letra legível, em mais páginas (até `MAX_PAGINAS`).
    Com a mesma letra, menos colunas (um programa curto ocupa a largura toda em vez de deixar colunas vazias à direita)."""
    alturas = (m.corpo(True)[3], m.corpo(False)[3])
    for n_paginas, escala_min in ((1, 0.85), (MAX_PAGINAS, ESCALA_MIN)):
        melhor = None
        for ncol in range(1, _ncol_da_lista(c, m) + 1):
            s = ESCALA_MAX
            while s >= escala_min - 1e-9:
                paginas = _paginar_lista(_blocos_da_lista(c, m.f, s), ncol, alturas, 8 * m.f * s)
                if len(paginas) <= n_paginas:
                    if melhor is None or s > melhor[1] + 1e-9:
                        melhor = (ncol, s, paginas)
                    break
                s = round(s - PASSO_ESCALA, 4)
        if melhor:
            return melhor
    raise ErroRifas("err_calendario_cheio", max=MAX_PAGINAS)


# ---- a grelha horária
def _desenhar_grelha(cv, c: Calendario, d, m: _Pagina, dias: list[tuple[int, list[Atividade]]], h0: int, h1: int, area: tuple) -> None:
    f = m.f
    x0, base, largura, altura = area
    eixo = 34 * f
    cab_dia = 24 * f
    n = len(dias)
    col = (largura - eixo) / n
    topo = base + altura
    hora_h = (altura - cab_dia) / (h1 - h0)
    texto, suave, realce = precario._cor_texto(d), precario._cor_suave(d), precario._cor_realce(d)
    claro = precario._luminancia(d.principal) >= 0.58
    no_titulo = (0.12, 0.12, 0.12) if claro else (1.0, 1.0, 1.0)
    # as linhas das horas e o eixo
    tam_hora = min(8.5 * f, hora_h * 0.6)
    for h in range(h0, h1 + 1):
        y = topo - cab_dia - (h - h0) * hora_h
        cv.setStrokeColorRGB(*suave)
        cv.setLineWidth(0.35 * f)
        cv.line(x0 + eixo - 3 * f, y, x0 + largura, y)
        if h < h1:
            cv.setFillColorRGB(*precario._cor_suave_texto(d))
            cv.setFont("Vera", tam_hora)
            cv.drawRightString(x0 + eixo - 5 * f, y - tam_hora - 1 * f, texto_hora(h * 60))
    lg_dias = _lingua_do_pdf(c.lingua)
    for k, (i, doDia) in enumerate(dias):
        x = x0 + eixo + k * col
        # o título do dia
        cv.setFillColorRGB(*d.principal)
        cv.roundRect(x + 1.5 * f, topo - cab_dia + 2 * f, col - 3 * f, cab_dia - 2 * f, 5 * f, stroke=0, fill=1)
        dia = c.dias[i]
        nome = nome_do_dia(dia, c.lingua if dia.titulo.strip() else lg_dias)
        t, tam = precario._ajustado(nome, True, 10.5 * f, col - 8 * f, 5.5 * f)
        cv.setFillColorRGB(*no_titulo)
        cv.setFont(letras.fonte(t, True), tam)
        cv.drawCentredString(x + col / 2, topo - cab_dia / 2 + 1 * f - tam * 0.34, t)
        cv.setStrokeColorRGB(*suave)
        cv.setLineWidth(0.35 * f)
        cv.line(x, topo - cab_dia, x, base)
        # os blocos das atividades
        for a, (faixa, total) in zip(doDia, faixas(doDia), strict=True):
            ini, fim = intervalo(a)
            larg_faixa = (col - 4 * f) / total
            bx = x + 2 * f + faixa * larg_faixa
            by_topo = topo - cab_dia - (ini / 60 - h0) * hora_h
            bh = max((fim - ini) / 60 * hora_h, 6 * f)
            fundo = precario._misturar(realce if a.destaque else d.principal, d.papel, 0.55 if a.destaque else 0.78)
            cv.setFillColorRGB(*fundo)
            cv.setStrokeColorRGB(*(realce if a.destaque else d.principal))
            cv.setLineWidth(0.8 * f)
            cv.roundRect(bx + 0.8 * f, by_topo - bh + 0.8 * f, larg_faixa - 1.6 * f, bh - 1.6 * f, 3 * f, stroke=1, fill=1)
            _texto_do_bloco(cv, c, a, d, precario._legivel(texto, fundo), precario._cor_suave_texto(d, fundo), bx + 3.5 * f, by_topo - 2 * f, larg_faixa - 7 * f, bh - 4 * f, f)


def _texto_do_bloco(cv, c: Calendario, a: Atividade, d, texto, suave, x: float, y_topo: float, largura: float, altura: float, f: float) -> None:
    """A hora, o nome e (se cabe) o local dentro do bloco de uma atividade na grelha: o que não cabe na altura do bloco fica de fora (nunca por cima de outro)."""
    if largura < 8 * f or altura < 5 * f:
        return
    tam = max(5 * f, min(8.5 * f, altura * 0.42))
    y = y_topo
    linhas = [("hora", _texto_das_horas(c, a), suave if not a.destaque else texto, True), (None, " ".join(a.nome.split()), texto, True)]
    if c.mostrar_local and a.local.strip():
        linhas.append((None, " ".join(a.local.split()), suave, False))
    for tipo, valor, cor, negrito in linhas:
        if y - tam < y_topo - altura - 0.5 * f:
            break
        t, tam_ = precario._ajustado(valor, negrito, tam, largura, 4.5 * f) if tipo is None else (valor, tam)
        if tipo == "hora":
            while tam_ > 4.5 * f and letras.largura(t, True, tam_) > largura:
                tam_ -= 0.25
            if letras.largura(t, True, tam_) > largura:
                t = texto_hora(intervalo(a)[0])
        y -= tam_ * 1.05
        cv.setFillColorRGB(*cor)
        cv.setFont(letras.fonte(t, negrito), tam_)
        cv.drawString(x, y, t)
        y -= tam_ * 0.15


def paginas_da_grelha(c: Calendario, m: _Pagina | None = None) -> list[list[tuple[int, list[Atividade]]]]:
    """Os dias da grelha repartidos por páginas: até `DIAS_POR_PAGINA` (4 numa folha estreita, A5 de pé) dias por página."""
    m = m or _medidas(c)
    por_pagina = DIAS_POR_PAGINA if m.larg >= 500 else 4
    prog = programa(c)
    return [prog[k:k + por_pagina] for k in range(0, len(prog), por_pagina)]


def criar_pdf(c: Calendario) -> bytes:
    """O PDF do calendário (1 a `MAX_PAGINAS` páginas). Levanta `ErroRifas` se algo não serve (ver `validar`)."""
    validar(c)
    from reportlab.pdfgen import canvas
    p = _como_precario(c)
    d = precario._desenho(p)
    m = _medidas(c)
    saida = io.BytesIO()
    cv = canvas.Canvas(saida, pagesize=(m.larg, m.alt), pageCompression=1, invariant=1)
    cv.setTitle(c.titulo.strip() or "Calendário")
    if c.disposicao == "grelha":
        h0, h1 = horas_da_grelha(c)
        paginas = paginas_da_grelha(c, m)
        if len(paginas) > MAX_PAGINAS:
            raise ErroRifas("err_calendario_cheio", max=MAX_PAGINAS)
        for n, dias in enumerate(paginas):
            _moldura(cv, p, d, m, n == 0, n, len(paginas))
            x, base, largura, altura = m.corpo(n == 0)
            _desenhar_grelha(cv, c, d, m, dias, h0, h1, (x, base, largura, altura))
            cv.showPage()
    else:
        ncol, s, paginas = _plano_da_lista(c, m)
        for n, colunas in enumerate(paginas):
            _moldura(cv, p, d, m, n == 0, n, len(paginas))
            x, base, largura, altura = m.corpo(n == 0)
            maior = max((sum(b.altura for b in col) for col in colunas), default=0.0)
            folga = max(0.0, (altura - maior) / 3) if len(paginas) == 1 else 0.0          # pouco programa: um pouco mais abaixo do cabeçalho, não colado
            _desenhar_lista(cv, c, d, m, colunas, ncol, s, x, base + altura - folga, largura)
            cv.showPage()
    cv.save()
    return saida.getvalue()


# ------------------------------------------------------------------ de dicionários (a API e a app Windows)
def _texto(v, padrao: str = "") -> str:
    if v is None:
        return padrao
    if not isinstance(v, str):
        raise ErroRifas("err_precario_texto", car="?")
    return v


def de_dict(d: dict, lingua: str | None = None) -> Calendario:
    """O calendário de um dicionário (JSON): `dias` [{semana, data, titulo, conta}], `atividades` [{nome, inicio, fim, local, dias: [índices], destaque,
    periodo}] e as configurações (`titulo`, `subtitulo`, `rodape`, `desenho`, `cores`, `formato`, `orientacao`, `disposicao`, `mostrar_fim`, `mostrar_local`,
    `domingo_primeiro`). Tipos errados dão `ErroRifas`; o resto valida-se em `validar`."""
    if not isinstance(d, dict) or not isinstance(d.get("dias", []), list) or not isinstance(d.get("atividades", []), list):
        raise ErroRifas("err_calendario_dias", max=MAX_DIAS)
    if len(d.get("dias", [])) > MAX_DIAS:
        raise ErroRifas("err_calendario_dias", max=MAX_DIAS)
    if len(d.get("atividades", [])) > MAX_ATIVIDADES:
        raise ErroRifas("err_calendario_atividades", max=MAX_ATIVIDADES)
    dias = []
    for x in d.get("dias", []):
        if not isinstance(x, dict) or isinstance(x.get("semana", 0), bool) or not isinstance(x.get("semana", 0), int):
            raise ErroRifas("err_calendario_dias", max=MAX_DIAS)
        dias.append(Dia(x.get("semana", 0), _texto(x.get("data")).strip(), _texto(x.get("titulo")), bool(x.get("conta", True))))
    atividades = []
    for x in d.get("atividades", []):
        if not isinstance(x, dict) or not isinstance(x.get("dias", []), list):
            raise ErroRifas("err_calendario_atividades", max=MAX_ATIVIDADES)
        atividades.append(Atividade(_texto(x.get("nome")), _texto(x.get("inicio")).strip(), _texto(x.get("fim")).strip(), _texto(x.get("local")),
                                    tuple(x.get("dias", [])), bool(x.get("destaque", False)), _texto(x.get("periodo")).strip()))
    cores = d.get("cores", ["", "", ""])
    if not isinstance(cores, (list, tuple)) or len(cores) != 3:
        raise ErroRifas("err_precario_texto", car="?")
    lg = lingua or _texto(d.get("lingua"), "pt") or "pt"
    return Calendario(tuple(dias), tuple(atividades), _texto(d.get("titulo")), _texto(d.get("subtitulo")), _texto(d.get("rodape")),
                      _texto(d.get("desenho"), "quermesse") or "quermesse", tuple(_texto(x) for x in cores), _texto(d.get("formato"), "A4") or "A4",
                      _texto(d.get("orientacao"), "horizontal") or "horizontal", _texto(d.get("disposicao"), "lista") or "lista",
                      bool(d.get("mostrar_fim", True)), bool(d.get("mostrar_local", True)), bool(d.get("domingo_primeiro", False)), lg)


def exemplo(lingua: str = "pt") -> Calendario:
    """Um calendário de exemplo (a festa de verão de sexta a domingo) para começar: o mesmo na interface do site e na app Windows."""
    dias = (Dia(4), Dia(5), Dia(6))
    atividades = (
        Atividade("Abertura e sardinhada", "19:00", "21:00", "Largo da igreja", (0,)),
        Atividade("Arraial com música", "21:30", "01:00", "Palco", (0, 1), destaque=True),
        Atividade("Torneio de futebol", "10:00", "13:00", "Campo", (1,)),
        Atividade("Jogos tradicionais", "15:00", "18:00", "Largo da igreja", (1, 2)),
        Atividade("Missa", "11:00", "12:00", "Igreja", (2,)),
        Atividade("Sorteio da rifa", "18:30", "", "Palco", (2,), destaque=True),
    )
    return replace(Calendario(dias, atividades, "Festa de Verão", "Associação Imaginária", "", "arraial"), lingua=lingua)
