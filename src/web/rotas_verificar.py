"""M6: a pagina a que o QR de cada bilhete leva: confirma que o codigo foi emitido por este servico (assinatura HMAC), sem base de dados.

Uma pagina minima, sem JavaScript, na lingua do browser, que nunca se indexa nem se guarda em cache. Prova so a origem do codigo:
nao diz se o bilhete foi pago nem se ganhou (isso e de quem organiza a rifa). O endereco aceita `/V/` e `/v/`: o QR leva-o em maiusculas.
"""
from __future__ import annotations

import html

from core import i18n, qr
from fastapi import APIRouter, Depends, Request
from fastapi.responses import HTMLResponse

from . import config, seo
from .rotas import Servico, light, service

router = APIRouter(tags=["verificar"])

ETIQUETA = "?utm_source=qr"                 # igual para todos os bilhetes: conta a visita em «Campanhas», sem dizer nada do bilhete nem da rifa

_CSS = ("body{font:16px/1.5 system-ui,sans-serif;margin:0;display:grid;place-items:center;min-height:100vh;background:#f3effe;color:#1d1240}"
        "main{max-width:30rem;margin:1rem;padding:1.5rem;border-radius:14px;background:#fff;box-shadow:0 6px 24px #0002}"
        "h1{margin:0 0 .5rem;font-size:1.3rem}.ok{color:#0a7a45}.mau{color:#b3261e}.suave{color:#6b6482;font-size:.9rem}.id{font:700 1.25rem ui-monospace,monospace;letter-spacing:.05em}p{margin:.5rem 0}"
        "a{color:inherit}")


def _page(lg: str, estado: str, linhas: list[str], aviso: str, promocao: tuple[str, str], identificador: str = "") -> HTMLResponse:
    cor = {"ok": "ok", "invalido": "mau", "indisponivel": "mau"}[estado]
    titulo = html.escape(i18n.traduzir("web_qr_titulo", lg))
    href, texto = promocao
    rifa = (f'<p>{html.escape(i18n.traduzir("web_qr_id", lg))}<br><strong class="id">{html.escape(qr.identificador_legivel(identificador))}</strong></p>'
            f'<p class="suave">{html.escape(i18n.traduzir("web_qr_id_explica", lg))}</p>') if identificador else ""
    saida = (f'<!doctype html><html lang="{html.escape(lg)}"><head><meta charset="utf-8">'
             '<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">'
             '<meta name="referrer" content="no-referrer">'
             f"<title>{titulo}</title><style>{_CSS}</style></head><body><main><h1>{titulo}</h1>"
             f'<p class="{cor}"><strong>{html.escape(linhas[0])}</strong></p>{"".join(f"<p>{html.escape(x)}</p>" for x in linhas[1:])}{rifa}'
             f'<p class="suave">{html.escape(aviso)}</p>'
             f'<p class="suave"><a href="{html.escape(href, quote=True)}">{html.escape(texto)}</a></p></main></body></html>')
    return HTMLResponse(saida, status_code=200 if estado == "ok" else 404,
                        headers={"Cache-Control": "no-store", "X-Robots-Tag": "noindex, nofollow", "Referrer-Policy": "no-referrer",
                                 "X-Content-Type-Options": "nosniff"})


@router.get("/v/{codigo}", include_in_schema=False, dependencies=[Depends(light)])
@router.get("/V/{codigo}", include_in_schema=False, dependencies=[Depends(light)])
def verify_ticket(codigo: str, request: Request, serv: Servico = Depends(service)) -> HTMLResponse:
    lg = i18n.lingua_de_accept_language(request.headers.get("accept-language"))
    promocao = (seo.url_publica(request) + seo.caminho_na_lingua("/", lg) + ETIQUETA,
                i18n.traduzir("web_qr_promocao", lg, nome=i18n.traduzir("app_nome", lg)))
    chave = config.verificacao_chave()
    if not chave:
        serv.metricas.evento("verificacao", "indisponivel")
        return _page(lg, "indisponivel", [i18n.traduzir("err_qr_indisponivel", lg)], "", promocao)
    r = qr.ler(chave.encode(), codigo)
    serv.metricas.evento("verificacao", "ok" if r else "invalido")
    if r is None:
        # sem o aviso «confirma que este código foi emitido»: diria o contrário do que está por cima (#538)
        return _page(lg, "invalido", [i18n.traduzir("web_qr_invalido", lg)], "", promocao)
    aviso = i18n.traduzir("web_qr_aviso", lg)
    evento, serie, numero, identificador = r
    linhas = [i18n.traduzir("web_qr_valido", lg), i18n.traduzir("web_qr_bilhete", lg, numero=f"{serie}{numero}")]
    if evento:
        linhas.append(i18n.traduzir("web_qr_rifa", lg, evento=evento))
    return _page(lg, "ok", linhas, aviso, promocao, identificador)
