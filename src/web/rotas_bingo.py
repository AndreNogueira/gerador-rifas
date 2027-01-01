"""Cartões de bingo na webapp (issue #513): a pré-visualização em PNG (1.ª folha) e o PDF. **Sem sessão** e sem guardar nada: as palavras e o nome da festa
só entram no ficheiro que se desenha. O sorteador e a conferência dos cartões são todos do browser (`frontend/src/bingo.ts`). A pré-visualização
desenha-se no processo do motor (PDFium); o PDF faz-se no próprio servidor (só o reportlab). A métrica é o tipo e a classe da quantidade, nunca um texto."""
from __future__ import annotations

from typing import Literal

from core import ErroRifas, bingo
from fastapi import APIRouter, Depends, Response
from pydantic import BaseModel, Field

from . import trabalhos
from .modelos import ErroApi
from .rotas import Servico, heavy, language, light, pedir_imagem, service

router = APIRouter(prefix="/api/bingo", tags=["bingo"])
_SEM_CACHE = {"Cache-Control": "no-store", "X-Content-Type-Options": "nosniff"}


class PedidoBingo(BaseModel):
    tipo: Literal["75", "90", "palavras"] = "75"
    palavras: str = Field("", max_length=bingo.MAX_LISTA)
    tamanho: Literal[3, 4, 5] = 5
    quantos: int = Field(30, ge=1, le=bingo.MAX_CARTOES)
    por_folha: Literal[1, 2, 4, 6] = 2
    evento: str = Field("", max_length=bingo.MAX_EVENTO)
    codigo: str = Field("", max_length=20)


def _quantity_class(n: int) -> str:
    return "1-30" if n <= 30 else "31-100" if n <= 100 else "101-300" if n <= 300 else "301+"


def _build(d: dict, lg: str) -> bytes:
    return bingo.criar_pdf(bingo.de_dict(d), lg)


@router.post("/previa.png", dependencies=[Depends(light)])
async def preview(pedido: PedidoBingo, serv: Servico = Depends(service), lg: str = Depends(language)) -> Response:
    """O PNG da 1.ª folha para a pré-visualização: desenha-se, não se guarda nada."""
    r = await pedir_imagem(serv, lg, trabalhos.bingo_png, pedido.model_dump(), lg)
    return Response(r[1], media_type="image/png", headers=_SEM_CACHE)


@router.post("/pdf", dependencies=[Depends(heavy)])
async def pdf(pedido: PedidoBingo, serv: Servico = Depends(service), lg: str = Depends(language)) -> Response:
    """O PDF com todos os cartões, descarregado."""
    try:
        dados = await serv.desenhar(lg, _build, pedido.model_dump(), lg)
    except ErroRifas as e:
        raise ErroApi(422, e.em(lg), "aviso") from None
    serv.metricas.evento("bingo", pedido.tipo, _quantity_class(pedido.quantos))
    return Response(dados, media_type="application/pdf", headers={**_SEM_CACHE, "Content-Disposition": 'attachment; filename="bingo.pdf"'})
