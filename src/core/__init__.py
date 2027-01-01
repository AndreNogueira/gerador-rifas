"""Gerador de Rifas - logica de negocio, sem interface e sem Windows.

Usado pela app Windows (app/) e, mais tarde, pela webapp (src/web/). Nao importa Tkinter, CustomTkinter, pywin32,
ctypes nem framework web (tests/test_core_puro.py verifica-o).

`import core` continua a dar o mesmo que o antigo core.py (core.preparar, core.gerar, core.Trabalho, ...): o motor esta em
core/motor.py e este ficheiro reexporta tudo, inclusive os nomes privados que os testes usam.
"""
from .motor import *  # noqa: F401,F403
from .motor import (  # noqa: F401  (privados usados pelos testes)
    _abrir_leitor, _arrumar, _espacar, _f, _matriz_texto, _mesma_letra, _origem_pdf, _rot_de, _uv, _xy,
)
from . import (armazenamento, autoteste, organizacao, barras, bingo, calendario_atividades, cartaz, cartela, config, controlo, crachas, editor, editor_modelo, entradas, escolha_folha,  # noqa: F401
               etiquetas, galeria, guardados, guardados_armazem, i18n, idiomas, lugares, marca, moeda, pdftexto, pedido, pedido_ficheiro, picotadas, precario, precario_catalogo, qr, vales, verso,
               saida, series, sistema, tema, textos_bilhete, tutorial)
