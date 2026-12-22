"""As miniaturas do seletor de templates da galeria (`src/web/frontend/public/galeria/<id>-<lg>.webp`): cada desenho de `core/galeria.py` com o texto de exemplo
de cada língua (`core/galeria_textos.py`; em hindi é o inglês, como no bilhete que se gera).

Estáticas de propósito: o seletor mostra-as todas de uma vez e o servidor não deve desenhar 25 PNG (o motor é um só processo, com fila).
Voltar a correr quando se mexe em `core/galeria.py` (cores, enfeites, desenho da rifa) ou nos textos, ou se acrescenta um desenho:

    uv run python scripts/gerar_miniaturas_galeria.py

`tests/test_galeria_miniaturas.py` verifica que cada desenho tem a sua miniatura em cada língua (e que não sobram ficheiros).
"""
from __future__ import annotations

import io
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "src"))

from core import galeria, png_de_pagina  # noqa: E402
from core.galeria_textos import BILHETES  # noqa: E402
from PIL import Image  # noqa: E402

SAIDA = RAIZ / "src" / "web" / "frontend" / "public" / "galeria"
LARGURA = 288      # px: o dobro do que o seletor mostra (144 px), para ecrãs de alta densidade


def _uma_lingua(lg: str) -> dict[str, int]:
    """Grava as miniaturas de uma língua; devolve o tamanho de cada ficheiro."""
    tamanhos = {}
    for d in galeria.DESENHOS:
        pdf = galeria.criar_template(d.id, galeria.Textos(), lg)         # sem texto escrito: sai o de exemplo
        png = png_de_pagina(pdf, 144)                                     # 535 pt a 2 px/pt, depois reduz-se com qualidade
        imagem = Image.open(io.BytesIO(png)).convert("RGB")
        altura = round(imagem.height * LARGURA / imagem.width)
        destino = SAIDA / f"{d.id}-{lg}.webp"
        imagem.resize((LARGURA, altura), Image.Resampling.LANCZOS).save(destino, "WEBP", quality=82, method=6)
        tamanhos[destino.name] = destino.stat().st_size
    return tamanhos


def main() -> None:
    SAIDA.mkdir(parents=True, exist_ok=True)
    tamanhos: dict[str, int] = {}
    with ProcessPoolExecutor() as processos:
        for parte in processos.map(_uma_lingua, BILHETES):
            tamanhos |= parte
    for velho in SAIDA.glob("*.webp"):
        if velho.name not in tamanhos:
            velho.unlink()
    print(f"{len(tamanhos)} miniaturas, {sum(tamanhos.values()) / 1024:.0f} KB em {SAIDA}")


if __name__ == "__main__":
    main()
