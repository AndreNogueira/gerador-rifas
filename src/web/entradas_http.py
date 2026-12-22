"""O que se responde a um pedido que não se consegue interpretar: 422 curto, sem devolver o que foi enviado.

O FastAPI, por omissão, repete no erro o valor recebido (`input`): com um corpo grande a resposta era do mesmo tamanho. E um texto com metades de caracteres
(«surrogates» soltos, que o JSON deixa passar) só rebenta ao gravar ou comparar, como erro 500.
"""
from __future__ import annotations

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

MAX_ERROS = 10


def _curto(erro: dict) -> dict:
    onde = [p if isinstance(p, int) else str(p)[:60].encode("utf-8", "replace").decode() for p in erro.get("loc", ())]
    return {"type": erro.get("type", ""), "loc": onde, "msg": str(erro.get("msg", ""))[:200].encode("utf-8", "replace").decode()}


def tratar_entradas_invalidas(app: FastAPI) -> None:
    @app.exception_handler(RequestValidationError)
    async def _invalido(_: Request, e: RequestValidationError) -> JSONResponse:
        return JSONResponse({"detail": [_curto(x) for x in e.errors()[:MAX_ERROS]]}, status_code=422)

    @app.exception_handler(UnicodeEncodeError)
    async def _texto_invalido(_: Request, e: UnicodeEncodeError) -> JSONResponse:
        return JSONResponse({"detail": "Texto inválido (não é Unicode).", "tipo": "aviso"}, status_code=422)
