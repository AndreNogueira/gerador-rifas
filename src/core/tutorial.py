"""Conteudo do tutorial (topicos, textos e imagens a mostrar), sem interface.

Extraido de ajuda.py (lista_de_topicos e _caixas). A janela do tutorial (CustomTkinter) fica em ajuda.py; a webapp usa
esta mesma lista. As imagens estao em assets/ajuda/: `modelo.jpg`, `modelo1.jpg`, `digitos.png`, `folha.png` (iguais em todas
as linguas) e, por lingua, `<lingua>_a.png` / `_b.png` / `_c.png` (capturas da janela) + `ajuda.json` com as zonas a recortar.
"""
from __future__ import annotations

import io
import json
import re
from dataclasses import dataclass
from pathlib import Path

from .i18n import t

TOPICO_ALGARISMOS = 3          # posicao do topico «2 Algarismos» na lista
IMAGENS_FIXAS = ("modelo.jpg", "modelo1.jpg", "digitos.png", "folha.png")
LINGUAS_COM_VIDEO = ("pt", "en")
SEM_CAPTURAS_PROPRIAS = ("pt-br",)         # o portugues do Brasil usa as capturas e os videos do portugues (os textos da interface sao quase iguais)


def ordem_de_recurso(lingua: str) -> tuple:
    """Onde procurar uma captura ou um video: a propria lingua, depois a lingua de recurso (o portugues para o do Brasil; o ingles para as outras) e a outra."""
    return (lingua, "pt", "en") if lingua in SEM_CAPTURAS_PROPRIAS else (lingua, "en", "pt")
VIDEO_MIN_BYTES = 100_000
ESTADOS_DE_CAPTURA = ("a", "b", "c")          # capturas da app Windows (<lg>_a.png ...)
ESTADOS_WEB = ("wa", "wb", "wc")               # capturas do site (<lg>_wa.png ...; e2e/capturas.spec.ts): os mesmos 3 estados, com o prefixo «w»
PLATAFORMAS = ("web", "windows")
VIDEO_FUNC_MIN_BYTES = 20_000     # os videos das funcionalidades sao curtos (gravados da propria interface)


@dataclass(frozen=True)
class Funcionalidade:
    """Uma funcionalidade de utilizador, com o seu topico no tutorial e o seu video. REGRA (CLAUDE.md): uma funcionalidade de utilizador so esta
    feita quando esta na lista FUNCIONALIDADES, com texto em todas as linguas (`tut_f_<id>_t` e `_b`, em idiomas/tutoriais.py) e um video por plataforma
    (`<plataforma>_<id>_pt.mp4` e `_en.mp4` em assets/video/). `web`/`windows` dizem onde ela esta (chave do texto «Onde»)."""
    id: str
    plataformas: tuple
    web: str = ""                     # chave do rotulo, na pagina inicial do site
    windows: tuple = ()               # (chave do menu, chave do item) na app Windows
    onde: bool = True                 # False: o texto nao diz «Onde» (nao ha um sitio unico)


FUNCIONALIDADES = (
    Funcionalidade("series", PLATAFORMAS, "web_prefixos", ("win_m_extras", "win_opcoes")),
    Funcionalidade("lista", PLATAFORMAS, "web_exportar_csv", ("win_m_extras", "web_exportar_csv")),
    Funcionalidade("marcas", PLATAFORMAS, "web_marcas", ("win_m_extras", "win_opcoes")),
    Funcionalidade("galeria", PLATAFORMAS, "web_galeria", ("win_m_extras", "win_galeria")),
    Funcionalidade("precario", PLATAFORMAS, "web_precario", ("win_m_extras", "web_precario")),
    Funcionalidade("vales", PLATAFORMAS, "web_precario", ("win_m_extras", "web_precario")),          # o cartão «Vales numerados» do preçário (moeda inventada)
    Funcionalidade("etiquetas", PLATAFORMAS, "web_precario", ("win_m_extras", "web_precario")),      # as etiquetas de levantamento do preçário (paga-se num sítio, levanta-se noutro)
    # B8: as etiquetas numeradas (no site, no passo 1 do gerador). A app Windows já as tem (menu «Extras»), mas o tópico só entra lá com o vídeo
    # Windows (sub-bloco B8-local, precisa de ecrã): aí passa a PLATAFORMAS com ("win_m_extras", "web_numeradas_titulo").
    Funcionalidade("numeradas", ("web",), "web_numeradas_titulo"),
    Funcionalidade("marca", PLATAFORMAS, "web_logotipo", ("win_m_extras", "win_opcoes")),
    Funcionalidade("qr", ("web",), "web_qr"),
    # Assinatura opcional no bilhete (docs/CRESCIMENTO.md): caixa desligada por omissao que mostra o endereco do site no
    # rodape de cada rifa (so em modo folha), para quem fotografa ou guarda o bilhete tambem encontrar o gerador. O core
    # ja suporta `Trabalho.assinatura` nas duas plataformas, mas falta decidir que endereco a app Windows mostraria (nao
    # ha PUBLIC_URL configurado la) e a janela "Extras" correspondente - decisao do dono, 2026-12-21.
    Funcionalidade("assinatura", ("web",), "web_assinatura"),
    Funcionalidade("editor", PLATAFORMAS, "web_editor", ("win_m_extras", "web_editor")),
    Funcionalidade("sorteio", PLATAFORMAS, "web_sorteio", ("win_m_extras", "web_sorteio")),
    # B11.4: o cartao do vencedor, dentro da pagina do sorteio. So no site: pede ao servidor o PDF, e o QR de verificacao so
    # existe na pagina /V/... do site (como "qr" acima); a app Windows nao tem servidor para isso.
    Funcionalidade("vencedor", ("web",), "web_sorteio"),
    # B11.5: varios premios independentes (1.o, 2.o, 3.o premio...) na mesma pagina do sorteio, cada um com a sua propria
    # semente/verificacao sobre o mesmo lote de bilhetes (core.sorteio.sortear_premios, so reutiliza sortear() sem mudar o
    # algoritmo nem os vetores de M7). Falta a paridade na app Windows (decisao do dono de 2026-12-19, mesmo padrao do
    # B11.1/B11.6/B11.7: ambiente sem ecra) apesar de "sorteio" ja existir la (app/extras.py).
    Funcionalidade("premios", ("web",), "web_sorteio_premios"),
    # B11.6 (ficha de encomenda para a grafica): o botao "web_ficha_descarregar" ja existe no site (passo «Numeros»),
    # mas falta registar aqui - o video precisa de `preparar()` em e2e/videos.spec.ts, que navega para "/" (a landing
    # desde o B5b) em vez de "/criar" (issue #208, bloqueia `pnpm videos` para qualquer cena com template). Registar
    # esta Funcionalidade (e o topico tut_f_ficha_* e a cena "ficha" do spec) só depois dessa issue resolvida; falta
    # tambem a paridade na app Windows (decisao de 2026-12-19: ambiente sem ecra, nao verificavel aqui).
    # B11.7: a mensagem pronta para WhatsApp a um comprador, no passo «Numeros». So no browser (nada se envia nem se
    # guarda); a cena do video navega direto para "/criar" (sem template), por isso nao e afetada pela issue #208.
    # Falta a paridade na app Windows (decisao do dono de 2026-12-19, mesmo padrao do B11.6: ambiente sem ecra).
    Funcionalidade("whatsapp", ("web",), "web_msg_comprador_botao"),
    Funcionalidade("guardar", ("web",), onde=False),
    Funcionalidade("instalar", ("web",), onde=False),
    Funcionalidade("visual", PLATAFORMAS, "web_visual", ("m_ver", "web_visual")),
    Funcionalidade("partilhar", ("web",), "web_partilhar"),
    Funcionalidade("comentarios", ("web",), "web_comentarios"),
    Funcionalidade("problema", ("web",), "web_reportar"),
    Funcionalidade("pedido", ("windows",), "", ("win_m_extras", "win_guardar_pedido")),         # o site tem «guardar» (copiar ligação)
    # a calculadora e uma ferramenta de planeamento so do site (aritmetica pura, sem motor nem template): nao ha equivalente na app Windows
    Funcionalidade("calculadora", ("web",), "web_calculadora"),
    # B11.1: a reconciliacao de vendas em numerario, 2.a seccao da mesma pagina `/calculadora-de-rifa` (aritmetica pura no
    # browser, core/reconciliacao.py so define e testa o calculo; nao ha sessao nem pedido ao servidor). Falta a paridade
    # na app Windows (decisao do dono de 2026-12-19, mesmo padrao do B11.6/B11.7: ambiente sem ecra).
    Funcionalidade("reconciliar", ("web",), "web_reconciliar_titulo"),
    # B7: o calendario de atividades. A app Windows ja o tem (menu «Extras», `app/extras.py::Calendario`), mas a plataforma "windows" so entra aqui
    # com o video `windows_calendario_<lg>.mp4` gravado (`fazer_videos_windows.py`, so em Windows: sub-bloco B7-local)
    Funcionalidade("calendario", ("web",), "web_calendario_titulo"),
    # B10: o cartaz da festa. A app Windows ja o tem (menu «Extras», `app/extras.py::Cartaz`), mas a plataforma "windows" so entra aqui
    # com o video `windows_cartaz_<lg>.mp4` gravado (`fazer_videos_windows.py`, so em Windows: sub-bloco B10-local)
    Funcionalidade("cartaz", ("web",), "web_cartaz_titulo"),
    # #517: as imagens para o telemovel e o ficheiro para a agenda, no cartaz (site e app Windows). O topico `tut_f_agenda_*` ja esta traduzido; a
    # linha `Funcionalidade("agenda", ("web",), "web_cartaz_titulo")` so entra com os videos `web_agenda_<lg>.mp4` (cena em `docs/PENDENTE.md`)
    # #371: a cartela de 100 numeros existe no site (`/cartela-de-rifa`) e na app Windows (menu «Extras», `app/extras.py::Cartela`), com o topico
    # `tut_f_cartela_*` ja nas 22 linguas, mas so entra aqui com os videos gravados E publicados (docs/ASSETS.md: precisa da chave do bucket).
    # Ao gravar: Funcionalidade("cartela", PLATAFORMAS, "web_cartela_titulo", ("win_m_extras", "web_cartela_titulo")) - ou so ("web",) enquanto
    # faltar o de Windows -, a cena de docs/PENDENTE.md em e2e/videos.spec.ts e `cena_cartela` em CENAS (app/testes/fazer_videos_windows.py).
    # #514: crachas, certificados e marcadores existem no site (`/crachas-e-certificados`) e na app Windows (menu «Extras», `app/extras.py::Crachas`),
    # com o topico `tut_f_crachas_*` ja nas 22 linguas, mas so entra aqui com os videos gravados E publicados, como a cartela. Ao gravar:
    # Funcionalidade("crachas", PLATAFORMAS, "web_crachas_titulo", ("win_m_extras", "web_crachas_titulo")) - ou so ("web",) enquanto faltar o de
    # Windows -, a cena de docs/PENDENTE.md em e2e/videos.spec.ts e `cena_crachas` em CENAS (app/testes/fazer_videos_windows.py).
    # #515: as folhas de organizacao (presencas, tarefas, quem leva o que) existem no site (`/folhas-de-organizacao`) e na app Windows (menu «Extras»,
    # `app/extras.py::Organizacao`), com o topico `tut_f_organizacao_*` ja nas 22 linguas, mas so entra aqui com os videos gravados E publicados, como a
    # cartela. Ao gravar: Funcionalidade("organizacao", PLATAFORMAS, "web_org_titulo", ("win_m_extras", "web_org_titulo")) - ou so ("web",) enquanto
    # faltar o de Windows -, a cena de docs/PENDENTE.md em e2e/videos.spec.ts e `cena_organizacao` em CENAS (app/testes/fazer_videos_windows.py).
    # #513: os cartoes de bingo existem no site (`/cartoes-de-bingo`) e na app Windows (menu «Extras», `app/extras.py::Bingo`). O sorteador para projetar e so do
    # site, como o do #501: precisa do ecra inteiro e da voz do browser. Quem imprime na app Windows escreve no site o codigo que vai em cada cartao e confere la
    # quem ganhou. O topico `tut_f_bingo_*` ja esta nas 22 linguas, mas so entra aqui com os videos gravados E publicados, como a cartela. Ao gravar:
    # Funcionalidade("bingo", PLATAFORMAS, "web_bingo_titulo", ("win_m_extras", "web_bingo_titulo")) - ou so ("web",) enquanto faltar o de Windows -, a
    # cena de docs/PENDENTE.md em e2e/videos.spec.ts e `cena_bingo` em CENAS (app/testes/fazer_videos_windows.py).
    # #498: numerar por pilha existe no site (passo «Numeros», «Ordem dos numeros») e na app Windows (menu «Extras», `app/extras.py::Opcoes`), com o topico
    # `tut_f_pilha_*` ja nas 22 linguas, mas so entra aqui com os videos gravados E publicados (docs/ASSETS.md: precisa da chave do bucket).
    # Ao gravar: Funcionalidade("pilha", PLATAFORMAS, "web_ordem", ("win_m_extras", "win_opcoes")) - ou so ("web",) enquanto faltar o de
    # Windows -, a cena de docs/PENDENTE.md em e2e/videos.spec.ts e `cena_pilha` em CENAS (app/testes/fazer_videos_windows.py).
    # #499: a folha de entrega dos blocos existe no site (passo «Gerar») e na app Windows (menu «Extras», `app/extras.py::FolhaDeEntrega`), com o
    # topico `tut_f_entrega_*` ja nas 22 linguas, mas so entra aqui com os videos gravados E publicados (como a cartela, acima).
    # Ao gravar: Funcionalidade("entrega", PLATAFORMAS, "web_folha_entrega", ("win_m_extras", "web_folha_entrega")) - ou so ("web",) enquanto
    # faltar o de Windows -, a cena de docs/PENDENTE.md em e2e/videos.spec.ts e `cena_entrega` em CENAS (app/testes/fazer_videos_windows.py).
    # #500: sortear so entre os numeros de uma lista existe no site (`/sorteio`) e na app Windows (`app/extras.py::Sorteio`), com o topico
    # `tut_f_lista_sorteio_*` ja nas 22 linguas, mas so entra aqui com os videos gravados E publicados, como a cartela. Ao gravar:
    # Funcionalidade("lista_sorteio", PLATAFORMAS, "web_sorteio_lista", ("win_m_extras", "web_sorteio")) - ou so ("web",) enquanto faltar o de
    # Windows - e a cena de docs/PENDENTE.md em e2e/videos.spec.ts.
    # #501: o sorteio em ecra inteiro, para projetar na festa, so no site por agora (docs/PENDENTE.md: a paridade na app Windows esta por decidir e
    # aqui nao ha ecra para a provar). O topico `tut_f_palco_*` ja esta nas 22 linguas, mas so entra aqui com os videos gravados E publicados, como a
    # cartela. Ao gravar: Funcionalidade("palco", ("web",), "web_sorteio") e a cena de docs/PENDENTE.md em e2e/videos.spec.ts.
    # #504: o texto do verso existe no site (passo «Numeros») e na app Windows (menu «Extras», `app/extras.py::Opcoes`), com o topico `tut_f_verso_*` ja nas
    # 22 linguas, mas so entra aqui com os videos gravados E publicados (docs/ASSETS.md: precisa da chave do bucket).
    # Ao gravar: Funcionalidade("verso", PLATAFORMAS, "web_verso", ("win_m_extras", "win_opcoes")) - ou so ("web",) enquanto faltar o de
    # Windows -, a cena de docs/PENDENTE.md em e2e/videos.spec.ts e `cena_verso` em CENAS (app/testes/fazer_videos_windows.py).
    # #505: as folhas ja picotadas existem no site (passo «Template», com um modelo de uma rifa) e na app Windows (no mesmo cartao, `app/app.py`), com o
    # topico `tut_f_picotadas_*` ja nas 22 linguas, mas so entra aqui com os videos gravados E publicados (docs/ASSETS.md: precisa da chave do bucket).
    # Ao gravar: Funcionalidade("picotadas", PLATAFORMAS, "web_picotada", ("c1_titulo", "web_picotada")) - ou so ("web",) enquanto faltar o de
    # Windows -, a cena de docs/PENDENTE.md em e2e/videos.spec.ts e `cena_picotadas` em CENAS (app/testes/fazer_videos_windows.py).
    # #506: o codigo de barras Code 128 existe no site (passo «Template»/opcoes, so com um desenho da galeria ou etiquetas numeradas) e na app Windows
    # (menu «Extras», `app/extras.py::Opcoes` e «Etiquetas numeradas»), com o topico `tut_f_barras_*` ja nas 22 linguas, mas so entra aqui com os videos
    # gravados E publicados, como a cartela. Ao gravar: Funcionalidade("barras", PLATAFORMAS, "web_barras", ("win_m_extras", "win_opcoes")) - ou so
    # ("web",) enquanto faltar o de Windows -, a cena de docs/PENDENTE.md em e2e/videos.spec.ts e `cena_barras` em CENAS (app/testes/fazer_videos_windows.py).
    # #516: a pulseira de papel e um formato das etiquetas numeradas, no site e na app Windows (menu «Extras»), com o topico `tut_f_pulseiras_*` ja
    # nas 22 linguas, mas so entra aqui com os videos gravados E publicados, como a cartela. Ao gravar: Funcionalidade("pulseiras", PLATAFORMAS,
    # "web_numeradas_titulo", ("win_m_extras", "web_numeradas_titulo")) - ou so ("web",) enquanto faltar o de Windows -, a cena de docs/PENDENTE.md
    # em e2e/videos.spec.ts e `cena_pulseiras` em CENAS (app/testes/fazer_videos_windows.py).
    # #507: um texto em cada bilhete existe no site (passo «Numeros») e na app Windows (menu «Extras», `app/extras.py::Opcoes`), com o topico
    # `tut_f_textos_*` ja nas 22 linguas, mas so entra aqui com os videos gravados E publicados, como a cartela. Ao gravar: Funcionalidade("textos",
    # PLATAFORMAS, "web_textos", ("win_m_extras", "win_opcoes")) - ou so ("web",) enquanto faltar o de Windows -, a cena de docs/PENDENTE.md em
    # e2e/videos.spec.ts e `cena_textos` em CENAS (app/testes/fazer_videos_windows.py).
    # #503: contar de N em N e sufixo existem no site (passo «Numeros») e na app Windows (menu «Extras», `app/extras.py::Opcoes`), com o topico
    # `tut_f_passo_*` ja nas 22 linguas, mas so entra aqui com os videos gravados E publicados (docs/ASSETS.md: precisa da chave do bucket).
    # Ao gravar: Funcionalidade("passo", PLATAFORMAS, "web_passo", ("win_m_extras", "win_opcoes")) - ou so ("web",) enquanto faltar o de
    # Windows -, a cena de docs/PENDENTE.md em e2e/videos.spec.ts e `cena_passo` em CENAS (app/testes/fazer_videos_windows.py).
    # #502: o quadro de numeros livres e ocupados (`/quadro-de-numeros`) e so do site: serve para marcar com o dedo e partilhar no WhatsApp a partir
    # do telemovel, os dados ficam no proprio browser e a app Windows nao tem janela de partilha. Quem usa o computador ja la tem a lista de
    # bilhetes em CSV e o sorteio so com os vendidos (#500). O topico `tut_f_quadro_*` esta nas 22 linguas, mas so entra aqui com o video gravado
    # E publicado, como a cartela. Ao gravar: Funcionalidade("quadro", ("web",), "web_quadro_titulo") e a cena de docs/PENDENTE.md.
    # #511: a imagem do resultado e a lista dos sorteios feitos neste aparelho, so no site. Na app Windows nao existem: o sorteio de la nao produz
    # ligacao (a lista serve para a reabrir e a imagem leva o endereco onde se confirma), e a imagem e desenhada pelo browser para partilhar dali.
    # O site da os mesmos numeros com os mesmos dados. O topico `tut_f_sorteio_imagem_*` ja esta nas 22 linguas, mas so entra aqui com os videos
    # gravados E publicados, como a cartela. Ao gravar: Funcionalidade("sorteio_imagem", ("web",), "web_sorteio") e a cena de docs/PENDENTE.md.
    # #508: o comprovativo do bilhete em imagem (junto da mensagem para o comprador, B11.7) e so do site: faz-se no browser, para partilhar a
    # partir do telemovel, e na app Windows nao existe a mensagem a que se junta (decisao do dono pendente desde 2026-12-19) nem janela de partilha.
    # O topico `tut_f_comprovativo_*` esta nas 22 linguas, mas so entra aqui com o video gravado E publicado, como a cartela. Ao gravar:
    # Funcionalidade("comprovativo", ("web",), "web_msg_comprador_botao") e a cena de docs/PENDENTE.md em e2e/videos.spec.ts.
    # #510: sortear nomes existe no site (`/sorteio`, «Nomes») e na app Windows (menu «Extras», `app/extras.py::SorteioNomes`), com o mesmo resultado
    # (core/sorteio_nomes.py). A roleta e a ligacao sao so do site: a app Windows nao tem o ecra para projetar (#501) nem faz ligacoes. O topico
    # `tut_f_nomes_*` ja esta nas 22 linguas, mas so entra aqui com os videos gravados E publicados, como a cartela. Ao gravar:
    # Funcionalidade("nomes", ("web",), "web_sorteio") e a cena de docs/PENDENTE.md. O topico fala da roleta e da ligacao: para juntar "windows"
    # (("win_m_extras", "tut_f_nomes_t")) e preciso o video de la e um texto que sirva as duas.
    # #512: por o sorteio noutro site (`/sorteio`, «Por no meu site», e a pagina `/sorteio-incorporado`) e so do site: o codigo mostra uma pagina web dentro de
    # outra, e um programa instalado no computador nao se pode mostrar num site nem produz ligacoes. O topico `tut_f_sorteio_site_*` ja esta nas 22 linguas,
    # mas so entra aqui com os videos gravados E publicados, como a cartela. Ao gravar: Funcionalidade("sorteio_site", ("web",), "web_sorteio") e a cena
    # de docs/PENDENTE.md em e2e/videos.spec.ts.
    # #518: o mapa de mesas (`/mapa-de-mesas`) e so do site: arruma-se com o rato (ou com o dedo, na lista de cada pessoa) e imprime-se pelo
    # browser; os nomes ficam no proprio browser. A app Windows nao o tem: la seria preciso um ecra de arrumar mesas em Tkinter e outro desenho de PDF
    # para o que o site ja faz no mesmo computador sem enviar nada (e aqui nao ha ecra para o provar). O topico `tut_f_mesas_*` esta nas 22
    # linguas, mas so entra aqui com o video gravado E publicado, como a cartela. Ao gravar: Funcionalidade("mesas", ("web",), "web_mesas_titulo") e a
    # cena de docs/PENDENTE.md em e2e/videos.spec.ts.
    # #519: equipas, pares e amigo secreto existem no site (`/sorteio`) e na app Windows (menu «Extras», `app/extras.py::Grupos`, com as regras de
    # core/grupos.py). No site cada pessoa do amigo secreto recebe uma ligacao; a app Windows nao faz ligacoes: ve-se um de cada vez, a passar o
    # computador. O topico `tut_f_grupos_*` fala das ligacoes e esta nas 22 linguas, mas so entra aqui com os videos gravados E publicados, como a
    # cartela. Ao gravar: Funcionalidade("grupos", ("web",), "web_sorteio") e a cena de docs/PENDENTE.md em e2e/videos.spec.ts.
    # docs/PLANO_GUARDADOS.md: guardar e repor o template, os algarismos e as opcoes com nome, sem contas (core/guardados.py).
    # #266: a janela ja existe na app Windows (`app/extras.py::Guardados`), mas a plataforma "windows" so entra aqui com os videos
    # windows_guardados_pt.mp4 e windows_guardados_en.mp4. Ao grava-los: Funcionalidade("guardados", PLATAFORMAS, "web_guardados_titulo",
    # ("win_m_extras", "web_guardados_titulo")) e `cena_guardados` em CENAS (app/testes/fazer_videos_windows.py).
    Funcionalidade("guardados", ("web",), "web_guardados_titulo"),
)


def caixas(pasta_ajuda: Path) -> dict:
    """Zonas a recortar das capturas (ajuda.json); {} se o ficheiro nao existe ou esta estragado."""
    try:
        return json.loads((Path(pasta_ajuda) / "ajuda.json").read_text(encoding="utf-8"))
    except Exception:
        return {}


def funcionalidades(plataforma: str) -> list:
    """As funcionalidades que existem nesta plataforma («web» ou «windows»), pela ordem do tutorial."""
    return [f for f in FUNCIONALIDADES if plataforma in f.plataformas]


def _onde(f: Funcionalidade, plataforma: str) -> str:
    if not f.onde:
        return ""
    if plataforma == "windows":
        menu, item = f.windows
        return t("tut_onde_menu", menu=t(menu).rstrip("…"), item=t(item).rstrip("…"))
    return t("tut_onde_web", item=t(f.web).rstrip("…"))


def topico_da_funcionalidade(f: Funcionalidade, plataforma: str) -> tuple:
    """O topico (menu, titulo, texto, imagens) de uma funcionalidade: sem imagens (o video mostra-a), com o «Onde» desta plataforma."""
    titulo = t(f"tut_f_{f.id}_t")
    return (titulo, titulo, t(f"tut_f_{f.id}_b", onde=_onde(f, plataforma)).strip(), [])


def video_ids(plataforma: str = "windows") -> list:
    """Em paralelo com `lista_de_topicos(plataforma)`: o id da funcionalidade de cada topico (None nos 8 topicos de base, que tem o video geral)."""
    return [None] * N_BASE + [f.id for f in funcionalidades(plataforma)]


def lista_de_topicos(plataforma: str = "windows") -> list:
    """[(titulo no menu, titulo da pagina, texto, [imagens])]; imagem = ('fixa', ficheiro) | ('rec', estado, zona). Os 8 primeiros sao os de
    base (iguais nas duas plataformas, com as capturas da app Windows); seguem-se os das funcionalidades (`FUNCIONALIDADES`) que a `plataforma` tem."""
    return _base(plataforma) + [topico_da_funcionalidade(f, plataforma) for f in funcionalidades(plataforma)]


N_BASE = 8


def _base(plataforma: str = "windows") -> list:
    """Os 8 topicos de base; as imagens `('rec', estado, zona)` sao as capturas da `plataforma` (no site, estado «a» -> «wa»)."""
    ps = dict(previa=t("previa"), gerar=t("gerar"), ajustar=t("zoom_ajustar"), pasta=t("abrir_pasta"),
              de=t("de"), ate=t("ate"), algarismos=t("algarismos"), varios=t("modo_varios"), unico=t("modo_unico"),
              papel=t("lay_papel"), margem=t("lay_margem"), porfolha=t("lay_por_folha"),
              ajuda=t("m_ajuda"), video=t("mi_video"), limpar=t("limpar"), ficheiro=t("m_ficheiro"))

    def curto(s: str) -> str:               # "Algarismos 0-9 (obrigatorio)" -> "Algarismos 0-9"
        return re.sub(r"\s*[（(][^)）]*[)）]\s*$", "", s)
    topicos = [
        (t("tut_t0"), t("tut_t0"), t("tut_b0", **ps) + "\n\n" + t("tut_video", **ps), [("rec", "a", "janela")]),
        ("1   " + curto(t("c1_titulo")), t("c1_titulo"), t("tut_b1"), [("fixa", "modelo.jpg"), ("rec", "a", "c1")]),
        ("      " + t("tut_t_uma"), t("tut_t_uma"), t("tut_b_uma", **ps),
         [("fixa", "modelo1.jpg"), ("rec", "c", "c1"), ("fixa", "folha.png")]),
        ("2   " + t("c2_titulo_sem_obrigatorio"), t("ajuda_titulo"), t("ajuda_texto"), [("fixa", "digitos.png"), ("rec", "a", "c2")]),
        ("3   " + curto(t("c3_titulo")), t("c3_titulo"), t("tut_b3", **ps), [("rec", "a", "c3")]),
        # no site nao ha pasta a escolher: o browser descarrega o(s) ficheiro(s) (`tut_b4_web`, so o 1.º paragrafo muda)
        ("4   " + curto(t("c4_titulo")), t("c4_titulo"), t("tut_b4_web") if plataforma == "web" else t("tut_b4"), [("rec", "a", "c4")]),
        ("5   " + t("tut_t5"), t("tut_t5"), t("tut_b5", **ps) + "\n\n" + t("tut_limpar", **ps),
         [("rec", "a", "barra"), ("rec", "b", "acoes")]),
        (t("tut_t6"), t("tut_t6"), t("tut_b6"), []),
    ]
    if plataforma == "web":
        topicos = [(m, ti, tx, [("rec", "w" + im[1], im[2]) if im[0] == "rec" else im for im in imgs]) for m, ti, tx, imgs in topicos]
    return topicos


def verificar_ajuda(pasta_ajuda: Path, pasta_video: Path, linguas, plataformas=PLATAFORMAS) -> list:
    """As imagens e os videos do tutorial existem (para todas as `linguas`; os das funcionalidades, para as `plataformas` dadas: a app Windows so leva os seus).
    Devolve os problemas (lista vazia = tudo ok)."""
    pasta_ajuda, pasta_video = Path(pasta_ajuda), Path(pasta_video)
    problemas = []
    for nome in IMAGENS_FIXAS:
        if not (pasta_ajuda / nome).exists():
            problemas.append(f"falta {nome}")
    for lg in LINGUAS_COM_VIDEO:
        f = pasta_video / f"tutorial_{lg}.mp4"
        if not f.exists() or f.stat().st_size < VIDEO_MIN_BYTES:
            problemas.append(f"falta o video {f.name}")
    for func in FUNCIONALIDADES:
        for plataforma in (p for p in func.plataformas if p in plataformas):
            for lg in LINGUAS_COM_VIDEO:
                f = pasta_video / f"{plataforma}_{func.id}_{lg}.mp4"
                if not f.exists() or f.stat().st_size < VIDEO_FUNC_MIN_BYTES:
                    problemas.append(f"falta o video {f.name}")
    zonas = caixas(pasta_ajuda)
    for lg in (x for x in linguas if x not in SEM_CAPTURAS_PROPRIAS):
        for estado in [e for p in plataformas for e in (ESTADOS_DE_CAPTURA if p == "windows" else ESTADOS_WEB)]:
            if not (pasta_ajuda / f"{lg}_{estado}.png").exists() or estado not in zonas.get(lg, {}):
                problemas.append(f"falta a captura {lg}_{estado}")
    return problemas


def ficheiro_video(pasta_video: Path, lingua: str) -> Path | None:
    """O video tutorial na `lingua` (ou em ingles / portugues, se nao houver nessa lingua); None se nao ha nenhum.
    Na webapp serve-se como ficheiro estatico (<video>) em vez de abrir o leitor do sistema."""
    for lg in ordem_de_recurso(lingua):
        f = Path(pasta_video) / f"tutorial_{lg}.mp4"
        if f.exists():
            return f
    return None


def video_da_funcionalidade(pasta_video: Path, plataforma: str, id_: str, lingua: str) -> Path | None:
    """O video da funcionalidade `id_` nesta plataforma, na `lingua` (ou em ingles / portugues); None se nao ha nenhum."""
    for lg in ordem_de_recurso(lingua):
        f = Path(pasta_video) / f"{plataforma}_{id_}_{lg}.mp4"
        if f.exists():
            return f
    return None


def recorte(pasta_ajuda: Path, lingua: str, estado: str, zona: str) -> tuple | None:
    """A imagem `('rec', estado, zona)` do tutorial: (bytes PNG, largura natural em unidades logicas), ou None se nao existe.
    Procura na `lingua`, depois em ingles e portugues (como a janela do tutorial). Serve a webapp; a app Windows recorta ela propria."""
    from PIL import Image
    pasta_ajuda = Path(pasta_ajuda)
    zonas = caixas(pasta_ajuda)
    for lg in ordem_de_recurso(lingua):
        info = zonas.get(lg, {}).get(estado)
        ficheiro = pasta_ajuda / f"{lg}_{estado}.png"
        if info and zona in info and ficheiro.exists():
            break
    else:
        return None
    try:
        esc = float(info.get("escala", 1.0)) or 1.0
        with Image.open(ficheiro) as im:
            rec = im.convert("RGB").crop(tuple(info[zona]))
        saida = io.BytesIO()
        rec.save(saida, "PNG")
        return saida.getvalue(), rec.width / esc
    except Exception:
        return None
