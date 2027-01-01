"""Folhas de organização de uma festa na webapp (issue #515): a pré-visualização em PNG (1.ª página) e o PDF. **Sem sessão**: o que a pessoa escreve
(pode ter nomes) chega no corpo do pedido, só entra no ficheiro que se desenha e **nunca se guarda** (nem em disco, nem em registos, métricas ou
mensagens de erro, que dizem só os números das linhas). A pré-visualização desenha-se no processo do motor (PDFium); o PDF faz-se no próprio servidor
(só o reportlab). A métrica é a folha e se saiu em branco, nunca um texto."""
from __future__ import annotations

from typing import Annotated, Literal

from core import ErroRifas, organizacao
from fastapi import APIRouter, Depends, Response
from pydantic import BaseModel, Field

from . import trabalhos
from .modelos import ErroApi
from .rotas import Servico, heavy, language, light, pedir_imagem, service

router = APIRouter(prefix="/api/organizacao", tags=["organizacao"])
_SEM_CACHE = {"Cache-Control": "no-store", "X-Content-Type-Options": "nosniff"}
_FICHEIRO = {"presencas": "presencas.pdf", "tarefas": "tarefas.pdf", "leva": "quem-leva-o-que.pdf"}
Celula = Annotated[str, Field(max_length=organizacao.MAX_CELULA)]


class PedidoOrganizacao(BaseModel):
    tipo: Literal["presencas", "tarefas", "leva"] = "presencas"
    evento: str = Field("", max_length=organizacao.MAX_EVENTO)
    data: str = Field("", max_length=organizacao.MAX_DATA)
    linhas: list[tuple[Celula, Celula, Celula]] = Field(default_factory=list, max_length=organizacao.MAX_LINHAS)
    em_branco: bool = False


def _build(d: dict, lg: str) -> bytes:
    return organizacao.criar_pdf(organizacao.de_dict(d), lg)


@router.post("/previa.png", dependencies=[Depends(light)])
async def preview(pedido: PedidoOrganizacao, serv: Servico = Depends(service), lg: str = Depends(language)) -> Response:
    """O PNG da 1.ª página para a pré-visualização (o texto valida-se todo): desenha-se, não se guarda nada."""
    r = await pedir_imagem(serv, lg, trabalhos.organizacao_png, pedido.model_dump(), lg)
    return Response(r[1], media_type="image/png", headers=_SEM_CACHE)


@router.post("/pdf", dependencies=[Depends(heavy)])
async def pdf(pedido: PedidoOrganizacao, serv: Servico = Depends(service), lg: str = Depends(language)) -> Response:
    """O PDF da folha, descarregado."""
    try:
        dados = await serv.desenhar(lg, _build, pedido.model_dump(), lg)
    except ErroRifas as e:
        raise ErroApi(422, e.em(lg), "aviso") from None
    serv.metricas.evento("organizacao", pedido.tipo, "branco" if pedido.em_branco else "preenchida")
    return Response(dados, media_type="application/pdf", headers={**_SEM_CACHE, "Content-Disposition": f'attachment; filename="{_FICHEIRO[pedido.tipo]}"'})
