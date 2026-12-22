"""As imagens da página inicial («/»), em `src/web/frontend/public/landing/`, um conjunto por língua:

- `folha-<lg>.webp`: a folha do topo, com 5 bilhetes numerados de 0001 a 0005;
- `bilhete-<id>-<lg>.webp`: os desenhos da galeria que a página mostra (secção da galeria e casos de uso), maiores do que as miniaturas do seletor;
- `passo-<n>-<lg>.webp`: os recortes da ferramenta nos 3 passos, a partir dos PNG de `e2e/imagens-landing.spec.ts`;
- `partilha-<lg>.jpg`: a imagem que as redes sociais mostram ao partilhar uma ligação (`og:image`, 1200x630), do mesmo spec.

    uv run python scripts/gerar_imagens_landing.py          # as folhas e os bilhetes (e o resto, se houver PNG novos)
    cd src/web/frontend && pnpm imagens-landing [lg ...]    # tira os PNG (precisa de `pnpm build`) e corre este script

O desenho é o da galeria (`core.galeria`); o texto vem de `textos_bilhetes_landing.py`. O hindi precisa de «shaping», que o reportlab não faz sozinho: nesse caso
o Pillow desenha o texto com uma letra devanágari do sistema (`LETRAS_HINDI`). `tests/test_landing_imagens.py` verifica que estão todas, leves e com as dimensões certas.
"""
from __future__ import annotations

import io
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "src"))

from core import galeria, letras, png_de_pagina  # noqa: E402
from PIL import Image, ImageDraw, ImageFont, features  # noqa: E402
from reportlab.lib.utils import ImageReader  # noqa: E402
from reportlab.pdfgen import canvas  # noqa: E402
from textos_bilhetes_landing import BILHETES, Bilhete  # noqa: E402

FRONTEND = RAIZ / "src" / "web" / "frontend"
SAIDA = FRONTEND / "public" / "landing"
RECORTES = FRONTEND / "test-results-landing"
LARGURA_FOLHA = 640
LARGURA_BILHETE = 576
# os mesmos ids de `Landing.tsx`: a galeria e os casos de uso
DESENHOS = ("natal", "arraial", "primavera", "carnaval", "pascoa", "halloween", "magusto", "cinema",
            "escola", "festival", "futebol", "bombeiros", "santos", "solidaria")
# (normal, negrito): a primeira que existir
LETRAS_HINDI = (
    ("/usr/share/fonts/truetype/noto/NotoSansDevanagari-Regular.ttf", "/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf"),
    ("/usr/share/fonts/truetype/freefont/FreeSans.ttf", "/usr/share/fonts/truetype/freefont/FreeSansBold.ttf"),
    ("C:/Windows/Fonts/Nirmala.ttc", "C:/Windows/Fonts/NirmalaB.ttf"),
)
ESPACO_ROTULO = 33.0                  # pt entre o início de «Nome:» e o da linha a preencher (`galeria._rifa`)
NITIDEZ = 8                           # píxeis por pt no texto que o Pillow desenha


class _Tela(canvas.Canvas):
    """A tela do reportlab que troca os rótulos fixos do bilhete («Nº», «Nome:», «Tel.:») pelos da língua e desenha o devanágari com o Pillow."""

    def __init__(self, saida: io.BytesIO, tamanho: tuple[float, float], bilhete: Bilhete):
        super().__init__(saida, pagesize=tamanho, pageCompression=1, invariant=1)
        self._rotulos = {"Nº": bilhete.numero, "Nome:": bilhete.nome, "Tel.:": bilhete.telefone}

    def drawString(self, x, y, texto, *args, **kw):
        rotulo = self._rotulos.get(texto)
        fonte, tamanho = self._fontname, self._fontsize
        if rotulo is not None:
            original, texto = texto, rotulo
            fonte = letras.fonte(texto)
            espaco = 19.0 if original == "Nº" else ESPACO_ROTULO
            tamanho = galeria._ajustar(texto, fonte, tamanho, espaco, 5)
        if letras.familia(texto) is None:
            return self._com_pillow(x, y, texto, tamanho, negrito=fonte.endswith("Bd") or tamanho >= 10.5 and rotulo is None)
        self.saveState()
        self.setFont(fonte, tamanho)
        super().drawString(x, y, texto, *args, **kw)
        self.restoreState()

    def _com_pillow(self, x: float, y: float, texto: str, tamanho: float, negrito: bool) -> None:
        if not features.check("raqm"):
            raise SystemExit("O Pillow não tem o raqm: sem ele o hindi sai mal desenhado.")
        par = next((p for p in LETRAS_HINDI if Path(p[0]).is_file()), None)
        if par is None:
            raise SystemExit("Falta uma letra devanágari no sistema (ver LETRAS_HINDI).")
        letra = ImageFont.truetype(par[negrito], round(tamanho * NITIDEZ), layout_engine=ImageFont.Layout.RAQM)
        x0, y0, x1, y1 = (int(v) for v in letra.getbbox(texto, anchor="ls"))
        folga = 4
        cor = tuple(round(v * 255) for v in self._fillColorObj)
        im = Image.new("RGBA", (x1 - x0 + 2 * folga, y1 - y0 + 2 * folga), (*cor, 0))
        ImageDraw.Draw(im).text((folga - x0, folga - y0), texto, font=letra, fill=(*cor, 255), anchor="ls")
        self.drawImage(ImageReader(im), x + (x0 - folga) / NITIDEZ, y - (y1 + folga) / NITIDEZ, im.width / NITIDEZ, im.height / NITIDEZ, mask="auto")


def _textos(b: Bilhete) -> galeria.Textos:
    return galeria.Textos(b.titulo, b.organizacao, b.premios, b.data)


def bilhete(desenho: str, lg: str) -> bytes:
    """O PDF de um bilhete da galeria (como `galeria.criar_template`), com o texto de `lg`."""
    b, saida = BILHETES[lg], io.BytesIO()
    c = _Tela(saida, (galeria.LARGURA + 2 * galeria.MARGEM, galeria.ALTURA + 2 * galeria.MARGEM), b)
    galeria._rifa(c, galeria.POR_ID[desenho], galeria.MARGEM, galeria.MARGEM, galeria.LARGURA, galeria.ALTURA, _textos(b))
    c.save()
    return saida.getvalue()


def folha(lg: str) -> bytes:
    """O PDF da folha A4 do topo: 5 bilhetes seguidos sobre o mesmo fundo do template de exemplo (`app/testes/fazer_exemplos.py`)."""
    largura, altura = 595.0, 842.0
    b, saida = BILHETES[lg], io.BytesIO()
    c = _Tela(saida, (largura, altura), b)
    c.setFillColorRGB(0.88, 0.95, 0.94)
    c.rect(0, 0, largura, altura, stroke=0, fill=1)
    c.setFillColorRGB(0.80, 0.91, 0.90)
    for i in range(60):
        c.circle((i * 97) % largura, (i * 173) % altura, 9 + (i * 7) % 14, stroke=0, fill=1)
    for k in range(5):
        galeria._rifa(c, galeria.POR_ID["bosque"], (largura - galeria.LARGURA) / 2, altura - 25 - (k + 1) * galeria.ALTURA - k * 8,
                      galeria.LARGURA, galeria.ALTURA, _textos(b), f"{k + 1:04d}")
    c.save()
    return saida.getvalue()


def _gravar(imagem: Image.Image, largura: int, nome: str, qualidade: int = 76) -> int:
    imagem = imagem.convert("RGB")
    if imagem.width != largura:
        imagem = imagem.resize((largura, round(imagem.height * largura / imagem.width)), Image.Resampling.LANCZOS)
    destino = SAIDA / nome
    if destino.suffix == ".jpg":                                     # as redes sociais nem todas aceitam WebP
        imagem.save(destino, "JPEG", quality=82, optimize=True, progressive=True)
    else:
        imagem.save(destino, "WEBP", quality=qualidade, method=6)
    return destino.stat().st_size


def _uma_lingua(lg: str) -> list[int]:
    letras.registar()
    tamanhos = [_gravar(Image.open(io.BytesIO(png_de_pagina(folha(lg), 150))), LARGURA_FOLHA, f"folha-{lg}.webp")]
    for d in DESENHOS:
        tamanhos.append(_gravar(Image.open(io.BytesIO(png_de_pagina(bilhete(d, lg), 216))), LARGURA_BILHETE, f"bilhete-{d}-{lg}.webp"))
    return tamanhos


def main() -> None:
    SAIDA.mkdir(parents=True, exist_ok=True)
    with ProcessPoolExecutor() as processos:                         # uma língua por processo (o PDFium não é thread-safe)
        tamanhos = [t for lista in processos.map(_uma_lingua, BILHETES) for t in lista]
    for f in sorted(RECORTES.glob("*.png")):
        with Image.open(f) as im:
            tamanhos.append(_gravar(im, im.width, f"{f.stem}.{'jpg' if f.stem.startswith('partilha-') else 'webp'}", 80))
    print(f"{len(tamanhos)} imagens, {sum(tamanhos) / 1024:.0f} KB em {SAIDA}")


if __name__ == "__main__":
    main()
