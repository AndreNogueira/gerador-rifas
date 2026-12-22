"""As chaves da API pública (`/api/v1`): criam-se no painel de administração (`/api/admin/chaves`), nunca no repositório.

Da chave só se guarda o **SHA-256** (a chave em claro vê-se uma única vez, ao criá-la; nunca vai para um log, para as métricas ou para o painel) e um
prefixo curto para o dono a reconhecer. Cada chave tem uma quota de **números por dia** (UTC). Postgres com `DATABASE_URL` (Neon: sobrevive ao Render
adormecer), senão SQLite local (efémero no Render, mas a API só existe se o dono criar chaves). Uma ligação nova por operação, como em `partilhas.py`.
Uma chave válida fica 60 s em cache (uma revogação feita neste processo vale logo; noutro, no máximo 60 s depois).
"""
from __future__ import annotations

import hashlib
import secrets
import time
from dataclasses import dataclass
from pathlib import Path

from .bd_simples import BaseSql

PREFIXO = "rk_"
CACHE_S = 60
MAX_PEDIDOS_PENDENTES = 100                              # pedidos publicos de chave por decidir; acima disto recusam-se novos
DIAS_PEDIDO = 90                                         # depois disto um pedido (decidido ou nao) apaga-se
QUOTA_PADRAO = 100_000                                   # números por dia, por chave
QUOTA_PEDIDO_PADRAO = 2_000                              # números por dia de uma chave aprovada a partir de um pedido público (B12.1)
_ESQUEMA = (
    "CREATE TABLE IF NOT EXISTS api_chaves(id TEXT PRIMARY KEY, hash TEXT UNIQUE NOT NULL, prefixo TEXT NOT NULL, nome TEXT NOT NULL, "
    "criada BIGINT NOT NULL, ativa INTEGER NOT NULL, quota BIGINT NOT NULL)",
    "CREATE TABLE IF NOT EXISTS api_uso(chave_id TEXT NOT NULL, dia BIGINT NOT NULL, numeros BIGINT NOT NULL, lotes INTEGER NOT NULL, PRIMARY KEY(chave_id, dia))",
    "CREATE TABLE IF NOT EXISTS api_pedidos(id TEXT PRIMARY KEY, nome TEXT NOT NULL, criado BIGINT NOT NULL, estado TEXT NOT NULL, chave_id TEXT)",
)


@dataclass(frozen=True)
class InfoChave:
    id: str
    nome: str
    prefixo: str
    criada: int
    ativa: bool
    quota: int


@dataclass(frozen=True)
class PedidoChave:
    """Um pedido público de chave (B12.1: self-service, mas com aprovação do dono — sem isto, qualquer um criava chaves reais sem controlo).
    `chave_id` só se preenche quando aprovado (a chave em claro nunca se guarda; o dono vê-a uma única vez, na resposta de `aprovar`)."""
    id: str
    nome: str
    criado: int
    estado: str                                          # pendente | aprovado | recusado
    chave_id: str | None


def _hash(chave: str) -> str:
    return hashlib.sha256(chave.encode("utf-8")).hexdigest()


def _dia(agora: float) -> int:
    return int(agora // 86400)


class Chaves(BaseSql):
    ESQUEMA = _ESQUEMA

    def __init__(self, url_bd: str = "", caminho: Path | None = None, relogio=time.time):
        super().__init__(url_bd, caminho)
        self._relogio = relogio
        self._cache: dict = {}                            # hash -> (InfoChave, expira)

    @staticmethod
    def _info(linha: tuple) -> InfoChave:
        return InfoChave(id=linha[0], nome=linha[1], prefixo=linha[2], criada=int(linha[3]), ativa=bool(linha[4]), quota=int(linha[5]))

    _COLUNAS = "id, nome, prefixo, criada, ativa, quota"

    # -- gestao (painel de administracao)
    def criar(self, nome: str, quota: int = QUOTA_PADRAO) -> tuple[InfoChave, str]:
        """(info, chave em claro). A chave em claro so existe aqui: nao se guarda."""
        with self._transacao() as executar:
            return self._inserir_chave(executar, nome, quota)

    def _inserir_chave(self, executar, nome: str, quota: int) -> tuple[InfoChave, str]:
        """Cria a chave dentro de uma transacao ja aberta (`_transacao`)."""
        chave, agora = PREFIXO + secrets.token_urlsafe(24), int(self._relogio())
        id_ = _hash(chave)[:10]
        executar("INSERT INTO api_chaves(id, hash, prefixo, nome, criada, ativa, quota) VALUES (%s, %s, %s, %s, %s, 1, %s)",
                 (id_, _hash(chave), chave[:7], nome, agora, quota))
        return InfoChave(id_, nome, chave[:7], agora, True, quota), chave

    def listar(self) -> list[InfoChave]:
        return [self._info(x) for x in self._executar(f"SELECT {self._COLUNAS} FROM api_chaves ORDER BY criada DESC")]

    def revogar(self, id_: str) -> bool:
        linhas = self._executar("UPDATE api_chaves SET ativa = 0 WHERE id = %s AND ativa = 1 RETURNING id", (id_,))
        self._cache.clear()
        return bool(linhas)

    # -- uso (API publica)
    def autenticar(self, chave: str) -> InfoChave | None:
        """A chave valida e ativa, ou None. Aceita so o formato `rk_...` (antes de tocar na base de dados)."""
        if not chave.startswith(PREFIXO) or not 20 <= len(chave) <= 80 or not chave.isascii():
            return None
        h, agora = _hash(chave), self._relogio()
        em_cache = self._cache.get(h)
        if em_cache and em_cache[1] > agora:
            return em_cache[0]
        linhas = self._executar(f"SELECT {self._COLUNAS} FROM api_chaves WHERE hash = %s AND ativa = 1", (h,))
        info = self._info(linhas[0]) if linhas else None
        if info is not None:
            if len(self._cache) > 500:
                self._cache.clear()
            self._cache[h] = (info, agora + CACHE_S)
        return info

    def consumir(self, info: InfoChave, numeros: int) -> bool:
        """Gasta `numeros` da quota de hoje de forma atomica. False (e nada se gasta) se passaria da quota."""
        if numeros > info.quota:
            return False
        dia = _dia(self._relogio())
        linhas = self._executar(
            "INSERT INTO api_uso(chave_id, dia, numeros, lotes) VALUES (%s, %s, %s, 1) ON CONFLICT (chave_id, dia) DO UPDATE "
            "SET numeros = api_uso.numeros + EXCLUDED.numeros, lotes = api_uso.lotes + 1 WHERE api_uso.numeros + EXCLUDED.numeros <= %s RETURNING numeros",
            (info.id, dia, numeros, info.quota))
        return bool(linhas)

    def devolver(self, info: InfoChave, numeros: int) -> None:
        """Desfaz um `consumir` (o lote nao chegou a arrancar)."""
        dia = _dia(self._relogio())
        self._executar("UPDATE api_uso SET numeros = CASE WHEN numeros >= %s THEN numeros - %s ELSE 0 END, lotes = CASE WHEN lotes > 0 THEN lotes - 1 ELSE 0 END "
                       "WHERE chave_id = %s AND dia = %s", (numeros, numeros, info.id, dia))

    def uso_por_dia(self, desde_dia: int) -> list[tuple[int, int, int, int]]:
        """`(dia UTC desde 1970, numeros, lotes, chaves usadas)` de cada dia a partir de `desde_dia`, somando todas as chaves (para o painel)."""
        return [(int(d), int(n), int(lo), int(c)) for d, n, lo, c in
                self._executar("SELECT dia, SUM(numeros), SUM(lotes), COUNT(*) FROM api_uso WHERE dia >= %s GROUP BY dia ORDER BY dia", (desde_dia,))]

    def uso_hoje(self, info: InfoChave) -> tuple[int, int]:
        """(numeros, lotes) gastos hoje."""
        linhas = self._executar("SELECT numeros, lotes FROM api_uso WHERE chave_id = %s AND dia = %s", (info.id, _dia(self._relogio())))
        return (int(linhas[0][0]), int(linhas[0][1])) if linhas else (0, 0)

    # -- pedidos publicos de chave (B12.1: self-service com aprovacao do dono)
    @staticmethod
    def _pedido(linha: tuple) -> PedidoChave:
        return PedidoChave(id=linha[0], nome=linha[1], criado=int(linha[2]), estado=linha[3], chave_id=linha[4])

    def pedir(self, nome: str) -> PedidoChave | None:
        """Regista um pedido publico (nunca cria uma chave real sozinho): o dono aprova ou recusa no painel.
        None se ja ha demasiados por decidir. De caminho apaga os que tem mais de `DIAS_PEDIDO` dias."""
        self._executar("DELETE FROM api_pedidos WHERE criado < %s", (int(self._relogio()) - DIAS_PEDIDO * 86400,))
        if int(self._executar("SELECT COUNT(*) FROM api_pedidos WHERE estado = 'pendente'")[0][0]) >= MAX_PEDIDOS_PENDENTES:
            return None
        id_ = secrets.token_urlsafe(9)
        self._executar("INSERT INTO api_pedidos(id, nome, criado, estado, chave_id) VALUES (%s, %s, %s, 'pendente', NULL)",
                       (id_, nome, int(self._relogio())))
        return PedidoChave(id_, nome, int(self._relogio()), "pendente", None)

    def listar_pedidos(self, estado: str = "pendente") -> list[PedidoChave]:
        return [self._pedido(x) for x in
                self._executar("SELECT id, nome, criado, estado, chave_id FROM api_pedidos WHERE estado = %s ORDER BY criado LIMIT %s", (estado, 2 * MAX_PEDIDOS_PENDENTES))]

    def aprovar_pedido(self, id_: str, quota: int = QUOTA_PEDIDO_PADRAO) -> tuple[InfoChave, str] | None:
        """Cria a chave de verdade e fecha o pedido. None se o pedido nao existe ou ja nao esta pendente.
        Tudo numa transacao que comeca por reclamar o pedido: de duas aprovacoes ao mesmo tempo so uma o apanha pendente, e se a criacao falhar
        o pedido volta a ficar por decidir."""
        with self._transacao() as executar:
            linhas = executar("UPDATE api_pedidos SET estado = 'aprovado' WHERE id = %s AND estado = 'pendente' RETURNING nome", (id_,))
            if not linhas:
                return None
            info, chave = self._inserir_chave(executar, linhas[0][0], quota)
            executar("UPDATE api_pedidos SET chave_id = %s WHERE id = %s", (info.id, id_))
            return info, chave

    def recusar_pedido(self, id_: str) -> bool:
        linhas = self._executar("UPDATE api_pedidos SET estado = 'recusado' WHERE id = %s AND estado = 'pendente' RETURNING id", (id_,))
        return bool(linhas)
