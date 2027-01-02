"""#576: cada biblioteca de ícones e de letras que o site serve tem o seu aviso em `public/licencas.txt`."""
import json
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
FRONTEND = RAIZ / "src" / "web" / "frontend"


def _texto() -> str:
    return (FRONTEND / "public" / "licencas.txt").read_text(encoding="utf-8")


def test_cada_biblioteca_de_icones_tem_o_seu_aviso():
    texto = _texto()
    for aviso in RAIZ.joinpath("src/core/icones_precario").glob("**/LICENSE.txt"):
        primeira = next(linha for linha in aviso.read_text(encoding="utf-8").splitlines() if linha.strip()).rstrip()
        assert primeira in texto, aviso


def test_cada_letra_tem_o_seu_aviso():
    texto = _texto()
    dependencias = json.loads((FRONTEND / "package.json").read_text(encoding="utf-8"))["dependencies"]
    letras = [n for n in dependencias if n.startswith("@fontsource")]
    assert letras
    for nome in letras + ["DejaVu", "Noto Sans", "Bitstream Vera"]:
        assert re.search(rf"^{re.escape(nome)}$", texto, re.M), nome
