"""«Os meus guardados» em disco (app Windows): `guardados.json` na pasta de dados (`core.config.pasta_de_dados`,
`RIFAS_DADOS`).

Ao contrario da webapp (bytes no IndexedDB do browser), aqui o template e os algarismos sao so **caminhos reais**
no disco do utilizador: a app Windows ja tem acesso ao sistema de ficheiros, sem o problema de privacidade do
browser (um caminho que ja nao existe fica, mas quem usar o guardado ve o aviso normal de ficheiro em falta -
este modulo nao verifica `Path.exists()`, isso e ao usar). A validacao do nome e o limite de guardados ficam em
`guardados.py` (`core.guardados`); este modulo so le/grava o ficheiro JSON e trata dos dois caminhos a mais.

Nada se perde em silencio: grava-se num temporario da mesma pasta e troca-se com `os.replace` (a app pode fechar a meio);
antes de escrever por cima de um ficheiro que nao se leu por inteiro, os bytes dele ficam em `guardados.json.estragado`; e
uma gravacao que falha levanta `err_gravar`, com o ficheiro anterior como estava.
"""
from __future__ import annotations

import json
import os
import tempfile
from dataclasses import asdict, dataclass, field, replace
from pathlib import Path

from .guardados import MAX_GUARDADOS, MAX_NOME, OPCOES, OPCOES_RECENTES, Guardado, validar_nome
from .motor import ErroRifas

NOME_FICHEIRO = "guardados.json"
SUFIXO_COPIA = ".estragado"
_CAMPOS_GUARDADO = ("nome", *OPCOES)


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


def _um_guardado(d) -> GuardadoComCaminhos | None:
    """O guardado de um elemento da lista, ou None se nao serve (sem nome, de outro tipo)."""
    if not isinstance(d, dict) or not isinstance(d.get("nome"), str) or not d["nome"]:
        return None
    campos = {k: str(d.get(k, "")) for k in _CAMPOS_GUARDADO}
    campos |= {k: str(d[k]) for k in OPCOES_RECENTES if d.get(k) is not None}
    try:
        atualizado_em = int(d.get("atualizado_em", 0))
    except (TypeError, ValueError, OverflowError):              # OverflowError: o JSON do Python aceita «Infinity»
        atualizado_em = 0
    return GuardadoComCaminhos(
        Guardado(**campos, atualizado_em=atualizado_em),
        str(d.get("template_caminho", "")),
        str(d.get("algarismos_caminho", "")),
    )


def _interpretar(dados: bytes) -> tuple[list[GuardadoComCaminhos], bool]:
    """(guardados, mais recentes primeiro; se se leu tudo). False quando o ficheiro nao e uma lista JSON ou tem elementos
    que nao servem: os outros aproveitam-se, mas escrever por cima perderia esses."""
    try:
        bruto = json.loads(dados)
    except (ValueError, RecursionError):
        return [], False
    if not isinstance(bruto, list):
        return [], False
    lista = [g for g in map(_um_guardado, bruto) if g is not None]
    return sorted(lista, key=lambda g: g.guardado.atualizado_em, reverse=True), len(lista) == len(bruto)


def ler(pasta_dados: Path) -> list[GuardadoComCaminhos]:
    """A lista de guardados, mais recentes primeiro. [] se o ficheiro nao existe, nao e uma lista ou esta
    estragado - nunca levanta erro (como `core.config.ler_config`)."""
    try:
        return _interpretar(_caminho_ficheiro(pasta_dados).read_bytes())[0]
    except OSError:
        return []


def _erro_ao_gravar(e: Exception) -> ErroRifas:
    # so a descricao do sistema («Permission denied»), sem o caminho do utilizador
    return ErroRifas("err_gravar", nome=NOME_FICHEIRO, erro=getattr(e, "strerror", None) or type(e).__name__)


def _ler_para_mudar(pasta_dados: Path) -> tuple[list[GuardadoComCaminhos], bytes]:
    """(a lista, os bytes a por a salvo antes de escrever por cima; vazios se o ficheiro se leu por inteiro).
    Um ficheiro que existe mas nao se consegue abrir levanta `err_gravar`: nem se sabe o que la esta, nem se pode copiar."""
    try:
        dados = _caminho_ficheiro(pasta_dados).read_bytes()
    except FileNotFoundError:
        return [], b""
    except OSError as e:
        raise _erro_ao_gravar(e) from e
    lista, inteiro = _interpretar(dados)
    return lista, b"" if inteiro else dados.strip()


def _escrever(caminho: Path, dados: bytes) -> None:
    """Escreve num temporario da mesma pasta e troca: ou fica o ficheiro novo inteiro, ou o antigo. Sem temporarios se falhar."""
    fd, temporario = tempfile.mkstemp(prefix=NOME_FICHEIRO + ".", suffix=".tmp", dir=caminho.parent)
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(dados)
            f.flush()
            os.fsync(f.fileno())
        os.replace(temporario, caminho)
    except BaseException:
        try:
            os.unlink(temporario)
        except OSError:
            pass
        raise


def _por_a_salvo(caminho: Path, dados: bytes) -> None:
    """Uma copia em `guardados.json.estragado`. Se ja la houver outra, diferente, fica como esta e a nova leva um numero
    (`.estragado-2`, ...): a primeira pode ser a unica com os guardados todos."""
    n = 1
    while True:
        copia = caminho.with_name(NOME_FICHEIRO + SUFIXO_COPIA + (f"-{n}" if n > 1 else ""))
        if not copia.exists():
            return _escrever(copia, dados)
        if copia.is_file() and copia.read_bytes() == dados:
            return
        n += 1


def _gravar(pasta_dados: Path, lista: list[GuardadoComCaminhos], a_salvar: bytes) -> None:
    """Cria a pasta se for preciso e grava. `a_salvar` (de `_ler_para_mudar`) copia-se primeiro: se a copia falhar, nao se
    escreve nada. Levanta `err_gravar` se nao conseguir, com o ficheiro anterior intacto."""
    dados = [
        {**asdict(g.guardado), "template_caminho": g.template_caminho, "algarismos_caminho": g.algarismos_caminho}
        for g in lista
    ]
    try:
        novo = json.dumps(dados, ensure_ascii=False, indent=2).encode("utf-8")
        caminho = _caminho_ficheiro(pasta_dados)
        caminho.parent.mkdir(parents=True, exist_ok=True)
        if a_salvar:
            _por_a_salvo(caminho, a_salvar)
        _escrever(caminho, novo)
    except (OSError, ValueError) as e:                          # ValueError: um caminho com letras que o UTF-8 nao escreve
        raise _erro_ao_gravar(e) from e


def guardar(pasta_dados: Path, novo: GuardadoComCaminhos) -> list[GuardadoComCaminhos]:
    """Guarda `novo` (substitui, na mesma posicao, um guardado com o mesmo nome) e devolve a lista atualizada.
    Levanta `err_guardado_nome` (nome invalido) ou `err_guardado_limite` (lista cheia e o nome e novo) ou `err_gravar` (nao ficou
    guardado; o que ja la estava continua)."""
    nome = validar_nome(novo.guardado.nome)
    novo = replace(novo, guardado=replace(novo.guardado, nome=nome))
    lista, a_salvar = _ler_para_mudar(pasta_dados)
    for i, g in enumerate(lista):
        if g.nome == nome:
            lista[i] = novo
            _gravar(pasta_dados, lista, a_salvar)
            return lista
    if len(lista) >= MAX_GUARDADOS:
        raise ErroRifas("err_guardado_limite", max=MAX_GUARDADOS)
    lista.append(novo)
    _gravar(pasta_dados, lista, a_salvar)
    return lista


def apagar(pasta_dados: Path, nome: str) -> list[GuardadoComCaminhos]:
    """A lista sem o guardado chamado `nome` (sem erro, e sem escrever nada, se nao existir)."""
    lista, a_salvar = _ler_para_mudar(pasta_dados)
    restantes = [g for g in lista if g.nome != nome]
    if len(restantes) != len(lista):
        _gravar(pasta_dados, restantes, a_salvar)
    return restantes


def renomear(pasta_dados: Path, nome_antigo: str, nome_novo: str) -> list[GuardadoComCaminhos]:
    """Muda so o nome (mantem os caminhos e as opcoes). Levanta `err_guardado_nome` se o nome novo for invalido
    ou se ja pertencer a OUTRO guardado; nao faz nada se `nome_antigo` nao existir."""
    nome_novo = validar_nome(nome_novo)
    lista, a_salvar = _ler_para_mudar(pasta_dados)
    if any(g.nome == nome_novo for g in lista if g.nome != nome_antigo):
        raise ErroRifas("err_guardado_nome", max=MAX_NOME)
    for i, g in enumerate(lista):
        if g.nome == nome_antigo:
            lista[i] = replace(g, guardado=replace(g.guardado, nome=nome_novo))
            _gravar(pasta_dados, lista, a_salvar)
            return lista
    return lista
