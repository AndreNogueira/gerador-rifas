"""A API pública v1 (`/api/v1`, Swagger em `/api/v1/docs`): gerar **vários pedidos de rifas de uma vez** (lote) a partir de um só template.

Para quem quer automatizar (uma associação com vários eventos, uma gráfica, um sistema de bilheteira): em vez de usar o site, pede-se um lote com N itens
(cada um com o seu nome, intervalo, prefixos...), carrega-se o template e os algarismos **uma vez**, arranca-se e descarrega-se um ZIP com tudo.

 - **Chave** no cabeçalho `X-API-Key` (`chaves_api.py`: criam-se no painel de administração; guarda-se só o SHA-256). Sem chave válida: 401.
 - **Limites**: pedidos por minuto por chave, quota de **números por dia** por chave, itens e números por lote, lotes ativos por chave e os mesmos tetos do
   site por item (`MAX_NUMEROS`, `JOB_MAX_MIN`). **Uma só geração de cada vez no servidor**: os itens de um lote esperam a sua vez atrás de quem usa o site.
 - **Por baixo é o mesmo motor e a mesma sessão em disco** do site (`rotas.py`): um lote é uma sessão com N pedidos em fila. Ficheiros e resultados
   desaparecem ao fim de `JOB_TTL_MIN` min sem acessos ou com `DELETE`. Nada do conteúdo (template, números, nomes) vai para logs ou métricas.
 - Os nomes e as descrições da API são em inglês (contrato público); as mensagens das regras do motor saem na língua do `X-Lingua`/`Accept-Language`.
"""
from __future__ import annotations

import asyncio
import secrets
import shutil
import time
from dataclasses import dataclass, field
from pathlib import Path
from types import SimpleNamespace
from typing import Any, Literal

import core
from core import entradas, i18n, saida
from fastapi import Depends, FastAPI, Header, Request, Response, Security
from fastapi.responses import JSONResponse, StreamingResponse
from fastapi.security import APIKeyHeader
from pydantic import BaseModel, Field

from . import VERSAO, callback, config, entradas_http, rotas
from .chaves_api import DIAS_PEDIDO, InfoChave
from .limites import ler_corpo
from .modelos import Campos, ErroApi
from .sessoes import _ficheiros, ler_progresso, texto_de_erro, trabalho_dos_campos
from .trabalhos import CANCELAR, PROGRESSO

DESCRICAO = """
Generate **several raffle-ticket jobs at once** from a single template (a *batch*).

1. `POST /batches` with the list of jobs (name, number range, prefixes...).
2. `PUT /batches/{id}/template` (the PDF from Canva) and `PUT /batches/{id}/digits` (the digits image/PDF) — once for the whole batch.
3. `POST /batches/{id}/start`, then poll `GET /batches/{id}` until `state` is `done`.
4. `GET /batches/{id}/download` (a ZIP with every PDF) or `GET /batches/{id}/items/{n}/download`.
5. `DELETE /batches/{id}` when you are done (otherwise everything is deleted after 30 minutes without activity).

**Getting a key** (no account, no e-mail): `POST /signup` returns a `claim_secret` — shown only once, so keep it. A person reviews the request; try
`POST /signup/claim` with that secret from time to time. While the request waits you get `202`; once approved, you get the key, **a single time**.

Authenticate with the `X-API-Key` header. Limits (per key): requests per minute, numbers per day,
items and numbers per batch, active batches. The server generates **one job at a time**: your items wait their turn behind the website's users
(`queued` state). Messages about the template or the numbers are returned in the language of the `X-Lingua` (or `Accept-Language`) header.
"""

_cabecalho_chave = APIKeyHeader(name="X-API-Key", auto_error=False, description="Your API key (`rk_...`): see `POST /signup`.")


# ====================================================================== modelos (contrato publico, em ingles)
class Item(BaseModel):
    """One job of the batch: one range of numbers, written on the template."""
    name: str = Field(min_length=1, max_length=200, description="Base name of the PDF files (and of the ZIP).")
    first: int = Field(1, ge=0, le=999_999_999, description="First number.")
    last: int = Field(ge=0, le=999_999_999, description="Last number (inclusive).")
    digits: int = Field(4, ge=1, le=12, description="Digits of each number (zero-padded): 4 -> 0001.")
    per_file: int | None = Field(None, ge=1, le=1_000_000, description="Numbers per PDF file. Omit for a single PDF.")
    prefixes: list[str] = Field(default_factory=list, max_length=10, description='Series prefixes, e.g. `["A-", "B-"]` (letters, `.`, `-`, `/` only).')
    skip: str = Field("", max_length=300, description='Numbers that are never printed, e.g. `"13, 100-110"`.')
    step: int = Field(1, ge=1, le=core.series.MAX_PASSO, description="Count in steps from `first`: 2 -> 1, 3, 5... Numbers stop at the last one that is not above "
                      "`last`; `skip` never shifts the others.")
    suffix: str = Field("", max_length=core.series.MAX_PREFIXO, description='Text after the digits, e.g. `"-A"` -> 0001-A (same characters as the prefixes, no digits). '
                        "The same for every series; it is not part of the file names.")
    color_per_series: bool = Field(False, description="One colour for each series.")
    number_color: str = Field("", pattern=r"^(#[0-9a-fA-F]{6})?$", description="Colour of the numbers as `#RRGGBB` (empty = the template's own).")
    paper: str = Field("A4", max_length=20, description="Paper for templates with a single ticket (e.g. A4, A3, Letter).")
    margin_mm: float = Field(5, ge=0, le=100, description="Sheet margin in mm (single-ticket templates).")
    per_sheet: int | None = Field(None, ge=1, le=200, description="Tickets per sheet (default: as many as fit).")
    order: Literal["sheet", "stack"] = Field("sheet", description="Order of the numbers in each PDF. `sheet`: they run from ticket to ticket across each sheet. "
                                             "`stack`: each position on the sheet has consecutive numbers from the first sheet of the file to the last, so that, when all "
                                             "the sheets of one PDF are cut together, every pile comes out in order.")
    back_text: str = Field("", max_length=core.verso.MAX_TEXTO, description="Text for the back of every ticket (rules, contacts...; line breaks allowed). Each sheet is then "
                           "followed by its back, mirrored for double-sided printing flipped on the long edge, so every PDF has twice the pages. `start` answers 422 if the "
                           "text does not fit or has letters that cannot be printed.")
    cut_marks: bool = Field(False, description="Cut marks in the sheet margins (single-ticket templates).")


class VoucherDesign(BaseModel):
    """Generate the batch's template/digits as numbered vouchers (`core/vales.py`, same design as the site's `/precario` page) instead of
    uploading `PUT /batches/{id}/template` and `/digits`: every item is then numbered on this voucher."""
    design: str = Field("arraial", max_length=20, description="Voucher design id, as offered on the site's `/precario` page.")
    title: str = Field("", max_length=core.vales.MAX_TITULO + 10)
    organization: str = Field("", max_length=core.vales.MAX_ORGANIZACAO + 10)
    currency: str = Field("", max_length=core.vales.MAX_MOEDA + 10, description="Made-up currency name, e.g. for a fair's play money.")
    currency_plural: str = Field("", max_length=core.vales.MAX_MOEDA + 10)
    amount: int = Field(1, ge=-1000, le=1000, description="Value of one voucher, in that currency.")
    note: str = Field("", max_length=core.vales.MAX_NOTA + 10)

    def campos(self) -> dict:
        return {"desenho": self.design, "titulo": self.title, "organizacao": self.organization, "moeda": self.currency,
                "moeda_plural": self.currency_plural, "quantidade": self.amount, "nota": self.note}


class LabelDesign(BaseModel):
    """Generate the batch's template/digits as numbered labels (`core/etiquetas.py`) instead of uploading `PUT /batches/{id}/template` and
    `/digits`. A suggested size/style only — a custom editor drawing is not available through this API."""
    format: str = Field(core.etiquetas.FORMATO_PADRAO, max_length=10, description='A suggested format id (e.g. "65x35"; "pulseira" is a 19 × 256 mm paper wristband), or "livre" with `width_mm`/`height_mm`.')
    width_mm: float = Field(0, ge=0, le=1000)
    height_mm: float = Field(0, ge=0, le=1000)
    style: str = Field("moldura", max_length=10)
    title: str = Field("", max_length=core.etiquetas.MAX_TITULO_NUMERADA + 10)
    text: str = Field("", max_length=core.etiquetas.MAX_TEXTO_NUMERADA + 10)
    color: str = Field(core.etiquetas.COR_NUMERADA, max_length=7)

    def campos(self) -> dict:
        return {"formato": self.format, "largura_mm": self.width_mm, "altura_mm": self.height_mm, "estilo": self.style,
                "titulo": self.title, "texto": self.text, "cor": self.color}


class BatchIn(BaseModel):
    items: list[Item] = Field(min_length=1, max_length=100, description="The jobs. The server limits how many (default 20).")
    voucher: VoucherDesign | None = Field(None, description="Generate numbered vouchers: skip the template/digits upload. At most one of `voucher`/`label`.")
    label: LabelDesign | None = Field(None, description="Generate numbered labels: skip the template/digits upload. At most one of `voucher`/`label`.")
    callback_url: str = Field("", max_length=2000, description='HTTPS URL notified with `POST {"event": "batch.finished", "batch": {...same shape as '
                              'GET /batches/{id}...}}` once the batch reaches a final state. Must resolve to a public address (no private/internal '
                              "network): rejected at delivery time otherwise. Delivered best-effort with a few retries; never blocks polling.")


class FileState(BaseModel):
    state: Literal["missing", "ok", "error"]
    message: str = ""


class ItemOut(BaseModel):
    index: int
    name: str
    state: Literal["pending", "queued", "running", "done", "errors", "failed", "cancelled"] = Field(
        description="`errors`: finished but some PDFs failed verification. `failed`: nothing was produced (see `error`).")
    numbers: int
    done: int = 0
    total: int = 0
    files: list[str] = []
    error: str = ""
    download_url: str = ""


class BatchOut(BaseModel):
    id: str
    state: Literal["waiting_files", "ready", "running", "cancelling", "done", "done_with_errors", "failed", "cancelled"]
    template: FileState
    digits: FileState
    items: list[ItemOut]
    download_url: str = ""
    numbers_total: int


class Usage(BaseModel):
    key_id: str
    name: str
    daily_quota_numbers: int
    used_today_numbers: int
    remaining_today_numbers: int
    active_batches: int
    requests_per_minute_limit: int
    requests_remaining_this_minute: int


class DryRunItem(BaseModel):
    index: int
    name: str
    numbers: int


class DryRunOut(BaseModel):
    """Resultado de `POST /batches?dry_run=true`: so a validacao (nada e criado, nenhuma vaga de lote e gasta)."""
    dry_run: bool = True
    items: list[DryRunItem]
    numbers_total: int


class SignupIn(BaseModel):
    name: str = Field(min_length=1, max_length=60, pattern=r"^[^\x00]*$", description="Who the key is for (an association, a printing shop...).")


class SignupOut(BaseModel):
    id: str = Field(description="Reference of the request (not secret).")
    claim_secret: str = Field(description="Collects the key at `POST /signup/claim`. Shown only in this response: keep it.")
    message: str = (f"Request received. Keep `claim_secret`: once the service owner approves the request, `POST /signup/claim` gives you the key in "
                    f"exchange for it, a single time. The secret is valid for {DIAS_PEDIDO} days.")


class ClaimIn(BaseModel):
    claim_secret: str = Field(min_length=1, max_length=200, description="The `claim_secret` returned by `POST /signup`.")


class ClaimOut(BaseModel):
    state: Literal["pending", "approved"]
    api_key: str = Field("", description="The key for the `X-API-Key` header. Only when `approved`, and only in this response: it cannot be shown again.")
    key_id: str = ""
    daily_quota_numbers: int = 0
    message: str = ""


# ---------------------------------------------------------------------- os erros e os uploads no `openapi.json` (so documentacao)
class ApiError(BaseModel):
    """Every error raised by the service itself."""
    detail: str = Field(description="What went wrong, ready to show. Rules about the template or the numbers come in the language of `X-Lingua`.")
    tipo: Literal["aviso", "erro"] = Field(description="`aviso`: you can fix it (or wait) and try again. `erro`: it will not work as it is.")


class ValidationProblem(BaseModel):
    type: str
    loc: list[str | int] = Field(description="Where the problem is, e.g. `[\"body\", \"items\", 0, \"last\"]`.")
    msg: str


class ValidationError(BaseModel):
    """The request does not match this schema (missing field, wrong type, out of range): here `detail` is a **list**."""
    detail: list[ValidationProblem]


_DESCRICAO_ERROS = {
    401: "Missing or invalid `X-API-Key`.",
    404: "Not found: unknown or expired batch (or the batch of another key), or nothing to download.",
    409: "The batch is not in the right state: it already started, or the files are missing or not accepted yet.",
    413: "The request body is too large.",
    422: "Two shapes. `detail` is a **text** when a rule of the service refuses the request (`ApiError`) and a **list** when the request does not match this schema "
         "(`ValidationError`).",
    429: "Too many requests per minute, too many active batches or daily quota exceeded: see `detail`.",
    500: "The template could not be analysed (it took too long or needed too much memory).",
    503: "The server is busy or full: try again in a moment.",
}


def _erros(*codigos: int) -> dict[int | str, dict[str, Any]]:
    """O `responses=` de uma rota: os erros que ela pode mesmo devolver, com o seu formato."""
    return {c: {"model": ApiError | ValidationError if c == 422 else ApiError, "description": _DESCRICAO_ERROS[c]} for c in codigos}


_BINARIO = {"schema": {"type": "string", "format": "binary"}}


def _corpo_cru(*tipos: str) -> dict:
    """O `openapi_extra=` de um upload: o corpo e o proprio ficheiro (le-se de `request.stream()`, por isso o FastAPI nao o descobre sozinho)."""
    return {"requestBody": {"required": True, "description": "The file itself, not a form. The type is checked from the bytes.",
                            "content": {t: _BINARIO for t in tipos}}}


# ====================================================================== estado em memoria dos lotes
@dataclass
class ItemEstado:
    item: Item
    campos: Campos
    numeros: int = 0
    estado: str = "pending"
    args: tuple | None = None
    entrega: saida.Entrega | None = None
    erro: tuple | None = None
    feitas: int = 0
    total: int = 0
    gasto: bool = False                              # os numeros deste item contam para a quota (ver `_correr_item`)


@dataclass
class Lote:
    id: str
    chave: str
    info: InfoChave
    sessao: str
    itens: list[ItemEstado]
    fase: str = "preparing"                          # preparing | running | finished
    cancelar: bool = False
    dia_quota: int = 0                               # o dia (UTC) em que a quota foi gasta: e a esse que se devolve
    tarefa: asyncio.Task | None = None
    criado: float = field(default_factory=time.time)
    callback_url: str = ""


_tarefas_callback: set[asyncio.Task] = set()         # referencias fortes (senao o asyncio pode esquecer a tarefa a meio)


class Lotes:
    def __init__(self):
        self._todos: dict = {}
        self._idem: dict[tuple[str, str], str] = {}                    # (chave, Idempotency-Key) -> id do lote

    def limpar(self, serv: rotas.Servico) -> None:
        """Esquece os lotes cuja sessao ja foi apagada (inatividade, reinicio do servidor)."""
        for i in [i for i, l in self._todos.items() if serv.sessoes.obter(l.sessao) is None]:
            del self._todos[i]
        for k in [k for k, i in self._idem.items() if i not in self._todos]:
            del self._idem[k]

    def ativos_da_chave(self, chave: str) -> int:
        return sum(1 for l in self._todos.values() if l.chave == chave)

    def criar(self, lote: Lote) -> None:
        self._todos[lote.id] = lote

    def obter(self, id_: str, chave: str) -> Lote | None:
        l = self._todos.get(id_)
        return l if l is not None and l.chave == chave else None       # o lote de outra chave nao existe

    def remover(self, id_: str) -> None:
        self._todos.pop(id_, None)

    def idempotente(self, chave: str, chave_idem: str) -> str | None:
        """O id do lote ja criado para esta (chave, Idempotency-Key), se ainda existir."""
        return self._idem.get((chave, chave_idem))

    def registar_idem(self, chave: str, chave_idem: str, id_lote: str) -> None:
        if len(self._idem) > 5000:                                     # nao crescer sem limite (chaves pouco disciplinadas)
            self._idem.clear()
        self._idem[(chave, chave_idem)] = id_lote


# ====================================================================== dependencias
def servico(request: Request) -> rotas.Servico:
    return request.app.state.servico


def lotes(request: Request) -> Lotes:
    return request.app.state.lotes


def lingua(request: Request,
           _x_lingua: str = Header("", alias="X-Lingua", description="Language of the messages, e.g. `pt`, `en`, `pt-br`. Default: `Accept-Language`.")) -> str:
    return rotas.language(request)                                    # o parametro so existe para aparecer no `openapi.json`


def chave_atual(request: Request, valor: str | None = Security(_cabecalho_chave), serv: rotas.Servico = Depends(servico)) -> InfoChave:
    """Autentica o pedido. Chave em falta/invalida: 401 (e, depois de 20 falhas por minuto do mesmo IP, 429)."""
    info = serv.chaves.autenticar(valor.strip()) if valor else None
    if info is None:
        serv.metricas.evento("api_v1", "sem_chave")
        if not serv.limitador.permitir(rotas._ip(request), "v1-falha", 20):
            raise ErroApi(429, "Too many failed attempts: wait a minute.", "aviso")
        raise ErroApi(401, "Missing or invalid API key (header X-API-Key).", "erro")
    request.state.chave_id = info.id                        # para os cabecalhos X-RateLimit-* (middleware, abaixo)
    if not serv.limitador.permitir(info.id, "v1", config.api_pedidos_por_min()):
        serv.metricas.evento("api_v1", "limite_pedidos")
        raise ErroApi(429, f"Too many requests: at most {config.api_pedidos_por_min()} per minute per key.", "aviso")
    return info


def _lote(id_: str, info: InfoChave, serv: rotas.Servico, todos: Lotes) -> tuple:
    """(Lote, SessaoEstado, pasta) ou 404 (id desconhecido, de outra chave, ou ja expirado)."""
    lote = todos.obter(id_, info.id)
    s = serv.sessoes.obter(lote.sessao) if lote is not None else None
    if lote is None or s is None:
        if lote is not None:
            todos.remover(id_)
        raise ErroApi(404, "Batch not found (it may have expired).", "erro")
    return lote, s, serv.sessoes.pasta(s)


# ====================================================================== conversao e vista
def _campos(it: Item, lg: str, indice: int) -> Campos:
    """Os campos do site com os valores do item. Os prefixos leem-se ja aqui: por ler, podiam nao caber no campo (e eram um erro 500)."""
    try:
        prefixos = core.series.ler_prefixos(", ".join(it.prefixes))
    except core.ErroRifas as e:
        raise ErroApi(422, f"[items/{indice}] {e.em(lg)}", "aviso") from None
    return Campos(nome=it.name, inicio=str(it.first), fim=str(it.last), digitos=str(it.digits), modo="varios" if it.per_file else "unico",
                  max_ficheiro=str(it.per_file or 300), papel=it.paper, margem=f"{it.margin_mm:g}", porfolha=str(it.per_sheet or ""),
                  prefixos=", ".join(prefixos), saltar=it.skip, cor_serie="1" if it.color_per_series else "", marcas="1" if it.cut_marks else "",
                  cor_numeros=it.number_color, por_pilha="1" if it.order == "stack" else "",
                  passo=str(it.step), sufixo=it.suffix, verso=it.back_text)


def _contar(it: ItemEstado, lg: str, indice: int) -> int:
    """Quantos numeros tem o item (valida os campos: nome, intervalo, prefixos, saltos) ou 422 «[indice] mensagem»."""
    try:
        with i18n.com_lingua(lg):
            tr = trabalho_dos_campos(it.campos)
            if not tr.nome:
                raise core.ErroRifas("err_nome")
            if not 1 <= tr.digitos <= core.MAX_DIGITOS or tr.fim < tr.inicio:
                raise core.ErroRifas("conf_numeros")
            n = core.series.contar(tr)
            if n > config.max_numeros():
                raise core.ErroRifas("web_demasiados", max=config.max_numeros())
            return n
    except core.ErroRifas as e:
        raise ErroApi(422, f"[items/{indice}] {e.em(lg)}", "aviso") from None


async def _gerar_desenho(serv: rotas.Servico, s, corpo: "BatchIn", lg: str) -> None:
    """`voucher`/`label` (a API): gera o template e os algarismos no servidor, como `rotas_vales.use`/`rotas_etiquetas.use` fazem no site."""
    try:
        with i18n.com_lingua(lg):
            if corpo.voucher is not None:
                v = core.vales.de_dict(corpo.voucher.campos())
                template, algarismos = core.vales.criar_template(v), core.vales.criar_algarismos()
            else:
                _, desenho = core.etiquetas.numeradas_de_dict(corpo.label.campos())
                template, algarismos = core.etiquetas.criar_template_numerada(desenho), core.etiquetas.criar_algarismos_numerada()
    except core.ErroRifas as e:
        raise ErroApi(422, e.em(lg), "aviso") from None
    await rotas.trocar_ficheiros(serv, s, lg, rotas.Novo(template, "template.pdf"), rotas.Novo(algarismos, "algarismos.pdf"))


def _estado_ficheiro(f) -> FileState:
    return FileState(state={"ok": "ok", "erro": "error"}.get(f.estado, "missing"), message=(f.detalhe or f.texto) if f.estado == "erro" else "")


def _vista(lote: Lote, s, pasta: Path, lg: str) -> BatchOut:
    tpl, alg, _ = _ficheiros(s, lg)
    itens = []
    for i, it in enumerate(lote.itens):
        feitas, total, ficheiros, erro = it.feitas, it.total, [], ""
        if it.estado == "running":
            ler_progresso(s.gerar, pasta)
            feitas, total = s.gerar.feitas, s.gerar.total
        if it.entrega is not None:
            ficheiros = [f.name for f in it.entrega.ficheiros]
        if it.estado == "failed" and it.erro is not None:
            erro = texto_de_erro(it.erro, lg)
        itens.append(ItemOut(index=i, name=it.item.name, state=it.estado, numbers=it.numeros, done=feitas, total=total, files=ficheiros, error=erro,
                             download_url=f"/api/v1/batches/{lote.id}/items/{i}/download" if it.entrega is not None else ""))
    pronto = s.analise is not None and s.analise[0] == "ok"
    if lote.fase == "preparing":
        estado = "ready" if pronto else "waiting_files"
    elif lote.fase == "running":
        estado = "cancelling" if lote.cancelar else "running"
    else:
        estados = {it.estado for it in lote.itens}
        estado = "cancelled" if lote.cancelar else "done" if estados == {"done"} else "failed" if estados == {"failed"} else "done_with_errors"
    tem_resultado = any(it.entrega is not None for it in lote.itens)
    return BatchOut(id=lote.id, state=estado, template=_estado_ficheiro(tpl), digits=_estado_ficheiro(alg), items=itens,
                    download_url=f"/api/v1/batches/{lote.id}/download" if tem_resultado and lote.fase == "finished" else "",
                    numbers_total=sum(it.numeros for it in lote.itens))


# ====================================================================== a execucao do lote
async def _correr_item(serv: rotas.Servico, lote: Lote, s, pasta: Path, i: int, it: ItemEstado) -> None:
    it.estado = "queued"
    limite = time.monotonic() + config.api_espera_motor_min() * 60
    while not serv.motor.reservar(s.id):                           # a vez do motor: quem usa o site passa primeiro (nao se fura a fila)
        if lote.cancelar:
            it.estado = "cancelled"
            return
        if time.monotonic() > limite:
            it.estado, it.erro = "failed", ("exc", "the server stayed busy for too long: try again later")
            return
        serv.sessoes.obter(s.id)                                   # mantem a sessao viva enquanto espera
        await asyncio.sleep(2)
    saida_dir = pasta / "saida"
    if saida_dir.is_dir():
        shutil.rmtree(saida_dir, ignore_errors=True)
    for f in (PROGRESSO, CANCELAR):
        (pasta / f).unlink(missing_ok=True)
    s.gerar = rotas.Geracao(estado="a_gerar", nome=it.item.name)
    it.estado = "running"
    try:
        await _gerar_item(serv, s, pasta, i, it)
    finally:                                                       # tambem quando o lote e apagado a meio (a tarefa e cancelada)
        # So nao se paga o que falhou por si. Um item interrompido por quem o pediu paga-se: senao, arrancar e cancelar em ciclo usava o motor de graca.
        it.gasto = it.entrega is not None or lote.cancelar


async def _gerar_item(serv: rotas.Servico, s, pasta: Path, i: int, it: ItemEstado) -> None:
    t0 = time.perf_counter()
    await rotas._internal_generation(serv, s, pasta, it.args)         # liberta a vez do motor no fim (Motor.gerar)
    g = s.gerar
    it.feitas, it.total = g.feitas, g.total
    if g.estado in ("ok", "erros") and (pasta / "saida").is_dir():
        destino = pasta / "itens" / f"{i:02d}"
        destino.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(pasta / "saida"), str(destino))
        bons = [SimpleNamespace(caminho=destino / r.caminho.name, ok=True) for r in g.resultados if r.ok]
        try:
            it.entrega = saida.entrega(bons, it.item.name)
            it.estado = "done" if g.estado == "ok" else "errors"
        except ValueError:
            it.estado, it.erro = "failed", ("exc", "no PDF passed verification")
    elif g.estado == "cancelado":
        it.estado = "cancelled"
    else:
        it.estado, it.erro = "failed", g.erro or ("exc", "unknown error")
    serv.metricas.evento("api_geracao", it.estado, v1=time.perf_counter() - t0, v2=it.numeros)


async def _devolver_quota(serv: rotas.Servico, lote: Lote) -> None:
    """Devolve a quota dos itens que nao se pagam: os que falharam e os que nem chegaram a comecar."""
    numeros = sum(it.numeros for it in lote.itens if not it.gasto)
    if not numeros:
        return
    try:
        await asyncio.to_thread(serv.chaves.devolver, lote.info, numeros, lote.dia_quota, 0)
        serv.metricas.evento("api_v1", "quota_devolvida", v2=numeros)
    except Exception:  # noqa: BLE001 - sem base o lote acaba na mesma; fica a marca nas metricas
        serv.metricas.evento("api_v1", "quota_por_devolver", v2=numeros)


async def _entregar_callback(serv: rotas.Servico, lote: Lote, s, pasta: Path) -> None:
    corpo = {"event": "batch.finished", "batch": _vista(lote, s, pasta, "en").model_dump()}
    ok = await asyncio.to_thread(callback.enviar_com_repeticoes, lote.callback_url, corpo)
    serv.metricas.evento("api_v1", "callback_entregue" if ok else "callback_falhou")


async def _correr_lote(serv: rotas.Servico, lote: Lote, s, pasta: Path) -> None:
    try:
        for i, it in enumerate(lote.itens):
            if lote.cancelar:
                it.estado = "cancelled"
                continue
            await _correr_item(serv, lote, s, pasta, i, it)
            await asyncio.sleep(1)                                 # um intervalo para o site passar a frente entre dois itens
    except asyncio.CancelledError:
        raise
    except Exception:  # noqa: BLE001 - um item nunca derruba o servidor; os que faltam ficam por fazer
        for it in lote.itens:
            if it.estado in ("pending", "queued", "running"):
                it.estado, it.erro = "failed", ("exc", "internal error")
    finally:
        for it in lote.itens:
            if it.estado in ("pending", "queued", "running"):
                it.estado = "cancelled"
        try:
            await _devolver_quota(serv, lote)                      # antes do fim visivel: quem ve `failed` ja encontra a quota reposta
        finally:
            lote.fase = "finished"
            if lote.callback_url:                                  # nunca atrasa o fim visivel do lote (tarefa a parte)
                tarefa = asyncio.create_task(_entregar_callback(serv, lote, s, pasta))
                _tarefas_callback.add(tarefa)
                tarefa.add_done_callback(_tarefas_callback.discard)


# ====================================================================== a aplicacao
def criar_api_v1(serv: rotas.Servico) -> FastAPI:
    api = FastAPI(title="Gerador de Rifas — public API", version=VERSAO, description=DESCRICAO, docs_url="/docs", redoc_url=None, openapi_url="/openapi.json")
    api.state.servico = serv
    entradas_http.tratar_entradas_invalidas(api)
    api.state.lotes = Lotes()

    @api.exception_handler(ErroApi)
    async def _erro_api(_: Request, e: ErroApi) -> JSONResponse:
        serv.metricas.evento("erro_http", str(e.estado), e.tipo)
        return JSONResponse({"detail": e.texto, "tipo": e.tipo}, status_code=e.estado)

    @api.middleware("http")
    async def _cabecalhos_limite(request: Request, call_next):
        """`no-store` nos pedidos de chave e `X-RateLimit-*` em toda a resposta autenticada (nao so ao bater no 429): convencao comum (GitHub/Stripe)."""
        resposta = await call_next(request)
        if "/signup" in request.url.path:                       # estas respostas (e as recusas) podem levar um segredo: nenhuma cache as guarda
            resposta.headers["Cache-Control"] = "no-store"
        chave_id = getattr(request.state, "chave_id", None)
        if chave_id is not None:
            maximo = config.api_pedidos_por_min()
            restantes, reset = serv.limitador.restantes(chave_id, "v1", maximo)
            resposta.headers["X-RateLimit-Limit"] = str(maximo)
            resposta.headers["X-RateLimit-Remaining"] = str(restantes)
            resposta.headers["X-RateLimit-Reset"] = str(reset)
        return resposta

    seguro = [Depends(chave_atual)]

    @api.post("/batches", response_model=BatchOut | DryRunOut, status_code=201, dependencies=seguro, tags=["batches"], summary="Create a batch",
              responses=_erros(401, 404, 413, 422, 429, 500, 503))
    async def criar(corpo: BatchIn, dry_run: bool = False,
                    idempotency_key: str = Header("", alias="Idempotency-Key", description="Any text (the first 200 characters count). Repeating a request with the "
                                                  "same value returns the batch created the first time, whatever the body."),
                    info: InfoChave = Depends(chave_atual), todos: Lotes = Depends(lotes),
                    lg: str = Depends(lingua)) -> BatchOut | DryRunOut:
        """Declares the jobs. Nothing is generated yet: upload the template and the digits, then start — unless `voucher` or `label` is set,
        which generates them right away (no upload needed).

        `?dry_run=true` only validates the items (name, range, prefixes, limits): nothing is created, no batch slot is spent. An
        `Idempotency-Key` header makes a retried request return the same batch instead of creating a duplicate one."""
        if len(corpo.items) > config.max_itens_lote():
            raise ErroApi(422, f"At most {config.max_itens_lote()} items per batch.", "aviso")
        if corpo.voucher is not None and corpo.label is not None:
            raise ErroApi(422, "At most one of `voucher`/`label`.", "aviso")
        if corpo.callback_url and not callback.forma_valida(corpo.callback_url):
            raise ErroApi(422, "`callback_url` must be a https:// URL.", "aviso")
        todos.limpar(serv)
        chave_idem = idempotency_key.strip()[:200]
        if not dry_run and chave_idem:
            id_existente = todos.idempotente(info.id, chave_idem)
            if id_existente is not None:
                lote, s, pasta = _lote(id_existente, info, serv, todos)
                return _vista(lote, s, pasta, lg)
        if not dry_run and todos.ativos_da_chave(info.id) >= config.api_lotes_ativos():
            raise ErroApi(429, f"At most {config.api_lotes_ativos()} active batches per key: delete one first.", "aviso")
        itens = [ItemEstado(item=x, campos=_campos(x, lg, i)) for i, x in enumerate(corpo.items)]
        for i, it in enumerate(itens):
            it.numeros = _contar(it, lg, i)
        total = sum(it.numeros for it in itens)
        if total > config.max_numeros_lote():
            raise ErroApi(422, f"At most {config.max_numeros_lote()} numbers per batch.", "aviso")
        if dry_run:
            if corpo.voucher is not None or corpo.label is not None:
                raise ErroApi(422, "`voucher`/`label` cannot be combined with `dry_run`.", "aviso")
            serv.metricas.evento("api_v1", "dry_run", v2=len(itens))
            return DryRunOut(items=[DryRunItem(index=i, name=it.item.name, numbers=it.numeros) for i, it in enumerate(itens)], numbers_total=total)
        s = serv.sessoes.criar()
        if s is None:
            raise rotas._busy(lg)
        pasta = serv.sessoes.pasta(s)
        lote = Lote(id=secrets.token_urlsafe(12), chave=info.id, info=info, sessao=s.id, itens=itens, callback_url=corpo.callback_url)
        todos.criar(lote)
        if chave_idem:
            todos.registar_idem(info.id, chave_idem, lote.id)
        if corpo.voucher is not None or corpo.label is not None:
            try:
                await _gerar_desenho(serv, s, corpo, lg)
            except ErroApi:
                todos.remover(lote.id)
                serv.sessoes.apagar(s.id)
                raise
            serv.metricas.evento("api_v1", "voucher" if corpo.voucher is not None else "label")
        serv.metricas.evento("api_v1", "lote_criado", v2=len(itens))
        return _vista(lote, s, serv.sessoes.pasta(s), lg)

    @api.get("/batches/{id_}", response_model=BatchOut, tags=["batches"], summary="Batch status and progress",
             responses=_erros(401, 404, 422, 429))
    def ver(id_: str, info: InfoChave = Depends(chave_atual), todos: Lotes = Depends(lotes), lg: str = Depends(lingua)) -> BatchOut:
        lote, s, pasta = _lote(id_, info, serv, todos)
        return _vista(lote, s, pasta, lg)

    async def _carregar(id_: str, request: Request, info: InfoChave, todos: Lotes, lg: str, template: bool) -> BatchOut:
        lote, s, pasta = _lote(id_, info, serv, todos)

        def por_arrancar() -> None:
            if lote.fase != "preparing":
                raise ErroApi(409, "The batch already started.", "aviso")

        por_arrancar()
        limite = config.limite_upload_mb() * 1024 * 1024
        dados = await ler_corpo(request, limite, i18n.traduzir("web_demasiado_grande", lg, mb=config.limite_upload_mb()))
        tipo = entradas.detetar_tipo(dados)
        if template:
            if tipo != "pdf":
                raise ErroApi(422, i18n.traduzir("err_abrir_template", lg, erro="«template»"), "aviso")
            await rotas.trocar_ficheiros(serv, s, lg, template=rotas.Novo(dados, "template.pdf"), pode=por_arrancar)
        else:
            if tipo is None:
                raise ErroApi(422, i18n.traduzir("err_formato", lg), "aviso")
            await rotas.trocar_ficheiros(serv, s, lg, algarismos=rotas.Novo(dados, "digits", tipo), pode=por_arrancar)
        serv.metricas.evento("api_v1", "template" if template else "algarismos", v2=len(dados) / 1024)
        return _vista(lote, s, pasta, lg)

    @api.put("/batches/{id_}/template", response_model=BatchOut, dependencies=seguro, tags=["batches"], summary="Upload the template PDF (raw body)",
             responses=_erros(401, 404, 409, 413, 422, 429, 500, 503), openapi_extra=_corpo_cru("application/pdf"))
    async def carregar_template(id_: str, request: Request, info: InfoChave = Depends(chave_atual), todos: Lotes = Depends(lotes), lg: str = Depends(lingua)) -> BatchOut:
        """The raw PDF as the request body (`Content-Type: application/pdf`). The type is checked from the bytes."""
        return await _carregar(id_, request, info, todos, lg, True)

    @api.put("/batches/{id_}/digits", response_model=BatchOut, dependencies=seguro, tags=["batches"], summary="Upload the digits image (raw body)",
             responses=_erros(401, 404, 409, 413, 422, 429, 500, 503), openapi_extra=_corpo_cru("image/png", "image/jpeg", "application/pdf"))
    async def carregar_algarismos(id_: str, request: Request, info: InfoChave = Depends(chave_atual), todos: Lotes = Depends(lotes), lg: str = Depends(lingua)) -> BatchOut:
        """The image (PNG/JPG) or PDF with the digits 0-9, as the raw request body."""
        return await _carregar(id_, request, info, todos, lg, False)

    @api.post("/batches/{id_}/start", response_model=BatchOut, status_code=202, tags=["batches"], summary="Start generating",
              responses=_erros(401, 404, 409, 422, 429))
    async def arrancar(id_: str, request: Request, info: InfoChave = Depends(chave_atual), todos: Lotes = Depends(lotes), lg: str = Depends(lingua)) -> BatchOut:
        """Validates every item against the template, spends the daily quota and queues the batch. Poll `GET /batches/{id}`.

        The numbers of the items that fail or never start are given back when the batch ends. An item that you interrupt (cancel or delete) while it is
        being generated is still charged."""
        lote, s, pasta = _lote(id_, info, serv, todos)
        if lote.fase != "preparing":
            raise ErroApi(409, "The batch already started.", "aviso")
        if s.analise is None or s.analise[0] != "ok":
            raise ErroApi(409, i18n.traduzir("c1_vazio" if s.analise is None else "c2_precisa", lg), "aviso")
        for i, it in enumerate(lote.itens):
            try:
                tr = rotas._validate(s, it.campos, lg, pasta, geracao=True)
            except ErroApi as e:
                raise ErroApi(e.estado, f"[items/{i}] {e.texto}", e.tipo) from None
            it.args = rotas.generation_arguments(pasta, s, it.campos, tr, None)
        total = sum(it.numeros for it in lote.itens)
        lote.dia_quota = serv.chaves.hoje()
        lote.fase = "running"                                       # reserva o lote ANTES de esperar pela base: dois `start` seguidos nao gastam a quota duas vezes
        try:
            coube = await asyncio.to_thread(serv.chaves.consumir, info, total, lote.dia_quota)
        except BaseException:
            lote.fase = "preparing"
            raise
        if todos.obter(id_, info.id) is None or serv.sessoes.obter(s.id) is None:      # apagado enquanto se esperava
            if coube:
                await asyncio.to_thread(serv.chaves.devolver, info, total, lote.dia_quota)
            raise ErroApi(404, "Batch not found.", "erro")
        if not coube:
            lote.fase = "preparing"
            usados, _ = await asyncio.to_thread(serv.chaves.uso_hoje, info)
            serv.metricas.evento("api_v1", "quota")
            raise ErroApi(429, f"Daily quota exceeded: {usados} of {info.quota} numbers used today, this batch needs {total}.", "aviso")
        lote.tarefa = s.tarefa = asyncio.create_task(_correr_lote(serv, lote, s, pasta))
        serv.metricas.evento("api_v1", "lote_arrancado", v2=total)
        return _vista(lote, s, pasta, lg)

    @api.post("/batches/{id_}/cancel", response_model=BatchOut, tags=["batches"], summary="Cancel the batch",
              responses=_erros(401, 404, 422, 429))
    async def cancelar(id_: str, info: InfoChave = Depends(chave_atual), todos: Lotes = Depends(lotes), lg: str = Depends(lingua)) -> BatchOut:
        """Stops the running item and skips the rest. What was already generated stays available until you delete the batch. The quota of the skipped
        items is given back; the running item is charged."""
        lote, s, pasta = _lote(id_, info, serv, todos)
        if lote.fase == "running":
            lote.cancelar = True
            rotas.request_cancellation(serv, s, pasta)
        return _vista(lote, s, pasta, lg)

    @api.delete("/batches/{id_}", status_code=204, tags=["batches"], summary="Delete the batch and its files",
                responses=_erros(401, 422, 429))
    async def apagar(id_: str, info: InfoChave = Depends(chave_atual), todos: Lotes = Depends(lotes)) -> Response:
        """Stops the batch if it is running and deletes everything. The quota follows the same rule as `cancel`."""
        lote = todos.obter(id_, info.id)
        if lote is not None:
            lote.cancelar = True                                    # antes de matar o motor: o item interrompido tem de contar como cancelado
            s = serv.sessoes.obter(lote.sessao)
            if s is not None and s.a_correr and serv.motor.geracao == s.id:
                serv.motor.reiniciar()                              # o processo esta a gerar para este lote: matar e recriar
            serv.sessoes.apagar(lote.sessao)
            todos.remover(id_)
            if lote.tarefa is not None:
                await asyncio.wait({lote.tarefa}, timeout=5)        # a resposta so sai com a quota ja acertada (se a base responder a tempo)
        return Response(status_code=204)

    def _transferir(e: saida.Entrega, nome: str | None = None) -> StreamingResponse:
        cab = {"Content-Disposition": rotas._download_header(nome or e.nome), "Cache-Control": "no-store"}
        if e.tipo == "pdf":
            cab["Content-Length"] = str(e.ficheiros[0].stat().st_size)
        return StreamingResponse(saida.conteudo_da_entrega(e), media_type=e.media_type, headers=cab)

    @api.get("/batches/{id_}/items/{n}/download", tags=["batches"], summary="Download one item (PDF, or ZIP if it has several files)",
             response_class=StreamingResponse,
             responses={200: {"content": {"application/pdf": _BINARIO, "application/zip": _BINARIO}}} | _erros(401, 404, 422, 429))
    def descarregar_item(id_: str, n: int, info: InfoChave = Depends(chave_atual), todos: Lotes = Depends(lotes)) -> StreamingResponse:
        lote, _, _ = _lote(id_, info, serv, todos)
        if not 0 <= n < len(lote.itens) or lote.itens[n].entrega is None:
            raise ErroApi(404, "Nothing to download for this item.", "erro")
        serv.metricas.evento("api_v1", "descarga_item")
        return _transferir(lote.itens[n].entrega)

    @api.get("/batches/{id_}/download", tags=["batches"], summary="Download everything as one ZIP",
             response_class=StreamingResponse,
             responses={200: {"content": {"application/zip": _BINARIO}}} | _erros(401, 404, 422, 429))
    def descarregar_tudo(id_: str, info: InfoChave = Depends(chave_atual), todos: Lotes = Depends(lotes)) -> StreamingResponse:
        lote, _, _ = _lote(id_, info, serv, todos)
        ficheiros = [f for it in lote.itens if it.entrega is not None for f in it.entrega.ficheiros]
        if lote.fase != "finished" or not ficheiros:
            raise ErroApi(404, "Nothing to download yet.", "erro")
        serv.metricas.evento("api_v1", "descarga_lote", v2=len(ficheiros))
        return _transferir(saida.Entrega("zip", f"batch-{lote.id}.zip", saida.MEDIA_ZIP, ficheiros))

    @api.get("/usage", response_model=Usage, tags=["account"], summary="Quota and usage of the key", responses=_erros(401, 429))
    def uso(info: InfoChave = Depends(chave_atual), todos: Lotes = Depends(lotes)) -> Usage:
        """Everything a key needs to self-regulate (stop before a 429, not after): daily quota, active batches, request-rate window."""
        usados, _ = serv.chaves.uso_hoje(info)
        maximo = config.api_pedidos_por_min()
        restantes, _ = serv.limitador.restantes(info.id, "v1", maximo)
        return Usage(key_id=info.id, name=info.nome, daily_quota_numbers=info.quota, used_today_numbers=usados,
                     remaining_today_numbers=max(0, info.quota - usados), active_batches=todos.ativos_da_chave(info.id),
                     requests_per_minute_limit=maximo, requests_remaining_this_minute=restantes)

    @api.post("/signup", response_model=SignupOut, status_code=201, tags=["account"], summary="Request a key (reviewed by the owner)",
              responses=_erros(413, 422, 429, 503))
    def pedir_chave(corpo: SignupIn, request: Request) -> SignupOut:
        """No `X-API-Key` needed, and no e-mail: creates a request that the service owner approves or refuses. Keep the `claim_secret` of the
        response (it is shown only once) and use it at `POST /signup/claim` to collect the key after the approval."""
        if not serv.limitador.permitir(rotas._ip(request), "v1-signup", 5):
            raise ErroApi(429, "Too many requests: wait a minute.", "aviso")
        nome = corpo.name.strip()
        if not nome:
            raise ErroApi(422, "`name` cannot be empty.", "aviso")
        if not serv.limite_chaves_ip.permitir(rotas._ip(request)) or not serv.limite_chaves_total.permitir("*"):
            raise ErroApi(429, "Too many requests: try again in an hour.", "aviso")
        p = serv.chaves.pedir(nome)
        if p is None:
            raise ErroApi(503, "Too many requests are waiting for review: try again another day.", "aviso")
        serv.metricas.evento("api_v1", "pedido_chave")
        return SignupOut(id=p.id, claim_secret=p.segredo)

    @api.post("/signup/claim", response_model=ClaimOut, tags=["account"], summary="Collect the key of an approved request (once)",
              responses={202: {"model": ClaimOut, "description": "Still waiting for approval."}} | _erros(404, 413, 422, 429))
    def levantar_chave(corpo: ClaimIn, request: Request, resposta: Response) -> ClaimOut:
        """No `X-API-Key` needed. `202` while the request waits for approval; `200` with the key once it is approved. The key is created at that moment
        and never shown again. `404` in every other case: wrong secret, request refused, key already collected or secret expired. A person approves the
        requests: trying a few times a day is enough."""
        if not serv.limitador.permitir(rotas._ip(request), "v1-levantar", 10):
            raise ErroApi(429, "Too many requests: wait a minute.", "aviso")
        r = serv.chaves.levantar(corpo.claim_secret.strip())
        if r is None:
            raise ErroApi(404, "Nothing to collect: the secret is wrong or expired, the request was refused, or the key was already collected.", "erro")
        if r == "pendente":
            resposta.status_code = 202
            return ClaimOut(state="pending", message="Waiting for approval: try again later.")
        info, chave = r
        serv.metricas.evento("api_v1", "chave_levantada")
        return ClaimOut(state="approved", api_key=chave, key_id=info.id, daily_quota_numbers=info.quota, message="Keep this key: it is not shown again.")

    return api
