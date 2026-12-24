"""A cartela de 100 números na webapp (issue #371): a pré-visualização em PNG e o PDF. **Sem sessão**, como o cartaz (`rotas_cartaz.py`): os textos só
entram na folha que se desenha e nunca se guardam. A pré-visualização desenha-se no processo do motor (PDFium); o PDF faz-se no próprio servidor (só o
reportlab). A métrica é só o intervalo escolhido («0-99» ou «1-100»), nunca o que se escreveu."""
from __future__ import annotations

import asyncio
from concurrent.futures.process import BrokenProcessPool
from typing import Literal

from core import ErroRifas, cartela, i18n
from fastapi import APIRouter, Depends, Response
from pydantic import BaseModel, Field

from . import trabalhos
from .modelos import ErroApi
from .rotas import Ocupado, Servico, _busy, _raise_error, _reason, heavy, language, light, service

router = APIRouter(prefix="/api/cartela", tags=["cartela"])
_SEM_CACHE = {"Cache-Control": "no-store", "X-Content-Type-Options": "nosniff"}


class PedidoCartela(BaseModel):
    titulo: str = Field("", max_length=cartela.MAX_TITULO)
    premio: str = Field("", max_length=cartela.MAX_PREMIO)
    preco: str = Field("", max_length=cartela.MAX_PRECO)
    data: str = Field("", max_length=cartela.MAX_DATA)
    inicio: Literal[0, 1] = 0


@router.post("/previa.png", dependencies=[Depends(light)])
async def preview(pedido: PedidoCartela, serv: Servico = Depends(service), lg: str = Depends(language)) -> Response:
    """O PNG da folha para a pré-visualização: desenha-se, não se guarda nada."""
    try:
        r = await serv.motor.curto(trabalhos.cartela_png, pedido.model_dump(), lg)
    except Ocupado:
        raise _busy(lg) from None
    except (asyncio.TimeoutError, BrokenProcessPool) as e:
        raise ErroApi(500, i18n.traduzir("erro_inesperado", lg, erro=_reason(e, lg)), "erro") from None
    if r[0] != "ok":
        _raise_error(r, lg)
    return Response(r[1], media_type="image/png", headers=_SEM_CACHE)


@router.post("/pdf", dependencies=[Depends(heavy)])
async def pdf(pedido: PedidoCartela, serv: Servico = Depends(service), lg: str = Depends(language)) -> Response:
    """O PDF da cartela (1 página A4), descarregado."""
    c = cartela.de_dict(pedido.model_dump())
    try:
        dados = await asyncio.to_thread(cartela.criar_pdf, c, lg)
    except ErroRifas as e:
        raise ErroApi(422, e.em(lg), "aviso") from None
    serv.metricas.evento("cartela", "{}-{}".format(*cartela.intervalo(c)))
    return Response(dados, media_type="application/pdf", headers={**_SEM_CACHE, "Content-Disposition": 'attachment; filename="cartela.pdf"'})
