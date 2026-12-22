"""O teto do corpo de cada pedido, antes de o FastAPI o ler e interpretar.

O FastAPI junta o corpo todo em memória antes de o validar: sem teto, um pedido enorme gastava os 512 MB do servidor. Aqui recusa-se logo pelo
`Content-Length` e contam-se os bytes que chegam (o cabeçalho pode faltar ou mentir). Quase tudo o que o site envia são formulários pequenos; as exceções
são os ficheiros (que ainda passam por `limites.ler_corpo`, com o seu próprio aviso) e os pedidos que levam imagens dentro do JSON.
"""
from __future__ import annotations

import re

from core import i18n
from starlette.datastructures import Headers
from starlette.responses import JSONResponse

from . import config

MB = 1024 * 1024
OMISSAO = 1 * MB
_COM_IMAGENS = (("/api/cartaz", 20 * MB), ("/api/precario", 8 * MB), ("/api/editor", 9 * MB))      # fundo de 8 MB, 20 fotos, 5 imagens (em base64)
_UPLOAD = re.compile(r"/api/(?:sessoes|v1/batches)/[^/]+/(?:template|algarismos|digits|logotipo)/?")
_EDITOR_NA_SESSAO = re.compile(r"/api/sessoes/[^/]+/editor/?")


def teto(caminho: str) -> int:
    """Quantos bytes se aceitam no corpo de um pedido a este caminho."""
    if _UPLOAD.fullmatch(caminho):
        return (config.limite_upload_mb() + 1) * MB            # a folga deixa `ler_corpo` dar o aviso certo a quem passa por pouco
    if _EDITOR_NA_SESSAO.fullmatch(caminho):
        return 9 * MB
    return next((n for prefixo, n in _COM_IMAGENS if caminho.startswith(prefixo)), OMISSAO)


class _Excedido(Exception):
    pass


class TetoDoCorpo:
    """Middleware ASGI: 413 assim que o corpo passa do teto do caminho."""

    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send) -> None:
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return
        maximo = teto(scope["path"])
        cabecalhos = Headers(scope=scope)
        declarado = cabecalhos.get("content-length", "")
        if declarado.isascii() and declarado.isdigit() and int(declarado[:20]) > maximo:
            await self._recusar(maximo, cabecalhos, scope, receive, send)
            return
        lidos, excedido, comecou = 0, False, False

        async def receber():
            nonlocal lidos, excedido
            mensagem = await receive()
            if mensagem["type"] == "http.request":
                lidos += len(mensagem.get("body", b""))
                if lidos > maximo:
                    excedido = True
                    raise _Excedido
            return mensagem

        async def enviar(mensagem) -> None:
            nonlocal comecou
            if excedido and not comecou:                       # o FastAPI transforma a exceção num 400: a resposta certa é a de baixo
                return
            comecou = True
            await send(mensagem)

        try:
            await self.app(scope, receber, enviar)
        except _Excedido:
            pass
        if excedido and not comecou:
            await self._recusar(maximo, cabecalhos, scope, receive, send)

    @staticmethod
    async def _recusar(maximo: int, cabecalhos: Headers, scope, receive, send) -> None:
        escolhida = cabecalhos.get("x-lingua", "")
        lg = escolhida if escolhida in i18n.LINGUAS else i18n.lingua_de_accept_language(cabecalhos.get("accept-language"))
        texto = i18n.traduzir("web_demasiado_grande", lg, mb=maximo // MB)
        await JSONResponse({"detail": texto, "tipo": "aviso"}, status_code=413)(scope, receive, send)
