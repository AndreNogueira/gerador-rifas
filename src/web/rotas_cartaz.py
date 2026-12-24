"""O cartaz da festa na webapp (`docs/PLANO_PROXIMA_VERSAO.md`, bloco B10): a pré-visualização em PNG e o descarregar (PDF e PNG). **Sem sessão**: tudo
sai do corpo do pedido, como o preçário (`rotas_precario.py`); os textos, o logótipo e a ligação do QR só entram no ficheiro que se desenha e nunca se
guardam. A pré-visualização desenha-se no processo do motor; o PDF faz-se no próprio servidor (só o reportlab). Métricas só agregadas: o tema, o
formato e se há QR/logótipo (nunca o título, a data, o local nem a ligação)."""
from __future__ import annotations

import asyncio
import urllib.parse
from concurrent.futures.process import BrokenProcessPool
from typing import Annotated

from core import ErroRifas, cartaz, i18n, precario
from fastapi import APIRouter, Depends, Response
from pydantic import BaseModel, Field, StringConstraints

from . import trabalhos
from .modelos import ErroApi
from .rotas import Ocupado, _raise_error, _reason, _busy, light, language, heavy, service, Servico

router = APIRouter(prefix="/api/cartaz", tags=["cartaz"])


class ItemProgramaEntrada(BaseModel):
    hora: str = Field("", max_length=cartaz.MAX_HORA)
    atividade: str = Field("", max_length=cartaz.MAX_ATIVIDADE)


class PedidoCartaz(BaseModel):
    titulo: str = Field("", max_length=cartaz.MAX_TITULO)
    subtitulo: str = Field("", max_length=cartaz.MAX_SUBTITULO)
    data_hora: str = Field("", max_length=cartaz.MAX_DATA_HORA)
    local: str = Field("", max_length=cartaz.MAX_LOCAL)
    programa: list[ItemProgramaEntrada] = Field(default_factory=list, max_length=cartaz.MAX_PROGRAMA)
    linhas: list[Annotated[str, StringConstraints(max_length=cartaz.MAX_LINHA)]] = Field(default_factory=list, max_length=cartaz.MAX_LINHAS)
    desenho: str = Field("quermesse", max_length=20)
    formato: str = Field("A4", max_length=4)
    cores: list[Annotated[str, StringConstraints(max_length=7)]] = Field(default_factory=lambda: ["", "", ""], min_length=3, max_length=3)
    logotipo: str = Field("", max_length=600_000)             # `data:image/png|jpeg;base64,…` já reduzido pelo browser: só se desenha, nunca se guarda
    logo_lugar: str = Field("cabecalho", max_length=10)
    fundo: str = Field("", max_length=11_000_000)             # a imagem de fundo própria, já reduzida pelo browser: também nunca se guarda
    link: str = Field("", max_length=cartaz.MAX_LINK)
    link_legenda: str = Field("", max_length=cartaz.MAX_LEGENDA_LINK)


@router.get("/catalogo")
def catalog(resposta: Response, lg: str = Depends(language)) -> dict:
    """Os desenhos (com as cores de omissão), os formatos, os lugares do logótipo e os limites de cada campo. Muda só com a língua: cache curta."""
    resposta.headers["Cache-Control"] = "public, max-age=300"
    resposta.headers["Vary"] = "X-Lingua, Accept-Language"
    return {
        "desenhos": [{"id": d.id, "nome": d.nome, "cores": [precario.hex_de(d.principal), precario.hex_de(d.destaque), precario.hex_de(d.papel)]}
                     for d in cartaz.DESENHOS],
        "formatos": list(cartaz.FORMATOS),
        "logo_lugares": list(cartaz.LOGO_LUGARES),
        "limites": {"titulo": cartaz.MAX_TITULO, "subtitulo": cartaz.MAX_SUBTITULO, "data_hora": cartaz.MAX_DATA_HORA, "local": cartaz.MAX_LOCAL,
                    "linha": cartaz.MAX_LINHA, "linhas": cartaz.MAX_LINHAS, "hora": cartaz.MAX_HORA, "atividade": cartaz.MAX_ATIVIDADE,
                    "programa": cartaz.MAX_PROGRAMA, "legenda_link": cartaz.MAX_LEGENDA_LINK, "link": cartaz.MAX_LINK, "fundo_mb": precario.MAX_FUNDO_BYTES // 1_000_000},
    }


def _track_event(serv: Servico, p: PedidoCartaz) -> None:
    """Só agregados (nunca o título, a data, o local nem a ligação): o tema, o formato e se há QR/logótipo/fundo próprio, combinados numa só etiqueta
    curta (até 8 combinações: baixa cardinalidade, como as outras métricas do projeto)."""
    partes = [s for s, tem in (("qr", p.link.strip()), ("logo", p.logotipo.strip()), ("fundo", p.fundo.strip())) if tem]
    serv.metricas.evento("cartaz", p.desenho, p.formato, "_".join(partes) or "nada")


def _attachment(dados: bytes, tipo: str, nome: str) -> Response:
    return Response(dados, media_type=tipo, headers={"Content-Disposition": f"attachment; filename*=UTF-8''{urllib.parse.quote(nome)}",
                                                      "Cache-Control": "no-store", "X-Content-Type-Options": "nosniff"})


async def _png(pedido: PedidoCartaz, serv: Servico, lg: str, dpi: int) -> bytes:
    try:
        r = await serv.motor.curto(trabalhos.cartaz_png, pedido.model_dump(), lg, dpi)
    except Ocupado:
        raise _busy(lg) from None
    except (asyncio.TimeoutError, BrokenProcessPool) as e:
        raise ErroApi(500, i18n.traduzir("erro_inesperado", lg, erro=_reason(e, lg)), "erro") from None
    if r[0] != "ok":
        _raise_error(r, lg)
    return r[1]


@router.post("/previa.png", dependencies=[Depends(light)])
async def preview(pedido: PedidoCartaz, serv: Servico = Depends(service), lg: str = Depends(language)) -> Response:
    """O PNG do cartaz para a pré-visualização: desenha-se, não se guarda nada."""
    return Response(await _png(pedido, serv, lg, 110), media_type="image/png", headers={"Cache-Control": "no-store", "X-Content-Type-Options": "nosniff"})


@router.post("/png", dependencies=[Depends(heavy)])
async def image(pedido: PedidoCartaz, serv: Servico = Depends(service), lg: str = Depends(language)) -> Response:
    """O PNG do cartaz (para partilhar no WhatsApp ou nas redes), descarregado."""
    dados = await _png(pedido, serv, lg, 150)
    _track_event(serv, pedido)
    return _attachment(dados, "image/png", "cartaz.png")


def _build_pdf(d: dict, lg: str) -> bytes:
    with i18n.com_lingua(lg):
        return cartaz.criar_pdf(cartaz.de_dict(d))


@router.post("/pdf", dependencies=[Depends(heavy)])
async def pdf(pedido: PedidoCartaz, serv: Servico = Depends(service), lg: str = Depends(language)) -> Response:
    """O PDF do cartaz (1 página, pronto a imprimir), descarregado."""
    try:
        dados = await asyncio.to_thread(_build_pdf, pedido.model_dump(), lg)
    except ErroRifas as e:
        raise ErroApi(422, e.em(lg), "aviso") from None
    _track_event(serv, pedido)
    return _attachment(dados, "application/pdf", "cartaz.pdf")
