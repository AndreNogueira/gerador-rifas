"""Um Tkinter e um CustomTkinter a fingir, para construir as janelas de app/ (app.py, extras.py) sem ecrã nem Windows.

Não desenham nada: um widget guarda as opções, os filhos e o que se lhe liga (`ligados`, `protocolos`); `after` só regista (`adiados`) e as variáveis
guardam o valor e avisam quem as segue. Serve para provar a lógica das janelas; o aspeto e o comportamento do Tk a sério provam-se com
app/testes/teste_extras.py, que precisa de ecrã."""
import importlib
import sys
import types
from pathlib import Path

import PIL

APP = Path(__file__).resolve().parent.parent / "app"
_MODULOS = ("app", "ajuda", "extras", "icones", "tema", "visor", "widgets")           # os de app/ que se importam com o Tk falso


class Var:
    def __init__(self, master=None, value=None, name=None):
        self._valor, self._ao_mudar = self.VAZIO if value is None else value, []

    VAZIO = ""

    def get(self):
        return self._valor

    def set(self, valor) -> None:
        self._valor = valor
        for f in list(self._ao_mudar):
            f("", "", "write")

    def trace_add(self, _modo, f):
        self._ao_mudar.append(f)
        return f

    def trace_remove(self, _modo, f) -> None:
        self._ao_mudar.remove(f)


class VarBool(Var):
    VAZIO = False


class VarInt(Var):
    VAZIO = 0


class Widget:
    """Qualquer widget: o que não está aqui aceita-se e não faz nada."""

    def __init__(self, master=None, *_a, **opcoes):
        self.mestre, self.opcoes, self.filhos = master, dict(opcoes), []
        self.ligados, self.protocolos, self.adiados, self.vivo, self._titulo = {}, {}, [], True, ""
        if isinstance(master, Widget):
            master.filhos.append(self)

    def __getattr__(self, nome):
        if nome.startswith("__") or nome.startswith("_ev_"):
            raise AttributeError(nome)
        if nome.startswith("winfo_"):
            return lambda *a: 1000
        return lambda *a, **k: None

    def configure(self, **k):
        self.opcoes.update(k)

    config = configure

    def cget(self, opcao):
        return self.opcoes.get(opcao, "")

    def title(self, texto=None):
        if texto is None:
            return self._titulo
        self._titulo = texto

    def bind(self, tecla, f=None, add=None):
        self.ligados[tecla] = f

    def protocol(self, nome, f=None):
        self.protocolos[nome] = f

    def after(self, ms, f=None, *a):
        self.adiados.append(f)
        return f"after#{len(self.adiados)}"

    def winfo_children(self):
        return [f for f in self.filhos if f.vivo]

    def winfo_exists(self):
        return self.vivo

    def winfo_manager(self):
        return ""

    def _get_window_scaling(self):
        return 1.0

    def _apply_appearance_mode(self, cor):
        return cor[0] if isinstance(cor, (tuple, list)) else cor

    def yview(self, *a):
        return 0.0, 1.0

    def destroy(self):
        for f in self.winfo_children():
            f.destroy()
        self.vivo = False


class Entrada(Widget):
    """Uma caixa de texto: com `textvariable` escreve na variável."""

    _texto = ""

    def get(self):
        v = self.opcoes.get("textvariable")
        return v.get() if v is not None else self._texto

    def delete(self, inicio, fim=None):
        self._por(self.get()[:inicio] if isinstance(inicio, int) else "")

    def insert(self, onde, texto):
        self._por(self.get() + texto)

    def _por(self, texto):
        v = self.opcoes.get("textvariable")
        if v is not None:
            v.set(texto)
        else:
            self._texto = texto


class Menu(Widget):
    """Uma lista de escolha (`CTkOptionMenu`): mostra o que se lhe põe; sem `variable`, lembra-se ela."""

    _valor = ""

    def get(self):
        v = self.opcoes.get("variable")
        return v.get() if v is not None else self._valor

    def set(self, valor):
        self._valor = valor
        v = self.opcoes.get("variable")
        if v is not None:
            v.set(valor)


class ErroTcl(Exception):
    pass


def _tkinter() -> dict:
    tk = types.ModuleType("tkinter")
    tk.__path__ = []
    tk.TclError, tk.Variable, tk.StringVar, tk.BooleanVar, tk.IntVar = ErroTcl, Var, Var, VarBool, VarInt
    for nome in ("Tk", "Frame", "Canvas", "Menu", "Label", "Toplevel", "Text", "PhotoImage", "BitmapImage"):
        setattr(tk, nome, type(nome, (Widget,), {}))
    tk.Entry = Entrada
    saida = {"tkinter": tk}
    for nome in ("messagebox", "filedialog", "colorchooser"):
        m = types.ModuleType(f"tkinter.{nome}")
        for f in ("askyesno", "showwarning", "showerror", "showinfo", "askopenfilename", "asksaveasfilename", "askdirectory", "askcolor"):
            setattr(m, f, lambda *a, **k: None)
        setattr(tk, nome, m)
        saida[f"tkinter.{nome}"] = m
    return saida


def _customtkinter():
    ctk = types.ModuleType("customtkinter")
    ctk.modo = "Light"
    ctk.get_appearance_mode = lambda: ctk.modo
    ctk.set_appearance_mode = lambda m: setattr(ctk, "modo", m.capitalize())
    ctk.StringVar, ctk.BooleanVar, ctk.CTkEntry, ctk.CTkOptionMenu = Var, VarBool, Entrada, Menu
    ctk.__getattr__ = lambda nome: ctk.__dict__.setdefault(nome, type(nome, (Widget,), {}))       # CTk, CTkToplevel, CTkFrame, CTkImage…
    return ctk


def importar(monkeypatch):
    """(app, extras) de app/ com o Tk a fingir; `monkeypatch` desfaz tudo no fim do teste."""
    for nome, m in {**_tkinter(), "customtkinter": _customtkinter()}.items():
        monkeypatch.setitem(sys.modules, nome, m)
    imagem = types.ModuleType("PIL.ImageTk")
    imagem.PhotoImage = type("PhotoImage", (Widget,), {})
    monkeypatch.setitem(sys.modules, "PIL.ImageTk", imagem)
    monkeypatch.setattr(PIL, "ImageTk", imagem, raising=False)
    for nome in _MODULOS:
        monkeypatch.delitem(sys.modules, nome, raising=False)
    monkeypatch.syspath_prepend(str(APP))
    app = importlib.import_module("app")
    if Path(app.__file__).resolve().parent != APP:
        raise ImportError(app.__file__)
    for nome in _MODULOS:                                         # os que ficaram com o Tk falso não podem sobreviver ao teste
        if nome in sys.modules:
            monkeypatch.setitem(sys.modules, nome, sys.modules.pop(nome))
    return app, sys.modules["extras"]
