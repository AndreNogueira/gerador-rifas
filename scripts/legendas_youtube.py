"""Guiões e legendas dos vídeos longos do YouTube (docs/youtube/): gerar, verificar e acertar os tempos.

    uv run python scripts/legendas_youtube.py gerar [pasta ...]        # guiões, textos do YouTube e .srt a partir de fonte/
    uv run python scripts/legendas_youtube.py verificar [pasta ...]    # numeração, sobreposições, linhas, velocidade, mesmo número de legendas
    uv run python scripts/legendas_youtube.py acertar <pasta> --voz-lingua pt --voz gravacao.srt
    uv run python scripts/legendas_youtube.py acertar <pasta> --voz-lingua en --capitulos tempos.txt --fim 10:12

A pasta é o nome ou o número do vídeo (`01`). A fonte de cada vídeo está em `docs/youtube/<vídeo>/fonte/`:
- `pt.txt` e `en.txt`, o guião: `# título do capítulo`, `> o que se vê ou clica no ecrã`, `~ 3` (pausa em segundos) e uma linha por legenda;
- `<lingua>.txt`, as traduções: `001| texto`, com a mesma numeração. O `pt-br` deriva-se do `pt` (core/ptbr.py) e o seu ficheiro só traz correções;
- `youtube.pt.txt` e `youtube.en.txt`: a descrição, com `{capitulos}` no sítio dos capítulos.

Os nomes dos botões escrevem-se `{t:chave}` (ou `{c:chave}`, sem o que está entre parênteses) e saem como na interface de cada língua.
`{n:chave}` é um nome sem aspas (`{n:app_nome}`). Uma barra `¦` no meio do texto obriga a mudar de linha ali (útil em chinês, japonês e coreano).

Enquanto não há gravação os tempos são uma estimativa: as palavras do guião a 150 por minuto, mais as pausas. `acertar` guarda os tempos reais em
`fonte/tempos.<voz>.json` e volta a gerar tudo: os da voz portuguesa em `legendas/`, os da inglesa em `legendas-voz-en/`.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from bisect import bisect_right
from dataclasses import dataclass, field
from difflib import SequenceMatcher
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "src"))

from core import i18n, ptbr  # noqa: E402

PASTA = RAIZ / "docs" / "youtube"
VOZES = ("pt", "en")
PALAVRAS_POR_MINUTO = 150
FOLGA = 0.08                    # silêncio entre duas legendas seguidas (s)
RESTO_NO_ECRA = 1.5             # quanto uma legenda pode ficar no ecrã durante uma pausa (s)
MAX_LINHAS = 2
LARGURA = {"zh": 16, "ja": 18, "ko": 20}            # carateres por linha; as outras línguas: 42
VELOCIDADE = {"zh": 9.0, "ja": 8.5, "ko": 12.0}     # carateres por segundo; as outras línguas: 18
MIN_DURACAO, MAX_DURACAO = 0.8, 8.0
ASPAS = dict.fromkeys(("pt", "pt-br", "es", "it", "ca", "el", "ru", "uk"), "«»") | {
    "de": "„“", "cs": "„“", "pl": "„”", "ro": "„”", "sv": "””", "ja": "「」"}       # as do blog (src/web/blog)
MARCADOR = re.compile(r"\{([tcn]):(\w+)((?:\|\w+=[^|{}]*)*)\}")
PROIBIDO = re.compile(r"onrender\.com|\bsemente|gr[áa]tis para sempre|free forever|\blotaria|\blottery", re.I)
PROIBIDO_BR = re.compile(r"prefeitura|c[âa]mara municipal", re.I)      # no Brasil a licença não se pede aí (issue #303)


class Erro(Exception):
    pass


# ------------------------------------------------------------------ textos
def botao(m: re.Match, lingua: str) -> str:
    """O nome de um botão ou campo, como a interface o mostra nesta língua, entre as aspas dela."""
    params = dict(p.split("=", 1) for p in m[3].split("|") if p)
    if m[2] not in i18n.TEXTOS["pt"]:
        raise Erro(f"a interface não tem a chave {m[2]}")
    nome = i18n.traduzir(m[2], lingua, **params).strip()
    if m[1] == "c":
        nome = re.sub(r"\s*[（(][^)）]*[)）]\s*$", "", nome)
    nome = nome.rstrip("…").rstrip()
    if m[1] == "n":
        return nome
    return f"«\u00a0{nome}\u00a0»" if lingua == "fr" else ASPAS.get(lingua, "“”")[0] + nome + ASPAS.get(lingua, "“”")[1]


def preencher(texto: str, lingua: str) -> str:
    return MARCADOR.sub(lambda m: botao(m, lingua), texto)


def tamanho(texto: str) -> int:
    """Os carateres que se veem: sem os sinais que se juntam à letra anterior (hindi, acentos soltos)."""
    return sum(1 for c in texto if unicodedata.category(c) not in ("Mn", "Me", "Cf"))


def largura(lingua: str) -> int:
    return LARGURA.get(lingua, 42)


_NAO_COMECA = set("、。，．！？：；）」』】》”’…ーぁぃぅぇぉっゃゅょァィゥェォッャュョ々％%,.!?:;)")
_NAO_ACABA = set("（「『【《“‘(")


def _cortes(texto: str, lingua: str) -> list[int]:
    """Os sítios onde a linha pode partir: nos espaços e, em chinês e japonês, entre carateres (nunca no meio de uma palavra latina ou de um número)."""
    if lingua not in ("zh", "ja"):
        return [i for i, c in enumerate(texto) if c == " "]
    saida = []
    for i in range(1, len(texto)):
        a, b = texto[i - 1], texto[i]
        if b in _NAO_COMECA or a in _NAO_ACABA or (a.isascii() and b.isascii() and " " not in (a, b)):
            continue
        saida.append(i)
    return saida


def linhas(texto: str, lingua: str) -> list[str]:
    """O texto em 1 ou 2 linhas equilibradas, de preferência depois de uma vírgula ou de um ponto."""
    if "¦" in texto:
        return [p.strip() for p in texto.split("¦")]
    maximo = largura(lingua)
    if tamanho(texto) <= maximo:
        return [texto]
    melhor = None
    for i in _cortes(texto, lingua):
        a, b = texto[:i].rstrip(), texto[i:].lstrip()
        if not a or not b:
            continue
        ta, tb = tamanho(a), tamanho(b)
        custo = 1000 * (max(0, ta - maximo) + max(0, tb - maximo)) + abs(ta - tb)
        custo -= 12 if a[-1] in ".!?:;。！？：；" else 8 if a[-1] in ",，、" else 0
        abre = [q for q in ("«»", "“”", "„“", "„”", "「」") if a.count(q[0]) > a.count(q[1])]
        custo += 6 if abre else 0                      # antes não partir o nome de um botão
        if melhor is None or custo < melhor[0]:
            melhor = (custo, [a, b])
    return melhor[1] if melhor else [texto]


# ------------------------------------------------------------------ a fonte
@dataclass
class Passo:
    tipo: str                   # «capitulo», «ecra», «pausa» ou «legenda»
    texto: str = ""
    segundos: float = 0.0


@dataclass
class Guiao:
    lingua: str
    passos: list = field(default_factory=list)

    @property
    def legendas(self) -> list[str]:
        return [p.texto for p in self.passos if p.tipo == "legenda"]

    @property
    def capitulos(self) -> list[tuple[str, int]]:
        """(título, índice da primeira legenda) de cada capítulo."""
        saida, n = [], 0
        for p in self.passos:
            if p.tipo == "capitulo":
                saida.append((p.texto, n))
            n += p.tipo == "legenda"
        return saida


def ler_guiao(texto: str, lingua: str) -> Guiao:
    g = Guiao(lingua)
    for linha in texto.splitlines():
        linha = linha.strip()
        if not linha:
            continue
        if linha.startswith("# "):
            g.passos.append(Passo("capitulo", linha[2:].strip()))
        elif linha.startswith("> "):
            g.passos.append(Passo("ecra", linha[2:].strip()))
        elif linha.startswith("~"):
            g.passos.append(Passo("pausa", segundos=float(linha[1:].strip().replace(",", "."))))
        else:
            g.passos.append(Passo("legenda", linha))
    if not g.passos or g.passos[0].tipo != "capitulo":
        raise Erro(f"{lingua}: o guião começa por um capítulo («# …»)")
    return g


def ler_traducao(texto: str) -> dict[int, str]:
    saida = {}
    for linha in texto.splitlines():
        if not linha.strip():
            continue
        m = re.match(r"\s*(\d+)\s*\|\s*(.*\S)\s*$", linha)
        if not m:
            raise Erro(f"linha sem número: {linha[:60]}")
        if int(m[1]) in saida:
            raise Erro(f"número repetido: {m[1]}")
        saida[int(m[1])] = m[2]
    return saida


@dataclass
class Video:
    pasta: Path
    guioes: dict

    @property
    def fonte(self) -> Path:
        return self.pasta / "fonte"

    def texto(self, lingua: str) -> list[str]:
        """As legendas nesta língua, com os marcadores por preencher."""
        pt = self.guioes["pt"].legendas
        if lingua in self.guioes:
            return self.guioes[lingua].legendas
        f = self.fonte / f"{lingua}.txt"
        dadas = ler_traducao(f.read_text(encoding="utf-8")) if f.exists() else {}
        if lingua == "pt-br":
            fora = set(dadas) - set(range(1, len(pt) + 1))
            if fora:
                raise Erro(f"pt-br: correções a legendas que não existem: {sorted(fora)}")
            return [dadas.get(i) or ptbr.derivar(t) for i, t in enumerate(pt, 1)]
        if not dadas:
            raise Erro(f"falta {f.name}")
        if sorted(dadas) != list(range(1, len(pt) + 1)):
            falta = sorted(set(range(1, len(pt) + 1)) - set(dadas))
            raise Erro(f"{lingua}: tem {len(dadas)} legendas em vez de {len(pt)}; faltam {falta[:10]}")
        return [dadas[i] for i in sorted(dadas)]


def abrir(pasta: Path) -> Video:
    return Video(pasta, {lg: ler_guiao((pasta / "fonte" / f"{lg}.txt").read_text(encoding="utf-8"), lg) for lg in VOZES})


def videos(nomes=()) -> list[Path]:
    todas = sorted(p.parent for p in PASTA.glob("*/fonte") if p.is_dir())
    if not nomes:
        return todas
    saida = []
    for n in nomes:
        achadas = [p for p in todas if p.name == Path(n).name or p.name.startswith(f"{n}-")]
        if len(achadas) != 1:
            raise Erro(f"não há um vídeo «{n}» em {PASTA}")
        saida += achadas
    return saida


# ------------------------------------------------------------------ tempos
def palavras(texto: str) -> int:
    """As palavras que se dizem: um número escrito com algarismos vale uma por cada dois algarismos."""
    n = 0
    for p in re.findall(r"[^\W_]+(?:['’-][^\W_]+)*", texto):
        n += max(1, (len(p) + 1) // 2) if p.isdigit() else 1
    return n


def estimar(g: Guiao) -> list[tuple[float, float]]:
    """Os tempos (início, fim) de cada legenda: as palavras a PALAVRAS_POR_MINUTO, repartidas em cada capítulo pelo tamanho do texto, mais as pausas."""
    blocos, atual = [], []
    for p in g.passos:
        if p.tipo == "capitulo" and atual:
            blocos.append(atual)
            atual = []
        atual.append(p)
    blocos.append(atual)
    t, tempos = 0.0, []
    for bloco in blocos:
        ditos = [preencher(p.texto, g.lingua) for p in bloco if p.tipo == "legenda"]
        letras = sum(map(tamanho, ditos)) or 1
        segundos = sum(map(palavras, ditos)) * 60 / PALAVRAS_POR_MINUTO
        i = 0
        for p in bloco:
            if p.tipo == "pausa":
                t += p.segundos
            elif p.tipo == "legenda":
                d = segundos * tamanho(ditos[i]) / letras
                tempos.append((t, t + d))
                t, i = t + d, i + 1
    return tempos


def duracao(g: Guiao) -> float:
    t = estimar(g)[-1][1]
    ultima = max(i for i, p in enumerate(g.passos) if p.tipo == "legenda")
    return t + sum(p.segundos for p in g.passos[ultima:] if p.tipo == "pausa")


def no_ecra(tempos: list) -> list[tuple[float, float]]:
    """Os tempos a pôr no .srt: cada legenda fica um pouco mais no ecrã se houver uma pausa a seguir, e nunca toca na seguinte."""
    saida = []
    for i, (a, b) in enumerate(tempos):
        limite = tempos[i + 1][0] - FOLGA if i + 1 < len(tempos) else b + RESTO_NO_ECRA
        saida.append((a, max(a + 0.1, min(b + RESTO_NO_ECRA, limite))))
    return saida


def ms(t: float) -> int:
    return round(t * 1000)


def marca(t: float) -> str:
    n = ms(t)
    return f"{n // 3600000:02d}:{n // 60000 % 60:02d}:{n // 1000 % 60:02d},{n % 1000:03d}"


def relogio(t: float) -> str:
    return f"{int(t) // 60}:{int(t) % 60:02d}"


def segundos(texto: str) -> float:
    """«9:58», «1:02:03,5» ou «598» em segundos."""
    total = 0.0
    for p in texto.strip().replace(",", ".").split(":"):
        total = total * 60 + float(p)
    return total


def ler_srt(texto: str) -> list[tuple[int, float, float, list[str]]]:
    saida = []
    for bloco in re.split(r"\n\s*\n", texto.replace("\r\n", "\n").lstrip("\ufeff").strip()):
        partes = bloco.split("\n")
        m = re.match(r"\s*([\d:,.]+)\s*-->\s*([\d:,.]+)", partes[1]) if len(partes) > 1 else None
        if not m or not partes[0].strip().isdigit():
            raise Erro(f"bloco de legenda mal formado: {bloco[:60]!r}")
        saida.append((int(partes[0]), segundos(m[1]), segundos(m[2]), partes[2:]))
    return saida


def escrever_srt(textos: list[str], tempos: list, lingua: str) -> str:
    return "\n".join(f"{i}\n{marca(a)} --> {marca(b)}\n" + "\n".join(linhas(t, lingua)) + "\n"
                     for i, (t, (a, b)) in enumerate(zip(textos, no_ecra(tempos), strict=True), 1))


def pelos_capitulos(g: Guiao, inicios: list[float], fim: float) -> list[tuple[float, float]]:
    """Os tempos estimados, esticados ou encolhidos dentro de cada capítulo para caberem nos `inicios` reais e no `fim` da gravação."""
    estimados, caps = estimar(g), g.capitulos
    if len(inicios) != len(caps):
        raise Erro(f"o vídeo tem {len(caps)} capítulos e foram dados {len(inicios)} tempos")
    reais = [*inicios, fim]
    if any(b <= a for a, b in zip(reais, reais[1:])):
        raise Erro("os tempos dos capítulos têm de ser crescentes, e o fim maior do que todos")
    marcos = [estimados[i][0] for _, i in caps] + [max(duracao(g), estimados[-1][1])]
    marcos[0] = 0.0

    def novo(t: float) -> float:
        k = min(max(bisect_right(marcos, t) - 1, 0), len(caps) - 1)
        return reais[k] + (t - marcos[k]) * (reais[k + 1] - reais[k]) / (marcos[k + 1] - marcos[k])
    saida = []
    for k, (_, i) in enumerate(caps):
        ate = caps[k + 1][1] if k + 1 < len(caps) else len(estimados)
        saida += [(novo(a), min(novo(b - 1e-9), reais[k + 1])) for a, b in estimados[i:ate]]
    return saida


def _soltas(texto: str) -> list[str]:
    s = unicodedata.normalize("NFKD", texto.lower())
    return re.findall(r"\w+", "".join(c for c in s if not unicodedata.combining(c)))


def pela_voz(g: Guiao, srt: str) -> list[tuple[float, float]]:
    """Os tempos de cada legenda a partir de um .srt da voz gravada (por exemplo, o de um transcritor): procura as palavras do guião na
    transcrição, com os cortes que ela tiver, e calcula pelo meio das vizinhas as que não encontrar."""
    ouvidas, quando = [], []
    for _, a, b, texto in ler_srt(srt):
        ps = _soltas(" ".join(texto))
        letras, t = sum(map(len, ps)) or 1, a
        for p in ps:
            d = (b - a) * len(p) / letras
            ouvidas.append(p)
            quando.append((t, t + d))
            t += d
    ditas, dono = [], []
    for i, texto in enumerate(g.legendas):
        ps = _soltas(preencher(texto, g.lingua))
        ditas += ps
        dono += [i] * len(ps)
    achadas: dict[int, tuple[float, float]] = {}
    for bloco in SequenceMatcher(None, ditas, ouvidas, autojunk=False).get_matching_blocks():
        for k in range(bloco.size):
            achadas[bloco.a + k] = quando[bloco.b + k]
    if len(achadas) < 0.6 * len(ditas):
        raise Erro(f"a transcrição só tem {len(achadas)} das {len(ditas)} palavras do guião: será a deste vídeo e desta língua?")
    # uma posição por palavra: as que faltam ficam repartidas entre as vizinhas encontradas
    pos = sorted(achadas)
    inicio, fim = [0.0] * len(ditas), [0.0] * len(ditas)
    for k in pos:
        inicio[k], fim[k] = achadas[k]
    antes = (-1, max(0.0, achadas[pos[0]][0] - 0.4 * pos[0]))
    for k in [*pos, len(ditas)]:
        a, ta = antes
        tb = achadas[k][0] if k < len(ditas) else ta + 0.4 * (k - a - 1)
        for j in range(a + 1, k):
            inicio[j] = ta + (tb - ta) * (j - a - 1) / (k - a - 1)
            fim[j] = ta + (tb - ta) * (j - a) / (k - a - 1)
        if k < len(ditas):
            antes = (k, achadas[k][1])
    saida = []
    for i in range(len(g.legendas)):
        minhas = [k for k, d in enumerate(dono) if d == i]
        if not minhas:
            raise Erro(f"a legenda {i + 1} não tem palavras")
        a = max(inicio[minhas[0]], saida[-1][1] if saida else 0.0)
        saida.append((a, max(a + 0.2, fim[minhas[-1]])))
    return saida


def tempos_de(v: Video, voz: str) -> tuple[list, bool]:
    """(tempos das legendas, são reais?) para a voz: os guardados por `acertar`, senão a estimativa."""
    f = v.fonte / f"tempos.{voz}.json"
    if f.exists():
        t = [tuple(x) for x in json.loads(f.read_text(encoding="utf-8"))["legendas"]]
        if len(t) != len(v.guioes[voz].legendas):
            raise Erro(f"{f.name}: o guião mudou desde a gravação; corra «acertar» outra vez")
        return t, True
    return estimar(v.guioes[voz]), False


# ------------------------------------------------------------------ saídas
ROTULOS = {
    "pt": ("Guião", "Duração", "palavras", "estimada", "medida na gravação", "Tempo", "Voz (ler palavra por palavra)", "Ecrã (o que se vê e onde se clica)", "pausa de {} s",
           "Este ficheiro é gerado a partir de `fonte/pt.txt`: mude lá e corra `scripts/legendas_youtube.py gerar`."),
    "en": ("Script", "Length", "words", "estimated", "measured on the recording", "Time", "Voice (read word for word)", "Screen (what is seen and clicked)", "pause {} s",
           "This file is generated from `fonte/en.txt`: edit it there and run `scripts/legendas_youtube.py gerar`."),
}


def inicios_dos_capitulos(g: Guiao, tempos: list) -> list[tuple[float, str]]:
    return [(0.0 if k == 0 else tempos[i][0], preencher(titulo, g.lingua)) for k, (titulo, i) in enumerate(g.capitulos)]


def titulo_do_video(v: Video, lingua: str) -> str:
    return (v.fonte / f"youtube.{lingua}.txt").read_text(encoding="utf-8").splitlines()[0].strip()


def escrever_guiao(v: Video, lingua: str) -> str:
    g, r = v.guioes[lingua], ROTULOS[lingua]
    tempos, reais = tempos_de(v, lingua)
    total = tempos[-1][1] if reais else duracao(g)
    n = sum(palavras(preencher(t, lingua)) for t in g.legendas)
    saida = [f"# {r[0]}: {titulo_do_video(v, lingua)}", "", r[9], "", f"{r[1]}: **{relogio(total)}** ({r[4] if reais else r[3]}), {n} {r[2]}.", ""]
    capitulos, k, i = inicios_dos_capitulos(g, tempos), 0, 0
    ecra, voz, quando = [], [], 0.0

    def fechar():
        nonlocal ecra, voz
        if ecra or voz:
            limpo = [x.replace("|", "\\|") for x in (" ".join(voz), "<br>".join(ecra))]
            saida.append(f"| {relogio(quando)} | {limpo[0]} | {limpo[1]} |")
        ecra, voz = [], []
    for p in g.passos:
        texto = preencher(p.texto, lingua)
        if p.tipo == "capitulo":
            fechar()
            if k:
                saida.append("")
            saida += [f"## {relogio(capitulos[k][0])} {texto}", "", f"| {r[5]} | {r[6]} | {r[7]} |", "|---|---|---|"]
            quando, k = capitulos[k][0], k + 1
        elif p.tipo == "ecra":
            if voz:
                fechar()
                quando = tempos[min(i, len(tempos) - 1)][0]
            ecra.append(texto)
        elif p.tipo == "pausa":
            dito = f"{p.segundos:g}"
            voz.append(f"*({r[8].format(dito.replace('.', ',') if lingua == 'pt' else dito)})*")
        else:
            voz.append(texto.replace("¦", ""))
            i += 1
    fechar()
    return "\n".join(saida) + "\n"


def escrever_youtube(v: Video, lingua: str) -> str:
    tempos, _ = tempos_de(v, lingua)
    capitulos = "\n".join(f"{relogio(t)} {titulo}" for t, titulo in inicios_dos_capitulos(v.guioes[lingua], tempos))
    return preencher((v.fonte / f"youtube.{lingua}.txt").read_text(encoding="utf-8"), lingua).replace("{capitulos}", capitulos).strip() + "\n"


def pasta_das_legendas(voz: str) -> str:
    return "legendas" if voz == "pt" else f"legendas-voz-{voz}"


def saidas(v: Video, linguas=None) -> dict[str, str]:
    """{caminho relativo à pasta do vídeo: conteúdo} de tudo o que se gera."""
    s = {}
    for lg in VOZES:
        s[f"guiao.{lg}.md"] = escrever_guiao(v, lg)
        s[f"youtube.{lg}.txt"] = escrever_youtube(v, lg)
    for voz in VOZES:
        tempos, reais = tempos_de(v, voz)
        if voz == "pt" or reais:
            for lg in linguas or i18n.LINGUAS:
                s[f"{pasta_das_legendas(voz)}/{lg}.srt"] = escrever_srt([preencher(t, lg) for t in v.texto(lg)], tempos, lg)
    return s


def gerar(v: Video, linguas=None) -> int:
    feitos = saidas(v, linguas)
    for nome, conteudo in feitos.items():
        f = v.pasta / nome
        f.parent.mkdir(exist_ok=True)
        f.write_text(conteudo, encoding="utf-8", newline="\n")
    return len(feitos)


# ------------------------------------------------------------------ verificação
def problemas_do_srt(texto: str, lingua: str) -> list[str]:
    """O que está mal num .srt: numeração, tempos sobrepostos, linhas a mais ou compridas e legendas depressa demais."""
    saida, antes = [], 0.0
    try:
        legendas = ler_srt(texto)
    except (Erro, ValueError) as e:
        return [str(e)]
    for esperado, (n, a, b, ls) in enumerate(legendas, 1):
        onde = f"legenda {esperado}"
        if n != esperado:
            saida.append(f"{onde}: está numerada {n}")
        if a < antes - 1e-6:
            saida.append(f"{onde}: começa antes de acabar a anterior")
        antes = b
        ls = [x for x in ls if x.strip()]
        if not ls:
            saida.append(f"{onde}: vazia")
            continue
        if len(ls) > MAX_LINHAS:
            saida.append(f"{onde}: {len(ls)} linhas")
        for x in ls:
            if tamanho(x) > largura(lingua):
                saida.append(f"{onde}: linha com {tamanho(x)} carateres (máximo {largura(lingua)}): {x}")
        d = b - a
        if not MIN_DURACAO <= d <= MAX_DURACAO:
            saida.append(f"{onde}: dura {d:.1f} s")
        if d > 0:
            v, m = sum(map(tamanho, ls)) / d, VELOCIDADE.get(lingua, 18.0)
            if v > m:
                saida.append(f"{onde}: {v:.1f} carateres por segundo (máximo {m:g}), a mais {round(sum(map(tamanho, ls)) - m * d) or 1}: {' / '.join(ls)}")
    return saida


def problemas_da_fonte(v: Video, lingua: str) -> list[str]:
    """Os nomes dos botões têm de ser os mesmos marcadores em todas as línguas, e há palavras que o dono não quer ver."""
    saida = []
    for i, (ref, t) in enumerate(zip(v.guioes["pt"].legendas, v.texto(lingua), strict=True), 1):
        a, b = (sorted(m[2] + m[3] for m in MARCADOR.finditer(x)) for x in (ref, t))
        if a != b:
            saida.append(f"legenda {i}: os botões são {b} em vez de {a}")
        if re.search(r"[{}]", MARCADOR.sub("", t)):
            saida.append(f"legenda {i}: chaveta por fechar ou marcador desconhecido")
        if PROIBIDO.search(t) or (lingua == "pt-br" and PROIBIDO_BR.search(t)):
            saida.append(f"legenda {i}: palavra a evitar: {t}")
    return saida


def problemas_dos_capitulos(texto: str) -> list[str]:
    """As regras do YouTube: o primeiro capítulo em 0:00, pelo menos três, com 10 segundos ou mais; e o tamanho do título e da descrição."""
    saida = []
    ts = [segundos(m[1]) for m in re.finditer(r"^(\d+:\d\d(?::\d\d)?) ", texto, re.M)]
    if len(ts) < 3 or ts[0] != 0:
        saida.append("os capítulos têm de ser pelo menos três e começar em 0:00")
    if any(b - a < 10 for a, b in zip(ts, ts[1:])):
        saida.append("há um capítulo com menos de 10 segundos")
    titulo, _, corpo = texto.partition("\n")
    if len(titulo) > 100:
        saida.append(f"título com {len(titulo)} carateres (máximo 100)")
    if len(corpo.encode()) > 5000:
        saida.append("descrição com mais de 5000 bytes")
    if re.search(r"[<>]", corpo):
        saida.append("o YouTube não aceita < nem > na descrição")
    if PROIBIDO.search(texto.replace("https://gerador-rifas.onrender.com", "")):
        saida.append("palavra a evitar")
    return saida


def verificar(v: Video, linguas=None, atuais: bool = True) -> list[str]:
    """Todos os problemas de um vídeo. `atuais`: os ficheiros gerados têm de corresponder à fonte e à interface de hoje."""
    saida = []
    a, b = (v.guioes[lg] for lg in VOZES)
    if len(a.legendas) != len(b.legendas) or [i for _, i in a.capitulos] != [i for _, i in b.capitulos]:
        return [f"o guião pt tem {len(a.legendas)} legendas e {len(a.capitulos)} capítulos; o en, {len(b.legendas)} e {len(b.capitulos)}, ou começam noutros sítios"]
    for lg in linguas or i18n.LINGUAS:
        try:
            saida += [f"{lg}: {p}" for p in problemas_da_fonte(v, lg)]
        except Erro as e:
            saida.append(str(e))
    for pasta in ("legendas", *(p.name for p in v.pasta.glob("legendas-voz-*"))):
        for lg in linguas or i18n.LINGUAS:
            f = v.pasta / pasta / f"{lg}.srt"
            if not f.exists():
                saida.append(f"falta {pasta}/{f.name}")
                continue
            texto = f.read_text(encoding="utf-8")
            saida += [f"{pasta}/{f.name}: {p}" for p in problemas_do_srt(texto, lg)]
            n = len(re.findall(r"-->", texto))
            if n != len(a.legendas):
                saida.append(f"{pasta}/{f.name}: {n} legendas em vez de {len(a.legendas)}")
    for lg in VOZES:
        f = v.pasta / f"youtube.{lg}.txt"
        saida += [f"{f.name}: {p}" for p in (problemas_dos_capitulos(f.read_text(encoding="utf-8")) if f.exists() else ["falta"])]
    if atuais and not saida:
        for nome, conteudo in saidas(v, linguas).items():
            f = v.pasta / nome
            if not f.exists() or f.read_text(encoding="utf-8") != conteudo:
                saida.append(f"{nome}: não corresponde à fonte ou à interface de hoje; corra «gerar»")
    return saida


# ------------------------------------------------------------------ linha de comandos
def acertar(v: Video, voz: str, srt: Path | None, capitulos: Path | None, fim: str | None) -> None:
    g = v.guioes[voz]
    if srt:
        tempos, origem = pela_voz(g, srt.read_text(encoding="utf-8-sig")), "voz"
    else:
        if not (capitulos and fim):
            raise Erro("dê o .srt da voz (--voz) ou os tempos dos capítulos (--capitulos) e a duração (--fim)")
        inicios = [segundos(x.split()[0]) for x in capitulos.read_text(encoding="utf-8-sig").splitlines() if x.strip()]
        tempos, origem = pelos_capitulos(g, inicios, segundos(fim)), "capitulos"
    dados = {"origem": origem, "legendas": [[round(a, 3), round(b, 3)] for a, b in tempos]}
    (v.fonte / f"tempos.{voz}.json").write_text(json.dumps(dados) + "\n", encoding="utf-8", newline="\n")


def main(argumentos=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="comando", required=True)
    for nome in ("gerar", "verificar"):
        x = s.add_parser(nome)
        x.add_argument("videos", nargs="*")
        x.add_argument("--lingua", action="append", help="só estas línguas (repetir)")
    x = s.add_parser("acertar")
    x.add_argument("video")
    x.add_argument("--voz-lingua", choices=VOZES, required=True, help="a língua da voz gravada")
    x.add_argument("--voz", type=Path, help="o .srt da voz gravada")
    x.add_argument("--capitulos", type=Path, help="um tempo por linha («1:05 Título»), um por capítulo")
    x.add_argument("--fim", help="quando acaba a última frase, com --capitulos («10:12»)")
    a = p.parse_args(argumentos)
    try:
        if a.comando == "acertar":
            v = abrir(videos([a.video])[0])
            acertar(v, a.voz_lingua, a.voz, a.capitulos, a.fim)
            print(f"{v.pasta.name}: tempos da voz {a.voz_lingua} guardados, {gerar(v)} ficheiros gerados")
            maus = verificar(v)
        else:
            maus = []
            for pasta in videos(a.videos):
                v = abrir(pasta)
                if a.comando == "gerar":
                    print(f"{pasta.name}: {gerar(v, a.lingua)} ficheiros gerados")
                maus += [f"{pasta.name}: {m}" for m in verificar(v, a.lingua)]
    except Erro as e:
        print(f"erro: {e}", file=sys.stderr)
        return 2
    print("\n".join(maus) if maus else "tudo certo")
    return 1 if maus else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
