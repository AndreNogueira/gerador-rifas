"""Entrega do `callback_url` de um lote da API v1 (B12.4): um `POST` com o resultado final assim que o lote acaba (`done`/`errors`/
`failed`/`cancelled`), para quem automatiza não ter de ficar a sondar `GET /batches/{id}`.

O destino é dado por quem usa a API — nunca confiar nele sem verificar: só `https://`, e o anfitrião tem de resolver (no momento do
pedido) só para IPs públicos, nunca para uma rede privada, loopback, link-local (inclui `169.254.169.254`, o IP de metadados de muitas
nuvens) ou multicast. Nunca se seguem redirecionamentos (o destino podia reencaminhar para dentro da rede interna depois de passar a
verificação). Falhas tentam-se outra vez (`TENTATIVAS`, com intervalo crescente) mas nunca derrubam o lote, que já terminou; nem o corpo
da resposta do destino, nem o próprio URL, vão para métricas ou logs.
"""
from __future__ import annotations

import ipaddress
import http.client
import json
import socket
import time
import urllib.error
import urllib.parse
import urllib.request

TENTATIVAS = 3
INTERVALOS_S = (2, 6)                     # entre as tentativas (len == TENTATIVAS - 1)
TIMEOUT_S = 5


class _SemRedirecionar(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):             # nunca seguir: podia levar para a rede interna
        return None


_opener = urllib.request.build_opener(_SemRedirecionar)


def _abrir_padrao(pedido: urllib.request.Request, timeout: float):
    return _opener.open(pedido, timeout=timeout)


def _endereco_publico(ip: str) -> bool:
    end = ipaddress.ip_address(ip)
    mapeado = getattr(end, "ipv4_mapped", None)               # IPv6 "::ffff:10.0.0.1" nao pode disfarcar um IPv4 privado
    if mapeado is not None:
        end = mapeado
    return end.is_global and not (end.is_private or end.is_loopback or end.is_link_local or end.is_multicast or end.is_reserved or end.is_unspecified)


def forma_valida(url: str) -> bool:
    """https, com anfitriao e porta validos e so com caracteres ASCII visiveis (sem espacos nem de controlo). Nao consulta a rede."""
    if not url.startswith("https://") or not all("!" <= c <= "~" for c in url):
        return False
    try:
        partes = urllib.parse.urlsplit(url)
        return bool(partes.hostname) and partes.port != 0
    except ValueError:
        return False


def url_e_segura(url: str) -> bool:
    """So aceita https, com um anfitriao que resolve, agora, so para IPs publicos. Nao protege contra DNS rebinding entre esta
    verificacao e o pedido a seguir (ligar diretamente ao IP ja verificado perderia a verificacao TLS do nome) — aceitavel para um
    callback por tentativas, nao para um pedido critico."""
    if not forma_valida(url):
        return False
    try:
        partes = urllib.parse.urlsplit(url)
        porta = partes.port or 443
    except ValueError:
        return False
    if partes.scheme != "https" or not partes.hostname:
        return False
    try:
        enderecos = socket.getaddrinfo(partes.hostname, porta, proto=socket.IPPROTO_TCP)
    except (OSError, ValueError):                            # ValueError: um nome que nao se consegue codificar (IDNA)
        return False
    return bool(enderecos) and all(_endereco_publico(e[4][0]) for e in enderecos)


def enviar(url: str, corpo: dict, abrir=_abrir_padrao) -> bool:
    """Uma só tentativa (quem chama trata as repetições). `True` = o destino respondeu 2xx."""
    if not url_e_segura(url):
        return False
    pedido = urllib.request.Request(url, data=json.dumps(corpo).encode("utf-8"), method="POST",
                                     headers={"Content-Type": "application/json", "User-Agent": "gerador-rifas-webhook/1"})
    try:
        with abrir(pedido, TIMEOUT_S) as r:
            return 200 <= r.status < 300
    except (urllib.error.URLError, http.client.HTTPException, OSError, ValueError):
        return False


def enviar_com_repeticoes(url: str, corpo: dict, abrir=_abrir_padrao, dormir=time.sleep) -> bool:
    for tentativa in range(TENTATIVAS):
        if enviar(url, corpo, abrir):
            return True
        if tentativa < len(INTERVALOS_S):
            dormir(INTERVALOS_S[tentativa])
    return False
