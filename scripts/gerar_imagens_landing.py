"""As imagens da página inicial («/»), em `src/web/frontend/public/landing/`:

- `folha.webp`: a folha do topo, com 5 bilhetes numerados de 0001 a 0005, desenhada pelo próprio motor;
- `bilhete-<id>.webp`: os desenhos da galeria que a página mostra (secção da galeria e casos de uso), maiores do que as miniaturas do seletor;
- `passo-<n>-<lg>.webp`: os recortes da ferramenta nos 3 passos, um conjunto por língua, a partir dos PNG de `e2e/imagens-landing.spec.ts`.

    uv run python scripts/gerar_imagens_landing.py          # a folha e os bilhetes (e os passos, se houver PNG novos)
    cd src/web/frontend && pnpm imagens-landing [lg ...]    # tira os recortes (precisa de `pnpm build`) e corre este script

`tests/test_landing_imagens.py` verifica que estão todas, que são leves e que têm as dimensões que o HTML declara.
"""
from __future__ import annotations

import io
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "src"))

from core import galeria, png_de_pagina  # noqa: E402
from PIL import Image  # noqa: E402

FRONTEND = RAIZ / "src" / "web" / "frontend"
SAIDA = FRONTEND / "public" / "landing"
RECORTES = FRONTEND / "test-results-landing"
FOLHA = RAIZ / "tests" / "fixtures" / "template_exemplo.pdf"        # 5 bilhetes numerados de 0001 a 0005 numa folha A4
LARGURA_FOLHA = 640
LARGURA_BILHETE = 576
# os mesmos ids de `Landing.tsx`: a galeria e os casos de uso
DESENHOS = ("natal", "arraial", "primavera", "carnaval", "pascoa", "halloween", "magusto", "cinema",
            "escola", "festival", "futebol", "bombeiros", "santos", "solidaria")


def _gravar(imagem: Image.Image, largura: int, nome: str, qualidade: int = 80) -> int:
    imagem = imagem.convert("RGB")
    if imagem.width != largura:
        imagem = imagem.resize((largura, round(imagem.height * largura / imagem.width)), Image.Resampling.LANCZOS)
    destino = SAIDA / nome
    imagem.save(destino, "WEBP", quality=qualidade, method=6)
    return destino.stat().st_size


def main() -> None:
    SAIDA.mkdir(parents=True, exist_ok=True)
    total = _gravar(Image.open(io.BytesIO(png_de_pagina(FOLHA.read_bytes(), 150))), LARGURA_FOLHA, "folha.webp")
    for d in DESENHOS:
        pdf = galeria.criar_template(d, galeria.Textos())            # sem texto escrito: sai o de exemplo
        total += _gravar(Image.open(io.BytesIO(png_de_pagina(pdf, 216))), LARGURA_BILHETE, f"bilhete-{d}.webp")
    recortes = sorted(RECORTES.glob("passo-*.png"))
    for f in recortes:
        with Image.open(f) as im:
            total += _gravar(im, im.width, f"{f.stem}.webp")
    print(f"{1 + len(DESENHOS) + len(recortes)} imagens, {total / 1024:.0f} KB em {SAIDA}")


if __name__ == "__main__":
    main()
