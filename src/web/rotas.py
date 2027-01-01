"""A API das sessoes: carregar o template e os algarismos, calcular o formulario, pre-visualizar, gerar, cancelar, descarregar, limpar.

O servico e publico (sem palavra-passe): cada rota pesada passa pelos limites (tamanho, pedidos por IP, uma geracao de cada vez).
Os textos que o utilizador le saem na lingua do pedido (cabecalho `X-Lingua`, senao o `Accept-Language` do browser).
"""
from __future__ import annotations

import asyncio
import shutil
import time
import urllib.parse
from concurrent.futures import ThreadPoolExecutor
from concurrent.futures.process import BrokenProcessPool
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Literal

import core
from core import entradas, ficha_encomenda, i18n, pedido, saida
from core.armazenamento import ArmazenamentoCheio
from fastapi import APIRouter, Depends, Request, Response
from fastapi.responses import FileResponse, StreamingResponse

from . import VERSAO, config, seo, trabalhos
from .limites import Limitador, ler_corpo
from .manter_acordado import EstadoAcordado
from .metricas import Metricas, campanha_limpa, categoria_de_origem, classe_do_ecra, dispositivo, familia, modelo_limpo, pais_do_cabecalho
from . import github_issues
from .observabilidade import Observabilidade
from .opiniao import POR_IP_E_HORA, LimiteHorario
from .alertas import EstadoAlertas
from .copia import EstadoCopia
from .indexnow import EstadoIndexNow
from .relatorio import EstadoRelatorio
from .modelos import Calculo, Campos, CamposCalculo, Desempenho, Ecra, ErroApi, ErroCliente, Sessao, TrabalhoEstado
from .sessoes import (Geracao, SessaoEstado, Sessoes, calcular, folha_dos_campos, ler_progresso, texto_de_erro,
                      trabalho_dos_campos, vista, _trabalho)
from .sistema import Observador
from .trabalhos import CANCELAR, PROGRESSO, Motor, Ocupado


MAX_DESENHOS = 4                  # desenhos neste processo, contando com o que esta a correr (acima disto: ocupado)


@dataclass
class Servico:
    sessoes: Sessoes
    motor: Motor
    limitador: Limitador
    metricas: Metricas = field(default_factory=Metricas)           # contagens para o painel de administracao (sem dados pessoais)
    observador: Observador | None = None
    acordado: EstadoAcordado = field(default_factory=EstadoAcordado)       # o anti-sono (ver manter_acordado.py)
    partilhas: object | None = None                                         # `partilhas.Partilhas` (desenhos do editor partilhados por ligacao): so com DATABASE_URL
    chaves: object | None = None                                            # `chaves_api.Chaves`: as chaves da API publica v1 (Postgres, ou SQLite local)
    guardados_codigo: object | None = None                                  # `guardados_codigo.GuardadosCodigo`: codigos de "Os meus guardados" (Postgres, ou SQLite local)
    seo: object | None = None                                               # `seo_bd.SeoBd`: os textos de SEO editados no painel (Postgres, ou SQLite local)
    obs: Observabilidade = field(default_factory=lambda: Observabilidade(versao=VERSAO))   # registo estruturado e livro de erros (observabilidade.py)
    comentarios: object | None = None                                       # `opiniao.Comentarios`: os comentarios dos visitantes (Postgres, ou SQLite local)
    limite_comentarios_ip: LimiteHorario = field(default_factory=lambda: LimiteHorario(POR_IP_E_HORA))   # comentarios por IP e hora, so em memoria
    limite_problemas_ip: LimiteHorario = field(default_factory=lambda: LimiteHorario(3))        # problemas reportados por IP e hora
    limite_problemas_total: LimiteHorario = field(default_factory=lambda: LimiteHorario(20))    # e no site todo
    limite_gravacoes_ip: LimiteHorario = field(default_factory=lambda: LimiteHorario(40))       # codigos e ligacoes guardados por IP e hora
    limite_gravacoes_total: LimiteHorario = field(default_factory=lambda: LimiteHorario(600))   # e no site todo
    limite_chaves_ip: LimiteHorario = field(default_factory=lambda: LimiteHorario(5))           # pedidos de chave da API por IP e hora
    limite_chaves_total: LimiteHorario = field(default_factory=lambda: LimiteHorario(30))       # e no site todo
    relatorios: object | None = None                                        # `relatorio.RelatoriosEnviados`: os dias cujo relatorio diario ja foi enviado
    historico: object | None = None                                         # `historico.HistoricoDiario`: uma linha-resumo por dia, para sempre
    alertas: object | None = None                                           # `alertas.AlertasEnviados`: quando se avisou de cada condicao
    estado_alertas: object = field(default_factory=EstadoAlertas)
    auditoria: object | None = None                                         # `auditoria.Auditoria`: o registo permanente das acoes do painel
    objetivos: object | None = None                                         # `objetivos.Objetivos`: as metas diarias do dono
    estado_copia: object = field(default_factory=EstadoCopia)               # a copia de seguranca semanal (copia.py): o que ja se decidiu e o ultimo erro
    estado_relatorio: object = field(default_factory=EstadoRelatorio)       # o ultimo erro e a proxima tentativa do envio
    estado_indexnow: object = field(default_factory=EstadoIndexNow)         # o aviso do IndexNow a cada versao (indexnow.py)
    criar_issue: object = github_issues.criar_issue                         # troca-se nos testes: nunca se chama o GitHub a sério

    def __post_init__(self) -> None:
        if self.observador is None:
            self.observador = Observador(self.sessoes.armazem.raiz)
        self.metricas.observar = self.obs.evento
        self._desenhos, self._desenhos_pendentes = ThreadPoolExecutor(1, thread_name_prefix="desenhos"), 0
        self.motor.ao_falhar = self.obs.excecao_do_motor

    async def desenhar(self, lg: str, fn, *args):
        """Corre `fn(*args)` fora do ciclo do servidor, uma de cada vez: o que abre imagens ou desenha PDFs neste processo.
        Com a fila cheia (`MAX_DESENHOS`) responde logo «ocupado»."""
        if self._desenhos_pendentes >= MAX_DESENHOS:
            raise _busy(lg)
        self._desenhos_pendentes += 1
        try:
            return await asyncio.get_running_loop().run_in_executor(self._desenhos, fn, *args)
        finally:
            self._desenhos_pendentes -= 1

    def parar(self) -> None:
        self.motor.parar()
        self._desenhos.shutdown(wait=False, cancel_futures=True)


router = APIRouter(prefix="/api/sessoes", tags=["sessoes"])
# os ids de `temas.ts`: o que o cliente diz (X-Visual) so entra nas metricas se estiver aqui
_VISUALS = frozenset({"premiado", "quermesse", "arcade", "brutalista", "risografia", "janela98", "gala", "natal", "matrix", "halloween", "praia", "jornal", "terminal", "circo"})


# ------------------------------------------------------------------ dependencias
def service(request: Request) -> Servico:
    return request.app.state.servico


def language(request: Request) -> str:
    """A lingua do pedido: `X-Lingua` (a que o utilizador escolheu), senao a do browser, senao ingles."""
    escolhida = request.headers.get("x-lingua", "")
    return escolhida if escolhida in i18n.LINGUAS else i18n.lingua_de_accept_language(request.headers.get("accept-language"))


def _ip(request: Request) -> str:
    return request.client.host if request.client else "?"


def _rate_limiter(categoria: str, maximo):
    def verificar(request: Request, serv: Servico = Depends(service)) -> None:
        if not serv.limitador.permitir(_ip(request), categoria, maximo()):
            serv.metricas.evento("limite", categoria)
            raise ErroApi(429, i18n.traduzir("web_muitos_pedidos", language(request)), "aviso")
    return verificar


heavy = _rate_limiter("pesado", config.pedidos_pesados_por_min)       # uploads, pre-visualizar, gerar
light = _rate_limiter("leve", config.pedidos_leves_por_min)             # calculos do formulario, cancelar...
csp = _rate_limiter("csp", lambda: 60)                                 # balde proprio: uma pagina com muitas violacoes nao gasta o «light» do formulario
erro_cliente = _rate_limiter("erro_cliente", lambda: 10)                # balde proprio: tres por separador chegam e sobram


def limitar_gravacoes(serv: Servico, request: Request, lg: str) -> None:
    """O que fica 90 dias na base de dados (codigos dos guardados, ligacoes partilhadas): teto por IP e do site todo, por hora, so em memoria."""
    if not serv.limite_gravacoes_ip.permitir(_ip(request)) or not serv.limite_gravacoes_total.permitir("*"):
        serv.metricas.evento("limite", "gravacoes")
        raise ErroApi(429, i18n.traduzir("web_erro_envios", lg), "aviso")


def _busy(lg: str) -> ErroApi:
    return ErroApi(503, i18n.traduzir("web_ocupado", lg), "aviso")


def _session(serv: Servico, id_: str) -> tuple:
    """(SessaoEstado, pasta). 404 se nao existe (o frontend cria outra: um reinicio do servidor apaga as sessoes)."""
    try:
        s = serv.sessoes.obter(id_)
    except ValueError:
        s = None
    if s is None:
        raise ErroApi(404, "Sessão expirada", "erro")
    return s, serv.sessoes.pasta(s)


def _raise_error(r: tuple, lg: str) -> None:
    """Um erro do worker -> ErroApi (as regras do motor sao «aviso»: o utilizador pode corrigir; o resto e «erro»)."""
    tipo = "aviso" if r[0] in ("erro", "alg") else "erro"
    raise ErroApi(422 if tipo == "aviso" else 500, texto_de_erro(r, lg), tipo)


def _client_filename(request: Request) -> str:
    """O nome que o browser diz (cabecalho X-Nome, codificado). So serve para mostrar: nunca se usa como caminho."""
    nome = urllib.parse.unquote(request.headers.get("x-nome", ""))[:200]
    return "".join(c for c in nome if c.isprintable()).strip()


def _clear_preview(s: SessaoEstado, pasta: Path) -> None:
    s.previa_titulo = None
    (pasta / "previa.pdf").unlink(missing_ok=True)


def _livre(serv: Servico, s: SessaoEstado, lg: str) -> None:
    """Confirma que se pode mexer nos ficheiros da sessao: ainda existe e nao esta a gerar. Volta a chamar-se depois de cada espera."""
    if serv.sessoes.obter(s.id) is not s:
        raise ErroApi(404, "Sessão expirada", "erro")
    if s.a_correr:
        raise _busy(lg)


@dataclass
class Novo:
    """Um ficheiro que vem para a sessao: os bytes, o nome a mostrar e o tipo REAL (`entradas.detetar_tipo`)."""
    dados: bytes
    nome: str
    tipo: str = "pdf"


async def trocar_ficheiros(serv: Servico, s: SessaoEstado, lg: str, template: Novo | None = None, algarismos: Novo | None = None,
                           pode: Callable[[], None] = lambda: None) -> None:
    """A unica maneira de mudar o template e os algarismos de uma sessao: analisa-os a parte e so depois troca os ficheiros, os nomes e a analise,
    tudo de uma vez. Se o motor estiver ocupado (503) ou alguma coisa falhar, a sessao fica como estava. `pode` levanta um erro se ha outra razao para nao mexer."""
    async with s.troca:                                      # duas trocas ao mesmo tempo: a segunda ve o que a primeira deixou
        _livre(serv, s, lg)
        pode()
        pasta = serv.sessoes.pasta(s)
        novos, manter = {}, []
        if template is not None:
            novos["template.pdf"] = template.dados
        elif (pasta / "template.pdf").is_file():
            manter.append("template.pdf")
        if algarismos is not None:
            novos[f"algarismos.{algarismos.tipo}"] = algarismos.dados
        else:
            manter += [n for n in serv.sessoes.armazem.listar(s.id) if n.startswith("algarismos.")]
        tpl_nome = template.nome if template is not None else s.tpl_nome
        alg_nome = algarismos.nome if algarismos is not None else s.alg_nome
        analise = s.analise
        try:
            with serv.sessoes.armazem.troca(s.id, novos, manter) as troca:
                if template is not None or manter:           # so algarismos: ainda nao ha nada para ler
                    analise = await _analyze(serv, troca.pasta, tpl_nome, alg_nome, lg)
                    _livre(serv, s, lg)                      # enquanto se esperava pode ter comecado uma geracao, ou a sessao ter sido apagada
                    pode()
                troca.aplicar()                              # daqui ate ao fim nao ha nenhuma espera: ninguem ve metade da troca
        except ArmazenamentoCheio:
            raise _cheio(lg) from None
        s.tpl_nome, s.alg_nome, s.analise = tpl_nome, alg_nome, analise
        if algarismos is not None:
            s.alg_erro = None
        _clear_preview(s, pasta)
        s.gerar = Geracao()


def contar_ficheiros(serv: Servico, s: SessaoEstado, template: bytes | None = None, algarismos: bytes | None = None) -> None:
    """Regista nas metricas os ficheiros que acabaram de entrar na sessao e os passos do funil a que ela chegou: so o resultado da analise e o tamanho.
    Chama-se nas rotas do site DEPOIS de `trocar_ficheiros`, e nunca la dentro: a API v1 tambem a usa e tem as contagens dela."""
    estado = s.analise[0] if s.analise else None
    if template is not None:
        serv.metricas.evento("template", "ok" if estado in ("ok", "alg") else estado or "erro", v2=len(template) / 1024)   # «alg»: o template esta bem, faltam os algarismos
    if algarismos is not None:
        serv.metricas.evento("algarismos", estado or "ok", v2=len(algarismos) / 1024)
    if estado in ("ok", "alg") and s.passo_funil("upload_concluido"):
        serv.metricas.evento("funil", "upload_concluido")
    if estado == "ok" and s.passo_funil("algarismos_concluido"):
        serv.metricas.evento("funil", "algarismos_concluido")


async def _analyze(serv: Servico, pasta: Path, tpl_nome: str, alg_nome: str, lg: str) -> tuple:
    """Le o template (e os algarismos) de `pasta` no processo do motor."""
    return await _pedir_ao_motor(serv, lg, trabalhos.analisar, str(pasta), tpl_nome, alg_nome)


async def _pedir_ao_motor(serv: Servico, lg: str, fn, *args) -> tuple:
    """Um pedido curto ao motor: o que `fn` devolveu, mesmo que seja um erro dela. Ocupado: 503; passou do tempo ou morreu: 500."""
    try:
        return await serv.motor.curto(fn, *args)
    except Ocupado:
        raise _busy(lg) from None
    except (asyncio.TimeoutError, BrokenProcessPool) as e:
        raise ErroApi(500, i18n.traduzir("erro_inesperado", lg, erro=_reason(e, lg)), "erro") from None


async def pedir_imagem(serv: Servico, lg: str, fn, *args) -> tuple:
    """Uma imagem desenhada no processo do motor: ("ok", bytes, ...). Um erro de `fn` sai como `ErroApi`, como em `_raise_error`."""
    r = await _pedir_ao_motor(serv, lg, fn, *args)
    if r[0] != "ok":
        _raise_error(r, lg)
    return r


def _falha_do_motor(e: BaseException, minutos: int) -> tuple:
    """O motor passou do tempo ou morreu: ("motor", etiqueta das metricas, chave da mensagem, parametros). So para `TimeoutError` e `BrokenProcessPool`."""
    if isinstance(e, asyncio.TimeoutError):
        return ("motor", "tempo", "web_motor_tempo", {"n": minutos})
    return ("motor", "motor", "web_motor_interrompido", {})


def _reason(e: BaseException, lg: str) -> str:
    """Porque falhou um pedido curto ao motor, na lingua do pedido."""
    _, _, chave, params = _falha_do_motor(e, trabalhos.TEMPO_CURTO_S // 60)
    return i18n.traduzir(chave, lg, **params)


def base_indisponivel(lg: str) -> ErroApi:
    """A base de dados falhou ao guardar ou abrir uma ligacao ou um codigo (issue #421). A excecao nao se mostra nem se regista: pode trazer o endereco da base."""
    return ErroApi(503, i18n.traduzir("web_base_indisponivel", lg), "erro")


def _cheio(lg: str) -> ErroApi:
    return ErroApi(413, i18n.traduzir("web_demasiado_grande", lg, mb=config.limite_sessao_mb()), "aviso")


def _save(serv: Servico, s: SessaoEstado, nome: str, dados: bytes, lg: str) -> None:
    try:
        serv.sessoes.armazem.guardar(s.id, nome, dados)
    except ArmazenamentoCheio:
        raise _cheio(lg) from None


# ------------------------------------------------------------------ sessao
@router.post("", response_model=Sessao, status_code=201, dependencies=[Depends(light)])
def create(request: Request, serv: Servico = Depends(service), lg: str = Depends(language)) -> Sessao:
    s = serv.sessoes.criar(_ip(request))
    if s is None:
        serv.metricas.evento("limite", "sessoes")
        raise ErroApi(503, i18n.traduzir("web_servidor_cheio", lg), "aviso")
    visual = request.headers.get("x-visual", "")
    classe = dispositivo(request.headers.get("user-agent", ""))
    serv.metricas.evento("sessao", lg, visual if visual in _VISUALS else "outro", classe)
    if classe != "robo":                                     # os robos nao sao publico. «pessoa» so distingue estas linhas das antigas, que os incluiam: a classe do aparelho nao se junta ao pais
        serv.metricas.evento("pais", pais_do_cabecalho(request.headers.get("cf-ipcountry")), c="pessoa")       # so o codigo do pais (a rede do alojamento deduz-o do IP; o IP nao se guarda)
    return vista(s, lg, serv.sessoes.pasta(s))


@router.get("/{id_}", response_model=Sessao)
def get(id_: str, desde: int = 0, serv: Servico = Depends(service), lg: str = Depends(language)) -> Sessao:
    s, pasta = _session(serv, id_)
    return vista(s, lg, pasta, max(0, desde))


@router.delete("/{id_}", status_code=204, dependencies=[Depends(light)])
def delete(id_: str, serv: Servico = Depends(service)) -> Response:
    """«Limpar tudo»: apaga os ficheiros e o estado (e para a geracao, se ha uma a correr)."""
    try:
        s = serv.sessoes.obter(id_)
    except ValueError:
        s = None
    if s is not None:
        if s.a_correr and serv.motor.geracao == s.id:
            serv.motor.reiniciar()                          # o processo esta a gerar para esta sessao: matar e recriar
        serv.sessoes.apagar(id_)
    return Response(status_code=204)


# ------------------------------------------------------------------ uploads (corpo em bruto, sem multipart: o teto aplica-se ao fluxo)
@router.put("/{id_}/template", response_model=Sessao, dependencies=[Depends(heavy)])
async def upload_template(id_: str, request: Request, serv: Servico = Depends(service), lg: str = Depends(language)) -> Sessao:
    s, pasta = _session(serv, id_)
    if s.a_correr:
        raise _busy(lg)
    dados = await ler_corpo(request, config.limite_upload_mb() * 1024 * 1024, i18n.traduzir("web_demasiado_grande", lg, mb=config.limite_upload_mb()))
    nome = _client_filename(request) or "template.pdf"
    if entradas.detetar_tipo(dados) != "pdf":                # o tipo REAL, pelos bytes (o nome do cliente nao conta)
        async with s.troca:
            _livre(serv, s, lg)
            _clear_preview(s, pasta)
            s.gerar = Geracao()
            for antigo in pasta.glob("template.*"):
                antigo.unlink(missing_ok=True)
            s.tpl_nome, s.analise = nome, ("erro", "err_abrir_template", {"erro": f"«{nome}»"}, [])
        serv.metricas.evento("template", "tipo_invalido")
        return vista(s, lg, pasta)
    await trocar_ficheiros(serv, s, lg, template=Novo(dados, nome))
    contar_ficheiros(serv, s, template=dados)
    return vista(s, lg, pasta)


@router.put("/{id_}/algarismos", response_model=Sessao, dependencies=[Depends(heavy)])
async def upload_digits(id_: str, request: Request, serv: Servico = Depends(service), lg: str = Depends(language)) -> Sessao:
    s, pasta = _session(serv, id_)
    if s.a_correr:
        raise _busy(lg)
    dados = await ler_corpo(request, config.limite_upload_mb() * 1024 * 1024, i18n.traduzir("web_demasiado_grande", lg, mb=config.limite_upload_mb()))
    nome = _client_filename(request) or "algarismos"
    tipo = entradas.detetar_tipo(dados)
    if tipo is None:
        _livre(serv, s, lg)
        s.alg_erro = ("erro", "err_formato", {}, nome)
        serv.metricas.evento("algarismos", "tipo_invalido")
        return vista(s, lg, pasta)
    await trocar_ficheiros(serv, s, lg, algarismos=Novo(dados, nome, tipo))
    contar_ficheiros(serv, s, algarismos=dados)
    return vista(s, lg, pasta)


@router.put("/{id_}/logotipo", response_model=Sessao, dependencies=[Depends(heavy)])
async def upload_logo(id_: str, request: Request, serv: Servico = Depends(service), lg: str = Depends(language)) -> Sessao:
    """O logotipo da marca propria (PNG ou JPG, ate 2 MB): valida-se (tipo real, tamanho, imagem inteira) antes de se guardar."""
    s, pasta = _session(serv, id_)
    if s.a_correr:
        raise _busy(lg)
    aviso = i18n.traduzir("err_logotipo", lg, mb=core.marca.MAX_MB)
    dados = await ler_corpo(request, core.marca.MAX_MB * 1024 * 1024, aviso)
    try:
        await serv.desenhar(lg, core.marca.ler_logotipo, dados)
    except core.ErroRifas as e:
        serv.metricas.evento("logotipo", "invalido")
        raise ErroApi(422, e.em(lg), "aviso") from None
    _livre(serv, s, lg)
    ficheiro = f"logotipo.{entradas.detetar_tipo(dados)}"
    _save(serv, s, ficheiro, dados, lg)
    for antigo in pasta.glob("logotipo.*"):
        if antigo.name != ficheiro:
            antigo.unlink(missing_ok=True)
    s.logo_nome = _client_filename(request) or "logotipo"
    _clear_preview(s, pasta)
    serv.metricas.evento("logotipo", "ok", v2=len(dados) / 1024)
    return vista(s, lg, pasta)


@router.delete("/{id_}/logotipo", response_model=Sessao, dependencies=[Depends(light)])
def remove_logo(id_: str, serv: Servico = Depends(service), lg: str = Depends(language)) -> Sessao:
    s, pasta = _session(serv, id_)
    if s.a_correr:
        raise _busy(lg)
    for antigo in pasta.glob("logotipo.*"):
        antigo.unlink(missing_ok=True)
    s.logo_nome = ""
    _clear_preview(s, pasta)
    return vista(s, lg, pasta)


def _inline_pdf(caminho: Path) -> FileResponse:
    """Para o visor do browser: inline, sem cache, sem adivinhar o tipo."""
    return FileResponse(caminho, media_type=saida.MEDIA_PDF,
                        headers={"Content-Disposition": "inline", "Cache-Control": "no-store", "X-Content-Type-Options": "nosniff"})


@router.get("/{id_}/modelo.pdf")
def template_pdf(id_: str, serv: Servico = Depends(service)) -> FileResponse:
    s, pasta = _session(serv, id_)
    if not (pasta / "template.pdf").is_file():
        raise ErroApi(404, "Sem modelo", "erro")
    return _inline_pdf(pasta / "template.pdf")


@router.get("/{id_}/ficheiro/{qual}", dependencies=[Depends(light)], response_class=FileResponse, responses={204: {"description": "A sessão não tem este ficheiro"}})
def session_file(id_: str, qual: Literal["template", "algarismos"], serv: Servico = Depends(service)) -> Response:
    """O template ou os algarismos da propria sessao, tal como la estao, para «Os meus guardados» os guardar no browser de quem os carregou.
    204 se nao ha nenhum ou se o motor nao o conseguiu ler. Nao fica nada guardado a mais: acabada a sessao, acabam os ficheiros."""
    s, pasta = _session(serv, id_)
    if qual == "template":
        serve, nome = s.info is not None, s.tpl_nome
    else:
        serve, nome = s.analise is None or s.analise[0] != "alg", s.alg_nome
    ficheiro = next(iter(sorted(pasta.glob("template.pdf" if qual == "template" else "algarismos.*"))), None)
    if ficheiro is None or not serve:
        return Response(status_code=204, headers={"Cache-Control": "no-store"})
    tipo = {".pdf": saida.MEDIA_PDF, ".png": "image/png"}.get(ficheiro.suffix, "image/jpeg")
    return FileResponse(ficheiro, media_type=tipo, headers={"Content-Disposition": _download_header(nome), "Cache-Control": "no-store",
                                                             "X-Content-Type-Options": "nosniff"})


@router.get("/{id_}/previa.pdf")
def preview_pdf(id_: str, serv: Servico = Depends(service)) -> FileResponse:
    s, pasta = _session(serv, id_)
    if not (pasta / "previa.pdf").is_file():
        raise ErroApi(404, "Sem pré-visualização", "erro")
    return _inline_pdf(pasta / "previa.pdf")


async def _png(serv: Servico, pdf: Path, lg: str, todas: bool = False) -> FileResponse:
    """O PNG da 1.a pagina de `pdf`, ou de `todas` (cache ao lado do PDF: so se refaz se o PDF mudou)."""
    cache = pdf.with_suffix(".png")
    data = pdf.stat().st_mtime_ns
    if not (cache.is_file() and cache.stat().st_mtime_ns >= data):
        r = await pedir_imagem(serv, lg, trabalhos.png, str(pdf), todas, 150)
        if not pdf.is_file() or pdf.stat().st_mtime_ns != data:      # o PDF mudou enquanto se desenhava: este PNG e do anterior
            raise _busy(lg)
        cache.write_bytes(r[1])
    return FileResponse(cache, media_type="image/png", headers={"Cache-Control": "no-store", "X-Content-Type-Options": "nosniff"})


@router.get("/{id_}/modelo.png")
async def template_png(id_: str, serv: Servico = Depends(service), lg: str = Depends(language)) -> FileResponse:
    s, pasta = _session(serv, id_)
    if not (pasta / "template.pdf").is_file():
        raise ErroApi(404, "Sem modelo", "erro")
    return await _png(serv, pasta / "template.pdf", lg)


@router.get("/{id_}/previa.png")
async def preview_png(id_: str, serv: Servico = Depends(service), lg: str = Depends(language)) -> FileResponse:
    s, pasta = _session(serv, id_)
    if not (pasta / "previa.pdf").is_file():
        raise ErroApi(404, "Sem pré-visualização", "erro")
    return await _png(serv, pasta / "previa.pdf", lg, True)


# ------------------------------------------------------------------ formulario
@router.post("/{id_}/calcular", response_model=Calculo, dependencies=[Depends(light)])
def calculate_form(id_: str, campos: CamposCalculo, serv: Servico = Depends(service), lg: str = Depends(language)) -> Calculo:
    """O painel da folha e o resumo do pedido (o que a app Windows recalculava a cada tecla)."""
    s, _ = _session(serv, id_)
    return calcular(s.info, campos, lg, campos.textos_n)


_ROTULOS_FICHA = ("titulo", "quantidade", "paginas", "tamanho", "tamanho_modelo", "cor", "cor_sim", "cor_nao",
                   "numeracao", "numeracao_valor", "picote", "sim", "nao", "blocos", "blocos_valor",
                   "acabamento", "acabamento_marcas", "acabamento_reto", "acabamento_picotada")


def _rotulos_ficha(lg: str, por_pilha: bool = False, folhas_com_verso: int = 0) -> dict:
    rotulos = {nome: i18n.traduzir(f"web_ficha_{nome}", lg) for nome in _ROTULOS_FICHA}
    if por_pilha:
        rotulos |= {"ordem": i18n.traduzir("web_ordem", lg), "ordem_pilha": i18n.traduzir("web_ficha_ordem_pilha", lg)}
    if folhas_com_verso:
        rotulos |= {"frente_verso": i18n.traduzir("web_frente_verso", lg), "verso": i18n.traduzir("web_ficha_verso", lg, folhas=folhas_com_verso)}
    if lg != "en" and any(core.letras.em_falta(t) for t in rotulos.values()):   # hindi: sem letra para o PDF (docs/LETRAS.md)
        return _rotulos_ficha("en", por_pilha, folhas_com_verso)
    return rotulos


@router.post("/{id_}/ficha-encomenda.pdf", dependencies=[Depends(light)])
async def order_sheet_pdf(id_: str, campos: Campos, request: Request, serv: Servico = Depends(service), lg: str = Depends(language)) -> Response:
    """B11.6: o PDF de 1 pagina com as especificacoes do lote (quantidade, paginas, tamanho, cor, acabamento) para
    entregar a uma grafica local; nao chama o motor, so a aritmetica do resumo (`_validate` + `quantidade_e_paginas`)
    e o reportlab."""
    s, pasta = _session(serv, id_)
    # quem recebe a ficha e a grafica: o endereco do guia dela (issue #356); so o endereco, que se le em qualquer lingua
    guia = seo.url_publica(request) + seo.caminho_na_lingua("/rifas-para-graficas", lg)
    dados = await serv.desenhar(lg, _order_sheet, s, pasta, campos, lg, guia)
    return Response(dados, media_type="application/pdf", headers={
        "Content-Disposition": "attachment; filename=ficha-encomenda.pdf",
        "Cache-Control": "no-store", "X-Content-Type-Options": "nosniff"})


@router.post("/{id_}/folha-de-teste.pdf", dependencies=[Depends(light)])
async def test_sheet_pdf(id_: str, campos: Campos, serv: Servico = Depends(service), lg: str = Depends(language)) -> Response:
    """#505: a pagina de teste da folha picotada escolhida, com o desvio escrito (e a do verso, se ha texto no verso). Nao usa o motor nem o modelo."""
    _session(serv, id_)

    def desenhar() -> bytes:
        try:
            return core.picotadas.pagina_de_teste(campos.picotada, core.picotadas.ler_desvio(campos.desvio_x),
                                                  core.picotadas.ler_desvio(campos.desvio_y), lg, bool(campos.verso.strip()))
        except core.ErroRifas as e:
            raise ErroApi(422, e.em(lg), "aviso") from None
    return Response(await serv.desenhar(lg, desenhar), media_type="application/pdf", headers={
        "Content-Disposition": "attachment; filename=pagina-de-teste.pdf",
        "Cache-Control": "no-store", "X-Content-Type-Options": "nosniff"})


def _order_sheet(s: SessaoEstado, pasta: Path, campos: Campos, lg: str, rodape: str) -> bytes:
    tr = _validate(s, campos, lg, pasta, geracao=False)
    try:
        with i18n.com_lingua(lg):
            disp, _ = folha_dos_campos(s.info, campos)
            qtd, paginas = ficha_encomenda.quantidade_e_paginas(tr, pedido.rifas_por_pagina(disp, s.info))
    except core.ErroRifas as e:
        raise ErroApi(422, e.em(lg), "aviso") from None
    info = s.analise[1]
    marca = trabalhos._marca(str(pasta), campos.logo_posicao, campos.logo_tamanho) if disp is not None else None
    p = ficha_encomenda.Pedido(quantidade=qtd, paginas=paginas, tamanho=disp.papel if disp is not None else "",
                                cor=ficha_encomenda.a_cores(info, tr, marca),
                                marcas=bool(disp is not None and disp.marcas), picotada=bool(disp is not None and disp.formato))
    return ficha_encomenda.gerar(p, {**_rotulos_ficha(lg, tr.por_pilha, paginas // 2 if tr.verso else 0), "rodape": rodape})


def _qr_from_fields(c: Campos, request: Request, lg: str) -> tuple | None:
    """Os dados do QR de verificacao (base do site, chave, evento, canto, tamanho, identificador) ou None. Sem `VERIFICACAO_CHAVE` pedir QR e um aviso."""
    if c.qr != "1":
        return None
    chave = config.verificacao_chave()
    if not chave:
        raise ErroApi(422, i18n.traduzir("err_qr_indisponivel", lg), "aviso")
    posicao = c.qr_posicao if c.qr_posicao in core.qr.POSICOES else core.lugares.AUTO
    n = pedido.inteiro_ou_nada(c.qr_tamanho)
    tamanho = core.qr.TAMANHO_PADRAO if n is None else min(max(n, core.qr.TAMANHO_MIN), core.qr.TAMANHO_MAX)
    try:
        identificador = core.qr.identificador_limpo(c.qr_id)
    except core.ErroRifas as e:
        raise ErroApi(422, e.em(lg), "aviso") from e
    return (seo.url_publica(request), chave, core.qr.evento_limpo(c.nome), posicao, tamanho, identificador)


def _com_barras(s: SessaoEstado, c: Campos) -> bool:
    """O codigo de barras so se faz se foi pedido e o modelo tem sitio para ele: um «1» que ficou de outro modelo ignora-se."""
    return c.barras == "1" and s.info is not None and core.lugares.tem_barras(s.info)


def _assinatura_from_fields(c: Campos, request: Request) -> str:
    """O endereco do site para o rodape do bilhete (so quando o utilizador liga a caixa; docs/CRESCIMENTO.md)."""
    if c.assinatura != "1":
        return ""
    url = seo.url_publica(request)
    return url.removeprefix("https://").removeprefix("http://")


def _validate(s: SessaoEstado, c: Campos, lg: str, pasta: Path, geracao: bool) -> core.Trabalho:
    """As mesmas verificacoes da app antes de pre-visualizar/gerar; os erros do motor saem como aviso (ErroApi 422)."""
    if s.analise is None or s.analise[0] != "ok":
        raise ErroApi(409, i18n.traduzir("c1_vazio" if s.analise is None else "c2_precisa", lg), "aviso")
    try:
        with i18n.com_lingua(lg):
            tr = trabalho_dos_campos(c)
            if not geracao:                                      # a pre-visualizacao pede numeros validos; ao gerar, quem fala e o motor
                if not 1 <= tr.digitos <= core.MAX_DIGITOS or not 0 <= tr.inicio <= tr.fim:
                    raise core.ErroRifas("conf_numeros")
                core.series.validar_extras(tr)                   # p. ex. os saltos comem o intervalo todo: nao ha nada a desenhar
            disp, _ = folha_dos_campos(s.info, c)
            core.verso.verificar(tr.verso, s.info)
            if _com_barras(s, c) and not core.lugares.barras_cabem(s.info, tr):
                raise core.ErroRifas("err_barras_nao_cabe")
            if geracao:
                if not tr.nome:
                    raise core.ErroRifas("err_nome")
                if core.series.contar(tr) > config.max_numeros():          # numeros do intervalo (sem os saltados) x series
                    raise core.ErroRifas("web_demasiados", max=config.max_numeros())
                if c.qr == "1" and disp is not None and core.series.contar(tr) > config.max_numeros_qr():
                    raise core.ErroRifas("web_demasiados", max=config.max_numeros_qr())      # o QR custa CPU: teto proprio
                tr.saida = pasta / "saida"
                core.validar(tr, pedido.rifas_por_pagina(disp, s.info))        # valida tudo antes de comecar
            return tr
    except core.ErroRifas as e:
        raise ErroApi(422, e.em(lg), "aviso") from None


# ------------------------------------------------------------------ pre-visualizar
@router.post("/{id_}/previa", response_model=Sessao, dependencies=[Depends(heavy)])
async def preview(id_: str, campos: Campos, request: Request, serv: Servico = Depends(service), lg: str = Depends(language)) -> Sessao:
    s, pasta = _session(serv, id_)
    if s.a_correr:
        raise _busy(lg)
    tr = _validate(s, campos, lg, pasta, geracao=False)
    qr = _qr_from_fields(campos, request, lg)
    analise = s.analise
    t0 = time.perf_counter()
    r = await _pedir_ao_motor(serv, lg, trabalhos.previa, str(pasta), s.tpl_nome, s.alg_nome, campos.papel, campos.margem, campos.porfolha,
                               tr.inicio, tr.fim, tr.digitos, tr.prefixos[0] if tr.prefixos else "", core.series.cor_da_serie(tr, 0) or tr.cor_numeros, tr.saltar, campos.marcas == "1",
                               campos.logo_posicao, campos.logo_tamanho, qr, _assinatura_from_fields(campos, request),
                               tr.por_pilha, tr.por_ficheiro, tr.passo, tr.sufixo, tr.verso,
                               (campos.picotada, campos.desvio_x, campos.desvio_y), _com_barras(s, campos), tr.prefixos)
    if r[0] != "ok":
        serv.metricas.evento("previa", r[0], v1=(time.perf_counter() - t0) * 1000)
        _raise_error(r, lg)
    _session(serv, id_)                                      # apagada entretanto: nao se volta a criar a pasta
    if s.analise is not analise:                             # trocaram-se os ficheiros enquanto se desenhava: esta previa ja nao e a deles
        raise _busy(lg)
    serv.metricas.evento("previa", "ok", v1=(time.perf_counter() - t0) * 1000)
    if s.passo_funil("previa_vista"):
        serv.metricas.evento("funil", "previa_vista")
    _save(serv, s, "previa.pdf", r[1], lg)
    s.previa_n += 1
    s.previa_titulo, s.previa_tapa = pedido.titulo_da_previa(tr, r[2]), r[3]
    return vista(s, lg, pasta)


# ------------------------------------------------------------------ gerar, acompanhar, cancelar, descarregar
def _failure_reason(g: Geracao) -> str:
    """Uma etiqueta CURTA e sem dados do utilizador para a falha de uma geracao (a chave da regra do motor, ou a categoria)."""
    if g.erro is None:
        return ""
    if g.erro[0] in ("erro", "alg", "motor"):                # a chave da regra; ou «tempo» / «motor» (`_falha_do_motor`)
        return str(g.erro[1])
    if len(g.erro) > 2:                                      # uma excecao inesperada: so a classe (o `id` e para o utilizador)
        return str(g.erro[2])[:30]
    return "outro"


async def _generation(serv: Servico, s: SessaoEstado, pasta: Path, args: tuple) -> None:
    """Corre a geracao e regista nas metricas como acabou (sem nomes de ficheiros nem conteudo: so estado, numeros e duracao)."""
    t0 = time.perf_counter()
    try:
        await _internal_generation(serv, s, pasta, args)
    finally:
        g = s.gerar
        numeros, varios = trabalhos.tamanho_do_pedido(*args)
        serv.metricas.evento("geracao", g.estado, _failure_reason(g),
                             "varios" if varios else "unico",
                             v1=time.perf_counter() - t0, v2=numeros, v3=g.total or 0)


async def _internal_generation(serv: Servico, s: SessaoEstado, pasta: Path, args: tuple) -> None:
    """A tarefa que espera pelo processo do motor e passa o resultado para o estado da sessao."""
    g = s.gerar
    try:
        r = await serv.motor.gerar(s.id, *args)
        ler_progresso(g, pasta)
        if r[0] == "ok":
            g.resultados = r[1]
            try:
                g.entrega = saida.entrega(r[1], g.nome)
            except ValueError:
                g.entrega = None                              # nenhum PDF passou a verificacao
            g.estado = "erros" if any(not x.ok for x in r[1]) else "ok"
        elif r[0] == "cancelado":
            g.estado = "cancelado"
        else:
            g.estado, g.erro = "falhou", r[:3]
    except asyncio.CancelledError:
        g.estado = "cancelado"
        raise
    except (asyncio.TimeoutError, BrokenProcessPool) as e:
        ler_progresso(g, pasta)
        if g.estado == "a_cancelar":                         # o processo foi morto de proposito para cancelar (`_force_cancel`)
            g.estado = "cancelado"
        else:
            g.estado, g.erro = "falhou", _falha_do_motor(e, config.tempo_maximo_geracao_min())
    except Exception as e:  # noqa: BLE001 - nunca um traceback para o utilizador
        falha = trabalhos._erro(e)
        g.estado, g.erro = "falhou", falha[:3]
        if falha[0] == "exc":
            serv.obs.excecao_do_motor(*falha[1:])


def generation_arguments(pasta: Path, s: SessaoEstado, campos: Campos, tr: core.Trabalho, qr: tuple | None, assinatura: str = "") -> tuple:
    """Os argumentos de `trabalhos.gerar` (partilhado com a API publica em lote, que nao passa `assinatura`)."""
    return (str(pasta), s.tpl_nome, s.alg_nome, tr.nome, tr.inicio, tr.fim, tr.por_ficheiro, tr.digitos, campos.papel, campos.margem,
            campos.porfolha, tr.prefixos, tr.saltar, tr.cor_por_serie, campos.marcas == "1", campos.logo_posicao, campos.logo_tamanho,
            tr.cor_numeros, qr, assinatura, tr.por_pilha, tr.passo, tr.sufixo, tr.verso,
            (campos.picotada, campos.desvio_x, campos.desvio_y), _com_barras(s, campos))


@router.post("/{id_}/gerar", response_model=Sessao, status_code=202, dependencies=[Depends(heavy)])
async def generate(id_: str, campos: Campos, request: Request, serv: Servico = Depends(service), lg: str = Depends(language)) -> Sessao:
    s, pasta = _session(serv, id_)
    if s.a_correr:
        raise _busy(lg)
    tr = _validate(s, campos, lg, pasta, geracao=True)
    qr = _qr_from_fields(campos, request, lg)
    if not serv.motor.reservar(s.id):                        # so uma geracao de cada vez em todo o servidor
        raise _busy(lg)
    if s.passo_funil("gerar_clicado"):
        serv.metricas.evento("funil", "gerar_clicado")
    try:
        saida_dir = pasta / "saida"
        if saida_dir.is_dir():
            shutil.rmtree(saida_dir, ignore_errors=True)     # nao se misturam PDFs de geracoes diferentes
        for f in (PROGRESSO, CANCELAR):
            (pasta / f).unlink(missing_ok=True)
        s.gerar = Geracao(estado="a_gerar", nome=tr.nome)
        s.tarefa = asyncio.create_task(_generation(serv, s, pasta, generation_arguments(pasta, s, campos, tr, qr, _assinatura_from_fields(campos, request))))
    except BaseException:
        serv.motor.geracao = None
        raise
    return vista(s, lg, pasta)


@router.get("/{id_}/trabalho", response_model=TrabalhoEstado)
def job(id_: str, desde: int = 0, serv: Servico = Depends(service), lg: str = Depends(language)) -> TrabalhoEstado:
    s, pasta = _session(serv, id_)
    return _trabalho(s, lg, max(0, desde), pasta)


_TASKS: set = set()


async def _force_cancel(serv: Servico, s: SessaoEstado) -> None:
    """Se passado o tempo o motor ainda nao parou (esta a gravar/verificar o PDF), mata o processo: o cancelamento tem de ser eficaz."""
    await asyncio.sleep(config.espera_cancelar_s())
    if s.gerar.estado == "a_cancelar" and serv.motor.geracao == s.id:
        serv.motor.reiniciar()                               # `_generation` ve o processo morrer e passa a «cancelado»


def request_cancellation(serv: Servico, s: SessaoEstado, pasta: Path) -> None:
    """Pede ao motor que pare a geracao da sessao (e mata-o passado `CANCELAR_ESPERA_S` se nao parar). Nao faz nada se nao ha geracao a correr."""
    if s.gerar.estado == "a_gerar":
        (pasta / CANCELAR).touch()                           # o motor consulta-a a cada pagina (trabalhos.Bandeira)
        s.gerar.estado = "a_cancelar"
        tarefa = asyncio.create_task(_force_cancel(serv, s))
        _TASKS.add(tarefa)                                 # sem uma referencia o asyncio pode descartar a tarefa a meio
        tarefa.add_done_callback(_TASKS.discard)


@router.post("/{id_}/cancelar", response_model=TrabalhoEstado, dependencies=[Depends(light)])
async def cancel(id_: str, serv: Servico = Depends(service), lg: str = Depends(language)) -> TrabalhoEstado:
    s, pasta = _session(serv, id_)
    request_cancellation(serv, s, pasta)
    return _trabalho(s, lg, 0, pasta)


def _download_header(nome: str) -> str:
    ascii_ = "".join(c if 32 <= ord(c) < 127 and c not in '"\\' else "_" for c in nome) or "rifas"
    return f"attachment; filename=\"{ascii_}\"; filename*=UTF-8''{urllib.parse.quote(nome, safe='')}"


@router.get("/{id_}/descarregar")
def download(id_: str, serv: Servico = Depends(service), lg: str = Depends(language)) -> StreamingResponse:
    s, _ = _session(serv, id_)
    e = s.gerar.entrega
    if e is None or s.gerar.estado not in ("ok", "erros"):
        raise ErroApi(404, "Nada para descarregar", "erro")
    serv.metricas.evento("descarga", e.tipo, v2=len(e.ficheiros))
    if s.passo_funil("descarregado"):
        serv.metricas.evento("funil", "descarregado")
    cabecalhos = {"Content-Disposition": _download_header(e.nome), "Cache-Control": "no-store"}
    if e.tipo == "pdf":
        cabecalhos["Content-Length"] = str(e.ficheiros[0].stat().st_size)
    return StreamingResponse(saida.conteudo_da_entrega(e), media_type=e.media_type, headers=cabecalhos)


# ------------------------------------------------------------------ o tipo de ecra (so para as metricas: nunca muda nada)
router_screen = APIRouter(prefix="/api/ecra", tags=["metricas"])
router_performance = APIRouter(prefix="/api/desempenho", tags=["metricas"])
router_csp = APIRouter(prefix="/api/csp-relatorio", tags=["metricas"])
router_client_error = APIRouter(prefix="/api/erro-cliente", tags=["metricas"])


@router_csp.post("", status_code=204, dependencies=[Depends(csp)])
def register_csp_violation(serv: Servico = Depends(service)) -> Response:
    """O destino do `report-uri` da `Content-Security-Policy-Report-Only` (`app.CSP_RELATORIO`): o browser avisa aqui de uma violacao.
    O relatorio tem o URI bloqueado e outros dados da pagina — nunca se le nem se guarda, so se conta o evento (`csp_violacao`),
    como as outras metricas sem dados pessoais (`docs/OBSERVABILIDADE.md`)."""
    serv.metricas.evento("csp_violacao")
    return Response(status_code=204)


@router_client_error.post("", status_code=204, dependencies=[Depends(erro_cliente)])
def register_client_error(e: ErroCliente, request: Request, serv: Servico = Depends(service)) -> Response:
    """O site falhou no browser de quem o visita (`erroCliente.ts`, no maximo um aviso de cada tipo por separador). Guardam-se so tres codigos de listas
    fechadas: o tipo, a pagina e a classe do erro. Nunca a mensagem nem a pilha, que nem saem do browser. Os robos nao contam."""
    if dispositivo(request.headers.get("user-agent", "")) != "robo":
        pagina = e.pagina if e.pagina in seo.ROTAS or e.pagina in seo.SEM_INDICE else "outra"
        serv.metricas.evento("erro_cliente", e.tipo, pagina, e.classe)
    return Response(status_code=204)


@router_performance.post("", status_code=204, dependencies=[Depends(light)])
def register_performance(d: Desempenho, request: Request, serv: Servico = Depends(service)) -> Response:
    """O browser diz, uma vez por separador, quanto demorou a pagina a aparecer (LCP), quanto o conteudo se mexeu (CLS) e a resposta mais lenta a um clique
    (INP). Guardam-se so estes tres numeros e a classe do aparelho (telemovel ou computador): sem IP, sem User-Agent, sem a pagina. Os robos nao contam."""
    classe = dispositivo(request.headers.get("user-agent", ""))
    if classe != "robo":
        serv.metricas.evento("desempenho", classe, v1=d.lcp, v2=d.cls, v3=d.inp)
    return Response(status_code=204)


@router_screen.post("", status_code=204, dependencies=[Depends(light)])
def register_screen(e: Ecra, request: Request, serv: Servico = Depends(service)) -> Response:
    """O browser diz, uma vez por separador, o tamanho do ecra e da janela e o modelo (se o souber). Guardam-se so a classe, o
    tamanho do ecra, a familia/modelo do dispositivo e a largura da janela: sem IP, sem User-Agent. Os robos nao contam."""
    ua = request.headers.get("user-agent", "")
    if dispositivo(ua) != "robo":
        classe = classe_do_ecra(e.ecra_l, e.ecra_a, e.toque)
        # a notacao do ecra: tamanho em px CSS e a densidade (os telemoveis recentes sao 2x ou 3x)
        dens = f"{round(e.dpr * 4) / 4:g}x"
        nome_modelo = modelo_limpo(e.modelo)
        serv.metricas.evento("ecra", classe, f"{e.ecra_l}×{e.ecra_a} @{dens}", nome_modelo or familia(ua, e.toque, e.ecra_l),
                             v1=e.janela_l, v2=e.janela_a, v3=1 if e.toque else 0)
        serv.metricas.evento("origem", categoria_de_origem(e.origem, request.headers.get("host", "")), campanha_limpa(e.campanha))     # so a categoria e o nome da campanha
    return Response(status_code=204)
