"""B8: as etiquetas numeradas. Uma pré-visualização em PNG da etiqueta (desenhada no processo do motor: o PDFium só lá), com quantas cabem numa A4, e
«usar estas etiquetas», que cria o template da etiqueta (com o 0001 uma vez) e os algarismos na sessão e continua como se tivessem sido carregados: a
partir daí é o motor das rifas que numera e enche cada folha com o máximo que couber (`core/etiquetas.py`). Aceita a sugestão (tamanho, estilo, textos,
cor) ou um desenho próprio do editor (`desenho`). Os textos só entram no PDF; as métricas levam só o formato e quantas cabem por folha.
"""
from __future__ import annotations

import asyncio

from core import ErroRifas, etiquetas, i18n
from fastapi import APIRouter, Depends, Response
from pydantic import BaseModel, Field

from . import trabalhos
from .modelos import ErroApi, Sessao
from .rotas import (Novo, Servico, _busy, _session, light, pedir_imagem, language,
                    contar_ficheiros, heavy, service, trocar_ficheiros)
from .rotas_editor import PedidoEditor
from .sessoes import vista

router = APIRouter(prefix="/api", tags=["etiquetas"])


class PedidoNumeradas(BaseModel):
    formato: str = Field(etiquetas.FORMATO_PADRAO, max_length=10)
    largura_mm: float = 0
    altura_mm: float = 0
    estilo: str = Field("moldura", max_length=10)
    titulo: str = Field("", max_length=etiquetas.MAX_TITULO_NUMERADA + 10)      # o limite a sério (e a mensagem) é o de `core.etiquetas`
    texto: str = Field("", max_length=etiquetas.MAX_TEXTO_NUMERADA + 10)
    cor: str = Field(etiquetas.COR_NUMERADA, max_length=7)
    barras: bool = False
    desenho: PedidoEditor | None = None                                          # o template próprio (um desenho do editor); com ele, o resto não conta

    def pedido(self) -> dict:
        d = self.model_dump(exclude={"desenho"})
        if self.desenho is not None:
            d["desenho"] = self.desenho.desenho()
        return d


@router.post("/etiquetas/previa.png", dependencies=[Depends(light)])
async def preview(pedido: PedidoNumeradas, serv: Servico = Depends(service), lg: str = Depends(language)) -> Response:
    """O PNG da etiqueta (só se desenha, nada se guarda) e, nos cabeçalhos, quantas cabem numa A4 com a margem por omissão (`X-Por-Folha`) e, se houver
    sítio para o código de barras, `X-Barras: 1`."""
    r = await pedir_imagem(serv, lg, trabalhos.etiqueta_numerada_png, pedido.pedido(), lg)
    cabecalhos = {"Cache-Control": "no-store", "X-Content-Type-Options": "nosniff", "X-Por-Folha": str(int(r[2]))}
    if r[3:] == (True,):
        cabecalhos["X-Barras"] = "1"
    return Response(r[1], media_type="image/png", headers=cabecalhos)


def _build_files(d: dict, lg: str) -> tuple[str, int, bytes, bytes]:
    with i18n.com_lingua(lg):
        codigo, desenho = etiquetas.numeradas_de_dict(d)
        return (codigo, etiquetas.por_folha(desenho.largura, desenho.altura), etiquetas.criar_template_numerada(desenho),
                etiquetas.criar_algarismos_numerada())


@router.post("/sessoes/{id_}/etiquetas", response_model=Sessao, dependencies=[Depends(heavy)])
async def use(id_: str, pedido: PedidoNumeradas, serv: Servico = Depends(service), lg: str = Depends(language)) -> Sessao:
    """«Usar estas etiquetas»: o template da etiqueta e os algarismos passam a ser os da sessão (como se tivessem sido carregados)."""
    s, pasta = _session(serv, id_)
    if s.a_correr:
        raise _busy(lg)
    try:
        codigo, por_folha, template, algarismos = await asyncio.to_thread(_build_files, pedido.pedido(), lg)
    except ErroRifas as e:
        raise ErroApi(422, e.em(lg), "aviso") from None
    await trocar_ficheiros(serv, s, lg, Novo(template, f"etiquetas-{codigo}.pdf"), Novo(algarismos, f"etiquetas-{codigo}-algarismos.pdf"))
    contar_ficheiros(serv, s, template, algarismos)
    serv.metricas.evento("etiquetas_numeradas", codigo, v1=float(por_folha))
    return vista(s, lg, pasta)
