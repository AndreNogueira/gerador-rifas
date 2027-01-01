"""Cria um `.srt` em inglês por cada guião de `GUIOES.md`: `python guioes.py <pasta_de_saida>`."""
import re
import sys
from pathlib import Path


def hora(segundos: float) -> str:
    return f"00:{int(segundos) // 60:02}:{int(segundos) % 60:02},{round(segundos % 1 * 1000):03}"


def main(pasta: Path) -> None:
    pasta.mkdir(parents=True, exist_ok=True)
    texto = (Path(__file__).parent / "GUIOES.md").read_text(encoding="utf-8")
    for bloco in texto.split("\n## ")[1:]:
        numero = bloco.split(" ")[0]
        cenas = re.findall(r"^\| (\d+)–(\d+) \| [^|]+ \| ([^|]+) \|$", bloco, re.M)
        legendas = (f"{i}\n{hora(int(a))} --> {hora(int(b) - 0.05)}\n{t.strip()}\n" for i, (a, b, t) in enumerate(cenas, 1))
        (pasta / f"guiao-{numero}.en.srt").write_text("\n".join(legendas), encoding="utf-8")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
