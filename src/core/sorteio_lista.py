"""Sortear só entre os números de uma lista (#500): ler a lista de bilhetes vendidos, em texto, sem apanhar algarismos que não sejam de rifas.

É a referência de `web/frontend/src/listaSorteio.ts` (a página lê a lista no browser, sem a enviar); os casos de teste são os mesmos, em
`web/frontend/src/listaSorteio.casos.json`. As regras estão em docs/SORTEIO.md:
 - uma **lista** é uma coluna de números, ou uma só linha com números separados por espaços, «,» ou «;» (com intervalos: «13, 100-110»);
 - com mais colunas é uma **tabela**: os números vêm de UMA coluna, a do cabeçalho do nosso CSV ou a que a pessoa escolher, e as linhas que entram
   são as de quem comprou, no nosso CSV, ou as que a pessoa escolher quando há colunas por preencher (os bilhetes por vender também lá estão);
 - um número é a célula inteira, até 9 algarismos, com o prefixo da série se o tiver («A-0001»). Tudo o resto se avisa e fica de fora;
 - o sufixo («0001-A», #503) só se aceita na coluna «Número» do nosso CSV: noutro sítio qualquer «24-Dez» ou «12a» passavam por rifas;
 - o sorteio só conhece inteiros: com mais de uma série não há sorteio, em vez de juntar o A-0001 com o B-0001.
"""
from __future__ import annotations

import hashlib
import re
from collections import Counter
from dataclasses import dataclass

from .sorteio import MAX_NUMEROS, fora_dos_saltos

MAX_MB = 8
MAX_COLUNAS = 30                        # as que se podem escolher numa tabela
MAX_CELULAS_TABELA = 10                 # uma só linha com mais células do que isto é uma lista com algum erro, não um registo
MAX_EXEMPLOS = 5
MAX_TEXTO = 20                          # carateres de cada exemplo
TODAS = -1                              # «todas as colunas»: só se oferece quando todas as células são números
_ESPACOS = " \t\r\n\u00a0\ufeff"
_NUMERO = re.compile(r"('?)([A-Za-z .\-/]{0,6})([0-9]{1,9})")
_COM_SUFIXO = re.compile(r"(.*[0-9])([A-Za-z.\-/][A-Za-z .\-/]{0,5})")
_INTERVALO = re.compile(r"([0-9]{1,9})[ \t]*[-–][ \t]*([0-9]{1,9})")
_FIM_DE_CELULA = {s: re.compile(f"[{s}\r\n]") for s in ("", "\t", ";", ",")}


class ErroLista(ValueError):
    """O ficheiro não se consegue ler: não é texto, é grande demais ou tem aspas por fechar."""


@dataclass(frozen=True)
class Linhas:
    """Uma escolha de linhas da tabela: todas (`id` vazio), as que têm algo na `coluna` («2») ou as que lá têm esse `valor` («4=sim»)."""
    id: str
    coluna: int | None
    valor: str
    n: int


@dataclass(frozen=True)
class Leitura:
    colunas: tuple = ()                 # (título, exemplo) de cada coluna; vazio = uma lista simples
    coluna: int | None = None
    todas: bool = False                 # pode escolher-se `TODAS`
    opcoes: tuple = ()                  # as `Linhas` que se podem escolher
    linhas: str | None = None
    falta: str = ""                     # «coluna» ou «linhas»: a pessoa ainda tem de escolher
    lidos: tuple = ()                   # os números, pela ordem da lista e com os repetidos
    ilegiveis: tuple = ()
    series: tuple = ()                  # os prefixos, se houver mais de um: não se sorteia


@dataclass(frozen=True)
class Aviso:
    n: int
    exemplos: tuple


@dataclass(frozen=True)
class Apurada:
    """O que entra no sorteio (`numeros`: por ordem e sem repetidos) e o que ficou de fora."""
    numeros: tuple
    repetidos: Aviso
    fora: Aviso
    ilegiveis: Aviso


def texto_de_bytes(dados: bytes) -> str:
    """O texto de um ficheiro: UTF-8, UTF-16 (com BOM) ou Windows-1252, como o Excel grava. ErroLista se não for texto ou passar de `MAX_MB`."""
    if len(dados) > MAX_MB * 1_000_000:
        raise ErroLista("grande demais")
    if dados[:2] in (b"\xff\xfe", b"\xfe\xff"):
        texto = dados.decode("utf-16", "replace")
    else:
        try:
            texto = dados.decode("utf-8")
        except UnicodeDecodeError:
            texto = dados.decode("cp1252", "replace")
    if "\0" in texto or texto.startswith("%PDF-"):
        raise ErroLista("nao e texto")
    return texto


def _numero(celula: str) -> tuple[str, int] | None:
    """(prefixo, número) de uma célula, ou None. O apóstrofo é o que `controlo.csv_da_lista` põe antes de um prefixo que começa por «-»: sem ele,
    «-5» é um número negativo. Um prefixo nosso nunca acaba em espaço: «Rua 5» não é uma rifa."""
    m = _NUMERO.fullmatch(celula)
    if not m or m[2].endswith(" ") or (m[2].startswith("-") and not m[1]):
        return None
    return m[2], int(m[3])


def _intervalo(celula: str) -> range | None:
    m = _INTERVALO.fullmatch(celula)
    return range(int(m[1]), int(m[2]) + 1) if m and int(m[1]) <= int(m[2]) else None


def _so_numeros(celula: str) -> bool:
    return bool(re.fullmatch(r"[0-9]{1,9}", celula)) or _intervalo(celula) is not None


def _separador(linhas: list) -> str:
    """O separador que aparece em mais linhas (em caso de empate, por esta ordem); «» se não há nenhum."""
    contagem = [(sum(s in linha for linha in linhas), s) for s in ("\t", ";", ",")]
    n, s = max(contagem, key=lambda c: c[0])
    return s if n else ""


def _celulas(texto: str, sep: str) -> list:
    """As linhas do CSV, cada uma com as suas células. Umas aspas por fechar escondiam linhas inteiras: são um erro."""
    if '"' not in texto:
        return [[c.strip(_ESPACOS) for c in (linha.split(sep) if sep else [linha])] for linha in re.split(r"\r\n|\r|\n", texto)]
    linhas, linha, i, n = [], [], 0, len(texto)
    while True:
        j = i
        while j < n and texto[j] in " \u00a0\ufeff":
            j += 1
        if texto[j:j + 1] == '"':
            celula, i = "", j + 1
            while True:
                f = texto.find('"', i)
                if f < 0:
                    raise ErroLista("aspas por fechar")
                celula += texto[i:f]
                i = f + 1
                if texto[i:i + 1] != '"':
                    break
                celula += '"'
                i += 1
            while i < n and texto[i] in " \u00a0":
                i += 1
            if i < n and texto[i] not in ("\r", "\n", sep):
                raise ErroLista("texto depois das aspas")
        else:
            m = _FIM_DE_CELULA[sep].search(texto, i)
            f = m.start() if m else n
            celula, i = texto[i:f], f
        linha.append(celula.strip(_ESPACOS))
        if i < n and texto[i] == sep:
            i += 1
            continue
        linhas.append(linha)
        linha = []
        if i >= n:
            return linhas
        i += 2 if texto.startswith("\r\n", i) else 1


def _tem_algarismos(celula: str) -> bool:
    return re.search(r"[0-9]", celula) is not None


def _na_coluna(linha: list, i: int) -> str:
    return linha[i] if i < len(linha) else ""


def _numero_com_sufixo(celula: str) -> tuple[str, int] | None:
    """`_numero` de uma célula do nosso CSV, com ou sem sufixo. Um sufixo diferente conta como outra série: duas rifas misturadas não se sorteiam juntas."""
    m = _COM_SUFIXO.fullmatch(celula)
    lido = _numero(m[1]) if m else None
    return (f"{lido[0]}…{m[2]}", lido[1]) if lido else _numero(celula)


def _somar(celulas: list, intervalos: bool, nossa: bool = False) -> dict:
    """Os números das células: `lidos`, `ilegiveis` e `series`. `nossa`: a coluna «Número» do nosso CSV, que pode ter sufixo."""
    lidos: list[int] = []
    ilegiveis, prefixos = [], {}
    for c in celulas:
        varios = _intervalo(c) if intervalos else None
        if varios is not None:
            if len(varios) > MAX_NUMEROS:
                raise ErroLista("numeros a mais")
            prefixos[""] = None
            lidos.extend(varios)
        elif (lido := (_numero_com_sufixo if nossa else _numero)(c)) is not None:
            prefixos[lido[0]] = None
            lidos.append(lido[1])
        else:
            ilegiveis.append(c or "—")
        if len(lidos) > MAX_NUMEROS:
            raise ErroLista("numeros a mais")
    return {"lidos": tuple(lidos), "ilegiveis": tuple(ilegiveis), "series": tuple(p or "—" for p in prefixos) if len(prefixos) > 1 else ()}


def _opcoes_de_linhas(dados: list, colunas: list, coluna: int, nossa: bool) -> tuple[list, bool, list]:
    """(as escolhas de linhas, se alguma coluna tem células por preencher, quantas linhas preenchidas há em cada coluna)."""
    opcoes, em_branco, cheias = [Linhas("", None, "", len(dados))], False, []
    for i, (titulo, _) in enumerate(colunas):
        valores = [v for linha in dados if (v := _na_coluna(linha, i))]
        cheias.append(len(valores))
        if i == coluna:
            continue
        em_branco |= len(valores) < len(dados) and bool(titulo or valores)
        if 0 < len(valores) < len(dados):
            opcoes.append(Linhas(str(i), i, "", len(valores)))
        distintos = Counter(v.lower() for v in valores)
        if 2 <= len(distintos) <= 4 and len(valores) > len(distintos) and not (nossa and i in (2, 3)):       # «sim»/«não»: nunca os nomes da nossa lista
            como_escrito = {v.lower(): v for v in reversed(valores)}
            opcoes += [Linhas(f"{i}={v}", i, como_escrito[v], n) for v, n in distintos.items()]
    return opcoes, em_branco, cheias


def _coluna_de_quem_comprou(dados: list, cheias: list, opcoes: list) -> int | None:
    """Na nossa lista, a coluna que diz quem comprou: nome, senão contacto, senão pago. None na dúvida: ninguém preenchido, uma venda que essa
    coluna deixava de fora (só com o contacto, p. ex.) ou um «pago» com valores diferentes («sim» e «não»)."""
    i = next((i for i in (2, 3, 4) if cheias[i]), None)
    if i is None or any(not _na_coluna(linha, i) and any(_na_coluna(linha, k) for k in (2, 3, 4)) for linha in dados):
        return None
    return None if i == 4 and any(o.valor for o in opcoes if o.coluna == 4) else i


def ler(texto: str, cabecalho: str, coluna: int | None = None, linhas: str | None = None) -> Leitura:
    """Lê a lista. `cabecalho` = `web_csv_cabecalho` na língua em uso («Série;Número;Nome;Contacto;Pago»); `coluna` e `linhas` = o que a pessoa
    escolheu numa tabela (uma escolha que já não existe é como se não houvesse). ErroLista se não se consegue ler."""
    brutas = [x for x in re.split(r"\r\n|\r|\n", texto) if x.strip(_ESPACOS)]
    tabela = [linha for linha in _celulas(texto, _separador(brutas)) if any(linha)]
    if all(len(linha) == 1 for linha in tabela):                                    # sem separador: pode ser «1 2 3»
        partidas = [_INTERVALO.sub(r"\1-\2", linha[0]).split() for linha in tabela]
        if all(_so_numeros(c) for linha in partidas for c in linha):
            tabela = partidas
    if not tabela:
        return Leitura()
    preenchidas = [[c for c in linha if c] for linha in tabela]
    pura = all(_so_numeros(c) for linha in preenchidas for c in linha)
    largura = max(max(i for i, c in enumerate(linha, 1) if c) for linha in tabela)
    if largura == 1 or (len(tabela) == 1 and (pura or largura > MAX_CELULAS_TABELA)):
        celulas = [c for linha in preenchidas for c in linha]
        if len(tabela) > 1 and not _tem_algarismos(celulas[0]):                     # o título da coluna
            del celulas[0]
        return Leitura(**_somar(celulas, intervalos=True))

    titulos = tabela[0] if len(tabela) > 1 and not any(map(_tem_algarismos, tabela[0])) else []
    dados = tabela[1:] if titulos else tabela
    colunas = [(_na_coluna(titulos, i), next((v[:MAX_TEXTO] for linha in dados if (v := _na_coluna(linha, i))), ""))
               for i in range(min(largura, MAX_COLUNAS))]
    esperados = cabecalho.lower().split(";")
    escritos = [titulo.lower() for titulo, _ in colunas]
    nossa = escritos[:len(esperados)] == esperados
    if coluna is not None and not (0 <= coluna < len(colunas) or (coluna == TODAS and pura)):
        coluna = None
    if coluna is None and escritos.count(esperados[1]) == 1:
        coluna = escritos.index(esperados[1])
    base = {"colunas": tuple(colunas), "coluna": coluna, "todas": pura}
    if coluna is None:
        return Leitura(**base, falta="coluna")
    if coluna == TODAS:
        return Leitura(**base, **_somar([c for linha in preenchidas for c in linha], intervalos=True))
    opcoes, em_branco, cheias = _opcoes_de_linhas(dados, colunas, coluna, nossa)
    escolhida = next((o for o in opcoes if o.id == linhas), None)
    if escolhida is None and nossa and coluna == 1:
        i = _coluna_de_quem_comprou(dados, cheias, opcoes)
        escolhida = next((o for o in opcoes if i and o.id == ("" if cheias[i] == len(dados) else str(i))), None)
    elif escolhida is None and not em_branco:
        escolhida = opcoes[0]
    base["opcoes"] = tuple(opcoes)
    if escolhida is None:
        return Leitura(**base, falta="linhas")
    entram = [linha for linha in dados if escolhida.coluna is None or
              (v := _na_coluna(linha, escolhida.coluna)) and (not escolhida.valor or v.lower() == escolhida.valor.lower())]
    return Leitura(**base, linhas=escolhida.id, **_somar([_na_coluna(linha, coluna) for linha in entram], intervalos=False, nossa=nossa and coluna == 1))


def _aviso(n: int, exemplos) -> Aviso:
    return Aviso(n, tuple(str(x)[:MAX_TEXTO] for x in exemplos[:MAX_EXEMPLOS]))


def apurar(leitura: Leitura, de: int, ate: int, excluir: tuple = ()) -> Apurada:
    """Os números da lista que entram no sorteio: de `de` a `ate`, sem os de `excluir`, por ordem e uma só vez. Com mais de uma série não entra nenhum."""
    contagem = Counter(() if leitura.series else leitura.lidos)
    todos = sorted(contagem)
    numeros = fora_dos_saltos([n for n in todos if de <= n <= ate], excluir)
    entram = set(numeros)
    fora = [n for n in todos if n not in entram]
    return Apurada(tuple(numeros), _aviso(contagem.total() - len(todos), [n for n in todos if contagem[n] > 1]), _aviso(len(fora), fora),
                   _aviso(len(leitura.ilegiveis), leitura.ilegiveis))


def canonica(numeros) -> str:
    """O ficheiro «só números»: por ordem, sem repetidos nem zeros à esquerda, um por linha, cada linha acabada em LF."""
    return "".join(f"{n}\n" for n in sorted(set(numeros)))


def impressao(numeros) -> str:
    """A impressão digital da lista: o SHA-256 (hexadecimal) do ficheiro «só números», o mesmo que `sha256sum` dá."""
    return hashlib.sha256(canonica(numeros).encode("ascii")).hexdigest()


def legivel(hexadecimal: str) -> str:
    """A impressão digital em 8 grupos de 8, para se ler e comparar."""
    return " ".join(hexadecimal[i:i + 8] for i in range(0, len(hexadecimal), 8))


# ------------------------------------------------------------------ os textos da janela da app Windows (a página tem os mesmos em `PainelLista.tsx`)
def _nome_da_coluna(leitura: Leitura, i: int) -> str:
    from .i18n import t
    titulo, exemplo = leitura.colunas[i]
    return titulo or t("web_sorteio_lista_coluna_n", n=i + 1, exemplo=exemplo)


def _sem_iguais(pares) -> dict:
    """{texto: valor}; dois textos iguais (duas colunas com o mesmo título) levam um número, para se distinguirem na lista."""
    saida: dict = {}
    for texto, valor in pares:
        k, nome = 1, texto
        while nome in saida:
            k += 1
            nome = f"{texto} [{k}]"
        saida[nome] = valor
    return saida


def nomes_das_colunas(leitura: Leitura) -> dict:
    """{o que se lê: coluna} para a lista de escolha."""
    from .i18n import t
    todas = [(t("web_sorteio_lista_todas_colunas"), TODAS)] if leitura.todas and leitura.colunas else []
    return _sem_iguais([(_nome_da_coluna(leitura, i), i) for i in range(len(leitura.colunas))] + todas)


def nomes_das_linhas(leitura: Leitura) -> dict:
    """{o que se lê: id de `Linhas`}, com quantas linhas cada escolha tem."""
    from .i18n import t

    def nome(o: Linhas) -> str:
        if o.coluna is None:
            return t("web_sorteio_lista_linhas_todas", n=o.n)
        coluna = _nome_da_coluna(leitura, o.coluna)
        return f"{coluna}: {o.valor} ({o.n})" if o.valor else t("web_sorteio_lista_linhas_com", coluna=coluna, n=o.n)
    return _sem_iguais((nome(o), o.id) for o in leitura.opcoes)


def resumo(leitura: Leitura, apurada: Apurada) -> list:
    """As frases por baixo da lista: quantos números entram, a impressão digital e o que ficou de fora."""
    from .i18n import t
    frases = []
    if leitura.series:
        frases.append(t("web_sorteio_lista_series", series=", ".join(leitura.series[:MAX_EXEMPLOS])))
    if apurada.numeros:
        frases.append(t("web_sorteio_lista_entram", n=len(apurada.numeros)))
        frases.append(f"{t('web_sorteio_lista_impressao')} {legivel(impressao(apurada.numeros))}")
    for chave, a in (("repetidos", apurada.repetidos), ("fora", apurada.fora), ("ilegiveis", apurada.ilegiveis)):
        if a.n:
            mais = "…" if a.n > len(a.exemplos) and chave != "repetidos" else ""
            frases.append(t(f"web_sorteio_lista_{chave}", n=a.n, exemplos=", ".join(a.exemplos) + mais, saltar=t("web_saltar")))
    return frases


def apurar_campos(leitura: Leitura, de: str, ate: str, saltar: str) -> Apurada | None:
    """`apurar` com os campos de texto da janela; None se o intervalo ou os saltos não servem (o aviso é o de `sorteio.pedido`)."""
    from . import series
    from .motor import ErroRifas
    try:
        return apurar(leitura, int(de.strip()), int(ate.strip()), series.ler_saltar(saltar))
    except (ValueError, ErroRifas):
        return None


def pedido(leitura: Leitura | None, de: str, ate: str, quantos: str, semente: str, saltar: str = "") -> list:
    """`sorteio.pedido` só com os números da lista; None = ainda não se abriu nenhuma. ErroRifas se a lista não chega: nunca entram todos."""
    from . import sorteio
    from .motor import ErroRifas
    apurada = apurar_campos(leitura or Leitura(), de, ate, saltar)
    if apurada is not None:
        if not apurada.numeros:
            raise ErroRifas("web_sorteio_lista_vazia")
        if quantos.strip().isdecimal() and int(quantos) > len(apurada.numeros):
            raise ErroRifas("web_sorteio_lista_poucos", n=len(apurada.numeros), quantos=int(quantos))
    return sorteio.pedido(de, ate, quantos, semente, saltar, apurada.numeros if apurada else ())
