"""O que a imagem Docker da webapp tem de levar (`Dockerfile`, estágio `web`), sem precisar do Docker para o verificar."""
from pathlib import Path

import pytest

DOCKERFILE = Path(__file__).resolve().parents[1] / "Dockerfile"

pytestmark = pytest.mark.skipif(not DOCKERFILE.exists(), reason="a imagem de testes não leva o Dockerfile")


def _estagio_web() -> list[str]:
    """As instruções do estágio `web`, sem comentários."""
    texto = DOCKERFILE.read_text(encoding="utf-8").split("FROM base AS web", 1)[1]
    return [linha for linha in texto.splitlines() if linha and not linha.startswith("#")]


def test_a_imagem_leva_o_bytecode_das_dependencias_e_do_codigo():
    """Sem os .pyc, cada arranque (do servidor e do processo do motor) recompila tudo no CPU pequeno do Render (#357)."""
    linhas = _estagio_web()
    assert any(linha.startswith("RUN uv sync") and "--compile-bytecode" in linha for linha in linhas)
    copia_src = linhas.index("COPY src ./src")
    compila = next((i for i, linha in enumerate(linhas) if linha.startswith("RUN") and "compileall" in linha and linha.endswith(" src")), -1)
    utilizador = linhas.index("USER rifas")
    assert copia_src < compila < utilizador, "o `compileall` vai depois de copiar `src` e antes de deixar de ser root"
