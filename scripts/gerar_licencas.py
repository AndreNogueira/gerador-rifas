"""Junta num só ficheiro os avisos de licença das bibliotecas de ícones e de letras que o site serve (#576):
`src/web/frontend/public/licencas.txt`, ligado do rodapé. Correr depois de acrescentar ou atualizar uma biblioteca (precisa de `pnpm install`):

    uv run python scripts/gerar_licencas.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
FRONTEND = RAIZ / "src" / "web" / "frontend"
DESTINO = FRONTEND / "public" / "licencas.txt"
ICONES = RAIZ / "src" / "core" / "icones_precario"


def ficheiros() -> list[tuple[str, Path]]:
    """(nome a mostrar, ficheiro com o aviso) de cada biblioteca, por ordem."""
    saida = [("Noto Emoji", ICONES / "LICENSE.txt")]
    saida += [(p.parent.name, p) for p in sorted(ICONES.glob("*/LICENSE.txt"))]
    letras = RAIZ / "src" / "core" / "fontes"
    saida += [("DejaVu", letras / "LICENCA-DejaVu.txt"), ("Noto Sans", letras / "LICENCA-NotoSans.txt"),
              ("Bitstream Vera", FRONTEND / "public" / "fontes" / "LICENCA-Vera.txt")]
    pacote = json.loads((FRONTEND / "package.json").read_text(encoding="utf-8"))
    for nome in sorted(n for n in pacote["dependencies"] if n.startswith("@fontsource")):
        saida.append((nome, FRONTEND / "node_modules" / nome / "LICENSE"))
    return saida


def texto() -> str:
    partes = ["Gerador de Rifas: licenças das bibliotecas de ícones e de letras de terceiros que o site serve.\n"]
    for nome, caminho in ficheiros():
        corpo = "\n".join(linha.rstrip() for linha in caminho.read_text(encoding="utf-8", errors="replace").splitlines()).strip()
        partes.append(f"\n{'=' * 78}\n{nome}\n{'=' * 78}\n\n{corpo}\n")
    return "".join(partes)


def main() -> int:
    DESTINO.write_text(texto(), encoding="utf-8", newline="\n")
    print(f"{DESTINO.relative_to(RAIZ)}: {len(ficheiros())} bibliotecas")
    return 0


if __name__ == "__main__":
    sys.exit(main())
