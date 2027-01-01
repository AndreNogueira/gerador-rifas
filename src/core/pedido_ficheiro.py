"""Guardar e abrir o pedido num ficheiro (app Windows 2.6; no site é «Copiar ligação»): os valores do formulário e das opções «Extras», em JSON.

Nunca leva o template, o ficheiro dos algarismos, a pasta de destino nem o logótipo (são caminhos do computador de quem guarda e o template nunca se
guarda); leva o resto: números, modo, papel, margem, nome dos ficheiros, séries, sufixo, números a saltar, passo, cores, marcas de corte, formato de folha picotada (o desvio não: é da impressora), ordem dos números, texto do verso, código de barras e canto/tamanho do logótipo.
Ao abrir, o que não se conhece ignora-se e cada valor é validado (tipo, tamanho, forma), de modo que um ficheiro alterado à mão não estraga a app.
"""
from __future__ import annotations

import json
import re

from . import lugares, marca, picotadas, series, verso
from .i18n import t
from .motor import PAPEIS, ErroRifas
from .pedido import inteiro_ou_nada

FORMATO = "gerador-de-rifas-pedido"
VERSAO = 1
MAX_BYTES = 20_000
EXTENSAO = ".rifas"

_NUM = re.compile(r"\d{1,9}")
_COR = re.compile(r"#[0-9a-fA-F]{6}")
_MODOS = ("varios", "unico")
_PAPEIS = tuple(PAPEIS)
MAX_NOME = 120
MAX_PREFIXOS = series.MAX_SERIES * (series.MAX_PREFIXO + 2)          # todas as séries, separadas por «, »
MAX_SALTAR = series.MAX_SALTAR * len("999999999-999999999, ")        # todos os intervalos que o motor aceita


# os campos com um número: a chave do nome com que aparecem na janela
_ROTULOS = {"inicio": "de", "fim": "ate", "digitos": "algarismos", "max_ficheiro": "max_ficheiro", "margem": "lay_margem", "porfolha": "lay_por_folha",
            "logo_tam": "web_logo_tamanho"}


def _texto(maximo: int):
    return lambda v: isinstance(v, str) and len(v) <= maximo and "\x00" not in v


CAMPOS = {                       # campo -> validação (True se o valor serve)
    "inicio": lambda v: isinstance(v, str) and bool(_NUM.fullmatch(v)),
    "fim": lambda v: isinstance(v, str) and bool(_NUM.fullmatch(v)),
    "digitos": lambda v: isinstance(v, str) and bool(_NUM.fullmatch(v)),
    "max_ficheiro": lambda v: isinstance(v, str) and bool(_NUM.fullmatch(v)),
    "modo": lambda v: v in _MODOS,
    "papel": lambda v: v in _PAPEIS,
    "margem": lambda v: isinstance(v, str) and bool(re.fullmatch(r"\d{1,3}([.,]\d{1,2})?", v)),
    "porfolha": lambda v: isinstance(v, str) and (v == "" or bool(_NUM.fullmatch(v))),
    "nome": _texto(MAX_NOME),
    "prefixos": _texto(MAX_PREFIXOS),
    "saltar": _texto(MAX_SALTAR),
    "passo": lambda v: isinstance(v, str) and bool(re.fullmatch(r"[1-9][0-9]{0,3}", v)) and int(v) <= series.MAX_PASSO,
    "sufixo": _texto(series.MAX_PREFIXO),
    "verso": _texto(verso.MAX_TEXTO),
    "cor_serie": lambda v: isinstance(v, bool),
    "marcas": lambda v: isinstance(v, bool),
    "barras": lambda v: isinstance(v, bool),
    "picotada": lambda v: v == "" or isinstance(v, str) and v in picotadas.FORMATOS,
    "por_pilha": lambda v: isinstance(v, bool),
    "cor_numeros": lambda v: isinstance(v, str) and (v == "" or bool(_COR.fullmatch(v))),
    "logo_pos": lambda v: v in (*marca.POSICOES, lugares.AUTO),
    "logo_tam": lambda v: isinstance(v, str) and bool(_NUM.fullmatch(v)),
}


def _como_a_app_le(campo: str, v: str, modo: str) -> str:
    """O texto do campo escrito da forma que o ficheiro aceita, com o mesmo valor que a app lhe dá («99999 » → «99999», «1_000» → «1000»)."""
    if campo == "saltar":
        return ", ".join(str(a) if a == b else f"{a}-{b}" for a, b in series.ler_saltar(v))
    if campo == "prefixos":
        return ", ".join(series.ler_prefixos(v))
    if campo == "passo":
        return str(series.ler_passo(v))
    if campo == "sufixo":
        return series.ler_sufixo(v)
    if campo == "verso":
        return verso.limpo(v)
    if campo == "logo_tam":                                          # vazio ou o que não é um número: a app usa o tamanho por omissão
        n = inteiro_ou_nada(v.strip())
        return str(marca.TAMANHO_PADRAO if n is None else n)
    if campo in ("nome", "cor_numeros") or (campo == "porfolha" and not v.strip()):
        return v.strip()
    try:
        return str(int(v))
    except ValueError:
        return "300" if campo == "max_ficheiro" and modo == "unico" else v      # num só ficheiro o máximo não conta (a caixa está desativada)


def normalizar(campos: dict) -> dict:
    """Os `campos` prontos a guardar. O que não coubesse no ficheiro ficava de fora sem ninguém saber (#447): levanta o erro desse campo."""
    prontos = dict(campos)
    for k, serve in CAMPOS.items():
        if k not in prontos or serve(prontos[k]):
            continue
        if isinstance(prontos[k], str):
            prontos[k] = _como_a_app_le(k, prontos[k], str(campos.get("modo")))
        if not serve(prontos[k]):
            raise ErroRifas("int_invalido", campo=t(_ROTULOS[k])) if k in _ROTULOS else ErroRifas({"cor_numeros": "err_cor", "verso": "err_verso_comprido"}.get(k, "err_nome"))
    return prontos


def para_bytes(campos: dict) -> bytes:
    """O ficheiro (UTF-8) com os `campos` que se conhecem e servem; o resto fica de fora."""
    uteis = {k: v for k, v in campos.items() if k in CAMPOS and CAMPOS[k](v)}
    return (json.dumps({"formato": FORMATO, "versao": VERSAO, "campos": uteis}, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def de_bytes(dados: bytes) -> dict:
    """Os campos de um ficheiro de pedido. `err_pedido_ficheiro` se não é um ficheiro nosso (ou é grande demais ou está estragado)."""
    if not isinstance(dados, (bytes, bytearray)) or len(dados) > MAX_BYTES:
        raise ErroRifas("err_pedido_ficheiro", ext=EXTENSAO)
    try:
        d = json.loads(bytes(dados).decode("utf-8-sig"))
    except (ValueError, UnicodeDecodeError):
        raise ErroRifas("err_pedido_ficheiro", ext=EXTENSAO) from None
    if not isinstance(d, dict) or d.get("formato") != FORMATO or not isinstance(d.get("campos"), dict):
        raise ErroRifas("err_pedido_ficheiro", ext=EXTENSAO)
    campos = {k: v for k, v in d["campos"].items() if k in CAMPOS and CAMPOS[k](v)}
    if not campos:
        raise ErroRifas("err_pedido_ficheiro", ext=EXTENSAO)
    if "margem" in campos:
        campos["margem"] = campos["margem"].replace(",", ".")
    return campos
