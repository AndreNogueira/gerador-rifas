"""O calendário de atividades na webapp (bloco B7, `core/calendario_atividades.py`): a pré-visualização em PNG e o PDF. **Sem sessão**, como o preçário
(`rotas_precario.py`): tudo sai do corpo do pedido e os textos (atividades, locais, títulos) só entram no ficheiro que se desenha, nunca se guardam. A
pré-visualização desenha-se no processo do motor (o PDFium só vive lá); o PDF faz-se no próprio servidor (só o reportlab). Métricas só agregadas: a
disposição, o formato e a classe do número de atividades (nunca nomes, locais nem horas).
"""
from __future__ import annotations

import asyncio
from concurrent.futures.process import BrokenProcessPool
from typing import Annotated

from core import ErroRifas, calendario_atividades as ca, i18n
from fastapi import APIRouter, Depends, Response
from pydantic import BaseModel, Field, StringConstraints

from . import trabalhos
from .modelos import ErroApi
from .rotas import Ocupado, Servico, _busy, _raise_error, _reason, heavy, language, light, service

router = APIRouter(prefix="/api/calendario", tags=["calendario"])

# Os limites do pydantic são só uma folga contra pedidos absurdos: os a sério (e as mensagens traduzidas) são os de `core.calendario_atividades`
_FOLGA = 10


class DiaEntrada(BaseModel):
    semana: int = Field(0, ge=-1, le=7)
    data: str = Field("", max_length=10)
    titulo: str = Field("", max_length=ca.MAX_DIA + _FOLGA)
    conta: bool = True


class AtividadeEntrada(BaseModel):
    nome: str = Field("", max_length=ca.MAX_NOME + _FOLGA)
    inicio: str = Field("", max_length=8)
    fim: str = Field("", max_length=8)
    local: str = Field("", max_length=ca.MAX_LOCAL + _FOLGA)
    dias: list[int] = Field(default_factory=list, max_length=ca.MAX_DIAS)
    destaque: bool = False
    periodo: str = Field("", max_length=10)


class PedidoCalendario(BaseModel):
    dias: list[DiaEntrada] = Field(default_factory=list, max_length=ca.MAX_DIAS + 1)
    atividades: list[AtividadeEntrada] = Field(default_factory=list, max_length=ca.MAX_ATIVIDADES + 1)
    titulo: str = Field("", max_length=ca.MAX_TITULO + _FOLGA)
    subtitulo: str = Field("", max_length=ca.MAX_SUBTITULO + _FOLGA)
    rodape: str = Field("", max_length=ca.MAX_RODAPE + _FOLGA)
    desenho: str = Field("quermesse", max_length=20)
    cores: list[Annotated[str, StringConstraints(max_length=7)]] = Field(default_factory=lambda: ["", "", ""], min_length=3, max_length=3)
    formato: str = Field("A4", max_length=4)
    orientacao: str = Field("horizontal", max_length=12)
    disposicao: str = Field("lista", max_length=10)
    mostrar_fim: bool = True
    mostrar_local: bool = True
    domingo_primeiro: bool = False


def classe_de_atividades(n: int) -> str:
    """O número de atividades em classes (para as métricas, nunca o número exato junto com outros dados)."""
    return "1-5" if n <= 5 else "6-20" if n <= 20 else "21-60" if n <= 60 else "61+"


def _png_headers() -> dict:
    return {"Cache-Control": "no-store", "X-Content-Type-Options": "nosniff"}


@router.post("/previa.png", dependencies=[Depends(light)])
async def preview(pedido: PedidoCalendario, serv: Servico = Depends(service), lg: str = Depends(language)) -> Response:
    """O PNG da 1.ª página do calendário, para ver enquanto se escreve: desenha-se, não se guarda nada. Um calendário que não serve dá um aviso traduzido."""
    try:
        r = await serv.motor.curto(trabalhos.calendario_png, pedido.model_dump(), lg, 110)
    except Ocupado:
        raise _busy(lg) from None
    except (asyncio.TimeoutError, BrokenProcessPool) as e:
        raise ErroApi(500, i18n.traduzir("erro_inesperado", lg, erro=_reason(e, lg)), "erro") from None
    if r[0] != "ok":
        _raise_error(r, lg)
    return Response(r[1], media_type="image/png", headers=_png_headers())


def _build_pdf(d: dict, lg: str) -> bytes:
    with i18n.com_lingua(lg):
        return ca.criar_pdf(ca.de_dict(d, lg))


@router.post("/pdf", dependencies=[Depends(heavy)])
async def pdf(pedido: PedidoCalendario, serv: Servico = Depends(service), lg: str = Depends(language)) -> Response:
    """O PDF do calendário (1 a `MAX_PAGINAS` páginas, pronto a imprimir), descarregado."""
    try:
        dados = await asyncio.to_thread(_build_pdf, pedido.model_dump(), lg)
    except ErroRifas as e:
        raise ErroApi(422, e.em(lg), "aviso") from None
    serv.metricas.evento("calendario", pedido.disposicao if pedido.disposicao in ca.DISPOSICOES else "?",
                         pedido.formato if pedido.formato in ca.FORMATOS else "?", classe_de_atividades(len(pedido.atividades)))
    return Response(dados, media_type="application/pdf",
                    headers={"Content-Disposition": 'attachment; filename="calendario.pdf"', "Cache-Control": "no-store"})
