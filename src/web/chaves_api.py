"""As chaves da API pública (`/api/v1`): criam-se no painel de administração (`/api/admin/chaves`), nunca no repositório.

Da chave só se guarda o **SHA-256** (a chave em claro vê-se uma única vez, ao criá-la; nunca vai para um log, para as métricas ou para o painel) e um
prefixo curto para o dono a reconhecer. Cada chave tem uma quota de **números por dia** (UTC). Postgres com `DATABASE_URL` (Neon: sobrevive ao Render
adormecer), senão SQLite local (efémero no Render, mas a API só existe se o dono criar chaves). Uma ligação nova por operação, como em `partilhas.py`.
Quem pede uma chave em público recebe um **segredo de levantamento** (também só se guarda o SHA-256). Aprovar o pedido não cria a chave: ela só nasce quando
o segredo é apresentado (`levantar`) e segue logo nessa resposta, por isso não há nenhum momento em que a chave em claro esteja guardada à espera.
Uma chave válida fica 60 s em cache (uma revogação feita neste processo vale logo; noutro, no máximo 60 s depois).
"""
from __future__ import annotations

import hashlib
import secrets
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Literal

from .bd_simples import BaseSql

PREFIXO = "rk_"
PREFIXO_SEGREDO = "rcs_"                                 # segredo de levantamento de um pedido público
CACHE_S = 60
MAX_PEDIDOS_PENDENTES = 100                              # pedidos publicos de chave por decidir; acima disto recusam-se novos
DIAS_PEDIDO = 90                                         # depois disto um pedido (decidido ou nao) apaga-se e ja nao se levanta a chave
QUOTA_PADRAO = 100_000                                   # números por dia, por chave
QUOTA_PEDIDO_PADRAO = 2_000                              # números por dia de uma chave aprovada a partir de um pedido público (B12.1)
_ESQUEMA = (
    "CREATE TABLE IF NOT EXISTS api_chaves(id TEXT PRIMARY KEY, hash TEXT UNIQUE NOT NULL, prefixo TEXT NOT NULL, nome TEXT NOT NULL, "
    "criada BIGINT NOT NULL, ativa INTEGER NOT NULL, quota BIGINT NOT NULL)",
    "CREATE TABLE IF NOT EXISTS api_uso(chave_id TEXT NOT NULL, dia BIGINT NOT NULL, numeros BIGINT NOT NULL, lotes INTEGER NOT NULL, PRIMARY KEY(chave_id, dia))",
    "CREATE TABLE IF NOT EXISTS api_pedidos(id TEXT PRIMARY KEY, nome TEXT NOT NULL, criado BIGINT NOT NULL, estado TEXT NOT NULL, chave_id TEXT)",
    # tabela à parte (e não colunas novas em `api_pedidos`, que já existe na base): só tem linha enquanto há uma chave por levantar
    "CREATE TABLE IF NOT EXISTS api_levantamentos(pedido_id TEXT PRIMARY KEY, segredo TEXT UNIQUE NOT NULL, quota BIGINT NOT NULL)",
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
    `chave_id` só se preenche quando a chave existe; `segredo` só vem preenchido em `pedir` (não se guarda em claro)."""
    id: str
    nome: str
    criado: int
    estado: str                                          # pendente | aprovado (por levantar) | entregue | recusado
    chave_id: str | None
    segredo: str = field(default="", repr=False)


@dataclass(frozen=True)
class Aprovacao:
    """`chave` só vem preenchida nos pedidos feitos antes de haver segredo de levantamento: aí é o dono que a entrega. Senão levanta-a quem a pediu."""
    nome: str
    quota: int
    chave: tuple[InfoChave, str] | None = field(default=None, repr=False)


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

    def hoje(self) -> int:
        """O dia UTC (desde 1970) a que se desconta a quota."""
        return _dia(self._relogio())

    def consumir(self, info: InfoChave, numeros: int, dia: int | None = None) -> bool:
        """Gasta `numeros` da quota do `dia` (por omissao hoje) de forma atomica. False (e nada se gasta) se passaria da quota."""
        if numeros > info.quota:
            return False
        linhas = self._executar(
            "INSERT INTO api_uso(chave_id, dia, numeros, lotes) VALUES (%s, %s, %s, 1) ON CONFLICT (chave_id, dia) DO UPDATE "
            "SET numeros = api_uso.numeros + EXCLUDED.numeros, lotes = api_uso.lotes + 1 WHERE api_uso.numeros + EXCLUDED.numeros <= %s RETURNING numeros",
            (info.id, self.hoje() if dia is None else dia, numeros, info.quota))
        return bool(linhas)

    def devolver(self, info: InfoChave, numeros: int, dia: int | None = None, lotes: int = 1) -> None:
        """Desfaz (parte de) um `consumir`, no `dia` em que se gastou: um lote pode acabar ja depois da meia-noite. `lotes=0` se o lote chegou a arrancar
        (continua a contar como pedido, so se devolvem numeros)."""
        self._executar("UPDATE api_uso SET numeros = CASE WHEN numeros >= %s THEN numeros - %s ELSE 0 END, lotes = CASE WHEN lotes >= %s THEN lotes - %s ELSE 0 END "
                       "WHERE chave_id = %s AND dia = %s", (numeros, numeros, lotes, lotes, info.id, self.hoje() if dia is None else dia))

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
        """Regista um pedido publico (nunca cria uma chave real sozinho): o dono aprova ou recusa no painel. O `segredo` devolvido serve para levantar a
        chave depois de aprovada. None se ja ha demasiados por decidir. De caminho apaga os que tem mais de `DIAS_PEDIDO` dias."""
        agora, id_, segredo = int(self._relogio()), secrets.token_urlsafe(9), PREFIXO_SEGREDO + secrets.token_urlsafe(24)
        with self._transacao() as executar:
            executar("DELETE FROM api_pedidos WHERE criado < %s", (agora - DIAS_PEDIDO * 86400,))
            executar("DELETE FROM api_levantamentos WHERE pedido_id NOT IN (SELECT id FROM api_pedidos)")
            if int(executar("SELECT COUNT(*) FROM api_pedidos WHERE estado = 'pendente'")[0][0]) >= MAX_PEDIDOS_PENDENTES:
                return None
            executar("INSERT INTO api_pedidos(id, nome, criado, estado, chave_id) VALUES (%s, %s, %s, 'pendente', NULL)", (id_, nome, agora))
            executar("INSERT INTO api_levantamentos(pedido_id, segredo, quota) VALUES (%s, %s, 0)", (id_, _hash(segredo)))      # a quota decide-se ao aprovar
            return PedidoChave(id_, nome, agora, "pendente", None, segredo)

    def listar_pedidos(self, estado: str = "pendente") -> list[PedidoChave]:
        return [self._pedido(x) for x in
                self._executar("SELECT id, nome, criado, estado, chave_id FROM api_pedidos WHERE estado = %s ORDER BY criado LIMIT %s", (estado, 2 * MAX_PEDIDOS_PENDENTES))]

    def aprovar_pedido(self, id_: str, quota: int = QUOTA_PEDIDO_PADRAO) -> Aprovacao | None:
        """Aprova o pedido com esta quota: a chave cria-se quando quem a pediu a levantar. None se o pedido nao existe ou ja nao esta pendente.
        Tudo numa transacao que comeca por reclamar o pedido: de duas aprovacoes ao mesmo tempo so uma o apanha pendente, e se algo falhar
        o pedido volta a ficar por decidir."""
        with self._transacao() as executar:
            linhas = executar("UPDATE api_pedidos SET estado = 'aprovado' WHERE id = %s AND estado = 'pendente' RETURNING nome", (id_,))
            if not linhas:
                return None
            nome = linhas[0][0]
            if executar("UPDATE api_levantamentos SET quota = %s WHERE pedido_id = %s RETURNING pedido_id", (quota, id_)):
                return Aprovacao(nome, quota)
            info, chave = self._inserir_chave(executar, nome, quota)             # pedido antigo, sem segredo: a chave entrega-a o dono
            executar("UPDATE api_pedidos SET estado = 'entregue', chave_id = %s WHERE id = %s", (info.id, id_))
            return Aprovacao(nome, quota, (info, chave))

    def levantar(self, segredo: str) -> tuple[InfoChave, str] | Literal["pendente"] | None:
        """A chave de um pedido aprovado, criada agora e entregue **uma unica vez**. «pendente» se o dono ainda nao decidiu; None em todos os outros casos
        (segredo errado, pedido recusado, chave ja levantada, prazo passado), sem os distinguir."""
        if not segredo.startswith(PREFIXO_SEGREDO) or not 20 <= len(segredo) <= 80 or not segredo.isascii():
            return None                                                           # nem se toca na base
        h, desde = _hash(segredo), int(self._relogio()) - DIAS_PEDIDO * 86400
        with self._transacao() as executar:
            linhas = executar("UPDATE api_pedidos SET estado = 'entregue' WHERE estado = 'aprovado' AND criado >= %s "
                              "AND id = (SELECT pedido_id FROM api_levantamentos WHERE segredo = %s) RETURNING id, nome", (desde, h))
            if linhas:                                                            # de dois levantamentos ao mesmo tempo so um chega aqui
                id_, nome = linhas[0]
                quota = int(executar("DELETE FROM api_levantamentos WHERE pedido_id = %s RETURNING quota", (id_,))[0][0])
                info, chave = self._inserir_chave(executar, nome, quota)
                executar("UPDATE api_pedidos SET chave_id = %s WHERE id = %s", (info.id, id_))
                return info, chave
            pendente = executar("SELECT 1 FROM api_pedidos p JOIN api_levantamentos l ON l.pedido_id = p.id "
                                "WHERE l.segredo = %s AND p.estado = 'pendente' AND p.criado >= %s", (h, desde))
            return "pendente" if pendente else None

    def recusar_pedido(self, id_: str) -> bool:
        linhas = self._executar("UPDATE api_pedidos SET estado = 'recusado' WHERE id = %s AND estado = 'pendente' RETURNING id", (id_,))
        return bool(linhas)
