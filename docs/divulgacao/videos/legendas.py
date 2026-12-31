"""Cria os `.srt` de várias línguas com os tempos de um `.srt` já feito:

    python legendas.py guiao.en.srt traducoes.json <pasta_de_saida> <nome>

`traducoes.json`: `{"pt": ["frase 1", "frase 2", ...], "es": [...]}`, com tantas frases como o `.srt` tem entradas.
Escreve `<nome>.<língua>.srt` (o inglês copia-se à parte).
"""
import json
import sys
from pathlib import Path


def main(base: str, traducoes: str, pasta: str, nome: str) -> None:
    tempos = [b.split("\n")[1] for b in Path(base).read_text(encoding="utf-8").strip().split("\n\n")]
    saida = Path(pasta)
    saida.mkdir(parents=True, exist_ok=True)
    for lingua, frases in json.loads(Path(traducoes).read_text(encoding="utf-8")).items():
        if len(frases) != len(tempos):
            raise SystemExit(f"{lingua}: {len(frases)} frases, esperadas {len(tempos)}")
        texto = "".join(f"{i}\n{t}\n{f}\n\n" for i, (t, f) in enumerate(zip(tempos, frases), 1))
        (saida / f"{nome}.{lingua}.srt").write_text(texto, encoding="utf-8")


if __name__ == "__main__":
    main(*sys.argv[1:])
