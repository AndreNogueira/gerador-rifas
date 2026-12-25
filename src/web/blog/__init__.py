"""O blog (B9, #198): um artigo por vídeo do canal do YouTube (https://www.youtube.com/@RaffleTicketMaker), no índice `/blog` e um URL plano
por artigo, como os guias. Aqui fica só o que não se traduz (caminho, vídeo, datas, guias relacionados); o texto de cada língua está em
`textos/<lingua>.py`, um ficheiro por língua. Sem ficheiro para uma língua mostra-se o português (e `tests/test_web_blog.py` falha por ela).

No texto dos artigos há três tipos de marcadores, que os tradutores mantêm:
- `{id}` ou `{id:rotulo}`: ligação a uma página do site (o mecanismo de `guias/ligacoes.py`); o rótulo traduz-se, o id não;
- `{t:chave}`: o nome de um botão ou campo, tal como aparece na interface nessa língua (`core.i18n`), já com as aspas dela;
- `{max_numeros}`, `{max_qr}`, `{min}`, `{upload_mb}`, `{n_linguas}`, `{desenhos}`: valores que vêm da configuração do serviço.
"""
from __future__ import annotations

import importlib
import re
from dataclasses import dataclass

from core import galeria, i18n
from core import ptbr as _ptbr

from .. import faq
from ..guias import ligacoes

CAMINHO_INDICE = "/blog"
PUBLICADO = "2026-12-25"        # o dia em que os artigos foram escritos (`datePublished`); `data` é a do vídeo


@dataclass(frozen=True)
class Artigo:
    caminho: str
    video_id: str
    video_titulo: str           # o título do vídeo no YouTube (em inglês), para o `VideoObject`
    data: str                   # publicação do vídeo, «AAAA-MM-DD»
    duracao: str                # ISO 8601
    guias: tuple                # guias relacionados (`guias.CAMINHOS`)


# pela ordem de leitura do índice
ARTIGOS: dict[str, Artigo] = {
    "passos": Artigo("/como-usar-o-gerador-de-rifas", "-XBMkrewmy4", "Free Raffle Ticket Generator: Full Walkthrough in 4 Steps",
                     "2026-12-14", "PT4M22S", ("numerar", "quantos", "associacoes")),
    "editor": Artigo("/desenhar-rifa-sem-programas", "FM4SPktQTTU", "Build a Raffle Ticket From Scratch, No Design Software",
                     "2026-12-23", "PT1M16S", ("numerar", "graficas")),
    "galeria": Artigo("/modelos-de-rifa-sem-canva", "jfEVvZpTKpA", "No Canva? 25 Free Raffle Ticket Designs Built Right In",
                      "2026-12-18", "PT1M22S", ("festas", "quantos")),
    "milhares": Artigo("/numerar-milhares-de-rifas", "ZEf67mUdm6A", "Numbering 5,000 Raffle Tickets Without Touching Canva",
                       "2026-12-15", "PT1M39S", ("graficas", "numerar")),
    "marca": Artigo("/rifas-com-logotipo-e-cores", "llgDQiJT9WQ", "Put Your Club's Colors and Logo on Every Raffle Ticket",
                    "2026-12-21", "PT1M20S", ("clubes", "igrejas")),
    "preco": Artigo("/calcular-o-preco-da-rifa", "lnGFCmfJEbM", "A Free Calculator for Raffle Ticket Pricing and Profit",
                    "2026-12-22", "PT1M17S", ("quantos", "exemplo", "comparacao")),
    "qr": Artigo("/rifas-com-codigo-qr", "YL75NOR4X0I", "A Free Anti-Fraud QR Code for Every Raffle Ticket",
                 "2026-12-16", "PT1M22S", ("numerar", "escolas")),
    "sorteio": Artigo("/sorteio-de-rifa-sem-suspeitas", "UYkPLQ8PDKY", "How to Run a Raffle Draw No One Can Accuse You of Rigging",
                      "2026-12-17", "PT1M27S", ("sorteio", "comparacao")),
    "semconta": Artigo("/gerador-de-rifas-sem-conta", "s2zG2m2-iWQ", "A Raffle Ticket Generator With No Account and Nothing Kept",
                       "2026-12-16", "PT1M15S", ("associacoes", "escolas")),
}
NOMES = tuple(ARTIGOS)
CAMINHOS = {nome: a.caminho for nome, a in ARTIGOS.items()}

# id do marcador -> (caminho sem prefixo de língua, chave do nome): as ferramentas dos guias e as outras páginas de que os artigos falam
DESTINOS = {k: v for k, v in ligacoes.FERRAMENTAS.items() if v[1]} | {
    "api": ligacoes.FERRAMENTAS["api"],
    "criar": ("/criar", "web_lp_cta"),
    "graficas": ("/rifas-para-graficas", "web_comofazer_titulo"),        # sempre com rótulo próprio
    "modelos": ("/modelos-de-rifa", "web_modelos_t"),
    "tutorial": ("/tutorial", "tut_titulo"),
    "faq": ("/perguntas-frequentes", "web_faq"),
    "privacidade": ("/privacidade", "web_privacidade"),
}
VALORES = ("max_numeros", "max_qr", "min", "upload_mb", "n_linguas")
_DA_CONFIGURACAO = re.compile(r"\{(t:\w+|desenhos|" + "|".join(VALORES) + r")\}")


def _carregar() -> dict[str, dict]:
    """{lingua: {nome: {titulo, resumo, seccoes}}} dos ficheiros de `textos/` que existem, mais o pt-br (derivado do pt)."""
    textos = {}
    for lg in i18n.LINGUAS:
        modulo = f"{__name__}.textos.{lg.replace('-', '_')}"
        if lg != "pt-br":
            try:
                textos[lg] = importlib.import_module(modulo).ARTIGOS
            except ModuleNotFoundError as e:
                if e.name != modulo:
                    raise
    br = _ptbr.derivar_tudo(textos["pt"])
    # os rótulos de `{id:rotulo}` ficam protegidos da derivação: derivam-se à parte
    rotulo = lambda m: f"{{{m[1]}:{_ptbr.derivar(m[2])}}}" if m[2] and m[1] != "t" else m[0]  # noqa: E731

    def derivar_rotulos(x):
        if isinstance(x, dict):
            return {k: derivar_rotulos(v) for k, v in x.items()}
        if isinstance(x, list):
            return [derivar_rotulos(v) for v in x]
        return ligacoes.MARCADOR.sub(rotulo, x)

    br = derivar_rotulos(br)
    # no Brasil a licença de uma rifa não se pede à câmara (issue #303): essas secções têm texto próprio
    for (nome, i), seccao in importlib.import_module(f"{__name__}.textos.pt_br").SECCOES.items():
        br[nome]["seccoes"][i] = seccao
    textos["pt-br"] = br
    return textos


TEXTOS = _carregar()


def _texto(nome: str, lingua: str) -> dict:
    return TEXTOS.get(lingua, {}).get(nome) or TEXTOS["pt"][nome]


# as aspas de cada língua, à volta dos nomes de botões e campos («De», «Até» e outros nomes curtos confundiam-se com a frase)
_ASPAS = dict.fromkeys(("pt", "pt-br", "es", "it", "ca", "el", "ru", "uk"), "«»") | {
    "de": "„“", "cs": "„“", "pl": "„”", "ro": "„”", "sv": "””", "ja": "「」"}


def _botao(chave: str, lingua: str) -> str:
    nome = i18n.traduzir(chave, lingua).rstrip("…")
    return f"«\u00a0{nome}\u00a0»" if lingua == "fr" else _ASPAS.get(lingua, "“”")[0] + nome + _ASPAS.get(lingua, "“”")[1]


def _preencher(texto: str, lingua: str) -> str:
    def valor(m: re.Match) -> str:
        if m[1].startswith("t:"):
            return _botao(m[1][2:], lingua)
        if m[1] == "desenhos":
            return str(len(galeria.DESENHOS))
        return str(faq._valores(lingua)[m[1]])
    return _DA_CONFIGURACAO.sub(valor, texto)


def lista(lingua: str = "pt") -> list[dict]:
    """Os artigos na `lingua`, para o índice `/blog`: `{nome, caminho, titulo, resumo}`."""
    lg = lingua if lingua in TEXTOS else "pt"
    return [{"nome": n, "caminho": CAMINHOS[n]} | {k: _preencher(_texto(n, lg)[k], lg) for k in ("titulo", "resumo")} for n in NOMES]


def artigo(nome: str, lingua: str = "pt") -> dict:
    """O artigo `nome` na `lingua`: `{titulo, resumo, seccoes: [{titulo, paragrafos, lista}], video_id, ligacoes: {id: {nome, caminho}}}`."""
    lg = lingua if lingua in TEXTOS else "pt"
    d = _texto(nome, lg)
    p = lambda t: _preencher(t, lg)  # noqa: E731
    seccoes = [{"titulo": p(s["titulo"]), "paragrafos": [p(t) for t in s["paragrafos"]], "lista": [p(t) for t in s.get("lista", ())]}
               for s in d["seccoes"]]
    usados = {m[1] for s in seccoes for t in (*s["paragrafos"], *s["lista"]) for m in ligacoes.MARCADOR.finditer(t)}
    destinos = {i: {"nome": i18n.traduzir(chave, lg).rstrip("…") if chave else "API", "caminho": caminho}
                for i, (caminho, chave) in DESTINOS.items() if i in usados}
    return {"titulo": p(d["titulo"]), "resumo": p(d["resumo"]), "seccoes": seccoes, "video_id": ARTIGOS[nome].video_id, "ligacoes": destinos}
