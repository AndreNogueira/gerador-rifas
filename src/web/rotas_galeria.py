"""M4: a galeria de templates. Uma pre-visualizacao em PNG (desenhada no processo do motor: o PDFium so la) e «usar este template»,
que cria o template e os algarismos da galeria na sessao e continua como se tivessem sido carregados.

Os textos que a pessoa escreve (titulo, organizacao, premios, data, preco, n.o da autorizacao) so entram no PDF que se desenha; nao se guardam em mais lado nenhum.
"""
from __future__ import annotations

import asyncio
from concurrent.futures.process import BrokenProcessPool
from typing import Annotated

from core import ErroRifas, galeria, i18n
from fastapi import APIRouter, Depends, Query, Response
from pydantic import BaseModel, Field, StringConstraints

from . import trabalhos
from .modelos import ErroApi, Sessao
from .rotas import (Novo, Ocupado, _raise_error, _reason, _busy, _session, light, language,
                    contar_ficheiros, heavy, service, trocar_ficheiros, Servico)
from .sessoes import vista

router = APIRouter(prefix="/api", tags=["galeria"])


class PedidoGaleria(BaseModel):
    desenho: str = Field(max_length=20)
    titulo: str = Field("", max_length=galeria.MAX_TITULO)
    organizacao: str = Field("", max_length=galeria.MAX_ORGANIZACAO)
    premios: list[str] = Field(default_factory=list, max_length=galeria.MAX_PREMIOS)
    data: str = Field("", max_length=galeria.MAX_DATA)
    preco: str = Field("", max_length=galeria.MAX_PRECO)
    autorizacao: str = Field("", max_length=galeria.MAX_AUTORIZACAO)
    tamanho: str = Field("grande", max_length=20)          # um id de `galeria.TAMANHOS`

    def textos(self) -> galeria.Textos:
        return galeria.Textos(self.titulo, self.organizacao, tuple(p[:galeria.MAX_PREMIO] for p in self.premios), self.data, self.preco, self.autorizacao)


@router.get("/galeria/previa.png", dependencies=[Depends(light)])
async def preview(desenho: str = Query(max_length=20), t: str = Query("", max_length=galeria.MAX_TITULO),
                 o: str = Query("", max_length=galeria.MAX_ORGANIZACAO),
                 p: Annotated[list[Annotated[str, StringConstraints(max_length=galeria.MAX_PREMIO)]], Query(max_length=galeria.MAX_PREMIOS)] = [],  # noqa: B006
                 d: str = Query("", max_length=galeria.MAX_DATA), v: str = Query("", max_length=galeria.MAX_PRECO),
                 a: str = Query("", max_length=galeria.MAX_AUTORIZACAO), tamanho: str = Query("grande", max_length=20),
                 serv: Servico = Depends(service), lg: str = Depends(language)) -> Response:
    """O PNG do desenho com estes textos (so se desenha, nada se guarda)."""
    try:
        r = await serv.motor.curto(trabalhos.galeria_png, desenho, galeria.Textos(t, o, tuple(p), d, v, a), lg, tamanho,
                                     110 if tamanho == "grande" else 160)
    except Ocupado:
        raise _busy(lg) from None
    except (asyncio.TimeoutError, BrokenProcessPool) as e:
        raise ErroApi(500, i18n.traduzir("erro_inesperado", lg, erro=_reason(e, lg)), "erro") from None
    if r[0] != "ok":
        _raise_error(r, lg)
    return Response(r[1], media_type="image/png", headers={
        "Cache-Control": "private, max-age=120", "Vary": "X-Lingua, Accept-Language", "X-Content-Type-Options": "nosniff"})      # os rotulos mudam com a lingua


@router.post("/sessoes/{id_}/galeria", response_model=Sessao, dependencies=[Depends(heavy)])
async def use(id_: str, pedido: PedidoGaleria, serv: Servico = Depends(service), lg: str = Depends(language)) -> Sessao:
    """«Usar este template»: o template e os algarismos da galeria passam a ser os da sessao (como se tivessem sido carregados)."""
    s, pasta = _session(serv, id_)
    if s.a_correr:
        raise _busy(lg)
    try:
        with i18n.com_lingua(lg):
            template = galeria.criar_template(pedido.desenho, pedido.textos(), lg, pedido.tamanho)
            algarismos = galeria.criar_algarismos()
    except ErroRifas as e:
        raise ErroApi(422, e.em(lg), "aviso") from None
    await trocar_ficheiros(serv, s, lg, Novo(template, f"galeria-{pedido.desenho}.pdf"), Novo(algarismos, f"galeria-{pedido.desenho}-algarismos.pdf"))
    contar_ficheiros(serv, s, template, algarismos)
    serv.metricas.evento("galeria", pedido.desenho)
    return vista(s, lg, pasta)
