"""Uma tabelinha no Postgres (`DATABASE_URL`, Neon) ou, sem ela, num SQLite local: o mesmo SQL para os dois (`%s` vira `?`).

Uma ligação nova por operação (o Neon suspende a computação e corta as ligações inativas) e o esquema cria-se na primeira (`CREATE TABLE IF NOT EXISTS`).
Usado pelas chaves da API (`chaves_api.py`) e pelos textos de SEO editáveis (`seo_bd.py`).
"""
from __future__ import annotations

import sqlite3
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from pathlib import Path

PRAZO_SQL_S = 60.0                                           # quanto pode demorar um comando antes de o Postgres o cancelar (a cópia semanal e o restauro têm mais: `copia.PRAZO_SQL_S`)
# uma ligação muda (a rede caiu sem avisar) dá erro ao fim de cerca de um minuto, em vez de prender quem espera. É tudo do lado de cá (libpq): serve com e sem o pooler do Neon
_LIGACAO = {"connect_timeout": 10, "keepalives": 1, "keepalives_idle": 30, "keepalives_interval": 10, "keepalives_count": 3, "tcp_user_timeout": 30_000}


def ligar(url: str, prazo_s: float = PRAZO_SQL_S):
    """A única maneira de abrir uma ligação ao Postgres: com prazos e já dentro de uma transação (`with ligar(url) as lig:` grava ao sair e desfaz tudo numa exceção)."""
    import psycopg                                           # so com DATABASE_URL: sem ela a app nem precisa do driver

    lig = psycopg.connect(url, **_LIGACAO)
    try:
        limitar(lig, prazo_s)
    except BaseException:
        lig.close()
        raise
    return lig


def limitar(lig, prazo_s: float = PRAZO_SQL_S) -> None:
    """Põe o `statement_timeout` na transação que vai começar (não faz nada a meio de uma). `SET LOCAL` e não `options=-c …` no arranque nem `SET`: o pooler do Neon
    (PgBouncer em modo de transação) recusa a ligação com o primeiro e passa o segundo a quem usar a seguir a mesma ligação ao servidor."""
    from psycopg.pq import TransactionStatus

    if lig.info.transaction_status == TransactionStatus.IDLE:
        lig.execute(f"SET LOCAL statement_timeout = {int(prazo_s * 1000)}", prepare=False)


class BaseSql:
    ESQUEMA: tuple = ()

    def __init__(self, url_bd: str = "", caminho: Path | None = None):
        if not url_bd and caminho is None:
            raise ValueError("precisa de url_bd ou de um caminho SQLite")
        self._url, self._caminho = url_bd, caminho
        self._pronto = False

    @property
    def persistente(self) -> bool:
        return bool(self._url)

    def _executar(self, sql: str, args: tuple = ()) -> list[tuple]:
        with self._transacao() as executar:
            return executar(sql, args)

    @contextmanager
    def _transacao(self) -> Iterator[Callable[..., list[tuple]]]:
        """Vários comandos numa só transação (`with self._transacao() as executar:`): ou ficam todos gravados ou, se algo falhar a meio, nenhum."""
        if self._url:
            with ligar(self._url) as lig:                    # grava ao sair; uma excecao desfaz tudo
                self._criar_esquema(lig)
                yield lambda sql, args=(): self._linhas(lig.execute(sql, args))
            self._pronto = True
            return
        self._caminho.parent.mkdir(parents=True, exist_ok=True)
        lig = sqlite3.connect(self._caminho, timeout=10)
        try:
            self._criar_esquema(lig)
            yield lambda sql, args=(): self._linhas(lig.execute(sql.replace("%s", "?"), args))
            lig.commit()
            self._pronto = True
        finally:
            lig.close()                                      # sem `commit`, o SQLite desfaz o que ficou a meio

    def _criar_esquema(self, lig) -> None:
        if not self._pronto:                                 # so passa a `True` depois de gravado: uma transacao desfeita leva o esquema consigo
            for s in self.ESQUEMA:
                lig.execute(s)

    @staticmethod
    def _linhas(cur) -> list[tuple]:
        return cur.fetchall() if cur.description else []
