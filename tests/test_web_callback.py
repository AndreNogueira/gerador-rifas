"""O `callback_url` da API v1 (B12.4): defesas contra SSRF (só https, só IPs públicos, nunca seguir redirecionamentos) e as repetições."""
import socket
import urllib.error

import pytest

pytest.importorskip("fastapi", reason="a webapp precisa do grupo `web` (uv sync)")
from web import callback


def _resolve_para(*ips):
    def falso(_host, _porta, **_kw):
        return [(socket.AF_INET, socket.SOCK_STREAM, 6, "", (ip, 443)) for ip in ips]
    return falso


def test_so_aceita_https():
    assert not callback.url_e_segura("http://exemplo.pt/hook")
    assert not callback.url_e_segura("ftp://exemplo.pt/hook")
    assert not callback.url_e_segura("https://")                 # sem anfitriao


def test_recusa_ips_privados_loopback_e_link_local(monkeypatch):
    monkeypatch.setattr(socket, "getaddrinfo", _resolve_para("10.0.0.5"))
    assert not callback.url_e_segura("https://interno.exemplo/hook")
    monkeypatch.setattr(socket, "getaddrinfo", _resolve_para("127.0.0.1"))
    assert not callback.url_e_segura("https://localhost.exemplo/hook")
    monkeypatch.setattr(socket, "getaddrinfo", _resolve_para("169.254.169.254"))       # metadados da nuvem
    assert not callback.url_e_segura("https://metadados.exemplo/hook")
    monkeypatch.setattr(socket, "getaddrinfo", _resolve_para("::1"))
    assert not callback.url_e_segura("https://loopback-v6.exemplo/hook")


def test_aceita_um_ip_publico(monkeypatch):
    monkeypatch.setattr(socket, "getaddrinfo", _resolve_para("93.184.216.34"))
    assert callback.url_e_segura("https://publico.exemplo/hook")


def test_recusa_se_um_so_dos_ips_resolvidos_for_privado(monkeypatch):
    monkeypatch.setattr(socket, "getaddrinfo", _resolve_para("93.184.216.34", "10.0.0.5"))
    assert not callback.url_e_segura("https://misto.exemplo/hook")


def test_dns_que_nao_resolve_e_recusado(monkeypatch):
    def falha(*_a, **_kw):
        raise OSError("nao resolve")
    monkeypatch.setattr(socket, "getaddrinfo", falha)
    assert not callback.url_e_segura("https://nao-existe.exemplo/hook")


def test_enviar_recusa_logo_um_url_inseguro(monkeypatch):
    monkeypatch.setattr(callback, "url_e_segura", lambda _u: False)
    chamado = []
    assert not callback.enviar("https://interno/hook", {}, abrir=lambda *a: chamado.append(a))
    assert chamado == []                                          # nunca chega a tentar ligar


class _Resposta:
    def __init__(self, status):
        self.status = status

    def __enter__(self):
        return self

    def __exit__(self, *_exc):
        return False


def test_enviar_aceita_2xx_e_recusa_outros(monkeypatch):
    monkeypatch.setattr(callback, "url_e_segura", lambda _u: True)
    assert callback.enviar("https://ok/hook", {"a": 1}, abrir=lambda *_a: _Resposta(200))
    assert not callback.enviar("https://mau/hook", {}, abrir=lambda *_a: _Resposta(500))


def test_enviar_trata_erro_de_rede_como_falha(monkeypatch):
    monkeypatch.setattr(callback, "url_e_segura", lambda _u: True)

    def rebenta(*_a):
        raise urllib.error.URLError("sem ligacao")
    assert not callback.enviar("https://offline/hook", {}, abrir=rebenta)


def test_repeticoes_tentam_outra_vez_e_desistem_com_intervalo_crescente(monkeypatch):
    monkeypatch.setattr(callback, "url_e_segura", lambda _u: True)
    tentativas = [0]
    dormidas = []

    def abrir_falha_sempre(*_a):
        tentativas[0] += 1
        raise urllib.error.URLError("sem ligacao")
    assert not callback.enviar_com_repeticoes("https://offline/hook", {}, abrir=abrir_falha_sempre, dormir=dormidas.append)
    assert tentativas[0] == callback.TENTATIVAS
    assert dormidas == list(callback.INTERVALOS_S)


def test_repeticoes_param_na_primeira_que_resulta(monkeypatch):
    monkeypatch.setattr(callback, "url_e_segura", lambda _u: True)
    tentativas = [0]

    def abrir_falha_duas_vezes(*_a):
        tentativas[0] += 1
        if tentativas[0] < 3:
            raise urllib.error.URLError("sem ligacao")
        return _Resposta(200)
    assert callback.enviar_com_repeticoes("https://instavel/hook", {}, abrir=abrir_falha_duas_vezes, dormir=lambda _s: None)
    assert tentativas[0] == 3
