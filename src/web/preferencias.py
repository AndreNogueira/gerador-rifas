"""O cookie da lingua escolhida (`rifas_lingua`, escrito pelo browser: `frontend/src/preferencias.ts`) e o unico sitio onde o servidor o usa.

Quem abre `/` (a pagina inicial em portugues, sem prefixo) e ja escolheu outra lingua no seletor vai para a sua (`/en`, `/pt-br`, ...) com um
302 (temporario, `no-store`: nunca fica em cache) e `Vary: Cookie`. O mesmo para `/criar?app=1`, o endereco onde a app instalada abre
(`start_url` do manifesto: um so para todas as linguas). Mais nada muda com o cookie: um URL com prefixo e sempre dessa lingua,
qualquer outra pagina sem prefixo e sempre portuguesa, e um robo (sem cookies) ve sempre `/` em portugues (SEO: `docs/SEO.md`). Um `/` com
parametros (ligacoes partilhadas, campanhas `utm_*`) nunca se redireciona por isto. O valor so conta se for uma das linguas conhecidas
(nada do cookie vai para o URL sem passar por `i18n.LINGUAS`); o portugues nunca redireciona.
"""
from __future__ import annotations

from core import i18n
from fastapi import Request

COOKIE_LINGUA = "rifas_lingua"
ARRANQUE_DA_APP = ("/criar", "app=1")   # o `start_url` de `manifest.webmanifest` (e de `frontend/src/i18n.tsx`)


def lingua_do_cookie(request: Request) -> str | None:
    """A lingua do cookie, se for uma das conhecidas e nao for o portugues de `/`; senao None."""
    valor = request.cookies.get(COOKIE_LINGUA, "")
    return valor if valor in i18n.LINGUAS and valor != "pt" else None


def depende_do_cookie(request: Request) -> bool:
    """So a raiz sem parametros e o endereco da app instalada mudam com o cookie da lingua."""
    return (request.url.path, request.url.query) in (("/", ""), ARRANQUE_DA_APP)


def destino_de_raiz(request: Request) -> str | None:
    """Para onde mandar um pedido a `/` (sem parametros) ou a `/criar?app=1` pelo cookie da lingua; None se fica onde esta."""
    lg = lingua_do_cookie(request) if depende_do_cookie(request) else None
    return f"/{lg}{request.url.path.rstrip('/')}" if lg else None
