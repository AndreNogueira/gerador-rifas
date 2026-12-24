"""Os caminhos de ficheiro que o AGENTS.md e o CONTRIBUTING.md citam têm de existir: quem segue uma receita não pode ir parar a um sítio que já não há (issue #363)."""
import re
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[1]
GUIAS = ("AGENTS.md", "CONTRIBUTING.md")
PASTAS = (".github/", "app/", "docker/", "docs/", "scripts/", "src/", "tests/", "webapp/")
BASES = (RAIZ, RAIZ / "src" / "web" / "frontend")      # as secções do frontend citam caminhos a partir da pasta dele
IGNORADOS = ("app/.venv", "src/web/frontend/dist")                                             # criados em cada máquina


def caminhos(texto: str) -> list[str]:
    """O que está entre crases ou numa ligação e começa por uma pasta do repositório; a partir de um `<id>`, `*` ou `…` só conta a pasta."""
    achados = []
    for citado in re.findall(r"`([^`\n]+)`|\]\(([^)\s]+)\)", texto):
        for palavra in (citado[0] or citado[1]).replace("\\", "/").split():
            palavra = re.split(r"::|#", palavra)[0].rstrip(".,;:")
            if not palavra.startswith(PASTAS) or palavra.startswith(IGNORADOS):
                continue
            curinga = re.search(r"[<*…{]", palavra)
            achados.append(palavra[:curinga.start()].rsplit("/", 1)[0] if curinga else palavra)
    return achados


def test_apanha_um_caminho_que_nao_existe():
    assert caminhos("ver `src/web/frontend/src/temas/<id>.css` e [isto](docs/NADA.md#x)") == ["src/web/frontend/src/temas", "docs/NADA.md"]


@pytest.mark.parametrize("nome", GUIAS)
def test_os_caminhos_citados_existem(nome):
    if not (RAIZ / nome).exists() or not (RAIZ / ".github").exists():
        pytest.skip("a imagem Docker de testes não leva os guias nem tudo o que eles citam")
    faltam = sorted({c for c in caminhos((RAIZ / nome).read_text(encoding="utf-8")) if not any((base / c).exists() for base in BASES)})
    assert not faltam, f"{nome} cita caminhos que não existem: {faltam}"
