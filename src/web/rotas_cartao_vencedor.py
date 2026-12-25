"""B11.4: o cartão do vencedor — PDF de 1 página com o prémio, o número sorteado (do sorteio verificável, feito no browser) e,
se se escrever o nome do evento e o servidor tiver `VERIFICACAO_CHAVE`, o QR de verificação já existente (`core.qr`).

**Sem sessão**: tudo sai do corpo do pedido, como o preçário (`rotas_precario.py`); nada se guarda. Só reportlab (sem PDFium),
por isso não precisa do processo isolado do motor — como o PDF do preçário.
"""
from __future__ import annotations

import asyncio

from core import ErroRifas, cartao_vencedor, i18n, letras
from core import qr as qr_mod
from fastapi import APIRouter, Depends, Request, Response
from pydantic import BaseModel, Field

from . import config, seo
from .modelos import ErroApi
from .rotas import heavy, language

router = APIRouter(prefix="/api", tags=["cartao-vencedor"])


class PedidoCartaoVencedor(BaseModel):
    premio: str = Field("", max_length=cartao_vencedor.MAX_PREMIO + 10)
    numero: str = Field("", max_length=12)
    desenho: str = Field("bosque", max_length=20)
    evento: str = Field("", max_length=cartao_vencedor.MAX_EVENTO + 10)
    identificador: str = Field("", max_length=20)   # o identificador da rifa (opcional), como o dos bilhetes


def _qr_do_evento(evento: str, identificador: str, request: Request) -> qr_mod.Qr | None:
    """O QR de verificação, se há evento e o servidor tem `VERIFICACAO_CHAVE`; senão None (o cartão sai sem QR, não é erro)."""
    if not evento.strip():
        return None
    chave = config.verificacao_chave()
    if not chave:
        return None
    return qr_mod.Qr(seo.url_publica(request), chave.encode(), qr_mod.evento_limpo(evento), "ie", qr_mod.TAMANHO_PADRAO, identificador)


def _build_pdf(pedido: PedidoCartaoVencedor, qr: qr_mod.Qr | None, lg: str) -> bytes:
    with i18n.com_lingua(lg):
        p = cartao_vencedor.Pedido(premio=pedido.premio, numero=pedido.numero, desenho=pedido.desenho or "bosque",
                                   evento=pedido.evento, qr=qr)
        return cartao_vencedor.gerar(p, rotulo_premio=letras.rotulo("web_cartao_premio", lg), rotulo_numero=letras.rotulo("web_cartao_rotulo_numero", lg))


@router.post("/cartao-vencedor.pdf", dependencies=[Depends(heavy)])
async def pdf(pedido: PedidoCartaoVencedor, request: Request, lg: str = Depends(language)) -> Response:
    """O PDF do cartão do vencedor, descarregado (nada se guarda)."""
    try:
        qr = _qr_do_evento(pedido.evento, qr_mod.identificador_limpo(pedido.identificador), request)
        dados = await asyncio.to_thread(_build_pdf, pedido, qr, lg)
    except ErroRifas as e:
        raise ErroApi(422, e.em(lg), "aviso") from None
    return Response(dados, media_type="application/pdf",
                    headers={"Content-Disposition": "attachment; filename=cartao-vencedor.pdf",
                             "Cache-Control": "no-store", "X-Content-Type-Options": "nosniff"})
