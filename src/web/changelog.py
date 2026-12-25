"""O changelog do site: le `CHANGELOG.md` (o original, em portugues) e as traducoes `changelog/<lingua>.md` e devolve-os estruturados.

Formato (o mesmo em todas as linguas): `## <versao> — <data>`, depois `### <seccao>` e itens `- texto`. Entre o titulo da versao e a primeira seccao pode haver um
**resumo** (opcional): itens `- texto [rotulo](/caminho)`, com ligacoes internas (sem prefixo de lingua: quem o mostra acrescenta-o). O portugues e o completo; as outras 17 linguas
tem um **resumo traduzido** de cada versao (as mesmas versoes, seccoes e itens, mais curtos; a pagina avisa-o). O texto nunca e HTML: quem o mostra
escapa-o. Testes garantem que a primeira versao e a `VERSAO` do servico e que todas as linguas tem a mesma estrutura que o portugues.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

from core import ptbr

FICHEIRO = Path(__file__).with_name("CHANGELOG.md")          # o original, em portugues
PASTA = Path(__file__).with_name("changelog")                # as traducoes: <lingua>.md
_VERSAO = re.compile(r"^##\s+(\d+\.\d+\.\d+)\s*[—-]\s*(\d{4}-\d{2}-\d{2})\s*$")
_SECCAO = re.compile(r"^###\s+(.+?)\s*$")
# uma ligacao interna de um item do resumo: so caminhos nossos (nunca `//outro-sitio` nem `https:`); o `Changelog.tsx` reconhece o mesmo
LIGACAO = re.compile(r"\[([^\]]+)\]\((/[a-z0-9-]+(?:/[a-z0-9-]+)*)\)")


@dataclass
class Seccao:
    titulo: str
    itens: list[str] = field(default_factory=list)


@dataclass
class Entrada:
    versao: str
    data: str
    seccoes: list[Seccao] = field(default_factory=list)
    resumo: list[str] = field(default_factory=list)


def ler(texto: str) -> list[Entrada]:
    """As entradas por ordem do ficheiro (a mais recente primeiro). Linhas fora do formato ignoram-se; itens que continuam na
    linha seguinte (recuados) juntam-se ao anterior."""
    entradas: list[Entrada] = []
    for linha in texto.splitlines():
        if m := _VERSAO.match(linha):
            entradas.append(Entrada(m.group(1), m.group(2)))
        elif entradas and (m := _SECCAO.match(linha)):
            entradas[-1].seccoes.append(Seccao(m.group(1)))
        elif entradas:
            itens = entradas[-1].seccoes[-1].itens if entradas[-1].seccoes else entradas[-1].resumo      # antes da 1.a seccao e o resumo
            if linha.startswith("- "):
                itens.append(linha[2:].strip())
            elif itens and linha.startswith("  ") and linha.strip():
                itens[-1] += " " + linha.strip()
    return entradas


def ficheiro(lingua: str) -> Path:
    """O ficheiro do changelog nesta lingua (o original em portugues; ou o portugues se nao ha traducao)."""
    if lingua != "pt" and re.fullmatch(r"[a-z]{2}", lingua) and (PASTA / f"{lingua}.md").is_file():
        return PASTA / f"{lingua}.md"
    return FICHEIRO


@lru_cache(maxsize=32)
def entradas(lingua: str = "pt") -> tuple[Entrada, ...]:
    if lingua == "pt-br":                                  # o portugues do Brasil deriva-se do original (core/ptbr.py): sem ficheiro proprio, sem resumo a escrever a cada versao
        # no Brasil a licença de uma rifa não se pede à prefeitura, que é como o glossário traduz «câmara municipal» (issue #303)
        lidas = ler(ptbr.derivar(FICHEIRO.read_text(encoding="utf-8").replace("câmara municipal", "entidade que autoriza")))
        for e in lidas:                                    # o glossario nao mexe dentro de `[..](..)`: o rotulo das ligacoes deriva-se aqui
            e.resumo = [LIGACAO.sub(lambda m: f"[{ptbr.derivar(m[1])}]({m[2]})", i) for i in e.resumo]
        return tuple(lidas)
    return tuple(ler(ficheiro(lingua).read_text(encoding="utf-8")))
