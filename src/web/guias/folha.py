"""A tabela «quantos bilhetes cabem numa folha A4» do guia `quantos` (#308): os valores saem do motor (a mesma arrumação
da folha que o gerador usa), nunca escritos à mão. Os textos estão em `quantos.py` (chave `tabela`)."""
from __future__ import annotations

from types import SimpleNamespace

from core import disposicao_da_folha, galeria, i18n
from core.motor import MARGEM_MM, MM, Ret

PAPEL = "A4"
EXEMPLO_BILHETES = 500
# (largura mm, altura mm, margem mm): o desenho da galeria e dois tamanhos habituais de bilhete
LINHAS = ((galeria.LARGURA / MM, galeria.ALTURA / MM, MARGEM_MM), (148, 50, 0), (148, 50, MARGEM_MM), (140, 54, MARGEM_MM))


def por_folha(largura_mm: float, altura_mm: float, margem_mm: float) -> int:
    """Quantas rifas deste tamanho cabem numa folha A4 com esta margem (o máximo do motor)."""
    rifa = SimpleNamespace(n_campos=1, celula=Ret(0, 0, largura_mm * MM, altura_mm * MM), celula_origem="pagina")
    return disposicao_da_folha(rifa, PAPEL, margem_mm).maximo


def tabela(textos: dict, lingua: str) -> dict:
    """{pergunta, cabecalho, linhas, exemplo, nota} prontos a mostrar (servidor e React)."""
    linhas = []
    for i, (largura, altura, margem) in enumerate(LINHAS):
        tamanho = f"{largura:.0f} × {altura:.0f}" + (f" ({textos['galeria']})" if i == 0 else "")
        linhas.append([tamanho, str(margem), str(por_folha(largura, altura, margem))])
    cabem = int(linhas[0][2])
    return {"pergunta": textos["pergunta"],
            "cabecalho": [textos["tamanho"], i18n.traduzir("lay_margem", lingua), i18n.traduzir("lay_por_folha", lingua)],
            "linhas": linhas,
            "exemplo": textos["exemplo"].format(bilhetes=EXEMPLO_BILHETES, por_folha=cabem, folhas=-(-EXEMPLO_BILHETES // cabem)),
            "nota": textos["nota"]}
