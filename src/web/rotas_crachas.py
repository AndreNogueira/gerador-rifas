"""Crachás, certificados e marcadores de mesa na webapp (issue #514): a pré-visualização em PNG (1.ª folha) e o PDF. **Sem sessão**: os nomes chegam no
corpo do pedido, só entram no ficheiro que se desenha e **nunca se guardam** (nem em disco, nem em registos, métricas ou mensagens de erro, que dizem só
os números das linhas). A pré-visualização desenha-se no processo do motor (PDFium); o PDF faz-se no próprio servidor (só o reportlab). A métrica é o
desenho e a classe da quantidade, nunca um texto."""
from __future__ import annotations

from typing import Literal

from core import ErroRifas, crachas
from fastapi import APIRouter, Depends, Response
from pydantic import BaseModel, Field

from . import trabalhos
from .modelos import ErroApi
from .rotas import Servico, heavy, language, light, pedir_imagem, service

router = APIRouter(prefix="/api/crachas", tags=["crachas"])
_SEM_CACHE = {"Cache-Control": "no-store", "X-Content-Type-Options": "nosniff"}
_FICHEIRO = {"cracha": "crachas.pdf", "certificado": "certificados.pdf", "mesa": "marcadores.pdf"}


class PedidoCrachas(BaseModel):
    tipo: Literal["cracha", "certificado", "mesa"] = "cracha"
    nomes: str = Field("", max_length=crachas.MAX_LISTA)
    evento: str = Field("", max_length=crachas.MAX_EVENTO)
    texto: str = Field("", max_length=crachas.MAX_TEXTO)
    frase: str = Field("", max_length=crachas.MAX_FRASE)
    data: str = Field("", max_length=crachas.MAX_DATA)


def _quantity_class(n: int) -> str:
    return "1-10" if n <= 10 else "11-50" if n <= 50 else "51-200" if n <= 200 else "201+"


def _build(d: dict, lg: str) -> tuple[bytes, int]:
    x = crachas.de_dict(d)
    return crachas.criar_pdf(x, lg), len(crachas.ler_nomes(x.nomes))


@router.post("/previa.png", dependencies=[Depends(light)])
async def preview(pedido: PedidoCrachas, serv: Servico = Depends(service), lg: str = Depends(language)) -> Response:
    """O PNG da 1.ª folha para a pré-visualização (a lista valida-se toda): desenha-se, não se guarda nada."""
    r = await pedir_imagem(serv, lg, trabalhos.crachas_png, pedido.model_dump(), lg)
    return Response(r[1], media_type="image/png", headers=_SEM_CACHE)


@router.post("/pdf", dependencies=[Depends(heavy)])
async def pdf(pedido: PedidoCrachas, serv: Servico = Depends(service), lg: str = Depends(language)) -> Response:
    """O PDF com todos os nomes, descarregado."""
    try:
        dados, n = await serv.desenhar(lg, _build, pedido.model_dump(), lg)
    except ErroRifas as e:
        raise ErroApi(422, e.em(lg), "aviso") from None
    serv.metricas.evento("crachas", pedido.tipo, _quantity_class(n))
    return Response(dados, media_type="application/pdf", headers={**_SEM_CACHE, "Content-Disposition": f'attachment; filename="{_FICHEIRO[pedido.tipo]}"'})
