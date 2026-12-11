"""SEO: o `<head>` e um resumo estatico do conteudo de cada pagina, `robots.txt` e `sitemap.xml`.

A webapp e uma SPA: o HTML que o servidor entrega estaria vazio (`<div id="raiz">`) para quem nao corre JavaScript (redes sociais,
muitos motores de pesquisa, partilhas por mensagem). Por isso o servidor injeta no `index.html` compilado, por rota conhecida:
 - no `<head>` (marcador `<!--seo:cabecalho-->`): titulo, descricao, canonico, robots, Open Graph, Twitter e JSON-LD;
 - no corpo (marcador `<!--seo:corpo-->` dentro de `#raiz`): texto real da pagina (o React substitui-o ao arrancar; o CSS esconde-o
   visualmente: `.seo-estatico`).
Cada lingua tem o seu URL: o portugues sem prefixo (`/`, `/tutorial`) e as outras 17 com ele (`/en`, `/en/tutorial`, ...). O servidor entrega o
HTML na lingua do URL (titulo, descricao, texto, `<html lang>`, canonico, `og:locale`) com `hreflang` para as 18 e `x-default` = portugues; o sitemap
lista todas. Um URL sem prefixo e SEMPRE portugues (nao se redireciona pelo `Accept-Language`: o robo veria so uma lingua); a interface, no
browser, passa para a lingua escolhida e poe o prefixo no URL. Sem URL publico configurado (`PUBLIC_URL`) o canonico sai do pedido.
"""
from __future__ import annotations

import html
import json
import re
from collections.abc import Callable
from dataclasses import dataclass

from core import i18n, tutorial
from fastapi import Request

from . import VERSAO, changelog, config, faq, glossario, guias, textos_legais
from .seo_textos import LOCALE_OG, sobreposto, texto

NOME = "Gerador de Rifas"           # o nome em portugues; em cada lingua vem de `app_nome` (ver `_app`)
IMAGEM = "/og-imagem.png"           # 1200x630, em frontend/public
MARCADOR_CABECALHO = "<!--seo:cabecalho-->"
MARCADOR_CORPO = "<!--seo:corpo-->"
LINGUAS_URL = tuple(lg for lg in i18n.LINGUAS if lg != "pt")      # as que tem prefixo no URL (/en/..); o portugues e o URL sem prefixo


# ------------------------------------------------------------------ URLs por lingua
def caminho_na_lingua(caminho: str, lingua: str) -> str:
    """`/tutorial` -> `/en/tutorial`; a pagina inicial de uma lingua com prefixo e `/en` (sem barra final); o portugues nao leva prefixo."""
    if lingua == "pt":
        return caminho
    return f"/{lingua}" if caminho == "/" else f"/{lingua}{caminho}"


def separar_lingua(caminho: str) -> tuple[str, str]:
    """(lingua, resto) do caminho de um pedido (sem a barra inicial): `en/tutorial` -> ('en', 'tutorial'); sem prefixo -> ('pt', caminho).
    `pt/...` devolve ('pt-prefixado', resto): quem chama redireciona para o URL sem prefixo (um so URL por pagina)."""
    primeiro, _, resto = caminho.partition("/")
    if primeiro in LINGUAS_URL:
        return primeiro, resto
    if primeiro == "pt":
        return "pt-prefixado", resto
    return "pt", caminho


def _app(lingua: str) -> str:
    return i18n.traduzir("app_nome", lingua)


def _l(lingua: str, caminho: str) -> str:
    return html.escape(caminho_na_lingua(caminho, lingua), quote=True)


def _voltar(lingua: str) -> str:
    return f'<p><a href="{_l(lingua, "/")}">{html.escape(texto("voltar", lingua, app=_app(lingua)))}</a></p>'


def _paragrafos(texto_: str) -> str:
    return "".join(f"<p>{html.escape(p).replace(chr(10), '<br>')}</p>" for p in texto_.split("\n\n") if p.strip())


def _nome_pagina(chave: str) -> Callable[[str], str]:
    return lambda lg: i18n.traduzir(chave, lg).rstrip("…")


# A palavra "Tutorial"/"tut_titulo" sozinha da um <title> curto demais (< 30 caracteres em quase todas as linguas: M7.title.length_out_of_band).
# A clausula vem do inicio de `d_tutorial` (ja traduzida em todas as linguas), para o titulo ficar mais descritivo sem inventar texto novo.
# pt-br diferente de pt (nao e so o glossario de `core/ptbr.py` a mudar vocabulario: aqui nao ha nenhuma palavra que ele troque, e o <title>
# ficava identico ao de Portugal em pt/pt-br: M7.title.duplicate_across_urls).
_CLAUSULA_TUTORIAL = {
    "pt": "Passo a passo", "pt-br": "Passo a passo, do zero", "en": "Step by step", "es": "Paso a paso", "fr": "Pas à pas",
    "de": "Schritt für Schritt", "it": "Passo dopo passo", "nl": "Stap voor stap", "pl": "Krok po kroku",
    "sv": "Steg för steg", "cs": "Krok za krokem", "ro": "Pas cu pas", "el": "Βήμα προς βήμα", "ru": "Шаг за шагом",
    "tr": "Adım adım", "zh": "分步指南", "ja": "手順ごとのガイド", "ko": "단계별 안내", "hi": "चरण-दर-चरण",
    "ca": "Pas a pas", "uk": "Крок за кроком", "id": "Langkah demi langkah", "vi": "Từng bước",
}


def _nome_tutorial(lg: str) -> str:
    return f"{_nome_pagina('tut_titulo')(lg)} — {_CLAUSULA_TUTORIAL[lg]}"


def _nome_video(lg: str) -> str:
    # mesma razao do pt-br do tutorial: sem isto o <title> de /video saia igual em pt e pt-br (M7.title.duplicate_across_urls).
    base = _nome_pagina("mi_video")(lg)
    return "Tutorial em vídeo" if lg == "pt-br" else base


def _nome_comofazer(lg: str) -> str:
    base = _nome_pagina("web_comofazer_titulo")(lg)
    # "... grátis" (sufixo) punha o <title> de pt-br fora da banda 30-60 (67 car.: M7.title.length_out_of_band); esta frase, com o
    # "grátis" a meio em vez de acrescentado no fim, fica mais curta e continua diferente da de pt.
    return "Como fazer uma rifa: passo a passo grátis" if lg == "pt-br" else base


# Só quatro línguas tinham o <title> de "/sobre" curto demais (M7.title.length_out_of_band: pt, pt-br, en, de ficavam abaixo de
# 30 caracteres com app incluída); as outras já passavam a banda 30-60 (o nome da app nessa língua já chega). A frase aqui é copiada
# à letra do 4.º parágrafo de `web_sobre_corpo` (o título em negrito "Gratuito e privado"/"Free and private"/...), nunca inventada.
_CLAUSULA_SOBRE: dict[str, str] = {
    "pt": "Gratuito e privado", "pt-br": "Gratuito e privado", "en": "Free and private", "de": "Kostenlos und privat",
    "nl": "Gratis en privé",   # "Info" sozinho era tambem ligacao generica em nl (M10.anchor.generic_text)
}


def _nome_sobre(lg: str) -> str:
    nome = _nome_pagina("mi_sobre")(lg)
    clausula = _CLAUSULA_SOBRE.get(lg)
    return f"{nome} — {clausula}" if clausula else nome


def _corpo_inicio(lg: str) -> str:
    with i18n.com_lingua(lg):
        topicos = tutorial.lista_de_topicos("web")
    passos = "".join(f"<li><strong>{html.escape(topicos[i][1])}.</strong> {html.escape(topicos[i][2].split(chr(10) * 2)[0])}</li>" for i in (1, 3, 4, 5))
    # os guias «como fazer» já não estão no rodapé (vivem num menu do cabeçalho, que só põe as ligações no DOM aberto): são páginas de
    # entrada para os motores de pesquisa, por isso a página inicial liga-as sempre aqui — incluindo o seu próprio índice (`/como-fazer`),
    # que sem isto não tinha nenhuma ligação de entrada a partir da página inicial. Fica num `<section>` do corpo (nunca num `<nav>`): são
    # ligações contextuais ao conteúdo, não navegação do sítio, e um rastreador só as conta como «in-body» fora de `<nav>`/`<header>`/`<footer>`.
    indice_html = f'<li><a href="{_l(lg, guias.INDICE)}">{html.escape(_nome_pagina("web_comofazer_titulo")(lg))}</a></li>'
    guias_html = indice_html + "".join(f'<li><a href="{_l(lg, caminho)}">{html.escape(guias.guia(nome, lg)["titulo"])}</a></li>' for nome, caminho in guias.CAMINHOS.items())
    guias_html += f'<li><a href="{_l(lg, "/glossario-de-rifas")}">{html.escape(glossario.dados(lg)["titulo"])}</a></li>'
    # ligacoes reais (`<a href>`) para a pagina inicial de cada uma das outras 22 linguas: o seletor do React e um `<select>` so
    # com `onChange` (sem `href` por opcao), por isso nenhum rastreador que nao executa JS chega as linguas a partir dele, e
    # ficavam sem nenhuma ligacao de entrada (M10.orphan.no_incoming_links). So na pagina inicial, que e sempre a semente do rastreio.
    linguas_html = "".join(
        f'<li><a href="{_l(outra, "/")}">{html.escape(nome)}</a></li>' for outra, nome in i18n.LINGUAS.items() if outra != lg
    )
    return (
        f"<h1>{html.escape(_app(lg))}</h1><p>{html.escape(texto('intro', lg))}</p>"
        f"<h2>{html.escape(texto('como', lg))}</h2><ol>{passos}</ol>"
        f"<p>{html.escape(texto('ficheiros', lg, min=config.validade_min()))}</p>"
        f'<nav><a href="{_l(lg, "/tutorial")}">{html.escape(_nome_pagina("tut_titulo")(lg))}</a> '
        f'<a href="{_l(lg, "/video")}">{html.escape(_nome_pagina("mi_video")(lg))}</a> '
        # texto da ligação a "/sobre": o nome sozinho ("Info…") era ligação genérica em de/nl (M10.anchor.generic_text); `_nome_sobre`
        # (o mesmo texto mais longo do <title>) resolve-o sem inventar texto novo.
        f'<a href="{_l(lg, "/sobre")}">{html.escape(_nome_sobre(lg))}</a></nav>'
        f'<section><h2>{html.escape(_nome_pagina("web_comofazer_titulo")(lg))}</h2><ul>{guias_html}</ul></section>'
        f'<nav aria-label="{_e(i18n.traduzir("m_idioma", lg))}"><ul>{linguas_html}</ul></nav>'
    )


def _corpo_tutorial(lg: str) -> str:
    with i18n.com_lingua(lg):
        topicos = tutorial.lista_de_topicos("web")
    secoes = "".join(f"<section><h2>{html.escape(titulo)}</h2>{_paragrafos(txt)}</section>" for _, titulo, txt, _ in topicos)
    # ligacoes em corpo (fora do <nav>) para /video e /como-fazer: com a de `_voltar` chegam as 3 que o audit exige para nao
    # contar «poucas ligacoes de conteudo» (M10.contextual.too_few_inbody_links, MIN_CONTEXTUAL_LINKS=3 no checker).
    video_html = f'<p><a href="{_l(lg, "/video")}">{html.escape(_nome_pagina("mi_video")(lg))}</a></p>'
    comofazer_html = f'<p><a href="{_l(lg, guias.INDICE)}">{html.escape(_nome_pagina("web_comofazer_titulo")(lg))}</a></p>'
    return (
        f"<h1>{html.escape(_nome_pagina('tut_titulo')(lg))}</h1><p>{html.escape(texto('d_tutorial', lg))}</p>{secoes}"
        f"{video_html}{comofazer_html}{_voltar(lg)}"
    )


def _corpo_video(lg: str) -> str:
    video = "tutorial_pt.mp4" if lg == "pt" else "tutorial_en.mp4"
    tutorial_html = f'<p><a href="{_l(lg, "/tutorial")}">{html.escape(_nome_pagina("tut_titulo")(lg))}</a></p>'
    return (
        f"<h1>{html.escape(_nome_pagina('mi_video')(lg))}</h1><p>{html.escape(texto('d_video', lg))}</p>"
        f'<p><a href="/videos/{video}">{html.escape(_nome_pagina("mi_video")(lg))} (MP4)</a></p>{tutorial_html}{_voltar(lg)}'
    )


def _corpo_sobre(lg: str) -> str:
    # a 1.ª linha do texto da app («Nome» e «Versão x.y.z») e o texto comprido do site, com o título de cada parágrafo a negrito
    subtitulo = i18n.traduzir("sobre_texto", lg, app=_app(lg), versao=VERSAO).split("\n\n")[0].replace("\n", " · ")
    paragrafos = i18n.traduzir("web_sobre_corpo", lg, app=_app(lg)).split("\n\n")
    nome = config.responsavel()
    # «quem o faz» logo a seguir ao subtítulo (não ao fundo, onde o resumo de texto de um rastreador o pode nunca alcançar:
    # M16.transparency.contact_not_visible) e só com RESPONSAVEL configurado (o mesmo nome dos Termos/Privacidade/Contacto)
    if nome:
        paragrafos.insert(0, i18n.traduzir("web_sobre_quem", lg, app=_app(lg), nome=nome))
    corpo = "".join(
        "<p>" + re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", html.escape(p, quote=False)) + "</p>"
        for p in paragrafos
        if p.strip()
    )
    # a ligação ao endereço de contacto real fica só na página «/contacto» (nunca aqui: nunca se mostra o e-mail fora dessa página);
    # com CONTACTO_EMAIL configurado, esta ligação torna o contacto visível ao leitor (não só no JSON-LD do fundador/Organization).
    contacto_html = f'<p><a href="{_l(lg, "/contacto")}">{html.escape(textos_legais.pagina("contacto", lg)["titulo"])}</a></p>' if config.contacto_email() else ""
    # 2 ligações de corpo (fora do <nav>): com a de `_voltar` chegam as 3 que o audit exige (M10.contextual.too_few_inbody_links)
    tutorial_html = f'<p><a href="{_l(lg, "/tutorial")}">{html.escape(_nome_pagina("tut_titulo")(lg))}</a></p>'
    comofazer_html = f'<p><a href="{_l(lg, guias.INDICE)}">{html.escape(_nome_pagina("web_comofazer_titulo")(lg))}</a></p>'
    return (f"<h1>{html.escape(_nome_pagina('mi_sobre')(lg))}</h1><p>{html.escape(subtitulo)}</p>{corpo}{contacto_html}"
            f"{tutorial_html}{comofazer_html}{_voltar(lg)}")


_NUM_30000_RE = re.compile(r"30[\s,. ]?000")


def _frase_limite(lg: str) -> str:
    """A frase já existente (nunca inventada) sobre o limite de 30 000 números, extraída de `web_sobre_corpo` (a mesma frase que o
    utilizador já vê em «/sobre»): reaproveitada nos guias por público mais indicados e no índice «como fazer», para lhes dar uma
    frase com números reais (M12.density.low_numeric_passages). Sem número nessa frase na língua: devolve "" (nunca se inventa)."""
    corpo = i18n.traduzir("web_sobre_corpo", lg, app=_app(lg))
    for frase in re.split(r"(?<=[.!?。])\s+", corpo):
        if _NUM_30000_RE.search(frase):
            return frase.strip().strip("*").strip()
    return ""


def _texto_funcionalidade(id_: str, lg: str) -> str:
    """O corpo do tópico do tutorial desta funcionalidade, já traduzido nas 22 línguas (com o «{onde}» preenchido): reaproveitado nas
    páginas das ferramentas (`/sorteio`, `/editor`, `/precario`) para lhes dar texto real sem traduzir nada de novo — é a mesma frase
    que `Tutorial.tsx` mostra, nunca um texto que o utilizador não veja (`seo-estatico` é para texto real da página, não para encher)."""
    f = next(x for x in tutorial.FUNCIONALIDADES if x.id == id_)
    with i18n.com_lingua(lg):
        return tutorial.topico_da_funcionalidade(f, "web")[2]


def _corpo_sorteio(lg: str) -> str:
    guia = guias.CAMINHOS["sorteio"]
    return (f"<h1>{html.escape(_nome_pagina('web_sorteio')(lg))}</h1><p>{html.escape(texto('d_sorteio', lg))}</p>"
            f"<p>{html.escape(_texto_funcionalidade('sorteio', lg))}</p>"
            f"<p><a href=\"{_l(lg, guia)}\">{html.escape(guias.guia('sorteio', lg)['titulo'])}</a></p>{_voltar(lg)}")


def _corpo_opiniao(chave: str) -> Callable[[str], str]:
    """As paginas de comentarios e de problemas: so o titulo (o conteudo e dos visitantes e do formulario; nao se indexam)."""
    def corpo(lg: str) -> str:
        return f"<h1>{html.escape(_nome_pagina(chave)(lg))}</h1>{_voltar(lg)}"
    return corpo


def _corpo_precario(lg: str) -> str:
    """A ferramenta `/precario`: o titulo, a introducao, a descricao, o texto do tutorial e a ligacao ao guia (o resto desenha-o o React)."""
    guia = guias.CAMINHOS["precario"]
    return (f"<h1>{html.escape(i18n.traduzir('web_precario_titulo', lg))}</h1><p>{html.escape(i18n.traduzir('web_precario_intro', lg))}</p>"
            f"<p>{html.escape(texto('d_precario', lg))}</p><p>{html.escape(_texto_funcionalidade('precario', lg))}</p>"
            f"<p><a href=\"{_l(lg, guia)}\">{html.escape(guias.guia('precario', lg)['titulo'])}</a></p>{_voltar(lg)}")


def _corpo_editor(lg: str) -> str:
    return (f"<h1>{html.escape(_nome_pagina('web_editor')(lg))}</h1><p>{html.escape(texto('d_editor', lg))}</p>"
            f"<p>{html.escape(_texto_funcionalidade('editor', lg))}</p>{_voltar(lg)}")


def _corpo_calculadora(lg: str) -> str:
    """A calculadora de rentabilidade (`/calculadora-de-rifa`): aritmetica pura no browser, sem sessao nem template."""
    return (f"<h1>{html.escape(_nome_pagina('web_calculadora')(lg))}</h1><p>{html.escape(texto('d_calculadora', lg))}</p>"
            f"<p>{html.escape(_texto_funcionalidade('calculadora', lg))}</p>{_voltar(lg)}")


def _lista_de_guias(lg: str, menos: str = "") -> str:
    """`<ul>` com uma ligacao (e o resumo) para cada guia, menos `menos`: o indice e o fim de cada guia usam-na (ligacoes internas entre guias)."""
    itens = "".join(f'<li><a href="{_l(lg, g["caminho"])}">{html.escape(g["titulo"])}</a>: {html.escape(g["resumo"])}</li>' for g in guias.lista(lg) if g["nome"] != menos)
    return f"<ul>{itens}</ul>"


# o guia de um TEMA liga à sua própria ferramenta (não ao gerador): `sorteio` -> `/sorteio`, `precario` -> `/precario`
# (o mesmo mapa de `Guia.tsx`); os outros guias (por público) continuam a ligar ao gerador (`/`), que é a ferramenta deles.
_FERRAMENTA_DO_GUIA: dict[str, tuple[str, str]] = {
    "sorteio": ("/sorteio", "web_sorteio"),
    "precario": ("/precario", "web_precario_titulo"),
}


def _ligacao_ferramenta(nome: str, lg: str) -> str:
    caminho, chave = _FERRAMENTA_DO_GUIA.get(nome, ("/", "app_nome"))
    return f'<p><a href="{_l(lg, caminho)}">{html.escape(i18n.traduzir(chave, lg))}</a></p>'


# guias com texto suficiente (M11.summary.missing_tldr) para valer um resumo logo a seguir ao título: derivado dos próprios passos
# (nunca texto novo) — por agora só "/rifas-para-escolas" (o único flagged pelo audit).
_COM_RESUMO = ("escolas",)
# guias por público onde a frase do limite de 30 000 (`_frase_limite`) é genuinamente relevante (M12.density.low_numeric_passages).
_COM_FRASE_LIMITE = ("escolas", "associacoes")


def _corpo_guia(nome: str) -> Callable[[str], str]:
    def corpo(lg: str) -> str:
        g = guias.guia(nome, lg)
        resumo_html = f"<p>{html.escape(' · '.join(p['titulo'] for p in g['passos']))}</p>" if nome in _COM_RESUMO else ""
        meta = []
        responsavel = config.responsavel()
        if responsavel:                                 # byline visível (M16.author.no_visible_byline), mesmo nome do JSON-LD do Article
            meta.append(f'<a href="{_l(lg, "/sobre")}">{html.escape(i18n.traduzir("web_guia_por", lg, nome=responsavel))}</a>')
        if g["data_modificacao"]:                        # data visível (M13.dates.no_visible_counterpart), a mesma do `dateModified`
            meta.append(f'<time datetime="{g["data_modificacao"]}">{html.escape(i18n.traduzir("web_guia_atualizado", lg, data=g["data_modificacao"]))}</time>')
        meta_html = f"<p class=\"suave\">{' · '.join(meta)}</p>" if meta else ""
        passos = "".join(f"<li><strong>{html.escape(p['titulo'])}.</strong> {html.escape(p['texto'])}</li>" for p in g["passos"])
        dicas = "".join(f"<li>{html.escape(d)}</li>" for d in g["dicas"])
        frase_limite = f"<p>{html.escape(_frase_limite(lg))}</p>" if nome in _COM_FRASE_LIMITE and _frase_limite(lg) else ""
        outros = (f'<h2>{html.escape(i18n.traduzir("web_guias_outros", lg))}</h2>{_lista_de_guias(lg, nome)}'
                  f'<p><a href="{_l(lg, guias.INDICE)}">{html.escape(i18n.traduzir("web_guia_todos", lg))}</a></p>')
        return (f"<h1>{html.escape(g['titulo'])}</h1>{meta_html}{resumo_html}<p>{html.escape(g['intro'])}</p><ol>{passos}</ol><ul>{dicas}</ul>"
                f"<p>{html.escape(g['fim'])}</p>{frase_limite}{_ligacao_ferramenta(nome, lg)}{outros}{_voltar(lg)}")
    return corpo


def _corpo_comofazer(lg: str) -> str:
    frase_limite = f"<p>{html.escape(_frase_limite(lg))}</p>" if _frase_limite(lg) else ""
    return (f"<h1>{html.escape(i18n.traduzir('web_comofazer_titulo', lg))}</h1><p>{html.escape(i18n.traduzir('web_comofazer_intro', lg))}</p>"
            f"{_lista_de_guias(lg)}{frase_limite}"
            f'<p><a href="{_l(lg, "/glossario-de-rifas")}">{html.escape(glossario.dados(lg)["titulo"])}</a></p>{_voltar(lg)}')


def _corpo_glossario(lg: str) -> str:
    g = glossario.dados(lg)
    itens = "".join(f"<dt>{html.escape(t['termo'])}</dt><dd>{html.escape(t['definicao'])}</dd>" for t in g["termos"])
    return (f"<h1>{html.escape(g['titulo'])}</h1><p>{html.escape(g['intro'])}</p><dl>{itens}</dl>"
            f'<p><a href="{_l(lg, guias.INDICE)}">{html.escape(i18n.traduzir("web_comofazer_titulo", lg))}</a></p>{_voltar(lg)}')


def _corpo_changelog(lg: str) -> str:
    blocos = []
    for e in list(changelog.entradas(lg))[:6]:
        itens = "".join(f"<h3>{html.escape(s.titulo)}</h3><ul>{''.join(f'<li>{html.escape(i)}</li>' for i in s.itens)}</ul>" for s in e.seccoes)
        blocos.append(f"<section><h2>{html.escape(e.versao)} ({html.escape(e.data)})</h2>{itens}</section>")
    return f"<h1>Changelog</h1><p>{html.escape(texto('d_changelog', lg))}</p>{''.join(blocos)}{_voltar(lg)}"


def _corpo_faq(lg: str) -> str:
    """`/perguntas-frequentes`: titulo, intro curta e cada pergunta/resposta (um `<h2>` por pergunta, para so haver um `<h1>` na pagina,
    como as outras). O mesmo texto formatado (`faq.perguntas`) alimenta o JSON-LD `FAQPage` em `cabecalho()`, para nunca haver
    divergencia entre o que se ve e o que se declara aos motores de busca."""
    perguntas = faq.perguntas(lg)
    secoes = "".join(f"<h2>{html.escape(p['pergunta'])}</h2><p>{html.escape(p['resposta'])}</p>" for p in perguntas)
    return f"<h1>{html.escape(i18n.traduzir('web_faq', lg))}</h1><p>{html.escape(texto('d_faq', lg))}</p>{secoes}{_voltar(lg)}"


def _corpo_texto(nome: str) -> Callable[[str], str]:
    def corpo(lg: str) -> str:
        d = textos_legais.pagina(nome, lg)
        aviso = f"<p><em>{html.escape(d['aviso'])}</em></p>" if d["aviso"] else ""
        secoes = "".join(f"<section><h2>{html.escape(s['titulo'])}</h2>{''.join(f'<p>{html.escape(p)}</p>' for p in s['paragrafos'])}</section>"
                         for s in d["seccoes"])
        return f'<h1>{html.escape(d["titulo"])}</h1>{aviso}{secoes}{_voltar(lg)}'
    return corpo


def _faq_page(base: str, lg: str) -> dict:
    """`FAQPage` (schema.org) de `/perguntas-frequentes`: um `Question`/`acceptedAnswer` por pergunta, construido a partir do MESMO
    texto formatado que `_corpo_faq` mostra (nunca um resumo à parte, para o marcado nunca dizer coisa diferente da pagina).

    NOTA honesta (como o `Article` dos guias explica porque nao usam `HowTo`): a Google deixou, em agosto de 2023, de mostrar o
    resultado rico de FAQ a sites que nao sejam de governos ou de saude reconhecida — a maioria dos sites ja nao ganha o "rich
    result" por isto. Continua-se a publicar porque e dados estruturados corretos e porque outros motores/assistentes (e o
    proprio Google, para responder a perguntas sem rich result) ainda os podem ler; nunca se promete visibilidade extra por isto."""
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntityOfPage": f"{base}{caminho_na_lingua('/perguntas-frequentes', lg)}",
        "mainEntity": [
            {
                "@type": "Question",
                "name": p["pergunta"],
                "acceptedAnswer": {"@type": "Answer", "text": p["resposta"]},
            }
            for p in faq.perguntas(lg)
        ],
    }


@dataclass(frozen=True)
class Pagina:
    caminho: str
    descricao_chave: str                       # a chave de `seo_textos` (d_<...>)
    corpo: Callable[[str], str]                # (lingua) -> HTML
    nome: Callable[[str], str] | None = None   # o nome da pagina na lingua, para o titulo «<nome> | <app>» (None: usa `t_inicio`)
    indexavel: bool = True
    no_mapa: bool = True
    titulo_fixo: str = ""                      # paginas sem texto proprio (painel, 404): titulo e descricao fixos
    descricao_fixa: str = ""

    def titulo(self, lg: str = "pt") -> str:                 # ate ~65 caracteres
        editado = sobreposto(f"titulo:{self.caminho}", lg)   # o titulo desta pagina editado no painel (base de dados)
        return editado if editado and not self.titulo_fixo else self.titulo_padrao(lg)

    def titulo_padrao(self, lg: str = "pt") -> str:          # o do codigo, sem o editado no painel
        if self.titulo_fixo:
            return self.titulo_fixo
        if self.nome is None:
            return texto("t_inicio", lg, app=_app(lg))
        return f"{self.nome(lg)} | {_app(lg)}"

    def descricao(self, lg: str = "pt") -> str:              # ate ~160 caracteres
        return self.descricao_fixa or texto(self.descricao_chave, lg)


ROTAS: dict[str, Pagina] = {p.caminho: p for p in (
    Pagina("/", "d_inicio", _corpo_inicio),
    Pagina("/tutorial", "d_tutorial", _corpo_tutorial, _nome_tutorial),
    Pagina("/video", "d_video", _corpo_video, _nome_video),
    Pagina("/sobre", "d_sobre", _corpo_sobre, _nome_sobre),
    Pagina("/sorteio", "d_sorteio", _corpo_sorteio, _nome_pagina("web_sorteio")),
    Pagina("/editor", "d_editor", _corpo_editor, _nome_pagina("web_editor")),
    Pagina("/calculadora-de-rifa", "d_calculadora", _corpo_calculadora, _nome_pagina("web_calculadora")),
    Pagina(guias.INDICE, "d_comofazer", _corpo_comofazer, _nome_comofazer),
    Pagina(guias.CAMINHOS["escolas"], "d_guia_escolas", _corpo_guia("escolas"), lambda lg: guias.guia("escolas", lg)["titulo"]),
    Pagina(guias.CAMINHOS["associacoes"], "d_guia_associacoes", _corpo_guia("associacoes"), lambda lg: guias.guia("associacoes", lg)["titulo"]),
    Pagina(guias.CAMINHOS["clubes"], "d_guia_clubes", _corpo_guia("clubes"), lambda lg: guias.guia("clubes", lg)["titulo"]),
    Pagina(guias.CAMINHOS["bombeiros"], "d_guia_bombeiros", _corpo_guia("bombeiros"), lambda lg: guias.guia("bombeiros", lg)["titulo"]),
    Pagina(guias.CAMINHOS["festas"], "d_guia_festas", _corpo_guia("festas"), lambda lg: guias.guia("festas", lg)["titulo"]),
    Pagina(guias.CAMINHOS["igrejas"], "d_guia_igrejas", _corpo_guia("igrejas"), lambda lg: guias.guia("igrejas", lg)["titulo"]),
    Pagina("/precario", "d_precario", _corpo_precario, _nome_pagina("web_precario_titulo")),
    Pagina(guias.CAMINHOS["precario"], "d_guia_precario", _corpo_guia("precario"), lambda lg: guias.guia("precario", lg)["titulo"]),
    Pagina(guias.CAMINHOS["numerar"], "d_guia_numerar", _corpo_guia("numerar"), lambda lg: guias.guia("numerar", lg)["titulo"]),
    Pagina(guias.CAMINHOS["sorteio"], "d_guia_sorteio", _corpo_guia("sorteio"), lambda lg: guias.guia("sorteio", lg)["titulo"]),
    Pagina(guias.CAMINHOS["quantos"], "d_guia_quantos", _corpo_guia("quantos"), lambda lg: guias.guia("quantos", lg)["titulo"]),
    Pagina("/glossario-de-rifas", "d_glossario", _corpo_glossario, lambda lg: glossario.dados(lg)["titulo"]),
    Pagina("/perguntas-frequentes", "d_faq", _corpo_faq, _nome_pagina("web_faq")),
    Pagina("/termos", "d_termos", _corpo_texto("termos"), lambda lg: textos_legais.pagina("termos", lg)["titulo"]),
    Pagina("/privacidade", "d_privacidade", _corpo_texto("privacidade"), lambda lg: textos_legais.pagina("privacidade", lg)["titulo"]),
    Pagina("/contacto", "d_contacto", _corpo_texto("contacto"), lambda lg: textos_legais.pagina("contacto", lg)["titulo"]),
    Pagina("/changelog", "d_changelog", _corpo_changelog, lambda lg: "Changelog"),
)}


def url_publica(request: Request) -> str:
    """O URL publico do site, sem barra final. `PUBLIC_URL` (ou o `RENDER_EXTERNAL_URL` do Render) manda; sem eles usa o do pedido
    (so serve em desenvolvimento: o cabecalho `Host` e do cliente e nao se deve confiar nele para um canonico em producao)."""
    configurado = config.url_publica()
    return configurado or str(request.base_url).rstrip("/")


def _e(texto: str) -> str:
    return html.escape(texto, quote=True)


def _json_ld(dados: dict) -> str:
    # `</` dentro de um <script> fecharia-o: escapa-se
    return json.dumps(dados, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


# o repositorio PUBLICO da app Windows (so o .exe nas releases, sem codigo-fonte: ver CLAUDE.md e Changelog.tsx, que já o liga como
# descarga) e o canal do YouTube (os videos do tutorial): as unicas presencas publicas do projeto fora deste site, por isso os
# unicos candidatos honestos a `sameAs` da Organization (nunca um perfil pessoal ou de rede social que ninguem pediu para aqui ligar)
SAME_AS = ("https://github.com/AndreNogueira/gerador-rifas-windows", "https://www.youtube.com/@RaffleTicketMaker")

# perfis pessoais do fundador (André Nogueira), para o `sameAs` do `Person` em `_organizacao`
SAME_AS_FUNDADOR = ("https://github.com/AndreNogueira/", "https://www.linkedin.com/in/andr%C3%A9-nogueira-b4b91a9a/")


def _fundador(base: str) -> dict:
    """O `Person` do fundador, com `@id` fixo: usado como `founder` da `Organization` e reaproveitado (nunca duplicado) como `author`
    dos `Article` dos guias, para o Google ligar as duas referências à mesma entidade em vez de duas `Person` soltas sem `sameAs`
    (M6.person.no_wikidata_link, M16.author.schema_missing_sameas). `jobTitle` fica em inglês (como `applicationCategory` ou
    `browserRequirements` noutros nós deste ficheiro): vocabulário do schema, não texto visível ao utilizador, por isso não precisa de
    tradução nas 22 línguas."""
    return {"@type": "Person", "@id": f"{base}/#fundador", "name": config.responsavel(), "jobTitle": "Founder", "sameAs": list(SAME_AS_FUNDADOR)}


def _organizacao(base: str) -> dict:
    """`Organization`: quem publica o site (o Google usa-a para o painel de conhecimento e para ligar o logótipo à marca). `@id` fixo para os
    `Article` dos guias (`_artigo`) a poderem referenciar na mesma `@graph`. `founder`/`contactPoint` só com as variáveis configuradas
    (o mesmo nome e e-mail dos Termos/Privacidade/Contacto: `config.responsavel`/`config.contacto_email`); nunca se inventa nada."""
    org: dict = {"@type": "Organization", "@id": f"{base}/#organizacao", "name": NOME, "url": f"{base}/", "logo": f"{base}/icone-512.png",
                 "sameAs": list(SAME_AS)}
    if config.responsavel():
        org["founder"] = _fundador(base)
    email = config.contacto_email()
    if email:
        org["contactPoint"] = {"@type": "ContactPoint", "email": email, "contactType": "customer support"}
    return org


def _website(base: str, lg: str) -> dict:
    """`WebSite` minimo (nome + url), ligado a `Organization` pelo `@id` (`publisher`). Sem `potentialAction`/`SearchAction`:
    o site nao tem pesquisa interna e a Google retirou a caixa de pesquisa dos resultados em novembro de 2024."""
    return {"@type": "WebSite", "@id": f"{base}/#website", "name": _app(lg), "url": f"{base}{caminho_na_lingua('/', lg)}",
            "publisher": {"@id": f"{base}/#organizacao"}}


def _dados_estruturados(base: str, lg: str) -> dict:
    """So na pagina inicial: `WebApplication` (a app), `Organization` (quem a publica) e `WebSite`, num so `@graph`, ligados entre
    si pelo `@id` (`publisher`/`isPartOf`) em vez de entidades soltas. Sem `aggregateRating`/`review` (nao ha sistema de
    avaliacoes a serio: inventa-los violaria a politica da Google sobre avaliacoes falsas)."""
    url_inicio = f"{base}{caminho_na_lingua('/', lg)}"
    return {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebApplication",
                "name": _app(lg),
                "url": url_inicio,
                "mainEntityOfPage": url_inicio,
                "description": ROTAS["/"].descricao(lg),
                "applicationCategory": "UtilitiesApplication",
                "operatingSystem": "Any (browser)",
                "browserRequirements": "Requires JavaScript",
                "inLanguage": [i18n.bcp47(x) for x in i18n.LINGUAS],
                "image": f"{base}{IMAGEM}",
                "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR", "availability": "https://schema.org/InStock",
                           "url": url_inicio},
                "publisher": {"@id": f"{base}/#organizacao"},
                "isPartOf": {"@id": f"{base}/#website"},
            },
            _organizacao(base),
            _website(base, lg),
        ],
    }


_MIGALHAS_SIMPLES: dict[str, Callable[[str], str]] = {
    "/sobre": _nome_pagina("mi_sobre"), "/tutorial": _nome_pagina("tut_titulo"), "/video": _nome_pagina("mi_video"),
}  # paginas de 1 so nivel (Inicio > <pagina>) sem Article/guia proprio: M5.breadcrumblist.missing, M9.video.missing_videoobject


def _migalhas(pagina: Pagina, base: str, lg: str) -> dict | None:
    """Os `BreadcrumbList` das paginas de guias (Inicio > Como fazer > guia), do indice (Inicio > Como fazer) e das paginas simples de
    1 nivel em `_MIGALHAS_SIMPLES` (Inicio > pagina): o Google mostra o caminho nos resultados."""
    if pagina.caminho in _MIGALHAS_SIMPLES:
        passos = [(_app(lg), "/"), (_MIGALHAS_SIMPLES[pagina.caminho](lg), pagina.caminho)]
        return {"@context": "https://schema.org", "@type": "BreadcrumbList",
                "itemListElement": [{"@type": "ListItem", "position": i, "name": nome, "item": _url(base, c, lg)} for i, (nome, c) in enumerate(passos, 1)]}
    if pagina.caminho != guias.INDICE and pagina.caminho not in guias.CAMINHOS.values():
        return None
    passos = [(_app(lg), "/"), (i18n.traduzir("web_comofazer_titulo", lg), guias.INDICE)]
    if pagina.caminho != guias.INDICE:
        passos.append((pagina.titulo(lg).rsplit(" | ", 1)[0], pagina.caminho))
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i, "name": nome, "item": _url(base, c, lg)} for i, (nome, c) in enumerate(passos, 1)]}


def _url(base: str, caminho: str, lg: str) -> str:
    c = caminho_na_lingua(caminho, lg)
    return f"{base}/" if c == "/" else f"{base}{c}"


_NOME_DO_CAMINHO: dict[str, str] = {caminho: nome for nome, caminho in guias.CAMINHOS.items()}


def _artigo(pagina: Pagina, base: str, lg: str) -> dict | None:
    """`Article` dos guias «como fazer» (NUNCA `HowTo`: tipo descontinuado pela Google em setembro de 2023). `author`/`publisher` seguem o
    mesmo padrão do resto do site (`config.responsavel`, nunca inventado); `publisher` referencia a `Organization` pelo `@id` (mesma
    `@graph`). `datePublished` só quando há uma data honesta em `guias.DATAS_CRIACAO` (o commit que criou o ficheiro do guia).
    `dateModified` usa a mesma fonte que já gera o `<lastmod>` do sitemap (`_datas_guias`: o último commit de cada guia, gerado no
    deploy — `deploy.yml`, antes do `docker build`, onde ainda há `.git`); sem esse ficheiro (ambiente local, testes) cai em
    `guias.DATAS_MODIFICACAO`, fixada a frio como `DATAS_CRIACAO` já era. Não cobre o editado no painel (`seo_bd.py`, sem data
    por chave na cache em memória)."""
    nome = _NOME_DO_CAMINHO.get(pagina.caminho)
    if nome is None:
        return None
    artigo: dict = {
        "@type": "Article",
        "headline": pagina.titulo(lg).rsplit(" | ", 1)[0],
        "description": pagina.descricao(lg),
        "url": _url(base, pagina.caminho, lg),
        "mainEntityOfPage": _url(base, pagina.caminho, lg),
        "inLanguage": i18n.bcp47(lg),
        "image": f"{base}{IMAGEM}",
        "publisher": {"@id": f"{base}/#organizacao"},
    }
    data = guias.DATAS_CRIACAO.get(nome)
    if data:
        artigo["datePublished"] = data
    data_mod = guias.data_modificacao(nome)
    if data_mod:
        artigo["dateModified"] = data_mod
    if config.responsavel():
        artigo["author"] = _fundador(base)
    return artigo


_COM_WEBPAGE = ("/sobre", "/tutorial")  # paginas sem Article/WebApplication proprio: ficavam orfas no grafo de entidades
# (M6.page.no_primary_entity, M6.entity.thin_density); um `WebPage` minimo liga-as a `Organization`/`WebSite` em vez de inventar nada.


def _pagina_web(pagina: Pagina, base: str, lg: str) -> dict:
    url = _url(base, pagina.caminho, lg)
    return {"@context": "https://schema.org", "@type": "WebPage", "@id": url, "url": url, "name": pagina.titulo(lg),
            "mainEntityOfPage": url, "about": {"@id": f"{base}/#organizacao"}, "isPartOf": {"@id": f"{base}/#website"}}


ADSENSE_JS = "https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js"
CLARITY_ID = "zqi1nwj6ux"                                     # Microsoft Clarity: id publico (vai no HTML), nao e segredo


def cabecalho(pagina: Pagina, base: str, lg: str = "pt") -> str:
    """O bloco do `<head>` desta pagina na lingua `lg` (o canonico e o hreflang apontam para o URL de cada lingua)."""
    url = _url(base, pagina.caminho, lg)
    imagem = f"{base}{IMAGEM}"
    titulo, descricao = pagina.titulo(lg), pagina.descricao(lg)
    alt = texto("og_alt", lg, app=_app(lg))
    robots = "index,follow,max-image-preview:large" if pagina.indexavel else "noindex,nofollow"
    linhas = [
        f"<title>{_e(titulo)}</title>",
        f'<meta name="description" content="{_e(descricao)}" />',
        f'<meta name="robots" content="{robots}" />',
    ]
    if pagina.indexavel:
        linhas.append(f'<link rel="canonical" href="{_e(url)}" />')
        linhas += [f'<link rel="alternate" hreflang="{i18n.bcp47(outra)}" href="{_e(_url(base, pagina.caminho, outra))}" />' for outra in i18n.LINGUAS]
        linhas.append(f'<link rel="alternate" hreflang="x-default" href="{_e(_url(base, pagina.caminho, "pt"))}" />')
        linhas += [
            '<meta property="og:type" content="website" />',
            f'<meta property="og:site_name" content="{_e(_app(lg))}" />',
            f'<meta property="og:locale" content="{LOCALE_OG[lg]}" />',
            f'<meta property="og:title" content="{_e(titulo)}" />',
            f'<meta property="og:description" content="{_e(descricao)}" />',
            f'<meta property="og:url" content="{_e(url)}" />',
            f'<meta property="og:image" content="{_e(imagem)}" />',
            '<meta property="og:image:width" content="1200" />',
            '<meta property="og:image:height" content="630" />',
            f'<meta property="og:image:alt" content="{_e(alt)}" />',
            '<meta name="twitter:card" content="summary_large_image" />',
            f'<meta name="twitter:title" content="{_e(titulo)}" />',
            f'<meta name="twitter:description" content="{_e(descricao)}" />',
            f'<meta name="twitter:image" content="{_e(imagem)}" />',
            f'<meta name="twitter:image:alt" content="{_e(alt)}" />',
        ]
    migalhas = _migalhas(pagina, base, lg) if pagina.indexavel else None
    if migalhas:
        linhas.append(f'<script type="application/ld+json">{_json_ld(migalhas)}</script>')
    artigo = _artigo(pagina, base, lg) if pagina.indexavel else None
    if artigo:                                                # Article + Organization (pela mesma @graph, @id) só nos guias «como fazer»
        linhas.append(f'<script type="application/ld+json">{_json_ld({"@context": "https://schema.org", "@graph": [artigo, _organizacao(base)]})}</script>')
    if pagina.caminho == "/perguntas-frequentes":             # FAQPage só nesta página (ver _faq_page)
        linhas.append(f'<script type="application/ld+json">{_json_ld(_faq_page(base, lg))}</script>')
    if pagina.caminho in _COM_WEBPAGE and pagina.indexavel:   # WebPage minimo (ver _pagina_web): liga "/sobre"/"/tutorial" a Organization/WebSite
        linhas.append(f'<script type="application/ld+json">{_json_ld(_pagina_web(pagina, base, lg))}</script>')
    cliente = config.adsense_cliente()
    if cliente and pagina.indexavel:                         # AdSense (so com ADSENSE_CLIENTE): o script traz tambem a mensagem de consentimento do EEE
        linhas.append(f'<script async src="{ADSENSE_JS}?client={_e(cliente)}" crossorigin="anonymous"></script>')
    if config.clarity_ativo() and pagina.indexavel:           # Microsoft Clarity (so no Render): grava sessoes anonimas para entender o uso do site
        linhas.append(
            "<script>(function(c,l,a,r,i,t,y){"
            "c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};"
            't=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i+"?ref=bwt";'
            "y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);"
            f'}})(window, document, "clarity", "script", "{CLARITY_ID}");</script>'
        )
    if pagina.caminho == "/":
        verificacao = config.google_verificacao()
        if verificacao:                                      # Search Console: o Google procura-a na pagina inicial
            linhas.append(f'<meta name="google-site-verification" content="{_e(verificacao)}" />')
        verificacao_yandex = config.yandex_verificacao()
        if verificacao_yandex:                                # Yandex Webmaster: procura-a tambem na pagina inicial
            linhas.append(f'<meta name="yandex-verification" content="{_e(verificacao_yandex)}" />')
        linhas.append(f'<script type="application/ld+json">{_json_ld(_dados_estruturados(base, lg))}</script>')
    return "\n    ".join(linhas)


def renderizar(html_base: str, pagina: Pagina, base: str, lg: str = "pt") -> str:
    """O `index.html` compilado com o `<head>` e o corpo estatico desta pagina, na lingua `lg` (tambem o `<html lang>`)."""
    cab = cabecalho(pagina, base, lg)
    corpo = f'<div class="seo-estatico"><main>{pagina.corpo(lg)}</main></div>'
    html_base = re.sub(r'<html lang="[^"]*"', f'<html lang="{i18n.bcp47(lg)}"', html_base, count=1)
    if MARCADOR_CABECALHO in html_base:
        html_base = html_base.replace(MARCADOR_CABECALHO, cab, 1)
    else:                                                    # frontend sem marcadores (testes, desenvolvimento): antes de </head>
        html_base = re.sub(r"</head>", f"    {cab}\n  </head>", html_base, count=1)
    if MARCADOR_CORPO in html_base:
        html_base = html_base.replace(MARCADOR_CORPO, corpo, 1)
    return html_base


# Paginas dos visitantes (comentarios, opiniao, problemas): bem visiveis no site, mas FORA do Google e do sitemap (o texto e de terceiros) e por isso fora de `ROTAS`.
SEM_INDICE: dict[str, Pagina] = {p.caminho: p for p in (
    Pagina("/comentarios", "d_inicio", _corpo_opiniao("web_comentarios"), _nome_pagina("web_comentarios"), indexavel=False, no_mapa=False),
    Pagina("/opiniao", "d_inicio", _corpo_opiniao("web_op_titulo"), _nome_pagina("web_op_titulo"), indexavel=False, no_mapa=False),
    Pagina("/reportar-problema", "d_inicio", _corpo_opiniao("web_bug_titulo"), _nome_pagina("web_bug_titulo"), indexavel=False, no_mapa=False),
)}

ADMIN = Pagina("/admin", "", lambda lg: "<h1>Painel</h1>", indexavel=False, no_mapa=False,
               titulo_fixo=f"Painel | {NOME}", descricao_fixa="Painel de administração.")


def _corpo_404(lg: str) -> str:
    return f"<h1>{html.escape(i18n.traduzir('web_404_titulo', lg))}</h1><p>{html.escape(i18n.traduzir('web_404_texto', lg))}</p>{_voltar(lg)}"


def pagina_nao_encontrada() -> Pagina:
    """A página de 404 a sério, traduzida nas 23 línguas (como as outras): não é a única pt-only (essa é o painel)."""
    return Pagina("/404", "d_404", _corpo_404, lambda lg: i18n.traduzir("web_404_titulo", lg), indexavel=False, no_mapa=False)


def robots(base: str) -> str:
    """`robots.txt`: tudo aberto (incluindo o JS e o CSS, que os robos precisam para desenhar a pagina), menos a API e o painel.

    Dentro da API, algumas rotas ficam explicitamente permitidas (RFC 9309: a regra mais longa ganha): são as que o
    proprio React pede para montar a pagina depois de o JS a reescrever (`/api/linguas`, `/api/textos/`, `/api/guia/`,
    `/api/guias`, `/api/faq`) e a documentacao da API publica v1 (`/api/v1/docs`, `/api/v1/openapi.json`). O Googlebot e o Bingbot
    respeitam o robots.txt mesmo nos pedidos que o JS faz ao renderizar: sem isto, viam so o "a carregar"/erro que o
    `i18n.tsx` mostra enquanto esses pedidos nao respondem. Continuam todas com `X-Robots-Tag: noindex, nofollow`
    (permitir o rastreio para desenhar/descobrir a pagina nao e o mesmo que permitir indexar a resposta da API)."""
    return ("User-agent: *\nAllow: /\nDisallow: /api/\n"
            "Allow: /api/linguas\nAllow: /api/textos/\nAllow: /api/guia/\nAllow: /api/guias\nAllow: /api/glossario\nAllow: /api/faq\n"
            "Allow: /api/v1/docs\nAllow: /api/v1/openapi.json\n"
            f"Disallow: /admin\nDisallow: /v/\nDisallow: /V/\n\nSitemap: {base}/sitemap.xml\n")


_DATA_ISO = re.compile(r"^\d{4}-\d{2}-\d{2}$")
_CAMINHO_PARA_GUIA = {caminho: nome for nome, caminho in guias.CAMINHOS.items()}


def _ultima_modificacao() -> str:
    """A data da versao atual («YYYY-MM-DD», a 1.a entrada do CHANGELOG.md, que um teste garante ser a `VERSAO`): serve de `lastmod` as
    paginas sem ficheiro proprio (inicio, tutorial, textos legais…) e de reserva para os guias (ver `guias.datas_guias`)."""
    try:
        data = changelog.entradas("pt")[0].data
    except IndexError:
        return ""
    return data if _DATA_ISO.fullmatch(data) else ""


def _lastmod(pagina: Pagina, global_: str, datas_guias: dict[str, str]) -> str:
    nome_guia = _CAMINHO_PARA_GUIA.get(pagina.caminho)
    data = datas_guias.get(nome_guia, "") if nome_guia else ""
    return data if _DATA_ISO.fullmatch(data) else global_


def llms(base: str) -> str:
    """`llms.txt`: convencao (nao oficial, nao e lida pelo Google) para agentes de IA descobrirem o site; em ingles, sem localizar
    (ficheiro so de maquina, como o robots.txt). Links principais, nao o sitemap inteiro (esse fica em `/sitemap.xml`)."""
    return (
        f"# {NOME}\n\n"
        "> Free web tool that generates numbered raffle ticket PDFs from a Canva template or a built-in gallery design: pick a "
        "number range, preview with real numbers and download (PDF or ZIP). No sign-up, 22 languages.\n\n"
        "## Guides\n\n"
        f"- [How-to guides index]({base}{guias.INDICE}): all step-by-step raffle guides, for schools, associations, clubs, "
        "fire brigades, parties and churches, plus the topical guides below.\n"
        f"- [How to number raffle tickets]({base}{guias.CAMINHOS['numerar']}): numbers tickets automatically from 0001 upwards, "
        "the same number on the stub and the ticket, to avoid duplicates and arguments on draw day.\n"
        f"- [How many raffle tickets to make]({base}{guias.CAMINHOS['quantos']}): sizing how many tickets to print and what "
        "price to charge, before opening the generator.\n"
        f"- [Verifiable raffle draw]({base}{guias.CAMINHOS['sorteio']}): a draw method anyone can repeat and get the same "
        "result, from a number range and a public seed.\n"
        f"- [How to make a price list]({base}{guias.CAMINHOS['precario']}): pick items, type prices and print a priced menu "
        "in a few minutes.\n\n"
        "## Tools\n\n"
        f"- [Verifiable draw tool]({base}/sorteio): run the public, reproducible raffle draw in the browser.\n"
        f"- [Template editor]({base}/editor): design a raffle ticket template from scratch, no Canva account needed.\n"
        f"- [Price list generator]({base}/precario): make a priced menu/price sheet PDF for a fair or fundraiser.\n"
        f"- [Raffle profitability calculator]({base}/calculadora-de-rifa): work out the raffle's profit before setting "
        "the ticket price.\n\n"
        "## API\n\n"
        f"- [Public API docs]({base}/api/v1/docs): batch-generate numbered tickets from one template through a documented REST API.\n"
        f"- [Machine-readable agent instructions]({base}/agents.md): how an autonomous agent can call the public API.\n"
    )


def agents_md(base: str) -> str:
    """`agents.md`: instrucoes reais para agentes autonomos usarem a API publica v1 (convencao nao oficial, nao lida pelo Google;
    docs/API.md e a versao em portugues para humanos). So existe porque ha instrucoes de facto accionaveis (autenticacao, limites,
    fluxo de pedido) — nao e um placeholder generico (ver M21.agents_md.missing na auditoria SEO)."""
    return (
        f"# {NOME} — agent instructions\n\n"
        "This file describes how an autonomous agent (not a human browsing the site) can use this service "
        "programmatically. For the human-facing summary, see /llms.txt. For the full reference, see "
        f"[{base}/api/v1/docs]({base}/api/v1/docs) (OpenAPI contract at /api/v1/openapi.json).\n\n"
        "## What this API does\n\n"
        "Batch-generates numbered raffle-ticket PDFs from one uploaded template (Canva export or built-in gallery "
        "design): define one or more items (a number range, optional prefixes, digit count, tickets per file), "
        "upload the template and the digit font, start the batch, poll until done, download a ZIP.\n\n"
        "## Authentication\n\n"
        "Every call needs an `X-API-Key: rk_...` header. Keys are issued by the site owner on request "
        "(there is no self-serve signup yet) — contact the address in the site's /sobre page. Each key has a "
        "daily quota of generated ticket numbers (UTC) and a limit on concurrent batches.\n\n"
        "## Minimal flow\n\n"
        "```\n"
        f"POST   {base}/api/v1/batches            {{\"items\": [{{\"name\": \"...\", \"first\": 1, \"last\": 500}}]}}\n"
        f"PUT    {base}/api/v1/batches/<id>/template   (binary PDF or PNG/JPG)\n"
        f"PUT    {base}/api/v1/batches/<id>/digits      (binary PNG/JPG)\n"
        f"POST   {base}/api/v1/batches/<id>/start\n"
        f"GET    {base}/api/v1/batches/<id>             (poll until state = done)\n"
        f"GET    {base}/api/v1/batches/<id>/download    (ZIP)\n"
        f"DELETE {base}/api/v1/batches/<id>\n"
        "```\n\n"
        "## Rules for automated callers\n\n"
        "- Respect `429` responses: back off, don't retry in a tight loop (rate limit is per minute per key).\n"
        "- A batch that would exceed the key's remaining daily quota is rejected before it starts, at no cost.\n"
        "- Files are deleted automatically after a short retention window if the batch finishes and isn't "
        "downloaded, and after a time limit if it never starts — don't rely on a batch existing indefinitely.\n"
        "- Logo and per-ticket QR verification codes are not available through this API yet (site and Windows "
        "app only).\n\n"
        "## Disallowed\n\n"
        f"Everything else on this site (`{base}/`) is a human interface, not an API — do not script interactions "
        "with it; use /api/v1 instead. See /robots.txt for crawler rules.\n"
    )


def sitemap(base: str) -> str:
    """Uma `<url>` por pagina e lingua, cada uma com as alternativas (`xhtml:link`, o formato que o Google pede para varias linguas).
    `lastmod`: por ficheiro nos guias (`guias.datas_guias`), a data da versao atual nas outras paginas (`_ultima_modificacao`)."""
    urls = []
    global_ = _ultima_modificacao()
    datas_guias = guias.datas_guias()
    for p in ROTAS.values():
        if not (p.indexavel and p.no_mapa):
            continue
        data = _lastmod(p, global_, datas_guias)
        lastmod = f"<lastmod>{data}</lastmod>" if data else ""
        alternativas = "".join(f'<xhtml:link rel="alternate" hreflang="{i18n.bcp47(lg)}" href="{_e(_url(base, p.caminho, lg))}"/>' for lg in i18n.LINGUAS)
        alternativas += f'<xhtml:link rel="alternate" hreflang="x-default" href="{_e(_url(base, p.caminho, "pt"))}"/>'
        urls += [f"<url><loc>{_e(_url(base, p.caminho, lg))}</loc>{lastmod}{alternativas}</url>" for lg in i18n.LINGUAS]
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            f'xmlns:xhtml="http://www.w3.org/1999/xhtml">{"".join(urls)}</urlset>\n')
