"""Testa a interface real das funcionalidades «Extras» da app Windows (v2.4; o editor de templates é da 2.5): séries/cor/logótipo/marcas de corte, galeria, editor, sorteio e
exportar a lista. Abre a janela de verdade (precisa de ecrã) e comanda-a como um utilizador; sai com código 1 se algo falhar.

Uso: python testes/teste_extras.py <pasta_saida>     (capturas de ecrã em <pasta_saida>; usa os exemplos de app/exemplos)
A lógica por baixo (séries, CSV, sorteio, logótipo) tem os testes sem janela em ..\\tests (pytest); aqui verifica-se a ligação à interface.
"""
import sys
import tempfile
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import ambiente  # noqa: F401,E402  (poe ..\src no sys.path)
sys.setswitchinterval(0.0005)
from tkinter import filedialog, messagebox

mensagens: list = []
messagebox.showwarning = messagebox.showerror = lambda *a, **k: mensagens.append(str(a[1]).replace("\n", " / ")[:120])
messagebox.askyesno = lambda *a, **k: True
from PIL import Image, ImageGrab

import app as A
import extras
import core
from core import galeria, i18n

SAIDA = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(tempfile.mkdtemp(prefix="teste-extras-"))
SAIDA.mkdir(parents=True, exist_ok=True)
falhas: list = []


def ok(cond, msg: str) -> None:
    print(("ok    " if cond else "FALHA ") + msg)
    if not cond:
        falhas.append(msg)


a = A.App(usar_config=False)
a.geometry("1240x880+30+10")


def pump(seg: float, ate=None) -> None:
    t0 = time.time()
    while time.time() - t0 < seg:
        a.update()
        time.sleep(0.03)
        if ate and ate():
            break


def foto(janela, nome: str) -> None:
    janela.update()
    x, y, w, h = janela.winfo_rootx(), janela.winfo_rooty(), janela.winfo_width(), janela.winfo_height()
    ImageGrab.grab(bbox=(x, y, x + w, y + h)).save(SAIDA / nome)


pump(0.5)
i18n.definir("pt")

# --- exportar a lista sem template, com series e saltos (os campos da janela principal + as opcoes)
a.v_inicio.set("1"); a.v_fim.set("6"); a.v_digitos.set("3"); a.v_nome.set("Rifa de Natal")
a.v_prefixos.set("A-, B-"); a.v_saltar.set("2-3")
destino = SAIDA / "lista.csv"
filedialog.asksaveasfilename = lambda **k: str(destino)
r = a._exportar_csv()
ok(r == destino and destino.exists(), "exportar CSV escreve o ficheiro escolhido")
linhas = destino.read_bytes().decode("utf-8-sig").split("\r\n")
ok(linhas[0] == "Série;Número;Nome;Contacto;Pago" and linhas[1:4] == ["A;A-001;;;", "A;A-004;;;", "A;A-005;;;"] and "B;B-006;;;" in linhas,
   f"CSV com series e numeros saltados ({linhas[:3]})")
destino2 = SAIDA / "controlo.pdf"
filedialog.asksaveasfilename = lambda **k: str(destino2)
ok(a._exportar_folha() == destino2 and destino2.read_bytes().startswith(b"%PDF"), "folha de controlo em PDF")
destino3 = SAIDA / "entrega.pdf"
filedialog.asksaveasfilename = lambda **k: str(destino3)
a._abrir_extra("entrega", extras.FolhaDeEntrega)
pump(0.5)
ok(a.w_extras["entrega"].v_por_bloco.get() == "10", "a janela da folha de entrega começa em 10 bilhetes por bloco")
ok(a._exportar_entrega("2") == destino3 and destino3.read_bytes().startswith(b"%PDF"), "folha de entrega em PDF")
mensagens.clear()
ok(a._exportar_entrega("0") is None and mensagens, "bilhetes por bloco inválidos avisam e não escrevem")
a.w_extras["entrega"].destroy()
a.v_fim.set("1")
a.v_inicio.set("5")
mensagens.clear()
ok(a._exportar_csv() is None and mensagens, "intervalo invalido avisa e nao escreve")
a.v_inicio.set("1"); a.v_fim.set("20")

# --- guardar e abrir o pedido (2.6): um ficheiro .rifas com os campos; abrir repoe-os, e um ficheiro alheio avisa
a.v_inicio.set("10"); a.v_fim.set("99"); a.v_digitos.set("3"); a.v_max.set("150"); a.v_nome.set("Rifa de Natal")
a.v_prefixos.set("A-, B-"); a.v_saltar.set("13"); a.v_cor_serie.set(True); a.v_marcas.set(True); a.v_por_pilha.set(True); a.v_cor_numeros.set("#c2410c"); a._set_modo("unico")
a.v_passo.set("2"); a.v_sufixo.set("/X"); a.v_verso.set("Regras\nContacto")
pedido = SAIDA / "pedido.rifas"
filedialog.asksaveasfilename = lambda **k: str(pedido)
ok(a._guardar_pedido() == pedido and pedido.read_bytes().startswith(b"{"), "«Guardar pedido» escreve o ficheiro .rifas")
ok(b"Users" not in pedido.read_bytes() and b"template" not in pedido.read_bytes(), "o ficheiro não leva caminhos nem template")
a.v_inicio.set("1"); a.v_fim.set("5"); a.v_nome.set(""); a.e_nome.delete(0, "end"); a.v_prefixos.set(""); a.v_saltar.set(""); a.v_cor_serie.set(False)
a.v_marcas.set(False); a.v_por_pilha.set(False); a.v_cor_numeros.set(""); a._set_modo("varios")
a.v_passo.set("1"); a.v_sufixo.set(""); a.v_verso.set("")
ok(a._abrir_pedido(str(pedido)), "«Abrir pedido» lê o ficheiro")
ok((a.v_inicio.get(), a.v_fim.get(), a.v_digitos.get(), a.v_max.get(), a.v_nome.get(), a.e_nome.get()) == ("10", "99", "3", "150", "Rifa de Natal", "Rifa de Natal")
   and a.v_prefixos.get() == "A-, B-" and a.v_saltar.get() == "13" and a.v_cor_serie.get() and a.v_marcas.get() and a.v_por_pilha.get() and (a.v_passo.get(), a.v_sufixo.get()) == ("2", "/X") and a.v_verso.get() == "Regras\nContacto" and a.v_cor_numeros.get() == "#c2410c" and a.modo == "unico",
   "abrir repõe os números, o nome, as séries, as cores, as marcas, a ordem e o modo")
lixo = SAIDA / "lixo.rifas"
lixo.write_bytes(b"isto nao e um pedido")
mensagens.clear()
ok(not a._abrir_pedido(str(lixo)) and mensagens and a.v_fim.get() == "99", "um ficheiro alheio avisa e não mexe nos campos")
a.v_inicio.set("1"); a.v_fim.set("20"); a.v_digitos.set("4"); a.v_max.set("300"); a.v_nome.set(""); a.e_nome.delete(0, "end")
a.v_prefixos.set(""); a.v_saltar.set(""); a.v_cor_serie.set(False); a.v_marcas.set(False); a.v_por_pilha.set(False); a.v_cor_numeros.set(""); a._set_modo("varios")
a.v_passo.set("1"); a.v_sufixo.set(""); a.v_verso.set("")

# --- um texto em cada bilhete (#507): abrir o CSV, mudar de coluna e de cabecalho, limpar
convidados = SAIDA / "convidados.csv"
convidados.write_bytes("Mesa;Nome\n1;Ana Exemplo\n2;João Modelo\n".encode("cp1252"))
a._abrir_extra("opcoes", extras.Opcoes)
j = a.w_extras["opcoes"]
a.v_inicio.set("1"); a.v_fim.set("2")
j._abrir_textos(str(convidados)); a.update()
ok(a.textos[1] == 1 and j.m_textos.get() == "Nome" and [x for _, x in a._trabalho().textos.linhas] == ["Ana Exemplo", "João Modelo"], "a lista abre-se na coluna dos nomes")
j.v_cabecalho.set(False); j._cabecalho_dos_textos(); a.update()
ok(len(a._trabalho().textos.linhas) == 3 and "3" in a.l_resumo.cget("text"), "sem cabeçalho ha mais uma linha, e o resumo avisa")
j._retirar_textos(); a.update()
ok(a._trabalho().textos is None and j.l_textos.cget("text") == "—", "retirar a lista")
j.destroy()
a.v_fim.set("20")

# --- folha ja picotada (#505): a lista, o desvio e a pagina de teste
teste = SAIDA / "teste.pdf"
filedialog.asksaveasfilename = lambda **k: str(teste)
a.v_picotada.set("a4-85x54"); a.v_desvio_x.set("1,5")
ok(a._folha_de_teste() == teste and teste.read_bytes().startswith(b"%PDF"), "«Página de teste» escreve o PDF da folha picotada")
a.v_picotada.set(""); a.v_desvio_x.set("")

# --- codigo de barras (#506): a caixa das etiquetas numeradas so aparece onde cabe, e o pedido leva-o
a._abrir_extra("numeradas", extras.EtiquetasNumeradas)
pump(2.0)
en = a.w_extras["numeradas"]
ok(en.cb_barras.winfo_ismapped(), "nas etiquetas onde cabe oferece-se o código de barras")
en.v_barras.set(True); en._usar()
pump(3.0)
ok(a.v_barras.get() and a._trabalho().barras, "«Usar estas etiquetas» liga o código de barras no pedido")
a.v_barras.set(False)

# --- pulseira de papel (#516): a dica aparece com o formato e o pedido usa-o
a._abrir_extra("numeradas", extras.EtiquetasNumeradas)
pu = a.w_extras["numeradas"]
rotulo = next(r for r, k in pu.rotulos.items() if k == "pulseira")
pu.m_formato.set(rotulo); pu._mudar_formato(rotulo)
pump(1.5)
ok(pu.l_pulseira.winfo_ismapped() and pu.numerada().formato == "pulseira", "a pulseira mostra a dica da ponta da cola")
pu.destroy()

# --- janela das opcoes
a._abrir_extra("opcoes", extras.Opcoes)
pump(0.6)
op = a.w_extras["opcoes"]
foto(op, "opcoes.png")
a.v_cor_numeros.set("#C9183A")
pump(0.1)
ok(op.amostra.cget("fg_color") == "#c9183a", "a amostra da cor acompanha o campo")
op.destroy()

# --- galeria: pre-visualiza no worker e «Usar» cria o template e os algarismos
a._abrir_extra("galeria", extras.Galeria)
g = a.w_extras["galeria"]
g.v["titulo"].set("Rifa de Natal")
g.v["organizacao"].set("Associação Exemplo")
g.v["p1"].set("1.º Prémio: Cabaz")
pump(6, lambda: g._foto is not None and g.token >= 1 and not g._espera and g.previa.cget("text") == "")
foto(g, "galeria.png")
ok(g._foto is not None, "a galeria mostra a pre-visualizacao")
g.v["titulo"].set("हिन्दी")
pump(3, lambda: g.l_erro.cget("text") != "")
ok(g.l_erro.cget("text") != "", "texto que nenhuma letra tem (hindi) mostra um aviso em vez de uma imagem")
for titulo in ("Κλήρωση Ω", "Лотерея", "Bốc thăm", "抽奖 São", "抽選会", "추첨"):                       # 2.7: grego, cirilico, vietnamita, chines, japones e coreano
    g.v["titulo"].set(titulo)
    pump(3, lambda: g.l_erro.cget("text") == "" and g._foto is not None and not g._espera)
    ok(g.l_erro.cget("text") == "", f"a galeria aceita «{titulo}» (2.7)")
g.v["titulo"].set("Rifa de Natal")
g.v["preco"].set("0001")
pump(3, lambda: g.l_erro.cget("text") != "")
ok(g.l_erro.cget("text") != "", "um preço igual ao número do bilhete mostra um aviso (#350)")
g.v["preco"].set("2 €")
pump(3, lambda: g.l_erro.cget("text") == "")
ok(g.l_erro.cget("text") == "" and g._textos().preco == "2 €", "o preço do bilhete entra na rifa (#350)")
g.v["autorizacao"].set("12/2026")
pump(3, lambda: not g._espera)
ok(g.l_erro.cget("text") == "" and g._textos().autorizacao == "12/2026", "o número da autorização entra na rifa (#370)")
ok(g._n_premios() == 3 and sum(1 for e in g.e_premios if e.winfo_manager()) == 3, "a galeria começa com 3 premios (o minimo)")
g.v_n.set("10")
g._mostrar_premios()
for i in range(1, 11):
    g.v[f"p{i}"].set(f"{i}.º Prémio: Cabaz")
pump(6, lambda: g._foto is not None and not g._espera and g.l_erro.cget("text") == "")
ok(sum(1 for e in g.e_premios if e.winfo_manager()) == 10 and len(g._textos().premios) == 10, "escolhendo 10, as 10 caixas aparecem e os 10 premios entram na rifa")
g.v_n.set("4")
g._mostrar_premios()
ok(len(g._textos().premios) == 4, "voltando a 4, so os 4 primeiros premios contam")
pump(1.5)
g.menu_tamanho.set(galeria.TAMANHOS[2].rotulo())
g._agendar(0)
pump(6, lambda: not g._espera and g._foto is not None)
ok(g._tamanho() == "pequeno" and g.l_erro.cget("text") == "", "o tamanho escolhido (10 por folha) entra na rifa (#368)")
g.menu_tamanho.set(galeria.TAMANHOS[0].rotulo())
print('pendentes no worker:', a.pool._work_queue.qsize(), 'token', g.token)
g._usar()
t0 = time.time()
pump(40, lambda: a.prep is not None)
print(f'(template analisado em {time.time() - t0:.1f} s)')
ok(a.prep is not None and a.prep.info.n_campos == 1, "«Usar este template» deixa o template analisado (1 rifa com talao)")
ok(not g.winfo_exists() if hasattr(g, "winfo_exists") else True, "a janela da galeria fecha")
ok(Path(a.v_template.get()).exists() and Path(a.v_alg.get()).exists(), "template e algarismos criados")
pasta_galeria = a._pasta_galeria

# --- preçário: a janela pre-visualiza no worker, os precos entram, a moeda muda, guarda PDF/imagem/ficheiro e volta a abrir o ficheiro
a._abrir_extra("precario", extras.Precario)
pr = a.w_extras["precario"]
pump(8, lambda: pr._foto is not None and not pr._espera and pr.previa.cget("text") == "")
foto(pr, "precario.png")
ok(pr._foto is not None and len(pr.linhas) >= 5, "o preçário abre com a ocasião da época e mostra a pre-visualizacao")
ok(pr.v_titulo.get() != "" and pr.v_ocasiao.get() in extras.precario_catalogo.OCASIOES, "o titulo e a ocasião vem da época")
pr._escolher_ocasiao(pr._nome_ocasiao(extras.precario_catalogo.OCASIOES["festa_popular"]))
ok(pr.v_titulo.get() == "Festa popular" and pr.v_desenho.get() == "arraial" and any(ln["artigo"] == "agua" for ln in pr.linhas), "escolher a ocasião muda o titulo, o desenho e os artigos")
pr.v_artigo["sumo"].set(True)
pr._alternar("sumo")
ok(any(ln["artigo"] == "sumo" for ln in pr.linhas) and "sumo" in pr.v_preco, "marcar um artigo acrescenta a sua linha de preço")
pr.v_preco["agua"].set("1,5")
pr.v_preco["sumo"].set("2")
pr.v_meu.set("Bolo da avó")
pr._juntar()
ok(any(ln["nome"] == "Bolo da avó" for ln in pr.linhas), "«+» acrescenta um artigo meu")
p = pr.precario()
ok(p.moeda.codigo == "EUR" and [ln.preco for ln in p.linhas if ln.artigo in ("agua", "sumo")] == [1500, 2000], "os precos escritos na lingua leem-se (1,5 → 1500) e a moeda é a do país da lingua")
pr.m_moeda.set("BRL (R$)")
pr.v_inventada.set(True)
pr.v_inv_nome.set("fichas")
pr.v_inv_casas.set("0")
pump(4, lambda: not pr._espera and pr.l_erro.cget("text") == "")
p = pr.precario()
ok(isinstance(p.moeda, extras.moeda.MoedaInventada) and p.moeda.nome == "fichas", "a moeda inventada ganha à da lista quando tem nome")
pr.v_inventada.set(False)
pr.v_preco["agua"].set("abc")
pump(2, lambda: pr.l_erro.cget("text") != "")
ok(pr.l_erro.cget("text") != "", "um preço que não se lê mostra um aviso")
pr.v_preco["agua"].set("1,5")
pump(8, lambda: pr._foto is not None and not pr._espera and pr.l_erro.cget("text") == "")
ok(pr.l_erro.cget("text") == "", "corrigido o preço, o aviso desaparece")
pr.v_titulo.set("हिन्दी")
pump(4, lambda: pr.l_erro.cget("text") != "")
ok(pr.l_erro.cget("text") != "", "um título que o PDF não escreve (hindi) mostra um aviso em vez de uma imagem estragada")
pr.v_titulo.set("Festa da escola")
pump(6, lambda: not pr._espera and pr.l_erro.cget("text") == "")
tmp = Path(tempfile.mkdtemp(prefix="precario-"))
pdf = pr._guardar_pdf(str(tmp / "p.pdf"))
png = pr._guardar_imagem(str(tmp / "p.png"))
ok(str(pr.b_imagem.cget("state")) == "disabled" and not png.exists(), "«Guardar imagem» desenha no worker: o botão espera (#448)")
pump(20, lambda: str(pr.b_imagem.cget("state")) == "normal")
fich = pr._guardar_ficheiro(str(tmp / "p.precario"))
ok(pdf and pdf.read_bytes().startswith(b"%PDF") and png and png.read_bytes()[:4] == b"\x89PNG" and fich and fich.stat().st_size > 200, "guarda o PDF, a imagem e o ficheiro .precario")
guardado = extras.precario.de_bytes(fich.read_bytes())
pr.v_preco["agua"].set("9")
pr.linhas = [ln for ln in pr.linhas if ln["artigo"] != "pizza"]
ok(pr._abrir_ficheiro(str(fich)), "abre o ficheiro guardado")
ok(pr.precario() == guardado and pr.pode_fechar() and pr.v_titulo.get() == "Festa da escola", "abrir o ficheiro repõe exatamente o preçário (titulo, linhas, precos e moeda)")
(tmp / "mau.precario").write_text("lixo", encoding="utf-8")
mensagens.clear()
ok(not pr._abrir_ficheiro(str(tmp / "mau.precario")) and mensagens, "um ficheiro que não é nosso é recusado com um aviso")

# --- dois tamanhos: a segunda caixa de preço aparece, os rótulos entram e o ficheiro .precario guarda tudo
pr.v_inventada.set(False)
pr.v_tamanhos.set(True)
pr._precos()
pr.v_rotulo1.set("Peq.")
pr.v_rotulo2.set("Gde.")
pr.v_preco["agua"].set("1")
pr.v_preco2["agua"].set("1,8")
pump(6, lambda: not pr._espera and pr.l_erro.cget("text") == "")
p2 = pr.precario()
ok(p2.tamanhos and p2.rotulos == ("Peq.", "Gde.") and next(ln for ln in p2.linhas if ln.artigo == "agua").preco2 == 1800, "dois tamanhos: os dois preços e os rótulos chegam ao preçário")
foto(pr, "precario_tamanhos.png")
fich2 = pr._guardar_ficheiro(str(tmp / "t.precario"))
pr.v_tamanhos.set(False)
pr._precos()
ok(not pr.precario().tamanhos, "desligados, o preçário volta a um só preço")
ok(pr._abrir_ficheiro(str(fich2)) and pr.v_tamanhos.get() and pr.precario() == p2, "abrir o ficheiro repõe os dois tamanhos, os rótulos e o segundo preço")
pr.v_rotulo1.set("Extra-grande")
ok(pr.v_rotulo1.get() == "Extra-gran", "a caixa dos rótulos não aceita mais letras do que as que cabem (#447)")
pr.v_meu.set("Bolo 🎂"); pr._juntar()
ok(pr._guardar_ficheiro(str(tmp / "nao.precario")) is None and "🎂" in pr.l_erro.cget("text") and not (tmp / "nao.precario").exists(),
   "um preçário que não se voltava a abrir não se guarda e a janela diz porquê (#447)")
pr._tirar(pr.linhas[-1]["chave"])
pr.v_preco2["agua"].set("abc")
pump(3, lambda: pr.l_erro.cget("text") != "")
ok(pr.l_erro.cget("text") != "", "um segundo preço que não se lê mostra um aviso")
pr.v_tamanhos.set(False)
pr._precos()
pr.v_inventada.set(False)

# --- fotos próprias: escolhe-se um ficheiro (reduzido), entra no PDF e nunca no ficheiro .precario
foto_png = SAIDA / "foto.png"
Image.new("RGB", (800, 500), (30, 140, 90)).save(foto_png)
ok(pr._escolher_foto("agua", str(foto_png)) and "agua" in pr.fotos and max(Image.open(__import__("io").BytesIO(pr.fotos["agua"])).size) == 192, "a foto própria é reduzida a 192 px e fica no artigo")
ok(next(ln for ln in pr.precario().linhas if ln.artigo == "agua").foto == pr.fotos["agua"], "o preçário leva a foto")
ok(b"foto" not in extras.precario.para_bytes(pr.precario()), "a foto nunca vai para o ficheiro .precario")
(SAIDA / "mau.png").write_bytes(b"nao e uma imagem")
ok(not pr._escolher_foto("sumo", str(SAIDA / "mau.png")) and pr.l_erro.cget("text") != "" and "sumo" not in pr.fotos, "uma foto que não é PNG nem JPG a sério é recusada com aviso")
pr._escolher_foto("agua")
ok("agua" not in pr.fotos, "voltar a carregar no botão tira a foto")
pr.l_erro.configure(text="")

# --- imagens à escolha: a miniatura abre até 8; a escolhida entra no preçário e no ficheiro .precario; a de omissão volta ao catálogo
icones_agua = extras.precario_catalogo.ARTIGOS["agua"].icones
ok(len(icones_agua) >= 6 and pr._escolher_icone("agua") and pr._icones_abertos == "agua", "o botão da imagem abre as imagens do artigo")
ok(pr._escolher_icone("agua", icones_agua[2]) and next(ln for ln in pr.precario().linhas if ln.artigo == "agua").emoji == icones_agua[2], "a imagem escolhida entra no preçário")
foto(pr, "precario_icones.png")
fich_i = pr._guardar_ficheiro(str(SAIDA / "i.precario"))
pr._escolher_icone("agua", icones_agua[0])
ok(next(ln for ln in pr.precario().linhas if ln.artigo == "agua").emoji == "" and pr._abrir_ficheiro(str(fich_i)) and next(ln for ln in pr.precario().linhas if ln.artigo == "agua").emoji == icones_agua[2], "a imagem escolhida vai e volta pelo ficheiro .precario")
ok(not pr._escolher_icone("agua", "1f370"), "uma imagem que não é do artigo é recusada")
pr._escolher_icone("agua", icones_agua[0])
pr._escolher_icone("agua")
ok(pr._icones_abertos == "", "voltar a carregar no botão fecha as imagens")

# --- cores à escolha e logótipo: mudam o preçário, vão (as cores e o sítio) e voltam pelo ficheiro .precario; o logótipo nunca
ok(pr._escolher_cor(0, "#112233") and pr.precario().cores == ("#112233", "", "") and pr.b_repor_cores.cget("state") == "normal", "mudar a cor principal entra no preçário")
ok(not pr._escolher_cor(1, "azul") and pr.cores[1] == "", "uma cor que não é #RRGGBB é recusada")
logo_png = SAIDA / "logo.png"
Image.new("RGB", (900, 300), (20, 60, 160)).save(logo_png)
ok(pr._escolher_logo(str(logo_png)) and pr.logo and max(Image.open(__import__("io").BytesIO(pr.logo)).size) == 480 and pr.m_logo_lugar.cget("state") == "normal", "o logótipo é reduzido a 480 px e fica no preçário")
pr.v_logo_lugar.set(pr._logo_lugares["rodape"])
foto(pr, "precario_cores_logo.png")
ok(pr.precario().logo and pr.precario().logo_lugar == "rodape" and pr.precario().cores[0] == "#112233", "o preçário leva o logótipo e o sítio")
fich_c = pr._guardar_ficheiro(str(SAIDA / "c.precario"))
ok(b"logo" not in fich_c.read_bytes().replace(b"logo_lugar", b""), "o logótipo nunca vai para o ficheiro .precario")
pr._repor_cores()
pr._escolher_logo()
ok(pr.precario().cores == ("", "", "") and not pr.precario().logo, "repor as cores e voltar a carregar no botão do logótipo tira-o")
ok(pr._abrir_ficheiro(str(fich_c)) and pr.precario().cores == ("#112233", "", "") and pr.precario().logo_lugar == "rodape" and not pr.precario().logo, "abrir o ficheiro repõe as cores e o sítio, não o logótipo")
(SAIDA / "mau_logo.png").write_bytes(b"nao e uma imagem")
ok(not pr._escolher_logo(str(SAIDA / "mau_logo.png")) and pr.l_erro.cget("text") != "" and not pr.logo, "um logótipo que não é PNG nem JPG a sério é recusado com aviso")
pr.l_erro.configure(text="")
pr._repor_cores()
pr.v_logo_lugar.set(pr._logo_lugares["esquerda"])

# --- combos: 2 a 4 artigos de secções diferentes, num só preço, em «Menus e combos»; vão e voltam pelo ficheiro .precario
ok(not pr._juntar_combo(["agua"]) and pr.l_erro.cget("text") != "", "um combo com um só artigo é recusado com aviso")
ok(not pr._juntar_combo(["agua", "agua"]), "um combo com artigos repetidos é recusado")
antes_combo = len(pr.linhas)
ok(pr._juntar_combo(["agua", "bolo"], "Lanche") and len(pr.linhas) == antes_combo + 1 and pr.l_erro.cget("text") == "", "um combo de dois artigos junta-se")
pr.v_combo[0].set(next(n for n, i in pr._nomes_combo.items() if i == "cerveja"))
pr.v_combo[1].set(next(n for n, i in pr._nomes_combo.items() if i == "bolo"))
ok(pr._juntar_combo() and pr.linhas[-1]["combo"] == ("cerveja", "bolo") and pr._nome_da_linha(pr.linhas[-1]).count(" + ") == 1, "as listas dão um combo sem nome próprio: chama-se pelos artigos")
pc = pr.precario()
ok([ln.combo for ln in pc.linhas if ln.combo] == [("agua", "bolo"), ("cerveja", "bolo")], "o preçário leva os combos")
fich_m = pr._guardar_ficheiro(str(SAIDA / "m.precario"))
ok(pr._abrir_ficheiro(str(fich_m)) and [ln.combo for ln in pr.precario().linhas if ln.combo] == [("agua", "bolo"), ("cerveja", "bolo")] and pr.precario() == pc, "os combos voltam pelo ficheiro .precario")
for ln in [x for x in pr.linhas if x.get("combo")]:
    pr._tirar(ln["chave"])
ok(not any(ln.combo for ln in pr.precario().linhas), "um combo tira-se como qualquer linha")

# --- etiquetas de levantamento: abrem com as secções do preçário (e as dos combos), levam as zonas e as cópias, desenham no worker e guardam o PDF
pr._juntar_combo(["agua", "bolo"], "Lanche")
pr._etiquetas()
et = a.w_extras["etiquetas"]
secs = et.secoes()
ok("doces" in secs and "bebidas" in secs and "menus" not in secs, "as secções das etiquetas são as dos artigos, também as dos artigos dos combos")
et.v_zona["bebidas"].set("Bar")
et.v_zona["doces"].set("Mesa dos bolos")
et.v_copias.set("3")
pump(8, lambda: et._foto is not None and not et._espera)
foto(et, "etiquetas.png")
n_artigos = sum(len(ln.combo) if ln.combo else 1 for ln in pr.precario().linhas)
ok(et._foto is not None and et.l_erro.cget("text") == "" and str(n_artigos * 3) in et.l_total.cget("text"), "a pré-visualização desenha-se e o total conta uma etiqueta por artigo (um combo dá uma por artigo)")
pdf_et = et._guardar_pdf(str(SAIDA / "etiquetas.pdf"))
from pypdf import PdfReader as _Leitor
texto_et = "\n".join(p.extract_text() or "" for p in _Leitor(str(pdf_et)).pages)
ok(pdf_et and "Mesa dos bolos" in texto_et and "Bar" in texto_et and texto_et.count(pr.v_titulo.get()) >= n_artigos * 3, "o PDF leva as zonas e uma etiqueta por cópia")
et.v_copias.set("0")
ok(et._guardar_pdf(str(SAIDA / "mau.pdf")) is None and et.l_erro.cget("text") != "", "cópias a zero são recusadas com aviso")
et.destroy()
for ln in [x for x in pr.linhas if x.get("combo")]:
    pr._tirar(ln["chave"])

# --- vales de fichas numerados: só com moeda inventada com nome; pre-visualiza no worker; «Criar» passa o template e os algarismos à janela principal
pr.v_inventada.set(False)
pr._vales()
ok(pr.app.w_extras.get("vales") is None and pr.l_erro.cget("text") != "", "sem moeda inventada os vales não abrem e o aviso explica porquê")
pr.v_inventada.set(True)
pr.v_inv_nome.set("fichas")
pr.v_titulo.set("Festa da escola")
pump(4, lambda: not pr._espera)
pr._vales()
va = a.w_extras["vales"]
pump(8, lambda: va._foto is not None and not va._espera)
foto(va, "vales.png")
ok(va._foto is not None and va.l_erro.cget("text") == "", "a janela dos vales pre-visualiza o vale no worker")
ok(va.vale().moeda == "ficha" and va.vale().moeda_plural == "fichas" and va.vale().quantidade == 1, "o singular propõe-se a partir do plural da moeda do preçário")
va.v["quantidade"].set("0")
pump(4, lambda: va.l_erro.cget("text") != "")
ok(va.l_erro.cget("text") != "", "uma quantidade fora de 1 a 99 mostra o aviso traduzido")
va.v["quantidade"].set("3")
va.v["nota"].set("Só na festa")
pump(6, lambda: not va._espera and va.l_erro.cget("text") == "")
ok(va.vale().valor_texto() == "3 fichas", "o valor usa o plural quando a quantidade não é 1")
a.v_prefixos.set("")
va._usar()
pump(8, lambda: a.info is not None)
ok(a.info is not None and a.info.n_campos == 1 and a.info.primeiro == "0001" and "vales-" in a.v_template.get(), "«Criar vales numerados» deixa o template do vale e os algarismos na janela principal, que o analisa")
ok(not (a.w_extras.get("vales") and a.w_extras["vales"].winfo_exists()), "a janela dos vales fecha-se")
pr.destroy()

# --- com o template da galeria (uma rifa): marcas de corte, cor, prefixo e pre-visualizacao
a.v_prefixos.set("A-"); a.v_saltar.set(""); a.v_inicio.set("1"); a.v_fim.set("30"); a.v_digitos.set("4")
a.v_marcas.set(True)
a.v_cor_numeros.set("#C9183A")
pump(0.5)
ok(a.disp is not None and a.disp.marcas, "as marcas de corte chegam a disposicao da folha")
a._previa()
pump(30, lambda: a.st_titulo[0] == "previa_titulo_n")
foto(a, "previa.png")
ok(a.st_titulo[0] == "previa_titulo_n", "a pre-visualizacao com prefixo, cor e marcas corre")
logo = SAIDA / "logo.png"
Image.new("RGBA", (200, 100), (30, 140, 90, 255)).save(logo)
a.v_logo.set(str(logo))
tr = a._trabalho(com_logotipo=True)
ok(tr.marca is not None and tr.prefixos == ("A-",) and tr.cor_numeros is not None, "o pedido leva o logotipo, o prefixo e a cor")
a.v_logo.set(str(SAIDA / "nao-existe.png"))
try:
    a._trabalho(com_logotipo=True)
    ok(False, "logotipo inexistente devia dar erro")
except core.ErroRifas:
    ok(True, "logotipo inexistente da erro traduzido")
a.v_logo.set(str(logo))

# --- gerar uma serie curta e verificar o prefixo nos ficheiros
a.v_saida.set(str(SAIDA / "pdfs")); a.v_fim.set("12"); a.v_nome.set("Teste")
a.modo = "unico"
a._gerar()
pump(60, lambda: not a.a_gerar and a.prog >= 1.0)
ficheiros = sorted(p.name for p in (SAIDA / "pdfs").glob("*.pdf"))
ok(len(ficheiros) == 1, f"gera um PDF ({ficheiros})")
ok(a.st_estado is not None and a.st_estado[0] == "est_ok", "geracao com prefixo, cor, logotipo e marcas termina sem erros")

# --- crachas, certificados e marcadores (#514): previa, PDF e aviso com o numero da linha
a._abrir_extra("crachas", extras.Crachas)
j = a.w_extras["crachas"]
j.nomes.insert("1.0", "Ana Sá\nRui Gomes")
j._desenhar()
pump(20, lambda: j._foto is not None)
ok(j._foto is not None and j.l_erro.cget("text") == "", "crachas: previa desenhada")
destino = j._guardar_pdf(str(SAIDA / "crachas.pdf"))
ok(destino is not None and destino.read_bytes() == core.crachas.criar_pdf(j.lista(), j.lingua), "crachas: o PDF e o do core")
j.nomes.insert("end", "\nשלום")
ok(j._guardar_pdf(str(SAIDA / "nao.pdf")) is None and "3" in j.l_erro.cget("text"), "crachas: nome sem letra da aviso com a linha")
j.marcar_guardada()
j.destroy()

# --- folhas de organizacao (#515): previa, PDF, folha em branco e aviso com o numero da linha
a._abrir_extra("organizacao", extras.Organizacao)
j = a.w_extras["organizacao"]
j._desenhar()
pump(20, lambda: j._foto is not None)
ok(j._foto is not None and j.l_erro.cget("text") == "", "organizacao: previa desenhada")
destino = j._guardar_pdf(str(SAIDA / "presencas.pdf"))
ok(destino is not None and destino.read_bytes() == core.organizacao.criar_pdf(j.folha(), j.lingua), "organizacao: o PDF e o do core")
destino = j._guardar_pdf(str(SAIDA / "branco.pdf"), em_branco=True)
ok(destino is not None and destino.read_bytes() == core.organizacao.criar_pdf(j.folha(True), j.lingua), "organizacao: a folha em branco")
j.celulas[1][1].set("שלום")
ok(j._guardar_pdf(str(SAIDA / "nao.pdf")) is None and "2" in j.l_erro.cget("text"), "organizacao: nome sem letra da aviso com a linha")
j.marcar_guardada()
j.destroy()

# --- cartaz: imagens para o telemovel e ficheiro para a agenda (#517)
a._abrir_extra("cartaz", extras.Cartaz)
j = a.w_extras["cartaz"]
pump(20, lambda: j._foto is not None)
for forma, medidas in (("quadrada", (1080, 1080)), ("vertical", (1080, 1920))):
    destino = j._guardar_telemovel(forma, str(SAIDA / f"{forma}.png"))
    pump(30, lambda: destino.exists() and str(j.b_imagem.cget("state")) == "normal")
    with Image.open(destino) as im:
        ok(im.size == medidas, f"cartaz: imagem {forma} com {im.size}")
ok(j._guardar_agenda(str(SAIDA / "sem-dia.ics")) is None and "Dia da festa" in j.l_erro.cget("text"), "cartaz: sem dia, a agenda diz o que falta")
j.v_data.set("2027-07-10")
j.v_hora_inicio.set("19:00")
destino = j._guardar_agenda(str(SAIDA / "festa.ics"))
ok(destino is not None and b"BEGIN:VEVENT" in destino.read_bytes(), "cartaz: ficheiro .ics guardado")
foto(j, "cartaz.png")
j.marcar_guardada()
j.destroy()

# --- cartoes de bingo (#513): previa, PDF, outros cartoes e aviso da quantidade
a._abrir_extra("bingo", extras.Bingo)
j = a.w_extras["bingo"]
j._desenhar()
pump(20, lambda: j._foto is not None)
ok(j._foto is not None and j.l_erro.cget("text") == "" and j.pedido().codigo in j.l_codigo.cget("text"), "bingo: previa desenhada e codigo a vista")
destino = j._guardar_pdf(str(SAIDA / "bingo.pdf"))
ok(destino is not None and destino.read_bytes() == core.bingo.criar_pdf(j.pedido(), j.lingua), "bingo: o PDF e o do core")
j.v_quantos.set("9999")
ok(j._guardar_pdf(str(SAIDA / "nao.pdf")) is None and "600" in j.l_erro.cget("text"), "bingo: cartoes a mais da aviso")
j.marcar_guardada()
j.destroy()

# --- cartela de 100 numeros (#371): previa, PDF, erro no campo e passagem ao sorteio com o 0 incluido
a._abrir_extra("cartela", extras.Cartela)
c = a.w_extras["cartela"]
c.campos["titulo"].set("Rifa da Turma")
c.campos["preco"].set("1,50")
pump(20, lambda: c._foto is not None)
ok(c._foto is not None and c.l_erro.cget("text") == "", "cartela: previa desenhada")
foto(c, "cartela.png")
destino = c._guardar_pdf(str(SAIDA / "cartela.pdf"))
ok(destino is not None and destino.read_bytes() == core.cartela.criar_pdf(c.cartela(), c.lingua), "cartela: o PDF e o do core")
c.campos["preco"].set("barato")
ok(c._guardar_pdf(str(SAIDA / "nao.pdf")) is None and c.l_erro.cget("text") != "", "cartela: preco que nao se percebe da aviso")
c._sorteio()
s = a.w_extras["sorteio"]
s.v_quantos.set("100")
s.v_semente.set("codigo")
ok((s.v_de.get(), s.v_ate.get()) == ("0", "99") and sorted(s.sortear() or []) == list(range(100)), "cartela: o sorteio abre de 0 a 99")
s.destroy()
c.destroy()

# --- sorteio verificavel (a mesma resposta que o site)
a.v_inicio.set("1"); a.v_fim.set("100"); a.v_saltar.set("13")
a._abrir_extra("sorteio", extras.Sorteio)
s = a.w_extras["sorteio"]
s.v_quantos.set("3"); s.v_semente.set("lotaria-2026-12-22")
esperado = core.sorteio.sortear(1, 100, 3, "lotaria-2026-12-22", ((13, 13),))
ok(s.sortear() == esperado and 13 not in esperado, f"sorteio igual a referencia ({esperado})")
foto(s, "sorteio.png")
s.v_semente.set("")
ok(s.sortear() is None and "200" in s.l_estado.cget("text"), "sem semente mostra o erro")
# #615: a ronda ou a hora anunciada: o que está mal ou ainda não saiu diz-se na janela, sem ir à rede
for anunciado, chave in (("amanhã", "web_drand_invalida"), ("2099-01-01 10:00", "web_drand_ainda")):
    s.v_anunciado.set(anunciado)
    s._drand()
    ok(s.l_estado.cget("text").startswith(i18n.t(chave, quando="")[:20]) and s.v_semente.get() == "", f"drand anunciado «{anunciado}»")
s.v_anunciado.set("")
# #500: só entre os números de uma lista
from core import sorteio_lista
s.v_semente.set("lotaria-2026-12-22"); s.v_quantos.set("2")
s.v_usa_lista.set(True); s._ligar_lista()
ok(s.sortear() is None and s.l_estado.cget("text") == i18n.t("web_sorteio_lista_vazia"), "lista ligada e vazia: nunca entram todos")
lista_csv = SAIDA / "vendidos.csv"
lista_csv.write_bytes(("\ufeff" + i18n.t("web_csv_cabecalho") + "\r\n;0003;Ana;;\r\n;0004;;;\r\n;0013;Rui;;\r\n;0077;Eva;;\r\n;0500;Zé;;\r\n").encode("utf-8"))
s._abrir_lista(str(lista_csv)); pump(0.3)
ok(s._apurada().numeros == (3, 77) and s.menus["linhas"].get().endswith("(4)"), f"a lista: só quem comprou, sem o 13 nem o 500 ({s.l_lista.cget('text')})")
ok(sorted(s.sortear() or []) == [3, 77], "sorteia só entre os vendidos")
foto(s, "sorteio_lista.png")
numeros_txt = s._guardar_numeros(str(SAIDA / "numeros.txt"))
ok(numeros_txt.read_bytes() == b"3\n77\n" and sorteio_lista.legivel(sorteio_lista.impressao((3, 77))) in s.l_lista.cget("text"), "ficheiro só números e impressão digital")
s._escolher("linhas", next(k for k, v in sorteio_lista.nomes_das_linhas(s.leitura).items() if v == ""))
ok(s._apurada().numeros == (3, 4, 77) and not s.numeros, "todas as linhas, a pedido, e o resultado anterior sai do ecrã")
s.v_usa_lista.set(False); s._ligar_lista()
s.v_quantos.set("3")
ok(s.sortear() == esperado, "sem lista, o sorteio de sempre")
s.destroy()
# #519: equipas, pares e amigo secreto
a._abrir_extra("grupos", extras.Grupos)
g = a.w_extras["grupos"]
g.usar_lista("Ana\nBruno\nCarla\nDiogo")
g.v_modo.set("amigo")
g.sortear()
ok(len(g.pares) == 4 and all(q != x for q, x in g.pares), "grupos: ninguém calha a si próprio")
g.ver()
foto(g, "grupos.png")
g.destroy()

# #510: sortear nomes («lista simples» de nomesSorteio.casos.json: posições 5, 2 e 6)
a._abrir_extra("nomes", extras.SorteioNomes)
s = a.w_extras["nomes"]
s.usar_lista("Ana\nBruno\nCarla\nDiogo\nEva\nFilipe\nGabriela\nHugo\nana")
s.v_quantos.set("3"); s.v_semente.set("semente-um")
ok(s.sortear() == ["Eva", "Bruno", "Filipe"] and "(1)" in s.l_lista.cget("text"), "nomes: iguais ao site, com aviso do repetido")
foto(s, "sorteio_nomes.png")
s.tirar()
ok(s.lidos == ["Ana", "Carla", "Diogo", "Gabriela", "Hugo", "ana"] and not s.numeros, "nomes: quem saiu sai da lista")
s.destroy()

# --- visual: Natal e Premiado trocam as cores; o automatico segue a epoca
import tema as TM
a._definir_visual("natal")
pump(0.5)
ok(TM.C["acento"] == ("#0F6B3F", "#6FE3A0") and a.visual == "natal", "o visual Natal muda as cores da janela")
foto(a, "natal.png")
a._definir_visual("premiado")
ok(TM.C["acento"][0] == "#6A35F5", "o visual Premiado repoe as cores")
a._definir_visual("auto")
ok(TM.visual_efetivo() == core.tema.visual_por_epoca(), "o automatico segue a epoca")
for v in core.tema.VISUAIS:                          # os 14 visuais (2.6): cada um refaz a janela com as suas cores, sem erros
    a._definir_visual(v)
    pump(0.15)
    ok(a.visual == v and TM.C["acento"][0].upper() == core.tema.PALETAS_VISUAIS[v][0]["acento"][0].upper(), f"o visual {v} aplica as suas cores")
    if v in ("gala", "terminal"):
        foto(a, f"visual_{v}.png")
a._definir_visual("auto")

# --- limpar tudo repoe as opcoes e apaga a pasta da galeria
a._limpar_tudo()
pump(0.3)
ok(a.v_prefixos.get() == "" and a.v_logo.get() == "" and not a.v_marcas.get() and not a.v_por_pilha.get() and (a.v_passo.get(), a.v_sufixo.get()) == ("1", "") and a.v_verso.get() == "" and a._pasta_galeria is None, "«Limpar tudo» repoe as opcoes")
ok(pasta_galeria is not None and not pasta_galeria.exists(), "a pasta temporaria da galeria foi apagada")

# --- editor de templates: desenha-se a rifa, edita-se com o rato e o teclado, e «Usar este template» cria o template e os algarismos
a._abrir_extra("editor", extras.EditorTemplates)
ed = a.w_extras["editor"]
ed.update()
pump(8, lambda: ed._foto is not None and not ed._espera)
foto(ed, "editor.png")
ok(ed._foto is not None and len(ed.m.elementos) == 11, "o editor abre com o modelo e mostra o PDF a sério")
ok(str(ed.botoes["desfazer"].cget("state")) == "disabled" and str(ed.b_usar.cget("state")) == "normal", "sem alterações não há o que desfazer; o modelo serve")
# o rato: clicar no título seleciona-o, arrastar move-o, largar refaz a imagem
titulo = next(e for e in ed.m.elementos if e.texto == i18n.t("web_editor_ex_titulo"))
x0, y0, x1, y1 = ed.m.caixa(titulo.id)
px, py = ed._px((x0 + x1) / 2, (y0 + y1) / 2)
ed.tela.event_generate("<ButtonPress-1>", x=int(px), y=int(py))
ed.update()
ok(ed.sel == titulo.id, "clicar num texto seleciona-o")
x_antes = titulo.x
ed.tela.event_generate("<B1-Motion>", x=int(px) + 60, y=int(py) + 12)
ed.tela.event_generate("<ButtonRelease-1>", x=int(px) + 60, y=int(py) + 12)
ed.update()
ok(ed.m.por_id(titulo.id).x > x_antes + 20 and ed.m.por_id(titulo.id).y > 40, "arrastar move o elemento")
pump(6, lambda: not ed._espera)
x_depois = ed.m.por_id(titulo.id).x
ed._a_desfazer()
ok(ed.m.por_id(titulo.id).x == x_antes and ed.m.pode_refazer(), "desfazer repõe o sítio de antes do arrasto (o arrasto todo é um só passo)")
ed._a_refazer()
ok(ed.m.por_id(titulo.id).x == x_depois, "refazer volta a pô-lo onde estava")
# #544: medidas impossíveis escritas na caixa ficam no limite ou voltam ao que estava
forma = next(e for e in ed.m.elementos if e.tipo == "retangulo")
w_antes = forma.w
ed.sel = forma.id
ed._definir(w=float("nan"))
ok(ed.m.por_id(forma.id).w == w_antes, "«nan» não muda a largura")
ed._definir(w=99999.0)
ok(ed.m.por_id(forma.id).w == 1200 and str(ed.b_usar.cget("state")) == "normal", "99999 fica no limite e o desenho continua a servir")
ed._a_desfazer()
ed.sel = titulo.id
# as setas e o teclado
ed.tela.focus_force()
ed.update()
ed.tela.event_generate("<Shift-Right>")
ed.update()
ok(ed.m.por_id(titulo.id).x == x_depois + 10, "as setas movem o elemento selecionado")
n = len(ed.m.elementos)
ed._a_duplicar()
ok(len(ed.m.elementos) == n + 1 and ed.sel != titulo.id, "duplicar cria uma cópia e seleciona-a")
ed._a_tras()
ok(ed.m.elementos[-2].id == ed.sel, "«Para trás» desce um nível de desenho")
ed._a_apagar()
ok(len(ed.m.elementos) == n and ed.sel is None, "apagar tira o elemento")
# a imagem (2.6): junta-se um PNG ou JPG, entra reduzida e a caber, e um ficheiro que não é imagem avisa
logo_png = SAIDA / "logo_editor.png"
Image.new("RGB", (400, 200), (200, 30, 30)).save(logo_png)
n = len(ed.m.elementos)
ed.acrescentar("imagem", str(logo_png))
ok(len(ed.m.elementos) == n + 1 and ed.m.por_id(ed.sel).tipo == "imagem" and ed.m.por_id(ed.sel).w == 160, "«+ Imagem» junta o PNG, a caber em 160 pt, e seleciona-o")
pump(6, lambda: not ed._espera)
ok(ed.m.sem_problemas() and str(ed.b_usar.cget("state")) == "normal", "com a imagem o desenho continua a servir")
mau = SAIDA / "nao_e_imagem.png"
mau.write_bytes(b"isto nao e uma imagem")
ed.acrescentar("imagem", str(mau))
ok(len(ed.m.elementos) == n + 1 and ed.l_erro.cget("text") != "", "um ficheiro que não é imagem avisa e não entra")
ed._a_apagar()
ed._mudou()
# o texto: escrever atualiza o desenho; algarismos que o motor confundiria avisam e bloqueiam
ed.acrescentar("texto")
ed.entrada_texto.delete(0, "end")
ed.entrada_texto.insert(0, "Ref 0123")
ed.update()
ok(ed.l_erro.cget("text") != "" and str(ed.b_usar.cget("state")) == "disabled", "texto com 0123 avisa e desativa «Usar este template»")
ed.entrada_texto.delete(0, "end")
ed.entrada_texto.insert(0, "Ano 2026")
ed.update()
ok(ed.l_erro.cget("text") == "" and str(ed.b_usar.cget("state")) == "normal", "2026 não é o número do bilhete: serve")
for e in [e for e in ed.m.elementos if e.tipo == "numero"]:
    ed.sel = e.id
    ed._a_apagar()
ok(ed.l_erro.cget("text") != "" and str(ed.b_usar.cget("state")) == "disabled", "sem o número 0001 não se pode usar")
ed._a_modelo()
ok(len(ed.m.elementos) == 11 and ed.m.pode_desfazer(), "«Começar com um modelo» repõe a rifa de partida (e desfaz-se)")
pump(6, lambda: not ed._espera)
foto(ed, "editor2.png")
ed._usar()
t0 = time.time()
pump(40, lambda: a.prep is not None)
print(f"(template do editor analisado em {time.time() - t0:.1f} s)")
ok(a.prep is not None and a.prep.info.n_campos == 1 and a.prep.info.n_numeros == {1: 2}, "«Usar este template» deixa o template do editor analisado (1 rifa com talão)")
ok(not ed.winfo_exists(), "a janela do editor fecha")
a._limpar_tudo()
pump(0.3)

# --- os meus guardados (#266): guardar com nome, usar, mudar o nome e apagar; numa pasta à parte, nunca os de quem corre o teste
a.pasta_dados = Path(tempfile.mkdtemp(prefix="guardados-"))
a.usar_galeria("natal", galeria.criar_template("natal", galeria.Textos("Rifa de Natal", "", (), "")), galeria.criar_algarismos())
pump(40, lambda: a.prep is not None)
a.v_fim.set("500"); a.v_digitos.set("5"); a.v_prefixos.set("A-, B-"); a.v_porfolha.set("3")
a._abrir_extra("guardados", extras.Guardados)
gu = a.w_extras["guardados"]
pump(0.5)
foto(gu, "guardados_vazio.png")
for nome in ("Rifa de Natal", "Rifa da escola com um nome comprido, quase no limite de 60"):
    gu.v_nome.set(nome)
    ok(gu.guardar(), f"guarda «{nome}»")
gu._mudar_nome("Rifa de Natal"); pump(0.3)
foto(gu, "guardados_nome.png")
gu.v_novo.set("Natal 2026")
ok(gu.renomear() and {g.nome for g in gu.lista} >= {"Natal 2026"}, "muda o nome")
pump(0.3)
foto(gu, "guardados.png")
a._limpar_tudo()
gu.usar(gu._com_nome("Natal 2026"))
pump(40, lambda: a.prep is not None)
ok(a.prep is not None and (a.v_fim.get(), a.v_digitos.get(), a.v_prefixos.get(), a.v_porfolha.get()) == ("500", "5", "A-, B-", "3"),
   "«Usar» repõe o modelo da galeria, os algarismos e as opções depois de «Limpar tudo»")
a._limpar_tudo()
a._abrir_extra("guardados", extras.Guardados)
gu = a.w_extras["guardados"]
for g_ in list(gu.lista):
    gu.apagar(g_)
ok(gu.lista == [] and not list((a.pasta_dados / "guardados").iterdir()), "apagar tira os guardados e as cópias dos ficheiros")
gu.destroy()

# --- calendário de atividades: «Acrescentar dia» não repete dias e desliga-se com a semana cheia (#438)
a._abrir_extra("calendario", extras.Calendario)
ca = a.w_extras["calendario"]
for _ in range(9):
    ca._mais_dia()
ok(len(ca.dias) == 7 and len({d["semana"].get() for d in ca.dias}) == 7 and str(ca.b_mais_dia.cget("state")) == "disabled", "a semana tipo enche-se sem repetir dias e o botão desliga-se")
pump(8, lambda: not ca._espera and ca._foto is not None)
ok(ca.l_erro.cget("text") == "", "os 7 dias desenham-se")
foto(ca, "calendario.png")
ca.dias[0]["data"].set("2027-07-10")
ok(str(ca.b_mais_dia.cget("state")) == "normal", "com datas pode ter mais dias")
# #544: a atividade nova começa no primeiro dia que conta
ca.dias[0]["conta"].set(False)
ca._mudar_conta(0)
ca._mais_atividade()
ok([v.get() for v in ca.atividades[-1]["dias"]][:2] == [False, True], "a atividade nova não fica presa a um dia que não conta")
ca.destroy()

# --- mudar o tema, a língua ou o modo não fecha as janelas de edição nem perde o que lá está; o Esc não as fecha e o X pergunta (#446)
perguntas: list = []
messagebox.askyesno = lambda *a, **k: perguntas.append(str(a[1])) or False
edicao = {"precario": extras.Precario, "cartaz": extras.Cartaz, "calendario": extras.Calendario, "editor": extras.EditorTemplates}
for nome, cls in edicao.items():
    a._abrir_extra(nome, cls)
pump(1.0)
a.w_extras["precario"].v_meu.set("Bolo da avó"); a.w_extras["precario"]._juntar()
a.w_extras["cartaz"].v_titulo.set("Arraial")
a.w_extras["calendario"]._mais_atividade()
a.w_extras["editor"].acrescentar("texto")
pump(1.5)
antes = {n: a.w_extras[n].estado() for n in edicao}
a._mudar_lingua("English"); pump(0.4)
a._definir_tema("dark"); pump(0.4)
a._definir_visual("natal"); pump(1.0)
ok(all(a.w_extras[n].winfo_exists() and a.w_extras[n].estado() == antes[n] for n in edicao), "mudar a língua, o modo e o visual não fecha as janelas de edição nem perde nada")
for n in edicao:
    a.w_extras[n].lift()
    foto(a.w_extras[n], f"escuro_{n}.png")
    a.w_extras[n].focus_force()
    a.w_extras[n].event_generate("<Escape>")
pump(0.3)
ok(all(a.w_extras[n].winfo_exists() for n in edicao) and not perguntas, "o Esc não fecha as janelas de edição")
a._fechar()
ok(a.winfo_exists() and len(perguntas) == 1, "sair da app com janelas alteradas pergunta, e «Não» fica")
for n in edicao:
    a.w_extras[n].fechar()
ok(all(a.w_extras[n].winfo_exists() for n in edicao) and len(perguntas) == 5, "o X de cada janela alterada pergunta, e «Não» fica")
messagebox.askyesno = lambda *a, **k: True
for n in edicao:
    a.w_extras[n].fechar()
ok(not any(a.w_extras[n].winfo_exists() for n in edicao), "com «Sim» fecham")
a._definir_visual("auto"); a._definir_tema("light"); a._mudar_lingua(i18n.LINGUAS["pt"])
pump(0.3)

# --- escolher outra ocasião ou abrir um ficheiro por cima de alterações pergunta; com «Não» fica tudo, e o menu volta à ocasião que lá estava (#490)
perguntas.clear()
messagebox.askyesno = lambda *a, **k: perguntas.append(str(a[1])) or False
a._abrir_extra("precario", extras.Precario)
pr = a.w_extras["precario"]
pump(0.5)
a0, a1, a2 = (pr._nome_ocasiao(o) for o in pr.ocasioes[:3])
pr.m_ocasiao._dropdown_callback(a0); pr.m_ocasiao._dropdown_callback(a1)            # o que o clique no menu faz
ok(not perguntas and pr.m_ocasiao.get() == a1, "andar de ocasião em ocasião sem mexer em nada não pergunta")
f490 = pr._guardar_ficheiro(str(tmp / "ocasiao.precario"))
pr.v_meu.set("Bolo da avó"); pr._juntar()
antes = pr.estado()
pr.m_ocasiao._dropdown_callback(a2)
ok(len(perguntas) == 1 and pr.estado() == antes and pr.m_ocasiao.get() == a1, "com alterações pergunta, e «Não» deixa tudo e o menu na ocasião anterior")
ok(not pr._abrir_ficheiro(str(f490)) and len(perguntas) == 2 and pr.estado() == antes, "abrir um ficheiro por cima de alterações pergunta, e «Não» deixa tudo")
messagebox.askyesno = lambda *a, **k: True
ok(pr._abrir_ficheiro(str(f490)) and pr.estado() != antes, "com «Sim» abre")
pr.destroy()

# --- as 22 linguas: os menus e as janelas abrem sem faltar texto
for lg in i18n.LINGUAS:
    a._mudar_lingua(i18n.LINGUAS[lg])
    pump(0.15)
    for nome, cls in (("opcoes", extras.Opcoes), ("editor", extras.EditorTemplates), ("sorteio", extras.Sorteio), ("guardados", extras.Guardados)):
        a._abrir_extra(nome, cls)
        a.w_extras[nome].update()
        a.w_extras[nome].destroy()
ok(True, "as janelas abrem nas 22 linguas")
print("mensagens:", mensagens)
a.destroy()
print("FALHOU: " + "; ".join(falhas) if falhas else "TUDO OK")
sys.exit(1 if falhas else 0)
