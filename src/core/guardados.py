"""«Os meus guardados»: guardar e repor os algarismos, o template e as opcoes entre sessoes, sem contas.

Logica pura, sem IO (sem Windows, sem FastAPI - tests/test_core_puro.py verifica-o): usada pela app Windows
(app/extras.py, ficheiro guardados.json em RIFAS_DADOS) e pela webapp (IndexedDB no browser; o codigo do
servidor de docs/PLANO_GUARDADOS.md secao 7). Quem chama e que le/grava a lista - este modulo so sabe validar o
nome, substituir/acrescentar e impor o limite.

Os CAMPOS sao sempre texto, como em web.modelos.Campos e core.config.CAMPOS_DE_TEXTO: este modulo nao valida nem
converte os seus valores (isso fica para pedido.py/motor.py quando o guardado for usado), so o proprio nome do
guardado e a lista. NUNCA guarda bytes de ficheiro (template/algarismos ficam so no dispositivo do utilizador -
docs/PLANO_GUARDADOS.md secao 3).
"""
from __future__ import annotations

from dataclasses import dataclass, replace

from .motor import ErroRifas

MAX_NOME = 60          # carateres no nome de cada guardado (ex.: "Rifa de Natal")
MAX_GUARDADOS = 20      # guardados por utilizador/dispositivo


@dataclass
class Guardado:
    """Uma rifa guardada. `nome` identifica o guardado (unico na lista); os restantes campos sao as opcoes da
    pagina/formulario, tal como o utilizador as escreveu (texto). `nome_saida` e o nome do ficheiro de saida
    (o campo `nome` de web.modelos.Campos) - um nome diferente do nome do guardado, para nao confundir os dois."""
    nome: str
    inicio: str = "1"
    fim: str = "1000"
    digitos: str = "4"
    modo: str = "varios"
    por_ficheiro: str = "300"
    papel: str = "A4"
    margem: str = "5"
    prefixos: str = ""
    saltar: str = ""
    cor_serie: str = ""
    cor_numeros: str = ""
    nome_saida: str = ""
    # so nos guardados mais recentes. None = o guardado e anterior a este campo: ao usa-lo, o do formulario fica como esta
    porfolha: str | None = None
    marcas: str | None = None
    logo_posicao: str | None = None
    logo_tamanho: str | None = None
    qr: str | None = None
    qr_posicao: str | None = None
    qr_tamanho: str | None = None
    qr_id: str | None = None        # sem ele, um guardado com QR e de uma rifa sem identificador
    assinatura: str | None = None
    barras: str | None = None
    preco: str | None = None
    por_pilha: str | None = None    # a excecao: sem ele, quem o usa repoe «folha a folha» (a ordem de hoje), nunca a que estiver no formulario
    passo: str | None = None        # idem: sem eles, de 1 em 1 e sem sufixo
    sufixo: str | None = None
    picotada: str | None = None     # um id de core.picotadas.FORMATOS; o desvio nao se guarda (e da impressora)
    verso: str | None = None        # idem: sem ele, sem verso. Nunca vai no codigo do servidor (`web.modelos.GuardadoCampos`): pode ter contactos
    atualizado_em: int = 0          # epoch segundos (UTC); quem chama decide a hora


OPCOES = ("inicio", "fim", "digitos", "modo", "por_ficheiro", "papel", "margem", "prefixos", "saltar", "cor_serie", "cor_numeros", "nome_saida")
OPCOES_RECENTES = ("porfolha", "marcas", "logo_posicao", "logo_tamanho", "qr", "qr_posicao", "qr_tamanho", "qr_id", "barras", "assinatura", "preco", "por_pilha", "passo", "sufixo", "verso", "picotada")      # as que podem ser None


def validar_nome(nome: str) -> str:
    """O nome tal como fica gravado (sem espacos nas pontas). Levanta err_guardado_nome se vazio ou > MAX_NOME."""
    nome = nome.strip()
    if not nome or len(nome) > MAX_NOME:
        raise ErroRifas("err_guardado_nome", max=MAX_NOME)
    return nome


def opcoes(g: Guardado) -> dict:
    """Os campos de opcoes (tudo menos `nome` e `atualizado_em`), prontos a gravar/enviar - p.ex. para o codigo do
    servidor (so opcoes, nunca ficheiros) ou para o registo no IndexedDB/guardados.json. As que o guardado nao tem ficam de fora."""
    return {k: v for k in OPCOES + OPCOES_RECENTES if (v := getattr(g, k)) is not None}


def guardar(lista: list[Guardado], novo: Guardado) -> list[Guardado]:
    """`lista` com `novo` acrescentado (ou a substituir, na mesma posicao, um guardado com o mesmo nome). Nao
    muda `lista` - devolve sempre uma copia. Levanta err_guardado_nome (nome invalido) ou err_guardado_limite
    (lista cheia e o nome e novo)."""
    nome = validar_nome(novo.nome)
    novo = replace(novo, nome=nome)
    saida = list(lista)
    for i, g in enumerate(saida):
        if g.nome == nome:
            saida[i] = novo
            return saida
    if len(saida) >= MAX_GUARDADOS:
        raise ErroRifas("err_guardado_limite", max=MAX_GUARDADOS)
    saida.append(novo)
    return saida


def apagar(lista: list[Guardado], nome: str) -> list[Guardado]:
    """`lista` sem o guardado chamado `nome` (sem erro se nao existir)."""
    return [g for g in lista if g.nome != nome]
