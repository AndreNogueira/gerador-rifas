"""As janelas da app Windows com um Tkinter a fingir (`janelas_falsas.py`): o que fecham, o que perguntam e o que não se perde.
Com o Tk a sério corre app/testes/teste_extras.py, que precisa de ecrã."""
import pytest

import janelas_falsas

if not (janelas_falsas.APP / "app.py").is_file():
    pytest.skip("sem a pasta app/ (imagem Docker de testes)", allow_module_level=True)


class Mundo:
    """A app aberta sem preferências, com as perguntas (`perguntas`, respondidas com `resposta`) e os avisos (`avisos`) à mão."""

    def __init__(self, monkeypatch, tmp_path):
        self.A, self.X = janelas_falsas.importar(monkeypatch)
        monkeypatch.setattr(self.A, "DADOS", tmp_path / "dados")
        monkeypatch.setattr(self.A, "CONFIG", tmp_path / "dados" / "config.json")
        self.perguntas, self.avisos, self.resposta = [], [], False
        monkeypatch.setattr(self.A.messagebox, "askyesno", lambda _t, texto, **k: self.perguntas.append(texto) or self.resposta)
        for f in ("showwarning", "showerror"):
            monkeypatch.setattr(self.A.messagebox, f, lambda _t, texto, **k: self.avisos.append(texto))
        self.app = self.A.App(usar_config=False)

    def abrir(self, nome):
        self.app._abrir_extra(nome, {"precario": self.X.Precario, "cartaz": self.X.Cartaz, "calendario": self.X.Calendario,
                                     "editor": self.X.EditorTemplates}[nome])
        return self.app.w_extras[nome]


@pytest.fixture
def mundo(monkeypatch, tmp_path):
    m = Mundo(monkeypatch, tmp_path)
    yield m
    if m.app.vivo:
        m.app.destroy()


EDITAR = {"precario": lambda j: (j.v_meu.set("Bolo da avó"), j._juntar()), "cartaz": lambda j: j.v_titulo.set("Arraial"),
          "calendario": lambda j: j._mais_atividade(), "editor": lambda j: j.acrescentar("texto")}


# ------------------------------------------------------------------ mudar o aspeto ou a língua, fechar (#446)
def test_mudar_o_tema_a_lingua_ou_o_modo_nao_fecha_as_janelas_nem_perde_o_que_la_esta(mundo, monkeypatch):
    janelas = {nome: mundo.abrir(nome) for nome in EDITAR}
    for nome, editar in EDITAR.items():
        editar(janelas[nome])
    janelas["precario"].v_tamanhos.set(True)
    antes, no_pdf = {nome: j.estado() for nome, j in janelas.items()}, janelas["precario"].precario()
    mundo.app._mudar_lingua("Deutsch")
    mundo.app._definir_tema("dark")
    mundo.app._definir_visual("natal")
    mundo.app._definir_tema("system")
    monkeypatch.setattr(mundo.A.tema, "windows_escuro", lambda: True)              # o Windows passa a escuro com o tema «Igual ao Windows»
    mundo.app._vigiar_windows()
    assert mundo.A.ctk.get_appearance_mode() == "Dark"
    for nome, j in janelas.items():
        assert j.winfo_exists() and mundo.app.w_extras[nome] is j and j.estado() == antes[nome], nome
    assert janelas["precario"].precario() == no_pdf and mundo.perguntas == []      # nem o que vai para o PDF


@pytest.mark.parametrize("nome", EDITAR)
def test_uma_janela_de_edicao_pergunta_antes_de_fechar_so_se_mudou(mundo, nome):
    j = mundo.abrir(nome)
    assert "<Escape>" not in j.ligados
    j.protocolos["WM_DELETE_WINDOW"]()                                             # sem alterações fecha logo
    assert not j.winfo_exists() and mundo.perguntas == []
    j = mundo.abrir(nome)
    EDITAR[nome](j)
    j.protocolos["WM_DELETE_WINDOW"]()
    assert j.winfo_exists() and len(mundo.perguntas) == 1 and j.title() in mundo.perguntas[0]
    mundo.resposta = True
    j.protocolos["WM_DELETE_WINDOW"]()
    assert not j.winfo_exists() and len(mundo.perguntas) == 2


def test_as_outras_janelas_continuam_a_fechar_com_o_esc(mundo):
    mundo.app._abrir_extra("sorteio", mundo.X.Sorteio)
    j = mundo.app.w_extras["sorteio"]
    j.v_semente.set("lotaria")
    j.ligados["<Escape>"]()
    assert not j.winfo_exists() and mundo.perguntas == []


def test_sair_da_app_pergunta_pelas_janelas_alteradas(mundo):
    mundo.abrir("cartaz")
    j = mundo.abrir("precario")
    EDITAR["precario"](j)
    mundo.app._fechar()
    assert mundo.app.vivo and j.winfo_exists() and len(mundo.perguntas) == 1       # o cartaz não mudou: não se pergunta por ele
    mundo.resposta = True
    mundo.app._fechar()
    assert not mundo.app.vivo


def test_guardar_ou_abrir_o_ficheiro_deixa_a_janela_sem_alteracoes(mundo, tmp_path):
    for nome, extensao in (("precario", ".precario"), ("cartaz", ".cartaz")):
        j = mundo.abrir(nome)
        EDITAR[nome](j)
        f = j._guardar_ficheiro(str(tmp_path / f"x{extensao}"))
        assert f is not None and j.pode_fechar()
        j.v_titulo.set("Outro")
        assert not j.pode_fechar()
        assert j._abrir_ficheiro(str(f)) and j.pode_fechar()
        j._guardar_pdf(str(tmp_path / "x.pdf"))
        j.v_titulo.set("Outra vez")
        j._guardar_pdf(str(tmp_path / "x.pdf"))                                   # um PDF não se volta a abrir: não conta como guardado
        assert not j.pode_fechar()
