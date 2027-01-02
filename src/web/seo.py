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
import unicodedata
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

from core import galeria, i18n, tutorial
from fastapi import Request

from . import VERSAO, blog, changelog, config, faq, glossario, guias, textos_legais
from .seo_textos import LOCALE_OG, sobreposto, texto

NOME = "Gerador de Rifas"           # o nome em portugues; em cada lingua vem de `app_nome` (ver `_app_name`)
MARCADOR_CABECALHO = "<!--seo:cabecalho-->"
MARCADOR_CORPO = "<!--seo:corpo-->"
_NOME_DA_CASCA = re.compile(r'(<div class="casca">.*?<p class="nome">)[^<]*(</p>)', re.S)
_NOSCRIPT = re.compile(r"<noscript>.*?</noscript>", re.S)                # o aviso a quem nao tem JavaScript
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


def _app_name(lingua: str) -> str:
    return i18n.traduzir("app_nome", lingua)


def _escaped_path(lingua: str, caminho: str) -> str:
    return html.escape(caminho_na_lingua(caminho, lingua), quote=True)


def _back_link(lingua: str) -> str:
    # volta a `/criar` (a ferramenta), nunca a `/` (a página inicial, desde B5b): quem lê o tutorial, o vídeo ou um guia
    # quer voltar a criar as rifas, não a uma página de apresentação.
    return f'<p><a href="{_escaped_path(lingua, "/criar")}">{html.escape(texto("voltar", lingua, app=_app_name(lingua)))}</a></p>'


def _paragraphs(texto_: str) -> str:
    return "".join(f"<p>{html.escape(p).replace(chr(10), '<br>')}</p>" for p in texto_.split("\n\n") if p.strip())


def _page_name(chave: str) -> Callable[[str], str]:
    return lambda lg: i18n.traduzir(chave, lg).rstrip("…")


# A palavra "Tutorial"/"tut_titulo" sozinha da um <title> curto demais (< 30 caracteres em quase todas as linguas: M7.title.length_out_of_band).
# A clausula vem do inicio de `d_tutorial` (ja traduzida em todas as linguas), para o titulo ficar mais descritivo sem inventar texto novo.
# pt-br diferente de pt (nao e so o glossario de `core/ptbr.py` a mudar vocabulario: aqui nao ha nenhuma palavra que ele troque, e o <title>
# ficava identico ao de Portugal em pt/pt-br: M7.title.duplicate_across_urls).
_TUTORIAL_CLAUSE = {
    "pt": "Passo a passo", "pt-br": "Passo a passo, do zero", "en": "Step by step", "es": "Paso a paso", "fr": "Pas à pas",
    "de": "Schritt für Schritt", "it": "Passo dopo passo", "nl": "Stap voor stap", "pl": "Krok po kroku",
    "sv": "Steg för steg", "cs": "Krok za krokem", "ro": "Pas cu pas", "el": "Βήμα προς βήμα", "ru": "Шаг за шагом",
    "tr": "Adım adım", "zh": "分步指南", "ja": "手順ごとのガイド", "ko": "단계별 안내", "hi": "चरण-दर-चरण",
    "ca": "Pas a pas", "uk": "Крок за кроком", "id": "Langkah demi langkah", "vi": "Từng bước",
}


def _tutorial_name(lg: str) -> str:
    return f"{_page_name('tut_titulo')(lg)} — {_TUTORIAL_CLAUSE[lg]}"


def _video_name(lg: str) -> str:
    # mesma razao do pt-br do tutorial: sem isto o <title> de /video saia igual em pt e pt-br (M7.title.duplicate_across_urls).
    base = _page_name("mi_video")(lg)
    return "Tutorial em vídeo" if lg == "pt-br" else base


def _howto_name(lg: str) -> str:
    base = _page_name("web_comofazer_titulo")(lg)
    return f"{base} grátis" if lg == "pt-br" else base


def _ptbr_nome(nome: Callable[[str], str], ptbr: str) -> Callable[[str], str]:
    """Varia o <title> em pt-br quando o nome de Portugal nao tem nenhuma palavra que o glossario de `core/ptbr.py` troque
    («bilhete», «rifa» e «sorteio» ficam sempre iguais, de proposito: tambem se usam no Brasil) e o titulo saia identico
    ao de Portugal (mesma razao do tutorial/video/landing/como-fazer, so que alargada a mais paginas: issue #220,
    M7.title.duplicate_across_urls)."""
    return lambda lg: ptbr if lg == "pt-br" else nome(lg)


# Só estas línguas tinham o título de «/sobre» curto demais («Info», «Acerca de»); a cláusula é o título a negrito de um parágrafo de
# `web_sobre_corpo`, nunca texto inventado (issue #319, retoma o PR #184).
_ABOUT_CLAUSE = {
    "pt": "Gratuito e privado", "pt-br": "Gratuito e privado", "en": "Free and private", "de": "Kostenlos und privat",
    "nl": "Gratis en privé",
}


def _about_name(lg: str) -> str:
    nome = _page_name("mi_sobre")(lg)
    return f"{nome} — {_ABOUT_CLAUSE[lg]}" if lg in _ABOUT_CLAUSE else nome


_NUM_30000 = re.compile(r"30[\s,.]?000")


def _about_text(lg: str) -> str:
    return i18n.traduzir("web_sobre_corpo", lg, app=_app_name(lg), n_linguas=len(i18n.LINGUAS))


def limit_sentence(lg: str) -> str:
    """A frase de «/sobre» que diz o limite de 30 000 números (nunca texto novo): os guias das escolas e das associações e o índice
    «como fazer» mostram-na. Sem número nessa frase na língua devolve ""."""
    corpo = _about_text(lg)
    for frase in re.split(r"(?<=[.!?।])\s+|(?<=。)|\n+", corpo):
        if _NUM_30000.search(frase):
            return frase.strip()
    return ""


GUIDES_WITH_LIMIT = ("escolas", "associacoes")   # guias onde o limite é relevante
_GUIDES_WITH_SUMMARY = ("escolas",)              # resumo de uma linha sob o título, feito com os títulos dos passos


def _links_de_ferramentas(lg: str) -> str:
    """O tutorial, o vídeo e o «sobre»: usados tanto por `/criar` como pela página inicial."""
    return (
        f'<p><a href="{_escaped_path(lg, "/tutorial")}">{html.escape(_page_name("tut_titulo")(lg))}</a> '
        f'<a href="{_escaped_path(lg, "/video")}">{html.escape(_page_name("mi_video")(lg))}</a> '
        f'<a href="{_escaped_path(lg, "/sobre")}">{html.escape(_about_name(lg))}</a></p>'
    )


def _guias_html(lg: str, menos: tuple[str, ...]) -> str:
    # os guias «como fazer» já não estão no rodapé (vivem num menu do cabeçalho, que só põe as ligações no DOM aberto): são páginas de
    # entrada para os motores de pesquisa, por isso a página inicial liga-as sempre aqui — incluindo o seu próprio índice
    # (`/como-fazer`), que sem isto não tinha nenhuma ligação de entrada. Fica num `<section>` do corpo (nunca num `<nav>`): são ligações
    # contextuais ao conteúdo, não navegação do sítio, e um rastreador só as conta como «in-body» fora de `<nav>`/`<header>`/`<footer>`.
    indice_html = f'<li><a href="{_escaped_path(lg, guias.INDICE)}">{html.escape(_page_name("web_comofazer_titulo")(lg))}</a></li>'
    guias_html = indice_html + "".join(f'<li><a href="{_escaped_path(lg, caminho)}">{html.escape(guias.guia(nome, lg)["titulo"])}</a></li>' for nome, caminho in guias.CAMINHOS.items() if nome not in menos)
    guias_html += f'<li><a href="{_escaped_path(lg, "/glossario-de-rifas")}">{html.escape(glossario.dados(lg)["titulo"])}</a></li>'
    return f'<section><h2>{html.escape(_page_name("web_comofazer_titulo")(lg))}</h2><ul>{guias_html}</ul></section>'


def _linguas_html(lg: str) -> str:
    # ligacoes reais (`<a href>`) para a pagina inicial de cada uma das outras 22 linguas: o seletor do React e um `<select>` so
    # com `onChange` (sem `href` por opcao), por isso nenhum rastreador que nao executa JS chega as linguas a partir dele, e
    # ficavam sem nenhuma ligacao de entrada (M10.orphan.no_incoming_links). So na pagina inicial, que e sempre a semente do rastreio.
    linguas_html = "".join(
        f'<li><a href="{_escaped_path(outra, "/")}">{html.escape(nome)}</a></li>' for outra, nome in i18n.LINGUAS.items() if outra != lg
    )
    return f'<nav aria-label="{_e(i18n.traduzir("m_idioma", lg))}"><ul>{linguas_html}</ul></nav>'


def _body_home(lg: str) -> str:
    """O corpo de `/criar` (B5b: a ferramenta mudou-se para aqui; a página inicial `/` passou a ser a landing, `_body_landing`)."""
    with i18n.com_lingua(lg):
        topicos = tutorial.lista_de_topicos("web")
    passos = "".join(f"<li><strong>{html.escape(topicos[i][1])}.</strong> {html.escape(topicos[i][2].split(chr(10) * 2)[0])}</li>" for i in (1, 3, 4, 5))
    # dos guias só a ligação ao índice, como no React: quem chega aqui já vem fazer a rifa
    indice = f'<p><a href="{_escaped_path(lg, guias.INDICE)}">{html.escape(_page_name("web_comofazer_titulo")(lg))}</a></p>'
    return (
        f"<h1>{html.escape(_app_name(lg))}</h1><p>{html.escape(texto('intro', lg))}</p>"
        f"<h2>{html.escape(texto('como', lg))}</h2><ol>{passos}</ol>"
        f"<p>{html.escape(texto('ficheiros', lg, min=config.validade_min()))}</p>"
        f"{_links_de_ferramentas(lg)}{indice}"
    )


def _share_image(lg: str) -> str:
    """A imagem 1200x630 que as redes sociais mostram ao partilhar uma ligação, com o texto nessa língua (`pnpm imagens-landing`)."""
    return f"/landing/partilha-{lg}.jpg"


# «Para o resto da festa» na página inicial (#281): as mesmas ligações que `Landing.tsx`
_PARTY_TOOLS = (
    ("/precario", "web_precario_titulo", "precario"),
    ("/cartaz", "web_cartaz_titulo", "cartaz"),
    ("/calendario-de-atividades", "web_calendario_titulo", "calendario"),
    ("/cartela-de-rifa", "web_cartela_titulo", "cartela"),
    ("/quadro-de-numeros", "web_quadro_titulo", "quadro"),
    ("/mapa-de-mesas", "web_mesas_titulo", "mesas"),
    ("/crachas-e-certificados", "web_crachas_titulo", "crachas"),
    ("/folhas-de-organizacao", "web_org_titulo", "org"),
    ("/cartoes-de-bingo", "web_bingo_titulo", "bingo"),
    ("/calculadora-de-rifa", "web_calculadora", "calculadora"),
    ("/sorteio", "web_sorteio", "sorteio"),
)


def _party_tools_html(lg: str, descricoes: bool = False) -> str:
    # na página inicial cada ferramenta leva uma descrição curta (#561), como em `Landing.tsx`
    itens = "".join(
        f'<li><a href="{_escaped_path(lg, c)}">{html.escape(_page_name(chave)(lg))}</a>'
        + (f": {html.escape(i18n.traduzir(f'web_lp_ferr_{nome}', lg))}" if descricoes else "") + "</li>"
        for c, chave, nome in _PARTY_TOOLS
    )
    return f"<section><h2>{html.escape(i18n.traduzir('web_lp_ferramentas_titulo', lg))}</h2><ul>{itens}</ul></section>"


def _raffle_link(lg: str, chave: str = "web_festa_rifa") -> str:
    """A ligação das outras ferramentas para o gerador (#281)."""
    return f'<p><a href="{_escaped_path(lg, "/criar")}">{html.escape(i18n.traduzir(chave, lg))}</a></p>'


def _body_landing(lg: str) -> str:
    """O corpo de `/` (B5b, reforçado nas issues #223/#228): a página inicial explicativa — introdução, «como funciona»
    em 3 passos, o que se faz com a rifa e as vantagens (#561), casos de uso (ligados aos guias reais de `guias.PARA_PUBLICOS`), um resumo da FAQ e um
    convite final — com o mesmo conteúdo que `Landing.tsx`, para quem não corre JavaScript. A semente do rastreio das
    línguas fica aqui (`_linguas_html`; vivia em `_body_home` antes de a ferramenta se mudar para `/criar`)."""
    def _t(chave: str, **params) -> str:
        return html.escape(i18n.traduzir(chave, lg, **params))

    passos = "".join(f"<li><strong>{_t(f'web_lp_passo{i}_t')}:</strong> {_t(f'web_lp_passo{i}_b')}</li>" for i in (1, 2, 3))
    funcionalidades = "".join(
        f'<li><a href="{_escaped_path(lg, caminho)}">{_t(f"web_lp_fazer_{nome}_t")}</a>: {_t(f"web_lp_fazer_{nome}_b")}</li>'
        for nome, caminho in (("criar", "/criar"), ("vendas", "/quadro-de-numeros"), ("sorteio", "/sorteio"), ("impressao", "/criar"))
    )
    vantagens = "".join(
        f"<li>{_t(f'web_lp_vant_{nome}', n_linguas=len(i18n.LINGUAS))}</li>" for nome in ("gratis", "registo", "marca", "linguas", "privacidade")
    )
    casos = "".join(
        f'<li><a href="{_escaped_path(lg, guias.CAMINHOS[nome])}">{html.escape(guias.guia(nome, lg)["titulo"])}</a>: '
        f'{_t(f"web_lp_caso_{nome}")}</li>'
        for nome in guias.PARA_PUBLICOS
    )
    faq_itens = "".join(
        f"<li><strong>{html.escape(p['pergunta'])}</strong> {html.escape(p['resposta'])}</li>" for p in faq.perguntas(lg)[:3]
    )
    cta = f'<p><a href="{_escaped_path(lg, "/criar")}"><strong>{_t("web_lp_cta")}</strong></a></p>'
    return (
        f"<h1>{_t('web_lp_nome')}</h1><p>{_t('web_lp_texto')}</p>{cta}"
        f'<p><img src="/landing/folha-{lg}.webp" alt="{_t("web_lp_img_folha")}" width="640" height="906" fetchpriority="high"></p>'
        f"<section><h2>{_t('web_lp_como_titulo')}</h2><p>{_t('web_lp_como_subtitulo')}</p><ol>{passos}</ol></section>"
        f"<section><h2>{_t('web_lp_galeria_titulo')}</h2><p>{_t('web_lp_galeria_texto')}</p>{_templates_link(lg)}</section>"
        f"<section><h2>{_t('web_lp_destaques_titulo')}</h2><ul>{funcionalidades}</ul><ul>{vantagens}</ul></section>"
        f"<section><h2>{_t('web_lp_casos_titulo')}</h2><p>{_t('web_lp_casos_subtitulo')}</p><ul>{casos}</ul></section>"
        f"<section><h2>{_t('web_graficas_t')}</h2><p>{_t('web_graficas_b')}</p>{_print_shops_link(lg)}</section>"
        f"{_party_tools_html(lg, descricoes=True)}{_guias_html(lg, (*guias.PARA_PUBLICOS, 'graficas'))}"
        f'<section><h2>{_t("web_faq")}</h2><ul>{faq_itens}</ul>'
        f'<p><a href="{_escaped_path(lg, "/perguntas-frequentes")}">{_t("web_lp_faq_ver_todas")}</a></p></section>'
        f"<section><h2>{_t('web_lp_cta_final_titulo')}</h2><p>{_t('web_lp_cta_final_texto')}</p>{cta}</section>"
        f'<p><a href="{_escaped_path(lg, "/comentarios")}">{_t("web_comentarios")}</a> · '
        f'<a href="{_escaped_path(lg, "/opiniao")}">{_t("web_com_escrever")}</a></p>'
        f"{_links_de_ferramentas(lg)}{_linguas_html(lg)}"
    )


def _body_tutorial(lg: str) -> str:
    with i18n.com_lingua(lg):
        topicos = tutorial.lista_de_topicos("web")
    secoes = "".join(f"<section><h2>{html.escape(titulo)}</h2>{_paragraphs(txt)}</section>" for _, titulo, txt, _ in topicos)
    # ligacoes em corpo (fora do <nav>) para /video e /como-fazer: com a de `_back_link` chegam as 3 que o audit exige para nao
    # contar «poucas ligacoes de conteudo» (M10.contextual.too_few_inbody_links, MIN_CONTEXTUAL_LINKS=3 no checker).
    video_html = f'<p><a href="{_escaped_path(lg, "/video")}">{html.escape(_page_name("mi_video")(lg))}</a></p>'
    comofazer_html = f'<p><a href="{_escaped_path(lg, guias.INDICE)}">{html.escape(_page_name("web_comofazer_titulo")(lg))}</a></p>'
    return (
        f"<h1>{html.escape(_page_name('tut_titulo')(lg))}</h1><p>{html.escape(texto('d_tutorial', lg))}</p>{secoes}"
        f"{video_html}{comofazer_html}{_back_link(lg)}"
    )


# O vídeo tutorial que o site mostra, por língua do vídeo: (duração ISO 8601, data em que o ficheiro foi publicado). São os valores
# reais do ficheiro em `app/assets/video` (tests/test_web_seo.py confere a duração): ao regravar, atualizam-se os dois.
VIDEOS_TUTORIAL = {
    "pt": ("PT1M32S", "2026-12-17T12:38:17+00:00"),
    "en": ("PT1M32S", "2026-12-17T12:38:17+00:00"),
}


def _video_lang(lg: str) -> str:
    """A língua do vídeo que o leitor mostra (a regra de `core.tutorial`): o português para pt e pt-br, o inglês para as outras."""
    return "pt" if lg in ("pt", "pt-br") else "en"


def _video_object(pagina: Pagina, base: str, lg: str) -> dict:
    """`VideoObject` de `/video`: nome e descrição são os da página, o resto é do próprio ficheiro (#322)."""
    lingua = _video_lang(lg)
    duracao, data = VIDEOS_TUTORIAL[lingua]
    url = _url(base, pagina.caminho, lg)
    return {"@context": "https://schema.org", "@type": "VideoObject", "name": pagina.titulo(lg).rsplit(" | ", 1)[0],
            "description": pagina.descricao(lg), "thumbnailUrl": f"{base}/capas/tutorial_{lingua}.jpg", "uploadDate": data,
            "duration": duracao, "contentUrl": f"{base}/videos/tutorial_{lingua}.mp4", "inLanguage": lingua,
            "mainEntityOfPage": url}


def _body_video(lg: str) -> str:
    video = f"tutorial_{_video_lang(lg)}.mp4"
    tutorial_html = f'<p><a href="{_escaped_path(lg, "/tutorial")}">{html.escape(_page_name("tut_titulo")(lg))}</a></p>'
    return (
        f"<h1>{html.escape(_page_name('mi_video')(lg))}</h1><p>{html.escape(texto('d_video', lg))}</p>"
        f'<p><a href="/videos/{video}">{html.escape(_page_name("mi_video")(lg))} (MP4)</a></p>{tutorial_html}{_back_link(lg)}'
    )


def _body_about(lg: str) -> str:
    # a 1.ª linha do texto da app («Nome» e «Versão x.y.z») e o texto comprido do site, com o título de cada parágrafo a negrito
    subtitulo = i18n.traduzir("sobre_texto", lg, app=_app_name(lg), versao=VERSAO).split("\n\n")[0].replace("\n", " · ")
    paragrafos = _about_text(lg).split("\n\n")
    nome = config.responsavel()
    # «quem o faz» logo a seguir ao subtítulo (não ao fundo, onde um resumo de texto automático o pode nunca alcançar) e só com
    # RESPONSAVEL configurado (o mesmo nome dos Termos/Privacidade/Contacto; issue #219, retoma o PR #184 perdido em release/4.0.0)
    if nome:
        paragrafos.insert(0, i18n.traduzir("web_sobre_quem", lg, app=_app_name(lg), nome=nome))
    paragrafos += textos_legais.financiamento(lg)
    corpo = "".join(
        "<p>" + re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", html.escape(p, quote=False)) + "</p>"
        for p in paragrafos
        if p.strip()
    )
    # a ligação ao endereço de contacto real fica só na página «/contacto» (nunca aqui, nunca se mostra o e-mail fora dessa página);
    # com CONTACTO_EMAIL configurado, esta ligação torna o contacto visível ao leitor (não só no JSON-LD do fundador/Organization)
    contacto_html = f'<p><a href="{_escaped_path(lg, "/contacto")}">{html.escape(textos_legais.pagina("contacto", lg)["titulo"])}</a></p>' if config.contacto_email() else ""
    tutorial_html = f'<p><a href="{_escaped_path(lg, "/tutorial")}">{html.escape(_page_name("tut_titulo")(lg))}</a></p>'
    comofazer_html = f'<p><a href="{_escaped_path(lg, guias.INDICE)}">{html.escape(_page_name("web_comofazer_titulo")(lg))}</a></p>'
    return (f"<h1>{html.escape(_page_name('mi_sobre')(lg))}</h1><p>{html.escape(subtitulo)}</p>{corpo}{contacto_html}"
            f"{tutorial_html}{comofazer_html}{_api_link(lg)}{_back_link(lg)}")


def _print_shops_link(lg: str) -> str:
    return _draw_link(lg, guias.CAMINHOS["graficas"], i18n.traduzir("web_graficas_t", lg))


def _body_api(lg: str) -> str:
    # issue #242: pagina de divulgacao da API publica v1 (ja existente em api_v1.py/chaves_api.py, sem nenhuma chave emitida por
    # falta de visibilidade); o nome "API" e literal (nunca traduzido, como "Changelog") e o link para o Swagger tambem, por ser
    # o caminho real do servidor
    paragrafos = i18n.traduzir("web_api_texto", lg).split("\n\n")
    corpo = "".join(f"<p>{html.escape(p)}</p>" for p in paragrafos if p.strip())
    docs_html = '<p><a href="/api/v1/docs">/api/v1/docs</a></p>'
    sobre_html = f'<p><a href="{_escaped_path(lg, "/sobre")}">{html.escape(_page_name("mi_sobre")(lg))}</a></p>'
    return f"<h1>API</h1>{corpo}{docs_html}{_print_shops_link(lg)}{sobre_html}{_back_link(lg)}"


def _feature_text(id_: str, lg: str) -> str:
    """O corpo do tópico do tutorial desta funcionalidade, já traduzido nas 22 línguas (com o «{onde}» preenchido): reaproveitado nas
    páginas das ferramentas (`/sorteio`, `/editor`, `/precario`) para lhes dar texto real sem traduzir nada de novo — é a mesma frase
    que `Tutorial.tsx` mostra, nunca um texto que o utilizador não veja (`seo-estatico` é para texto real da página, não para encher)."""
    f = next(x for x in tutorial.FUNCIONALIDADES if x.id == id_)
    with i18n.com_lingua(lg):
        return tutorial.topico_da_funcionalidade(f, "web")[2]


def _draw_link(lg: str, caminho: str, rotulo: str) -> str:
    caminho, _, ancora = caminho.partition("#")
    return f'<p><a href="{_escaped_path(lg, caminho)}{"#" + ancora if ancora else ""}">{html.escape(rotulo)}</a></p>'


def _body_draw(lg: str) -> str:
    """`/sorteio`: o titulo, a introducao e, por baixo da ferramenta, o mesmo texto que `SorteioTexto.tsx` mostra (#314)."""
    nomes = {"sortear": i18n.traduzir("web_sorteio_sortear", lg), "saltar": i18n.traduzir("web_saltar", lg)}

    def t(chave: str) -> str:
        return html.escape(i18n.traduzir(chave, lg, **nomes))

    def seccao(nome: str, depois: str = "") -> str:
        return f"<section><h2>{t(f'web_sorteio_{nome}_t')}</h2><p>{t(f'web_sorteio_{nome}')}</p>{depois}</section>"

    passos = "".join(f"<li>{t(f'web_sorteio_passo{i}')}</li>" for i in (1, 2, 3))
    return (f"<h1>{t('web_sorteio_h1')}</h1><p>{html.escape(texto('d_sorteio', lg))}</p><p>{t('web_sorteio_intro')}</p>"
            f"{seccao('para')}<section><h2>{t('web_sorteio_passos_t')}</h2><ol>{passos}</ol></section>{seccao('codigo')}"
            f"{seccao('vendidos')}{seccao('legal', _draw_link(lg, '/perguntas-frequentes#autorizacao', i18n.traduzir('web_faq', lg)))}"
            f"{seccao('conferir', _draw_link(lg, guias.CAMINHOS['sorteio'], guias.guia('sorteio', lg)['titulo']))}"
            f"{_raffle_link(lg, 'web_sorteio_criar')}{_back_link(lg)}")


def _body_feedback(chave: str) -> Callable[[str], str]:
    """As paginas de comentarios e de problemas: so o titulo (o conteudo e dos visitantes e do formulario; nao se indexam)."""
    def corpo(lg: str) -> str:
        return f"<h1>{html.escape(_page_name(chave)(lg))}</h1>{_back_link(lg)}"
    return corpo


def _body_price_list(lg: str) -> str:
    """A ferramenta `/precario`: o titulo, a introducao, a descricao, o texto do tutorial e a ligacao ao guia (o resto desenha-o o React)."""
    guia = guias.CAMINHOS["precario"]
    return (f"<h1>{html.escape(i18n.traduzir('web_precario_titulo', lg))}</h1><p>{html.escape(i18n.traduzir('web_precario_intro', lg))}</p>"
            f"<p>{html.escape(texto('d_precario', lg))}</p><p>{html.escape(_feature_text('precario', lg))}</p>"
            f"<p><a href=\"{_escaped_path(lg, guia)}\">{html.escape(guias.guia('precario', lg)['titulo'])}</a></p>{_raffle_link(lg)}{_back_link(lg)}")


def _body_editor(lg: str) -> str:
    return (f"<h1>{html.escape(_page_name('web_editor')(lg))}</h1><p>{html.escape(texto('d_editor', lg))}</p>"
            f"<p>{html.escape(_feature_text('editor', lg))}</p>{_back_link(lg)}")


def _body_calculator(lg: str) -> str:
    """A calculadora de rentabilidade e, logo a seguir (B11.1), a reconciliacao de vendas em numerario (`/calculadora-de-rifa`):
    aritmetica pura no browser, sem sessao nem template."""
    return (f"<h1>{html.escape(_page_name('web_calculadora')(lg))}</h1><p>{html.escape(texto('d_calculadora', lg))}</p>"
            f"<p>{html.escape(_feature_text('calculadora', lg))}</p><p>{html.escape(_feature_text('reconciliar', lg))}</p>{_raffle_link(lg, 'web_lp_cta')}{_back_link(lg)}")


def _body_calendar(lg: str) -> str:
    """O calendário de atividades (`/calendario-de-atividades`, B7): o título, a introdução, a descrição e o texto do tutorial (o resto desenha-o o React)."""
    return (f"<h1>{html.escape(_page_name('web_calendario_titulo')(lg))}</h1><p>{html.escape(i18n.traduzir('web_calendario_intro', lg))}</p>"
            f"<p>{html.escape(texto('d_calendario', lg))}</p><p>{html.escape(_feature_text('calendario', lg))}</p>{_raffle_link(lg)}{_back_link(lg)}")


def _body_cartaz(lg: str) -> str:
    """O cartaz da festa (`/cartaz`, B10): o título, a introdução, a descrição e o texto do tutorial (o resto desenha-o o React)."""
    return (f"<h1>{html.escape(_page_name('web_cartaz_h1')(lg))}</h1><p>{html.escape(i18n.traduzir('web_cartaz_intro', lg))}</p>"
            f"<p>{html.escape(texto('d_cartaz', lg))}</p><p>{html.escape(_feature_text('cartaz', lg))}</p>{_raffle_link(lg)}{_back_link(lg)}")


def _body_cartela(lg: str) -> str:
    """A cartela de 100 números (`/cartela-de-rifa`, #371): o que a página mostra, com as ligações ao sorteio e ao gerador (o resto desenha-o o React)."""
    sorteio = i18n.traduzir("web_sorteio", lg)
    return (f"<h1>{html.escape(_page_name('web_cartela_h1')(lg))}</h1><p>{html.escape(i18n.traduzir('web_cartela_intro', lg))}</p>"
            f"<p>{html.escape(texto('d_cartela', lg))}</p><p>{html.escape(i18n.traduzir('web_cartela_dica', lg))}</p>"
            f"{_draw_link(lg, '/sorteio', sorteio)}{_raffle_link(lg, 'web_lp_cta')}{_back_link(lg)}")


def _body_quadro(lg: str) -> str:
    """O quadro de números livres e ocupados (`/quadro-de-numeros`, #502): o que a página faz e onde ficam os nomes (o resto desenha-o o React)."""
    sorteio = i18n.traduzir("web_sorteio", lg)
    return (f"<h1>{html.escape(_page_name('web_quadro_h1')(lg))}</h1><p>{html.escape(i18n.traduzir('web_quadro_intro', lg))}</p>"
            f"<p>{html.escape(texto('d_quadro', lg))}</p><p>{html.escape(i18n.traduzir('web_quadro_privado', lg))}</p>"
            f"{_draw_link(lg, '/sorteio', sorteio)}{_raffle_link(lg, 'web_lp_cta')}{_back_link(lg)}")


def _body_mesas(lg: str) -> str:
    """O mapa de mesas (`/mapa-de-mesas`, #518): o que a página faz e onde ficam os nomes (o resto desenha-o o React)."""
    return (f"<h1>{html.escape(_page_name('web_mesas_h1')(lg))}</h1><p>{html.escape(i18n.traduzir('web_mesas_intro', lg))}</p>"
            f"<p>{html.escape(texto('d_mesas', lg))}</p><p>{html.escape(i18n.traduzir('web_mesas_privado', lg))}</p>"
            f"{_raffle_link(lg, 'web_lp_cta')}{_back_link(lg)}")


def _body_crachas(lg: str) -> str:
    """Crachás, certificados e marcadores (`/crachas-e-certificados`, #514): o que a página mostra, com a ligação ao gerador (o resto desenha-o o React)."""
    return (f"<h1>{html.escape(_page_name('web_crachas_h1')(lg))}</h1><p>{html.escape(i18n.traduzir('web_crachas_intro', lg))}</p>"
            f"<p>{html.escape(texto('d_crachas', lg))}</p><p>{html.escape(i18n.traduzir('web_crachas_privacidade', lg))}</p>"
            f"{_raffle_link(lg, 'web_lp_cta')}{_back_link(lg)}")


def _body_organizacao(lg: str) -> str:
    """Folhas de presenças, tarefas e «quem leva o quê» (`/folhas-de-organizacao`, #515): o que a página mostra, com a ligação ao gerador."""
    return (f"<h1>{html.escape(_page_name('web_org_h1')(lg))}</h1><p>{html.escape(i18n.traduzir('web_org_intro', lg))}</p>"
            f"<p>{html.escape(texto('d_organizacao', lg))}</p><p>{html.escape(i18n.traduzir('web_org_privacidade', lg))}</p>"
            f"{_raffle_link(lg, 'web_lp_cta')}{_back_link(lg)}")


def _body_bingo(lg: str) -> str:
    """Cartões de bingo e sorteador (`/cartoes-de-bingo`, #513): o que a página faz e o aviso da autorização (o resto desenha-o o React)."""
    return (f"<h1>{html.escape(_page_name('web_bingo_h1')(lg))}</h1><p>{html.escape(i18n.traduzir('web_bingo_intro', lg))}</p>"
            f"<p>{html.escape(texto('d_bingo', lg))}</p><p>{html.escape(i18n.traduzir('web_bingo_aviso', lg))}</p>"
            f"{_raffle_link(lg, 'web_lp_cta')}{_back_link(lg)}")


def _guide_list(lg: str, menos: str = "") -> str:
    """`<ul>` com uma ligacao (e o resumo) para cada guia, menos `menos`: o indice e o fim de cada guia usam-na (ligacoes internas entre guias)."""
    itens = "".join(f'<li><a href="{_escaped_path(lg, g["caminho"])}">{html.escape(g["titulo"])}</a>: {html.escape(g["resumo"])}</li>' for g in guias.lista(lg) if g["nome"] != menos)
    return f"<ul>{itens}</ul>"


# o guia de um TEMA liga à sua própria ferramenta (não ao gerador): `sorteio` -> `/sorteio`, `precario` -> `/precario`
# (o mesmo mapa de `Guia.tsx`); os outros guias (por público) ligam ao gerador (`/criar`), que é a ferramenta deles.
_GUIDE_TOOL: dict[str, tuple[str, str]] = {
    "sorteio": ("/sorteio", "web_sorteio"),
    "precario": ("/precario", "web_precario_titulo"),
}


def _tool_link(nome: str, lg: str) -> str:
    caminho, chave = _GUIDE_TOOL.get(nome, ("/criar", "web_lp_cta"))
    ligacoes = [(caminho, chave)] + ([("/calculadora-de-rifa", "web_calculadora")] if nome in ("quantos", "exemplo") else [])
    return "".join(f'<p><a href="{_escaped_path(lg, c)}">{html.escape(i18n.traduzir(k, lg))}</a></p>' for c, k in ligacoes)


def _draw_method(g: dict, lg: str) -> str:
    """«O que entregar à câmara» do guia do sorteio (issue #310), com o codigo e a ligacao que repete o exemplo; vazio nos outros guias."""
    m = g.get("metodo")
    if not m:
        return ""
    passos = "".join(f"<li>{html.escape(p)}</li>" for p in m["passos"])
    return (f'<section><h2 id="metodo-do-sorteio">{html.escape(m["titulo"])}</h2><p>{html.escape(m["intro"])}</p><p>{html.escape(m["dados"])}</p>'
            f'<p>{html.escape(m["linguagem"])}</p><ol>{passos}</ol><p><a href="{html.escape(_escaped_path(lg, "/sorteio"))}{html.escape(m["ligacao"].removeprefix("/sorteio"))}">'
            f'{html.escape(m["exemplo"])}</a></p><pre>{html.escape(m["codigo"])}</pre></section>')


def _tabela_html(t: dict) -> str:
    """A tabela «bilhetes por folha A4» do guia «quantos» (`guias/folha.py`), como o `Guia.tsx` a desenha."""
    linha = lambda celulas, tag: "<tr>" + "".join(f"<{tag}>{html.escape(c)}</{tag}>" for c in celulas) + "</tr>"  # noqa: E731
    return (f"<h2>{html.escape(t['pergunta'])}</h2><table><thead>{linha(t['cabecalho'], 'th')}</thead>"
            f"<tbody>{''.join(linha(c, 'td') for c in t['linhas'])}</tbody></table>"
            f"<p>{html.escape(t['exemplo'])}</p><p>{html.escape(t['nota'])}</p>")


def _com_ligacoes(texto_: str, destinos: dict, lg: str) -> str:
    """O texto de um passo escapado, com os marcadores `{id}`/`{id:rotulo}` trocados por ligacoes na lingua (o mesmo que o `Guia.tsx`)."""
    def ligacao(m: re.Match) -> str:
        destino = destinos.get(m[1])
        if destino is None:
            return m[0]
        return f'<a href="{_escaped_path(lg, destino["caminho"])}">{m[2] or html.escape(destino["nome"])}</a>'
    return guias.ligacoes.MARCADOR.sub(ligacao, html.escape(texto_))


def _api_link(lg: str) -> str:
    return f'<p><a href="{_escaped_path(lg, "/api-publica")}">API</a></p>'    # «API» e um nome, igual em todas as linguas


def _body_guide(nome: str) -> Callable[[str], str]:
    def corpo(lg: str) -> str:
        g = guias.guia(nome, lg)
        meta = []
        responsavel = config.responsavel()
        if responsavel:                              # o mesmo nome do `author` do JSON-LD
            meta.append(f'<a href="{_escaped_path(lg, "/sobre")}">{html.escape(i18n.traduzir("web_guia_por", lg, nome=responsavel))}</a>')
        data = guide_modified(nome)                  # a mesma data do `dateModified`
        if data:
            meta.append(f'<time datetime="{data}">{html.escape(i18n.traduzir("web_guia_atualizado", lg, data=data))}</time>')
        meta_html = f"<p>{' · '.join(meta)}</p>" if meta else ""
        resumo = f"<p>{html.escape(' · '.join(p['titulo'] for p in g['passos']))}</p>" if nome in _GUIDES_WITH_SUMMARY else ""
        limite = limit_sentence(lg) if nome in GUIDES_WITH_LIMIT else ""
        limite_html = f"<p>{html.escape(limite)}</p>" if limite else ""
        passos = "".join(f"<li><strong>{html.escape(p['titulo'])}.</strong> {_com_ligacoes(p['texto'], g['ligacoes'], lg)}</li>" for p in g["passos"])
        dicas = "".join(f"<li>{html.escape(d)}</li>" for d in g["dicas"])
        tabela_html = _tabela_html(g["tabela"]) if g["tabela"] else ""
        outros = (f'<h2>{html.escape(i18n.traduzir("web_guias_outros", lg))}</h2>{_guide_list(lg, nome)}'
                  f'<p><a href="{_escaped_path(lg, guias.INDICE)}">{html.escape(i18n.traduzir("web_guia_todos", lg))}</a></p>')
        return (f"<h1>{html.escape(g['titulo'])}</h1>{meta_html}{resumo}<p>{html.escape(g['intro'])}</p><ol>{passos}</ol>{tabela_html}<ul>{dicas}</ul>"
                f"{_draw_method(g, lg)}<p>{html.escape(g['fim'])}</p>{limite_html}{_tool_link(nome, lg)}{outros}{_back_link(lg)}")
    return corpo


# `/modelos-de-rifa` (#313): os desenhos da galeria por ocasião (os mesmos grupos de `Modelos.tsx`); o último leva todos os outros
_TEMPLATE_GROUPS = (
    ("web_modelos_natal", ("natal", "inverno", "magusto", "vindima")),
    ("web_modelos_verao", ("santos", "arraial", "quermesse", "praia", "festival")),
    ("web_modelos_escola", ("escola", "bombeiros", "futebol")),
)


def template_groups() -> list[tuple[str, list[galeria.Desenho]]]:
    vistos = {i for _, ids in _TEMPLATE_GROUPS for i in ids}
    outros = [d for d in galeria.DESENHOS if d.id not in vistos]
    return [(chave, [galeria.POR_ID[i] for i in ids]) for chave, ids in _TEMPLATE_GROUPS] + [("web_modelos_outras", outros)]


def _templates_link(lg: str) -> str:
    return f'<p><a href="{_escaped_path(lg, "/modelos-de-rifa")}">{html.escape(i18n.traduzir("web_modelos_t", lg))}</a></p>'


def _body_templates(lg: str) -> str:
    def t(chave: str, **valores: str) -> str:
        return html.escape(i18n.traduzir(chave, lg, **valores))

    def imagem(d: galeria.Desenho) -> str:
        return (f'<li><a href="{_escaped_path(lg, "/criar")}?galeria={d.id}"><img src="/galeria/{d.id}-{lg}.webp" '
                f'alt="{t("web_modelos_alt", nome=d.nome)}" width="288" height="83" loading="lazy"></a></li>')

    grupos = "".join(f"<section><h2>{t(chave)}</h2><ul>{''.join(imagem(d) for d in desenhos)}</ul></section>"
                     for chave, desenhos in template_groups())
    passos = "".join(f"<li>{t(f'web_modelos_passo{i}')}</li>" for i in (1, 2, 3))
    perguntas = "".join(f"<h3>{t(f'web_modelos_{n}')}</h3><p>{t(f'web_modelos_{n}_r')}</p>" for n in ("canva", "logo", "papel"))
    numerar = _draw_link(lg, guias.CAMINHOS["numerar"], guias.guia("numerar", lg)["titulo"])
    tutorial_html = _draw_link(lg, "/tutorial", _page_name("tut_titulo")(lg))
    return (f"<h1>{t('web_modelos_t')}</h1><p>{t('web_modelos_intro')}</p>{_raffle_link(lg, 'web_lp_cta')}{grupos}"
            f"<section><h2>{t('web_modelos_folha_t')}</h2><p>{t('web_modelos_folha')}</p></section>"
            f"<section><h2>{t('web_sorteio_passos_t')}</h2><ol>{passos}</ol></section>"
            f"<section><h2>{t('web_faq')}</h2>{perguntas}</section>{numerar}{tutorial_html}{_back_link(lg)}")


def _body_howto(lg: str) -> str:
    limite = limit_sentence(lg)
    limite_html = f"<p>{html.escape(limite)}</p>" if limite else ""
    return (f"<h1>{html.escape(i18n.traduzir('web_comofazer_titulo', lg))}</h1><p>{html.escape(i18n.traduzir('web_comofazer_intro', lg))}</p>"
            f"{_guide_list(lg)}{_templates_link(lg)}{limite_html}{_api_link(lg)}"
            f'<p><a href="{_escaped_path(lg, "/glossario-de-rifas")}">{html.escape(glossario.dados(lg)["titulo"])}</a></p>{_back_link(lg)}')


def _body_glossary(lg: str) -> str:
    g = glossario.dados(lg)
    itens = "".join(f"<dt>{html.escape(t['termo'])}</dt><dd>{html.escape(t['definicao'])}</dd>" for t in g["termos"])
    return (f"<h1>{html.escape(g['titulo'])}</h1><p>{html.escape(g['intro'])}</p><dl>{itens}</dl>"
            f'<p><a href="{_escaped_path(lg, guias.INDICE)}">{html.escape(i18n.traduzir("web_comofazer_titulo", lg))}</a></p>{_back_link(lg)}')


def _em_linha(item: str, lg: str) -> str:
    """O Markdown que os itens do changelog usam (**negrito**, `codigo` e ligacoes internas, na lingua `lg`) passado a HTML, ja escapado
    (o mesmo que `Changelog.tsx`)."""
    saida = re.sub(r"`([^`]+)`", r"<code>\1</code>", html.escape(item, quote=False))
    saida = changelog.LIGACAO.sub(lambda m: f'<a href="{_escaped_path(lg, m[2])}">{m[1]}</a>', saida)
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", saida)


# O HTML estatico do /changelog fica abaixo de 15 KB (#417); o resto da pagina (<head> e navegacao) gasta ate ~11 KB. A versao mais recente so vai
# por inteiro se couber aqui; senao, e nas outras, vai o resumo (se o tiver). O React mostra sempre tudo (`GET /api/changelog`).
MAX_CHANGELOG_POR_INTEIRO = 4000                                # bytes em UTF-8: cirilico, grego e hindi gastam 2 a 3 por letra


def _body_changelog(lg: str) -> str:
    blocos = []
    for i, e in enumerate(changelog.entradas(lg)[:6]):
        lista = lambda itens_: f"<ul>{''.join(f'<li>{_em_linha(i, lg)}</li>' for i in itens_)}</ul>"  # noqa: E731
        itens = lista(e.resumo) if e.resumo else ""
        if i == 0:
            inteira = itens + "".join(f"<h3>{html.escape(s.titulo)}</h3>{lista(s.itens)}" for s in e.seccoes)
            if len(inteira.encode()) <= MAX_CHANGELOG_POR_INTEIRO:
                itens = inteira
        blocos.append(f"<section id=\"{html.escape(e.versao)}\"><h2>{html.escape(e.versao)} ({html.escape(e.data)})</h2>{itens}</section>")
    return f"<h1>Changelog</h1><p>{html.escape(texto('d_changelog', lg))}</p>{''.join(blocos)}{_back_link(lg)}"


def _fonte(f: dict | None) -> str:
    """A ligacao oficial de uma resposta das perguntas frequentes (ou nada)."""
    return f'<p><a href="{html.escape(f["para"])}" rel="noopener noreferrer">{html.escape(f["texto"])}</a></p>' if f else ""


def _body_faq(lg: str) -> str:
    """`/perguntas-frequentes`: titulo, intro curta e cada pergunta/resposta (um `<h2>` por pergunta, para so haver um `<h1>` na pagina,
    como as outras). O mesmo texto formatado (`faq.perguntas`) alimenta o JSON-LD `FAQPage` em `header()`, para nunca haver
    divergencia entre o que se ve e o que se declara aos motores de busca."""
    perguntas = faq.perguntas(lg)
    ancora = lambda p: f' id="{p["id"]}"' if p["id"] else ""  # noqa: E731
    secoes = "".join(f"<h2{ancora(p)}>{html.escape(p['pergunta'])}</h2><p>{html.escape(p['resposta'])}</p>{_fonte(p.get('fonte'))}" for p in perguntas)
    return f"<h1>{html.escape(i18n.traduzir('web_faq', lg))}</h1><p>{html.escape(texto('d_faq', lg))}</p>{secoes}{_back_link(lg)}"


def _blog_list(lg: str) -> str:
    itens = "".join(f'<li><a href="{_escaped_path(lg, a["caminho"])}">{html.escape(a["titulo"])}</a>: {html.escape(a["resumo"])}</li>' for a in blog.lista(lg))
    return f"<ul>{itens}</ul>"


def _body_blog_index(lg: str) -> str:
    """O indice do blog (`/blog`, B9): a lista dos artigos, um por video do canal (#198)."""
    return f"<h1>{html.escape(_page_name('web_menu_blog')(lg))}</h1><p>{html.escape(texto('d_blog', lg))}</p>{_blog_list(lg)}{_back_link(lg)}"


def _body_blog_article(nome: str) -> Callable[[str], str]:
    """Um artigo do blog por inteiro (o mesmo que o `Blog.tsx` desenha), com a ligacao ao video e aos guias relacionados."""
    def corpo(lg: str) -> str:
        a = blog.artigo(nome, lg)
        linha = lambda t: _com_ligacoes(t, a["ligacoes"], lg)  # noqa: E731
        seccoes = "".join(
            f"<h2>{html.escape(s['titulo'])}</h2>" + "".join(f"<p>{linha(p)}</p>" for p in s["paragrafos"])
            + (f"<ul>{''.join(f'<li>{linha(i)}</li>' for i in s['lista'])}</ul>" if s["lista"] else "")
            for s in a["seccoes"])
        video = f'<p><a href="https://www.youtube.com/watch?v={html.escape(a["video_id"])}">YouTube: {html.escape(blog.ARTIGOS[nome].video_titulo)}</a></p>'
        relacionados = "".join(f'<li><a href="{_escaped_path(lg, guias.CAMINHOS[g])}">{html.escape(guias.guia(g, lg)["titulo"])}</a></li>'
                               for g in blog.ARTIGOS[nome].guias)
        relacionados = f"<h2>{html.escape(i18n.traduzir('web_comofazer_titulo', lg))}</h2><ul>{relacionados}</ul>"
        indice_html = f'<p><a href="{_escaped_path(lg, blog.CAMINHO_INDICE)}">{html.escape(_page_name("web_menu_blog")(lg))}</a></p>'
        return f"<h1>{html.escape(a['titulo'])}</h1><p>{html.escape(a['resumo'])}</p>{seccoes}{video}{relacionados}{indice_html}{_back_link(lg)}"
    return corpo


_BLOG_POR_CAMINHO = {caminho: nome for nome, caminho in blog.CAMINHOS.items()}


def _blog_posting(pagina: Pagina, base: str, lg: str) -> dict:
    """`BlogPosting` e `VideoObject` de um artigo: os dados do video (titulo, data, duracao, miniatura) sao os do YouTube."""
    nome = _BLOG_POR_CAMINHO[pagina.caminho]
    a = blog.ARTIGOS[nome]
    url = _url(base, pagina.caminho, lg)
    miniatura = f"{base}/blog/{nome}.webp"
    titulo = blog.artigo(nome, lg)["titulo"]
    video = {"@type": "VideoObject", "@id": f"{url}#video", "name": a.video_titulo, "description": pagina.descricao(lg),
             "thumbnailUrl": miniatura, "uploadDate": a.data, "duration": a.duracao, "inLanguage": "en",
             "embedUrl": f"https://www.youtube-nocookie.com/embed/{a.video_id}", "url": f"https://www.youtube.com/watch?v={a.video_id}"}
    artigo = {"@type": "BlogPosting", "headline": titulo, "description": pagina.descricao(lg), "url": url, "mainEntityOfPage": url,
              "inLanguage": i18n.bcp47(lg), "image": miniatura, "datePublished": blog.PUBLICADO, "video": {"@id": video["@id"]},
              "publisher": {"@id": f"{base}/#organizacao"}}
    if config.responsavel():
        artigo["author"] = _fundador(base)
    return {"@context": "https://schema.org", "@graph": [artigo, video, _organization(base)]}


def _body_text(nome: str) -> Callable[[str], str]:
    def corpo(lg: str) -> str:
        d = textos_legais.pagina(nome, lg)
        aviso = f"<p><em>{html.escape(d['aviso'])}</em></p>" if d["aviso"] else ""
        secoes = "".join(f"<section><h2>{html.escape(s['titulo'])}</h2>{''.join(f'<p>{html.escape(p)}</p>' for p in s['paragrafos'])}</section>"
                         for s in d["seccoes"])
        vias = "".join(f'<p><a href="{_escaped_path(lg, v["para"])}">{html.escape(v["texto"])}</a></p>' for v in d["ligacoes"])
        return f'<h1>{html.escape(d["titulo"])}</h1>{aviso}{secoes}{vias}{_back_link(lg)}'
    return corpo


def _faq_page(base: str, lg: str) -> dict:
    """`FAQPage` (schema.org) de `/perguntas-frequentes`: um `Question`/`acceptedAnswer` por pergunta, construido a partir do MESMO
    texto formatado que `_body_faq` mostra (nunca um resumo à parte, para o marcado nunca dizer coisa diferente da pagina).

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


_TITULO_SEM_APP = ("/sorteio", "/cartaz", "/cartela-de-rifa", "/quadro-de-numeros", "/mapa-de-mesas", "/crachas-e-certificados", "/folhas-de-organizacao", "/cartoes-de-bingo", "/modelos-de-rifa", *blog.CAMINHOS.values())   # títulos já descritivos: perdem o nome da app em vez de serem cortados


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
    so_se: Callable[[], object] | None = None  # so vai para os motores de pesquisa quando isto for verdadeiro (configuracao do servidor)
    resumo: Callable[[str], str] | None = None  # a descricao vem daqui e nao de `descricao_chave` (os artigos do blog)

    @property
    def visivel(self) -> bool:
        """Se vai para os motores de pesquisa agora: indexavel e, quando depende da configuracao, com ela posta."""
        return self.indexavel and (self.so_se is None or bool(self.so_se()))

    def titulo(self, lg: str = "pt") -> str:                 # ate ~65 caracteres
        editado = sobreposto(f"titulo:{self.caminho}", lg)   # o titulo desta pagina editado no painel (base de dados)
        return editado if editado and not self.titulo_fixo else self.titulo_padrao(lg)

    def titulo_padrao(self, lg: str = "pt") -> str:          # o do codigo, sem o editado no painel
        if self.titulo_fixo:
            return self.titulo_fixo
        if self.nome is None:
            return texto("t_inicio", lg, app=_app_name(lg))
        if self.caminho == "/":                          # o título da inicial já diz o que a app é (#562): nunca leva o nome a seguir
            return self.nome(lg)
        titulo = f"{self.nome(lg)} | {_app_name(lg)}"
        # a inicial aparecia cortada no Google em varias linguas: sem o nome da app quando passa das 60 letras (igual em App.tsx)
        # os artigos do blog contam a largura (CJK a dobrar): o nome da app em japonês já ocupa meio título
        largura = sum(2 if unicodedata.east_asian_width(c) in "WF" else 1 for c in titulo) if self.caminho in blog.CAMINHOS.values() else len(titulo)
        return self.nome(lg) if self.caminho in _TITULO_SEM_APP and largura > 60 else titulo

    def descricao(self, lg: str = "pt") -> str:              # ate ~160 caracteres
        if self.resumo:
            return self.resumo(lg)
        return self.descricao_fixa or texto(self.descricao_chave, lg)


ROTAS: dict[str, Pagina] = {p.caminho: p for p in (
    Pagina("/", "d_landing", _body_landing, lambda lg: texto("t_landing", lg)),
    Pagina("/criar", "d_inicio", _body_home),
    Pagina("/tutorial", "d_tutorial", _body_tutorial, _tutorial_name),
    Pagina("/video", "d_video", _body_video, _video_name),
    Pagina("/sobre", "d_sobre", _body_about, _about_name),
    Pagina("/api-publica", "d_api", _body_api, lambda lg: "API"),
    Pagina("/sorteio", "d_sorteio", _body_draw, lambda lg: texto("t_sorteio", lg)),
    Pagina("/editor", "d_editor", _body_editor, _ptbr_nome(_page_name("web_editor"), "Editor de modelo de rifa")),
    Pagina("/modelos-de-rifa", "d_modelos", _body_templates, _ptbr_nome(_page_name("web_modelos_t"), "Modelos de rifa para imprimir com número")),
    Pagina("/calculadora-de-rifa", "d_calculadora", _body_calculator, _ptbr_nome(_page_name("web_calculadora"), "Calculadora de lucro da rifa")),
    Pagina("/calendario-de-atividades", "d_calendario", _body_calendar, _ptbr_nome(_page_name("web_calendario_titulo"), "Agenda de atividades")),
    Pagina("/cartaz", "d_cartaz", _body_cartaz, _ptbr_nome(_page_name("web_cartaz_h1"), "Cartaz de evento para imprimir")),
    Pagina("/cartela-de-rifa", "d_cartela", _body_cartela, _ptbr_nome(_page_name("web_cartela_h1"), "Cartela de rifa com 100 números para imprimir")),
    Pagina("/quadro-de-numeros", "d_quadro", _body_quadro, _page_name("web_quadro_h1")),
    Pagina("/mapa-de-mesas", "d_mesas", _body_mesas, _page_name("web_mesas_h1")),
    Pagina("/crachas-e-certificados", "d_crachas", _body_crachas, _ptbr_nome(_page_name("web_crachas_h1"), "Crachás e certificados para imprimir")),
    Pagina("/folhas-de-organizacao", "d_organizacao", _body_organizacao, _ptbr_nome(_page_name("web_org_h1"), "Lista de presença e de tarefas para imprimir")),
    Pagina("/cartoes-de-bingo", "d_bingo", _body_bingo, _page_name("web_bingo_h1")),
    Pagina(guias.INDICE, "d_comofazer", _body_howto, _howto_name),
    Pagina(guias.CAMINHOS["escolas"], "d_guia_escolas", _body_guide("escolas"), lambda lg: guias.guia("escolas", lg)["titulo"]),
    Pagina(guias.CAMINHOS["associacoes"], "d_guia_associacoes", _body_guide("associacoes"),
           _ptbr_nome(lambda lg: guias.guia("associacoes", lg)["titulo"], "Como organizar uma rifa para a associação")),
    Pagina(guias.CAMINHOS["clubes"], "d_guia_clubes", _body_guide("clubes"),
           _ptbr_nome(lambda lg: guias.guia("clubes", lg)["titulo"], "Como fazer uma rifa para o clube esportivo")),
    Pagina(guias.CAMINHOS["bombeiros"], "d_guia_bombeiros", _body_guide("bombeiros"),
           _ptbr_nome(lambda lg: guias.guia("bombeiros", lg)["titulo"], "Como fazer uma rifa para o corpo de bombeiros")),
    Pagina(guias.CAMINHOS["festas"], "d_guia_festas", _body_guide("festas"),
           _ptbr_nome(lambda lg: guias.guia("festas", lg)["titulo"], "Como organizar uma rifa para a festa do bairro")),
    Pagina(guias.CAMINHOS["igrejas"], "d_guia_igrejas", _body_guide("igrejas"),
           _ptbr_nome(lambda lg: guias.guia("igrejas", lg)["titulo"], "Como fazer uma rifa para a igreja ou paróquia")),
    Pagina("/precario", "d_precario", _body_price_list, _page_name("web_precario_titulo")),
    Pagina(guias.CAMINHOS["precario"], "d_guia_precario", _body_guide("precario"), lambda lg: guias.guia("precario", lg)["titulo"]),
    Pagina(guias.CAMINHOS["numerar"], "d_guia_numerar", _body_guide("numerar"),
           _ptbr_nome(lambda lg: guias.guia("numerar", lg)["titulo"], "Como numerar os bilhetes da rifa")),
    Pagina(guias.CAMINHOS["sorteio"], "d_guia_sorteio", _body_guide("sorteio"),
           _ptbr_nome(lambda lg: guias.guia("sorteio", lg)["titulo"], "Como fazer o sorteio de uma rifa verificável")),
    Pagina(guias.CAMINHOS["quantos"], "d_guia_quantos", _body_guide("quantos"),
           _ptbr_nome(lambda lg: guias.guia("quantos", lg)["titulo"], "Quantos bilhetes de rifa imprimir e a que preço")),
    Pagina(guias.CAMINHOS["exemplo"], "d_guia_exemplo", _body_guide("exemplo"), lambda lg: guias.guia("exemplo", lg)["titulo"]),
    Pagina(guias.CAMINHOS["comparacao"], "d_guia_comparacao", _body_guide("comparacao"), lambda lg: guias.guia("comparacao", lg)["titulo"]),
    Pagina(guias.CAMINHOS["graficas"], "d_guia_graficas", _body_guide("graficas"),
           _ptbr_nome(lambda lg: guias.guia("graficas", lg)["titulo"], "Rifas numeradas: guia para a gráfica")),
    Pagina("/glossario-de-rifas", "d_glossario", _body_glossary, _ptbr_nome(lambda lg: glossario.dados(lg)["titulo"], "Dicionário de termos da rifa")),
    Pagina("/perguntas-frequentes", "d_faq", _body_faq, _ptbr_nome(_page_name("web_faq"), "Dúvidas frequentes")),
    Pagina("/termos", "d_termos", _body_text("termos"), _ptbr_nome(lambda lg: textos_legais.pagina("termos", lg)["titulo"], "Termos de uso")),
    Pagina("/privacidade", "d_privacidade", _body_text("privacidade"),
           _ptbr_nome(lambda lg: textos_legais.pagina("privacidade", lg)["titulo"], "Aviso de privacidade")),
    Pagina("/contacto", "d_contacto", _body_text("contacto"), lambda lg: textos_legais.pagina("contacto", lg)["titulo"],
           so_se=config.contacto_email),     # sem e-mail a pagina nao tem contacto: fora do Google e do sitemap (#354)
    Pagina("/changelog", "d_changelog", _body_changelog, lambda lg: "Changelog"),
    Pagina(blog.CAMINHO_INDICE, "d_blog", _body_blog_index, _page_name("web_menu_blog")),
    *(Pagina(blog.CAMINHOS[n], "", _body_blog_article(n), lambda lg, n=n: blog.artigo(n, lg)["titulo"],
             resumo=lambda lg, n=n: blog.artigo(n, lg)["resumo"]) for n in blog.NOMES),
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

# perfis pessoais do fundador (André Nogueira), para o `sameAs` do `Person` em `_organization`
SAME_AS_FUNDADOR = ("https://github.com/AndreNogueira/", "https://www.linkedin.com/in/andr%C3%A9-nogueira-b4b91a9a/")


def _fundador(base: str) -> dict:
    """O `Person` do fundador, com `@id` fixo: usado como `founder` da `Organization` e reaproveitado (nunca duplicado) como `author`
    dos `Article` dos guias, para o Google ligar as duas referências à mesma entidade em vez de duas `Person` soltas sem `sameAs`
    (issue #219, retoma o PR #184 perdido em release/4.0.0). `jobTitle` fica em inglês (como `applicationCategory` ou
    `browserRequirements` noutros nós deste ficheiro): vocabulário do schema, não texto visível ao utilizador, por isso não precisa de
    tradução nas 22 línguas."""
    return {"@type": "Person", "@id": f"{base}/#fundador", "name": config.responsavel(), "jobTitle": "Founder", "sameAs": list(SAME_AS_FUNDADOR)}


def _organization(base: str) -> dict:
    """`Organization`: quem publica o site (o Google usa-a para o painel de conhecimento e para ligar o logótipo à marca). `@id` fixo para os
    `Article` dos guias (`_article`) a poderem referenciar na mesma `@graph`. `founder`/`contactPoint` só com as variáveis configuradas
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
    """`WebSite` minimo (nome + url), ligado a `Organization` pelo `@id` (`publisher`). Ha um so site: o `@id`, o `name` e o `url` sao
    iguais em todas as linguas, e o nome traduzido vai em `alternateName` (issue #323). Sem `potentialAction`/`SearchAction`: o site
    nao tem pesquisa interna e a Google retirou a caixa de pesquisa dos resultados em novembro de 2024."""
    site = {"@type": "WebSite", "@id": f"{base}/#website", "name": NOME, "url": f"{base}/",
            "publisher": {"@id": f"{base}/#organizacao"}}
    if _app_name(lg) != NOME:
        site["alternateName"] = _app_name(lg)
    return site


def _structured_data(base: str, lg: str) -> dict:
    """Em `/criar` (a ferramenta) e na pagina inicial: `WebApplication` (a app, sempre a apontar para `/criar` desde B5b — a
    pagina inicial `/` passou a landing, nao e ela que e a ferramenta), `Organization` (quem a publica) e `WebSite`, num so
    `@graph`, ligados entre si pelo `@id` (`publisher`/`isPartOf`) em vez de entidades soltas. Sem `aggregateRating`/`review`
    (nao ha sistema de avaliacoes a serio: inventa-los violaria a politica da Google sobre avaliacoes falsas)."""
    url_ferramenta = f"{base}{caminho_na_lingua('/criar', lg)}"
    return {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebApplication",
                "name": _app_name(lg),
                "url": url_ferramenta,
                "mainEntityOfPage": url_ferramenta,
                "description": ROTAS["/criar"].descricao(lg),
                "applicationCategory": "UtilitiesApplication",
                "operatingSystem": "Any (browser)",
                "browserRequirements": "Requires JavaScript",
                "inLanguage": [i18n.bcp47(x) for x in i18n.LINGUAS],
                "image": f"{base}{_share_image(lg)}",
                "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR", "availability": "https://schema.org/InStock",
                           "url": url_ferramenta},
                "publisher": {"@id": f"{base}/#organizacao"},
                "isPartOf": {"@id": f"{base}/#website"},
            },
            _organization(base),
            _website(base, lg),
        ],
    }


_BREADCRUMBS_SIMPLES: dict[str, Callable[[str], str]] = {
    "/sobre": _page_name("mi_sobre"), "/tutorial": _page_name("tut_titulo"), "/video": _page_name("mi_video"),
    "/glossario-de-rifas": lambda lg: glossario.dados(lg)["titulo"], "/changelog": lambda lg: "Changelog",
    blog.CAMINHO_INDICE: lambda lg: i18n.traduzir("web_menu_blog", lg),
}  # paginas de 1 so nivel (Inicio > <pagina>) sem Article/guia proprio (issue #219, retoma o PR #184 perdido em release/4.0.0)


def _breadcrumbs(pagina: Pagina, base: str, lg: str) -> dict | None:
    """Os `BreadcrumbList` das paginas de guias (Inicio > Como fazer > guia), do indice (Inicio > Como fazer) e das paginas simples de
    1 nivel em `_BREADCRUMBS_SIMPLES` (Inicio > pagina): o Google mostra o caminho nos resultados."""
    if pagina.caminho in _BLOG_POR_CAMINHO:
        passos = [(_app_name(lg), "/"), (_page_name("web_menu_blog")(lg), blog.CAMINHO_INDICE),
                  (pagina.titulo(lg).rsplit(" | ", 1)[0], pagina.caminho)]
        return {"@context": "https://schema.org", "@type": "BreadcrumbList",
                "itemListElement": [{"@type": "ListItem", "position": i, "name": nome, "item": _url(base, c, lg)} for i, (nome, c) in enumerate(passos, 1)]}
    if pagina.caminho in _BREADCRUMBS_SIMPLES:
        passos = [(_app_name(lg), "/"), (_BREADCRUMBS_SIMPLES[pagina.caminho](lg), pagina.caminho)]
        return {"@context": "https://schema.org", "@type": "BreadcrumbList",
                "itemListElement": [{"@type": "ListItem", "position": i, "name": nome, "item": _url(base, c, lg)} for i, (nome, c) in enumerate(passos, 1)]}
    if pagina.caminho != guias.INDICE and pagina.caminho not in guias.CAMINHOS.values():
        return None
    passos = [(_app_name(lg), "/"), (i18n.traduzir("web_comofazer_titulo", lg), guias.INDICE)]
    if pagina.caminho != guias.INDICE:
        passos.append((pagina.titulo(lg).rsplit(" | ", 1)[0], pagina.caminho))
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i, "name": nome, "item": _url(base, c, lg)} for i, (nome, c) in enumerate(passos, 1)]}


def _url(base: str, caminho: str, lg: str) -> str:
    c = caminho_na_lingua(caminho, lg)
    return f"{base}/" if c == "/" else f"{base}{c}"


_NAME_FROM_PATH: dict[str, str] = {caminho: nome for nome, caminho in guias.CAMINHOS.items()}


def guide_modified(nome: str) -> str:
    """A data de modificação de um guia («YYYY-MM-DD» ou ""): uma só fonte para o `dateModified`, o texto visível e a API. Prefere a
    data gerada no deploy (`_guide_dates`); sem ela, `guias.DATAS_MODIFICACAO`."""
    data = _guide_dates().get(nome, "")
    if not _ISO_DATE.fullmatch(data):
        data = guias.DATAS_MODIFICACAO.get(nome, "")
    return data if _ISO_DATE.fullmatch(data) else ""


def _article(pagina: Pagina, base: str, lg: str) -> dict | None:
    """`Article` dos guias «como fazer» (NUNCA `HowTo`: tipo descontinuado pela Google em setembro de 2023). `author`/`publisher` seguem o
    mesmo padrão do resto do site (`config.responsavel`, nunca inventado); `publisher` referencia a `Organization` pelo `@id` (mesma
    `@graph`). `datePublished` só quando há uma data honesta em `guias.DATAS_CRIACAO` (o commit que criou o ficheiro do guia).
    `dateModified` usa a mesma fonte que já gera o `<lastmod>` do sitemap (`_guide_dates`: o último commit de cada guia, gerado no
    deploy — `deploy.yml`, antes do `docker build`, onde ainda há `.git`); sem esse ficheiro (ambiente local, testes) cai em
    `guias.DATAS_MODIFICACAO`, fixada a frio como `DATAS_CRIACAO` já era. Não cobre o editado no painel (`seo_bd.py`, sem data
    por chave na cache em memória)."""
    nome = _NAME_FROM_PATH.get(pagina.caminho)
    if nome is None:
        return None
    artigo: dict = {
        "@type": "Article",
        "headline": pagina.titulo(lg).rsplit(" | ", 1)[0],
        "description": pagina.descricao(lg),
        "url": _url(base, pagina.caminho, lg),
        "mainEntityOfPage": _url(base, pagina.caminho, lg),
        "inLanguage": i18n.bcp47(lg),
        "image": f"{base}{_share_image(lg)}",
        "publisher": {"@id": f"{base}/#organizacao"},
    }
    data = guias.DATAS_CRIACAO.get(nome)
    if data:
        artigo["datePublished"] = data
    data_mod = guide_modified(nome)
    if data_mod:
        artigo["dateModified"] = data_mod
    if config.responsavel():
        artigo["author"] = _fundador(base)
    return artigo


_COM_WEBPAGE = ("/sobre", "/tutorial", "/changelog")  # paginas sem Article/WebApplication proprio: ficavam orfas no grafo de entidades;
# um `WebPage` minimo liga-as a `Organization`/`WebSite` em vez de inventar nada (issue #219, retoma o PR #184 perdido em release/4.0.0)


def _pagina_web(pagina: Pagina, base: str, lg: str) -> dict:
    url = _url(base, pagina.caminho, lg)
    pagina_web = {"@type": "WebPage", "@id": url, "url": url, "name": pagina.titulo(lg), "mainEntityOfPage": url,
                  "about": {"@id": f"{base}/#organizacao"}, "isPartOf": {"@id": f"{base}/#website"}}
    if pagina.caminho == "/changelog" and (data := _last_modified()):   # a data da última versão, a mesma do `<lastmod>` e do título visível
        pagina_web["dateModified"] = data
    # os dois nos referidos vao no mesmo `@graph`: nenhuma referencia fica por resolver na propria pagina
    return {"@context": "https://schema.org", "@graph": [pagina_web, _organization(base), _website(base, lg)]}


def _glossary_terms(base: str, lg: str) -> dict:
    """`DefinedTermSet` de `/glossario-de-rifas`, com um `DefinedTerm` por termo: só os textos que a página mostra (#429)."""
    g = glossario.dados(lg)
    return {"@context": "https://schema.org", "@type": "DefinedTermSet", "name": g["titulo"], "description": g["intro"],
            "url": _url(base, "/glossario-de-rifas", lg), "inLanguage": i18n.bcp47(lg),
            "hasDefinedTerm": [{"@type": "DefinedTerm", "name": t["termo"], "description": t["definicao"]} for t in g["termos"]]}


ADSENSE_JS = "https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js"
SEM_ANUNCIOS = ("/quadro-de-numeros", "/mapa-de-mesas")     # guardam nomes no aparelho (#502, #518): o script nem se carrega


def header(pagina: Pagina, base: str, lg: str = "pt", com_anuncios: bool = True) -> str:
    """O bloco do `<head>` desta pagina na lingua `lg` (o canonico e o hreflang apontam para o URL de cada lingua)."""
    url = _url(base, pagina.caminho, lg)
    imagem = f"{base}{_share_image(lg)}"
    titulo, descricao = pagina.titulo(lg), pagina.descricao(lg)
    alt = texto("og_alt", lg, app=_app_name(lg))
    robots = "index,follow,max-image-preview:large" if pagina.visivel and not config.sem_indexacao() else "noindex,nofollow"
    linhas = [
        f"<title>{_e(titulo)}</title>",
        f'<meta name="description" content="{_e(descricao)}" />',
        f'<meta name="robots" content="{robots}" />',
    ]
    if pagina.visivel:
        linhas.append('<link rel="alternate" type="text/plain" href="/llms.txt" />')   # quem le a pagina chega ao resumo para IA (#311)
        linhas.append(f'<link rel="canonical" href="{_e(url)}" />')
        linhas += [f'<link rel="alternate" hreflang="{i18n.bcp47(outra)}" href="{_e(_url(base, pagina.caminho, outra))}" />' for outra in i18n.LINGUAS]
        linhas.append(f'<link rel="alternate" hreflang="x-default" href="{_e(_url(base, pagina.caminho, "pt"))}" />')
        linhas += [
            '<meta property="og:type" content="website" />',
            f'<meta property="og:site_name" content="{_e(_app_name(lg))}" />',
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
    migalhas = _breadcrumbs(pagina, base, lg) if pagina.visivel else None
    if migalhas:
        linhas.append(f'<script type="application/ld+json">{_json_ld(migalhas)}</script>')
    artigo = _article(pagina, base, lg) if pagina.visivel else None
    if artigo:                                                # Article + Organization (pela mesma @graph, @id) só nos guias «como fazer»
        linhas.append(f'<script type="application/ld+json">{_json_ld({"@context": "https://schema.org", "@graph": [artigo, _organization(base)]})}</script>')
    if pagina.caminho in _BLOG_POR_CAMINHO and pagina.visivel:
        linhas.append(f'<script type="application/ld+json">{_json_ld(_blog_posting(pagina, base, lg))}</script>')
    if pagina.caminho == "/video" and pagina.visivel:
        linhas.append(f'<script type="application/ld+json">{_json_ld(_video_object(pagina, base, lg))}</script>')
    if pagina.caminho == "/glossario-de-rifas" and pagina.visivel:
        linhas.append(f'<script type="application/ld+json">{_json_ld(_glossary_terms(base, lg))}</script>')
    if pagina.caminho == "/perguntas-frequentes":             # FAQPage só nesta página (ver _faq_page)
        linhas.append(f'<script type="application/ld+json">{_json_ld(_faq_page(base, lg))}</script>')
    if pagina.caminho in _COM_WEBPAGE and pagina.visivel:   # WebPage minimo (ver _pagina_web): liga-as a Organization/WebSite
        linhas.append(f'<script type="application/ld+json">{_json_ld(_pagina_web(pagina, base, lg))}</script>')
    cliente = config.adsense_cliente()
    if cliente and pagina.visivel and com_anuncios:        # AdSense (so com ADSENSE_CLIENTE): o script traz tambem a mensagem de consentimento do EEE
        linhas.append(f'<script async src="{ADSENSE_JS}?client={_e(cliente)}" crossorigin="anonymous"></script>')
    if pagina.caminho == "/":
        verificacao = config.google_verificacao()
        if verificacao:                                      # Search Console: o Google procura-a na pagina inicial
            linhas.append(f'<meta name="google-site-verification" content="{_e(verificacao)}" />')
        verificacao_yandex = config.yandex_verificacao()
        if verificacao_yandex:                                # Yandex Webmaster: procura-a tambem na pagina inicial
            linhas.append(f'<meta name="yandex-verification" content="{_e(verificacao_yandex)}" />')
    if pagina.caminho in ("/", "/criar"):                     # WebApplication descreve a ferramenta (/criar desde B5b); repete-se
        linhas.append(f'<script type="application/ld+json">{_json_ld(_structured_data(base, lg))}</script>')  # tambem na landing para o Google a associar logo ao site
    return "\n    ".join(linhas)


def _info_nav(lg: str) -> str:
    """As ligações do rodapé do React (`App.tsx`: Changelog, Termos, Privacidade e, só com e-mail configurado, Contacto) no fim do HTML
    estático de todas as páginas: sem JavaScript não havia como lá chegar (#415). O React substitui `#raiz`, por isso não há rodapé a dobrar."""
    ligacoes = [("/changelog", "Changelog"), ("/termos", i18n.traduzir("web_termos", lg)), ("/privacidade", i18n.traduzir("web_privacidade", lg))]
    if config.contacto_email():
        ligacoes.append(("/contacto", i18n.traduzir("web_contacto", lg)))
    itens = " ".join(f'<a href="{_escaped_path(lg, c)}">{html.escape(nome)}</a>' for c, nome in ligacoes)
    return f'<nav aria-label="{_e(i18n.traduzir("web_rodape_info", lg))}">{itens}</nav>'


def renderizar(html_base: str, pagina: Pagina, base: str, lg: str = "pt", com_anuncios: bool = True) -> str:
    """O `index.html` compilado com o `<head>` e o corpo estatico desta pagina, na lingua `lg` (tambem o `<html lang>`)."""
    cab = header(pagina, base, lg, com_anuncios)
    corpo = f'<div class="seo-estatico"><main>{pagina.corpo(lg)}</main>{_info_nav(lg)}</div>'
    html_base = re.sub(r'<html lang="[^"]*"', f'<html lang="{i18n.bcp47(lg)}"', html_base, count=1)
    html_base = _NOME_DA_CASCA.sub(lambda m: f"{m[1]}{html.escape(_app_name(lg))}{m[2]}", html_base, count=1)   # o cabeçalho que se vê antes do JS
    sem_js = html.escape(texto("sem_js", lg, app=_app_name(lg)))
    html_base = _NOSCRIPT.sub(lambda _: f"<noscript><p>{sem_js}</p></noscript>", html_base, count=1)
    if MARCADOR_CABECALHO in html_base:
        html_base = html_base.replace(MARCADOR_CABECALHO, cab, 1)
    else:                                                    # frontend sem marcadores (testes, desenvolvimento): antes de </head>
        html_base = re.sub(r"</head>", f"    {cab}\n  </head>", html_base, count=1)
    if MARCADOR_CORPO in html_base:
        html_base = html_base.replace(MARCADOR_CORPO, corpo, 1)
    return html_base


# Paginas dos visitantes (comentarios, opiniao, problemas): bem visiveis no site, mas FORA do Google e do sitemap (o texto e de terceiros) e por isso fora de `ROTAS`.
SEM_INDICE: dict[str, Pagina] = {p.caminho: p for p in (
    Pagina("/comentarios", "d_inicio", _body_feedback("web_comentarios"), _page_name("web_comentarios"), indexavel=False, no_mapa=False),
    Pagina("/opiniao", "d_inicio", _body_feedback("web_op_titulo"), _page_name("web_op_titulo"), indexavel=False, no_mapa=False),
    Pagina("/reportar-problema", "d_inicio", _body_feedback("web_bug_titulo"), _page_name("web_bug_titulo"), indexavel=False, no_mapa=False),
)}

def titulos(lg: str) -> dict[str, str]:
    """{caminho: <title>} de todas as paginas publicas na lingua `lg`: o React usa-o ao mudar de pagina (`GET /api/titulos`, #318)."""
    return {caminho: pagina.titulo(lg) for caminho, pagina in {**ROTAS, **SEM_INDICE}.items()}


ADMIN = Pagina("/admin", "", lambda lg: "<h1>Painel</h1>", indexavel=False, no_mapa=False,
               titulo_fixo=f"Painel | {NOME}", descricao_fixa="Painel de administração.")


# O sorteio reduzido que se poe noutros sites (#512, `SorteioIncorporado.tsx`): fora de `ROTAS` e de `SEM_INDICE` porque tem um so endereco, sem prefixo de lingua.
INCORPORADO = Pagina("/sorteio-incorporado", "d_sorteio", lambda lg: "", _page_name("web_sorteio"), indexavel=False, no_mapa=False)
_RAIZ = re.compile(rf'<div id="raiz">.*?{re.escape(MARCADOR_CORPO)}', re.S)
_SCRIPT_DO_TEMA = re.compile(r"\s*<script>.*?</script>", re.S)               # o que le as preferencias (cookies e armazenamento local)
_MANIFESTO = re.compile(r'\s*<link rel="manifest"[^>]*>')


def renderizar_incorporado(html_base: str, base: str, lg: str) -> str:
    """O HTML da pagina reduzida: sem o cabecalho do site, sem ligacoes (dentro da `<iframe>` nenhuma outra pagina abre), sem a app instalavel e sem o
    script que le as preferencias guardadas."""
    html_base = _SCRIPT_DO_TEMA.sub("", _MANIFESTO.sub("", html_base))
    html_base = _RAIZ.sub('<div id="raiz"><p aria-busy="true">…</p>', html_base, count=1)
    return renderizar(html_base, INCORPORADO, base, lg)


def _body_404(lg: str) -> str:
    saidas = "".join(f'<p><a href="{_escaped_path(lg, para)}">{html.escape(i18n.traduzir(chave, lg))}</a></p>'
                     for para, chave in (("/", "app_nome"), (guias.INDICE, "web_comofazer_titulo")))
    return (f"<h1>{html.escape(i18n.traduzir('web_404_titulo', lg))}</h1><p>{html.escape(i18n.traduzir('web_404_texto', lg))}</p>"
            f"{saidas}{_back_link(lg)}")


def pagina_nao_encontrada() -> Pagina:
    """A página de 404 a sério, traduzida nas 23 línguas (como as outras): não é a única pt-only (essa é o painel)."""
    return Pagina("/404", "d_404", _body_404, lambda lg: i18n.traduzir("web_404_titulo", lg), indexavel=False, no_mapa=False)


# o que o React pede (GET) para desenhar as paginas que se indexam: sem isto ficam vazias para quem respeita o robots.txt
_API_DE_LEITURA = ("/api/linguas", "/api/textos/", "/api/guia/", "/api/guias", "/api/glossario", "/api/faq", "/api/tutorial",
                   "/api/pagina/", "/api/changelog", "/api/precario/catalogo", "/api/cartaz/catalogo", "/api/titulos",
                   "/api/publico", "/api/blog")


def robots(base: str) -> str:
    """`robots.txt`: tudo aberto (incluindo o JS e o CSS, que os robos precisam para desenhar a pagina), menos a API e o painel.

    Dentro da API, algumas rotas ficam explicitamente permitidas (RFC 9309: a regra mais longa ganha): são as de SO
    LEITURA que o proprio React pede para montar as paginas depois de o JS as reescrever (`_API_DE_LEITURA`; nunca sessoes,
    painel nem pre-visualizacoes, que gastam motor) e a documentacao da API publica v1 (`/api/v1/docs`, `/api/v1/openapi.json`). O Googlebot e o Bingbot
    respeitam o robots.txt mesmo nos pedidos que o JS faz ao renderizar: sem isto, viam so o "a carregar"/erro que o
    `i18n.tsx` mostra enquanto esses pedidos nao respondem. Continuam todas com `X-Robots-Tag: noindex, nofollow`
    (permitir o rastreio para desenhar/descobrir a pagina nao e o mesmo que permitir indexar a resposta da API)."""
    # com `SEM_INDICE` (staging) nao se anuncia o sitemap; nada mais se bloqueia: o robo tem de ler as paginas para ver o `noindex`
    anuncio = "" if config.sem_indexacao() else f"\nSitemap: {base}/sitemap.xml\n"
    permitidas = "".join(f"Allow: {rota}\n" for rota in _API_DE_LEITURA)
    return (f"User-agent: *\nAllow: /\nDisallow: /api/\n{permitidas}"
            "Allow: /api/v1/docs\nAllow: /api/v1/openapi.json\n"
            f"Disallow: /admin\nDisallow: /v/\nDisallow: /V/\n{anuncio}")


_ISO_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def _last_modified() -> str:
    """A data da versao atual («YYYY-MM-DD», a 1.a entrada do CHANGELOG.md, que um teste garante ser a `VERSAO`): serve de `lastmod` as
    paginas sem ficheiro proprio (inicio, tutorial, textos legais…) e de reserva para os guias (ver `_guide_dates`)."""
    try:
        data = changelog.entradas("pt")[0].data
    except IndexError:
        return ""
    return data if _ISO_DATE.fullmatch(data) else ""


GUIDE_DATES_PATH = Path(__file__).parent / "guia_datas.json"
_PATH_TO_GUIDE = {caminho: nome for nome, caminho in guias.CAMINHOS.items()}


def _guide_dates() -> dict[str, str]:
    """{nome do guia: lastmod «YYYY-MM-DD»}, gerado no deploy (`deploy.yml`, passo antes do `docker build`) a partir do ultimo commit de
    cada ficheiro em `web/guias/` (`git log`): corre so no runner do GitHub Actions, que tem o historico completo — a imagem nao leva o
    `.git` (`.dockerignore`) nem o `python:slim` tem git. Sem o ficheiro (desenvolvimento local, os testes sem o gerar): {}, e cada guia
    usa a data global (`_last_modified`), como as outras paginas."""
    try:
        dados = json.loads(GUIDE_DATES_PATH.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return dados if isinstance(dados, dict) else {}


def _lastmod(pagina: Pagina, global_: str, datas_guias: dict[str, str]) -> str:
    nome_guia = _PATH_TO_GUIDE.get(pagina.caminho)
    data = datas_guias.get(nome_guia, "") if nome_guia else ""
    return data if _ISO_DATE.fullmatch(data) else global_


def llms(base: str) -> str:
    """`llms.txt`: convencao (nao oficial, nao e lida pelo Google) para agentes de IA descobrirem o site; em ingles, sem localizar
    (ficheiro so de maquina, como o robots.txt). Links principais, nao o sitemap inteiro (esse fica em `/sitemap.xml`)."""
    return (
        f"# {NOME}\n\n"
        "> Free web tool that generates numbered raffle ticket PDFs from a Canva template or a built-in gallery design: pick a "
        "number range, preview with real numbers and download (PDF or ZIP). "
        f"No sign-up, {len(i18n.LINGUAS)} languages.\n\n"
        "## Guides\n\n"
        f"- [How-to guides index]({base}{guias.INDICE}): all step-by-step raffle guides, for schools, associations, clubs, "
        "fire brigades, parties and churches, plus the topical guides below.\n"
        f"- [How to number raffle tickets]({base}{guias.CAMINHOS['numerar']}): numbers tickets automatically from 0001 upwards, "
        "the same number on the stub and the ticket, to avoid duplicates and arguments on draw day.\n"
        f"- [How many raffle tickets to make]({base}{guias.CAMINHOS['quantos']}): sizing how many tickets to print and what "
        "price to charge, before opening the generator.\n"
        f"- [Verifiable raffle draw]({base}{guias.CAMINHOS['sorteio']}): a draw method anyone can repeat and get the same "
        "result, from a number range and a public draw code (seed).\n"
        f"- [How to make a price list]({base}{guias.CAMINHOS['precario']}): pick items, type prices and print a priced menu "
        "in a few minutes.\n"
        f"- [Raffle or another way to raise funds]({base}{guias.CAMINHOS['comparacao']}): how a raffle compares with other "
        "ways of raising money, to choose before starting.\n"
        f"- [Raffle tickets for print shops]({base}{guias.CAMINHOS['graficas']}): what to check before printing tickets that come "
        "already numbered in a PDF, crop marks, booklets and preparing the tickets for a customer.\n"
        f"- [Frequently asked questions]({base}/perguntas-frequentes): price, limits, privacy, QR codes, languages and permits.\n"
        f"- [Raffle glossary]({base}/glossario-de-rifas): the words used in raffles and ticket printing, explained.\n\n"
        "## Blog\n\n"
        f"- [Blog]({base}{blog.CAMINHO_INDICE}): long articles, one per video of the YouTube channel: the four steps, the editor, "
        "the templates, large raffles, logos and colours, pricing, QR codes, the draw and privacy.\n\n"
        "## Tools\n\n"
        f"- [Raffle ticket generator]({base}/criar): the main tool. Upload a template or pick a design, choose the numbers and "
        "download the print-ready PDF.\n"
        f"- [Verifiable draw tool]({base}/sorteio): run the public, reproducible raffle draw in the browser.\n"
        f"- [Template editor]({base}/editor): design a raffle ticket template from scratch, no Canva account needed.\n"
        f"- [Raffle ticket templates]({base}/modelos-de-rifa): {len(galeria.DESENHOS)} printable ticket designs with stub, "
        "numbered by the generator.\n"
        f"- [Raffle poster maker]({base}/cartaz): make a poster PDF announcing the raffle, the prizes and the draw date.\n"
        f"- [100-number raffle sheet]({base}/cartela-de-rifa): printable A4 sheet with 100 squares (00-99 or 1-100) to write names on by hand.\n"
        f"- [Raffle number board]({base}/quadro-de-numeros): mark free and taken numbers and share an image of the board; names stay in the browser.\n"
        f"- [Dinner table plan]({base}/mapa-de-mesas): paste a guest list, seat people at tables and print the plan and an alphabetical list; names stay in the browser.\n"
        f"- [Name badges and certificates]({base}/crachas-e-certificados): paste a list of names and get badges, certificates or folding place cards in one A4 PDF.\n"
        f"- [Party sign-up sheets]({base}/folhas-de-organizacao): printable A4 attendance, task and who-brings-what sheets, filled in on screen or blank.\n"
        f"- [Bingo cards and number caller]({base}/cartoes-de-bingo): print unique bingo cards (75 or 90 numbers, or your own words) and draw the numbers on a big screen, with voice; no money involved.\n"
        f"- [Price list generator]({base}/precario): make a priced menu/price sheet PDF for a fair or fundraiser.\n"
        f"- [Raffle profitability calculator]({base}/calculadora-de-rifa): work out the raffle's profit before setting "
        "the ticket price.\n"
        f"- [Activity calendar]({base}/calendario-de-atividades): make a printable programme or weekly timetable (days, times, places) "
        "as a list or a timetable grid.\n\n"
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
        "Batch-generates numbered raffle-ticket PDFs from one uploaded PDF template (for example a Canva export), or numbers "
        "a voucher or label that the API generates itself: define one or more items (a number range, optional prefixes, "
        "digit count, tickets per file), upload the template and the digits, start the batch, poll until done, download a ZIP.\n\n"
        "## Authentication\n\n"
        "Every call needs an `X-API-Key: rk_...` header, except the two calls that get the key: "
        f"`POST {base}/api/v1/signup` with `{{\"name\": \"...\"}}` files a request that the site owner reviews by hand and returns a "
        f"`claim_secret` (shown once, keep it); `POST {base}/api/v1/signup/claim` with that secret answers 202 while the request "
        f"waits and, once approved, returns the key a single time. The contact address is on {base}/contacto. Each key has a "
        "daily quota of generated ticket numbers (UTC) and a limit on concurrent batches.\n\n"
        "## Minimal flow\n\n"
        "```\n"
        f"POST   {base}/api/v1/batches            {{\"items\": [{{\"name\": \"...\", \"first\": 1, \"last\": 500}}]}}\n"
        f"PUT    {base}/api/v1/batches/<id>/template   (binary PDF only)\n"
        f"PUT    {base}/api/v1/batches/<id>/digits      (binary PNG/JPG or PDF)\n"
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
        "with it; use /api/v1 instead. /robots.txt holds the rules for crawlers (indexing): it does not forbid calls made "
        "with an API key to /api/v1.\n"
    )


def sitemap(base: str) -> str:
    """Uma `<url>` por pagina e lingua, cada uma com as alternativas (`xhtml:link`, o formato que o Google pede para varias linguas).
    `lastmod`: por ficheiro nos guias (`_guide_dates`), a data da versao atual nas outras paginas (`_last_modified`)."""
    urls = []
    global_ = _last_modified()
    datas_guias = _guide_dates()
    for p in ROTAS.values():
        if not (p.visivel and p.no_mapa):
            continue
        data = _lastmod(p, global_, datas_guias)
        lastmod = f"<lastmod>{data}</lastmod>" if data else ""
        alternativas = "".join(f'<xhtml:link rel="alternate" hreflang="{i18n.bcp47(lg)}" href="{_e(_url(base, p.caminho, lg))}"/>' for lg in i18n.LINGUAS)
        alternativas += f'<xhtml:link rel="alternate" hreflang="x-default" href="{_e(_url(base, p.caminho, "pt"))}"/>'
        urls += [f"<url><loc>{_e(_url(base, p.caminho, lg))}</loc>{lastmod}{alternativas}</url>" for lg in i18n.LINGUAS]
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            f'xmlns:xhtml="http://www.w3.org/1999/xhtml">{"".join(urls)}</urlset>\n')
