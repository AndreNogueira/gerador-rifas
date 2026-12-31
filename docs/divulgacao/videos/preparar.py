"""Ajuda de `gravar_60s.cjs`: cria o modelo de exemplo em inglês (`modelo`) e tira imagens das folhas geradas (`folhas`)."""
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "src"))


def modelo(pasta: Path) -> None:
    from core import galeria

    textos = galeria.Textos("Spring Fair Raffle", "Riverside School", ("Food hamper", "Gift voucher", "Book set"), "30 May 2027", "$2")
    (pasta / "spring-raffle.pdf").write_bytes(galeria.criar_template("quermesse", textos, "en"))
    (pasta / "digits.pdf").write_bytes(galeria.criar_algarismos())


def folhas(pasta: Path) -> None:
    import pypdfium2

    zipfile.ZipFile(pasta / "saida.zip").extractall(pasta / "zip")
    pdfs = sorted((pasta / "zip").glob("*.pdf"))
    paginas = [(pdfs[0], n) for n in range(4)] + [(pdfs[-1], -1)]  # as primeiras folhas e a última
    for i, (pdf, n) in enumerate(paginas):
        documento = pypdfium2.PdfDocument(pdf)
        documento[n % len(documento)].render(scale=1.6).to_pil().save(pasta / f"folha{i}.png")


if __name__ == "__main__":
    {"modelo": modelo, "folhas": folhas}[sys.argv[1]](Path(sys.argv[2]))
