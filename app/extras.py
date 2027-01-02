"""Janelas das funcionalidades acrescentadas depois da v2.3: séries/cor/logótipo/marcas de corte, galeria de templates, editor de templates, etiquetas numeradas e sorteio.

São janelas à parte (abertas pelo menu «Extras») para a janela principal ficar igual: as capturas do tutorial, e os recortes que
delas se fazem, continuam a valer. Os valores ficam em variáveis da `App` (`v_prefixos`, `v_saltar`, ...), por isso `App._trabalho()`
e a pré-visualização os usam sem saber destas janelas. A lógica (ler prefixos, sortear, desenhar a galeria) está em `core`.
"""
from __future__ import annotations

import gc
import itertools
import json
import math
import threading
import time
import urllib.request
from dataclasses import replace
from tkinter import colorchooser, filedialog, messagebox
import tkinter as tk
from pathlib import Path

import customtkinter as ctk
from PIL import Image

import ambiente          # noqa: F401  (poe ..\src no sys.path)
import core
from core import agenda, bingo, calendario_atividades, cartaz, cartela, crachas, editor, editor_modelo, etiquetas, galeria, guardados, guardados_armazem as armazem, i18n, marca, moeda, organizacao, precario, precario_catalogo, sorteio, sorteio_lista, sorteio_nomes, textos_bilhete, vales, grupos
from core.i18n import t
from core.tema import hex_para_rgb
from tema import C, FONTE

BASE = Path(__file__).resolve().parent
CANTOS = (("se", "↖"), ("sd", "↗"), ("ie", "↙"), ("id", "↘"))


class Janela(ctk.CTkToplevel):
    """Base: janela filha da principal, no mesmo estilo, que fecha com Esc. As de edição (`EDICAO`) não: o que lá se faz não está em mais lado
    nenhum, por isso dizem em `estado()` o que têm e, se mudou desde `marcar_guardada()`, perguntam antes de fechar (#446) ou de trocar tudo por
    um ficheiro ou por outra ocasião (#490)."""

    EDICAO = False

    def __init__(self, app, titulo: str, largura: int, altura: int):
        super().__init__(app)
        self.app = app
        self._guardado = None
        self.title(titulo)
        self.geometry(f"{largura}x{altura}")
        self.minsize(largura - 80, min(altura, 420))
        self.configure(fg_color=C["fundo"])
        ico = BASE / "assets" / "icon.ico"
        if ico.exists():
            self.after(250, lambda: self._icone(ico))
        if not self.EDICAO:
            self.bind("<Escape>", lambda e=None: self.destroy())
        self.protocol("WM_DELETE_WINDOW", self.fechar)
        self.after(120, self.focus_force)

    def estado(self):
        """O que a pessoa fez nesta janela, numa forma que se compara com `==` (só as de edição)."""
        return None

    def marcar_guardada(self) -> None:
        self._guardado = self.estado()

    def pode_fechar(self) -> bool:
        """True se não há nada a perder, ou se a pessoa diz que sim."""
        if self.estado() == self._guardado:
            return True
        self.deiconify()
        self.lift()
        return messagebox.askyesno(t("app_nome"), t("win_fechar_alterada", nome=self.title()), parent=self, icon="warning", default="no")

    def fechar(self) -> None:
        """O X da janela."""
        if self.pode_fechar():
            self.destroy()

    def _desenhar_png(self, nome: str, destino: str, pdf: bytes, dpi: int = 150) -> None:
        """Desenha a 1.ª página do `pdf` no worker da app (o PDFium só corre lá, #448) e grava-a em `destino` quando chegar, por `App._ev_imagem`:
        durante uma geração só no fim dela. Até lá o botão fica desligado."""
        self.b_imagem.configure(state="disabled")
        fila = self.app.fila
        gc.collect()                                     # ver App._analisar: o lixo do Tk apanha-se no fio principal

        def trabalho() -> None:
            try:
                fila.put(("imagem", nome, destino, core.png_de_pagina(pdf, dpi), None))
            except Exception as e:                       # noqa: BLE001 - mostra-se na janela
                fila.put(("imagem", nome, destino, None, e))
        self.app.pool.submit(trabalho)

    def mudou_o_tema(self) -> None:
        """A janela principal refez-se com outro modo ou visual; esta fica como está (os widgets do CustomTkinter seguem o claro/escuro sozinhos)."""

    def _icone(self, ico: Path) -> None:
        try:
            self.iconbitmap(str(ico))
        except Exception:
            pass

    def etiqueta(self, pai, texto: str, suave: bool = True, **kw) -> ctk.CTkLabel:
        return ctk.CTkLabel(pai, text=texto, anchor="w", justify="left", text_color=C["suave" if suave else "texto"],
                            font=ctk.CTkFont(FONTE, 12), **kw)

    def caixa(self, pai, texto: str, var, **kw) -> ctk.CTkCheckBox:
        return ctk.CTkCheckBox(pai, text=texto, variable=var, text_color=C["texto"], fg_color=C["acento"], hover_color=C["acento_h"],
                               border_color=C["borda"], checkmark_color=C["sobre_acento"], font=ctk.CTkFont(FONTE, 13), **kw)

    def cartao(self, titulo: str = "", pai=None) -> ctk.CTkFrame:
        c = ctk.CTkFrame(pai or self, corner_radius=14, fg_color=C["cartao"], border_width=1, border_color=C["borda"])
        c.pack(fill="x", padx=14, pady=(12, 0))
        if titulo:
            ctk.CTkLabel(c, text=titulo, anchor="w", text_color=C["texto"], font=ctk.CTkFont(FONTE, 14, "bold")).pack(
                fill="x", padx=16, pady=(11, 4))
        return c


def _limitar(var, maximo: int) -> None:
    """A caixa ligada a `var` não aceita mais do que `maximo` letras: o que se vê é o que se desenha e o que se guarda."""
    def cortar(*_):
        if len(var.get()) > maximo:
            var.set(var.get()[:maximo])
    var.trace_add("write", cortar)


# ------------------------------------------------------------------ séries, cor, logótipo e marcas de corte
class Opcoes(Janela):
    def __init__(self, app):
        super().__init__(app, t("win_opcoes").rstrip("…"), 560, 830)
        a = app
        corpo = ctk.CTkScrollableFrame(self, fg_color="transparent")                       # não cabe num ecrã pequeno: rola
        corpo.pack(fill="both", expand=True)
        c = self.cartao(t("web_prefixos"), corpo)
        a._entrada(c, a.v_prefixos, placeholder_text="A-, B-, C-").pack(fill="x", padx=16)
        self.etiqueta(c, t("web_prefixos_dica"), wraplength=500).pack(fill="x", padx=16, pady=(4, 0))
        self.caixa(c, t("web_cor_serie"), a.v_cor_serie).pack(anchor="w", padx=16, pady=(8, 0))
        self.etiqueta(c, t("web_saltar"), suave=False).pack(fill="x", padx=16, pady=(10, 2))
        a._entrada(c, a.v_saltar, placeholder_text="13, 100-110").pack(fill="x", padx=16)
        g = ctk.CTkFrame(c, fg_color="transparent")
        g.pack(fill="x", padx=16, pady=(10, 12))
        g.grid_columnconfigure((0, 1), weight=1, uniform="metade")
        for i, (nome, var, exemplo) in enumerate((("web_sufixo", a.v_sufixo, "-A"), ("web_passo", a.v_passo, "1"))):
            folga = {"sticky": "new", "padx": (0, 6) if i == 0 else (6, 0)}
            self.etiqueta(g, t(nome), suave=False, wraplength=240).grid(row=0, column=i, **folga)
            a._entrada(g, var, placeholder_text=exemplo).grid(row=1, column=i, **folga)
            self.etiqueta(g, t(nome + "_dica"), wraplength=240).grid(row=2, column=i, **folga)

        c = self.cartao(t("web_ordem"), corpo)
        for valor, chave in ((False, "web_ordem_folha"), (True, "web_ordem_pilha")):
            ctk.CTkRadioButton(c, text=t(chave), variable=a.v_por_pilha, value=valor, text_color=C["texto"], fg_color=C["acento"], hover_color=C["acento_h"],
                               border_color=C["borda"], font=ctk.CTkFont(FONTE, 13)).pack(anchor="w", padx=16, pady=(0, 6))
        self.etiqueta(c, t("web_ordem_dica"), wraplength=500).pack(fill="x", padx=16, pady=(0, 12))

        c = self.cartao(t("web_verso"), corpo)
        self.verso = ctk.CTkTextbox(c, height=84, wrap="word", corner_radius=8, fg_color=C["campo"], text_color=C["texto"], border_width=1, border_color=C["borda"])
        self.verso.pack(fill="x", padx=16)
        self.verso.insert("1.0", a.v_verso.get())
        for evento in ("<KeyRelease>", "<<Paste>>", "<<Cut>>"):
            self.verso.bind(evento, lambda _: self.after(50, self._verso_escrito))
        self._tr_verso = a.v_verso.trace_add("write", lambda *_: self._mostrar_verso())
        self.etiqueta(c, t("web_verso_dica"), wraplength=500).pack(fill="x", padx=16, pady=(4, 0))
        self.etiqueta(c, t("web_verso_imprimir"), wraplength=500).pack(fill="x", padx=16, pady=(4, 12))
        self._cartao_dos_textos(corpo)

        c = self.cartao(t("web_cor_numeros"), corpo)
        linha = ctk.CTkFrame(c, fg_color="transparent")
        linha.pack(fill="x", padx=16, pady=(0, 12))
        a._entrada(linha, a.v_cor_numeros, width=120, placeholder_text="#RRGGBB").pack(side="left")
        self.amostra = ctk.CTkLabel(linha, text="", width=36, height=36, corner_radius=8, fg_color=C["campo"])
        self.amostra.pack(side="left", padx=8)
        a._botao(linha, "…", self._escolher_cor, width=44, height=36).pack(side="left")
        a._botao(linha, "", lambda: a.v_cor_numeros.set(""), icone="fechar", width=44, height=36).pack(side="left", padx=(6, 0))
        self._tr_cor = a.v_cor_numeros.trace_add("write", lambda *_: self._pintar_amostra())
        self._pintar_amostra()

        c = self.cartao(t("web_logotipo"), corpo)
        linha = ctk.CTkFrame(c, fg_color="transparent")
        linha.pack(fill="x", padx=16)
        self.l_logo = self.etiqueta(linha, "", suave=False)
        self.l_logo.pack(side="left", fill="x", expand=True)
        a._botao(linha, t("escolher"), self._escolher_logo, True, icone="pasta", width=120, height=36).pack(side="right")
        a._botao(linha, "", self._remover_logo, icone="fechar", width=44, height=36).pack(side="right", padx=(0, 6))
        linha = ctk.CTkFrame(c, fg_color="transparent")
        linha.pack(fill="x", padx=16, pady=(8, 12))
        self.etiqueta(linha, t("web_logo_posicao")).pack(side="left")
        self.cantos = {core.lugares.AUTO: t("web_precario_auto"), **dict(CANTOS)}
        self.seg = ctk.CTkSegmentedButton(linha, values=list(self.cantos.values()), corner_radius=8, height=34, width=150,
                                          selected_color=C["acento_suave"], selected_hover_color=C["acento_suave"],
                                          unselected_color=C["campo"], unselected_hover_color=C["borda"], text_color=C["texto"],
                                          fg_color=C["campo"], command=self._canto)
        self.seg.set(self.cantos[a.v_logo_pos.get()])
        self.seg.pack(side="left", padx=8)
        self.etiqueta(linha, t("web_logo_tamanho") + " (%)").pack(side="left", padx=(8, 0))
        a._entrada(linha, a.v_logo_tam, width=56).pack(side="left", padx=6)
        self._tr_logo = a.v_logo.trace_add("write", lambda *_: self._pintar_logo())
        self._pintar_logo()

        c = self.cartao(pai=corpo)
        self.caixa(c, t("web_marcas"), a.v_marcas).pack(anchor="w", padx=16, pady=(12, 12))
        if a.info is not None and core.lugares.tem_barras(a.info):          # so nos desenhos da galeria e nas etiquetas numeradas
            c = self.cartao(pai=corpo)
            self.caixa(c, t("web_barras"), a.v_barras).pack(anchor="w", padx=16, pady=(12, 4))
            self.etiqueta(c, t("web_barras_dica"), wraplength=500).pack(fill="x", padx=16, pady=(0, 12))
        a._botao(self, t("win_fechar"), self.destroy, True, width=140, height=38).pack(pady=14)

    # -- um texto diferente em cada bilhete (#507): a lista fica em `App.textos`, so enquanto a app esta aberta
    def _cartao_dos_textos(self, corpo) -> None:
        a = self.app
        c = self.cartao(t("web_textos"), corpo)
        self.etiqueta(c, t("web_textos_dica"), wraplength=500).pack(fill="x", padx=16)
        linha = ctk.CTkFrame(c, fg_color="transparent")
        linha.pack(fill="x", padx=16, pady=(8, 0))
        a._botao(linha, t("web_sorteio_lista_abrir"), self._abrir_textos, True, icone="pasta", width=220, height=36).pack(side="left")
        a._botao(linha, "", self._retirar_textos, icone="fechar", width=44, height=36).pack(side="left", padx=(6, 0))
        self.l_textos = self.etiqueta(c, "", suave=False, wraplength=500)
        self.l_textos.pack(fill="x", padx=16, pady=(6, 0))
        self.etiqueta(c, t("web_textos_coluna")).pack(fill="x", padx=16, pady=(4, 0))
        self.m_textos = ctk.CTkOptionMenu(
            c, values=[""], width=270, height=32, corner_radius=8, fg_color=C["campo"], button_color=C["borda"], button_hover_color=C["acento_suave"],
            text_color=C["texto"], dropdown_fg_color=C["cartao"], dropdown_text_color=C["texto"], dropdown_hover_color=C["acento_suave"],
            font=ctk.CTkFont(FONTE, 13), command=self._coluna_dos_textos)
        self.m_textos.pack(anchor="w", padx=16)
        self.v_cabecalho = tk.BooleanVar(value=False)
        self.caixa(c, t("web_textos_cabecalho"), self.v_cabecalho, command=self._cabecalho_dos_textos).pack(anchor="w", padx=16, pady=(8, 0))
        for i, (nome, var, sinal) in enumerate((("web_textos_x", a.v_textos_x, " (%)"), ("web_textos_y", a.v_textos_y, " (%)"), ("web_textos_tamanho", a.v_textos_tam, " (pt)"))):
            linha = ctk.CTkFrame(c, fg_color="transparent")
            linha.pack(fill="x", padx=16, pady=(8, 12 if i == 2 else 0))
            a._entrada(linha, var, width=64).pack(side="right")
            self.etiqueta(linha, t(nome) + sinal, suave=False, wraplength=400).pack(side="left", fill="x", expand=True)
        self.mostrar_textos()

    def _abrir_textos(self, ficheiro: str | None = None) -> None:
        ficheiro = ficheiro or filedialog.askopenfilename(parent=self, title=t("web_sorteio_lista_abrir"),
                                                          filetypes=[("CSV / TXT", "*.csv *.txt *.tsv"), (t("dlg_tipo_todos"), "*.*")])
        if not ficheiro:
            return
        try:
            with open(ficheiro, "rb") as f:
                tabela = textos_bilhete.ler_tabela(sorteio_lista.texto_de_bytes(f.read(sorteio_lista.MAX_MB * 1_000_000 + 1)))
        except (OSError, sorteio_lista.ErroLista):
            tabela = None
        coluna = tabela.primeira_com_letras() if tabela else 0
        if tabela is None or not any(texto for _, texto in tabela.coluna(coluna)):
            messagebox.showwarning(t("app_nome"), t("web_sorteio_lista_formato", max=sorteio_lista.MAX_MB), parent=self)
        elif len(tabela.dados) > textos_bilhete.MAX_BILHETES:
            messagebox.showwarning(t("app_nome"), t("err_textos_muitos", max=textos_bilhete.MAX_BILHETES), parent=self)
        else:
            self._usar_textos((tabela, coluna))

    def _usar_textos(self, textos: tuple | None) -> None:
        self.app.textos = textos
        self.mostrar_textos()
        self.app._resumo()

    def _retirar_textos(self) -> None:
        self._usar_textos(None)

    def _coluna_dos_textos(self, nome: str) -> None:
        if self.app.textos is not None:
            tabela, _ = self.app.textos
            self._usar_textos((tabela, tabela.nomes_das_colunas().get(nome, 0)))

    def _cabecalho_dos_textos(self) -> None:
        if self.app.textos is not None:
            tabela, coluna = self.app.textos
            self._usar_textos((textos_bilhete.Tabela(tabela.linhas, bool(self.v_cabecalho.get())), coluna))

    def mostrar_textos(self) -> None:
        """A lista que esta em `App.textos` (tambem depois de «Limpar tudo» com a janela aberta)."""
        if not self.l_textos.winfo_exists():
            return
        if self.app.textos is None:
            self.l_textos.configure(text="—")
            self.m_textos.configure(values=[""], state="disabled")
            self.m_textos.set("")
            return
        tabela, coluna = self.app.textos
        linhas, nomes = tabela.coluna(coluna), tabela.nomes_das_colunas()
        sem = sum(1 for _, texto in linhas if not texto)
        self.l_textos.configure(text=t("web_textos_lidas", n=len(linhas)) + (f" · {t('web_textos_sem', n=sem)}" if sem else ""))
        self.m_textos.configure(values=list(nomes), state="normal")
        self.m_textos.set(next(nome for nome, i in nomes.items() if i == coluna))
        self.v_cabecalho.set(tabela.cabecalho)

    def _verso_escrito(self) -> None:
        if self.verso.winfo_exists() and (texto := self.verso.get("1.0", "end-1c")) != self.app.v_verso.get():
            self.app.v_verso.set(texto)

    def _mostrar_verso(self) -> None:
        """Abriu-se um pedido ou limpou-se tudo com a janela aberta."""
        if self.verso.winfo_exists() and self.verso.get("1.0", "end-1c") != self.app.v_verso.get():
            self.verso.delete("1.0", "end")
            self.verso.insert("1.0", self.app.v_verso.get())

    def _pintar_amostra(self) -> None:
        try:
            cor = core.marca.cor_de_hex(self.app.v_cor_numeros.get())
        except core.ErroRifas:
            cor = None
        hexa = "#%02x%02x%02x" % tuple(round(x * 255) for x in cor) if cor else C["campo"]
        if self.amostra.winfo_exists():
            self.amostra.configure(fg_color=hexa)

    def _pintar_logo(self) -> None:
        if self.l_logo.winfo_exists():
            self.l_logo.configure(text=Path(self.app.v_logo.get()).name if self.app.v_logo.get() else "—")

    def _escolher_cor(self) -> None:
        r = colorchooser.askcolor(title=t("web_cor_numeros"), parent=self)
        if r and r[1]:
            self.app.v_cor_numeros.set(r[1].upper())

    def _escolher_logo(self) -> None:
        p = filedialog.askopenfilename(parent=self, title=t("web_logotipo"), filetypes=[("PNG / JPG", "*.png *.jpg *.jpeg")])
        if p:
            self.app.v_logo.set(p)

    def _remover_logo(self) -> None:
        self.app.v_logo.set("")

    def _canto(self, simbolo: str) -> None:
        self.app.v_logo_pos.set(next(c for c, s in self.cantos.items() if s == simbolo))

    def destroy(self) -> None:
        for var, tr in ((self.app.v_cor_numeros, getattr(self, "_tr_cor", None)), (self.app.v_logo, getattr(self, "_tr_logo", None)),
                        (self.app.v_verso, getattr(self, "_tr_verso", None))):
            if tr:
                try:
                    var.trace_remove("write", tr)
                except Exception:
                    pass
        super().destroy()


# ------------------------------------------------------------------ os meus guardados (#266)
class Guardados(Janela):
    """«Os meus guardados»: guardar com um nome o que está na janela principal (as opções e os caminhos do modelo e dos algarismos), usar, mudar o nome e
    apagar. O ficheiro (`guardados.json` na pasta de dados) e os limites são de `core.guardados_armazem`; o que se guarda e se repõe, de
    `App._guardado_atual` e `App._usar_guardado`."""

    def __init__(self, app):
        super().__init__(app, t("web_guardados_titulo"), 640, 560)
        self.pasta = app.pasta_dados
        self.v_nome, self.v_novo = tk.StringVar(value=app.v_nome.get().strip()[:guardados.MAX_NOME]), tk.StringVar()
        self.a_renomear = ""                             # o guardado cujo nome se está a mudar
        for v in (self.v_nome, self.v_novo):
            _limitar(v, guardados.MAX_NOME)
        c = self.cartao(t("win_guardar"))
        self.etiqueta(c, t("web_guardados_pedir_nome"), wraplength=570).pack(fill="x", padx=16)
        linha = ctk.CTkFrame(c, fg_color="transparent")
        linha.pack(fill="x", padx=16, pady=(4, 12))
        app._entrada(linha, self.v_nome).pack(side="left", fill="x", expand=True)
        app._botao(linha, t("win_guardar"), self.guardar, True, width=150, height=36).pack(side="left", padx=(8, 0))
        self.l_estado = self.etiqueta(self, "", wraplength=600)
        self.l_estado.pack(fill="x", padx=18, pady=(8, 0))
        self.f_lista = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.f_lista.pack(fill="both", expand=True, padx=8, pady=(4, 12))
        self._montar(armazem.ler(self.pasta))

    def _montar(self, lista: list) -> None:
        self.lista = lista = sorted(lista, key=lambda g: -g.guardado.atualizado_em)
        for w in self.f_lista.winfo_children():
            w.destroy()
        if not lista:
            self.etiqueta(self.f_lista, t("web_guardados_vazio")).pack(fill="x", padx=8, pady=8)
        for g in lista:
            ln = ctk.CTkFrame(self.f_lista, fg_color=C["cartao"], corner_radius=8)
            ln.pack(fill="x", pady=3)
            botoes = ctk.CTkFrame(ln, fg_color="transparent")          # primeiro os botões: um nome comprido corta-se, eles não
            botoes.pack(side="right", padx=8, pady=8)
            if g.nome == self.a_renomear:
                e = self.app._entrada(ln, self.v_novo)
                e.pack(side="left", fill="x", expand=True, padx=(8, 0))
                e.bind("<Return>", lambda _=None: self.renomear())
                self.app._botao(botoes, t("win_guardados_renomear"), self.renomear, True, width=110, height=32).pack(side="left")
                self.app._botao(botoes, t("cancelar"), lambda: self._mudar_nome(""), width=90, height=32).pack(side="left", padx=(6, 0))
                e.focus_set()
                continue
            self.etiqueta(ln, g.nome, suave=False).pack(side="left", fill="x", expand=True, padx=(12, 0))
            self.app._botao(botoes, t("web_guardados_usar"), lambda g=g: self.usar(g), True, width=80, height=32).pack(side="left")
            self.app._botao(botoes, t("win_guardados_renomear"), lambda g=g: self._mudar_nome(g.nome), width=110, height=32).pack(side="left", padx=6)
            self.app._botao(botoes, t("web_guardados_apagar"), lambda g=g: self.apagar(g), width=80, height=32).pack(side="left")

    def _mudar_nome(self, nome: str) -> None:
        self.a_renomear = nome
        self.v_novo.set(nome)
        self._montar(self.lista)

    def _com_nome(self, nome: str):
        return next((g for g in self.lista if g.nome == nome), None)

    def _substituir(self, nome: str) -> bool:
        return messagebox.askyesno(t("app_nome"), t("web_guardados_confirmar_substituir", nome=nome), parent=self)

    def _mudar(self, mudar, sai=None) -> bool:
        """Corre `mudar()`, que devolve a lista nova, e mostra-a; `sai` é o guardado que deixou de existir. False (e o erro na janela) se não se conseguiu."""
        try:
            self._montar(mudar())
        except core.ErroRifas as e:
            self.l_estado.configure(text=str(e), text_color=C["erro"])
            return False
        if sai is not None:
            usados = {c for g in self.lista for c in (g.template_caminho, g.algarismos_caminho)}
            armazem.apagar_copias(self.pasta, sai, usados | {self.app.v_template.get(), self.app.v_alg.get()})
        self.l_estado.configure(text="", text_color=C["suave"])
        return True

    # -- os botões (também usados pelos testes)
    def guardar(self) -> bool:
        nome = self.v_nome.get().strip()
        antigo = self._com_nome(nome)
        if antigo is not None and not self._substituir(nome):
            return False

        def gravar() -> list:
            guardados.validar_nome(nome)                              # antes de copiar ficheiros para um guardado que não se vai criar
            return armazem.guardar(self.pasta, self.app._guardado_atual(nome))
        if not self._mudar(gravar, antigo):
            return False
        self.l_estado.configure(text=t("win_guardado", nome=nome), text_color=C["ok"])
        return True

    def usar(self, g) -> None:
        if self.app.a_gerar:                                          # como as escolhas da janela principal, que ficam desligadas
            return
        self.destroy()
        self.app._usar_guardado(g)

    def renomear(self) -> bool:
        antigo, novo = self.a_renomear, self.v_novo.get().strip()
        outro = self._com_nome(novo) if novo != antigo else None
        if outro is not None and not self._substituir(novo):
            return False

        def mudar() -> list:
            if outro is not None:
                armazem.apagar(self.pasta, novo)
            lista = armazem.renomear(self.pasta, antigo, novo)
            self.a_renomear = ""
            return lista
        return self._mudar(mudar, outro)

    def apagar(self, g) -> bool:
        if not messagebox.askyesno(t("app_nome"), t("web_guardados_confirmar_apagar", nome=g.nome), parent=self, icon="warning", default="no"):
            return False
        return self._mudar(lambda: armazem.apagar(self.pasta, g.nome), g)


# ------------------------------------------------------------------ galeria de templates
class Galeria(Janela):
    """Escolhe-se um dos desenhos, escrevem-se os textos e «Usar este template» cria o template e os algarismos como se tivessem sido
    escolhidos. A pré-visualização desenha-se no worker da app (o PDFium só corre lá) e chega por `App._ev_galeria`."""

    def __init__(self, app):
        super().__init__(app, t("win_galeria").rstrip("…"), 940, 620)
        self.token = 0
        self._espera = None
        self._foto = None
        self.v = {k: tk.StringVar() for k in ("titulo", "organizacao", *(f"p{i}" for i in range(1, galeria.MAX_PREMIOS + 1)), "data", "preco", "autorizacao")}
        self.v_n = tk.StringVar(value=str(galeria.MIN_PREMIOS))          # quantos premios (3 a 10): so os das caixas visiveis entram na rifa
        self.v_desenho = tk.StringVar(value=galeria.DESENHOS[0].id)
        self.v_tamanho = tk.StringVar(value=galeria.TAMANHOS[0].rotulo())                # quantos por folha A4 (e as medidas)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        esq = ctk.CTkScrollableFrame(self, fg_color="transparent", width=340)          # com 10 premios a coluna nao cabe no ecra: rola
        esq.grid(row=0, column=0, sticky="ns", padx=(14, 0), pady=12)
        self.etiqueta(esq, t("web_galeria"), wraplength=330).pack(fill="x", pady=(0, 6))
        self.seg = ctk.CTkOptionMenu(                       # 25 desenhos: uma lista suspensa (um botão segmentado não os comporta)
            esq, values=[d.nome for d in galeria.DESENHOS], corner_radius=8, height=34, fg_color=C["campo"], button_color=C["borda"],
            button_hover_color=C["acento_suave"], text_color=C["texto"], dropdown_fg_color=C["cartao"], dropdown_text_color=C["texto"],
            dropdown_hover_color=C["acento_suave"], font=ctk.CTkFont(FONTE, 13), command=self._desenho)
        self.seg.set(galeria.DESENHOS[0].nome)
        self.seg.pack(fill="x", pady=(0, 8))
        self.etiqueta(esq, t("web_galeria_tamanho")).pack(fill="x")
        self.menu_tamanho = ctk.CTkOptionMenu(
            esq, values=[x.rotulo() for x in galeria.TAMANHOS], variable=self.v_tamanho, corner_radius=8, height=34, fg_color=C["campo"],
            button_color=C["borda"], button_hover_color=C["acento_suave"], text_color=C["texto"], dropdown_fg_color=C["cartao"],
            dropdown_text_color=C["texto"], dropdown_hover_color=C["acento_suave"], font=ctk.CTkFont(FONTE, 13), command=lambda _: self._agendar(0))
        self.menu_tamanho.pack(fill="x", pady=(0, 8))
        for chave, rotulo, maximo in (("titulo", t("web_galeria_titulo"), galeria.MAX_TITULO),
                                      ("organizacao", t("web_galeria_organizacao"), galeria.MAX_ORGANIZACAO)):
            self.etiqueta(esq, rotulo).pack(fill="x")
            app._entrada(esq, self.v[chave]).pack(fill="x", pady=(0, 6))
        self.etiqueta(esq, t("web_galeria_premios")).pack(fill="x")
        linha_n = ctk.CTkFrame(esq, fg_color="transparent")
        linha_n.pack(fill="x", pady=(0, 4))
        self.etiqueta(linha_n, t("web_galeria_n_premios")).pack(side="left")
        self.menu_n = ctk.CTkOptionMenu(
            linha_n, values=[str(n) for n in range(galeria.MIN_PREMIOS, galeria.MAX_PREMIOS + 1)], variable=self.v_n, width=70, height=30,
            corner_radius=8, fg_color=C["campo"], button_color=C["borda"], button_hover_color=C["acento_suave"], text_color=C["texto"],
            dropdown_fg_color=C["cartao"], dropdown_text_color=C["texto"], dropdown_hover_color=C["acento_suave"], font=ctk.CTkFont(FONTE, 13),
            command=lambda _: self._mostrar_premios())
        self.menu_n.pack(side="right")
        self.f_premios = ctk.CTkFrame(esq, fg_color="transparent")
        self.f_premios.pack(fill="x")
        self.e_premios = [app._entrada(self.f_premios, self.v[f"p{i}"]) for i in range(1, galeria.MAX_PREMIOS + 1)]
        self._mostrar_premios()
        self.etiqueta(esq, t("web_galeria_data")).pack(fill="x", pady=(4, 0))
        app._entrada(esq, self.v["data"]).pack(fill="x", pady=(0, 6))
        self.etiqueta(esq, t("web_calc_preco_bilhete")).pack(fill="x")
        app._entrada(esq, self.v["preco"]).pack(fill="x", pady=(0, 6))
        self.etiqueta(esq, t("web_galeria_autorizacao")).pack(fill="x")
        app._entrada(esq, self.v["autorizacao"]).pack(fill="x")
        self.etiqueta(esq, t("web_galeria_autorizacao_dica"), wraplength=330).pack(fill="x", pady=(2, 10))
        self.b_usar = app._botao(esq, t("web_galeria_usar"), self._usar, True, icone="gerar", height=42)
        self.b_usar.pack(fill="x")
        self.l_erro = self.etiqueta(esq, "", wraplength=330)
        self.l_erro.configure(text_color=C["erro"])
        self.l_erro.pack(fill="x", pady=(6, 0))
        self.previa = ctk.CTkLabel(self, text="…", fg_color=C["visor"], corner_radius=12, text_color=C["suave"])
        self.previa.grid(row=0, column=1, sticky="nsew", padx=14, pady=12)
        for v in self.v.values():
            v.trace_add("write", lambda *_: self._agendar())
        self._agendar(0)

    def _n_premios(self) -> int:
        try:
            return min(max(int(self.v_n.get()), galeria.MIN_PREMIOS), galeria.MAX_PREMIOS)
        except ValueError:
            return galeria.MIN_PREMIOS

    def _mostrar_premios(self) -> None:
        for e in self.e_premios:
            e.pack_forget()
        for e in self.e_premios[:self._n_premios()]:
            e.pack(fill="x", pady=(0, 4))
        self._agendar(0)

    def _desenho(self, nome: str) -> None:
        self.v_desenho.set(next(d.id for d in galeria.DESENHOS if d.nome == nome))
        self._agendar(0)

    def _tamanho(self) -> str:
        return galeria.id_do_rotulo(self.v_tamanho.get())

    def _textos(self) -> core.galeria.Textos:
        return galeria.textos_de_campos({k: x.get() for k, x in self.v.items()}, self._n_premios())

    def _agendar(self, atraso: int = 350) -> None:
        if self._espera:
            self.after_cancel(self._espera)
        self._espera = self.after(atraso, self._desenhar)

    def _desenhar(self) -> None:
        self._espera = None
        self.token += 1
        token, desenho, textos, tamanho = self.token, self.v_desenho.get(), self._textos(), self._tamanho()
        lingua = i18n.atual()
        gc.collect()                                     # ver App._analisar: o lixo do Tk apanha-se no fio principal

        def trabalho() -> None:
            if token != self.token:                      # entretanto escreveu-se mais: este desenho ja nao interessa
                return
            try:
                with i18n.com_lingua(lingua):
                    png = core.png_de_pagina(galeria.criar_template(desenho, textos, lingua, tamanho), 110 if tamanho == "grande" else 160)
                self.app.fila.put(("galeria", token, png, None))
            except Exception as e:                       # os textos que a letra nao tem, etc.
                self.app.fila.put(("galeria", token, None, e))
        self.app.pool.submit(trabalho)

    def resultado(self, token: int, png: bytes | None, erro: Exception | None) -> None:
        if token != self.token or not self.winfo_exists():
            return
        self.l_erro.configure(text="" if erro is None else (str(erro) if isinstance(erro, core.ErroRifas) else t("erro_inesperado", erro=erro)))
        if png is None:
            return
        import io
        im = Image.open(io.BytesIO(png))
        self.update_idletasks()
        caixa = (max(self.previa.winfo_width() - 20, 200), max(self.previa.winfo_height() - 20, 200))
        im.thumbnail(caixa, Image.LANCZOS)
        self._foto = ctk.CTkImage(light_image=im, dark_image=im, size=im.size)
        self.previa.configure(image=self._foto, text="")

    def _usar(self) -> None:
        try:
            with i18n.com_lingua(i18n.atual()):
                modelo = galeria.criar_template(self.v_desenho.get(), self._textos(), i18n.atual(), self._tamanho())
                digitos = galeria.criar_algarismos()
        except core.ErroRifas as e:
            self.l_erro.configure(text=str(e))
            return
        self.app.usar_galeria(self.v_desenho.get(), modelo, digitos)
        self.destroy()


# ------------------------------------------------------------------ sorteio verificável
class Sorteio(Janela):
    """O sorteio do site: os mesmos dados dão os mesmos números. Com «Só entram os números de uma lista» (#500) lê-se a lista com
    `core.sorteio_lista`; do ficheiro só ficam os números, e a impressão digital deles é a que a página mostra."""

    def __init__(self, app):
        super().__init__(app, t("web_sorteio"), 660, 700)
        self.v_de, self.v_ate = tk.StringVar(value=app.v_inicio.get()), tk.StringVar(value=app.v_fim.get())
        self.v_quantos, self.v_saltar = tk.StringVar(value="1"), tk.StringVar(value=app.v_saltar.get())
        self.v_passo = tk.StringVar(value=app.v_passo.get())         # numa rifa numerada de 2 em 2 só entram os que existem (#503); com lista, manda a lista
        self.v_semente = tk.StringVar()
        self.v_anunciado = tk.StringVar()                             # #615: a ronda ou a hora anunciada (vazio: a mais recente)
        self.v_usa_lista = tk.BooleanVar(value=False)
        self.texto_lista, self.coluna, self.linhas = "", None, None
        self.leitura: sorteio_lista.Leitura | None = None
        self._espera = None
        corpo = ctk.CTkScrollableFrame(self, fg_color="transparent")                       # com a lista aberta não cabe num ecrã pequeno: rola
        corpo.pack(fill="both", expand=True)
        self.etiqueta(corpo, t("web_sorteio_intro"), wraplength=590).pack(fill="x", padx=18, pady=(14, 0))
        c = self.cartao(pai=corpo)
        g = ctk.CTkFrame(c, fg_color="transparent")
        g.pack(fill="x", padx=16, pady=12)
        for i, (rotulo, var, larg) in enumerate(((t("de"), self.v_de, 110), (t("ate"), self.v_ate, 110),
                                                  (t("web_sorteio_quantos"), self.v_quantos, 110))):
            self.etiqueta(g, rotulo).grid(row=0, column=i, sticky="w", padx=(0 if i == 0 else 12, 0))
            app._entrada(g, var, width=larg).grid(row=1, column=i, sticky="w", padx=(0 if i == 0 else 12, 0))
        self.etiqueta(c, t("web_saltar")).pack(fill="x", padx=16)
        app._entrada(c, self.v_saltar, placeholder_text="13, 100-110").pack(fill="x", padx=16, pady=(0, 8))
        self.etiqueta(c, t("web_passo")).pack(fill="x", padx=16)
        app._entrada(c, self.v_passo, placeholder_text="1", width=110).pack(anchor="w", padx=16, pady=(0, 8))
        cx = self.caixa(c, t("web_sorteio_lista"), self.v_usa_lista, command=self._ligar_lista)
        cx.pack(anchor="w", padx=16, pady=(0, 10))
        self.f_lista = ctk.CTkFrame(c, fg_color="transparent")
        self._painel_da_lista(self.f_lista)
        self._depois_da_lista = self.etiqueta(c, t("web_sorteio_semente"))
        self._depois_da_lista.pack(fill="x", padx=16)
        app._entrada(c, self.v_semente).pack(fill="x", padx=16)
        self.etiqueta(c, t("web_sorteio_semente_dica"), wraplength=560).pack(fill="x", padx=16, pady=(4, 0))
        self._campo_anunciado(c)
        app._botao(c, t("web_sorteio_drand"), self._drand, width=220, height=34).pack(anchor="w", padx=16, pady=(8, 12))
        linha = ctk.CTkFrame(corpo, fg_color="transparent")
        linha.pack(fill="x", padx=14, pady=(10, 0))
        self.b_sortear = app._botao(linha, t("web_sorteio_sortear"), self.sortear, True, height=42)
        self.b_sortear.pack(side="left", fill="x", expand=True)
        self.l_estado = self.etiqueta(corpo, "", wraplength=590)
        self.l_estado.pack(fill="x", padx=18, pady=(8, 0))
        self.etiqueta(corpo, t("web_sorteio_resultado"), suave=False).pack(fill="x", padx=18, pady=(8, 2))
        self.saida = ctk.CTkTextbox(corpo, height=130, corner_radius=8, fg_color=C["cartao"], text_color=C["texto"], border_width=1,
                                    border_color=C["borda"], font=ctk.CTkFont("Consolas", 14), state="disabled")
        self.saida.pack(fill="x", padx=14)
        self.etiqueta(corpo, t("web_sorteio_como"), wraplength=590).pack(fill="x", padx=18, pady=(8, 0))
        self.numeros: list[int] = []
        for v in (self.v_de, self.v_ate, self.v_saltar, self.v_passo):
            v.trace_add("write", lambda *_: self._agendar_resumo())

    # -- a lista de vendidos (#500)
    def _painel_da_lista(self, pai) -> None:
        app = self.app
        self.etiqueta(pai, t("web_sorteio_lista_dica"), wraplength=560).pack(fill="x")
        app._botao(pai, t("web_sorteio_lista_abrir"), self._abrir_lista, height=34).pack(anchor="w", pady=(6, 6))
        self.etiqueta(pai, t("web_sorteio_lista_colar")).pack(fill="x")
        self.colar = ctk.CTkTextbox(pai, height=64, corner_radius=8, fg_color=C["campo"], text_color=C["texto"], border_width=1, border_color=C["borda"])
        self.colar.pack(fill="x")
        for evento in ("<KeyRelease>", "<<Paste>>", "<<Cut>>"):
            self.colar.bind(evento, lambda _: self.after(50, self._colada))
        self.f_tabela = ctk.CTkFrame(pai, fg_color="transparent")
        self.menus = {}
        for i, (nome, rotulo) in enumerate((("coluna", "web_sorteio_lista_coluna"), ("linhas", "web_sorteio_lista_linhas"))):
            self.etiqueta(self.f_tabela, t(rotulo)).grid(row=0, column=i, sticky="w", padx=(0 if i == 0 else 12, 0))
            self.menus[nome] = ctk.CTkOptionMenu(
                self.f_tabela, values=[""], width=270, height=32, corner_radius=8, fg_color=C["campo"], button_color=C["borda"],
                button_hover_color=C["acento_suave"], text_color=C["texto"], dropdown_fg_color=C["cartao"], dropdown_text_color=C["texto"],
                dropdown_hover_color=C["acento_suave"], font=ctk.CTkFont(FONTE, 13), command=lambda v, n=nome: self._escolher(n, v))
            self.menus[nome].grid(row=1, column=i, sticky="w", padx=(0 if i == 0 else 12, 0))
        self.l_lista = self.etiqueta(pai, "", suave=False, wraplength=560)
        self.l_lista.pack(fill="x", pady=(8, 0))
        self.b_numeros = app._botao(pai, t("web_sorteio_lista_descarregar"), self._guardar_numeros, height=34)
        self.b_numeros.pack(anchor="w", pady=(6, 10))

    def _ligar_lista(self) -> None:
        """Desligada, a lista esquece-se: entram todos."""
        self.colar.delete("1.0", "end")
        self.usar_lista("")
        if self.v_usa_lista.get():
            self.f_lista.pack(fill="x", padx=16, before=self._depois_da_lista)
        else:
            self.f_lista.pack_forget()

    def _abrir_lista(self, ficheiro: str | None = None) -> None:
        ficheiro = ficheiro or filedialog.askopenfilename(parent=self, title=t("web_sorteio_lista_abrir"),
                                                          filetypes=[("CSV / TXT", "*.csv *.txt *.tsv"), (t("dlg_tipo_todos"), "*.*")])
        if not ficheiro:
            return
        self.colar.delete("1.0", "end")
        try:
            with open(ficheiro, "rb") as f:
                self.usar_lista(sorteio_lista.texto_de_bytes(f.read(sorteio_lista.MAX_MB * 1_000_000 + 1)))
        except (OSError, sorteio_lista.ErroLista):
            self.usar_lista(None)

    def _colada(self) -> None:
        if self.winfo_exists() and (texto := self.colar.get("1.0", "end-1c")) != self.texto_lista:
            self.usar_lista(texto)

    def usar_lista(self, texto: str | None) -> None:
        """Uma lista nova, em texto (None = não se conseguiu ler)."""
        self.texto_lista, self.coluna, self.linhas = texto, None, None
        self._ler_lista()

    def _escolher(self, qual: str, valor: str) -> None:
        nomes = sorteio_lista.nomes_das_colunas if qual == "coluna" else sorteio_lista.nomes_das_linhas
        self.coluna, self.linhas = (nomes(self.leitura).get(valor), None) if qual == "coluna" else (self.leitura.coluna, nomes(self.leitura).get(valor))
        self._ler_lista()

    def _ler_lista(self) -> None:
        self._limpar_resultado()
        try:
            self.leitura = None if self.texto_lista is None else sorteio_lista.ler(self.texto_lista, t("web_csv_cabecalho"), self.coluna, self.linhas)
        except sorteio_lista.ErroLista:
            self.leitura = None
        if self.leitura and self.leitura.colunas:
            for nome, nomes, atual in (("coluna", sorteio_lista.nomes_das_colunas(self.leitura), self.leitura.coluna),
                                       ("linhas", sorteio_lista.nomes_das_linhas(self.leitura), self.leitura.linhas)):
                self.menus[nome].configure(values=list(nomes), state="normal" if nomes else "disabled")
                self.menus[nome].set(next((k for k, v in nomes.items() if v == atual), t("escolher") if nomes else ""))
            self.f_tabela.pack(fill="x", pady=(8, 0), before=self.l_lista)
        else:
            self.f_tabela.pack_forget()
        self._resumir_lista()

    def _agendar_resumo(self) -> None:
        """Mudou o intervalo ou os saltos: com milhares de números não se refaz a conta a cada tecla."""
        self._limpar_resultado()
        if self._espera:
            self.after_cancel(self._espera)
        self._espera = self.after(250, self._resumir_lista)

    def _apurada(self) -> sorteio_lista.Apurada | None:
        return self.leitura and sorteio_lista.apurar_campos(self.leitura, self.v_de.get(), self.v_ate.get(), self.v_saltar.get())

    def _resumir_lista(self) -> None:
        self._espera = None
        apurada = self._apurada()
        frases = sorteio_lista.resumo(self.leitura, apurada) if apurada else []
        if self.leitura is None:
            frases = [t("web_sorteio_lista_formato", max=sorteio_lista.MAX_MB)]
        self.l_lista.configure(text="\n".join(frases))
        self.b_numeros.configure(state="normal" if apurada and apurada.numeros else "disabled")

    def _guardar_numeros(self, destino: str | None = None) -> Path | None:
        """O ficheiro «só números», com que qualquer pessoa confere a lista no site ou com `Get-FileHash`."""
        apurada = self._apurada()
        if not apurada or not apurada.numeros:
            return None
        destino = destino or filedialog.asksaveasfilename(parent=self, title=t("web_sorteio_lista_descarregar"), initialdir=self.app._dir_de(self.app.v_saida),
                                                          initialfile="numeros.txt", defaultextension=".txt", filetypes=[("TXT", "*.txt")])
        if not destino:
            return None
        try:
            Path(destino).write_bytes(sorteio_lista.canonica(apurada.numeros).encode("ascii"))
        except OSError as e:
            messagebox.showerror(t("app_nome"), t("erro_inesperado", erro=e))
            return None
        return Path(destino)

    def destroy(self) -> None:
        if self._espera:
            self.after_cancel(self._espera)
            self._espera = None
        super().destroy()

    def _limpar_resultado(self) -> None:
        """Os dados mudaram: o resultado já não lhes corresponde."""
        if self.numeros:
            self.numeros = []
            self._mostrar("")

    def sortear(self) -> list[int] | None:
        """Sorteia com o que está escrito; mostra o resultado ou o erro. Devolve os números (None se houve erro)."""
        campos = (self.v_de.get(), self.v_ate.get(), self.v_quantos.get(), self.v_semente.get(), self.v_saltar.get())
        try:
            self.numeros = sorteio_lista.pedido(self.leitura, *campos) if self.v_usa_lista.get() else core.sorteio.pedido(*campos, passo=self.v_passo.get())
        except core.ErroRifas as e:
            self.numeros = []
            self.l_estado.configure(text=str(e), text_color=C["erro"])
            self._mostrar("")
            return None
        self.l_estado.configure(text="", text_color=C["suave"])
        self._mostrar("\n".join(f"{i}.º  {n}" for i, n in enumerate(self.numeros, 1)))
        return self.numeros

    def _mostrar(self, texto: str) -> None:
        self.saida.configure(state="normal")
        self.saida.delete("1.0", "end")
        self.saida.insert("1.0", texto)
        self.saida.configure(state="disabled")

    def _campo_anunciado(self, pai) -> None:
        """#615: a ronda ou a hora que se anunciou, num só campo, antes do botão do drand."""
        self.etiqueta(pai, t("web_drand_anunciado")).pack(fill="x", padx=16, pady=(8, 0))
        self.app._entrada(pai, self.v_anunciado, placeholder_text="2027-01-02 21:00", width=220).pack(anchor="w", padx=16)
        self.etiqueta(pai, t("web_drand_dica"), wraplength=560).pack(fill="x", padx=16, pady=(4, 0))

    def _drand(self) -> None:
        """A aleatoriedade pública do drand (a mesma que o site vai buscar): numa thread, para não prender a janela."""
        try:
            ronda = sorteio.ronda_anunciada(self.v_anunciado.get())
        except (ValueError, OverflowError, OSError):
            self.l_estado.configure(text=t("web_drand_invalida"), text_color=C["aviso"])
            return
        if ronda is not None and sorteio.hora_da_ronda(ronda) > time.time():
            quando = time.strftime("%Y-%m-%d %H:%M:%S %Z", time.localtime(sorteio.hora_da_ronda(ronda)))
            self.l_estado.configure(text=t("web_drand_ainda", quando=quando), text_color=C["aviso"])
            return

        def trabalho() -> None:
            try:
                with urllib.request.urlopen(f"https://api.drand.sh/public/{ronda or 'latest'}", timeout=8) as r:  # noqa: S310
                    d = json.loads(r.read(4096))
                if ronda and int(d["round"]) != ronda:
                    raise ValueError
                semente = f"drand:{int(d['round'])}:{str(d['randomness'])[:64]}"
                self.after(0, lambda: self.winfo_exists() and self.v_semente.set(semente))
            except Exception:
                self.after(0, lambda: self.winfo_exists() and self.l_estado.configure(text=t("web_sorteio_drand_erro"), text_color=C["aviso"]))
        threading.Thread(target=trabalho, daemon=True).start()


class SorteioNomes(Janela):
    """Sortear nomes (#510): a mesma lista, pela mesma ordem, e o mesmo código dão os nomes que a página do site dá (`core.sorteio_nomes`). Os nomes
    vivem só nesta janela: não se guardam. A roleta e a ligação são só do site."""

    def __init__(self, app):
        super().__init__(app, t("tut_f_nomes_t"), 660, 700)
        self.v_quantos, self.v_semente, self.v_todas = tk.StringVar(value="1"), tk.StringVar(), tk.BooleanVar(value=False)
        self.v_anunciado = tk.StringVar()
        self.lidos: list[str] = []
        self.numeros: list[str] = []                                                      # os nomes que saíram
        corpo = ctk.CTkScrollableFrame(self, fg_color="transparent")
        corpo.pack(fill="both", expand=True)
        c = self.cartao(pai=corpo)
        self.etiqueta(c, t("web_nomes_dica"), wraplength=560).pack(fill="x", padx=16, pady=(12, 0))
        self.etiqueta(c, t("web_nomes_lista")).pack(fill="x", padx=16, pady=(8, 0))
        self.colar = ctk.CTkTextbox(c, height=150, corner_radius=8, fg_color=C["campo"], text_color=C["texto"], border_width=1, border_color=C["borda"])
        self.colar.pack(fill="x", padx=16)
        for evento in ("<KeyRelease>", "<<Paste>>", "<<Cut>>"):
            self.colar.bind(evento, lambda _: self.after(50, self._colada))
        self.l_lista = self.etiqueta(c, "", suave=False, wraplength=560)
        self.l_lista.pack(fill="x", padx=16, pady=(8, 0))
        self.caixa(c, t("web_nomes_contam"), self.v_todas, command=self._resumir).pack(anchor="w", padx=16, pady=(4, 10))
        self.etiqueta(c, t("web_nomes_quantos")).pack(fill="x", padx=16)
        app._entrada(c, self.v_quantos, width=110).pack(anchor="w", padx=16, pady=(0, 8))
        self.etiqueta(c, t("web_sorteio_semente")).pack(fill="x", padx=16)
        app._entrada(c, self.v_semente).pack(fill="x", padx=16)
        self.etiqueta(c, t("web_sorteio_semente_dica"), wraplength=560).pack(fill="x", padx=16, pady=(4, 0))
        self._campo_anunciado(c)
        app._botao(c, t("web_sorteio_drand"), self._drand, width=220, height=34).pack(anchor="w", padx=16, pady=(8, 12))
        self.b_sortear = app._botao(corpo, t("web_sorteio_sortear"), self.sortear, True, height=42)
        self.b_sortear.pack(fill="x", padx=14, pady=(10, 0))
        self.l_estado = self.etiqueta(corpo, "", wraplength=590)
        self.l_estado.pack(fill="x", padx=18, pady=(8, 0))
        self.etiqueta(corpo, t("web_nomes_resultado"), suave=False).pack(fill="x", padx=18, pady=(8, 2))
        self.saida = ctk.CTkTextbox(corpo, height=130, corner_radius=8, fg_color=C["cartao"], text_color=C["texto"], border_width=1,
                                    border_color=C["borda"], font=ctk.CTkFont(FONTE, 14), state="disabled")
        self.saida.pack(fill="x", padx=14)
        self.b_tirar = app._botao(corpo, t("web_nomes_tirar"), self.tirar, height=34, state="disabled")
        self.b_tirar.pack(anchor="w", padx=14, pady=(8, 0))
        self.etiqueta(corpo, t("web_nomes_como"), wraplength=590).pack(fill="x", padx=18, pady=(8, 0))
        for v in (self.v_quantos, self.v_semente):
            v.trace_add("write", lambda *_: self._limpar_resultado())

    _drand, _campo_anunciado = Sorteio._drand, Sorteio._campo_anunciado

    def _colada(self) -> None:
        if self.winfo_exists() and (lidos := sorteio_nomes.ler(self.colar.get("1.0", "end-1c"))) != self.lidos:
            self.lidos = lidos
            self._resumir()

    def usar_lista(self, texto: str) -> None:
        self.colar.delete("1.0", "end")
        self.colar.insert("1.0", texto)
        self.lidos = sorteio_nomes.ler(texto)
        self._resumir()

    def _apurados(self) -> sorteio_nomes.Apurados:
        return sorteio_nomes.apurar(self.lidos, self.v_todas.get())

    def _resumir(self) -> None:
        self._limpar_resultado()
        self.l_lista.configure(text="\n".join(sorteio_nomes.resumo(self._apurados())))

    def _limpar_resultado(self) -> None:
        """Os dados mudaram: o resultado já não lhes corresponde."""
        if self.numeros:
            self.numeros = []
            self._mostrar("")

    def _mostrar(self, texto: str) -> None:
        Sorteio._mostrar(self, texto)
        self.b_tirar.configure(state="normal" if texto else "disabled")

    def sortear(self) -> list[str] | None:
        """Sorteia com o que está escrito; mostra o resultado ou o erro. Devolve os nomes (None se houve erro)."""
        try:
            self.numeros = sorteio_nomes.pedido(self._apurados().nomes, self.v_quantos.get(), self.v_semente.get())
        except core.ErroRifas as e:
            self.numeros = []
            self.l_estado.configure(text=str(e), text_color=C["erro"])
            self._mostrar("")
            return None
        self.l_estado.configure(text="", text_color=C["suave"])
        self._mostrar("\n".join(f"{i}.º  {n}" for i, n in enumerate(self.numeros, 1)))
        return self.numeros

    def tirar(self) -> None:
        """Quem já saiu sai da lista, com as repetições, para sortear outra vez."""
        self.usar_lista("\n".join(sorteio_nomes.tirar(self.lidos, self.numeros)))


class Grupos(Janela):
    """Equipas, pares e amigo secreto (#519), com as regras de `core.grupos`. A app não faz ligações: no amigo secreto passa-se o computador e cada
    pessoa vê só o seu. Os nomes e o sorteio vivem só nesta janela."""

    def __init__(self, app):
        super().__init__(app, t("web_grupos_opcao"), 660, 720)
        self.v_modo, self.v_quantas = tk.StringVar(value="equipas"), tk.StringVar(value="2")
        self.v_quem, self.v_nao, self.v_ambos = tk.StringVar(), tk.StringVar(), tk.BooleanVar(value=True)
        self.lidos: list[str] = []
        self.regras: list[tuple] = []                                    # (quem, a quem não pode calhar, também ao contrário)
        self.pares: list[tuple] = []                                     # o amigo secreto: (quem, a quem), pela ordem da lista
        self.vez, self.a_ver = 0, False
        corpo = ctk.CTkScrollableFrame(self, fg_color="transparent")
        corpo.pack(fill="both", expand=True)
        c = self.cartao(pai=corpo)
        self.etiqueta(c, t("web_nomes_dica"), wraplength=560).pack(fill="x", padx=16, pady=(12, 0))
        self.etiqueta(c, t("web_nomes_lista")).pack(fill="x", padx=16, pady=(8, 0))
        self.colar = ctk.CTkTextbox(c, height=130, corner_radius=8, fg_color=C["campo"], text_color=C["texto"], border_width=1, border_color=C["borda"])
        self.colar.pack(fill="x", padx=16)
        for evento in ("<KeyRelease>", "<<Paste>>", "<<Cut>>"):
            self.colar.bind(evento, lambda _: self.after(50, self._colada))
        self.l_lista = self.etiqueta(c, "", suave=False, wraplength=560)
        self.l_lista.pack(fill="x", padx=16, pady=(8, 0))
        for modo in ("equipas", "pares", "amigo"):
            ctk.CTkRadioButton(c, text=t(f"web_grupos_{modo}"), variable=self.v_modo, value=modo, command=self._limpar_resultado,
                               text_color=C["texto"], fg_color=C["acento"], hover_color=C["acento_h"]).pack(anchor="w", padx=16, pady=3)
        self.etiqueta(c, t("web_grupos_quantas")).pack(fill="x", padx=16, pady=(6, 0))
        app._entrada(c, self.v_quantas, width=110).pack(anchor="w", padx=16, pady=(0, 10))
        r = self.cartao(t("web_grupos_regras"), corpo)
        self.menus = {}
        for chave, var in (("web_grupos_quem", self.v_quem), ("web_grupos_nao", self.v_nao)):
            self.etiqueta(r, t(chave)).pack(fill="x", padx=16)
            self.menus[chave] = ctk.CTkOptionMenu(r, values=[""], variable=var, corner_radius=8, height=32, fg_color=C["campo"],
                                                  button_color=C["borda"], button_hover_color=C["acento_suave"], text_color=C["texto"],
                                                  dropdown_fg_color=C["cartao"], dropdown_text_color=C["texto"], dropdown_hover_color=C["acento_suave"])
            self.menus[chave].pack(fill="x", padx=16, pady=(0, 6))
        self.caixa(r, t("web_grupos_ambos"), self.v_ambos).pack(anchor="w", padx=16, pady=(0, 6))
        linha = ctk.CTkFrame(r, fg_color="transparent")
        linha.pack(fill="x", padx=16)
        app._botao(linha, t("web_grupos_juntar_regra"), self.juntar_regra, height=34).pack(side="left")
        app._botao(linha, t("limpar"), self.limpar_regras, height=34).pack(side="left", padx=(8, 0))
        self.l_regras = self.etiqueta(r, "", suave=False, wraplength=560)
        self.l_regras.pack(fill="x", padx=16, pady=(6, 10))
        app._botao(corpo, t("web_sorteio_sortear"), self.sortear, True, height=42).pack(fill="x", padx=14, pady=(10, 0))
        self.l_estado = self.etiqueta(corpo, "", wraplength=590)
        self.l_estado.pack(fill="x", padx=18, pady=(8, 0))
        self.saida = ctk.CTkTextbox(corpo, height=150, corner_radius=8, fg_color=C["cartao"], text_color=C["texto"], border_width=1,
                                    border_color=C["borda"], font=ctk.CTkFont(FONTE, 14), state="disabled")
        self.saida.pack(fill="x", padx=14)
        linha = ctk.CTkFrame(corpo, fg_color="transparent")
        linha.pack(fill="x", padx=14, pady=(8, 10))
        self.b_ver = app._botao(linha, t("web_grupos_ver"), self.ver, height=34, state="disabled")
        self.b_ver.pack(side="left")
        self.b_seguinte = app._botao(linha, t("web_grupos_seguinte"), self.seguinte, height=34, state="disabled")
        self.b_seguinte.pack(side="left", padx=(8, 0))
        self.v_quantas.trace_add("write", lambda *_: self._limpar_resultado())

    _mostrar = Sorteio._mostrar

    def _colada(self) -> None:
        if self.winfo_exists() and (lidos := sorteio_nomes.ler(self.colar.get("1.0", "end-1c"))) != self.lidos:
            self._lista(lidos)

    def usar_lista(self, texto: str) -> None:
        self.colar.delete("1.0", "end")
        self.colar.insert("1.0", texto)
        self._lista(sorteio_nomes.ler(texto))

    def _lista(self, lidos) -> None:
        self.lidos = lidos
        a = sorteio_nomes.apurar(lidos)
        frases = [t("web_nomes_entram", n=len(a.nomes))] if a.nomes else []
        if a.repetidos:
            frases.append(t("web_grupos_repetidos", n=a.repetidos, exemplos=", ".join(a.exemplos)))
        self.l_lista.configure(text="\n".join(frases))
        for menu in self.menus.values():
            menu.configure(values=list(a.nomes) or [""])
        for var in (self.v_quem, self.v_nao):
            if var.get() not in a.nomes:
                var.set("")
        self.regras = [r for r in self.regras if r[0] in a.nomes and r[1] in a.nomes]
        self._regras_no_ecra()

    def juntar_regra(self) -> None:
        quem, nao = self.v_quem.get(), self.v_nao.get()
        if quem and nao and quem != nao:
            self.regras = [r for r in self.regras if r[:2] != (quem, nao)] + [(quem, nao, bool(self.v_ambos.get()))]
            self.v_quem.set("")
            self.v_nao.set("")
            self._regras_no_ecra()

    def limpar_regras(self) -> None:
        self.regras = []
        self._regras_no_ecra()

    def _regras_no_ecra(self) -> None:
        self.l_regras.configure(text="\n".join(t("web_grupos_regra_ambos" if ambos else "web_grupos_regra", a=a, b=b) for a, b, ambos in self.regras))
        self._limpar_resultado()

    def _limpar_resultado(self) -> None:
        """Os dados mudaram: o resultado já não lhes corresponde."""
        self.pares, self.vez, self.a_ver = [], 0, False
        self.l_estado.configure(text="", text_color=C["suave"])
        self._mostrar("")
        self.b_ver.configure(state="disabled", text=t("web_grupos_ver"))
        self.b_seguinte.configure(state="disabled")

    def _erro(self, texto: str) -> None:
        self.l_estado.configure(text=texto, text_color=C["erro"])

    def sortear(self) -> None:
        self._limpar_resultado()
        nomes, modo = sorteio_nomes.apurar(self.lidos).nomes, self.v_modo.get()
        minimo = grupos.MIN_AMIGO if modo == "amigo" else grupos.MIN_EQUIPAS
        if len(nomes) < minimo:
            return self._erro(t("web_grupos_poucos", n=minimo))
        if modo == "amigo":
            if len(nomes) > grupos.MAX_AMIGO:
                return self._erro(t("web_grupos_muitos", max=grupos.MAX_AMIGO))
            posicao = {n: i for i, n in enumerate(nomes)}
            proibidos = {(posicao[a], posicao[b]) for a, b, _ in self.regras} | {(posicao[b], posicao[a]) for a, b, ambos in self.regras if ambos}
            calha = grupos.amigo_secreto(len(nomes), proibidos)
            if isinstance(calha, grupos.Impossivel):
                return self._erro(grupos.explicar(calha, nomes))
            self.pares = [(n, nomes[calha[i]]) for i, n in enumerate(nomes)]
            return self._passar()
        try:
            saem = grupos.pares(nomes) if modo == "pares" else grupos.equipas(nomes, int(self.v_quantas.get().strip()))
        except ValueError:
            return self._erro(t("web_grupos_erro_equipas", max=len(nomes)))
        titulo = "web_grupos_par" if modo == "pares" else "web_grupos_equipa"
        self._mostrar("\n".join(f"{t(titulo, n=i)}: {', '.join(g)}" for i, g in enumerate(saem, 1)))

    def _passar(self) -> None:
        """O ecrã de passagem: pede o computador para a pessoa da vez, sem mostrar quem lhe calhou."""
        self.a_ver = False
        self._mostrar(t("web_grupos_passar", nome=self.pares[self.vez][0]))
        self.b_ver.configure(state="normal", text=t("web_grupos_ver"))
        self.b_seguinte.configure(state="disabled")

    def ver(self) -> None:
        if not self.pares:
            return
        if self.a_ver:
            return self._passar()
        self.a_ver = True
        self._mostrar(f"{t('web_grupos_calhou')}\n{self.pares[self.vez][1]}")
        self.b_ver.configure(text=t("web_grupos_esconder"))
        self.b_seguinte.configure(state="normal")

    def seguinte(self) -> None:
        self.vez += 1
        if self.vez < len(self.pares):
            return self._passar()
        self._limpar_resultado()
        self._mostrar(t("web_grupos_fim"))


# ------------------------------------------------------------------ editor de templates
class EditorTemplates(Janela):
    """Desenha-se UMA rifa (retângulos, linhas, textos e o número 0001, uma ou duas vezes) em vez de usar um template do Canva; «Usar este template»
    cria o template e os algarismos como a galeria. Os elementos, o histórico e o que está debaixo do rato vivem em `core.editor_modelo` (testável sem
    janelas); o que se vê é o PDF a sério (letra Vera) desenhado no worker da app e mostrado como imagem, e por cima desenham-se só a seleção e a pega.
    Arrastar mostra uma caixa tracejada e a imagem refaz-se ao largar."""

    EDICAO = True
    MARGEM = 10

    def __init__(self, app):
        super().__init__(app, t("web_editor").rstrip("…"), 1180, 740)
        self.minsize(940, 580)
        self.m = editor_modelo.Modelo()
        self.sel: int | None = None
        self.token = 0
        self._espera = None
        self._foto = None
        self._arrasto = None
        self.escala = 1.0
        self.botoes: dict[str, ctk.CTkButton] = {}
        self.etiqueta(self, t("web_editor_intro"), wraplength=1180).pack(fill="x", padx=16, pady=(12, 0))
        self._barra((("texto", "web_editor_texto"), ("retangulo", "web_editor_retangulo"), ("linha", "web_editor_linha"),
                     ("numero", "web_editor_numero"), ("imagem", "web_editor_imagem")), lambda tipo: (lambda: self.acrescentar(tipo)), "+ ")
        self._barra((("desfazer", "web_editor_desfazer"), ("refazer", "web_editor_refazer"), ("duplicar", "web_editor_duplicar"),
                     ("frente", "web_editor_frente"), ("tras", "web_editor_tras"), ("apagar", "web_editor_apagar"),
                     ("modelo", "web_editor_modelo")), lambda nome: getattr(self, "_a_" + nome), "")
        corpo = ctk.CTkFrame(self, fg_color="transparent")
        corpo.pack(fill="both", expand=True, padx=14, pady=(8, 0))
        corpo.grid_columnconfigure(0, weight=1)
        corpo.grid_rowconfigure(0, weight=1)
        self.tela = tk.Canvas(corpo, bg=self._cor("visor"), highlightthickness=0, takefocus=True)
        self.tela.grid(row=0, column=0, sticky="nsew")
        self.insp = ctk.CTkScrollableFrame(corpo, width=330, fg_color=C["cartao"], corner_radius=12, border_width=1, border_color=C["borda"])
        self.insp.grid(row=0, column=1, sticky="ns", padx=(12, 0))
        baixo = ctk.CTkFrame(self, fg_color="transparent")
        baixo.pack(fill="x", padx=14, pady=(8, 12))
        self.l_erro = self.etiqueta(baixo, "", wraplength=900)
        self.l_erro.configure(text_color=C["erro"])
        self.l_erro.pack(side="left", fill="x", expand=True)
        self.b_usar = app._botao(baixo, t("web_galeria_usar"), self._usar, True, icone="gerar", height=42, width=260)
        self.b_usar.pack(side="right")
        self.tela.bind("<ButtonPress-1>", self._clicar)
        self.tela.bind("<B1-Motion>", self._arrastar)
        self.tela.bind("<ButtonRelease-1>", self._largar)
        self.tela.bind("<Configure>", lambda e: self._ajustar())
        for seq, f in (("<Delete>", self._a_apagar), ("<Left>", lambda: self._seta(-1, 0)), ("<Right>", lambda: self._seta(1, 0)),
                       ("<Up>", lambda: self._seta(0, -1)), ("<Down>", lambda: self._seta(0, 1)),
                       ("<Shift-Left>", lambda: self._seta(-10, 0)), ("<Shift-Right>", lambda: self._seta(10, 0)),
                       ("<Shift-Up>", lambda: self._seta(0, -10)), ("<Shift-Down>", lambda: self._seta(0, 10))):
            self.tela.bind(seq, lambda e, f=f: f())
        for seq, f in (("<Control-z>", self._a_desfazer), ("<Control-y>", self._a_refazer), ("<Control-d>", self._a_duplicar)):
            self.bind(seq, lambda e, f=f: None if isinstance(self.focus_get(), tk.Entry) else f())
        self._inspetor()
        self._estado_botoes()
        self.marcar_guardada()
        self.after(60, self._ajustar)

    def estado(self) -> dict:
        return self.m.para_dict()

    def mudou_o_tema(self) -> None:
        self.tela.configure(bg=self._cor("visor"))
        self._pintar_selecao()

    def _cor(self, chave: str) -> str:
        """Uma cor da paleta para o `tk.Canvas`, que (ao contrário dos widgets do CustomTkinter) não aceita o par «claro escuro»."""
        return self._apply_appearance_mode(C[chave])

    # ------------------------------------------------------------------ construção
    def _barra(self, itens, comando, prefixo: str) -> None:
        linha = ctk.CTkFrame(self, fg_color="transparent")
        linha.pack(fill="x", padx=14, pady=(8, 0))
        for chave, texto in itens:
            b = self.app._botao(linha, prefixo + t(texto), comando(chave), height=32)
            b.pack(side="left", padx=(0, 6))
            self.botoes[chave] = b

    def _campo_num(self, pai, rotulo: str, valor: float, aplicar, largura: int = 76) -> None:
        caixa = ctk.CTkFrame(pai, fg_color="transparent")
        caixa.pack(side="left", padx=(0, 8))
        self.etiqueta(caixa, rotulo).pack(anchor="w")
        var = tk.StringVar(value=f"{valor:g}")
        e = self.app._entrada(caixa, var, width=largura)
        e.pack()

        def aplicar_campo(_=None) -> None:
            try:
                v = float(var.get().replace(",", "."))
            except ValueError:
                v = float("nan")
            if not math.isfinite(v):
                var.set(f"{valor:g}")
                return
            if v != valor:
                aplicar(v)
        e.bind("<Return>", aplicar_campo)
        e.bind("<FocusOut>", aplicar_campo)

    def _botao_cor(self, pai, rotulo: str, cor: str, aplicar) -> None:
        caixa = ctk.CTkFrame(pai, fg_color="transparent")
        caixa.pack(side="left", padx=(0, 8))
        self.etiqueta(caixa, rotulo).pack(anchor="w")

        def escolher() -> None:
            nova = colorchooser.askcolor(color=cor or "#000000", parent=self)[1]
            if nova:
                aplicar(nova)
        ctk.CTkButton(caixa, text="", width=52, height=32, fg_color=cor or "#000000", hover_color=cor or "#000000", border_width=1,
                      border_color=C["borda"], command=escolher).pack()

    def _inspetor(self) -> None:
        for filho in self.insp.winfo_children():
            filho.destroy()
        m = self.m
        self.etiqueta(self.insp, t("web_editor_pagina"), wraplength=290, suave=False).pack(fill="x", pady=(4, 2))
        linha = ctk.CTkFrame(self.insp, fg_color="transparent")
        linha.pack(fill="x")
        self._campo_num(linha, "W", m.largura, lambda v: self._pagina(largura=v))
        self._campo_num(linha, "H", m.altura, lambda v: self._pagina(altura=v))
        self._botao_cor(linha, t("web_editor_fundo"), m.fundo, lambda c: self._pagina(fundo=c))
        e = m.por_id(self.sel) if self.sel is not None else None
        if e is None:
            return
        nomes = {"texto": "web_editor_texto", "retangulo": "web_editor_retangulo", "linha": "web_editor_linha", "numero": "web_editor_numero",
                 "imagem": "web_editor_imagem"}
        self.etiqueta(self.insp, t(nomes[e.tipo]), wraplength=290, suave=False).pack(fill="x", pady=(14, 2))
        linha = ctk.CTkFrame(self.insp, fg_color="transparent")
        linha.pack(fill="x")
        self._campo_num(linha, "X", e.x, lambda v: self._definir(x=v))
        self._campo_num(linha, "Y", e.y, lambda v: self._definir(y=v))
        if e.tipo in ("retangulo", "linha", "imagem"):
            linha = ctk.CTkFrame(self.insp, fg_color="transparent")
            linha.pack(fill="x", pady=(6, 0))
            self._campo_num(linha, "W", e.w, lambda v: self._definir(w=v))
            self._campo_num(linha, "H", e.h, lambda v: self._definir(h=v))
        if e.tipo == "texto":
            self.etiqueta(self.insp, t("web_editor_texto")).pack(fill="x", pady=(8, 0))
            var = tk.StringVar(value=e.texto)
            self.var_texto = var
            self.entrada_texto = self.app._entrada(self.insp, var)
            self.entrada_texto.pack(fill="x")
            var.trace_add("write", lambda *_: self._definir(texto=var.get()[:editor.MAX_TEXTO]))
        linha = ctk.CTkFrame(self.insp, fg_color="transparent")
        linha.pack(fill="x", pady=(8, 0))
        if e.tipo in ("texto", "numero"):
            self._campo_num(linha, t("web_editor_tamanho"), e.tamanho,
                            lambda v: self._definir(tamanho=min(max(v, editor.TAMANHO_MIN), editor.TAMANHO_MAX)))
            self._botao_cor(linha, t("web_editor_cor"), e.cor, lambda c: self._definir(cor=c))
        if e.tipo == "retangulo":
            self._botao_cor(linha, t("web_editor_cor"), e.cor, lambda c: self._definir(cor=c))
        if e.tipo in ("retangulo", "linha"):
            self._botao_cor(linha, t("web_editor_contorno"), e.contorno or "#000000",
                            lambda c: self._definir(contorno=c, espessura=e.espessura or 1.0))
            self._campo_num(linha, "pt", e.espessura, lambda v: self._definir(espessura=min(max(v, 0.0), 20.0)))
        if e.tipo == "texto":
            v_neg = tk.BooleanVar(value=e.negrito)
            self.caixa(self.insp, t("web_editor_negrito"), v_neg, command=lambda: self._definir(negrito=v_neg.get())).pack(anchor="w", pady=(8, 0))
        if e.tipo in ("texto", "numero"):
            v_rot = tk.BooleanVar(value=e.rot == 90)
            self.caixa(self.insp, t("web_editor_rodar"), v_rot, command=lambda: self._definir(rot=90 if v_rot.get() else 0)).pack(anchor="w", pady=(6, 0))

    # ------------------------------------------------------------------ ações (também usadas pelos testes)
    def _estado_botoes(self) -> None:
        m = self.m
        tem = self.sel is not None and m.por_id(self.sel) is not None
        for chave, ativo in (("desfazer", m.pode_desfazer()), ("refazer", m.pode_refazer()), ("duplicar", tem), ("frente", tem), ("tras", tem),
                             ("apagar", tem)):
            self.botoes[chave].configure(state="normal" if ativo else "disabled")
        p = m.problemas()
        texto = t("err_editor_numero") if p["numero"] else t("err_editor_digitos", texto=p["digitos"]) if p["digitos"] else ""
        self.l_erro.configure(text=texto)
        self.b_usar.configure(state="normal" if m.sem_problemas() and not self.app.a_gerar else "disabled")

    def _mudou(self, inspetor: bool = False, render: bool = True) -> None:
        if self.sel is not None and self.m.por_id(self.sel) is None:
            self.sel = None
            inspetor = True
        if inspetor:
            self._inspetor()
        self._estado_botoes()
        self._pintar_selecao()
        if render:
            self._agendar(120)

    def acrescentar(self, tipo: str, ficheiro: str | None = None) -> None:
        """Junta um elemento; a imagem pede o ficheiro (PNG ou JPG) numa janela, ou recebe-o já em `ficheiro` (os testes)."""
        if tipo == "imagem":
            self._juntar_imagem(ficheiro)
            return
        novo = self.m.adicionar(tipo)
        if novo is not None:
            self.sel = novo
            self._mudou(inspetor=True)

    def _juntar_imagem(self, ficheiro: str | None = None) -> None:
        ficheiro = ficheiro or filedialog.askopenfilename(parent=self, title=t("web_editor_imagem"), filetypes=[("PNG / JPG", "*.png *.jpg *.jpeg")])
        if not ficheiro:
            return
        try:
            novo = self.m.adicionar_imagem(Path(ficheiro).read_bytes())
        except (core.ErroRifas, OSError) as e:
            self.l_erro.configure(text=t("web_editor_imagem_invalida", mb=editor_modelo.MAX_ORIGINAL_MB) if isinstance(e, OSError) else str(e))
            return
        if novo is not None:
            self.sel = novo
            self._mudou(inspetor=True)

    def _a_desfazer(self) -> None:
        if self.m.desfazer():
            self._ajustar(forcar=True)
            self._mudou(inspetor=True)

    def _a_refazer(self) -> None:
        if self.m.refazer():
            self._ajustar(forcar=True)
            self._mudou(inspetor=True)

    def _a_duplicar(self) -> None:
        if self.sel is not None:
            novo = self.m.duplicar(self.sel)
            if novo is not None:
                self.sel = novo
                self._mudou(inspetor=True)

    def _a_frente(self) -> None:
        if self.sel is not None and self.m.ordem(self.sel, 1):
            self._mudou()

    def _a_tras(self) -> None:
        if self.sel is not None and self.m.ordem(self.sel, -1):
            self._mudou()

    def _a_apagar(self) -> None:
        if self.sel is not None and self.m.apagar(self.sel):
            self.sel = None
            self._mudou(inspetor=True)

    def _a_modelo(self) -> None:
        """«Começar com um modelo»: também se desfaz."""
        passado = [*self.m.passado, self.m._snapshot()]
        self.m.carregar(editor_modelo.modelo_com_talao())
        self.m.passado = passado[-editor_modelo.MAX_HISTORICO:]
        self.sel = None
        self._ajustar(forcar=True)
        self._mudou(inspetor=True)

    def _seta(self, dx: float, dy: float) -> None:
        if self.sel is not None:
            self.m.mover(self.sel, dx, dy, "seta")
            self._mudou()

    def _definir(self, **campos) -> None:
        if self.sel is not None and self.m.definir(self.sel, **campos):
            self._mudou(inspetor=set(campos) != {"texto"})

    def _pagina(self, **kw) -> None:
        self.m.pagina(**kw)
        self._ajustar(forcar=True)
        self._mudou(inspetor=True)

    # ------------------------------------------------------------------ o ecrã
    def _ajustar(self, forcar: bool = False) -> None:
        """A escala (px por pt): a rifa inteira cabe na tela. Se mudou, refaz-se a imagem."""
        if not self.winfo_exists():
            return
        larg = max(self.tela.winfo_width() - 2 * self.MARGEM, 240)
        alt = max(self.tela.winfo_height() - 2 * self.MARGEM, 120)
        nova = round(min(larg / self.m.largura, alt / self.m.altura, 2.5), 3)
        if forcar or abs(nova - self.escala) > 0.005:
            self.escala = nova
            self._agendar(0)
        self._pintar_selecao()

    def _px(self, x: float, y: float) -> tuple[float, float]:
        return self.MARGEM + x * self.escala, self.MARGEM + y * self.escala

    def _pt(self, px: float, py: float) -> tuple[float, float]:
        return (px - self.MARGEM) / self.escala, (py - self.MARGEM) / self.escala

    def _pintar_selecao(self) -> None:
        self.tela.delete("sel")
        if self.sel is None:
            return
        c = self.m.caixa(self.sel)
        if c is None:
            return
        x0, y0 = self._px(c[0] - 2, c[1] - 2)
        x1, y1 = self._px(c[2] + 2, c[3] + 2)
        self.tela.create_rectangle(x0, y0, x1, y1, outline=self._cor("acento"), dash=(4, 3), width=2, tags="sel")
        e = self.m.por_id(self.sel)
        if e is not None and e.tipo in ("retangulo", "linha"):
            hx, hy = self._px(e.x + e.w, e.y + e.h)
            self.tela.create_rectangle(hx - 5, hy - 5, hx + 5, hy + 5, fill=self._cor("acento"), outline=self._cor("sobre_acento"), tags="sel")

    def _agendar(self, atraso: int = 120) -> None:
        if self._espera:
            self.after_cancel(self._espera)
        self._espera = self.after(atraso, self._desenhar)

    def _desenhar(self) -> None:
        self._espera = None
        if not self.winfo_exists():
            return
        self.token += 1
        token, escala, lingua = self.token, self.escala, i18n.atual()
        try:
            desenho = self.m.desenho()
        except core.ErroRifas:
            return                                                # um desenho que ainda não serve (p.ex. sem número): a imagem velha fica
        gc.collect()                                              # ver App._analisar: o lixo do Tk apanha-se no fio principal

        def trabalho() -> None:
            if token != self.token:
                return
            try:
                with i18n.com_lingua(lingua):
                    png = core.png_de_pagina(editor.criar_template(desenho), max(round(72 * escala), 24))
                self.app.fila.put(("editor", token, png, None))
            except Exception as e:                                # noqa: BLE001
                self.app.fila.put(("editor", token, None, e))
        self.app.pool.submit(trabalho)

    def resultado(self, token: int, png: bytes | None, erro: Exception | None) -> None:
        if token != self.token or not self.winfo_exists():
            return
        if erro is not None:
            self.l_erro.configure(text=str(erro) if isinstance(erro, core.ErroRifas) else t("erro_inesperado", erro=erro))
            return
        if png is None:
            return
        import io

        from PIL import ImageTk
        self._foto = ImageTk.PhotoImage(Image.open(io.BytesIO(png)))
        self.tela.delete("pagina")
        self.tela.create_image(self.MARGEM, self.MARGEM, image=self._foto, anchor="nw", tags="pagina")
        self.tela.tag_lower("pagina")
        self._estado_botoes()

    # ------------------------------------------------------------------ o rato
    def _clicar(self, ev) -> None:
        self.tela.focus_set()
        x, y = self._pt(ev.x, ev.y)
        e = self.m.por_id(self.sel) if self.sel is not None else None
        if e is not None and e.tipo in ("retangulo", "linha"):
            hx, hy = self._px(e.x + e.w, e.y + e.h)
            if abs(ev.x - hx) <= 8 and abs(ev.y - hy) <= 8:       # a pega do canto: redimensionar
                self._arrasto = ("tamanho", e.id, x, y, e.w, e.h)
                return
        novo = self.m.elemento_em(x, y)
        if novo != self.sel:
            self.sel = novo
            self._inspetor()
            self._estado_botoes()
        self._pintar_selecao()
        e = self.m.por_id(novo) if novo is not None else None
        self._arrasto = ("mover", e.id, x, y, e.x, e.y) if e is not None else None

    def _arrastar(self, ev) -> None:
        if self._arrasto is None:
            return
        modo, id_, x0, y0, a, b = self._arrasto
        x, y = self._pt(ev.x, ev.y)
        dx, dy = x - x0, y - y0
        if modo == "mover":
            self.m.definir(id_, x=round(a + dx), y=round(b + dy))
        else:
            self.m.definir(id_, w=round(a + dx), h=round(b + dy))
        self._pintar_selecao()                                    # só a caixa tracejada: a imagem refaz-se ao largar

    def _largar(self, ev) -> None:
        if self._arrasto is not None:
            self._arrasto = None
            self._mudou(inspetor=True)

    # ------------------------------------------------------------------ usar
    def _usar(self) -> None:
        try:
            with i18n.com_lingua(i18n.atual()):
                modelo = editor.criar_template(self.m.desenho())
                digitos = galeria.criar_algarismos()
        except core.ErroRifas as e:
            self.l_erro.configure(text=str(e))
            return
        self.app.usar_galeria("editor", modelo, digitos)
        self.destroy()

    def destroy(self) -> None:
        if self._espera:
            try:
                self.after_cancel(self._espera)
            except Exception:
                pass
        super().destroy()


# ------------------------------------------------------------------ preçário (gerador de preçários para festas)
def _com_lingua(lingua: str, fn, *a):
    with i18n.com_lingua(lingua):
        return fn(*a)


def _hoje() -> int:
    import datetime
    return datetime.date.today().month


def _tingida(im: Image.Image, cor_hex: str) -> Image.Image:
    """`im` (preto sobre transparente) pintada de `cor_hex`, copiando o alfa (a forma): ver Precario._imagem."""
    r, g, b = hex_para_rgb(cor_hex)
    t = Image.new("RGBA", im.size, (r, g, b, 255))
    t.putalpha(im.getchannel("A"))
    return t


class Precario(Janela):
    """O preçário na app Windows: a mesma lógica do site (`core.precario`, `core.precario_catalogo`, `core.moeda`) numa janela: ocasião e tema, artigos (caixas por categoria), preços,
    moeda (a do país da língua ou uma inventada) e aspeto, com a pré-visualização desenhada no worker da app (o PDFium só corre lá; chega por `App._ev_precario`) e «Guardar PDF»,
    «Guardar imagem» e o ficheiro `.precario` (só os campos). Diferença para o site: a moeda escolhe-se numa lista de moedas (o Tk não tem os nomes dos países)."""

    EDICAO = True

    def __init__(self, app):
        super().__init__(app, t("web_precario"), 1120, 760)
        self.lingua = i18n.atual()
        self.token = 0
        self._espera = None
        self._foto = None
        self._a_aplicar = False                        # ao abrir um ficheiro as variáveis mudam todas de seguida: só se desenha no fim
        self._ocasiao_anterior = ""
        self.artigos = {a.id: a for a in precario_catalogo.artigos_da_lingua(self.lingua)}
        self.ocasioes = precario_catalogo.ocasioes_da_lingua(self.lingua)
        self.sugerida = precario_catalogo.ocasiao_da_epoca(_hoje(), self.lingua)
        self.linhas: list[dict] = []                   # {chave, artigo, nome, categoria, emoji}
        self.v_preco: dict[str, tk.StringVar] = {}
        self.cores = ["", "", ""]                            # as cores mudadas (principal, destaque, papel; vazio = a do desenho)
        self.logo = b""                                      # o logótipo (já reduzido): só vive nesta janela, nunca no ficheiro .precario
        self.v_logo_lugar = tk.StringVar()
        self._logo_lugares = {l: t(f"web_precario_logo_{l}") for l in precario.LOGO_LUGARES}
        self.v_logo_lugar.set(self._logo_lugares["esquerda"])
        self._icones_abertos = ""                            # a chave da linha cujas imagens (até 8) estão à vista
        self._imagens: dict[tuple[str, int], ctk.CTkImage] = {}
        self.fotos: dict[str, bytes] = {}                    # as fotos próprias (já reduzidas): só vivem nesta janela, nunca no ficheiro .precario
        self.v_preco2: dict[str, tk.StringVar] = {}           # o segundo preço (só com «dois tamanhos»)
        self.v_tamanhos = tk.BooleanVar()
        self.v_rotulo1, self.v_rotulo2 = tk.StringVar(), tk.StringVar()
        self.v_artigo = {a: tk.BooleanVar() for a in self.artigos}
        self.v_titulo, self.v_subtitulo, self.v_rodape, self.v_meu = (tk.StringVar() for _ in range(4))
        self.v_moeda = tk.StringVar()
        self.v_inventada, self.v_inv_antes, self.v_imagens = tk.BooleanVar(), tk.BooleanVar(), tk.BooleanVar(value=True)
        self.v_inv_nome, self.v_inv_casas = tk.StringVar(), tk.StringVar(value="0")
        self.v_formato, self.v_orientacao, self.v_colunas = tk.StringVar(value="A4"), tk.StringVar(), tk.StringVar()
        self.v_desenho, self.v_ocasiao = tk.StringVar(value="quermesse"), tk.StringVar()
        for v, maximo in ((self.v_titulo, precario.MAX_TITULO), (self.v_subtitulo, precario.MAX_SUBTITULO), (self.v_rodape, precario.MAX_RODAPE),
                          (self.v_rotulo1, precario.MAX_ROTULO), (self.v_rotulo2, precario.MAX_ROTULO)):
            _limitar(v, maximo)
        self._orientacoes = {"vertical": t("web_precario_vertical"), "horizontal": t("web_precario_horizontal")}
        self._colunas = {0: t("web_precario_auto"), 1: "1", 2: "2", 3: "3"}
        self._formatos = {f: (t("web_precario_cartoes") if f == precario.CARTOES else f) for f in precario.FORMATOS}
        self.v_orientacao.set(self._orientacoes["vertical"])
        self.v_colunas.set(self._colunas[0])
        self.v_formato.set(self._formatos["A4"])
        self._moedas = {f"{m.codigo} ({m.simbolo})": m.codigo for m in moeda.MOEDAS.values()}
        padrao = moeda.moeda_por_omissao(self.lingua)
        self.v_moeda.set(f"{padrao.codigo} ({padrao.simbolo})")
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        esq = ctk.CTkScrollableFrame(self, fg_color="transparent", width=420)
        esq.grid(row=0, column=0, sticky="ns", padx=(14, 0), pady=12)
        self.etiqueta(esq, t("web_precario_intro"), wraplength=400).pack(fill="x", pady=(0, 6))
        self.etiqueta(esq, t("web_precario_ocasiao")).pack(fill="x")
        self.m_ocasiao = self._menu(esq, [self._nome_ocasiao(o) for o in self.ocasioes], self._mudar_ocasiao)
        self.m_ocasiao.pack(fill="x", pady=(0, 6))
        self.etiqueta(esq, t("web_precario_aspeto")).pack(fill="x")
        self.m_desenho = self._menu(esq, [d.nome for d in precario.DESENHOS], self._mudar_desenho)
        self.m_desenho.pack(fill="x", pady=(0, 8))
        self.etiqueta(esq, t("web_precario_artigos")).pack(fill="x", pady=(4, 0))
        self.f_artigos = ctk.CTkFrame(esq, fg_color="transparent")
        self.f_artigos.pack(fill="x")
        for c in precario_catalogo.CATEGORIAS.values():
            itens = [a for a in self.artigos.values() if a.categoria == c.id]
            if not itens:
                continue
            ctk.CTkLabel(self.f_artigos, text=precario_catalogo.nome(c, self.lingua), anchor="w", text_color=C["texto"], font=ctk.CTkFont(FONTE, 13, "bold")).pack(fill="x", pady=(8, 2))
            for a in itens:
                self.caixa(self.f_artigos, precario_catalogo.nome(a, self.lingua), self.v_artigo[a.id], command=lambda i=a.id: self._alternar(i)).pack(anchor="w", pady=1)
        self.etiqueta(esq, t("web_precario_combos")).pack(fill="x", pady=(10, 0))                  # combos: 2 a 4 artigos de qualquer secção, num só preço
        self.etiqueta(esq, t("web_precario_combos_dica"), wraplength=400).pack(fill="x")
        self._nomes_combo = {}
        for a in self.artigos.values():
            n = precario_catalogo.nome(a, self.lingua)
            self._nomes_combo[n if n not in self._nomes_combo else f"{n} ({a.id})"] = a.id
        self.v_combo = [tk.StringVar(value="") for _ in range(precario.MAX_COMBO)]
        self.m_combo = []
        for i, v in enumerate(self.v_combo):
            m = self._menu(esq, ["", *self._nomes_combo], lambda _: None, variavel=v)
            m.pack(fill="x", pady=1)
            self.m_combo.append(m)
        self.v_combo_nome = tk.StringVar()
        linha_combo = ctk.CTkFrame(esq, fg_color="transparent")
        linha_combo.pack(fill="x", pady=(4, 0))
        app._entrada(linha_combo, self.v_combo_nome, placeholder_text=t("web_precario_combo_nome")).pack(side="left", fill="x", expand=True)
        app._botao(linha_combo, t("web_precario_combo_juntar"), self._juntar_combo, width=120).pack(side="left", padx=(6, 0))
        meu = ctk.CTkFrame(esq, fg_color="transparent")
        meu.pack(fill="x", pady=(10, 0))
        self.e_meu = app._entrada(meu, self.v_meu, placeholder_text=t("web_precario_nome_artigo"))
        self.e_meu.pack(side="left", fill="x", expand=True)
        app._botao(meu, "+", self._juntar, width=36).pack(side="left", padx=(6, 0))
        self.etiqueta(esq, t("web_precario_dica_preco"), wraplength=400).pack(fill="x", pady=(10, 0))
        self.f_precos = ctk.CTkFrame(esq, fg_color="transparent")
        self.f_precos.pack(fill="x")
        self.etiqueta(esq, t("web_precario_moeda")).pack(fill="x", pady=(12, 0))
        self.m_moeda = self._menu(esq, list(self._moedas), lambda _: self._agendar(0), variavel=self.v_moeda)
        self.m_moeda.pack(fill="x", pady=(0, 4))
        self.caixa(esq, t("web_precario_moeda_inventada"), self.v_inventada, command=lambda: self._agendar(0)).pack(anchor="w", pady=2)
        inv = ctk.CTkFrame(esq, fg_color="transparent")
        inv.pack(fill="x")
        self.etiqueta(inv, t("web_precario_inventada_nome")).pack(fill="x")
        app._entrada(inv, self.v_inv_nome).pack(fill="x", pady=(0, 4))
        self.caixa(inv, t("web_precario_inventada_antes"), self.v_inv_antes, command=lambda: self._agendar(0)).pack(anchor="w")
        linha_c = ctk.CTkFrame(inv, fg_color="transparent")
        linha_c.pack(fill="x", pady=(4, 0))
        self.etiqueta(linha_c, t("web_precario_inventada_casas")).pack(side="left")
        self._menu(linha_c, ["0", "1", "2"], lambda _: self._agendar(0), variavel=self.v_inv_casas, largura=70).pack(side="right")
        for rotulo, var in ((t("web_precario_campo_titulo"), self.v_titulo), (t("web_precario_campo_subtitulo"), self.v_subtitulo), (t("web_precario_campo_rodape"), self.v_rodape)):
            self.etiqueta(esq, rotulo).pack(fill="x", pady=(8, 0))
            app._entrada(esq, var).pack(fill="x")
        opcoes = ctk.CTkFrame(esq, fg_color="transparent")
        opcoes.pack(fill="x", pady=(8, 0))
        for rotulo, valores, var in ((t("web_precario_formato"), list(self._formatos.values()), self.v_formato),
                                     (t("web_precario_vertical") + " / " + t("web_precario_horizontal"), list(self._orientacoes.values()), self.v_orientacao),
                                     (t("web_precario_colunas"), list(self._colunas.values()), self.v_colunas)):
            col = ctk.CTkFrame(opcoes, fg_color="transparent")
            col.pack(side="left", expand=True, fill="x", padx=2)
            self.etiqueta(col, rotulo, wraplength=120).pack(fill="x")
            self._menu(col, valores, lambda _: self._agendar(0), variavel=var).pack(fill="x")
        self.caixa(esq, t("web_precario_imagens"), self.v_imagens, command=lambda: self._agendar(0)).pack(anchor="w", pady=(8, 4))
        self.caixa(esq, t("web_precario_tamanhos"), self.v_tamanhos, command=self._precos).pack(anchor="w", pady=(0, 2))
        self.f_rotulos = ctk.CTkFrame(esq, fg_color="transparent")                # os nomes das duas colunas: só com «dois tamanhos»
        self.etiqueta(self.f_rotulos, t("web_precario_rotulos")).pack(fill="x")
        linha_r = ctk.CTkFrame(self.f_rotulos, fg_color="transparent")
        linha_r.pack(fill="x")
        for var, padrao in ((self.v_rotulo1, t("web_precario_tamanho_1")), (self.v_rotulo2, t("web_precario_tamanho_2"))):
            app._entrada(linha_r, var, width=120, placeholder_text=padrao).pack(side="left", padx=(0, 6))
            var.trace_add("write", lambda *_: self._agendar())
        self.etiqueta(esq, t("web_precario_cores")).pack(fill="x", pady=(10, 0))                   # as cores do desenho, que a pessoa muda
        linha_cores = ctk.CTkFrame(esq, fg_color="transparent")
        linha_cores.pack(fill="x")
        self.b_cores = []
        for i, chave in enumerate(("web_precario_cor_principal", "web_precario_cor_destaque", "web_precario_cor_papel")):
            b = ctk.CTkButton(linha_cores, text=t(chave), height=30, corner_radius=8, border_width=1, border_color=C["borda"], font=ctk.CTkFont(FONTE, 11), command=lambda k=i: self._escolher_cor(k))
            b.pack(side="left", expand=True, fill="x", padx=2)
            self.b_cores.append(b)
        self.b_repor_cores = app._botao(esq, t("web_precario_cores_repor"), lambda: self._repor_cores(), height=28)
        self.b_repor_cores.pack(fill="x", pady=(4, 0))
        self.etiqueta(esq, t("web_precario_logo")).pack(fill="x", pady=(10, 0))
        self.b_logo = app._botao(esq, t("web_precario_logo_escolher"), self._escolher_logo, height=30)
        self.b_logo.pack(fill="x")
        self.m_logo_lugar = self._menu(esq, list(self._logo_lugares.values()), lambda _: self._agendar(0), variavel=self.v_logo_lugar)
        self.m_logo_lugar.pack(fill="x", pady=(4, 0))
        self.etiqueta(esq, t("web_precario_logo_dica"), wraplength=400).pack(fill="x", pady=(2, 0))
        self._atualizar_cores()
        self.b_pdf = app._botao(esq, t("win_precario_pdf"), self._guardar_pdf, True, icone="gerar", height=40)
        self.b_pdf.pack(fill="x", pady=(8, 4))
        self.b_imagem = app._botao(esq, t("win_precario_imagem"), self._guardar_imagem, height=34)
        self.b_imagem.pack(fill="x", pady=2)
        app._botao(esq, t("web_vales_titulo") + "…", self._vales, height=34).pack(fill="x", pady=2)
        app._botao(esq, t("web_etiquetas_titulo") + "…", self._etiquetas, height=34).pack(fill="x", pady=2)
        app._botao(esq, t("win_precario_guardar"), self._guardar_ficheiro, height=34).pack(fill="x", pady=2)
        app._botao(esq, t("win_precario_abrir"), self._abrir_ficheiro, height=34).pack(fill="x", pady=2)
        self.l_erro = self.etiqueta(esq, "", wraplength=400)
        self.l_erro.configure(text_color=C["erro"])
        self.l_erro.pack(fill="x", pady=(6, 0))
        self.previa = ctk.CTkLabel(self, text=t("web_precario_vazio"), fg_color=C["visor"], corner_radius=12, text_color=C["suave"], wraplength=420)
        self.previa.grid(row=0, column=1, sticky="nsew", padx=14, pady=12)
        for v in (self.v_titulo, self.v_subtitulo, self.v_rodape, self.v_inv_nome):
            v.trace_add("write", lambda *_: self._agendar())
        inicial = self.sugerida or (self.ocasioes[0] if self.ocasioes else None)
        if inicial is not None:
            self._escolher_ocasiao(self._nome_ocasiao(inicial))
        self.marcar_guardada()
        self._agendar(0)

    def estado(self) -> tuple:
        def preco(precos, ln):
            return precos[ln["chave"]].get() if ln["chave"] in precos else ""
        campos = (self.v_titulo, self.v_subtitulo, self.v_rodape, self.v_desenho, self.v_formato, self.v_orientacao, self.v_colunas, self.v_imagens, self.v_moeda,
                  self.v_inventada, self.v_inv_nome, self.v_inv_antes, self.v_inv_casas, self.v_tamanhos, self.v_rotulo1, self.v_rotulo2, self.v_logo_lugar)
        linhas = [{**ln, "chave": "", "preco": preco(self.v_preco, ln), "preco2": preco(self.v_preco2, ln), "foto": self.fotos.get(ln["chave"], b"")} for ln in self.linhas]
        return [v.get() for v in campos], linhas, list(self.cores), self.logo

    # -- widgets
    def _menu(self, pai, valores, comando, variavel=None, largura=None) -> ctk.CTkOptionMenu:
        kw = {"width": largura} if largura else {}
        if variavel is not None:
            kw["variable"] = variavel
        return ctk.CTkOptionMenu(pai, values=valores, corner_radius=8, height=32, fg_color=C["campo"], button_color=C["borda"], button_hover_color=C["acento_suave"],
                                 text_color=C["texto"], dropdown_fg_color=C["cartao"], dropdown_text_color=C["texto"], dropdown_hover_color=C["acento_suave"],
                                 font=ctk.CTkFont(FONTE, 13), command=comando, **kw)

    def _nome_ocasiao(self, o) -> str:
        return ("★ " if self.sugerida is not None and self.sugerida.id == o.id else "") + precario_catalogo.nome(o, self.lingua)

    # -- escolhas
    def _mudar_ocasiao(self, nome: str) -> None:
        """A pessoa escolheu outra ocasião no menu: troca os artigos, o desenho e as cores, por isso pergunta primeiro se há alterações. Andar de
        ocasião em ocasião sem mexer em mais nada não é uma alteração."""
        limpa = self.estado() == self._guardado
        if not limpa and not self.pode_fechar():
            self.m_ocasiao.set(self._nome_ocasiao(precario_catalogo.OCASIOES[self._ocasiao_anterior]))      # o menu já mostrava a nova
            return
        self._escolher_ocasiao(nome)
        if limpa:
            self.marcar_guardada()

    def _escolher_ocasiao(self, nome: str) -> None:
        o = next((x for x in self.ocasioes if self._nome_ocasiao(x) == nome), None)
        if o is None:
            return
        anterior = precario_catalogo.nome(precario_catalogo.OCASIOES[self._ocasiao_anterior], self.lingua) if self._ocasiao_anterior else ""
        self.v_ocasiao.set(o.id)
        self.m_ocasiao.set(nome)
        self.v_desenho.set(o.desenho)
        self.m_desenho.set(precario.POR_ID[o.desenho].nome)
        self.cores = ["", "", ""]
        self._atualizar_cores()
        if not self.v_titulo.get().strip() or self.v_titulo.get() == anterior:
            self.v_titulo.set(precario_catalogo.nome(o, self.lingua)[:precario.MAX_TITULO])
        self._ocasiao_anterior = o.id
        for a, v in self.v_artigo.items():
            v.set(a in o.artigos)
        livres = [ln for ln in self.linhas if not ln["artigo"]]
        self.linhas = [{"chave": a, "artigo": a, "nome": "", "categoria": "", "emoji": ""} for a in o.artigos if a in self.artigos] + livres
        self._precos()

    def _mudar_desenho(self, nome: str) -> None:
        self.v_desenho.set(next(d.id for d in precario.DESENHOS if d.nome == nome))
        self.cores = ["", "", ""]                      # as cores mudadas eram as do desenho anterior
        self._atualizar_cores()
        self._agendar(0)

    # -- cores e logótipo
    def _cor_atual(self, i: int) -> str:
        d = precario.POR_ID[self.v_desenho.get() or "quermesse"]
        return self.cores[i] or precario.hex_de((d.principal, d.destaque, d.papel)[i])

    def _atualizar_cores(self) -> None:
        """Pinta cada botão de cor com a cor que representa (o texto claro ou escuro, para se ler) e ajusta o que depende de haver logótipo."""
        for i, b in enumerate(self.b_cores):
            cor = self._cor_atual(i)
            rgb = tuple(int(cor[k:k + 2], 16) / 255 for k in (1, 3, 5))
            b.configure(fg_color=cor, hover_color=cor, text_color="#111111" if precario._luminancia(rgb) > 0.55 else "#ffffff")
        self.b_repor_cores.configure(state="normal" if any(self.cores) else "disabled")
        self.b_logo.configure(text=t("web_precario_logo_tirar") if self.logo else t("web_precario_logo_escolher"))
        self.m_logo_lugar.configure(state="normal" if self.logo else "disabled")

    def _escolher_cor(self, i: int, valor: str | None = None) -> bool:
        """Muda uma das 3 cores com o seletor do Windows (`valor` só serve aos testes)."""
        valor = valor or colorchooser.askcolor(color=self._cor_atual(i), parent=self)[1]
        if not valor:
            return False
        try:
            marca.cor_de_hex(valor)
        except core.ErroRifas as e:
            self.l_erro.configure(text=str(e))
            return False
        self.cores[i] = valor.lower()
        self._atualizar_cores()
        self._agendar(0)
        return True

    def _repor_cores(self) -> None:
        self.cores = ["", "", ""]
        self._atualizar_cores()
        self._agendar(0)

    def _escolher_logo(self, ficheiro: str | None = None) -> bool:
        """Põe o logótipo (PNG ou JPG, reduzido) ou, se já há um, tira-o. `ficheiro` só serve aos testes."""
        if self.logo and ficheiro is None:
            self.logo = b""
            self._atualizar_cores()
            self._agendar(0)
            return True
        ficheiro = ficheiro or filedialog.askopenfilename(parent=self, title=t("web_precario_logo"), filetypes=[("PNG / JPG", "*.png *.jpg *.jpeg")])
        if not ficheiro:
            return False
        try:
            p = Path(ficheiro)
            if p.stat().st_size > precario.MAX_LOGO_BYTES:
                raise core.ErroRifas("err_logotipo", mb=marca.MAX_MB)
            self.logo = precario.logo_de_bytes(p.read_bytes())
        except (core.ErroRifas, OSError) as e:
            self.l_erro.configure(text=str(e) if isinstance(e, core.ErroRifas) else t("err_logotipo", mb=marca.MAX_MB))
            return False
        self.l_erro.configure(text="")
        self._atualizar_cores()
        self._agendar(0)
        return True

    def _alternar(self, artigo: str) -> None:
        if self.v_artigo[artigo].get():
            if not any(ln["artigo"] == artigo for ln in self.linhas) and len(self.linhas) < precario.MAX_LINHAS:
                self.linhas.append({"chave": artigo, "artigo": artigo, "nome": "", "categoria": "", "emoji": ""})
            else:
                self.v_artigo[artigo].set(any(ln["artigo"] == artigo for ln in self.linhas))
        else:
            self.linhas = [ln for ln in self.linhas if ln["artigo"] != artigo]
        self._precos()

    def _juntar(self) -> None:
        nome = self.v_meu.get().strip()[:precario.MAX_NOME]
        if not nome or len(self.linhas) >= precario.MAX_LINHAS:
            return
        self.linhas.append({"chave": f"c{len(self.linhas)}-{nome}", "artigo": "", "nome": nome, "categoria": "extras", "emoji": ""})
        self.v_meu.set("")
        self._precos()

    def _juntar_combo(self, artigos: list[str] | None = None, nome: str | None = None) -> bool:
        """Junta um combo (2 a 4 artigos diferentes, de qualquer secção) com um nome opcional; sem argumentos lê o que está nas listas (os argumentos só servem aos testes)."""
        if artigos is None:
            artigos = [self._nomes_combo[v.get()] for v in self.v_combo if v.get() in self._nomes_combo]
        nome = (self.v_combo_nome.get() if nome is None else nome).strip()[:precario.MAX_NOME]
        if not precario.MIN_COMBO <= len(artigos) <= precario.MAX_COMBO or len(set(artigos)) != len(artigos) or len(self.linhas) >= precario.MAX_LINHAS:
            self.l_erro.configure(text=t("err_precario_combo", min=precario.MIN_COMBO, max=precario.MAX_COMBO))
            return False
        self.l_erro.configure(text="")
        self.linhas.append({"chave": f"m{len(self.linhas)}-{'+'.join(artigos)}", "artigo": "", "nome": nome, "categoria": "menus", "emoji": "", "combo": tuple(artigos)})
        for v in self.v_combo:
            v.set("")
        self.v_combo_nome.set("")
        self._precos()
        return True

    def _escolher_foto(self, chave: str, ficheiro: str | None = None) -> bool:
        """Põe a foto própria do artigo (PNG ou JPG, reduzida) ou, se já tem uma, tira-a. `ficheiro` só serve aos testes."""
        if chave in self.fotos and ficheiro is None:
            del self.fotos[chave]
            self._precos()
            return True
        ficheiro = ficheiro or filedialog.askopenfilename(parent=self, title=t("web_precario_foto"), filetypes=[("PNG / JPG", "*.png *.jpg *.jpeg")])
        if not ficheiro:
            return False
        try:
            self.fotos[chave] = precario.foto_de_bytes(Path(ficheiro).read_bytes())
        except (core.ErroRifas, OSError) as e:
            self.l_erro.configure(text=str(e) if isinstance(e, core.ErroRifas) else t("err_foto", mb=precario.MAX_FOTO_BYTES // 1_000_000))
            return False
        self.l_erro.configure(text="")
        self._precos()
        return True

    def _imagem(self, codigo: str, lado: int) -> ctk.CTkImage:
        """A imagem de um artigo (a do PDF, `core/icones_precario/`) para um botão. As bibliotecas de contorno
        (`precario_catalogo.FONTES_EXTRA[fonte].monocromatica`) são pretas sobre transparente: pintam-se da cor
        do texto de cada modo (`C["texto"]`, claro/escuro), em vez de aparecerem sempre a preto."""
        chave = (codigo, lado)
        if chave not in self._imagens:
            fonte = codigo.split(":", 1)[0] if ":" in codigo else ""
            info = precario_catalogo.FONTES_EXTRA.get(fonte)
            with Image.open(precario.caminho_icone(codigo)) as im:
                im = im.convert("RGBA")
                if info and info.monocromatica:
                    claro, escuro = (_tingida(im, cor) for cor in C["texto"])
                    self._imagens[chave] = ctk.CTkImage(light_image=claro, dark_image=escuro, size=(lado, lado))
                else:
                    self._imagens[chave] = ctk.CTkImage(light_image=im, dark_image=im, size=(lado, lado))
        return self._imagens[chave]

    def _escolher_icone(self, chave: str, codigo: str | None = None) -> bool:
        """Sem `codigo`, abre ou fecha as imagens à escolha do artigo; com `codigo` (uma delas), põe-na (a de omissão volta a ser a do catálogo)."""
        ln = next((x for x in self.linhas if x["chave"] == chave), None)
        if ln is None or not ln["artigo"]:
            return False
        icones = self.artigos[ln["artigo"]].icones
        if codigo is None:
            self._icones_abertos = "" if self._icones_abertos == chave else chave
        elif codigo in icones:
            ln["emoji"] = "" if codigo == icones[0] else codigo
        else:
            return False
        self._precos()
        return True

    def _tirar(self, chave: str) -> None:
        ln = next((x for x in self.linhas if x["chave"] == chave), None)
        if ln is None:
            return
        if ln["artigo"]:
            self.v_artigo[ln["artigo"]].set(False)
        self.linhas.remove(ln)
        self._precos()

    def _nome_da_linha(self, ln: dict) -> str:
        if ln.get("combo"):
            return ln["nome"] or " + ".join(precario_catalogo.nome(precario_catalogo.ARTIGOS[a], self.lingua) for a in ln["combo"])
        return ln["nome"] or precario_catalogo.nome(self.artigos[ln["artigo"]], self.lingua)

    def _precos(self) -> None:
        """Refaz as linhas de preço (uma por artigo escolhido); o que já se escreveu fica (as variáveis vivem em `v_preco`)."""
        for w in self.f_precos.winfo_children():
            w.destroy()
        ctk.CTkLabel(self.f_precos, text=t("web_precario_escolhidos", n=len(self.linhas)), anchor="w", text_color=C["texto"], font=ctk.CTkFont(FONTE, 13, "bold")).pack(fill="x", pady=(8, 2))
        for ln in self.linhas:
            v = self.v_preco.get(ln["chave"])
            if v is None:
                v = self.v_preco[ln["chave"]] = tk.StringVar()
                v.trace_add("write", lambda *_: self._agendar())
            caixa = ctk.CTkFrame(self.f_precos, fg_color="transparent")
            caixa.pack(fill="x", pady=1)
            linha = ctk.CTkFrame(caixa, fg_color="transparent")
            linha.pack(fill="x")
            atual = ln["emoji"] or (self.artigos[ln["artigo"]].emoji if ln["artigo"] else "")
            if atual and ln["artigo"] and len(self.artigos[ln["artigo"]].icones) > 1:         # a imagem do artigo: um botão que abre as outras (até 8)
                ctk.CTkButton(linha, text="", image=self._imagem(atual, 22), width=30, height=28, corner_radius=8, fg_color=C["acento_suave"] if self._icones_abertos == ln["chave"] else "transparent",
                              hover_color=C["borda"], command=lambda c=ln["chave"]: self._escolher_icone(c)).pack(side="left", padx=(0, 4))
            ctk.CTkLabel(linha, text=self._nome_da_linha(ln), anchor="w", text_color=C["texto"], font=ctk.CTkFont(FONTE, 12), width=156).pack(side="left")
            ctk.CTkEntry(linha, textvariable=v, width=100 if not self.v_tamanhos.get() else 70, height=28, corner_radius=8, fg_color=C["campo"], border_color=C["borda"], text_color=C["texto"],
                         font=ctk.CTkFont(FONTE, 12), placeholder_text=self.v_rotulo1.get().strip() or t("web_precario_tamanho_1") if self.v_tamanhos.get() else t("web_precario_preco"),
                         placeholder_text_color=C["suave"]).pack(side="left", padx=4)
            if self.v_tamanhos.get():
                v2 = self.v_preco2.get(ln["chave"])
                if v2 is None:
                    v2 = self.v_preco2[ln["chave"]] = tk.StringVar()
                    v2.trace_add("write", lambda *_: self._agendar())
                ctk.CTkEntry(linha, textvariable=v2, width=70, height=28, corner_radius=8, fg_color=C["campo"], border_color=C["borda"], text_color=C["texto"],
                             font=ctk.CTkFont(FONTE, 12), placeholder_text=self.v_rotulo2.get().strip() or t("web_precario_tamanho_2"), placeholder_text_color=C["suave"]).pack(side="left", padx=(0, 4))
            ctk.CTkButton(linha, text="✓ " + t("web_precario_foto") if ln["chave"] in self.fotos else t("web_precario_foto"), width=64, height=28, corner_radius=8,
                          fg_color=C["acento_suave"] if ln["chave"] in self.fotos else C["campo"], hover_color=C["borda"], text_color=C["texto"], border_width=1,
                          border_color=C["borda"], font=ctk.CTkFont(FONTE, 11), command=lambda c=ln["chave"]: self._escolher_foto(c)).pack(side="left", padx=(0, 4))
            ctk.CTkButton(linha, text="×", width=28, height=28, corner_radius=8, fg_color=C["campo"], hover_color=C["borda"], text_color=C["texto"], border_width=1,
                          border_color=C["borda"], command=lambda c=ln["chave"]: self._tirar(c)).pack(side="left")
            if self._icones_abertos == ln["chave"] and ln["artigo"]:                           # as imagens à escolha, agrupadas por biblioteca (uma fila por grupo: o
                icones = self.artigos[ln["artigo"]].icones                                     # pack() do Tk não as quebra sozinho; o catálogo já as dá nesta ordem)
                grupos = [(f, list(g)) for f, g in itertools.groupby(icones, key=lambda c: c.split(":", 1)[0] if ":" in c else "")]
                for fonte, grupo in grupos:
                    if len(grupos) > 1:
                        nome_fonte = precario_catalogo.FONTES_EXTRA[fonte].nome if fonte else "Noto Emoji"
                        ctk.CTkLabel(caixa, text=nome_fonte, text_color=C["suave"], font=ctk.CTkFont(FONTE, 10), anchor="w").pack(fill="x", padx=(34, 0), pady=(2, 0))
                    opcoes = ctk.CTkFrame(caixa, fg_color="transparent")
                    opcoes.pack(fill="x", padx=(34, 0), pady=(0, 4))
                    for codigo in grupo:
                        ctk.CTkButton(opcoes, text="", image=self._imagem(codigo, 30), width=40, height=40, corner_radius=8, border_width=2,
                                      border_color=C["acento"] if codigo == atual else C["borda"], fg_color=C["acento_suave"] if codigo == atual else C["campo"], hover_color=C["borda"],
                                      command=lambda c=ln["chave"], k=codigo: self._escolher_icone(c, k)).pack(side="left", padx=(0, 4))
        if self.v_tamanhos.get():
            self.f_rotulos.pack(fill="x", before=self.b_pdf)
        else:
            self.f_rotulos.pack_forget()
        self._agendar(0)

    # -- o preçário e a pré-visualização
    def precario(self) -> "precario.Precario":
        """O `core.precario.Precario` do que está na janela (levanta `ErroRifas` se um preço não se lê)."""
        nome = " ".join(self.v_inv_nome.get().split())
        if self.v_inventada.get() and nome:
            m = moeda.MoedaInventada(nome, self.v_inv_antes.get(), int(self.v_inv_casas.get() or 0))
        else:
            m = moeda.MOEDAS[self._moedas.get(self.v_moeda.get(), "EUR")]
        casa = 10 ** (3 - m.decimais)                                # às casas da moeda, como se desenha: é o que volta do ficheiro
        linhas = []
        for ln in self.linhas:
            texto = self.v_preco[ln["chave"]].get().strip() if ln["chave"] in self.v_preco else ""
            preco = None
            if texto:
                preco = moeda.valor_de_texto(texto, self.lingua)
                if preco is None:
                    raise core.ErroRifas("err_precario_texto", car=texto[:14])
                preco = (preco + casa // 2) // casa * casa
            texto2 = self.v_preco2[ln["chave"]].get().strip() if self.v_tamanhos.get() and ln["chave"] in self.v_preco2 else ""
            preco2 = None
            if texto2:
                preco2 = moeda.valor_de_texto(texto2, self.lingua)
                if preco2 is None:
                    raise core.ErroRifas("err_precario_texto", car=texto2[:14])
                preco2 = (preco2 + casa // 2) // casa * casa
            linhas.append(precario.Linha(ln["artigo"], ln["nome"], preco, ln["categoria"], ln["emoji"], preco2, self.fotos.get(ln["chave"], b""), tuple(ln.get("combo", ()))))
        orientacao = next((k for k, v in self._orientacoes.items() if v == self.v_orientacao.get()), "vertical")
        colunas = next((k for k, v in self._colunas.items() if v == self.v_colunas.get()), 0)
        formato = next((k for k, v in self._formatos.items() if v == self.v_formato.get()), "A4")
        return precario.Precario(linhas=tuple(linhas), titulo=self.v_titulo.get().strip()[:precario.MAX_TITULO], subtitulo=self.v_subtitulo.get().strip()[:precario.MAX_SUBTITULO],
                                 rodape=self.v_rodape.get().strip()[:precario.MAX_RODAPE], desenho=self.v_desenho.get() or "quermesse", formato=formato,
                                 orientacao=orientacao, colunas=colunas, imagens=self.v_imagens.get(), moeda=m, lingua=self.lingua,
                                 tamanhos=self.v_tamanhos.get(), rotulos=(self.v_rotulo1.get().strip() or i18n.traduzir("web_precario_tamanho_1", self.lingua), self.v_rotulo2.get().strip() or i18n.traduzir("web_precario_tamanho_2", self.lingua)),
                                 cores=tuple(self.cores), logo=self.logo, logo_lugar=next((k for k, v in self._logo_lugares.items() if v == self.v_logo_lugar.get()), "esquerda"))

    def _agendar(self, atraso: int = 350) -> None:
        if self._a_aplicar or not self.winfo_exists():
            return
        if self._espera:
            self.after_cancel(self._espera)
        self._espera = self.after(atraso, self._desenhar)

    def _desenhar(self) -> None:
        self._espera = None
        self.token += 1
        token = self.token
        try:
            p = self.precario()
        except core.ErroRifas as e:
            self.l_erro.configure(text=str(e))
            return
        if not p.linhas:
            self.l_erro.configure(text="")
            self._foto = None
            self.previa.configure(image="", text=t("web_precario_vazio"))
            return
        gc.collect()                                     # ver App._analisar: o lixo do Tk apanha-se no fio principal

        def trabalho() -> None:
            if token != self.token:
                return
            try:
                with i18n.com_lingua(p.lingua):
                    png = core.png_de_pagina(precario.criar_pdf(p), 110)
                self.app.fila.put(("precario", token, png, None))
            except Exception as e:                       # os textos que a letra nao tem, etc.
                self.app.fila.put(("precario", token, None, e))
        self.app.pool.submit(trabalho)

    def resultado(self, token: int, png: bytes | None, erro: Exception | None) -> None:
        if token != self.token or not self.winfo_exists():
            return
        self.l_erro.configure(text="" if erro is None else (str(erro) if isinstance(erro, core.ErroRifas) else t("erro_inesperado", erro=erro)))
        if png is None:
            return
        import io
        im = Image.open(io.BytesIO(png))
        self.update_idletasks()
        im.thumbnail((max(self.previa.winfo_width() - 20, 200), max(self.previa.winfo_height() - 20, 200)), Image.LANCZOS)
        self._foto = ctk.CTkImage(light_image=im, dark_image=im, size=im.size)
        self.previa.configure(image=self._foto, text="")

    # -- guardar e abrir
    def _guardar(self, titulo: str, extensao: str, tipo: str, dados, destino: str | None = None, gravar=None) -> Path | None:
        """Pergunta onde guardar e grava o que `dados` devolve (ou entrega-o a `gravar(destino, conteudo)`). O caminho, ou None se desistiu/falhou."""
        try:
            conteudo = dados(self.precario())
        except core.ErroRifas as e:
            self.l_erro.configure(text=str(e))
            return None
        destino = destino or filedialog.asksaveasfilename(parent=self, title=titulo.rstrip("…"), initialdir=self.app._dir_de(self.app.v_saida), initialfile="precario" + extensao,
                                                          defaultextension=extensao, filetypes=[(tipo, "*" + extensao), (t("dlg_tipo_todos"), "*.*")])
        if not destino:
            return None
        try:
            (gravar or (lambda onde, x: Path(onde).write_bytes(x)))(destino, conteudo)
        except OSError as e:
            messagebox.showerror(t("app_nome"), t("erro_inesperado", erro=e))
            return None
        self.l_erro.configure(text="")
        return Path(destino)

    def _vales(self) -> None:
        """«Vales numerados…»: só com uma moeda inventada com nome (o aviso diz como); abre a janela dos vales com o desenho e a moeda deste preçário."""
        nome = self.v_inv_nome.get().strip()
        if not self.v_inventada.get() or not nome:
            self.l_erro.configure(text=t("web_vales_intro"))
            return
        self.l_erro.configure(text="")
        antiga = self.app.w_extras.get("vales")
        if antiga is not None and antiga.winfo_exists():
            antiga.destroy()
        self.app.w_extras["vales"] = Vales(self.app, nome, vales.desenho_do_vale(self.v_desenho.get()), self.v_subtitulo.get())

    def _etiquetas(self) -> None:
        """«Etiquetas de levantamento…»: abre a janela das etiquetas com o preçário que está aqui (os artigos, os combos, os preços e o desenho)."""
        try:
            self.precario()
        except core.ErroRifas as e:
            self.l_erro.configure(text=str(e))
            return
        if not self.linhas:
            self.l_erro.configure(text=t("web_precario_vazio"))
            return
        self.l_erro.configure(text="")
        antiga = self.app.w_extras.get("etiquetas")
        if antiga is not None and antiga.winfo_exists():
            antiga.destroy()
        self.app.w_extras["etiquetas"] = Etiquetas(self.app, self)

    def _guardar_pdf(self, destino: str | None = None) -> Path | None:
        return self._guardar(t("win_precario_pdf"), ".pdf", "PDF", lambda p: _com_lingua(p.lingua, precario.criar_pdf, p), destino)

    def _guardar_imagem(self, destino: str | None = None) -> Path | None:
        """O caminho onde a imagem vai ficar: grava-se quando o worker a tiver desenhado."""
        return self._guardar(t("win_precario_imagem"), ".png", "PNG", lambda p: _com_lingua(p.lingua, precario.criar_pdf, p), destino,
                             lambda onde, pdf: self._desenhar_png("precario", onde, pdf))

    def _guardar_ficheiro(self, destino: str | None = None) -> Path | None:
        f = self._guardar(t("win_precario_guardar"), precario.EXTENSAO, "Preçário", precario.para_bytes, destino)
        if f is not None:
            self.marcar_guardada()
        return f

    def _abrir_ficheiro(self, ficheiro: str | None = None) -> bool:
        """Pergunta que preçário abrir (ou recebe o `ficheiro`, nos testes) e repõe a janela. False se desistiu ou o ficheiro não serve."""
        destino = ficheiro or filedialog.askopenfilename(parent=self, title=t("win_precario_abrir").rstrip("…"), initialdir=self.app._dir_de(self.app.v_saida),
                                                         filetypes=[("Preçário", "*" + precario.EXTENSAO), (t("dlg_tipo_todos"), "*.*")])
        if not destino:
            return False
        try:
            with open(destino, "rb") as f:
                p = precario.de_bytes(f.read(precario.MAX_BYTES + 1), self.lingua)
        except (OSError, core.ErroRifas) as e:
            messagebox.showwarning(t("app_nome"), str(e) if isinstance(e, core.ErroRifas) else t("erro_inesperado", erro=e))
            return False
        if not self.pode_fechar():
            return False
        self.aplicar(p)
        return True

    def aplicar(self, p: "precario.Precario") -> None:
        """Repõe a janela com o preçário `p`: os artigos que a língua vê voltam a ser caixas; os outros (de uma região que esta língua não vê, ou textos livres) ficam como linhas livres."""
        self._a_aplicar = True
        try:
            self.v_titulo.set(p.titulo)
            self.v_subtitulo.set(p.subtitulo)
            self.v_rodape.set(p.rodape)
            self.v_desenho.set(p.desenho)
            self.m_desenho.set(precario.POR_ID[p.desenho].nome)
            self.v_formato.set(self._formatos[p.formato])
            self.v_orientacao.set(self._orientacoes[p.orientacao])
            self.v_colunas.set(self._colunas[p.colunas])
            self.v_imagens.set(p.imagens)
            self.v_tamanhos.set(p.tamanhos)
            self.v_rotulo1.set(p.rotulos[0])
            self.v_rotulo2.set(p.rotulos[1])
            self.cores = list(p.cores)
            self.logo = b""                                # o logótipo nunca vem do ficheiro
            self.v_logo_lugar.set(self._logo_lugares[p.logo_lugar])
            self._atualizar_cores()
            if isinstance(p.moeda, moeda.MoedaInventada):
                self.v_inventada.set(True)
                self.v_inv_nome.set(p.moeda.nome)
                self.v_inv_antes.set(p.moeda.antes)
                self.v_inv_casas.set(str(p.moeda.decimais))
            else:
                self.v_inventada.set(False)
                self.v_moeda.set(f"{p.moeda.codigo} ({p.moeda.simbolo})")
            for v in self.v_artigo.values():
                v.set(False)
            self.linhas, self.v_preco, self.v_preco2, self.fotos = [], {}, {}, {}
            for i, ln in enumerate(p.linhas):
                original = precario_catalogo.ARTIGOS.get(ln.artigo)
                if ln.combo:
                    chave = f"m{i}-{'+'.join(ln.combo)}"
                    self.linhas.append({"chave": chave, "artigo": "", "nome": ln.nome, "categoria": "menus", "emoji": "", "combo": tuple(ln.combo)})
                elif ln.artigo in self.artigos:
                    chave = ln.artigo
                    self.v_artigo[ln.artigo].set(True)
                    self.linhas.append({"chave": chave, "artigo": ln.artigo, "nome": ln.nome, "categoria": "",
                                        "emoji": ln.emoji if ln.emoji in self.artigos[ln.artigo].icones[1:] else ""})
                else:
                    nome = ln.nome or (precario_catalogo.nome(original, self.lingua) if original else "?")
                    chave = f"c{i}-{nome}"
                    self.linhas.append({"chave": chave, "artigo": "", "nome": nome, "categoria": ln.categoria or (original.categoria if original else "extras"), "emoji": ln.emoji or (original.emoji if original else "")})
                texto = moeda.numero(ln.preco, p.moeda.decimais, self.lingua) if ln.preco is not None else ""
                var = self.v_preco[chave] = tk.StringVar(value=texto)
                var.trace_add("write", lambda *_: self._agendar())
                if ln.preco2 is not None:
                    var2 = self.v_preco2[chave] = tk.StringVar(value=moeda.numero(ln.preco2, p.moeda.decimais, self.lingua))
                    var2.trace_add("write", lambda *_: self._agendar())
        finally:
            self._a_aplicar = False
        self._precos()
        self.marcar_guardada()


# ------------------------------------------------------------------ etiquetas de levantamento do preçário
class Etiquetas(Janela):
    """«Etiquetas de levantamento»: paga-se num sítio e levanta-se noutro. Uma etiqueta por artigo do preçário (um combo dá uma por artigo), com a zona onde se levanta (a de cada secção),
    as cópias de cada artigo e o preço opcional; guarda-se um PDF com 24 por folha A4 e guias de corte (`core.etiquetas`). A pré-visualização desenha-se no worker da app e chega por
    `App._ev_etiquetas`. Aberta pela janela do preçário, de que lê os artigos a cada desenho."""

    def __init__(self, app, origem: "Precario"):
        super().__init__(app, t("web_etiquetas_titulo"), 960, 700)
        self.origem = origem
        self.token = 0
        self._espera = None
        self._foto = None
        self.v_copias = tk.StringVar(value="10")
        self.v_preco = tk.BooleanVar(value=True)
        self.v_zona: dict[str, tk.StringVar] = {}
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        esq = ctk.CTkScrollableFrame(self, fg_color="transparent", width=360)
        esq.grid(row=0, column=0, sticky="ns", padx=(14, 0), pady=12)
        self.etiqueta(esq, t("web_etiquetas_intro"), wraplength=340).pack(fill="x", pady=(0, 8))
        self.etiqueta(esq, t("web_etiquetas_zona")).pack(fill="x")
        for sec in self.secoes():
            self.etiqueta(esq, precario_catalogo.nome(precario_catalogo.CATEGORIAS[sec], origem.lingua), suave=False).pack(fill="x", pady=(6, 0))
            self.v_zona[sec] = tk.StringVar()
            self.v_zona[sec].trace_add("write", lambda *_: self._agendar())
            app._entrada(esq, self.v_zona[sec], placeholder_text=t("web_etiquetas_zona_ex")).pack(fill="x")
        self.etiqueta(esq, t("web_etiquetas_copias")).pack(fill="x", pady=(10, 0))
        app._entrada(esq, self.v_copias).pack(fill="x")
        self.v_copias.trace_add("write", lambda *_: self._agendar())
        self.caixa(esq, t("web_etiquetas_preco"), self.v_preco, command=lambda: self._agendar(0)).pack(anchor="w", pady=(8, 0))
        self.l_total = self.etiqueta(esq, "", wraplength=340)
        self.l_total.pack(fill="x", pady=(8, 0))
        self.b_pdf = app._botao(esq, t("web_etiquetas_pdf"), self._guardar_pdf, True, icone="gerar", height=40)
        self.b_pdf.pack(fill="x", pady=(8, 0))
        self.l_erro = self.etiqueta(esq, "", wraplength=340)
        self.l_erro.configure(text_color=C["erro"])
        self.l_erro.pack(fill="x", pady=(6, 0))
        self.previa = ctk.CTkLabel(self, text="…", fg_color=C["visor"], corner_radius=12, text_color=C["suave"])
        self.previa.grid(row=0, column=1, sticky="nsew", padx=14, pady=12)
        self._agendar(0)

    def secoes(self) -> list[str]:
        """As secções das etiquetas: as dos artigos do preçário e as dos artigos dos combos, pela ordem do catálogo."""
        usadas = set()
        for ln in self.origem.precario().linhas:
            if ln.combo:
                usadas.update(precario_catalogo.ARTIGOS[a].categoria for a in ln.combo)
            else:
                usadas.add(precario_catalogo.ARTIGOS[ln.artigo].categoria if ln.artigo else (ln.categoria or "extras"))
        return [c for c in precario_catalogo.CATEGORIAS if c in usadas]

    def etiquetas(self) -> "etiquetas.Etiquetas":
        """As etiquetas com o que está nas caixas e no preçário de origem (as cópias que não são um número ficam 0: o `core` recusa-as com a mensagem certa)."""
        try:
            copias = int(self.v_copias.get().strip())
        except ValueError:
            copias = 0
        p = replace(self.origem.precario(), formato="A4", orientacao="vertical")
        return etiquetas.Etiquetas(p, {k: " ".join(v.get().split()) for k, v in self.v_zona.items() if v.get().strip()}, copias, self.v_preco.get())

    def _agendar(self, atraso: int = 350) -> None:
        if self._espera:
            self.after_cancel(self._espera)
        self._espera = self.after(atraso, self._desenhar)

    def _desenhar(self) -> None:
        self._espera = None
        self.token += 1
        token, lingua = self.token, i18n.atual()
        try:
            e = self.etiquetas()
            n = len(etiquetas.senhas(e)) if 1 <= e.copias <= etiquetas.MAX_COPIAS else 0
        except core.ErroRifas as erro:
            self.l_erro.configure(text=str(erro))
            return
        self.l_total.configure(text=t("web_etiquetas_total", n=n, folhas=max(1, -(-n // (etiquetas.COLUNAS * etiquetas.LINHAS)))))
        gc.collect()                                     # ver App._analisar: o lixo do Tk apanha-se no fio principal

        def trabalho() -> None:
            if token != self.token:
                return
            try:
                with i18n.com_lingua(lingua):
                    png = core.png_de_pagina(etiquetas.criar_pdf(e), 110)
                self.app.fila.put(("etiquetas", token, png, None))
            except Exception as erro:                    # noqa: BLE001 - zonas ou cópias inválidas, demasiadas etiquetas, letras que faltam
                self.app.fila.put(("etiquetas", token, None, erro))
        self.app.pool.submit(trabalho)

    def resultado(self, token: int, png: bytes | None, erro: Exception | None) -> None:
        if token != self.token or not self.winfo_exists():
            return
        self.l_erro.configure(text="" if erro is None else (str(erro) if isinstance(erro, core.ErroRifas) else t("erro_inesperado", erro=erro)))
        if png is None:
            return
        import io
        im = Image.open(io.BytesIO(png))
        self.update_idletasks()
        im.thumbnail((max(self.previa.winfo_width() - 20, 200), max(self.previa.winfo_height() - 20, 200)), Image.LANCZOS)
        self._foto = ctk.CTkImage(light_image=im, dark_image=im, size=im.size)
        self.previa.configure(image=self._foto, text="")

    def _guardar_pdf(self, destino: str | None = None) -> Path | None:
        try:
            with i18n.com_lingua(i18n.atual()):
                pdf = etiquetas.criar_pdf(self.etiquetas())
        except core.ErroRifas as e:
            self.l_erro.configure(text=str(e))
            return None
        destino = destino or filedialog.asksaveasfilename(parent=self, title=t("web_etiquetas_titulo"), initialdir=self.app._dir_de(self.app.v_saida), initialfile="etiquetas.pdf",
                                                          defaultextension=".pdf", filetypes=[("PDF", "*.pdf"), (t("dlg_tipo_todos"), "*.*")])
        if not destino:
            return None
        try:
            Path(destino).write_bytes(pdf)
        except OSError as e:
            messagebox.showerror(t("app_nome"), t("erro_inesperado", erro=e))
            return None
        self.l_erro.configure(text="")
        return Path(destino)

    def destroy(self) -> None:
        if self._espera:
            self.after_cancel(self._espera)
            self._espera = None
        self.token += 1
        super().destroy()


# ------------------------------------------------------------------ etiquetas numeradas (B8)
class EtiquetasNumeradas(Janela):
    """«Etiquetas numeradas»: etiquetas do tamanho escolhido (um sugerido ou livre, em mm) com o número ao meio, um título e uma linha de baixo opcionais
    (`core.etiquetas.Numerada`, os mesmos campos do site). «Usar estas etiquetas» põe o template e os algarismos na janela principal (como a galeria):
    daí em diante é o gerador que numera e enche cada folha com o máximo que couber. A pré-visualização desenha-se no worker da app e chega por
    `App._ev_numeradas`. A lógica (desenhar, validar, contar quantas cabem) está em `core.etiquetas`."""

    def __init__(self, app):
        super().__init__(app, t("web_numeradas_titulo"), 900, 600)
        self.token = 0
        self._espera = None
        self._foto = None
        self.rotulos = {(f"{t('web_numeradas_pulseira')} · " if k == etiquetas.FORMATO_PULSEIRA else "") + f"{w:g} × {h:g} mm": k
                        for k, (w, h) in etiquetas.FORMATOS_NUMERADAS.items()}
        self.rotulos[t("web_numeradas_outro")] = etiquetas.FORMATO_LIVRE
        self.estilos = {t(f"web_numeradas_{e}"): e for e in etiquetas.ESTILOS_NUMERADAS}
        self.v = {k: tk.StringVar() for k in ("largura", "altura", "titulo", "texto")}
        self.v["largura"].set("50")
        self.v["altura"].set("30")
        self.formato, self.estilo, self.cor = etiquetas.FORMATO_PADRAO, etiquetas.ESTILOS_NUMERADAS[0], etiquetas.COR_NUMERADA
        self.v_barras = tk.BooleanVar(value=False)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        esq = ctk.CTkScrollableFrame(self, fg_color="transparent", width=340)
        esq.grid(row=0, column=0, sticky="ns", padx=(14, 0), pady=12)
        self.etiqueta(esq, t("web_numeradas_intro"), wraplength=330).pack(fill="x", pady=(0, 8))
        self.etiqueta(esq, t("web_editor_tamanho")).pack(fill="x")
        rotulo_padrao = next(r for r, k in self.rotulos.items() if k == self.formato)
        self.m_formato = self._menu(esq, list(self.rotulos), self._mudar_formato)
        self.m_formato.set(rotulo_padrao)
        self.m_formato.pack(fill="x", pady=(0, 6))
        self.l_pulseira = self.etiqueta(esq, t("web_numeradas_pulseira_dica"), wraplength=330)     # só com a pulseira escolhida
        self.f_livre = ctk.CTkFrame(esq, fg_color="transparent")
        for chave, rotulo in (("largura", t("web_numeradas_largura")), ("altura", t("web_numeradas_altura"))):
            self.etiqueta(self.f_livre, rotulo).pack(fill="x")
            app._entrada(self.f_livre, self.v[chave]).pack(fill="x", pady=(0, 6))
        self.f_resto = ctk.CTkFrame(esq, fg_color="transparent")
        self.f_resto.pack(fill="x")
        self.etiqueta(self.f_resto, t("web_visual")).pack(fill="x")
        self.m_estilo = self._menu(self.f_resto, list(self.estilos), self._mudar_estilo)
        self.m_estilo.set(next(r for r, e in self.estilos.items() if e == self.estilo))
        self.m_estilo.pack(fill="x", pady=(0, 6))
        for chave, rotulo in (("titulo", t("web_galeria_titulo")), ("texto", t("web_numeradas_texto"))):
            self.etiqueta(self.f_resto, rotulo).pack(fill="x")
            app._entrada(self.f_resto, self.v[chave]).pack(fill="x", pady=(0, 6))
        self.b_cor = app._botao(self.f_resto, t("web_editor_cor") + "…", self._escolher_cor, height=32)
        self.b_cor.pack(fill="x", pady=(2, 6))
        self.f_barras = ctk.CTkFrame(self.f_resto, fg_color="transparent")          # so aparece quando o codigo cabe nesta etiqueta
        self.f_barras.pack(fill="x")
        self.cb_barras = self.caixa(self.f_barras, t("web_barras"), self.v_barras, command=lambda: self._agendar(0))
        self.l_barras = self.etiqueta(self.f_barras, t("web_barras_dica"), wraplength=330)
        self.l_por_folha = self.etiqueta(self.f_resto, "", wraplength=330)
        self.l_por_folha.pack(fill="x")
        self.b_usar = app._botao(self.f_resto, t("web_numeradas_usar"), self._usar, True, icone="gerar", height=42)
        self.b_usar.pack(fill="x", pady=(8, 0))
        self.l_erro = self.etiqueta(self.f_resto, "", wraplength=330)
        self.l_erro.configure(text_color=C["erro"])
        self.l_erro.pack(fill="x", pady=(6, 0))
        self.previa = ctk.CTkLabel(self, text="…", fg_color=C["visor"], corner_radius=12, text_color=C["suave"])
        self.previa.grid(row=0, column=1, sticky="nsew", padx=14, pady=12)
        for v in self.v.values():
            v.trace_add("write", lambda *_: self._agendar())
        self._agendar(0)

    def _menu(self, pai, valores, comando) -> ctk.CTkOptionMenu:
        return ctk.CTkOptionMenu(pai, values=valores, corner_radius=8, height=32, fg_color=C["campo"], button_color=C["borda"], button_hover_color=C["acento_suave"],
                                 text_color=C["texto"], dropdown_fg_color=C["cartao"], dropdown_text_color=C["texto"], dropdown_hover_color=C["acento_suave"],
                                 font=ctk.CTkFont(FONTE, 13), command=comando)

    def _mudar_formato(self, rotulo: str) -> None:
        self.formato = self.rotulos[rotulo]
        self.f_livre.pack_forget()
        self.l_pulseira.pack_forget()
        if self.formato == etiquetas.FORMATO_PULSEIRA:
            self.l_pulseira.pack(fill="x", pady=(0, 6), before=self.f_resto)
        if self.formato == etiquetas.FORMATO_LIVRE:                # as medidas só aparecem com «Outro tamanho»
            self.f_livre.pack(fill="x", before=self.f_resto)
        self._agendar(0)

    def _mudar_estilo(self, rotulo: str) -> None:
        self.estilo = self.estilos[rotulo]
        self._agendar(0)

    def _escolher_cor(self) -> None:
        r = colorchooser.askcolor(color=self.cor, title=t("web_editor_cor"), parent=self)
        if r and r[1]:
            self.cor = r[1].lower()
            self._agendar(0)

    def numerada(self) -> "etiquetas.Numerada":
        """A etiqueta com o que está nas caixas (as medidas que não são número ficam 0: o `core` recusa-as com a mensagem certa)."""
        return etiquetas.numerada_de_campos(self.formato, self.v["largura"].get(), self.v["altura"].get(), self.estilo,
                                            self.v["titulo"].get(), self.v["texto"].get(), self.cor, bool(self.v_barras.get()))

    def _agendar(self, atraso: int = 350) -> None:
        if self._espera:
            self.after_cancel(self._espera)
        self._espera = self.after(atraso, self._desenhar)

    def _desenhar(self) -> None:
        self._espera = None
        self.token += 1
        token, e, lingua = self.token, self.numerada(), i18n.atual()
        gc.collect()                                     # ver App._analisar: o lixo do Tk apanha-se no fio principal

        def trabalho() -> None:
            if token != self.token:
                return
            try:
                with i18n.com_lingua(lingua):
                    cabem = etiquetas.cabem_barras(e)
                    d = etiquetas.desenho_numerada(e if cabem else replace(e, barras=False))
                    png = core.png_de_pagina(etiquetas.criar_template_numerada(d, amostra=True), 150)
                self.app.fila.put(("numeradas", token, (png, etiquetas.por_folha(d.largura, d.altura), cabem), None))
            except Exception as erro:                    # noqa: BLE001 - tamanho fora dos limites, texto que não cabe, letras que faltam
                self.app.fila.put(("numeradas", token, None, erro))
        self.app.pool.submit(trabalho)

    def resultado(self, token: int, png_n: tuple | None, erro: Exception | None) -> None:
        if token != self.token or not self.winfo_exists():
            return
        self.l_erro.configure(text="" if erro is None else (str(erro) if isinstance(erro, core.ErroRifas) else t("erro_inesperado", erro=erro)))
        if png_n is None:
            self.l_por_folha.configure(text="")
            return
        png, n, cabem = png_n
        self.l_por_folha.configure(text=t("web_numeradas_por_folha", n=n) if n else "")
        if cabem:
            self.cb_barras.pack(anchor="w", pady=(2, 2))
            self.l_barras.pack(fill="x", pady=(0, 6))
        else:
            self.cb_barras.pack_forget()
            self.l_barras.pack_forget()
        import io
        im = Image.open(io.BytesIO(png))
        self.update_idletasks()
        im.thumbnail((max(self.previa.winfo_width() - 20, 200), max(self.previa.winfo_height() - 20, 200)), Image.LANCZOS)
        self._foto = ctk.CTkImage(light_image=im, dark_image=im, size=im.size)
        self.previa.configure(image=self._foto, text="")

    def _usar(self) -> None:
        try:
            with i18n.com_lingua(i18n.atual()):
                e = self.numerada()
                if e.barras and not etiquetas.cabem_barras(e):          # a caixa ficou marcada de um tamanho onde cabia
                    e = replace(e, barras=False)
                modelo = etiquetas.criar_template_numerada(etiquetas.desenho_numerada(e))
                digitos = etiquetas.criar_algarismos_numerada()
        except core.ErroRifas as erro:
            self.l_erro.configure(text=str(erro))
            return
        self.app.v_barras.set(e.barras)
        self.app.usar_galeria(f"etiquetas-{e.formato}", modelo, digitos)
        self.destroy()

    def destroy(self) -> None:
        if self._espera:
            self.after_cancel(self._espera)
            self._espera = None
        self.token += 1
        super().destroy()


# ------------------------------------------------------------------ vales de fichas numerados (fase 7 do preçário)
class Vales(Janela):
    """«Vales numerados»: com uma moeda inventada no preçário, desenha o vale (o mesmo desenho do preçário, o valor em grande) e «Criar vales numerados»
    põe o template e os algarismos na janela principal (como a galeria): o resto (séries, QR de verificação, folhas) é o gerador de rifas.
    A pré-visualização desenha-se no worker da app e chega por `App._ev_vales`. Aberta pela janela do preçário, que lhe passa o desenho, o nome e a organização."""

    def __init__(self, app, moeda_plural: str, desenho: str, organizacao: str = ""):
        super().__init__(app, t("web_vales_titulo"), 860, 520)
        self.token = 0
        self._espera = None
        self._foto = None
        self.desenho, self.moeda_plural, self.organizacao = desenho, moeda_plural.strip(), organizacao
        self.v = {k: tk.StringVar() for k in ("titulo", "singular", "quantidade", "organizacao", "nota")}
        self.v["titulo"].set(t("web_vales_cabecalho_padrao"))
        self.v["quantidade"].set("1")
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        esq = ctk.CTkFrame(self, fg_color="transparent", width=340)
        esq.grid(row=0, column=0, sticky="ns", padx=(14, 0), pady=12)
        self.etiqueta(esq, t("web_vales_intro"), wraplength=330).pack(fill="x", pady=(0, 8))
        for chave, rotulo in (("titulo", t("web_vales_cabecalho")), ("singular", t("web_vales_singular")), ("quantidade", t("web_vales_quantidade")),
                              ("organizacao", t("web_galeria_organizacao")), ("nota", t("web_vales_nota"))):
            self.etiqueta(esq, rotulo, wraplength=330).pack(fill="x")
            app._entrada(esq, self.v[chave]).pack(fill="x", pady=(0, 6))
        self.b_usar = app._botao(esq, t("web_vales_criar"), self._usar, True, icone="gerar", height=42)
        self.b_usar.pack(fill="x", pady=(6, 0))
        self.l_erro = self.etiqueta(esq, "", wraplength=330)
        self.l_erro.configure(text_color=C["erro"])
        self.l_erro.pack(fill="x", pady=(6, 0))
        self.previa = ctk.CTkLabel(self, text="…", fg_color=C["visor"], corner_radius=12, text_color=C["suave"])
        self.previa.grid(row=0, column=1, sticky="nsew", padx=14, pady=12)
        for v in self.v.values():
            v.trace_add("write", lambda *_: self._agendar())
        self._agendar(0)

    @staticmethod
    def singular_de(plural: str) -> str:
        p = plural.strip()
        return p[:-1] if len(p) > 2 and p.lower().endswith("s") else p

    def vale(self) -> vales.Vale:
        """O vale com o que está nas caixas (a quantidade que não é um número fica 0: o `core` recusa-a com a mensagem certa)."""
        try:
            q = int(self.v["quantidade"].get().strip())
        except ValueError:
            q = 0
        return vales.Vale(self.desenho, self.v["titulo"].get(), self.v["organizacao"].get() or self.organizacao,
                          self.v["singular"].get() or self.singular_de(self.moeda_plural), self.moeda_plural, q, self.v["nota"].get())

    def _agendar(self, atraso: int = 350) -> None:
        if self._espera:
            self.after_cancel(self._espera)
        self._espera = self.after(atraso, self._desenhar)

    def _desenhar(self) -> None:
        self._espera = None
        self.token += 1
        token, v, lingua = self.token, self.vale(), i18n.atual()
        gc.collect()                                     # ver App._analisar: o lixo do Tk apanha-se no fio principal

        def trabalho() -> None:
            if token != self.token:
                return
            try:
                with i18n.com_lingua(lingua):
                    png = core.png_de_pagina(vales.criar_template(v), 110)
                self.app.fila.put(("vales", token, png, None))
            except Exception as e:                       # noqa: BLE001 - quantidade fora dos limites, letras que faltam, etc.
                self.app.fila.put(("vales", token, None, e))
        self.app.pool.submit(trabalho)

    def resultado(self, token: int, png: bytes | None, erro: Exception | None) -> None:
        if token != self.token or not self.winfo_exists():
            return
        self.l_erro.configure(text="" if erro is None else (str(erro) if isinstance(erro, core.ErroRifas) else t("erro_inesperado", erro=erro)))
        if png is None:
            return
        import io
        im = Image.open(io.BytesIO(png))
        self.update_idletasks()
        im.thumbnail((max(self.previa.winfo_width() - 20, 200), max(self.previa.winfo_height() - 20, 200)), Image.LANCZOS)
        self._foto = ctk.CTkImage(light_image=im, dark_image=im, size=im.size)
        self.previa.configure(image=self._foto, text="")

    def _usar(self) -> None:
        try:
            with i18n.com_lingua(i18n.atual()):
                v = self.vale()
                modelo = vales.criar_template(v)
                digitos = vales.criar_algarismos()
        except core.ErroRifas as e:
            self.l_erro.configure(text=str(e))
            return
        self.app.usar_galeria(f"vales-{v.desenho}", modelo, digitos)
        self.destroy()

    def destroy(self) -> None:
        if self._espera:
            self.after_cancel(self._espera)
            self._espera = None
        self.token += 1
        super().destroy()


# ------------------------------------------------------------------ calendário de atividades (B7)
class Calendario(Janela):
    """«Calendário de atividades»: a mesma lógica do site (`core.calendario_atividades`) numa janela: os dias (dia da semana, opcional a data, e se
    conta ou é feriado/interrupção), as atividades (nome, hora exata ou período do dia — manhã/tarde —, local, os dias em que acontecem e o destaque),
    o aspeto (os desenhos do preçário), a disposição (lista ou grelha), o formato e a orientação, com o aviso das atividades que se cruzam no mesmo
    local. A pré-visualização desenha-se no worker da app (o PDFium só corre lá) e chega por `App._ev_calendario`; «Guardar PDF» grava o calendário
    inteiro. Começa pelo exemplo do `core` (o mesmo do site)."""

    EDICAO = True

    def __init__(self, app):
        super().__init__(app, t("web_calendario_titulo"), 1120, 760)
        self.lingua = i18n.atual()
        self.token = 0
        self._espera = None
        self._foto = None
        self._a_montar = False
        self._semanas = [calendario_atividades.nome_da_semana(i, self.lingua) for i in range(7)]
        self._desenhos = {d.nome: d.id for d in precario.DESENHOS}
        self._disposicoes = {t("web_calendario_lista"): "lista", t("web_calendario_grelha"): "grelha"}
        self._orientacoes = {t("web_precario_horizontal"): "horizontal", t("web_precario_vertical"): "vertical"}
        self._periodos = {t("web_calendario_hora_exata"): "", t("web_calendario_manha"): "manha", t("web_calendario_tarde"): "tarde"}
        self.dias: list[dict] = []                     # {semana, data}: StringVar, {conta}: BooleanVar
        self.atividades: list[dict] = []               # {nome, inicio, fim, local}: StringVar, {destaque}: BooleanVar, {periodo}: StringVar, {dias}: [BooleanVar]
        self.v_titulo, self.v_subtitulo, self.v_rodape = (tk.StringVar() for _ in range(3))
        self.v_desenho, self.v_disposicao = tk.StringVar(), tk.StringVar(value=t("web_calendario_lista"))
        self.v_formato, self.v_orientacao = tk.StringVar(value="A4"), tk.StringVar(value=t("web_precario_horizontal"))
        self.v_fim, self.v_local, self.v_domingo = tk.BooleanVar(value=True), tk.BooleanVar(value=True), tk.BooleanVar()
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        esq = ctk.CTkScrollableFrame(self, fg_color="transparent", width=500)
        esq.grid(row=0, column=0, sticky="ns", padx=(14, 0), pady=12)
        self.etiqueta(esq, t("web_calendario_intro"), wraplength=480).pack(fill="x", pady=(0, 6))
        for var, rotulo in ((self.v_titulo, "web_precario_campo_titulo"), (self.v_subtitulo, "web_precario_campo_subtitulo"), (self.v_rodape, "web_precario_campo_rodape")):
            self.etiqueta(esq, t(rotulo)).pack(fill="x")
            app._entrada(esq, var).pack(fill="x", pady=(0, 6))
        self.etiqueta(esq, t("web_calendario_dias"), suave=False).pack(fill="x", pady=(6, 0))
        self.f_dias = ctk.CTkFrame(esq, fg_color="transparent")
        self.f_dias.pack(fill="x")
        self.b_mais_dia = app._botao(esq, t("web_calendario_mais_dia"), self._mais_dia, height=32)
        self.b_mais_dia.pack(anchor="w", pady=(2, 8))
        self.etiqueta(esq, t("web_calendario_atividades"), suave=False).pack(fill="x", pady=(6, 0))
        self.f_atividades = ctk.CTkFrame(esq, fg_color="transparent")
        self.f_atividades.pack(fill="x")
        app._botao(esq, t("web_calendario_mais_atividade"), self._mais_atividade, height=32).pack(anchor="w", pady=(2, 8))
        self.etiqueta(esq, t("web_precario_aspeto")).pack(fill="x", pady=(6, 0))
        self._menu(esq, list(self._desenhos), self.v_desenho).pack(fill="x", pady=(0, 6))
        self.etiqueta(esq, t("web_calendario_disposicao")).pack(fill="x")
        self._menu(esq, list(self._disposicoes), self.v_disposicao).pack(fill="x", pady=(0, 6))
        self.etiqueta(esq, t("web_precario_formato")).pack(fill="x")
        linha = ctk.CTkFrame(esq, fg_color="transparent")
        linha.pack(fill="x", pady=(0, 6))
        self._menu(linha, list(calendario_atividades.FORMATOS), self.v_formato, 90).pack(side="left")
        self._menu(linha, list(self._orientacoes), self.v_orientacao).pack(side="left", padx=(8, 0), fill="x", expand=True)
        for var, rotulo in ((self.v_fim, "web_calendario_mostrar_fim"), (self.v_local, "web_calendario_mostrar_local"), (self.v_domingo, "web_calendario_domingo")):
            self.caixa(esq, t(rotulo), var, command=self._agendar).pack(anchor="w", pady=2)
        self.b_pdf = app._botao(esq, t("win_precario_pdf"), self._guardar_pdf, True, icone="gerar", height=40)
        self.b_pdf.pack(fill="x", pady=(10, 0))
        self.l_aviso = self.etiqueta(esq, "", wraplength=480)
        self.l_aviso.pack(fill="x", pady=(6, 0))
        self.l_erro = self.etiqueta(esq, "", wraplength=480)
        self.l_erro.configure(text_color=C["erro"])
        self.l_erro.pack(fill="x", pady=(4, 0))
        self.previa = ctk.CTkLabel(self, text="…", fg_color=C["visor"], corner_radius=12, text_color=C["suave"])
        self.previa.grid(row=0, column=1, sticky="nsew", padx=14, pady=12)
        for v in (self.v_titulo, self.v_subtitulo, self.v_rodape, self.v_desenho, self.v_disposicao, self.v_formato, self.v_orientacao):
            v.trace_add("write", lambda *_: self._agendar())
        self.aplicar(calendario_atividades.exemplo(self.lingua))
        self.marcar_guardada()

    def estado(self) -> dict:
        return self.dicionario()

    def _menu(self, pai, valores, variavel, largura=None) -> ctk.CTkOptionMenu:
        kw = {"width": largura} if largura else {}
        return ctk.CTkOptionMenu(pai, values=valores, variable=variavel, corner_radius=8, height=32, fg_color=C["campo"], button_color=C["borda"],
                                 button_hover_color=C["acento_suave"], text_color=C["texto"], dropdown_fg_color=C["cartao"], dropdown_text_color=C["texto"],
                                 dropdown_hover_color=C["acento_suave"], font=ctk.CTkFont(FONTE, 13), **kw)

    # -- o calendário <-> as caixas
    def aplicar(self, c: "calendario_atividades.Calendario") -> None:
        """Põe um calendário nas caixas (o exemplo ao abrir)."""
        self._a_montar = True
        self.v_titulo.set(c.titulo)
        self.v_subtitulo.set(c.subtitulo)
        self.v_rodape.set(c.rodape)
        self.v_desenho.set(precario.POR_ID[c.desenho].nome if c.desenho in precario.POR_ID else precario.DESENHOS[0].nome)
        self.v_disposicao.set(next(k for k, v in self._disposicoes.items() if v == c.disposicao))
        self.v_formato.set(c.formato)
        self.v_orientacao.set(next(k for k, v in self._orientacoes.items() if v == c.orientacao))
        self.v_fim.set(c.mostrar_fim)
        self.v_local.set(c.mostrar_local)
        self.v_domingo.set(c.domingo_primeiro)
        self.dias = [self._novo_dia(d.semana, d.data, d.conta) for d in c.dias]
        self.atividades = [self._nova_atividade(a.nome, a.inicio, a.fim, a.local, a.dias, a.destaque, a.periodo) for a in c.atividades]
        self._a_montar = False
        self._montar()

    def dicionario(self) -> dict:
        """O que está nas caixas no formato de `calendario_atividades.de_dict` (o mesmo JSON do site)."""
        return {"titulo": self.v_titulo.get(), "subtitulo": self.v_subtitulo.get(), "rodape": self.v_rodape.get(),
                "desenho": self._desenhos.get(self.v_desenho.get(), "quermesse"), "disposicao": self._disposicoes.get(self.v_disposicao.get(), "lista"),
                "formato": self.v_formato.get(), "orientacao": self._orientacoes.get(self.v_orientacao.get(), "vertical"),
                "mostrar_fim": self.v_fim.get(), "mostrar_local": self.v_local.get(), "domingo_primeiro": self.v_domingo.get(),
                "dias": [{"semana": self._semanas.index(d["semana"].get()) if d["semana"].get() in self._semanas else 0, "data": d["data"].get(),
                          "conta": d["conta"].get()} for d in self.dias],
                "atividades": [{"nome": a["nome"].get(), "inicio": a["inicio"].get(), "fim": a["fim"].get(), "local": a["local"].get(),
                                "destaque": a["destaque"].get(), "periodo": self._periodos.get(a["periodo"].get(), ""),
                                "dias": [i for i, v in enumerate(a["dias"]) if v.get()]} for a in self.atividades]}

    def calendario(self) -> "calendario_atividades.Calendario":
        return calendario_atividades.de_dict(self.dicionario(), self.lingua)

    def _var(self, cls, valor):
        v = cls(value=valor)
        v.trace_add("write", lambda *_: self._agendar())
        return v

    def _novo_dia(self, semana: int = 0, data: str = "", conta: bool = True) -> dict:
        return {"semana": self._var(tk.StringVar, self._semanas[semana % 7]), "data": self._var(tk.StringVar, data),
                "conta": self._var(tk.BooleanVar, conta)}

    def _nova_atividade(self, nome="", inicio="", fim="", local="", dias=None, destaque=False, periodo="") -> dict:
        if dias is None:                                                   # uma atividade nova: o primeiro dia que conta (#544)
            dias = calendario_atividades.primeiro_dia_que_conta([d["conta"].get() for d in self.dias])
        rotulo_periodo = next((k for k, v in self._periodos.items() if v == periodo), t("web_calendario_hora_exata"))
        return {"nome": self._var(tk.StringVar, nome), "inicio": self._var(tk.StringVar, inicio), "fim": self._var(tk.StringVar, fim),
                "local": self._var(tk.StringVar, local), "destaque": self._var(tk.BooleanVar, destaque),
                "periodo": self._var(tk.StringVar, rotulo_periodo),
                "dias": [self._var(tk.BooleanVar, i in dias) for i in range(len(self.dias))]}

    # -- linhas
    def _dia_novo(self) -> int | None:
        """O dia da semana de «Acrescentar dia»: o primeiro por usar a seguir ao último da lista; None se já não cabe nenhum (a semana tipo está cheia,
        como em `atividades.ts::semanaCheia`, ou há `MAX_DIAS`). Com datas o que conta é a data, que se escreve à mão."""
        if len(self.dias) >= calendario_atividades.MAX_DIAS:
            return None
        semanas = [self._semanas.index(d["semana"].get()) for d in self.dias]
        com_datas = any(d["data"].get().strip() for d in self.dias)
        seguintes = [(semanas[-1] + k) % 7 for k in range(1, 8)]
        return seguintes[0] if com_datas else next((s for s in seguintes if s not in semanas), None)

    def _mais_dia(self) -> None:
        semana = self._dia_novo()
        if semana is None:
            return
        self.dias.append(self._novo_dia(semana))
        for a in self.atividades:
            a["dias"].append(self._var(tk.BooleanVar, False))
        self._montar()

    def _tirar_dia(self, i: int) -> None:
        if len(self.dias) <= 1:
            return
        del self.dias[i]
        for a in self.atividades:                      # os índices dos dias seguintes descem um (como no site: `removerDia`)
            del a["dias"][i]
        self._montar()

    def _mudar_conta(self, i: int) -> None:
        if not self.dias[i]["conta"].get():             # dia marcado «não conta»: tira-o das atividades (como no site: `marcarNaoConta`)
            for a in self.atividades:
                a["dias"][i].set(False)
        self._montar()

    def _mudar_periodo(self, i: int, rotulo: str) -> None:
        a = self.atividades[i]
        a["periodo"].set(rotulo)
        if self._periodos.get(rotulo, ""):              # «Manhã»/«Tarde»: limpa a hora exata (como no site)
            a["inicio"].set("")
            a["fim"].set("")
        self._montar()

    def _mais_atividade(self) -> None:
        if len(self.atividades) >= calendario_atividades.MAX_ATIVIDADES:
            return
        self.atividades.append(self._nova_atividade())
        self._montar()

    def _tirar_atividade(self, i: int) -> None:
        del self.atividades[i]
        self._montar()

    def _montar(self) -> None:
        if self._a_montar:
            return
        for f in (self.f_dias, self.f_atividades):
            for w in f.winfo_children():
                w.destroy()
        for i, d in enumerate(self.dias):
            ln = ctk.CTkFrame(self.f_dias, fg_color="transparent")
            ln.pack(fill="x", pady=1)
            ctk.CTkLabel(ln, text=f"{i + 1}.", width=24, text_color=C["suave"]).pack(side="left")
            self._menu(ln, self._semanas, d["semana"], 150).pack(side="left")
            self.app._entrada(ln, d["data"], width=130, placeholder_text="2026-07-12").pack(side="left", padx=(6, 0))
            self.app._botao(ln, "×", lambda i=i: self._tirar_dia(i), width=32, height=32).pack(side="left", padx=(6, 0))
            # na sua linha: ao lado dos outros campos o rótulo saía cortado (#544)
            self.caixa(self.f_dias, t("web_calendario_nao_conta"), d["conta"], onvalue=False, offvalue=True,
                      command=lambda i=i: self._mudar_conta(i)).pack(anchor="w", padx=(30, 0), pady=(2, 4))
        for i, a in enumerate(self.atividades):
            caixa = ctk.CTkFrame(self.f_atividades, fg_color=C["cartao"], corner_radius=8)
            caixa.pack(fill="x", pady=3)
            ln = ctk.CTkFrame(caixa, fg_color="transparent")
            ln.pack(fill="x", padx=6, pady=(6, 2))
            self.app._entrada(ln, a["nome"], placeholder_text=t("web_calendario_atividade")).pack(side="left", fill="x", expand=True)
            self.app._botao(ln, "×", lambda i=i: self._tirar_atividade(i), width=32, height=32).pack(side="left", padx=(6, 0))
            ln = ctk.CTkFrame(caixa, fg_color="transparent")
            ln.pack(fill="x", padx=6, pady=2)
            seg = ctk.CTkSegmentedButton(ln, values=list(self._periodos), corner_radius=8, height=28,
                                         selected_color=C["acento_suave"], selected_hover_color=C["acento_suave"],
                                         unselected_color=C["campo"], unselected_hover_color=C["borda"], text_color=C["texto"],
                                         fg_color=C["campo"], command=lambda v, i=i: self._mudar_periodo(i, v))
            seg.set(a["periodo"].get())
            seg.pack(side="left")
            if not self._periodos.get(a["periodo"].get(), ""):
                self.app._entrada(ln, a["inicio"], width=70, placeholder_text=t("web_calendario_inicio")).pack(side="left", padx=(6, 0))
                self.app._entrada(ln, a["fim"], width=70, placeholder_text=t("web_calendario_fim")).pack(side="left", padx=(6, 0))
            self.app._entrada(ln, a["local"], placeholder_text=t("web_calendario_local")).pack(side="left", padx=(6, 0), fill="x", expand=True)
            ln = ctk.CTkFrame(caixa, fg_color="transparent")
            ln.pack(fill="x", padx=6, pady=(2, 6))
            for j, v in enumerate(a["dias"]):
                caixa_dia = self.caixa(ln, str(j + 1), v, width=20)
                if not self.dias[j]["conta"].get():     # dia «não conta»: não se pode atribuir atividades (como no site)
                    caixa_dia.configure(state="disabled")
                caixa_dia.pack(side="left", padx=(0, 6))
            self.caixa(ln, t("web_calendario_destaque"), a["destaque"]).pack(side="right")
        self._agendar(0)

    # -- pré-visualização
    def _agendar(self, atraso: int = 350) -> None:
        if self._a_montar:
            return
        self.b_mais_dia.configure(state="disabled" if self._dia_novo() is None else "normal")
        if self._espera:
            self.after_cancel(self._espera)
        self._espera = self.after(atraso, self._desenhar)

    def _desenhar(self) -> None:
        self._espera = None
        self.token += 1
        token, lingua = self.token, self.lingua
        try:
            c = self.calendario()
            avisos = calendario_atividades.sobreposicoes(c)
        except core.ErroRifas as e:
            self.resultado(token, None, e)
            return
        self.l_aviso.configure(text="\n".join(t("web_calendario_sobreposicao", a=a, b=b, dia=calendario_atividades.nome_do_dia(c.dias[i], lingua)) for i, a, b in avisos))
        gc.collect()                                     # ver App._analisar: o lixo do Tk apanha-se no fio principal

        def trabalho() -> None:
            if token != self.token:
                return
            try:
                with i18n.com_lingua(lingua):
                    png = core.png_de_pagina(calendario_atividades.criar_pdf(c), 110)
                self.app.fila.put(("calendario", token, png, None))
            except Exception as e:                       # noqa: BLE001 - horas inválidas, letras que faltam, calendário que não cabe, etc.
                self.app.fila.put(("calendario", token, None, e))
        self.app.pool.submit(trabalho)

    def resultado(self, token: int, png: bytes | None, erro: Exception | None) -> None:
        if token != self.token or not self.winfo_exists():
            return
        self.l_erro.configure(text="" if erro is None else (str(erro) if isinstance(erro, core.ErroRifas) else t("erro_inesperado", erro=erro)))
        if png is None:
            return
        import io
        im = Image.open(io.BytesIO(png))
        self.update_idletasks()
        im.thumbnail((max(self.previa.winfo_width() - 20, 200), max(self.previa.winfo_height() - 20, 200)), Image.LANCZOS)
        self._foto = ctk.CTkImage(light_image=im, dark_image=im, size=im.size)
        self.previa.configure(image=self._foto, text="")

    def _guardar_pdf(self, destino: str | None = None) -> Path | None:
        try:
            with i18n.com_lingua(self.lingua):
                pdf = calendario_atividades.criar_pdf(self.calendario())
        except core.ErroRifas as e:
            self.l_erro.configure(text=str(e))
            return None
        destino = destino or filedialog.asksaveasfilename(parent=self, title=t("web_calendario_titulo"), initialdir=self.app._dir_de(self.app.v_saida),
                                                          initialfile="calendario.pdf", defaultextension=".pdf",
                                                          filetypes=[("PDF", "*.pdf"), (t("dlg_tipo_todos"), "*.*")])
        if not destino:
            return None
        try:
            Path(destino).write_bytes(pdf)
        except OSError as e:
            messagebox.showerror(t("app_nome"), t("erro_inesperado", erro=e))
            return None
        self.l_erro.configure(text="")
        return Path(destino)

    def destroy(self) -> None:
        if self._espera:
            self.after_cancel(self._espera)
            self._espera = None
        self.token += 1
        super().destroy()


# ------------------------------------------------------------------ cartela de 100 números (issue #371)
class Cartela(Janela):
    """A cartela de 100 números na app Windows: a mesma folha do site (`core.cartela`), com pré-visualização viva (desenhada no pool da app e entregue
    por `App._ev_cartela`), «Guardar PDF» e a passagem ao sorteio já com o intervalo certo. Nada se guarda além do PDF que a pessoa escolher."""

    def __init__(self, app):
        super().__init__(app, t("web_cartela_titulo"), 980, 760)
        self.lingua = i18n.atual()
        self.token = 0
        self._espera = None
        self._foto = None
        self.campos = {k: tk.StringVar() for k in ("titulo", "premio", "preco", "data")}
        self.v_inicio = tk.IntVar(value=0)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        esq = ctk.CTkScrollableFrame(self, fg_color="transparent", width=360)
        esq.grid(row=0, column=0, sticky="ns", padx=(14, 0), pady=12)
        self.etiqueta(esq, t("web_cartela_intro"), wraplength=340).pack(fill="x", pady=(0, 6))
        self.etiqueta(esq, t("c3_titulo")).pack(fill="x")
        for inicio, rotulo in ((0, "00–99"), (1, "1–100")):
            ctk.CTkRadioButton(esq, text=rotulo, variable=self.v_inicio, value=inicio, text_color=C["texto"], fg_color=C["acento"],
                               hover_color=C["acento_h"], border_color=C["borda"], font=ctk.CTkFont(FONTE, 13)).pack(anchor="w", pady=2)
        for k, rotulo in (("titulo", "web_precario_campo_titulo"), ("premio", "web_cartao_premio"), ("preco", "web_cartela_preco"),
                          ("data", "web_galeria_data")):
            self.etiqueta(esq, t(rotulo)).pack(fill="x", pady=(6, 0))
            app._entrada(esq, self.campos[k]).pack(fill="x")
        self.etiqueta(esq, t("web_cartela_dica"), wraplength=340).pack(fill="x", pady=(6, 0))
        self.b_pdf = app._botao(esq, t("win_precario_pdf"), self._guardar_pdf, True, icone="gerar", height=40)
        self.b_pdf.pack(fill="x", pady=(10, 4))
        self.b_sorteio = app._botao(esq, "", self._sorteio, height=34)
        self.b_sorteio.pack(fill="x", pady=2)
        self.l_erro = self.etiqueta(esq, "", wraplength=340)
        self.l_erro.configure(text_color=C["erro"])
        self.l_erro.pack(fill="x", pady=(6, 0))
        self.previa = ctk.CTkLabel(self, text="…", fg_color=C["visor"], corner_radius=12, text_color=C["suave"])
        self.previa.grid(row=0, column=1, sticky="nsew", padx=14, pady=12)
        for v in (*self.campos.values(), self.v_inicio):
            v.trace_add("write", lambda *_: self._mudou())
        self._mudou(0)

    def cartela(self) -> "cartela.Cartela":
        """O `core.cartela.Cartela` do que está na janela (o mesmo dicionário do site)."""
        return cartela.de_dict({**{k: v.get() for k, v in self.campos.items()}, "inicio": self.v_inicio.get()})

    def _mudou(self, atraso: int = 350) -> None:
        de, ate = cartela.intervalo(self.cartela())
        self.b_sorteio.configure(text=t("web_cartela_sortear", de=de, ate=ate))
        if self._espera:
            self.after_cancel(self._espera)
        self._espera = self.after(atraso, self._desenhar)

    def _desenhar(self) -> None:
        self._espera = None
        self.token += 1
        token, lingua, c = self.token, self.lingua, self.cartela()
        gc.collect()                                     # ver App._analisar: o lixo do Tk apanha-se no fio principal

        def trabalho() -> None:
            if token != self.token:
                return
            try:
                self.app.fila.put(("cartela", token, core.png_de_pagina(cartela.criar_pdf(c, lingua), 110), None))
            except Exception as e:                       # noqa: BLE001 - texto comprido demais, letras que faltam, preço que não se percebe
                self.app.fila.put(("cartela", token, None, e))
        self.app.pool.submit(trabalho)

    def resultado(self, token: int, png: bytes | None, erro: Exception | None) -> None:
        if token != self.token or not self.winfo_exists():
            return
        self.l_erro.configure(text="" if erro is None else (str(erro) if isinstance(erro, core.ErroRifas) else t("erro_inesperado", erro=erro)))
        if png is None:
            return
        import io
        im = Image.open(io.BytesIO(png))
        self.update_idletasks()
        im.thumbnail((max(self.previa.winfo_width() - 20, 200), max(self.previa.winfo_height() - 20, 200)), Image.LANCZOS)
        self._foto = ctk.CTkImage(light_image=im, dark_image=im, size=im.size)
        self.previa.configure(image=self._foto, text="")

    def _guardar_pdf(self, destino: str | None = None) -> Path | None:
        try:
            pdf = cartela.criar_pdf(self.cartela(), self.lingua)
        except core.ErroRifas as e:
            self.l_erro.configure(text=str(e))
            return None
        destino = destino or filedialog.asksaveasfilename(parent=self, title=t("web_cartela_titulo"), initialdir=self.app._dir_de(self.app.v_saida),
                                                          initialfile="cartela.pdf", defaultextension=".pdf",
                                                          filetypes=[("PDF", "*.pdf"), (t("dlg_tipo_todos"), "*.*")])
        if not destino:
            return None
        try:
            Path(destino).write_bytes(pdf)
        except OSError as e:
            messagebox.showerror(t("app_nome"), t("erro_inesperado", erro=e))
            return None
        self.l_erro.configure(text="")
        return Path(destino)

    def _sorteio(self) -> None:
        """Abre a janela do sorteio (ou traz para a frente a que já está aberta) com o primeiro e o último número da cartela."""
        de, ate = cartela.intervalo(self.cartela())
        self.app._abrir_extra("sorteio", Sorteio)
        j = self.app.w_extras["sorteio"]
        j.v_de.set(str(de))
        j.v_ate.set(str(ate))
        j.v_passo.set("1")
        j.v_saltar.set("")                               # os números a saltar são os da rifa que está na janela principal

    def destroy(self) -> None:
        if self._espera:
            self.after_cancel(self._espera)
            self._espera = None
        self.token += 1
        super().destroy()


# ------------------------------------------------------------------ crachás, certificados e marcadores (issue #514)
class Crachas(Janela):
    """A mesma página do site (`core.crachas`): cola-se a lista, escolhe-se o desenho e guarda-se um só PDF. A lista não se guarda em lado nenhum
    (só o PDF que a pessoa escolher), por isso a janela pergunta antes de se fechar com o que ainda não foi guardado."""

    EDICAO = True
    CAMPOS = (("evento", "web_crachas_evento"), ("texto", "web_crachas_linha"), ("frase", "web_crachas_frase"), ("data", "web_calendario_data"))

    def __init__(self, app):
        super().__init__(app, t("web_crachas_titulo"), 980, 760)
        self.lingua = i18n.atual()
        self.token = 0
        self._espera = None
        self._foto = None
        self.v_tipo = tk.StringVar(value="cracha")
        self.campos = {k: tk.StringVar() for k, _ in self.CAMPOS}
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        esq = ctk.CTkScrollableFrame(self, fg_color="transparent", width=360)
        esq.grid(row=0, column=0, sticky="ns", padx=(14, 0), pady=12)
        self.etiqueta(esq, t("web_crachas_intro"), wraplength=340).pack(fill="x", pady=(0, 6))
        for tipo in crachas.TIPOS:
            ctk.CTkRadioButton(esq, text=t(f"web_crachas_{tipo}"), variable=self.v_tipo, value=tipo, text_color=C["texto"], fg_color=C["acento"],
                               hover_color=C["acento_h"], border_color=C["borda"], font=ctk.CTkFont(FONTE, 13)).pack(anchor="w", pady=2)
        self.etiqueta(esq, t("web_crachas_nomes")).pack(fill="x", pady=(6, 0))
        self.nomes = ctk.CTkTextbox(esq, height=180, corner_radius=8, fg_color=C["campo"], text_color=C["texto"], border_width=1,
                                    border_color=C["borda"])
        self.nomes.pack(fill="x")
        for k, rotulo in self.CAMPOS:
            self.etiqueta(esq, t(rotulo)).pack(fill="x", pady=(6, 0))
            app._entrada(esq, self.campos[k]).pack(fill="x")
        self.b_pdf = app._botao(esq, t("win_precario_pdf"), self._guardar_pdf, True, icone="gerar", height=40)
        self.b_pdf.pack(fill="x", pady=(10, 4))
        self.l_erro = self.etiqueta(esq, "", wraplength=340)
        self.l_erro.configure(text_color=C["erro"])
        self.l_erro.pack(fill="x", pady=(6, 0))
        self.previa = ctk.CTkLabel(self, text="…", fg_color=C["visor"], corner_radius=12, text_color=C["suave"])
        self.previa.grid(row=0, column=1, sticky="nsew", padx=14, pady=12)
        for v in (*self.campos.values(), self.v_tipo):
            v.trace_add("write", lambda *_: self._mudou())
        self.nomes.bind("<<Modified>>", self._lista_mudou)
        self.marcar_guardada()
        self._mudou(0)

    def estado(self):
        return self.lista()

    def lista(self) -> "crachas.Lista":
        """O `core.crachas.Lista` do que está na janela (o mesmo dicionário do site)."""
        return crachas.de_dict({**{k: v.get() for k, v in self.campos.items()}, "tipo": self.v_tipo.get(), "nomes": self.nomes.get("1.0", "end-1c")})

    def _lista_mudou(self, _evento=None) -> None:
        if self.nomes.edit_modified():
            self.nomes.edit_modified(False)
            self._mudou()

    def _mudou(self, atraso: int = 500) -> None:
        if self._espera:
            self.after_cancel(self._espera)
        self._espera = self.after(atraso, self._desenhar)

    def _desenhar(self) -> None:
        self._espera = None
        self.token += 1
        token, lingua, x = self.token, self.lingua, self.lista()
        if not crachas.ler_nomes(x.nomes):               # sem nomes ainda não há o que mostrar nem que avisar
            self.l_erro.configure(text="")
            self._foto = None
            self.previa.configure(image=None, text="…")
            return
        gc.collect()                                     # ver App._analisar: o lixo do Tk apanha-se no fio principal

        def trabalho() -> None:
            if token != self.token:
                return
            try:
                self.app.fila.put(("crachas", token, core.png_de_pagina(crachas.criar_pdf(x, lingua, so_primeira=True), 80), None))
            except Exception as e:                       # noqa: BLE001 - nomes compridos ou com letras que faltam (só os números das linhas)
                self.app.fila.put(("crachas", token, None, e))
        self.app.pool.submit(trabalho)

    def resultado(self, token: int, png: bytes | None, erro: Exception | None) -> None:
        if token != self.token or not self.winfo_exists():
            return
        self.l_erro.configure(text="" if erro is None else (str(erro) if isinstance(erro, core.ErroRifas) else t("erro_inesperado", erro=erro)))
        if png is None:
            return
        import io
        im = Image.open(io.BytesIO(png))
        self.update_idletasks()
        im.thumbnail((max(self.previa.winfo_width() - 20, 200), max(self.previa.winfo_height() - 20, 200)), Image.LANCZOS)
        self._foto = ctk.CTkImage(light_image=im, dark_image=im, size=im.size)
        self.previa.configure(image=self._foto, text="")

    def _guardar_pdf(self, destino: str | None = None) -> Path | None:
        try:
            x = self.lista()
            pdf = crachas.criar_pdf(x, self.lingua)
        except core.ErroRifas as e:
            self.l_erro.configure(text=str(e))
            return None
        nome = {"cracha": "crachas.pdf", "certificado": "certificados.pdf", "mesa": "marcadores.pdf"}[x.tipo]
        destino = destino or filedialog.asksaveasfilename(parent=self, title=t("web_crachas_titulo"), initialdir=self.app._dir_de(self.app.v_saida),
                                                          initialfile=nome, defaultextension=".pdf",
                                                          filetypes=[("PDF", "*.pdf"), (t("dlg_tipo_todos"), "*.*")])
        if not destino:
            return None
        try:
            Path(destino).write_bytes(pdf)
        except OSError as e:
            messagebox.showerror(t("app_nome"), t("erro_inesperado", erro=e))
            return None
        self.l_erro.configure(text="")
        self.marcar_guardada()
        return Path(destino)

    def destroy(self) -> None:
        if self._espera:
            self.after_cancel(self._espera)
            self._espera = None
        self.token += 1
        super().destroy()


# ------------------------------------------------------------------ folhas de organização (issue #515)
class Organizacao(Janela):
    """A mesma página do site (`core.organizacao`): presenças, tarefas ou quem leva o quê, numa tabela para preencher, e o PDF (ou a folha em branco).
    O que se escreve não se guarda em lado nenhum (só o PDF que a pessoa escolher), por isso a janela pergunta antes de se fechar com o que mudou."""

    EDICAO = True

    def __init__(self, app):
        super().__init__(app, t("web_org_titulo"), 1080, 760)
        self.lingua = i18n.atual()
        self.token = 0
        self._espera = None
        self._foto = None
        self.v_tipo = tk.StringVar(value="presencas")
        self.v_evento, self.v_data = tk.StringVar(), tk.StringVar()
        # por folha: as linhas como estão nas caixas (começam pelos exemplos)
        self.linhas = {tipo: organizacao.exemplos(tipo, self.lingua) for tipo in organizacao.TIPOS}
        self.celulas: list[list[tk.StringVar]] = []
        self._tipo = "presencas"
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        esq = ctk.CTkScrollableFrame(self, fg_color="transparent", width=520)
        esq.grid(row=0, column=0, sticky="ns", padx=(14, 0), pady=12)
        self.etiqueta(esq, t("web_org_intro"), wraplength=500).pack(fill="x", pady=(0, 6))
        for tipo in organizacao.TIPOS:
            ctk.CTkRadioButton(esq, text=t(f"web_org_{tipo}"), variable=self.v_tipo, value=tipo, text_color=C["texto"], fg_color=C["acento"],
                               hover_color=C["acento_h"], border_color=C["borda"], font=ctk.CTkFont(FONTE, 13)).pack(anchor="w", pady=2)
        for var, rotulo in ((self.v_evento, "web_crachas_evento"), (self.v_data, "web_calendario_data")):
            self.etiqueta(esq, t(rotulo)).pack(fill="x", pady=(6, 0))
            app._entrada(esq, var).pack(fill="x")
        self.tabela = ctk.CTkFrame(esq, fg_color="transparent")
        self.tabela.pack(fill="x", pady=(8, 0))
        self.tabela.grid_columnconfigure((0, 1, 2), weight=1)
        app._botao(esq, t("web_org_mais"), self._acrescentar).pack(fill="x", pady=(6, 0))
        self.b_pdf = app._botao(esq, t("win_precario_pdf"), self._guardar_pdf, True, icone="gerar", height=40)
        self.b_pdf.pack(fill="x", pady=(10, 4))
        app._botao(esq, t("web_org_em_branco"), lambda: self._guardar_pdf(em_branco=True)).pack(fill="x")
        self.l_erro = self.etiqueta(esq, "", wraplength=500)
        self.l_erro.configure(text_color=C["erro"])
        self.l_erro.pack(fill="x", pady=(6, 0))
        self.previa = ctk.CTkLabel(self, text="…", fg_color=C["visor"], corner_radius=12, text_color=C["suave"])
        self.previa.grid(row=0, column=1, sticky="nsew", padx=14, pady=12)
        self._montar_linhas()
        for v in (self.v_evento, self.v_data):
            v.trace_add("write", lambda *_: self._mudou())
        self.v_tipo.trace_add("write", lambda *_: self._mudou_a_folha())
        self.marcar_guardada()
        self._mudou(0)

    def estado(self):
        self._recolher()
        return (self.v_evento.get(), self.v_data.get(), {k: [list(li) for li in v] for k, v in self.linhas.items()})

    def _recolher(self) -> None:
        self.linhas[self._tipo] = [[v.get() for v in linha] for linha in self.celulas]

    def _montar_linhas(self) -> None:
        for w in list(self.tabela.winfo_children()):
            w.destroy()
        cabecalhos = [chave for chave, _ in organizacao.COLUNAS[self._tipo][:3]]
        for j, chave in enumerate(cabecalhos):
            self.etiqueta(self.tabela, t(chave)).grid(row=0, column=j, sticky="ew", padx=2)
        self.celulas = []
        for i, linha in enumerate(self.linhas[self._tipo]):
            variaveis = [tk.StringVar(value=c) for c in linha]
            self.celulas.append(variaveis)
            for j, var in enumerate(variaveis):
                var.trace_add("write", lambda *_: self._mudou())
                self.app._entrada(self.tabela, var).grid(row=i + 1, column=j, sticky="ew", padx=2, pady=2)
            self.app._botao(self.tabela, "×", lambda i=i: self._tirar(i), width=36).grid(row=i + 1, column=3, padx=2, pady=2)

    def _mudou_a_folha(self) -> None:
        self._recolher()
        self._tipo = self.v_tipo.get()
        self._montar_linhas()
        self._mudou()

    def _acrescentar(self) -> None:
        self._recolher()
        if len(self.linhas[self._tipo]) < organizacao.MAX_LINHAS:
            self.linhas[self._tipo].append(["", "", ""])
            self._montar_linhas()
            self._mudou()

    def _tirar(self, i: int) -> None:
        self._recolher()
        del self.linhas[self._tipo][i]
        self._montar_linhas()
        self._mudou()

    def folha(self, em_branco: bool = False) -> "organizacao.Folha":
        """A `core.organizacao.Folha` do que está na janela (o mesmo dicionário do site)."""
        self._recolher()
        return organizacao.de_dict({"tipo": self._tipo, "evento": self.v_evento.get(), "data": self.v_data.get(),
                                    "linhas": [] if em_branco else self.linhas[self._tipo], "em_branco": em_branco})

    def _mudou(self, atraso: int = 500) -> None:
        if self._espera:
            self.after_cancel(self._espera)
        self._espera = self.after(atraso, self._desenhar)

    def _desenhar(self) -> None:
        self._espera = None
        self.token += 1
        token, lingua, x = self.token, self.lingua, self.folha()
        gc.collect()                                     # ver App._analisar: o lixo do Tk apanha-se no fio principal

        def trabalho() -> None:
            if token != self.token:
                return
            try:
                self.app.fila.put(("organizacao", token, core.png_de_pagina(organizacao.criar_pdf(x, lingua, so_primeira=True), 80), None))
            except Exception as e:                       # noqa: BLE001 - letras que faltam (só os números das linhas)
                self.app.fila.put(("organizacao", token, None, e))
        self.app.pool.submit(trabalho)

    def resultado(self, token: int, png: bytes | None, erro: Exception | None) -> None:
        if token != self.token or not self.winfo_exists():
            return
        self.l_erro.configure(text="" if erro is None else (str(erro) if isinstance(erro, core.ErroRifas) else t("erro_inesperado", erro=erro)))
        if png is None:
            return
        import io
        im = Image.open(io.BytesIO(png))
        self.update_idletasks()
        im.thumbnail((max(self.previa.winfo_width() - 20, 200), max(self.previa.winfo_height() - 20, 200)), Image.LANCZOS)
        self._foto = ctk.CTkImage(light_image=im, dark_image=im, size=im.size)
        self.previa.configure(image=self._foto, text="")

    def _guardar_pdf(self, destino: str | None = None, em_branco: bool = False) -> Path | None:
        try:
            x = self.folha(em_branco)
            pdf = organizacao.criar_pdf(x, self.lingua)
        except core.ErroRifas as e:
            self.l_erro.configure(text=str(e))
            return None
        nome = {"presencas": "presencas.pdf", "tarefas": "tarefas.pdf", "leva": "quem-leva-o-que.pdf"}[x.tipo]
        destino = destino or filedialog.asksaveasfilename(parent=self, title=t("web_org_titulo"), initialdir=self.app._dir_de(self.app.v_saida),
                                                          initialfile=nome, defaultextension=".pdf",
                                                          filetypes=[("PDF", "*.pdf"), (t("dlg_tipo_todos"), "*.*")])
        if not destino:
            return None
        try:
            Path(destino).write_bytes(pdf)
        except OSError as e:
            messagebox.showerror(t("app_nome"), t("erro_inesperado", erro=e))
            return None
        self.l_erro.configure(text="")
        if not em_branco:
            self.marcar_guardada()
        return Path(destino)

    def destroy(self) -> None:
        if self._espera:
            self.after_cancel(self._espera)
            self._espera = None
        self.token += 1
        super().destroy()


# ------------------------------------------------------------------ cartões de bingo (issue #513)
class Bingo(Janela):
    """Os cartões de bingo do site (`core.bingo`), num só PDF. O sorteador para projetar, com voz, é só do site: o código que vai em cada cartão
    escreve-se lá para conferir quem ganhou (ver o comentário em `core/tutorial.py`)."""

    EDICAO = True

    def __init__(self, app):
        super().__init__(app, t("web_bingo_titulo"), 980, 760)
        self.lingua = i18n.atual()
        self.token = 0
        self._espera = None
        self._foto = None
        self.semente = bingo.novo_codigo("75", 5, []).replace("-", "")[:6]
        self.v_tipo = tk.StringVar(value="75")
        self.v_tamanho = tk.StringVar(value="5 × 5")
        self.v_por_folha = tk.StringVar(value="2")
        self.v_quantos = tk.StringVar(value="30")
        self.v_evento = tk.StringVar()
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        esq = ctk.CTkScrollableFrame(self, fg_color="transparent", width=360)
        esq.grid(row=0, column=0, sticky="ns", padx=(14, 0), pady=12)
        self.etiqueta(esq, t("web_bingo_aviso"), wraplength=340).pack(fill="x", pady=(0, 6))
        self.etiqueta(esq, t("web_bingo_tipo")).pack(fill="x")
        for tipo in bingo.TIPOS:
            ctk.CTkRadioButton(esq, text=t(f"web_bingo_{tipo}"), variable=self.v_tipo, value=tipo, text_color=C["texto"], fg_color=C["acento"],
                               hover_color=C["acento_h"], border_color=C["borda"], font=ctk.CTkFont(FONTE, 13)).pack(anchor="w", pady=2)
        self.etiqueta(esq, t("web_bingo_lista", max=bingo.MAX_PALAVRAS)).pack(fill="x", pady=(6, 0))
        self.palavras = ctk.CTkTextbox(esq, height=140, corner_radius=8, fg_color=C["campo"], text_color=C["texto"], border_width=1,
                                       border_color=C["borda"])
        self.palavras.pack(fill="x")
        for rotulo, var, valores in (("web_bingo_tamanho", self.v_tamanho, [f"{n} × {n}" for n in bingo.TAMANHOS]),
                                     ("web_bingo_por_folha", self.v_por_folha, [str(n) for n in bingo.POR_FOLHA])):
            self.etiqueta(esq, t(rotulo)).pack(fill="x", pady=(6, 0))
            ctk.CTkOptionMenu(esq, variable=var, values=valores, fg_color=C["campo"], text_color=C["texto"], button_color=C["acento"],
                              button_hover_color=C["acento_h"]).pack(fill="x")
        for rotulo, var in (("web_bingo_quantos", self.v_quantos), ("web_crachas_evento", self.v_evento)):
            self.etiqueta(esq, t(rotulo)).pack(fill="x", pady=(6, 0))
            app._entrada(esq, var).pack(fill="x")
        self.l_codigo = self.etiqueta(esq, "")
        self.l_codigo.pack(fill="x", pady=(6, 0))
        self.b_outros = app._botao(esq, t("web_bingo_codigo_novo"), self._outros, False)
        self.b_outros.pack(fill="x", pady=(2, 0))
        self.b_pdf = app._botao(esq, t("win_precario_pdf"), self._guardar_pdf, True, icone="gerar", height=40)
        self.b_pdf.pack(fill="x", pady=(10, 4))
        self.l_erro = self.etiqueta(esq, "", wraplength=340)
        self.l_erro.configure(text_color=C["erro"])
        self.l_erro.pack(fill="x", pady=(6, 0))
        self.previa = ctk.CTkLabel(self, text="…", fg_color=C["visor"], corner_radius=12, text_color=C["suave"])
        self.previa.grid(row=0, column=1, sticky="nsew", padx=14, pady=12)
        for v in (self.v_tipo, self.v_tamanho, self.v_por_folha, self.v_quantos, self.v_evento):
            v.trace_add("write", lambda *_: self._mudou())
        self.palavras.bind("<<Modified>>", self._lista_mudou)
        self.marcar_guardada()
        self._mudou(0)

    def estado(self):
        return self.pedido()

    def pedido(self) -> "bingo.Bingo":
        """O `core.bingo.Bingo` do que está na janela (o mesmo dicionário do site)."""
        tipo, tamanho, palavras = self.v_tipo.get(), int(self.v_tamanho.get()[0]), self.palavras.get("1.0", "end-1c")
        quantos = self.v_quantos.get().strip()
        lista = bingo.ler_palavras(palavras) if tipo == "palavras" else []
        return bingo.de_dict({"tipo": tipo, "palavras": palavras, "tamanho": tamanho, "quantos": int(quantos) if quantos.isdecimal() else 0,
                              "por_folha": int(self.v_por_folha.get()), "evento": self.v_evento.get(),
                              "codigo": bingo.codigo_de(tipo, tamanho, lista, self.semente)})

    def _outros(self) -> None:
        self.semente = bingo.novo_codigo("75", 5, []).replace("-", "")[:6]
        self._mudou(0)

    def _lista_mudou(self, _evento=None) -> None:
        if self.palavras.edit_modified():
            self.palavras.edit_modified(False)
            self._mudou()

    def _mudou(self, atraso: int = 500) -> None:
        if self._espera:
            self.after_cancel(self._espera)
        self._espera = self.after(atraso, self._desenhar)

    def _desenhar(self) -> None:
        self._espera = None
        self.token += 1
        token, lingua, x = self.token, self.lingua, self.pedido()
        self.l_codigo.configure(text=f"{t('web_bingo_codigo')}: {x.codigo}")
        if x.tipo == "palavras" and not x.palavras.strip():      # sem palavras ainda não há o que mostrar nem que avisar
            self.l_erro.configure(text="")
            self._foto = None
            self.previa.configure(image=None, text="…")
            return
        gc.collect()                                     # ver App._analisar: o lixo do Tk apanha-se no fio principal

        def trabalho() -> None:
            if token != self.token:
                return
            try:
                self.app.fila.put(("bingo", token, core.png_de_pagina(bingo.criar_pdf(x, lingua, so_primeira=True), 80), None))
            except Exception as e:                       # noqa: BLE001 - palavras a menos ou com letras que faltam, quantidade fora dos limites
                self.app.fila.put(("bingo", token, None, e))
        self.app.pool.submit(trabalho)

    def resultado(self, token: int, png: bytes | None, erro: Exception | None) -> None:
        if token != self.token or not self.winfo_exists():
            return
        self.l_erro.configure(text="" if erro is None else (str(erro) if isinstance(erro, core.ErroRifas) else t("erro_inesperado", erro=erro)))
        if png is None:
            return
        import io
        im = Image.open(io.BytesIO(png))
        self.update_idletasks()
        im.thumbnail((max(self.previa.winfo_width() - 20, 200), max(self.previa.winfo_height() - 20, 200)), Image.LANCZOS)
        self._foto = ctk.CTkImage(light_image=im, dark_image=im, size=im.size)
        self.previa.configure(image=self._foto, text="")

    def _guardar_pdf(self, destino: str | None = None) -> Path | None:
        try:
            pdf = bingo.criar_pdf(self.pedido(), self.lingua)
        except core.ErroRifas as e:
            self.l_erro.configure(text=str(e))
            return None
        destino = destino or filedialog.asksaveasfilename(parent=self, title=t("web_bingo_titulo"), initialdir=self.app._dir_de(self.app.v_saida),
                                                          initialfile="bingo.pdf", defaultextension=".pdf",
                                                          filetypes=[("PDF", "*.pdf"), (t("dlg_tipo_todos"), "*.*")])
        if not destino:
            return None
        try:
            Path(destino).write_bytes(pdf)
        except OSError as e:
            messagebox.showerror(t("app_nome"), t("erro_inesperado", erro=e))
            return None
        self.l_erro.configure(text="")
        self.marcar_guardada()
        return Path(destino)

    def destroy(self) -> None:
        if self._espera:
            self.after_cancel(self._espera)
            self._espera = None
        self.token += 1
        super().destroy()


# ------------------------------------------------------------------ folha de entrega dos blocos (#499)
class FolhaDeEntrega(Janela):
    """Pergunta quantos bilhetes leva cada bloco e guarda o PDF (`core.controlo.exportar_entrega`) do pedido que está na janela principal."""

    def __init__(self, app):
        super().__init__(app, t("web_entrega_titulo"), 420, 220)
        self.v_por_bloco = tk.StringVar(value=str(core.controlo.POR_BLOCO))
        c = self.cartao(t("web_entrega_por_bloco"))
        app._entrada(c, self.v_por_bloco).pack(fill="x", padx=16, pady=(0, 10))
        app._botao(c, t("web_folha_entrega") + "…", lambda: app._exportar_entrega(self.v_por_bloco.get()), True, icone="gerar",
                   height=40).pack(fill="x", padx=16, pady=(0, 14))


# ------------------------------------------------------------------ cartaz da festa (bloco B10)
class Cartaz(Janela):
    """O cartaz da festa na app Windows: a mesma lógica do site (`core.cartaz`) numa janela — título, subtítulo, data/hora, local, um programa
    estruturado (hora + atividade) e linhas livres, o aspeto (os 24 desenhos da galeria/preçário) com cores e logótipo opcionais, uma imagem de fundo
    própria opcional (nunca se guarda, como o logótipo) e um QR opcional para qualquer ligação https://. A pré-visualização desenha-se no worker da
    app (o PDFium só corre lá) e chega por `App._ev_cartaz`; «Guardar PDF»/«Guardar imagem» gravam o cartaz inteiro, e o ficheiro `.cartaz` guarda só
    os campos (nunca o logótipo nem o fundo). Começa pelo exemplo do `core` (o mesmo do site)."""

    EDICAO = True

    def __init__(self, app):
        super().__init__(app, t("web_cartaz_titulo"), 1120, 760)
        self.lingua = i18n.atual()
        self.token = 0
        self._espera = None
        self._foto = None
        self._a_aplicar = False
        self.programa: list[dict] = []          # {hora, atividade}: StringVar
        self.linhas: list[tk.StringVar] = []
        self.cores = ["", "", ""]               # as cores mudadas (principal, destaque, papel; vazio = a do desenho)
        self.logo = b""                         # o logótipo (já reduzido): só vive nesta janela, nunca no ficheiro .cartaz
        self.fundo = b""                        # a imagem de fundo própria (já reduzida): também só vive nesta janela, nunca se guarda
        self.v_titulo, self.v_subtitulo, self.v_data_hora, self.v_local = (tk.StringVar() for _ in range(4))
        self.v_desenho = tk.StringVar(value="quermesse")
        self.v_formato = tk.StringVar(value="A4")
        self.v_logo_lugar = tk.StringVar()
        self._logo_lugares = {l: t(f"web_precario_logo_{l}") for l in cartaz.LOGO_LUGARES}
        self.v_logo_lugar.set(self._logo_lugares["cabecalho"])
        self.v_link, self.v_link_legenda = tk.StringVar(), tk.StringVar()
        for v, maximo in ((self.v_titulo, cartaz.MAX_TITULO), (self.v_subtitulo, cartaz.MAX_SUBTITULO), (self.v_data_hora, cartaz.MAX_DATA_HORA),
                          (self.v_local, cartaz.MAX_LOCAL), (self.v_link_legenda, cartaz.MAX_LEGENDA_LINK)):
            _limitar(v, maximo)
        self.v_data, self.v_hora_inicio, self.v_hora_fim = tk.StringVar(), tk.StringVar(), tk.StringVar()       # #517, só para a agenda
        _limitar(self.v_data, cartaz.MAX_DATA)
        _limitar(self.v_hora_inicio, cartaz.MAX_HORA_AGENDA)
        _limitar(self.v_hora_fim, cartaz.MAX_HORA_AGENDA)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        esq = ctk.CTkScrollableFrame(self, fg_color="transparent", width=460)
        esq.grid(row=0, column=0, sticky="ns", padx=(14, 0), pady=12)
        self.etiqueta(esq, t("web_cartaz_intro"), wraplength=440).pack(fill="x", pady=(0, 6))
        for var, rotulo in ((self.v_titulo, "web_precario_campo_titulo"), (self.v_subtitulo, "web_cartaz_subtitulo"),
                            (self.v_data_hora, "web_cartaz_data_hora"), (self.v_local, "web_cartaz_local")):
            self.etiqueta(esq, t(rotulo)).pack(fill="x")
            app._entrada(esq, var).pack(fill="x", pady=(0, 6))
        self.etiqueta(esq, t("web_cartaz_programa"), suave=False).pack(fill="x", pady=(6, 0))
        self.f_programa = ctk.CTkFrame(esq, fg_color="transparent")
        self.f_programa.pack(fill="x")
        app._botao(esq, t("web_cartaz_mais_item"), self._mais_item, height=32).pack(anchor="w", pady=(2, 8))
        self.etiqueta(esq, t("web_cartaz_linhas_livres"), suave=False).pack(fill="x", pady=(6, 0))
        self.f_linhas = ctk.CTkFrame(esq, fg_color="transparent")
        self.f_linhas.pack(fill="x")
        app._botao(esq, t("web_cartaz_mais_linha"), self._mais_linha, height=32).pack(anchor="w", pady=(2, 8))
        self.etiqueta(esq, t("web_precario_aspeto")).pack(fill="x", pady=(6, 0))
        self.m_desenho = self._menu(esq, [d.nome for d in cartaz.DESENHOS], self._mudar_desenho)
        self.m_desenho.pack(fill="x", pady=(0, 6))
        self.etiqueta(esq, t("web_precario_formato")).pack(fill="x")
        self._menu(esq, list(cartaz.FORMATOS), lambda _: self._agendar(0), variavel=self.v_formato).pack(fill="x", pady=(0, 6))
        self.etiqueta(esq, t("web_precario_cores")).pack(fill="x", pady=(8, 0))
        linha_cores = ctk.CTkFrame(esq, fg_color="transparent")
        linha_cores.pack(fill="x")
        self.b_cores = []
        for i, chave in enumerate(("web_precario_cor_principal", "web_precario_cor_destaque", "web_precario_cor_papel")):
            b = ctk.CTkButton(linha_cores, text=t(chave), height=30, corner_radius=8, border_width=1, border_color=C["borda"],
                              font=ctk.CTkFont(FONTE, 11), command=lambda k=i: self._escolher_cor(k))
            b.pack(side="left", expand=True, fill="x", padx=2)
            self.b_cores.append(b)
        self.b_repor_cores = app._botao(esq, t("web_precario_cores_repor"), lambda: self._repor_cores(), height=28)
        self.b_repor_cores.pack(fill="x", pady=(4, 0))
        self.etiqueta(esq, t("web_precario_logo")).pack(fill="x", pady=(8, 0))
        self.b_logo = app._botao(esq, t("web_precario_logo_escolher"), self._escolher_logo, height=30)
        self.b_logo.pack(fill="x")
        self.m_logo_lugar = self._menu(esq, list(self._logo_lugares.values()), lambda _: self._agendar(0), variavel=self.v_logo_lugar)
        self.m_logo_lugar.pack(fill="x", pady=(4, 0))
        self.etiqueta(esq, t("web_cartaz_fundo")).pack(fill="x", pady=(8, 0))
        self.b_fundo = app._botao(esq, t("web_cartaz_fundo_escolher"), self._escolher_fundo, height=30)
        self.b_fundo.pack(fill="x")
        self.etiqueta(esq, t("web_cartaz_fundo_dica"), wraplength=440).pack(fill="x", pady=(2, 0))
        self.etiqueta(esq, t("web_cartaz_link")).pack(fill="x", pady=(8, 0))
        app._entrada(esq, self.v_link, placeholder_text="https://").pack(fill="x", pady=(0, 4))
        app._entrada(esq, self.v_link_legenda, placeholder_text=t("web_cartaz_link_legenda")).pack(fill="x")
        self.b_pdf = app._botao(esq, t("win_precario_pdf"), self._guardar_pdf, True, icone="gerar", height=40)
        self.b_pdf.pack(fill="x", pady=(10, 4))
        self.b_imagem = app._botao(esq, t("win_precario_imagem"), self._guardar_imagem, height=34)
        self.b_imagem.pack(fill="x", pady=2)
        self.etiqueta(esq, t("web_imagem_telemovel"), suave=False).pack(fill="x", pady=(8, 0))     # #517
        for forma in cartaz.IMAGENS:
            app._botao(esq, t(f"web_imagem_{forma}"), lambda f=forma: self._guardar_telemovel(f), height=34).pack(fill="x", pady=2)
        self.etiqueta(esq, t("web_agenda_titulo"), suave=False).pack(fill="x", pady=(8, 0))
        self.etiqueta(esq, t("web_agenda_dica"), wraplength=440).pack(fill="x")
        for var, rotulo, exemplo in ((self.v_data, "web_agenda_data", "2027-07-10"), (self.v_hora_inicio, "web_agenda_inicio", "19:00"),
                                     (self.v_hora_fim, "web_agenda_fim", "23:00")):
            self.etiqueta(esq, t(rotulo)).pack(fill="x")
            app._entrada(esq, var, placeholder_text=exemplo).pack(fill="x", pady=(0, 2))
        app._botao(esq, t("web_agenda_botao"), self._guardar_agenda, height=34).pack(fill="x", pady=2)
        app._botao(esq, t("win_cartaz_guardar"), self._guardar_ficheiro, height=34).pack(fill="x", pady=2)
        app._botao(esq, t("win_cartaz_abrir"), self._abrir_ficheiro, height=34).pack(fill="x", pady=2)
        self.l_erro = self.etiqueta(esq, "", wraplength=440)
        self.l_erro.configure(text_color=C["erro"])
        self.l_erro.pack(fill="x", pady=(6, 0))
        self.previa = ctk.CTkLabel(self, text="…", fg_color=C["visor"], corner_radius=12, text_color=C["suave"])
        self.previa.grid(row=0, column=1, sticky="nsew", padx=14, pady=12)
        self._atualizar_cores()
        for v in (self.v_titulo, self.v_subtitulo, self.v_data_hora, self.v_local, self.v_link, self.v_link_legenda):
            v.trace_add("write", lambda *_: self._agendar())
        titulo, subtitulo, data_hora, local = cartaz.EXEMPLO
        self.aplicar(cartaz.Cartaz(titulo=titulo, subtitulo=subtitulo, data_hora=data_hora, local=local))

    def _menu(self, pai, valores, comando, variavel=None, largura=None) -> ctk.CTkOptionMenu:
        kw = {"width": largura} if largura else {}
        if variavel is not None:
            kw["variable"] = variavel
        return ctk.CTkOptionMenu(pai, values=valores, corner_radius=8, height=32, fg_color=C["campo"], button_color=C["borda"],
                                 button_hover_color=C["acento_suave"], text_color=C["texto"], dropdown_fg_color=C["cartao"],
                                 dropdown_text_color=C["texto"], dropdown_hover_color=C["acento_suave"], font=ctk.CTkFont(FONTE, 13),
                                 command=comando, **kw)

    # -- programa e linhas livres
    def _nova_linha_programa(self, hora: str = "", atividade: str = "") -> dict:
        h, a = tk.StringVar(value=hora), tk.StringVar(value=atividade)
        _limitar(h, cartaz.MAX_HORA)
        _limitar(a, cartaz.MAX_ATIVIDADE)
        h.trace_add("write", lambda *_: self._agendar())
        a.trace_add("write", lambda *_: self._agendar())
        return {"hora": h, "atividade": a}

    def _mais_item(self) -> None:
        if len(self.programa) >= cartaz.MAX_PROGRAMA:
            return
        self.programa.append(self._nova_linha_programa())
        self._montar()

    def _tirar_item(self, i: int) -> None:
        del self.programa[i]
        self._montar()

    def _mais_linha(self) -> None:
        if len(self.linhas) >= cartaz.MAX_LINHAS:
            return
        self.linhas.append(self._var_linha(""))
        self._montar()

    def _tirar_linha(self, i: int) -> None:
        del self.linhas[i]
        self._montar()

    def _montar(self) -> None:
        for f in (self.f_programa, self.f_linhas):
            for w in f.winfo_children():
                w.destroy()
        for i, item in enumerate(self.programa):
            ln = ctk.CTkFrame(self.f_programa, fg_color="transparent")
            ln.pack(fill="x", pady=1)
            self.app._entrada(ln, item["hora"], width=70, placeholder_text="21h").pack(side="left")
            self.app._entrada(ln, item["atividade"], placeholder_text=t("web_calendario_atividade")).pack(side="left", padx=(6, 0), fill="x", expand=True)
            self.app._botao(ln, "×", lambda i=i: self._tirar_item(i), width=32, height=32).pack(side="left", padx=(6, 0))
        for i, v in enumerate(self.linhas):
            ln = ctk.CTkFrame(self.f_linhas, fg_color="transparent")
            ln.pack(fill="x", pady=1)
            self.app._entrada(ln, v).pack(side="left", fill="x", expand=True)
            self.app._botao(ln, "×", lambda i=i: self._tirar_linha(i), width=32, height=32).pack(side="left", padx=(6, 0))
        if not self._a_aplicar:
            self._agendar(0)

    # -- desenho, cores, logótipo e fundo
    def _mudar_desenho(self, nome: str) -> None:
        self.v_desenho.set(next(d.id for d in cartaz.DESENHOS if d.nome == nome))
        self.cores = ["", "", ""]
        self._atualizar_cores()
        self._agendar(0)

    def _cor_atual(self, i: int) -> str:
        d = cartaz.POR_ID[self.v_desenho.get() or "quermesse"]
        return self.cores[i] or precario.hex_de((d.principal, d.destaque, d.papel)[i])

    def _atualizar_cores(self) -> None:
        for i, b in enumerate(self.b_cores):
            cor = self._cor_atual(i)
            rgb = tuple(int(cor[k:k + 2], 16) / 255 for k in (1, 3, 5))
            b.configure(fg_color=cor, hover_color=cor, text_color="#111111" if precario._luminancia(rgb) > 0.55 else "#ffffff")
        self.b_repor_cores.configure(state="normal" if any(self.cores) else "disabled")
        self.b_logo.configure(text=t("web_precario_logo_tirar") if self.logo else t("web_precario_logo_escolher"))
        self.m_logo_lugar.configure(state="normal" if self.logo else "disabled")
        self.b_fundo.configure(text=t("web_cartaz_fundo_tirar") if self.fundo else t("web_cartaz_fundo_escolher"))

    def _escolher_cor(self, i: int, valor: str | None = None) -> bool:
        """Muda uma das 3 cores com o seletor do Windows (`valor` só serve aos testes)."""
        valor = valor or colorchooser.askcolor(color=self._cor_atual(i), parent=self)[1]
        if not valor:
            return False
        try:
            marca.cor_de_hex(valor)
        except core.ErroRifas as e:
            self.l_erro.configure(text=str(e))
            return False
        self.cores[i] = valor.lower()
        self._atualizar_cores()
        self._agendar(0)
        return True

    def _repor_cores(self) -> None:
        self.cores = ["", "", ""]
        self._atualizar_cores()
        self._agendar(0)

    def _escolher_logo(self, ficheiro: str | None = None) -> bool:
        """Põe o logótipo (PNG ou JPG, reduzido) ou, se já há um, tira-o. `ficheiro` só serve aos testes."""
        if self.logo and ficheiro is None:
            self.logo = b""
            self._atualizar_cores()
            self._agendar(0)
            return True
        ficheiro = ficheiro or filedialog.askopenfilename(parent=self, title=t("web_precario_logo"), filetypes=[("PNG / JPG", "*.png *.jpg *.jpeg")])
        if not ficheiro:
            return False
        try:
            p = Path(ficheiro)
            if p.stat().st_size > precario.MAX_LOGO_BYTES:
                raise core.ErroRifas("err_logotipo", mb=marca.MAX_MB)
            self.logo = precario.logo_de_bytes(p.read_bytes())
        except (core.ErroRifas, OSError) as e:
            self.l_erro.configure(text=str(e) if isinstance(e, core.ErroRifas) else t("err_logotipo", mb=marca.MAX_MB))
            return False
        self.l_erro.configure(text="")
        self._atualizar_cores()
        self._agendar(0)
        return True

    def _escolher_fundo(self, ficheiro: str | None = None) -> bool:
        """Põe a imagem de fundo própria (PNG ou JPG, reduzida) ou, se já há uma, tira-a. Nunca se guarda. `ficheiro` só serve aos testes."""
        if self.fundo and ficheiro is None:
            self.fundo = b""
            self._atualizar_cores()
            self._agendar(0)
            return True
        ficheiro = ficheiro or filedialog.askopenfilename(parent=self, title=t("web_cartaz_fundo"), filetypes=[("PNG / JPG", "*.png *.jpg *.jpeg")])
        if not ficheiro:
            return False
        mb = precario.MAX_FUNDO_BYTES // 1_000_000
        try:
            p = Path(ficheiro)
            if p.stat().st_size > precario.MAX_FUNDO_BYTES:
                raise core.ErroRifas("err_cartaz_fundo", mb=mb)
            self.fundo = precario.fundo_de_bytes(p.read_bytes())
        except (core.ErroRifas, OSError) as e:
            self.l_erro.configure(text=str(e) if isinstance(e, core.ErroRifas) else t("err_cartaz_fundo", mb=mb))
            return False
        self.l_erro.configure(text="")
        self._atualizar_cores()
        self._agendar(0)
        return True

    # -- o cartaz <-> as caixas
    def cartaz(self) -> "cartaz.Cartaz":
        """O `core.cartaz.Cartaz` do que está na janela (levanta `ErroRifas` se um campo não serve)."""
        programa = tuple(cartaz.ItemPrograma(h.get().strip()[:cartaz.MAX_HORA], a.get().strip()[:cartaz.MAX_ATIVIDADE])
                         for h, a in ((i["hora"], i["atividade"]) for i in self.programa) if h.get().strip() or a.get().strip())       # uma hora sem atividade dá o erro do `core`, não desaparece
        linhas = tuple(v.get().strip()[:cartaz.MAX_LINHA] for v in self.linhas if v.get().strip())
        return cartaz.Cartaz(titulo=self.v_titulo.get().strip()[:cartaz.MAX_TITULO], subtitulo=self.v_subtitulo.get().strip()[:cartaz.MAX_SUBTITULO],
                             data_hora=self.v_data_hora.get().strip()[:cartaz.MAX_DATA_HORA], local=self.v_local.get().strip()[:cartaz.MAX_LOCAL],
                             programa=programa, linhas=linhas, desenho=self.v_desenho.get() or "quermesse", formato=self.v_formato.get() or "A4",
                             cores=tuple(self.cores), logo=self.logo, logo_lugar=next((k for k, v in self._logo_lugares.items() if v == self.v_logo_lugar.get()), "cabecalho"),
                             fundo=self.fundo, link=self.v_link.get().strip(), link_legenda=self.v_link_legenda.get().strip()[:cartaz.MAX_LEGENDA_LINK],
                             data=self.v_data.get().strip()[:cartaz.MAX_DATA], hora_inicio=self.v_hora_inicio.get().strip()[:cartaz.MAX_HORA_AGENDA],
                             hora_fim=self.v_hora_fim.get().strip()[:cartaz.MAX_HORA_AGENDA])

    def dicionario(self) -> dict:
        return cartaz.para_dict(self.cartaz())

    def aplicar(self, c: "cartaz.Cartaz") -> None:
        """Repõe a janela com o cartaz `c` (o exemplo ao abrir, ou um ficheiro `.cartaz` aberto): o logótipo e o fundo nunca vêm de um ficheiro."""
        self._a_aplicar = True
        try:
            self.v_titulo.set(c.titulo)
            self.v_subtitulo.set(c.subtitulo)
            self.v_data_hora.set(c.data_hora)
            self.v_local.set(c.local)
            self.v_desenho.set(c.desenho if c.desenho in cartaz.POR_ID else "quermesse")
            self.m_desenho.set(cartaz.POR_ID[self.v_desenho.get()].nome)
            self.v_formato.set(c.formato if c.formato in cartaz.FORMATOS else "A4")
            self.cores = list(c.cores) if len(c.cores) == 3 else ["", "", ""]
            self.logo = b""                                # o logótipo nunca vem do ficheiro
            self.fundo = b""                                # nem o fundo
            self.v_logo_lugar.set(self._logo_lugares.get(c.logo_lugar, self._logo_lugares["cabecalho"]))
            self.v_link.set(c.link)
            self.v_link_legenda.set(c.link_legenda)
            self.v_data.set(c.data)
            self.v_hora_inicio.set(c.hora_inicio)
            self.v_hora_fim.set(c.hora_fim)
            self.programa = [self._nova_linha_programa(i.hora, i.atividade) for i in c.programa]
            self.linhas = [self._var_linha(x) for x in c.linhas]
            self._atualizar_cores()
        finally:
            self._a_aplicar = False
        self._montar()
        self.marcar_guardada()

    def estado(self) -> tuple:
        campos = (self.v_titulo, self.v_subtitulo, self.v_data_hora, self.v_local, self.v_desenho, self.v_formato, self.v_logo_lugar, self.v_link, self.v_link_legenda,
                  self.v_data, self.v_hora_inicio, self.v_hora_fim)
        return ([v.get() for v in campos], [(i["hora"].get(), i["atividade"].get()) for i in self.programa], [v.get() for v in self.linhas],
                list(self.cores), self.logo, self.fundo)

    def _var_linha(self, valor: str) -> tk.StringVar:
        v = tk.StringVar(value=valor)
        _limitar(v, cartaz.MAX_LINHA)
        v.trace_add("write", lambda *_: self._agendar())
        return v

    # -- pré-visualização
    def _agendar(self, atraso: int = 350) -> None:
        if self._a_aplicar or not self.winfo_exists():
            return
        if self._espera:
            self.after_cancel(self._espera)
        self._espera = self.after(atraso, self._desenhar)

    def _desenhar(self) -> None:
        self._espera = None
        self.token += 1
        token, lingua = self.token, self.lingua
        try:
            c = self.cartaz()
        except core.ErroRifas as e:
            self.l_erro.configure(text=str(e))
            return
        gc.collect()                                     # ver App._analisar: o lixo do Tk apanha-se no fio principal

        def trabalho() -> None:
            if token != self.token:
                return
            try:
                with i18n.com_lingua(lingua):
                    png = core.png_de_pagina(cartaz.criar_pdf(c), 110)
                self.app.fila.put(("cartaz", token, png, None))
            except Exception as e:                        # noqa: BLE001 - textos sem letra, ligação inválida, etc.
                self.app.fila.put(("cartaz", token, None, e))
        self.app.pool.submit(trabalho)

    def resultado(self, token: int, png: bytes | None, erro: Exception | None) -> None:
        if token != self.token or not self.winfo_exists():
            return
        self.l_erro.configure(text="" if erro is None else (str(erro) if isinstance(erro, core.ErroRifas) else t("erro_inesperado", erro=erro)))
        if png is None:
            return
        import io
        im = Image.open(io.BytesIO(png))
        self.update_idletasks()
        im.thumbnail((max(self.previa.winfo_width() - 20, 200), max(self.previa.winfo_height() - 20, 200)), Image.LANCZOS)
        self._foto = ctk.CTkImage(light_image=im, dark_image=im, size=im.size)
        self.previa.configure(image=self._foto, text="")

    # -- guardar e abrir
    def _guardar(self, titulo: str, extensao: str, tipo: str, dados, destino: str | None = None, gravar=None) -> Path | None:
        """Pergunta onde guardar e grava o que `dados` devolve (ou entrega-o a `gravar(destino, conteudo)`). O caminho, ou None se desistiu/falhou."""
        try:
            conteudo = dados(self.cartaz())
        except core.ErroRifas as e:
            self.l_erro.configure(text=str(e))
            return None
        destino = destino or filedialog.asksaveasfilename(parent=self, title=titulo.rstrip("…"), initialdir=self.app._dir_de(self.app.v_saida),
                                                          initialfile="cartaz" + extensao, defaultextension=extensao,
                                                          filetypes=[(tipo, "*" + extensao), (t("dlg_tipo_todos"), "*.*")])
        if not destino:
            return None
        try:
            (gravar or (lambda onde, x: Path(onde).write_bytes(x)))(destino, conteudo)
        except OSError as e:
            messagebox.showerror(t("app_nome"), t("erro_inesperado", erro=e))
            return None
        self.l_erro.configure(text="")
        return Path(destino)

    def _guardar_pdf(self, destino: str | None = None) -> Path | None:
        return self._guardar(t("win_precario_pdf"), ".pdf", "PDF", lambda c: _com_lingua(self.lingua, cartaz.criar_pdf, c), destino)

    def _guardar_imagem(self, destino: str | None = None) -> Path | None:
        """O caminho onde a imagem vai ficar: grava-se quando o worker a tiver desenhado."""
        return self._guardar(t("win_precario_imagem"), ".png", "PNG", lambda c: _com_lingua(self.lingua, cartaz.criar_pdf, c), destino,
                             lambda onde, pdf: self._desenhar_png("cartaz", onde, pdf))

    def _guardar_telemovel(self, forma: str, destino: str | None = None) -> Path | None:
        """A imagem quadrada ou vertical (#517): como «Guardar imagem», na forma do telemóvel."""
        return self._guardar(t(f"web_imagem_{forma}"), ".png", "PNG", lambda c: _com_lingua(self.lingua, cartaz.criar_pdf, c, forma), destino,
                             lambda onde, pdf: self._desenhar_png("cartaz", onde, pdf, cartaz.DPI_IMAGEM))

    def _guardar_agenda(self, destino: str | None = None) -> Path | None:
        """O ficheiro `.ics` (#517), com o fuso deste computador no dia da festa."""
        def ics(c):
            comeco, fim = agenda.momentos(c.data, c.hora_inicio, c.hora_fim)
            if not c.hora_inicio.strip():
                return cartaz.criar_ics(c)
            return cartaz.criar_ics(c, agenda.desvio_local(comeco), agenda.desvio_local(fim or comeco))
        return self._guardar(t("web_agenda_botao"), ".ics", "iCalendar", ics, destino)

    def _guardar_ficheiro(self, destino: str | None = None) -> Path | None:
        f = self._guardar(t("win_cartaz_guardar"), cartaz.EXTENSAO, "Cartaz", cartaz.para_bytes, destino)
        if f is not None:
            self.marcar_guardada()
        return f

    def _abrir_ficheiro(self, ficheiro: str | None = None) -> bool:
        """Pergunta que cartaz abrir (ou recebe o `ficheiro`, nos testes) e repõe a janela. False se desistiu ou o ficheiro não serve."""
        destino = ficheiro or filedialog.askopenfilename(parent=self, title=t("win_cartaz_abrir").rstrip("…"), initialdir=self.app._dir_de(self.app.v_saida),
                                                         filetypes=[("Cartaz", "*" + cartaz.EXTENSAO), (t("dlg_tipo_todos"), "*.*")])
        if not destino:
            return False
        try:
            with open(destino, "rb") as f:
                c = cartaz.de_bytes(f.read(cartaz.MAX_BYTES + 1))
        except (OSError, core.ErroRifas) as e:
            messagebox.showwarning(t("app_nome"), str(e) if isinstance(e, core.ErroRifas) else t("erro_inesperado", erro=e))
            return False
        if not self.pode_fechar():
            return False
        self.aplicar(c)
        return True

    def destroy(self) -> None:
        if self._espera:
            self.after_cancel(self._espera)
            self._espera = None
        self.token += 1
        super().destroy()
