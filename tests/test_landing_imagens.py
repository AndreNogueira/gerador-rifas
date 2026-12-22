"""As imagens da página inicial (`public/landing/`, `scripts/gerar_imagens_landing.py`): estão todas, são leves e têm as dimensões que `Landing.tsx` declara."""
import re
from pathlib import Path

import pytest
from core import i18n

FRONTEND = Path(__file__).resolve().parent.parent / "src" / "web" / "frontend"
PASTA = FRONTEND / "public" / "landing"
LANDING = (FRONTEND / "src" / "Landing.tsx").read_text(encoding="utf-8")


def _desenhos() -> set[str]:
    casos = LANDING[LANDING.index("const CASOS_DE_USO"):LANDING.index("const NOMES_DOS_CASOS")]
    return set(re.findall(r': "([a-z]+)"', casos)) | set(re.findall(r'\{ id: "([a-z]+)"', LANDING))


ESPERADAS = {"folha.webp": (640, 906, 90_000)}
ESPERADAS |= {f"bilhete-{d}.webp": (576, 167, 20_000) for d in _desenhos()}
ESPERADAS |= {f"passo-{n}-{lg}.webp": (688, 412, 25_000) for n in (1, 2, 3) for lg in i18n.LINGUAS}


def test_estao_todas_e_nao_sobram_ficheiros():
    assert len(_desenhos()) == 14
    assert {p.name for p in PASTA.glob("*")} == set(ESPERADAS)


@pytest.mark.parametrize("nome", sorted(ESPERADAS))
def test_sao_leves_e_tem_as_dimensoes_declaradas(nome):
    Image = pytest.importorskip("PIL.Image")
    largura, altura, maximo = ESPERADAS[nome]
    assert (PASTA / nome).stat().st_size <= maximo
    with Image.open(PASTA / nome) as im:
        assert (im.format, im.width, im.height) == ("WEBP", largura, altura)
    assert f"width={{{largura}}}" in LANDING
