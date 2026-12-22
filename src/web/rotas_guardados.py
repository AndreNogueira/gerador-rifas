"""Secao 7 do docs/PLANO_GUARDADOS.md: o codigo do servidor de «Os meus guardados» - so as opcoes (nunca
ficheiros), por 90 dias, para o utilizador usar o mesmo guardado noutro aparelho.
"""
from __future__ import annotations

import asyncio

from core import guardados, i18n
from core.motor import ErroRifas
from fastapi import APIRouter, Depends, Request

from .modelos import ErroApi, GuardadoCampos, GuardadoCodigo, GuardadoObtido
from .rotas import Servico, _reason, language, light, limitar_gravacoes, service

router = APIRouter(prefix="/api/guardados", tags=["guardados"])


def _opcoes(campos: GuardadoCampos) -> dict:
    g = guardados.Guardado(nome=campos.nome, inicio=campos.inicio, fim=campos.fim, digitos=campos.digitos,
                           modo=campos.modo, por_ficheiro=campos.por_ficheiro, papel=campos.papel, margem=campos.margem,
                           prefixos=campos.prefixos, saltar=campos.saltar, cor_serie=campos.cor_serie,
                           cor_numeros=campos.cor_numeros, nome_saida=campos.nome_saida)
    return guardados.opcoes(g)


@router.post("/codigo", response_model=GuardadoCodigo, dependencies=[Depends(light)])
async def create_code(campos: GuardadoCampos, request: Request, serv: Servico = Depends(service), lg: str = Depends(language)) -> GuardadoCodigo:
    """Gera um código novo com `nome` + as opções de `campos` (nunca ficheiros). 422 se o nome é inválido."""
    try:
        nome = guardados.validar_nome(campos.nome)
    except ErroRifas:
        raise ErroApi(422, i18n.traduzir("err_guardado_nome", lg, max=guardados.MAX_NOME), "aviso") from None
    limitar_gravacoes(serv, request, lg)
    try:
        codigo = await asyncio.to_thread(serv.guardados_codigo.criar, nome, _opcoes(campos))
    except UnicodeEncodeError:
        raise                                                              # texto que nao e Unicode valido: 422 (ver app.py)
    except Exception as e:  # noqa: BLE001 - a base de dados em baixo nao derruba o servidor
        raise ErroApi(503, i18n.traduzir("erro_inesperado", lg, erro=_reason(e)), "erro") from None
    return GuardadoCodigo(codigo=codigo)


@router.get("/codigo/{codigo}", response_model=GuardadoObtido, dependencies=[Depends(light)])
async def get_code(codigo: str, serv: Servico = Depends(service), lg: str = Depends(language)) -> GuardadoObtido:
    """(nome, opções) do código, ou 404 se não existe ou já passou o prazo (90 dias)."""
    try:
        resultado = await asyncio.to_thread(serv.guardados_codigo.obter, codigo)
    except Exception as e:  # noqa: BLE001
        raise ErroApi(503, i18n.traduzir("erro_inesperado", lg, erro=_reason(e)), "erro") from None
    if resultado is None:
        raise ErroApi(404, i18n.traduzir("err_guardado_codigo_invalido", lg), "aviso")
    nome, opcoes = resultado
    return GuardadoObtido(nome=nome, opcoes=opcoes)
