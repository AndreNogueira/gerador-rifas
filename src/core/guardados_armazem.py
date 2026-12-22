"""«Os meus guardados» em disco (app Windows): `guardados.json` na pasta de dados (`core.config.pasta_de_dados`,
`RIFAS_DADOS`).

Ao contrario da webapp (bytes no IndexedDB do browser), aqui o template e os algarismos sao so **caminhos reais**
no disco do utilizador: a app Windows ja tem acesso ao sistema de ficheiros, sem o problema de privacidade do
browser (um caminho que ja nao existe fica, mas quem usar o guardado ve o aviso normal de ficheiro em falta -
este modulo nao verifica `Path.exists()`, isso e ao usar). A validacao do nome e o limite de guardados ficam em
`guardados.py` (`core.guardados`); este modulo so le/grava o ficheiro JSON e trata dos dois caminhos a mais.
"""
from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field, replace
from pathlib import Path

from .guardados import MAX_GUARDADOS, MAX_NOME, Guardado, validar_nome
from .motor import ErroRifas

NOME_FICHEIRO = "guardados.json"
_CAMPOS_GUARDADO = ("nome", "inicio", "fim", "digitos", "modo", "por_ficheiro", "papel", "margem", "prefixos",
                     "saltar", "cor_serie", "cor_numeros", "nome_saida")


@dataclass
class GuardadoComCaminhos:
    """Um guardado da app Windows: as opcoes (`core.guardados.Guardado`) mais os caminhos reais dos ficheiros -
    `""` se esse ficheiro nunca chegou a ser guardado."""
    guardado: Guardado = field(default_factory=lambda: Guardado(nome=""))
    template_caminho: str = ""
    algarismos_caminho: str = ""

    @property
    def nome(self) -> str:
        return self.guardado.nome


def _caminho_ficheiro(pasta_dados: Path) -> Path:
    return Path(pasta_dados) / NOME_FICHEIRO


def ler(pasta_dados: Path) -> list[GuardadoComCaminhos]:
    """A lista de guardados, mais recentes primeiro. [] se o ficheiro nao existe, nao e uma lista ou esta
    estragado - nunca levanta erro (como `core.config.ler_config`)."""
    try:
        bruto = json.loads(_caminho_ficheiro(pasta_dados).read_text(encoding="utf-8"))
    except Exception:
        return []
    saida = []
    for d in bruto if isinstance(bruto, list) else []:
        if not isinstance(d, dict) or not isinstance(d.get("nome"), str) or not d["nome"]:
            continue
        campos = {k: str(d.get(k, "")) for k in _CAMPOS_GUARDADO}
        try:
            atualizado_em = int(d.get("atualizado_em", 0))
        except (TypeError, ValueError):
            atualizado_em = 0
        saida.append(GuardadoComCaminhos(
            Guardado(**campos, atualizado_em=atualizado_em),
            str(d.get("template_caminho", "")),
            str(d.get("algarismos_caminho", "")),
        ))
    return sorted(saida, key=lambda g: g.guardado.atualizado_em, reverse=True)


def _gravar(pasta_dados: Path, lista: list[GuardadoComCaminhos]) -> None:
    """Cria a pasta se for preciso e grava; qualquer erro e ignorado (como `core.config.gravar_config`)."""
    try:
        caminho = _caminho_ficheiro(pasta_dados)
        caminho.parent.mkdir(parents=True, exist_ok=True)
        dados = [
            {**asdict(g.guardado), "template_caminho": g.template_caminho, "algarismos_caminho": g.algarismos_caminho}
            for g in lista
        ]
        caminho.write_text(json.dumps(dados, ensure_ascii=False, indent=2), encoding="utf-8")
    except Exception:
        pass


def guardar(pasta_dados: Path, novo: GuardadoComCaminhos) -> list[GuardadoComCaminhos]:
    """Guarda `novo` (substitui, na mesma posicao, um guardado com o mesmo nome) e devolve a lista atualizada.
    Levanta `err_guardado_nome` (nome invalido) ou `err_guardado_limite` (lista cheia e o nome e novo)."""
    nome = validar_nome(novo.guardado.nome)
    novo = replace(novo, guardado=replace(novo.guardado, nome=nome))
    lista = ler(pasta_dados)
    for i, g in enumerate(lista):
        if g.nome == nome:
            lista[i] = novo
            _gravar(pasta_dados, lista)
            return lista
    if len(lista) >= MAX_GUARDADOS:
        raise ErroRifas("err_guardado_limite", max=MAX_GUARDADOS)
    lista.append(novo)
    _gravar(pasta_dados, lista)
    return lista


def apagar(pasta_dados: Path, nome: str) -> list[GuardadoComCaminhos]:
    """A lista sem o guardado chamado `nome` (sem erro se nao existir)."""
    lista = [g for g in ler(pasta_dados) if g.nome != nome]
    _gravar(pasta_dados, lista)
    return lista


def renomear(pasta_dados: Path, nome_antigo: str, nome_novo: str) -> list[GuardadoComCaminhos]:
    """Muda so o nome (mantem os caminhos e as opcoes). Levanta `err_guardado_nome` se o nome novo for invalido
    ou se ja pertencer a OUTRO guardado; nao faz nada se `nome_antigo` nao existir."""
    nome_novo = validar_nome(nome_novo)
    lista = ler(pasta_dados)
    if any(g.nome == nome_novo for g in lista if g.nome != nome_antigo):
        raise ErroRifas("err_guardado_nome", max=MAX_NOME)
    for i, g in enumerate(lista):
        if g.nome == nome_antigo:
            lista[i] = replace(g, guardado=replace(g.guardado, nome=nome_novo))
            _gravar(pasta_dados, lista)
            return lista
    return lista
