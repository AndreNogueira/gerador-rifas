"""Tutorial e video: a lista de topicos (do `core.tutorial`) na lingua do pedido e as imagens recortadas das capturas."""
from __future__ import annotations

import functools
import re

from core import i18n, tutorial
from fastapi import APIRouter, Depends, Request, Response
from pydantic import BaseModel

from . import config
from .modelos import ErroApi
from .rotas import language

router = APIRouter(prefix="/api", tags=["ajuda"])


class Imagem(BaseModel):
    url: str
    largura: float | None = None      # largura natural em pixeis CSS (as capturas sao 2x/3x); None: deixar o browser decidir


class Topico(BaseModel):
    menu: str
    titulo: str
    texto: str
    imagens: list[Imagem]
    video: str = ""                   # URL do video desta funcionalidade (so os topicos das funcionalidades o tem), vazio se nao existe


class Tutorial(BaseModel):
    topicos: list[Topico]
    video: str = ""                   # URL do video nesta lingua (so ha pt e en), vazio se nao existe


@functools.lru_cache(maxsize=48)
def _crop(pasta: str, lg: str, estado: str, zona: str):
    from pathlib import Path
    return tutorial.recorte(Path(pasta), lg, estado, zona)


def forget_crops() -> None:
    """Os recortes que deram `None` por faltarem as capturas (os assets remotos ainda nao tinham chegado) nao ficam em cache."""
    _crop.cache_clear()


def _assets_ready(request: Request) -> None:
    """Com os assets no armazenamento de objetos, garante (ou pede, sem esperar) que ja foram descarregados."""
    assets = getattr(request.app.state, "assets", None)
    if assets is not None:
        assets.garantir()


@router.get("/tutorial", response_model=Tutorial)
def get_tutorial(request: Request, lg: str = Depends(language)) -> Tutorial:
    _assets_ready(request)
    ajuda = config.pasta_assets() / "ajuda"
    with i18n.com_lingua(lg):
        topicos = tutorial.lista_de_topicos("web")
    ids = tutorial.video_ids("web")
    pasta_video = config.pasta_assets() / "video"
    saida = []
    for (menu, titulo, texto, imagens), id_ in zip(topicos, ids, strict=True):
        lista = []
        for img in imagens:
            if img[0] == "fixa":
                lista.append(Imagem(url=f"/ajuda/{img[1]}"))
            else:
                r = _crop(str(ajuda), lg, img[1], img[2])
                if r is not None:
                    lista.append(Imagem(url=f"/api/tutorial/recorte/{lg}/{img[1]}/{img[2]}.png", largura=round(r[1])))
        v = tutorial.video_da_funcionalidade(pasta_video, "web", id_, lg) if id_ else None
        saida.append(Topico(menu=menu, titulo=titulo, texto=texto, imagens=lista, video=f"/videos/{v.name}" if v else ""))
    # o tutorial gravado do próprio site (`site_tutorial_<lg>.mp4`), quando existir; o `tutorial_<lg>.mp4` é o da app Windows (#362)
    video = tutorial.video_da_funcionalidade(pasta_video, "site", "tutorial", lg) or tutorial.ficheiro_video(pasta_video, lg)
    return Tutorial(topicos=saida, video=f"/videos/{video.name}" if video else "")


@router.get("/tutorial/recorte/{lg}/{estado}/{zona}.png")
def crop(request: Request, lg: str, estado: str, zona: str) -> Response:
    _assets_ready(request)
    if lg not in i18n.LINGUAS or estado not in (*tutorial.ESTADOS_DE_CAPTURA, *tutorial.ESTADOS_WEB) or not re.fullmatch(r"[a-z0-9]{1,20}", zona):
        raise ErroApi(404, "Imagem inexistente", "erro")
    r = _crop(str(config.pasta_assets() / "ajuda"), lg, estado, zona)
    if r is None:
        raise ErroApi(404, "Imagem inexistente", "erro")
    return Response(r[0], media_type="image/png", headers={"Cache-Control": "public, max-age=3600"})
