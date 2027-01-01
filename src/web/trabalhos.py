"""O motor (`core`, sincrono e com o PDFium) num PROCESSO de trabalho isolado.

Porque um processo e nao um *thread*: o PDFium nao e thread-safe; a instancia gratuita do Render tem 512 MB; um PDF mal feito
pode rebentar a memoria ou nao acabar. O processo e unico (1 PDFium), recria-se se morrer (OOM) ou passar do tempo, e tem uma
pequena cache do ultimo `Preparado` (reconstrui-lo custa ~1 s no PC e muito mais na CPU do Render).

Fronteira entre processos: so entram/saem dados simples (caminhos, texto, `InfoTemplate`, `Resultado`). Os erros viajam como
tuplos (`ErroRifas` com parametros nao sobrevive ao pickle). O progresso e o cancelar passam por ficheiros na pasta da sessao:
`progresso.json` (o worker escreve, o servidor le) e `cancelar` (o servidor cria; o motor so chama `.is_set()`).

As funcoes `analisar`, `previa` e `gerar` correm no worker (nao as chame diretamente no servidor); `Motor` e o que o servidor usa.
"""
from __future__ import annotations

import asyncio
import json
import multiprocessing
import os
import time
from concurrent.futures import ProcessPoolExecutor
from concurrent.futures.process import BrokenProcessPool
from pathlib import Path

import core
from core import entradas, escolha_folha, ficha_encomenda, i18n
from core.armazenamento import PREFIXO_TROCA

from . import observabilidade


class Ocupado(Exception):
    """O motor esta a gerar para alguem (ou ha pedidos a mais em fila): tentar de novo daqui a pouco."""


PROGRESSO = "progresso.json"
CANCELAR = "cancelar"
TEMPO_CURTO_S = 120                                   # quanto pode demorar um pedido curto (analisar, pre-visualizar)
MAX_EM_MEMORIA_MB = 64                                # os PDFs de um pedido com nomes, que nao passam pelo disco
_CACHE: dict = {"chave": None, "prep": None}          # SO existe dentro do processo de trabalho


# ====================================================================== dentro do processo de trabalho
def _erro(e: BaseException) -> tuple:
    """Uma excecao como tuplo simples (viaja pelo pickle): ("cancelado",) | ("alg", chave, params, info) | ("erro", chave, params) |
    ("exc", id, classe, sitio). O texto da excecao fica aqui: pode trazer um caminho do servidor ou o nome de um ficheiro. O utilizador ve so o `id`."""
    if isinstance(e, core.Cancelado):
        return ("cancelado",)
    if isinstance(e, core.ErroAlgarismos):
        return ("alg", e.chave, _params(e), e.info)
    if isinstance(e, core.ErroRifas):
        return ("erro", e.chave, _params(e))
    return ("exc", observabilidade.novo_id(), type(e).__name__, observabilidade.onde(e))


def _params(e: core.ErroRifas) -> dict:
    """Os parametros da mensagem, sem o texto de um erro do sistema (`[Errno 28] …: '/pasta/do/servidor/…'`): fica so o motivo, sem o caminho."""
    params, causa = dict(e.params), e.__cause__
    if "erro" in params and isinstance(causa, OSError):
        params["erro"] = causa.strerror or type(causa).__name__
    return params


def _assinatura(pasta: Path) -> tuple:
    fs = [f for f in sorted(pasta.iterdir()) if f.is_file() and (f.name == "template.pdf" or f.name.startswith("algarismos."))]
    return tuple((f.name, f.stat().st_mtime_ns, f.stat().st_size) for f in fs)


def _preparado(pasta: str, tpl_nome: str, alg_nome: str, log=None):
    """O `Preparado` desta sessao: o da cache se os ficheiros nao mudaram, senao reconstroi-se."""
    p = Path(pasta)
    sessao = p.parent if p.name.startswith(PREFIXO_TROCA) else p       # analisados a parte (`rotas.trocar_ficheiros`), os ficheiros sao os mesmos depois da troca
    chave = (str(sessao), _assinatura(p))
    if _CACHE["chave"] == chave and _CACHE["prep"] is not None:
        return _CACHE["prep"]
    _CACHE.update(chave=None, prep=None)                 # liberta o anterior antes de construir o novo (memoria)
    algs = sorted(f for f in p.iterdir() if f.name.startswith("algarismos."))
    prep = entradas.preparar_de_bytes((p / "template.pdf").read_bytes(), algs[0].read_bytes() if algs else None,
                                      tpl_nome or "template.pdf", alg_nome or "algarismos", log or (lambda m: None))
    _CACHE.update(chave=chave, prep=prep)
    return prep


def _com_folha(prep, papel: str, margem: str, porfolha: str, marcas: bool = False, picotada: tuple = ()):
    """Template de uma so rifa: aplica a folha escolhida (recalculada aqui, nao atravessa o pickle)."""
    if not escolha_folha.tem_folha(prep.info):
        return prep
    esc = escolha_folha.escolher_folha(prep.info, papel, margem, porfolha, marcas, *picotada)
    return escolha_folha.preparado_com_folha(prep, esc.disp)


def _marca(pasta: str, posicao: str, tamanho: str):
    """O logotipo da sessao (se ha) pronto a embeber, com a posicao e o tamanho pedidos; None se nao ha logotipo."""
    for f in sorted(Path(pasta).glob("logotipo.*")):
        try:
            n = core.pedido.inteiro_ou_nada(str(tamanho))
            return core.marca.ler_logotipo(f.read_bytes(), posicao, core.marca.TAMANHO_PADRAO if n is None else n)
        except core.ErroRifas:
            return None
    return None


def _qr(dados: tuple | None):
    """(base, chave, evento, posicao, tamanho, identificador) -> core.qr.Qr (a chave atravessa o processo so como argumento: nao se regista em lado nenhum)."""
    if not dados:
        return None
    base, chave, evento, posicao, tamanho, identificador = dados
    return core.qr.Qr(base, chave.encode(), evento, posicao, tamanho, identificador)


def _logs(lista: list) -> list:
    return [{"chave": getattr(m, "chave", ""), "params": dict(getattr(m, "params", {}) or {}), "texto": str(m)} for m in lista]


def _descricoes(prep) -> dict:
    """«letra X» / «imagem Y» como o motor as descreve, em CADA lingua (a descricao e calculada com a lingua em vigor)."""
    saida = {}
    for lg in i18n.LINGUAS:
        with i18n.com_lingua(lg):
            saida[lg] = list(prep.descricoes)
    return saida


def analisar(pasta: str, tpl_nome: str, alg_nome: str) -> tuple:
    """Le o template (e os algarismos, se ja ha). ("ok", info, {lingua: descricoes}, logs) | ("alg"|"erro"|"exc", ...)."""
    logs: list = []
    try:
        prep = _preparado(pasta, tpl_nome, alg_nome, logs.append)
        try:                                             # a ficha de encomenda diz se o lote e a cores (PDFium: so aqui)
            prep.info.tem_cor = ficha_encomenda.pdf_tem_cor(prep.fundo)
        except Exception:  # noqa: BLE001 - fica a cores, que e o valor por omissao
            pass
        return ("ok", prep.info, _descricoes(prep), _logs(logs))
    except Exception as e:  # noqa: BLE001 - tudo volta como dados
        r = _erro(e)
        return (*r, _logs(logs))


def previa(pasta: str, tpl_nome: str, alg_nome: str, papel: str, margem: str, porfolha: str,
           inicio: int, fim: int, digitos: int, prefixo: str = "", cor: tuple | None = None, saltar: tuple = (),
           marcas: bool = False, logo_posicao: str = "", logo_tamanho: str = "25", qr: tuple | None = None,
           assinatura: str = "", por_pilha: bool = False, por_ficheiro: int | None = None,
           passo: int = 1, sufixo: str = "", verso: str = "", picotada: tuple = (), barras: bool = False, prefixos: tuple = ()) -> tuple:
    """PDF de 1 pagina (2 com texto no `verso`) com os numeros da 1.a folha: ("ok", bytes, por_pagina, o logotipo ou o QR tapa um numero?) | erro. `prefixo`, `cor`, `saltar`, `passo` e `sufixo`: ver core.series."""
    try:
        prep = _com_folha(_preparado(pasta, tpl_nome, alg_nome), papel, margem, porfolha, marcas, picotada)
        marca, qr_ = _marca(pasta, logo_posicao, logo_tamanho), _qr(qr)
        return ("ok", core.pdf_da_previa(prep, inicio, digitos, fim, prefixo, cor, saltar, marca, qr_, assinatura, prefixos, por_pilha, por_ficheiro, passo, sufixo, verso, barras),
                prep.por_pagina, core.lugares.tapa_numero(prep, marca, qr_, prefixos, sufixo))
    except Exception as e:  # noqa: BLE001
        return _erro(e)


def previa_com_textos(pasta: str, tpl_nome: str, alg_nome: str, campos: tuple, textos: tuple, qr: tuple | None, assinatura: str) -> tuple:
    """#507: a 1.a folha com o texto de cada bilhete, em PNG e so em memoria: ("ok", bytes, por_pagina, o logotipo ou o QR tapa um numero?, um texto tapa alguma coisa?).
    `campos`: (folha, pedido) como em `rotas_textos`; `textos`: os argumentos de `core.textos_bilhete.Textos`."""
    try:
        folha, pedido, logotipo = campos
        prep = _com_folha(_preparado(pasta, tpl_nome, alg_nome), *folha)
        tr = core.Trabalho(saida=Path(), marca=_marca(pasta, *logotipo), qr=_qr(qr), assinatura=assinatura, textos=core.textos_bilhete.Textos(*textos), **pedido)
        cor = core.series.cor_da_serie(tr, 0) or tr.cor_numeros
        pdf = core.pdf_da_previa(prep, tr.inicio, tr.digitos, tr.fim, tr.prefixos[0] if tr.prefixos else "", cor, tr.saltar, tr.marca, tr.qr, assinatura, tr.prefixos,
                                 tr.por_pilha, tr.por_ficheiro, tr.passo, tr.sufixo, tr.verso, tr.barras, tr.textos)
        casas = core.series.largura(tr.digitos, tr.inicio, tr.fim, tr.passo)
        return ("ok", core.motor.png_das_paginas(pdf, 150), prep.por_pagina, core.lugares.tapa_numero(prep, tr.marca, tr.qr, tr.prefixos, tr.sufixo),
                core.motor.textos_tapam(prep, tr, core.textos_bilhete.arranjar(tr.textos, prep.info), tr.qr, casas))
    except Exception as e:  # noqa: BLE001
        return _erro(e)


def galeria_png(desenho: str, textos: core.galeria.Textos, lingua: str, tamanho: str = "grande", dpi: int = 110) -> tuple:
    """O PNG de um desenho da galeria com estes textos, neste tamanho e com os rotulos em `lingua`: ("ok", bytes) | erro (os textos que a letra nao tem, desenho desconhecido)."""
    try:
        pdf = core.galeria.criar_template(desenho, textos, lingua, tamanho)
        return ("ok", core.png_de_pagina(pdf, dpi))
    except Exception as e:  # noqa: BLE001
        return _erro(e)


def precario_png(pedido: dict, lingua: str, dpi: int = 110) -> tuple:
    """O PNG da 1.a pagina de um preçário (o dicionario de `core.precario.de_dict`): (\"ok\", bytes) | erro (letras que o PDF nao tem, linhas a mais, desenho desconhecido)."""
    try:
        with core.i18n.com_lingua(lingua):
            pdf = core.precario.criar_pdf(core.precario.de_dict(pedido, lingua))
        return ("ok", core.png_de_pagina(pdf, dpi))
    except Exception as e:  # noqa: BLE001
        return _erro(e)


def etiquetas_png(pedido: dict, lingua: str, dpi: int = 110) -> tuple:
    """O PNG da 1.a folha das etiquetas de levantamento (o dicionario de `core.etiquetas.de_dict`): (\"ok\", bytes) | erro (letras que o PDF nao tem, zonas ou copias invalidas, demasiadas etiquetas)."""
    try:
        with core.i18n.com_lingua(lingua):
            pdf = core.etiquetas.criar_pdf(core.etiquetas.de_dict(pedido, lingua))
        return ("ok", core.png_de_pagina(pdf, dpi))
    except Exception as e:  # noqa: BLE001
        return _erro(e)


def calendario_png(pedido: dict, lingua: str, dpi: int = 110) -> tuple:
    """O PNG da 1.a pagina de um calendario de atividades (o dicionario de `core.calendario_atividades.de_dict`): ("ok", bytes) | erro (horas, dias ou
    atividades que nao servem, letras que o PDF nao tem, um programa que nao cabe em `MAX_PAGINAS` paginas)."""
    try:
        with core.i18n.com_lingua(lingua):
            pdf = core.calendario_atividades.criar_pdf(core.calendario_atividades.de_dict(pedido, lingua))
        return ("ok", core.png_de_pagina(pdf, dpi))
    except Exception as e:  # noqa: BLE001
        return _erro(e)


def cartaz_png(pedido: dict, lingua: str, imagem: str = "", dpi: int = 110) -> tuple:
    """O PNG do cartaz da festa (o dicionario de `core.cartaz.de_dict`): (\"ok\", bytes) | erro (titulo em falta ou comprido demais, link que nao e
    https://, letras que o PDF nao tem, programa ou linhas livres a mais)."""
    try:
        with core.i18n.com_lingua(lingua):
            c = core.cartaz.de_dict(pedido)
            if imagem:                                   # #517: a imagem para o telemovel tem os pixeis certos, nao os ppp do papel
                return ("ok", core.cartaz.criar_imagem(c, imagem))
            pdf = core.cartaz.criar_pdf(c)
        return ("ok", core.png_de_pagina(pdf, dpi))
    except Exception as e:  # noqa: BLE001
        return _erro(e)


def cartela_png(pedido: dict, lingua: str, dpi: int = 110) -> tuple:
    """O PNG da cartela de 100 numeros (o dicionario de `core.cartela.de_dict`): ("ok", bytes) | erro (texto comprido demais ou com letras que o PDF
    nao tem, preco que nao se percebe)."""
    try:
        return ("ok", core.png_de_pagina(core.cartela.criar_pdf(core.cartela.de_dict(pedido), lingua), dpi))
    except Exception as e:  # noqa: BLE001
        return _erro(e)


def crachas_png(pedido: dict, lingua: str, dpi: int = 80) -> tuple:
    """O PNG da 1.a folha de crachas, certificados ou marcadores (o dicionario de `core.crachas.de_dict`): ("ok", bytes) | erro (lista vazia ou grande
    demais, nomes compridos ou com letras que o PDF nao tem: so os numeros das linhas)."""
    try:
        pdf = core.crachas.criar_pdf(core.crachas.de_dict(pedido), lingua, so_primeira=True)
        return ("ok", core.png_de_pagina(pdf, dpi))
    except Exception as e:  # noqa: BLE001
        return _erro(e)


def organizacao_png(pedido: dict, lingua: str, dpi: int = 80) -> tuple:
    """O PNG da 1.a pagina de uma folha de organizacao (o dicionario de `core.organizacao.de_dict`): ("ok", bytes) | erro (letras que o PDF nao tem)."""
    try:
        return ("ok", core.png_de_pagina(core.organizacao.criar_pdf(core.organizacao.de_dict(pedido), lingua, so_primeira=True), dpi))
    except Exception as e:  # noqa: BLE001
        return _erro(e)


def bingo_png(pedido: dict, lingua: str, dpi: int = 80) -> tuple:
    """O PNG da 1.a folha de cartoes de bingo (o dicionario de `core.bingo.de_dict`): ("ok", bytes) | erro (palavras a menos, codigo que nao e destes cartoes…)."""
    try:
        return ("ok", core.png_de_pagina(core.bingo.criar_pdf(core.bingo.de_dict(pedido), lingua, so_primeira=True), dpi))
    except Exception as e:  # noqa: BLE001
        return _erro(e)


def vale_png(vale: dict, lingua: str, dpi: int = 110) -> tuple:
    """O PNG de um vale de fichas (o dicionario de `core.vales.de_dict`): ("ok", bytes) | erro (letras que a Vera nao tem, quantidade fora dos limites, algarismos que o motor confundiria)."""
    try:
        with core.i18n.com_lingua(lingua):
            pdf = core.vales.criar_template(core.vales.de_dict(vale))
        return ("ok", core.png_de_pagina(pdf, dpi))
    except Exception as e:  # noqa: BLE001
        return _erro(e)


def etiqueta_numerada_png(pedido: dict, lingua: str, dpi: int = 150) -> tuple:
    """O PNG de uma etiqueta numerada (o dicionario de `core.etiquetas.numeradas_de_dict`) e quantas cabem numa A4 com a margem por omissao:
    ("ok", bytes, n, ha sitio para o codigo de barras) | erro (tamanho fora dos limites, texto que nao cabe, letras que nao existem, algarismos que o motor confundiria)."""
    try:
        with core.i18n.com_lingua(lingua):
            desenho, cabem = core.etiquetas.previa_numerada(pedido)
            pdf = core.etiquetas.criar_template_numerada(desenho, amostra=True)
        return ("ok", core.png_de_pagina(pdf, dpi), core.etiquetas.por_folha(desenho.largura, desenho.altura), cabem)
    except Exception as e:  # noqa: BLE001
        return _erro(e)


def editor_png(desenho: dict, dpi: int = 110) -> tuple:
    """O PNG de um desenho do editor de templates: (\"ok\", bytes) | erro (letras que a Vera nao tem, algarismos que o motor confundiria, limites)."""
    try:
        pdf = core.editor.criar_template(core.editor.de_dict(desenho))
        return ("ok", core.png_de_pagina(pdf, dpi))
    except Exception as e:  # noqa: BLE001
        return _erro(e)


def png(pdf: str, todas: bool = False, dpi: int = 150) -> tuple:
    """A 1.a pagina de um PDF (ou `todas`, umas por baixo das outras: a previa com verso) como PNG (para os browsers que nao mostram PDFs, como o Chrome do Android): (\"ok\", bytes) | erro."""
    try:
        return ("ok", (core.motor.png_das_paginas if todas else core.motor.png_de_pagina)(Path(pdf), dpi))
    except Exception as e:  # noqa: BLE001
        return _erro(e)


class Bandeira:
    """Imita threading.Event para o motor (que so usa `is_set`): ha uma bandeira se o ficheiro existe."""

    def __init__(self, caminho: Path):
        self.caminho = caminho

    def is_set(self) -> bool:
        return self.caminho.exists()


class _Progresso:
    """Escreve `progresso.json` (feitas, total, registo) no maximo 4 vezes por segundo, de forma atomica."""

    def __init__(self, caminho: Path):
        self.caminho, self.feitas, self.total, self.linhas, self._ultimo = caminho, 0, 0, [], 0.0

    def _escrever(self) -> None:
        self._ultimo = time.monotonic()
        tmp = self.caminho.with_suffix(".tmp")
        try:
            tmp.write_text(json.dumps({"feitas": self.feitas, "total": self.total, "registo": self.linhas}, ensure_ascii=False), encoding="utf-8")
        except OSError:
            return                                       # o progresso e so informativo: nunca derruba a geracao
        for _ in range(5):
            try:
                os.replace(tmp, self.caminho)
                return
            except OSError:                              # Windows: o servidor esta a ler o ficheiro nesse instante
                time.sleep(0.02)

    def passo(self, feitas: int, total: int) -> None:
        self.feitas, self.total = feitas, total
        if time.monotonic() - self._ultimo >= 0.25:
            self._escrever()

    def log(self, m) -> None:
        self.linhas.extend(_logs([m]))
        self._escrever()

    def fechar(self) -> None:
        self._escrever()


class _SemProgresso:
    """O `_Progresso` de um pedido com nomes: nao escreve nada."""

    def passo(self, feitas: int, total: int) -> None:
        pass

    def log(self, m) -> None:
        pass

    def fechar(self) -> None:
        pass


def gerar(pasta: str, tpl_nome: str, alg_nome: str, nome: str, inicio: int, fim: int, por_ficheiro: int | None,
          digitos: int, papel: str, margem: str, porfolha: str, prefixos: tuple = (), saltar: tuple = (),
          cor_por_serie: bool = False, marcas: bool = False, logo_posicao: str = "", logo_tamanho: str = "25",
          cor_numeros: tuple | None = None, qr: tuple | None = None, assinatura: str = "", por_pilha: bool = False,
          passo: int = 1, sufixo: str = "", verso: str = "", picotada: tuple = (), barras: bool = False, textos: tuple | None = None) -> tuple:
    """Gera os PDFs para `<pasta>/saida`. ("ok", [Resultado]) | ("cancelado",) | erro. O registo vai para `progresso.json`.
    Com `textos` (#507: os argumentos de `core.textos_bilhete.Textos`, dados pessoais) nada se escreve em disco: os PDFs vem em `Resultado.dados`."""
    p = Path(pasta)
    prog = _Progresso(p / PROGRESSO) if textos is None else _SemProgresso()
    try:
        prep = _com_folha(_preparado(pasta, tpl_nome, alg_nome), papel, margem, porfolha, marcas, picotada)
        tr = core.Trabalho(saida=p / "saida", nome=nome, inicio=inicio, fim=fim, por_ficheiro=por_ficheiro, digitos=digitos,
                           prefixos=prefixos, saltar=saltar, cor_por_serie=cor_por_serie, cor_numeros=cor_numeros,
                           marca=_marca(pasta, logo_posicao, logo_tamanho), qr=_qr(qr), assinatura=assinatura, por_pilha=por_pilha,
                           passo=passo, sufixo=sufixo, verso=verso, barras=barras, textos=core.textos_bilhete.Textos(*textos) if textos else None)
        if textos and len(core.series.planear_partes(tr, prep.por_pagina)) * len(prep.fundo) > MAX_EM_MEMORIA_MB * 1024 * 1024:       # cada ficheiro leva o seu modelo
            raise core.ErroRifas("web_demasiado_grande", mb=MAX_EM_MEMORIA_MB)
        res = core.gerar(tr, prep, prog.log, prog.passo, Bandeira(p / CANCELAR), em_memoria=textos is not None)
        return ("ok", res)
    except Exception as e:  # noqa: BLE001
        return _erro(e)
    finally:
        prog.fechar()


def tamanho_do_pedido(_pasta: str, _tpl_nome: str, _alg_nome: str, _nome: str, inicio: int, fim: int, por_ficheiro: int | None = None,
                      _digitos: int = 4, _papel: str = "", _margem: str = "", _porfolha: str = "", prefixos: tuple = (), saltar: tuple = (),
                      _cor_por_serie: bool = False, _marcas: bool = False, _logo_posicao: str = "", _logo_tamanho: str = "", _cor_numeros: tuple | None = None,
                      _qr: tuple | None = None, _assinatura: str = "", _por_pilha: bool = False, passo: int = 1, _sufixo: str = "", _verso: str = "", _picotada: tuple = (), _barras: bool = False,
                      _textos: tuple | None = None) -> tuple[int, bool]:
    """(quantos numeros sao, se saem em varios ficheiros) de um pedido com os argumentos de `gerar`. Conta as series, os numeros saltados e o passo com
    `core.series.contar`, a mesma conta do limite de numeros (issue #420). Corre no servidor: nao toca no motor."""
    numeros = core.series.contar(core.Trabalho(saida=Path(), inicio=inicio, fim=fim, prefixos=prefixos, saltar=saltar, passo=passo))
    series = max(1, len(prefixos))                       # cada serie tem os seus ficheiros, mesmo com «um so PDF»
    return numeros, series > 1 or (por_ficheiro is not None and por_ficheiro < numeros)


def _iniciar() -> None:
    """Corre uma vez ao arrancar o processo: o resto das importacoes (PIL, pypdfium2) faz-se ja aqui, nao no 1.o pedido."""
    from core import motor  # noqa: F401


def aquecer() -> str:
    return "pronto"


# ====================================================================== no servidor
class Motor:
    """O processo de trabalho visto do servidor (asyncio). Uma geracao de cada vez; analisar/pre-visualizar de outra sessao
    enquanto se gera recebem logo `web_ocupado` em vez de ficarem presos atras dela."""

    MAX_PENDENTES = 4                 # pedidos curtos em fila para o motor (acima disto: ocupado)
    LIMITE_RECICLAGEM = 5000          # numeros: acima disto, reciclar o processo no fim (issue #232 — o alocador do
                                       # Python/C nao devolve ao SO a memoria de um pico grande; sem isto, o processo
                                       # unico do ProcessPoolExecutor(1) fica cada vez mais pesado sem nenhum deploy novo)

    def __init__(self, tempo_maximo_s: float | None = None):
        self._pool: ProcessPoolExecutor | None = None
        self.geracao: str | None = None            # sessao que esta a gerar
        self.tempo_maximo_s = tempo_maximo_s
        self._pendentes = 0
        self.ao_falhar = None                     # (id, classe, sitio) de cada excecao inesperada no processo (`Servico` liga-o a observabilidade)
        self.reinicios = 0                        # quantas vezes o processo foi morto e recriado, contando com as reciclagens
        self.reciclagens = 0                      # dessas, quantas foram de proposito, depois de um lote grande (`gerar`)

    # -- processo
    def _novo(self) -> ProcessPoolExecutor:
        return ProcessPoolExecutor(max_workers=1, mp_context=multiprocessing.get_context("spawn"), initializer=_iniciar)

    @property
    def pool(self) -> ProcessPoolExecutor:
        if self._pool is None:
            self._pool = self._novo()
        return self._pool

    @property
    def avarias(self) -> int:
        """Os reinicios que ninguem planeou (memoria, tempo excedido, cancelamento): os que o painel e os alertas contam."""
        return self.reinicios - self.reciclagens

    def reiniciar(self) -> None:
        """Mata o processo (OOM, tempo excedido, bloqueado) e deixa que o proximo pedido crie outro."""
        pool, self._pool = self._pool, None
        if pool is None:
            return
        self.reinicios += 1
        for proc in list(getattr(pool, "_processes", {}).values()):
            try:
                proc.kill()
            except Exception:  # noqa: BLE001
                pass
        pool.shutdown(wait=False, cancel_futures=True)

    def parar(self) -> None:
        self.reiniciar()

    async def aquecer(self) -> None:
        await asyncio.get_running_loop().run_in_executor(self.pool, aquecer)

    async def _correr(self, fn, *args, tempo: float | None = None):
        loop = asyncio.get_running_loop()
        try:
            r = await asyncio.wait_for(loop.run_in_executor(self.pool, fn, *args), tempo)
        except asyncio.TimeoutError:
            self.reiniciar()
            raise
        except BrokenProcessPool:
            self.reiniciar()
            raise
        if self.ao_falhar is not None and isinstance(r, tuple) and r[0] == "exc":
            self.ao_falhar(*r[1:4])
        return r

    # -- pedidos curtos
    async def curto(self, fn, *args):
        """Analisar/pre-visualizar: nao se espera atras de uma geracao nem de uma fila grande."""
        if self.geracao is not None or self._pendentes >= self.MAX_PENDENTES:
            raise Ocupado()
        self._pendentes += 1
        try:
            return await self._correr(fn, *args, tempo=TEMPO_CURTO_S)
        finally:
            self._pendentes -= 1

    # -- geracao
    def reservar(self, sessao: str) -> bool:
        """Fica com a vez de gerar (sincrono: duas pessoas nunca passam ao mesmo tempo). False se ja ha uma geracao."""
        if self.geracao is not None:
            return False
        self.geracao = sessao
        return True

    async def gerar(self, sessao: str, *args):
        """Corre a geracao de quem a reservou e liberta a vez no fim. Reinicia o processo depois de um lote grande
        (`LIMITE_RECICLAGEM`): a geracao seguinte paga de novo o `preparar()` (~1 s), mas a memoria retida pelo pico
        volta ao sistema operativo em vez de se acumular lote apos lote sem nenhum deploy novo (issue #232)."""
        try:
            return await self._correr(gerar, *args, tempo=self.tempo_maximo_s)
        finally:
            self.geracao = None
            if len(args) > 5 and tamanho_do_pedido(*args)[0] >= self.LIMITE_RECICLAGEM:
                antes = self.reinicios
                self.reiniciar()
                self.reciclagens += self.reinicios - antes
