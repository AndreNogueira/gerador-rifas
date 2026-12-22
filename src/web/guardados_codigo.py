"""O código do servidor de «Os meus guardados» (docs/PLANO_GUARDADOS.md §7): guarda só as opções de um
guardado - **nunca** ficheiros (o template e os algarismos ficam sempre só no dispositivo do utilizador:
IndexedDB na webapp, disco na app Windows) - para o utilizador poder usar o mesmo guardado noutro aparelho.

Postgres com `DATABASE_URL` (Neon: sobrevive ao Render adormecer), senão SQLite local (efémero no Render, mas
o código só serve para levar o guardado para outro aparelho - perder os códigos antigos não perde nada que não
esteja também no dispositivo de origem). Mesmo padrão de `chaves_api.py`/`seo_bd.py` (`BaseSql`).

Prazo: 90 dias desde que se criou (não se renova ao ler, ao contrário de `partilhas.py` - aqui o guardado
"vive" no dispositivo de origem; o código é só uma forma de o levar a outro aparelho, não precisa de durar
enquanto for usado).

A limpeza dos códigos expirados corre dentro de `criar` (como em `partilhas.py`), nunca num ciclo periódico à
parte: `AGENTS.md` §4.3 proíbe acordar o Neon de minuto a minuto sem uma escrita real a acontecer (o ciclo de
60 s de `_limpeza_periodica` em `app.py` só mexe em sessões, que são locais/em disco, nunca na base de dados).
"""
from __future__ import annotations

import json
import secrets
import time

from .bd_simples import BaseSql

DIAS = 90
TAMANHO_CODIGO = 9                       # secrets.token_urlsafe(9): 12 carateres, 72 bits
_ESQUEMA = ("CREATE TABLE IF NOT EXISTS guardados_codigo(codigo TEXT PRIMARY KEY, nome TEXT NOT NULL, opcoes TEXT NOT NULL, "
            "criado_em BIGINT NOT NULL)",)


class GuardadosCodigo(BaseSql):
    ESQUEMA = _ESQUEMA

    def __init__(self, url_bd: str = "", caminho=None, relogio=time.time):
        super().__init__(url_bd, caminho)
        self._relogio = relogio

    def _expirado_antes(self) -> int:
        return int(self._relogio()) - DIAS * 86400

    def criar(self, nome: str, opcoes: dict) -> str:
        """Guarda `nome` + `opcoes` (um dict de texto, sem bytes de ficheiro) e devolve o código novo. Também
        limpa os códigos expirados (ver nota no topo do ficheiro: só aqui, nunca num ciclo periódico à parte)."""
        dados = json.dumps(opcoes, ensure_ascii=False, separators=(",", ":"))
        agora = int(self._relogio())
        self._executar("DELETE FROM guardados_codigo WHERE criado_em < %s", (self._expirado_antes(),))
        for _ in range(5):
            codigo = secrets.token_urlsafe(TAMANHO_CODIGO)
            if self._executar("INSERT INTO guardados_codigo(codigo, nome, opcoes, criado_em) VALUES (%s, %s, %s, %s) "
                              "ON CONFLICT DO NOTHING RETURNING codigo", (codigo, nome, dados, agora)):
                return codigo
        raise RuntimeError("sem codigo livre")

    def obter(self, codigo: str) -> tuple[str, dict] | None:
        """(nome, opções) ou None se o código não existe ou já passou o prazo."""
        linhas = self._executar("SELECT nome, opcoes FROM guardados_codigo WHERE codigo = %s AND criado_em >= %s",
                                (codigo, self._expirado_antes()))
        if not linhas:
            return None
        nome, dados = linhas[0]
        return nome, json.loads(dados)

    def limpar_expirados(self) -> int:
        """Apaga os códigos com mais de 90 dias (usado pelos testes; `criar` já o faz sozinho). Devolve quantos apagou."""
        return len(self._executar("DELETE FROM guardados_codigo WHERE criado_em < %s RETURNING codigo", (self._expirado_antes(),)))
