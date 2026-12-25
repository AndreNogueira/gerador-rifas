"""Enviar um e-mail por uma API HTTPS (Resend): o relatório diário (`relatorio.py`).

Porquê HTTPS e não SMTP: o Render gratuito bloqueia as portas de saída do SMTP (25, 465 e 587).

SEGURANÇA
 - A chave (`RESEND_API_KEY`) vive só nas variáveis do Render: nunca no código, num log nem numa resposta.
 - Um erro da API nunca sai tal e qual (pode trazer o endereço do destinatário): só a classe da exceção e o código HTTP.
"""
from __future__ import annotations

import http.client
import json
import urllib.error
import urllib.request

API = "https://api.resend.com/emails"


class ErroEmail(Exception):
    """O envio falhou (a mensagem tem só a classe do erro e o código HTTP, nunca a chave nem os endereços)."""


def _ja_aceite(erro: urllib.error.HTTPError) -> bool:
    """O 409 de uma chave que já serviu para outro conteúdo (o relatório mudou entre duas tentativas): o primeiro já foi aceite. O outro 409 é um
    pedido igual ainda a decorrer, e esse tenta-se mais tarde."""
    try:
        return json.loads(erro.read().decode("utf-8")).get("name") == "invalid_idempotent_request"
    except (http.client.HTTPException, OSError, ValueError, AttributeError):
        return False


def enviar(chave: str, de: str, para: list[str], assunto: str, html: str, texto: str, abrir=urllib.request.urlopen,
           unico: str = "") -> str:
    """Envia o e-mail (HTML + texto simples) e devolve o id que a API deu ("" se aceitou e a resposta não se leu). `abrir` só se troca nos testes.

    `unico` identifica o e-mail (só o tipo e o dia, nada pessoal): a API guarda-o 24 horas e não volta a enviar o que já aceitou, mesmo que a resposta
    nunca tenha chegado cá (https://resend.com/docs/dashboard/emails/idempotency-keys; no máximo 256 caracteres)."""
    if not chave or not para:
        raise ErroEmail("sem_configuracao")
    cabecalhos = {"Authorization": f"Bearer {chave}", "Content-Type": "application/json", "User-Agent": "gerador-rifas-relatorio"}
    if unico:
        cabecalhos["Idempotency-Key"] = unico
    pedido = urllib.request.Request(
        API, method="POST",
        data=json.dumps({"from": de, "to": para, "subject": assunto, "html": html, "text": texto}).encode("utf-8"),
        headers=cabecalhos)
    try:
        with abrir(pedido, timeout=20) as r:
            try:
                return str(json.loads(r.read().decode("utf-8")).get("id", ""))
            except (http.client.HTTPException, OSError, ValueError, AttributeError):
                return ""                                          # o estado 2xx já chegou: o e-mail foi aceite e repeti-lo era enviá-lo outra vez (#472)
    except urllib.error.HTTPError as e:
        if unico and e.code == 409 and _ja_aceite(e):
            return ""
        raise ErroEmail(f"HTTP {e.code}") from None
    except (urllib.error.URLError, http.client.HTTPException, OSError, ValueError, TypeError) as e:
        raise ErroEmail(type(e).__name__) from None
