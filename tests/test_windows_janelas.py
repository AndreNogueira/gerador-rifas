"""As janelas da app Windows com um Tkinter a fingir (`janelas_falsas.py`): o que fecham, o que perguntam e o que não se perde.
Com o Tk a sério corre app/testes/teste_extras.py, que precisa de ecrã."""
import io
import threading

import pytest

import core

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


def test_sortear_nomes_da_o_mesmo_que_o_site_e_tira_quem_saiu(mundo):
    """#510: «lista simples» de nomesSorteio.casos.json."""
    mundo.app._abrir_extra("nomes", mundo.X.SorteioNomes)
    j = mundo.app.w_extras["nomes"]
    assert j.sortear() is None and j.l_estado.cget("text")                         # sem lista nem código
    j.usar_lista("Ana\nBruno\nCarla\nDiogo\nEva\nFilipe\nGabriela\nHugo\nana")
    j.v_quantos.set("3")
    j.v_semente.set("semente-um")
    assert "ana" in j.l_lista.cget("text")                                         # o repetido é avisado
    assert j.sortear() == ["Eva", "Bruno", "Filipe"] and j.b_tirar.cget("state") == "normal"
    j.tirar()
    assert j.lidos == ["Ana", "Carla", "Diogo", "Gabriela", "Hugo", "ana"] and j.numeros == [] and j.b_tirar.cget("state") == "disabled"
    j.v_todas.set(True)
    assert len(j._apurados().nomes) == 6


def test_grupos_equipas_regras_e_amigo_secreto_um_de_cada_vez(mundo):
    """#519."""
    mundo.app._abrir_extra("grupos", mundo.X.Grupos)
    j = mundo.app.w_extras["grupos"]
    saida = []
    j._mostrar = saida.append
    j.usar_lista("Ana\nBruno\nCarla\nDiogo\nana")
    assert "ana" in j.l_lista.cget("text")
    j.sortear()
    assert all(n in saida[-1] for n in ("Ana", "Bruno", "Carla", "Diogo")) and saida[-1].count("\n") == 1
    j.v_modo.set("amigo")
    for nao in ("Bruno", "Carla", "Diogo"):
        j.v_quem.set("Ana")
        j.v_nao.set(nao)
        j.juntar_regra()
    j.sortear()
    assert "Ana" in j.l_estado.cget("text") and not j.pares                          # impossível: explica-se
    j.limpar_regras()
    j.v_quem.set("Ana")
    j.v_nao.set("Bruno")
    j.juntar_regra()
    j.sortear()
    pares = list(j.pares)
    assert sorted(a for _, a in pares) == ["Ana", "Bruno", "Carla", "Diogo"] and all(q != a for q, a in pares)
    assert ("Ana", "Bruno") not in pares and ("Bruno", "Ana") not in pares
    for quem, a in pares:
        assert quem in saida[-1] and a not in saida[-1].replace(quem, "")           # a passagem não mostra o par
        j.ver()
        assert a in saida[-1]
        j.seguinte()
    assert not j.pares and j.b_ver.cget("state") == "disabled"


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
        mundo.resposta = True                                                     # abrir por cima do que mudou pergunta (#490)
        assert j._abrir_ficheiro(str(f))
        mundo.resposta = False
        assert j.pode_fechar()
        j._guardar_pdf(str(tmp_path / "x.pdf"))
        j.v_titulo.set("Outra vez")
        j._guardar_pdf(str(tmp_path / "x.pdf"))                                   # um PDF não se volta a abrir: não conta como guardado
        assert not j.pode_fechar()


# ------------------------------------------------------------------ o que troca o trabalho por outro (#490)
@pytest.mark.parametrize("nome", ["precario", "cartaz"])
def test_abrir_um_ficheiro_por_cima_de_alteracoes_pergunta_primeiro(mundo, tmp_path, nome):
    j = mundo.abrir(nome)
    f = str(j._guardar_ficheiro(str(tmp_path / f"x.{nome}")))
    assert j._abrir_ficheiro(f) and mundo.perguntas == []                          # nada a perder: não pergunta
    EDITAR[nome](j)
    antes = j.estado()
    assert not j._abrir_ficheiro(f) and j.estado() == antes and len(mundo.perguntas) == 1
    mau = tmp_path / f"mau.{nome}"
    mau.write_bytes(b"x")
    assert not j._abrir_ficheiro(str(mau)) and len(mundo.perguntas) == 1           # um ficheiro que não serve não troca nada: nem se pergunta
    mundo.resposta = True
    assert j._abrir_ficheiro(f) and j.estado() != antes and len(mundo.perguntas) == 2


def test_escolher_outra_ocasiao_pergunta_so_se_houver_alteracoes_e_ao_desistir_o_menu_volta(mundo):
    j = mundo.abrir("precario")
    a, b, c = (j._nome_ocasiao(o) for o in j.ocasioes[:3])

    def escolher(nome):
        j.m_ocasiao.set(nome)                                                      # o que o menu a sério faz antes de chamar o comando
        j.m_ocasiao.cget("command")(nome)
    for nome in (a, b, c):                                                         # de ocasião em ocasião, sem mexer em nada
        escolher(nome)
    assert mundo.perguntas == [] and j.pode_fechar()
    j.linhas[0]["nome"] = "Bifana da casa"
    antes = j.estado()
    escolher(a)
    assert len(mundo.perguntas) == 1 and j.estado() == antes and j.m_ocasiao.get() == c
    mundo.resposta = True
    escolher(a)
    assert j.estado() != antes and j.m_ocasiao.get() == a and j.v_ocasiao.get() == j.ocasioes[0].id
    mundo.resposta = False
    assert not j.pode_fechar()                                                     # o que não se trocou (o título, as linhas livres) continua por guardar


# ------------------------------------------------------------------ o que se guarda volta a abrir igual (#447)
def _precario_simples(j):
    j.linhas, j.v_preco, j.v_preco2 = [], {}, {}
    j.v_titulo.set("Festa")
    j.v_meu.set("Bolo")
    j._juntar()


def test_um_precario_que_nao_se_voltava_a_abrir_nao_se_guarda_e_diz_porque(mundo, tmp_path):
    j, f = mundo.abrir("precario"), tmp_path / "x.precario"
    _precario_simples(j)
    j.v_meu.set("Bolo 🎂")
    j._juntar()
    assert j._guardar_ficheiro(str(f)) is None and not f.exists() and "🎂" in j.l_erro.cget("text")
    _precario_simples(j)
    for i in range(12):
        j.v_meu.set(f"Artigo {'abcdefghijkl'[i]}")
        j._juntar()
    j.v_formato.set(j._formatos["A6x4"])                                          # 13 artigos num cartão de 12
    assert j._guardar_ficheiro(str(f)) is None and not f.exists() and "12" in j.l_erro.cget("text")
    assert not j.pode_fechar()


def test_o_precario_guardado_volta_igual(mundo, tmp_path):
    j, f = mundo.abrir("precario"), tmp_path / "x.precario"
    _precario_simples(j)
    j.v_tamanhos.set(True)
    j._precos()
    j.v_rotulo1.set("Extra-grande")                                                # 12 letras: a caixa fica com as 10 que cabem
    assert j.v_rotulo1.get() == "Extra-gran"
    chave = j.linhas[0]["chave"]
    j.v_preco[chave].set("1,505")
    j.v_preco2[chave].set("2")
    antes = j.precario()
    assert (antes.linhas[0].preco, antes.linhas[0].preco2) == (1510, 2000)         # o preço às casas da moeda, como se desenha
    assert j._guardar_ficheiro(str(f)) == f
    j.v_titulo.set("Outra")
    j.v_preco[chave].set("9")
    mundo.resposta = True
    assert j._abrir_ficheiro(str(f)) and j.precario() == antes


def test_um_cartaz_que_nao_se_voltava_a_abrir_nao_se_guarda_e_diz_porque(mundo, tmp_path):
    j, f = mundo.abrir("cartaz"), tmp_path / "x.cartaz"
    for estragar, consertar in ((lambda: j.v_titulo.set(""), lambda: j.v_titulo.set("Festa")),
                                (lambda: j.v_link.set("www.festa.pt"), lambda: j.v_link.set("https://www.festa.pt")),
                                (lambda: (j._mais_item(), j.programa[-1]["hora"].set("21h")), lambda: j.programa[-1]["atividade"].set("Jantar"))):
        estragar()
        assert j._guardar_ficheiro(str(f)) is None and not f.exists() and j.l_erro.cget("text")
        consertar()
    antes = j.cartaz()
    assert j._guardar_ficheiro(str(f)) == f
    j.v_titulo.set("Outro")
    mundo.resposta = True
    assert j._abrir_ficheiro(str(f)) and j.cartaz() == antes


def test_o_pedido_guardado_volta_igual_ou_diz_o_campo_que_nao_serve(mundo, tmp_path, monkeypatch):
    app, f = mundo.app, tmp_path / "x.rifas"
    monkeypatch.setattr(mundo.A.filedialog, "asksaveasfilename", lambda **k: str(f))
    saltar = ", ".join(f"{i * 1_000_000}-{i * 1_000_000 + 9}" for i in range(1, 51))   # 50 intervalos, o máximo do motor
    assert len(saltar) > 400
    app.v_fim.set("99999 ")
    app.v_max.set("1_000")
    app.v_saltar.set(saltar)
    assert app._guardar_pedido() == f
    app._limpar_tudo()
    app.v_saltar.set("7")
    assert app._abrir_pedido(str(f))
    assert (app.v_fim.get(), app.v_max.get(), app.v_saltar.get()) == ("99999", "1000", saltar)
    f.unlink()
    app.v_fim.set("muitos")
    assert app._guardar_pedido() is None and not f.exists() and mundo.avisos == ["«Até» tem de ser um número inteiro."]


# ------------------------------------------------------------------ a fila e o PDFium num só fio (#448)
def _esvaziar(mundo):
    mundo.app.pool.submit(lambda: None).result(timeout=30)                         # o worker é um só: tudo o que se pediu antes acabou
    while not mundo.app.fila.empty():
        mundo.app._ler_fila()


@pytest.mark.parametrize("nome", ["precario", "cartaz"])
def test_guardar_imagem_desenha_no_worker_e_grava_quando_chega_pela_fila(mundo, tmp_path, monkeypatch, nome):
    j, f, fios = mundo.abrir(nome), tmp_path / "x.png", []
    a_serio = mundo.A.core.png_de_pagina
    monkeypatch.setattr(mundo.A.core, "png_de_pagina", lambda *a: fios.append(threading.current_thread()) or a_serio(*a))
    livre = threading.Event()
    mundo.app.pool.submit(livre.wait)                                              # uma geração a correr
    try:
        assert j._guardar_imagem(str(f)) == f
        assert not f.exists() and j.b_imagem.cget("state") == "disabled" and fios == []
    finally:
        livre.set()
    j.destroy()                                                                    # a janela pode fechar-se entretanto
    _esvaziar(mundo)
    assert f.read_bytes().startswith(b"\x89PNG") and fios and threading.main_thread() not in fios and mundo.avisos == []


def test_guardar_imagem_numa_pasta_que_nao_existe_avisa(mundo, tmp_path):
    j = mundo.abrir("cartaz")
    j._guardar_imagem(str(tmp_path / "nao" / "x.png"))
    _esvaziar(mundo)
    assert len(mundo.avisos) == 1 and j.b_imagem.cget("state") == "normal"


def test_um_erro_num_evento_nao_para_a_fila(mundo):
    app = mundo.app
    app._ler_fila()
    antes = app.adiados.count(app._ler_fila)
    app._ev_log = lambda m: open(m)
    app.fila.put(("log", "/segredo/rifa da Ana.pdf"))
    app.fila.put(("prog", 3, 10))
    app._ler_fila()
    assert app.prog == 0.3 and app.fila.empty() and app.adiados.count(app._ler_fila) == antes + 1
    assert len(app.log_linhas) == 1 and "FileNotFoundError" in app.log_linhas[0] and "Ana" not in app.log_linhas[0]


@pytest.mark.parametrize("conteudo", ["[]", "null", "3", '"texto"'])
def test_um_config_que_nao_e_um_objeto_nao_impede_a_app_de_abrir(mundo, conteudo):
    mundo.A.CONFIG.parent.mkdir(parents=True)
    mundo.A.CONFIG.write_text(conteudo, encoding="utf-8")
    app = mundo.A.App()
    assert app.cfg == {} and app.v_fim.get() == "1000"
    app.destroy()


# ------------------------------------------------------------------ calendário: a semana tipo não repete dias (#438)
def test_acrescentar_dia_da_o_proximo_dia_livre_e_desliga_se_com_a_semana_cheia(mundo):
    j = mundo.abrir("calendario")
    while len(j.dias) > 1:
        j._tirar_dia(1)
    j.dias[0]["semana"].set(j._semanas[5])                                         # sábado
    for _ in range(9):
        j._mais_dia()
    assert [j._semanas.index(d["semana"].get()) for d in j.dias] == [5, 6, 0, 1, 2, 3, 4]
    assert j.b_mais_dia.cget("state") == "disabled" and j.calendario().dias
    j._tirar_dia(2)                                                                # sai a segunda: volta a haver lugar, e é o dela
    assert j.b_mais_dia.cget("state") == "normal"
    j._mais_dia()
    assert j._semanas.index(j.dias[-1]["semana"].get()) == 0 and j.b_mais_dia.cget("state") == "disabled"
    j.dias[0]["data"].set("2027-07-10")                                            # com datas cabem até 14
    assert j.b_mais_dia.cget("state") == "normal"
    for _ in range(9):
        j._mais_dia()
    assert len(j.dias) == 14 and j.b_mais_dia.cget("state") == "disabled"


# ------------------------------------------------------------------ numerar por pilha (#498)
def test_a_ordem_dos_numeros_vai_no_pedido_e_um_ficheiro_antigo_e_folha_a_folha(mundo, tmp_path, monkeypatch):
    app, f = mundo.app, tmp_path / "x.rifas"
    monkeypatch.setattr(mundo.A.filedialog, "asksaveasfilename", lambda **k: str(f))
    app._abrir_extra("opcoes", mundo.X.Opcoes)                                      # a janela constroi-se com as duas ordens
    assert app._trabalho().por_pilha is False and app._guardar_pedido() == f
    antigo = tmp_path / "antigo.rifas"
    antigo.write_text(f.read_text(encoding="utf-8").replace('"por_pilha": false,', ""), encoding="utf-8")
    assert "por_pilha" not in antigo.read_text(encoding="utf-8")
    app.v_por_pilha.set(True)
    assert app._trabalho().por_pilha is True and app._guardar_pedido() == f
    app._limpar_tudo()
    assert app.v_por_pilha.get() is False
    assert app._abrir_pedido(str(f)) and app.v_por_pilha.get() is True
    assert app._abrir_pedido(str(antigo)) and app.v_por_pilha.get() is False


@pytest.mark.parametrize("guardada", [True, False, None])                          # None: um guardado anterior a esta opcao
def test_a_ordem_dos_numeros_vai_num_guardado_e_um_antigo_e_folha_a_folha(mundo, guardada):
    app, armazem = mundo.app, mundo.A.core.guardados_armazem
    campos = app._campos_do_pedido() | {"por_pilha": guardada}
    if guardada is None:
        del campos["por_pilha"]
    app.v_por_pilha.set(True)
    app._usar_guardado(armazem.de_pedido("R", campos, "", "", 1))
    assert app.v_por_pilha.get() is bool(guardada)


# ------------------------------------------------------------------ de quanto em quanto e sufixo (#503)
def test_o_passo_e_o_sufixo_vao_no_pedido_no_resumo_e_nos_ficheiros_antigos_nao_ficam(mundo, tmp_path, monkeypatch):
    app, f, armazem = mundo.app, tmp_path / "x.rifas", mundo.A.core.guardados_armazem
    monkeypatch.setattr(mundo.A.filedialog, "asksaveasfilename", lambda **k: str(f))
    app._abrir_extra("opcoes", mundo.X.Opcoes)
    assert (app._trabalho().passo, app._trabalho().sufixo) == (1, "")
    antigo = armazem.de_pedido("velho", {k: v for k, v in app._campos_do_pedido().items() if k not in ("passo", "sufixo")}, "", "", 1)
    app.v_fim.set("100"); app.v_passo.set("2"); app.v_sufixo.set("-A")                 # noqa: E702
    assert (app._trabalho().passo, app._trabalho().sufixo) == (2, "-A") and "0099-A" in app.l_resumo.cget("text")
    assert app._bilhetes_do_pedido()[1][-1] == ("", "0099-A")
    assert app._guardar_pedido() == f
    novo = armazem.de_pedido("novo", app._campos_do_pedido(), "", "", 1)
    app._limpar_tudo()
    assert (app.v_passo.get(), app.v_sufixo.get()) == ("1", "")
    assert app._abrir_pedido(str(f)) and (app.v_passo.get(), app.v_sufixo.get()) == ("2", "-A")
    app._usar_guardado(antigo)
    assert (app.v_passo.get(), app.v_sufixo.get()) == ("1", "")
    app._usar_guardado(novo)
    assert (app.v_passo.get(), app.v_sufixo.get()) == ("2", "-A")


def test_o_texto_do_verso_escreve_se_na_janela_e_vai_no_pedido_e_nos_guardados(mundo, tmp_path, monkeypatch):
    app, f, armazem = mundo.app, tmp_path / "x.rifas", mundo.A.core.guardados_armazem
    monkeypatch.setattr(mundo.A.filedialog, "asksaveasfilename", lambda **k: str(f))
    app._abrir_extra("opcoes", mundo.X.Opcoes)
    j = app.w_extras["opcoes"]
    antigo = armazem.de_pedido("velho", {k: v for k, v in app._campos_do_pedido().items() if k != "verso"}, "", "", 1)
    escrito = "Prémios até 31/1\nContacto: 912 345 678"
    j.verso.get = lambda *a: escrito                                                   # como a CTkTextbox (o Tk falso nao tem texto)
    j._verso_escrito()
    assert app._trabalho().verso == escrito and "frente e verso" in app.l_resumo.cget("text")
    assert app._guardar_pedido() == f
    novo = armazem.de_pedido("novo", app._campos_do_pedido(), "", "", 1)
    app._limpar_tudo()
    assert app.v_verso.get() == ""
    assert app._abrir_pedido(str(f)) and app.v_verso.get() == escrito
    app._usar_guardado(antigo)
    assert app.v_verso.get() == ""
    app._usar_guardado(novo)
    assert app.v_verso.get() == escrito
    app.v_verso.set("Olá 🎉 912345678")
    assert "🎉" in app.l_resumo.cget("text") and "912345678" not in app.l_resumo.cget("text")


# ------------------------------------------------------------------ um texto diferente em cada bilhete (#507)
def test_a_lista_de_nomes_vai_no_trabalho_avisa_e_nunca_se_guarda(mundo, tmp_path, monkeypatch):
    app, f = mundo.app, tmp_path / "x.rifas"
    monkeypatch.setattr(mundo.A.filedialog, "asksaveasfilename", lambda **k: str(f))
    lista = tmp_path / "convidados.csv"
    lista.write_bytes("Mesa;Nome\n1;Zulmira\n2;João\n3;\n".encode("cp1252"))                # como o Excel grava
    app._abrir_extra("opcoes", mundo.X.Opcoes)
    j = app.w_extras["opcoes"]
    app.v_fim.set("3")
    j._abrir_textos(str(lista))
    tx = app._trabalho().textos
    assert tx.linhas == ((2, "Zulmira"), (3, "João"), (4, "")) and (tx.x, tx.y, tx.tamanho) == (50, 50, 14)
    assert "3" in j.l_textos.cget("text") and "Sem texto" in j.l_textos.cget("text") and "Linhas:" not in app.l_resumo.cget("text")
    app.v_fim.set("10")
    assert "Bilhetes que saem sem texto: 7." in app.l_resumo.cget("text")
    app.v_textos_x.set("80"); app.v_textos_tam.set("9")                               # noqa: E702
    assert (app._trabalho().textos.x, app._trabalho().textos.tamanho) == (80, 9)
    app.v_textos_y.set("x")
    assert "de cima para baixo" in app.l_resumo.cget("text")
    app.v_textos_y.set("")
    j._coluna_dos_textos("Mesa")
    assert app._trabalho().textos.linhas[0] == (2, "1")
    j.v_cabecalho.set(False)
    j._cabecalho_dos_textos()
    assert app._trabalho().textos.linhas[0] == (1, "Mesa")
    j._coluna_dos_textos("Coluna 2: Nome")
    app._guardar_config()
    assert app._guardar_pedido() == f
    escrito = "".join(x.read_text(encoding="utf-8", errors="replace") for x in tmp_path.rglob("*") if x.is_file() and x != lista)
    assert escrito and "Zulmira" not in escrito and "convidados" not in escrito and "textos" not in escrito
    (tmp_path / "mau.csv").write_bytes(b'a;b\n"x')
    j._abrir_textos(str(tmp_path / "mau.csv"))
    assert len(mundo.avisos) == 1 and app.textos is not None                            # uma lista estragada nao tira a que la estava
    app._limpar_tudo()
    assert app.textos is None and app._trabalho().textos is None and app.v_textos_x.get() == "" and j.l_textos.cget("text") == "—"


def test_a_folha_picotada_vai_na_config_no_pedido_e_nos_guardados_e_a_pagina_de_teste_grava_se(mundo, tmp_path, monkeypatch):
    app, f, armazem = mundo.app, tmp_path / "teste.pdf", mundo.A.core.guardados_armazem
    monkeypatch.setattr(mundo.A.filedialog, "asksaveasfilename", lambda **k: str(f))
    antigo = armazem.de_pedido("velho", {k: v for k, v in app._campos_do_pedido().items() if k != "picotada"}, "", "", 1)
    assert app._folha_de_teste() is None and len(mundo.avisos) == 1                      # sem formato escolhido avisa e nao grava
    app.v_picotada.set("a4-85x54")
    app.v_desvio_x.set("1,5")
    assert app._folha_de_teste() == f and f.read_bytes().startswith(b"%PDF")
    novo = armazem.de_pedido("novo", app._campos_do_pedido(), "", "", 1)
    app._limpar_tudo()
    assert app.v_desvio_x.get() == "1,5"                                               # o desvio e da impressora: fica
    app._usar_guardado(novo)
    assert app.v_picotada.get() == "a4-85x54" and app.v_desvio_x.get() == "1,5"
    app._usar_guardado(antigo)
    assert app.v_picotada.get() == ""
    app.v_desvio_x.set("99")
    app.v_picotada.set("a4-85x54")
    assert app._folha_de_teste() is None and "-10" in mundo.avisos[-1]


def test_o_sorteio_da_app_ja_vem_com_o_passo_da_rifa(mundo):
    app = mundo.app
    app.v_fim.set("9"); app.v_passo.set("4")                                           # noqa: E702
    app._abrir_extra("sorteio", mundo.X.Sorteio)
    j = app.w_extras["sorteio"]
    j.v_semente.set("lotaria"); j.v_quantos.set("3")                                   # noqa: E702
    assert j.v_passo.get() == "4" and sorted(j.sortear()) == [1, 5, 9]
    j.v_passo.set("0")
    assert j.numeros == [] and j.sortear() is None and "1000" in j.l_estado.cget("text")


# ------------------------------------------------------------------ os meus guardados (#266)
def _guardados(mundo):
    mundo.app._abrir_extra("guardados", mundo.X.Guardados)
    return mundo.app.w_extras["guardados"]


def _analisar_ate_ao_fim(mundo):
    mundo.app.pool.submit(lambda: None).result(timeout=60)
    while not mundo.app.fila.empty():
        mundo.app._ler_fila()


def test_guardar_e_usar_repoe_as_opcoes_o_modelo_e_os_algarismos(mundo, tmp_path, fx):
    app, modelo, algarismos = mundo.app, str(fx("template_exemplo_1_rifa.pdf")), str(fx("digitos_exemplo.png"))
    app.v_template.set(modelo)
    app.v_alg.set(algarismos)
    app._analisar()
    _analisar_ate_ao_fim(mundo)
    app.v_fim.set("500 ")
    app.v_digitos.set("6")                                                         # não os do modelo: ao repor não podem voltar a 4
    app.v_porfolha.set("3")
    app.v_prefixos.set("A-, B-")
    app.v_cor_serie.set(True)
    j = _guardados(mundo)
    j.v_nome.set(" Rifa de Natal ")
    assert j.guardar() and [g.nome for g in j.lista] == ["Rifa de Natal"]
    j.destroy()
    app._limpar_tudo()
    app.v_saida.set(str(tmp_path))
    app.v_marcas.set(True)
    j = _guardados(mundo)
    j.usar(j.lista[0])
    _analisar_ate_ao_fim(mundo)
    assert not j.winfo_exists() and app.prep is not None and mundo.avisos == []
    assert (app.v_template.get(), app.v_alg.get(), app.v_saida.get()) == (modelo, algarismos, str(tmp_path))
    assert (app.v_fim.get(), app.v_digitos.get(), app.v_porfolha.get(), app.v_prefixos.get()) == ("500", "6", "3", "A-, B-")
    assert app.v_cor_serie.get() is True and app.v_marcas.get() is False


def test_um_modelo_da_galeria_guarda_se_numa_copia_que_sai_com_o_ultimo_guardado_que_a_usa(mundo):
    app, galeria = mundo.app, mundo.A.core.galeria
    app.usar_galeria("natal", galeria.criar_template("natal", galeria.Textos("Rifa", "", (), "")), galeria.criar_algarismos())
    j = _guardados(mundo)
    for nome in ("A", "B"):
        j.v_nome.set(nome)
        assert j.guardar()
    copias = list((app.pasta_dados / "guardados").iterdir())
    app._limpar_tudo()                                                             # a pasta temporária da galeria desaparece
    assert len(copias) == 2 and all(f.is_file() for f in copias)
    mundo.resposta = True
    assert j.apagar(j.lista[0]) and all(f.is_file() for f in copias)               # ainda há outro a usá-las
    j.usar(j.lista[0])
    _analisar_ate_ao_fim(mundo)
    assert app.prep is not None and app.v_template.get() in map(str, copias)
    app._limpar_tudo()
    j = _guardados(mundo)
    assert j.apagar(j.lista[0]) and j.lista == [] and not any(f.exists() for f in copias)


def test_apagar_e_substituir_perguntam_e_nunca_apagam_os_ficheiros_da_pessoa(mundo, tmp_path):
    app, modelo = mundo.app, tmp_path / "modelo.pdf"
    modelo.write_bytes(b"%PDF-")
    app.v_template.set(str(modelo))
    j = _guardados(mundo)
    j.v_nome.set("A")
    assert j.guardar()
    app.v_template.set("")
    app.v_fim.set("77")
    assert not j.guardar() and not j.apagar(j.lista[0]) and len(mundo.perguntas) == 2 and j.lista[0].guardado.fim == "1000"
    mundo.resposta = True
    assert j.guardar() and len(j.lista) == 1 and j.lista[0].guardado.fim == "77"
    assert j.apagar(j.lista[0]) and j.lista == [] and modelo.is_file()


def test_mudar_o_nome_e_os_erros_ficam_escritos_na_janela(mundo):
    j = _guardados(mundo)
    assert not j.guardar() and "60" in j.l_estado.cget("text")                     # sem nome
    for nome in ("A", "B"):
        j.v_nome.set(nome)
        j.guardar()
    j._mudar_nome("A")
    j.v_novo.set("Rifa da escola")
    assert j.renomear() and {g.nome for g in j.lista} == {"Rifa da escola", "B"} and j.a_renomear == ""
    j._mudar_nome("B")
    j.v_novo.set("Rifa da escola")
    assert not j.renomear() and len(j.lista) == 2 and len(mundo.perguntas) == 1    # já há um: pergunta, e «Não» não mexe em nada
    mundo.resposta = True
    assert j.renomear() and [g.nome for g in j.lista] == ["Rifa da escola"]
    mundo.app.v_fim.set("muitos")
    j.v_nome.set("C")
    assert not j.guardar() and "«Até»" in j.l_estado.cget("text") and len(j.lista) == 1


def test_um_guardado_sem_ficheiros_avisa_e_durante_uma_geracao_nao_se_usa(mundo):
    j = _guardados(mundo)
    j.v_nome.set("A")
    j.guardar()
    mundo.app.a_gerar = True
    j.usar(j.lista[0])
    assert j.winfo_exists()
    mundo.app.a_gerar = False
    j.usar(j.lista[0])
    assert not j.winfo_exists() and len(mundo.avisos) == 1


# ------------------------------------------------------------------ crachás, certificados e marcadores (#514)
def test_a_janela_dos_crachas_guarda_o_pdf_da_lista_e_pergunta_antes_de_a_perder(mundo, monkeypatch, tmp_path):
    mundo.app._abrir_extra("crachas", mundo.X.Crachas)
    j = mundo.app.w_extras["crachas"]
    texto = ["Ana Sá\nRui"]
    monkeypatch.setattr(j.nomes, "get", lambda *_: texto[0], raising=False)          # a caixa de várias linhas a fingir não guarda texto
    j.protocolos["WM_DELETE_WINDOW"]()
    assert j.winfo_exists() and len(mundo.perguntas) == 1                            # a lista por guardar não se perde sem perguntar
    destino = j._guardar_pdf(str(tmp_path / "crachas.pdf"))
    assert destino.read_bytes().startswith(b"%PDF")
    texto[0] = "Ana\nשלום"
    assert j._guardar_pdf(str(tmp_path / "nao.pdf")) is None and "2" in j.l_erro.cget("text") and "שלום" not in j.l_erro.cget("text")
    mundo.resposta = True
    j.protocolos["WM_DELETE_WINDOW"]()
    assert not j.winfo_exists()


# ------------------------------------------------------------------ folhas de organização (#515)
def test_a_janela_das_folhas_guarda_o_pdf_e_a_folha_em_branco(mundo, tmp_path):
    from core import organizacao
    mundo.app._abrir_extra("organizacao", mundo.X.Organizacao)
    j = mundo.app.w_extras["organizacao"]
    assert j.folha().linhas[0][0] == "Bar"                                            # começa com as linhas de exemplo
    j.celulas[0][1].set("Nome Inventado")
    j.protocolos["WM_DELETE_WINDOW"]()
    assert j.winfo_exists() and len(mundo.perguntas) == 1                             # o que se escreveu não se perde sem perguntar
    destino = j._guardar_pdf(str(tmp_path / "presencas.pdf"))
    assert destino.read_bytes() == organizacao.criar_pdf(j.folha(), j.lingua)
    assert j._guardar_pdf(str(tmp_path / "branco.pdf"), em_branco=True).read_bytes() == organizacao.criar_pdf(j.folha(True), j.lingua)
    j.v_tipo.set("tarefas")
    assert j.folha().tipo == "tarefas" and j.folha().linhas[0][0] == "Pedir a licença à câmara"
    j.v_tipo.set("presencas")
    assert j.folha().linhas[0][1] == "Nome Inventado"                                  # cada folha guarda o que se lhe escreveu
    j._acrescentar()
    j._tirar(0)
    j.celulas[0][0].set("שלום")
    assert j._guardar_pdf(str(tmp_path / "nao.pdf")) is None and "שלום" not in j.l_erro.cget("text")


# ------------------------------------------------------------------ cartões de bingo (#513)
def test_a_janela_do_bingo_guarda_o_pdf_com_o_codigo_que_mostra(mundo, monkeypatch, tmp_path):
    from core import bingo
    mundo.app._abrir_extra("bingo", mundo.X.Bingo)
    j = mundo.app.w_extras["bingo"]
    texto = [""]
    monkeypatch.setattr(j.palavras, "get", lambda *_: texto[0], raising=False)       # a caixa de várias linhas a fingir não guarda texto
    antes = j.pedido().codigo
    destino = j._guardar_pdf(str(tmp_path / "bingo.pdf"))
    assert destino.read_bytes() == bingo.criar_pdf(j.pedido(), j.lingua) and j.pedido().codigo == antes
    j._outros()
    assert j.pedido().codigo != antes
    j.v_quantos.set("muitos")
    assert j._guardar_pdf(str(tmp_path / "nao.pdf")) is None and "600" in j.l_erro.cget("text")
    j.v_quantos.set("2")
    j.v_tipo.set("palavras")
    j.v_tamanho.set("3 × 3")
    texto[0] = "\n".join("abcdefghij")
    assert j._guardar_pdf(str(tmp_path / "palavras.pdf")).read_bytes().startswith(b"%PDF")


# ------------------------------------------------------------------ o cartaz: imagens para o telemóvel e agenda (#517)
def test_o_cartaz_da_janela_guarda_a_imagem_e_o_ics(mundo, tmp_path, monkeypatch):
    from PIL import Image
    j = mundo.abrir("cartaz")
    assert j._guardar_agenda(str(tmp_path / "sem.ics")) is None and not (tmp_path / "sem.ics").exists()     # falta o dia
    j.v_data.set("2027-07-10")
    j.v_hora_inicio.set("19:00")
    assert j._guardar_agenda(str(tmp_path / "festa.ics")) == tmp_path / "festa.ics"
    assert b"BEGIN:VEVENT" in (tmp_path / "festa.ics").read_bytes() and j.dicionario()["data"] == "2027-07-10"
    pedidos = []
    monkeypatch.setattr(j, "_desenhar_png", lambda nome, onde, pdf, dpi=150: pedidos.append((pdf, dpi)))
    for forma, medidas in (("quadrada", (1080, 1080)), ("vertical", (1080, 1920))):
        j._guardar_telemovel(forma, str(tmp_path / f"{forma}.png"))
        pdf, dpi = pedidos[-1]
        assert Image.open(io.BytesIO(core.png_de_pagina(pdf, dpi))).size == medidas
