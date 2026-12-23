"""O seletor de desenhos da galeria (web): as miniaturas estáticas (uma por desenho e língua) e a lista do frontend têm de acompanhar `core/galeria.py`."""
import re
from pathlib import Path

import pytest
from core import galeria, galeria_textos, i18n

RAIZ = Path(__file__).resolve().parent.parent
MINIATURAS = RAIZ / "src" / "web" / "frontend" / "public" / "galeria"
GALERIA_TSX = RAIZ / "src" / "web" / "frontend" / "src" / "Galeria.tsx"


def test_cada_desenho_tem_a_sua_miniatura_em_cada_lingua_e_nao_sobram_ficheiros():
    assert set(i18n.LINGUAS) <= set(galeria_textos.BILHETES)
    esperados = {f"{d.id}-{lg}.webp" for d in galeria.DESENHOS for lg in galeria_textos.BILHETES}
    existentes = {p.name for p in MINIATURAS.glob("*")}
    assert existentes == esperados, "voltar a correr `uv run python scripts/gerar_miniaturas_galeria.py`"


@pytest.mark.parametrize("desenho", [d.id for d in galeria.DESENHOS])
def test_a_miniatura_e_uma_imagem_pequena(desenho):
    Image = pytest.importorskip("PIL.Image")
    for lg in galeria_textos.BILHETES:
        ficheiro = MINIATURAS / f"{desenho}-{lg}.webp"
        assert ficheiro.stat().st_size < 12_000                 # todas de uma vez no seletor: têm de ser leves
        with Image.open(ficheiro) as im:
            assert im.format == "WEBP" and im.width == 288 and 70 <= im.height <= 90


def test_os_tamanhos_do_frontend_sao_os_do_core():
    texto = GALERIA_TSX.read_text(encoding="utf-8")
    bloco = texto[texto.index("export const TAMANHOS = ["):]
    linhas = re.findall(r'\{ id: "([a-z]+)", porFolha: (\d+), rotulo: "([^"]+)", largura: (\d+), altura: (\d+) \}', bloco[:bloco.index("] as const;")])
    assert linhas == [(t.id, str(t.por_folha), t.rotulo(), f"{t.largura + 4:.0f}", f"{t.altura + 4:.0f}") for t in galeria.TAMANHOS]


def test_a_lista_do_frontend_e_a_do_core_na_mesma_ordem_e_com_os_mesmos_nomes():
    texto = GALERIA_TSX.read_text(encoding="utf-8")
    bloco = texto[texto.index("export const DESENHOS = ["):texto.index("] as const;")]
    do_frontend = re.findall(r'\{ id: "([a-z]+)", nome: "([^"]+)" \}', bloco)
    assert do_frontend == [(d.id, d.nome) for d in galeria.DESENHOS]
