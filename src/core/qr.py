"""M6: um QR em cada bilhete que leva a uma pagina que confirma que o codigo foi emitido por este servico, SEM base de dados.

O codigo do bilhete assina-se (HMAC-SHA256 com uma chave so do servidor, `VERIFICACAO_CHAVE`) e leva tudo o que mostra:
    https://<site>/V/<evento.serie.numero em base32>.<assinatura em base32>
Tudo em MAIUSCULAS (base32 so tem A-Z e 2-7, e o endereco aceita-se em maiusculas): o QR usa o modo alfanumerico, que e ~40 % mais
pequeno, e por isso lê-se melhor num bilhete pequeno. Verificar = recalcular a assinatura (nao ha nada guardado). Isto prova que o codigo
saiu deste servico para aquele bilhete; NAO prova que foi pago nem que ganhou.
Cada rifa pode ter um identificador ao acaso (8 letras e numeros, `Qr.identificador`), que vai dentro do codigo e aparece na pagina: distingue
duas rifas com o mesmo nome e os mesmos numeros. Nao se guarda no servidor: quem organiza guarda-o para reimprimir a mesma rifa.
O QR desenha-se em vetor (quadrados no PDF) num canto de cada rifa, como o logotipo: so em modo folha (template de uma rifa).
"""
from __future__ import annotations

import base64
import hashlib
import hmac
import re
import unicodedata
from dataclasses import dataclass
from typing import NamedTuple

from .motor import ErroRifas

POSICOES = ("se", "sd", "ie", "id")
TAMANHO_MIN, TAMANHO_MAX, TAMANHO_PADRAO = 20, 40, 28           # lado do QR em % da altura da rifa
MAX_EVENTO = 20            # letras do nome dentro do codigo (ate #462 eram 16, e «Festa de Sao Joao» tem 17): os codigos antigos cabem na mesma
_EVENTO_OK = re.compile(r"[A-Za-z0-9 \-]{0,%d}" % MAX_EVENTO)
_SERIE_OK = re.compile(r"[A-Za-z .\-/]{0,6}")
_NUMERO_OK = re.compile(r"[0-9]{1,12}[A-Za-z .\-/]{0,6}")        # com o sufixo, se o houver («0001-A»)
_SEP = "|"
# letras latinas que a NFKD nao decompoe (o traco ou a ligadura fazem parte da letra): como se escrevem so com ASCII
_SEM_DECOMPOSICAO = str.maketrans({"ß": "ss", "ẞ": "SS", "æ": "ae", "Æ": "AE", "œ": "oe", "Œ": "OE", "ø": "o", "Ø": "O", "ł": "l", "Ł": "L",
                                   "đ": "d", "Đ": "D", "ð": "d", "Ð": "D", "þ": "th", "Þ": "Th", "ı": "i", "ħ": "h", "Ħ": "H",
                                   "ŧ": "t", "Ŧ": "T", "ŋ": "n", "Ŋ": "N", "ə": "e", "Ə": "E"})
_ID_OK = re.compile(r"[A-Z2-7]{8}")            # 40 bits em base32: 5 bytes dentro do codigo (sem 0, 1, 8 nem 9, faceis de confundir com letras)
_COM_ID = b"\xff"                              # 1.o byte de um codigo com identificador; os outros sao ASCII e nunca comecam assim


class Bilhete(NamedTuple):
    """O que um codigo emitido diz do bilhete."""
    evento: str
    serie: str
    numero: str
    identificador: str = ""    # "" = um codigo sem identificador (todos os anteriores a ele existir)


@dataclass(frozen=True)
class Qr:
    base: str                  # o endereco publico do site, sem barra final (https://...)
    chave: bytes
    evento: str = ""           # o nome curto da rifa (so letras, numeros, espacos e hifen; ate `MAX_EVENTO`)
    posicao: str = "ie"        # um canto (`POSICOES`) ou `lugares.AUTO` (um sitio livre)
    tamanho: int = TAMANHO_PADRAO
    identificador: str = ""    # ja limpo (`identificador_limpo`); "" = codigos iguais aos de antes de haver identificador


def identificador_limpo(texto: str) -> str:
    """O identificador escrito por uma pessoa (minusculas, espacos e hifen aceitam-se) -> 8 caracteres, ou "" se nao ha. Levanta err_qr_id."""
    limpo = re.sub(r"[\s\-]", "", texto).upper()
    if limpo and not _ID_OK.fullmatch(limpo):
        raise ErroRifas("err_qr_id")
    return limpo


def identificador_legivel(identificador: str) -> str:
    """«K7QM2XWP» -> «K7QM-2XWP», como se mostra e se escreve."""
    return f"{identificador[:4]}-{identificador[4:]}" if identificador else ""


def evento_limpo(nome: str) -> str:
    """O nome da rifa reduzido ao que o QR aceita: ASCII (letras, numeros, espaco, hifen), ate `MAX_EVENTO`. As letras latinas perdem so o acento
    («São João» -> «Sao Joao»); as de alfabetos sem correspondencia em ASCII (grego, cirilico, chines...) saem. So se decompoem letras: «½» nao vira «12».
    O corte e no fim, porque uma letra pode dar duas («ß» -> «ss»)."""
    simples = "".join(unicodedata.normalize("NFKD", c) if c.isalpha() else c for c in nome.translate(_SEM_DECOMPOSICAO))
    ascii_ = "".join(c for c in simples if c.isascii() and (c.isalnum() or c in " -"))
    return " ".join(ascii_.split())[:MAX_EVENTO].strip()


def perde_letras(nome: str) -> bool:
    """O nome tem letras ou algarismos que `evento_limpo` tira por nao terem forma em ASCII (grego, cirilico, chines...): avisa-se quem escreve (#555).
    Cortar no tamanho maximo nao conta."""
    return any(c.isalnum() and not evento_limpo(c) for c in nome)


def _b32(dados: bytes) -> str:
    return base64.b32encode(dados).decode("ascii").rstrip("=")


def _de_b32(texto: str) -> bytes:
    return base64.b32decode(texto + "=" * (-len(texto) % 8), casefold=True)


def _assinar(chave: bytes, payload: bytes) -> str:
    return _b32(hmac.new(chave, payload, hashlib.sha256).digest()[:10])           # 80 bits: de sobra para impedir falsificacoes


def codigo(chave: bytes, evento: str, serie: str, numero: str, identificador: str = "") -> str:
    """O codigo de um bilhete: «<payload em base32>.<assinatura em base32>» (so A-Z, 2-7 e o ponto)."""
    payload = _SEP.join((evento_limpo(evento), serie, numero)).encode("ascii")
    if identificador:                                   # em bytes e nao em letras: o QR fica quase do mesmo tamanho
        payload = _COM_ID + _de_b32(identificador) + payload
    return f"{_b32(payload)}.{_assinar(chave, payload)}"


def ler(chave: bytes, texto: str) -> Bilhete | None:
    """O bilhete de um codigo (com ou sem identificador) se o codigo foi emitido com esta chave e nao foi alterado; senao None. Nunca levanta."""
    try:
        parte, _, assinatura = texto.strip().partition(".")
        if not parte or not assinatura or len(texto) > 120:
            return None
        payload = _de_b32(parte)
        if not hmac.compare_digest(_assinar(chave, payload).encode(), assinatura.upper().encode()):
            return None
        identificador = ""
        if payload.startswith(_COM_ID):
            identificador, payload = _b32(payload[1:6]), payload[6:]
            if not _ID_OK.fullmatch(identificador):
                return None
        evento, serie, numero = payload.decode("ascii").split(_SEP)
        if not (_EVENTO_OK.fullmatch(evento) and _SERIE_OK.fullmatch(serie) and _NUMERO_OK.fullmatch(numero)):
            return None
        return Bilhete(evento, serie, numero, identificador)
    except Exception:  # noqa: BLE001 - lixo vindo de fora: simplesmente nao e valido
        return None


def verificar(chave: bytes, texto: str) -> tuple | None:
    """(evento, serie, numero) de um codigo emitido com esta chave, ou None (ver `ler`)."""
    b = ler(chave, texto)
    return None if b is None else b[:3]


def url(qr: Qr, serie: str, numero: str) -> str:
    """O endereco que o QR leva, em maiusculas (modo alfanumerico do QR)."""
    return f"{qr.base}/V/{codigo(qr.chave, qr.evento, serie, numero, qr.identificador)}".upper()


def modulos(texto: str) -> list:
    """A matriz do QR (True = quadrado escuro), correcao de erros L. O `segno` so se importa aqui."""
    import segno
    # mask fixa: sem ela o segno avalia as 8 mascaras (4,5 ms por QR; com 30 000 bilhetes sao minutos). Qualquer mascara e valida.
    return [[bool(c) for c in linha] for linha in segno.make(texto, error="l", micro=False, mask=3).matrix]


def ops_pdf(matriz: list, x: float, y: float, lado: float, silencio: int = 3) -> str:
    """Operadores PDF que desenham o QR com o canto inferior esquerdo em (x, y) e `lado` pt de lado: um fundo branco (a zona de
    silencio, para ler-se sobre qualquer template) e os quadrados escuros em faixas horizontais."""
    n = len(matriz)
    m = lado / (n + 2 * silencio)
    f = lambda v: f"{v:.2f}".rstrip("0").rstrip(".") if v else "0"       # noqa: E731
    ops = [f"q 1 g {f(x)} {f(y)} {f(lado)} {f(lado)} re f 0 g"]
    for r, linha in enumerate(matriz):
        yy = y + lado - (silencio + r + 1) * m
        c = 0
        while c < n:
            if linha[c]:
                fim = c
                while fim + 1 < n and linha[fim + 1]:
                    fim += 1
                ops.append(f"{f(x + (silencio + c) * m)} {f(yy)} {f((fim - c + 1) * m)} {f(m)} re")
                c = fim + 1
            else:
                c += 1
    ops.append("f Q\n")
    return "\n".join(ops)
