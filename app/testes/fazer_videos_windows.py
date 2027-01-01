"""Grava os videos das funcionalidades da app Windows (assets/video/windows_<id>_<lingua>.mp4) com a propria aplicacao.

Como `fazer_video.py`: a janela REAL e comandada passo a passo, fotografada e cada fotograma leva uma legenda grande (sem som). Aqui os passos sao
os de cada funcionalidade (series, lista, marcas de corte, galeria, marca propria, editor, sorteio, visual, pedido); as outras (QR, guardar, instalar) so existem no site.
A preparacao (carregar o template) nao se grava. Precisa de um ffmpeg (so para gravar; nao vai na app): `uv pip install --python .venv\\Scripts\\python.exe
imageio-ffmpeg`, ou a variavel FFMPEG.

Uso (a janela aparece no ecra durante uns minutos; nao mexer):
    python testes/fazer_videos_windows.py [id ...]       (sem ids: todos; ex.: python testes/fazer_videos_windows.py series galeria)
"""
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE))
import ambiente  # noqa: F401,E402  (poe ..\src no sys.path)
sys.setswitchinterval(0.0005)
from tkinter import filedialog, messagebox

messagebox.showwarning = messagebox.showerror = lambda *a, **k: print("MSG:", str(a[1])[:90])
messagebox.askyesno = lambda *a, **k: True
messagebox.showinfo = lambda *a, **k: None
from PIL import Image, ImageDraw, ImageFont, ImageGrab

import app as A
import extras
import core
from core import i18n

EX = BASE / "exemplos"
SAIDA = BASE / "assets" / "video"
FPS = 8
LARG, ALT = 1280, 720
FUNDO = (22, 31, 37)
FONTES = Path(os.environ.get("WINDIR", r"C:\Windows")) / "Fonts"
POS_APP = "1240x880+20+20"
UMA_RIFA = (EX / "template_exemplo_1_rifa.pdf", EX / "digitos_exemplo.png")
VARIAS = (EX / "template_exemplo.pdf", EX / "digitos_exemplo.pdf")


def ffmpeg() -> str:
    if os.environ.get("FFMPEG"):
        return os.environ["FFMPEG"]
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except ImportError:
        sys.exit("falta o ffmpeg: uv pip install --python .venv\\Scripts\\python.exe imageio-ffmpeg (ou defina FFMPEG)")


class Gravador:
    """Fotografa a janela e escreve o video (H.264, 1280x720) por um pipe para o ffmpeg."""

    def __init__(self, app, destino: Path):
        self.app, self.destino = app, destino
        self.legenda = ""
        self.fonte = ImageFont.truetype(str(FONTES / "segoeuib.ttf"), 26)
        self.p = subprocess.Popen([ffmpeg(), "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{LARG}x{ALT}", "-r", str(FPS),
                                   "-i", "-", "-an", "-vf", "format=yuv420p", "-c:v", "libx264", "-preset", "slow", "-crf", "30",
                                   "-movflags", "+faststart", str(destino)], stdin=subprocess.PIPE)

    def quadro(self) -> None:
        a = self.app
        a.update()
        x, y, w, h = a.winfo_rootx(), a.winfo_rooty(), a.winfo_width(), a.winfo_height()
        im = ImageGrab.grab(bbox=(x, y, x + w, y + h)).convert("RGB")
        esc = ALT / im.height
        im = im.resize((round(im.width * esc), ALT), Image.LANCZOS)
        tela = Image.new("RGB", (LARG, ALT), FUNDO)
        tela.paste(im, ((LARG - im.width) // 2, 0))
        if self.legenda:
            d = ImageDraw.Draw(tela)
            linhas = self._quebrar(self.legenda, LARG - 160, d)
            alt = 18 + 36 * len(linhas)
            d.rounded_rectangle((60, ALT - alt - 24, LARG - 60, ALT - 14), 14, fill=(20, 16, 40))
            for i, l in enumerate(linhas):
                d.text((LARG // 2, ALT - alt - 14 + 8 + 36 * i), l, font=self.fonte, fill=(255, 255, 255), anchor="ma")
        self.p.stdin.write(tela.tobytes())

    def _quebrar(self, texto: str, largura: int, d) -> list:
        linhas, atual = [], ""
        for palavra in texto.split():
            tentativa = (atual + " " + palavra).strip()
            if d.textlength(tentativa, font=self.fonte) > largura and atual:
                linhas.append(atual)
                atual = palavra
            else:
                atual = tentativa
        return linhas + [atual]

    def segundos(self, s: float, texto: str | None = None) -> None:
        if texto is not None:
            self.legenda = texto
        t0 = time.time()
        n = max(1, round(s * FPS))
        for i in range(n):
            self.quadro()
            resto = (t0 + (i + 1) / FPS) - time.time()
            if resto > 0:
                time.sleep(resto)

    def escrever(self, var, texto: str, passo: int = 1) -> None:
        """Escreve `texto` na variavel como se fosse digitado, um fotograma por letra."""
        var.set("")
        for i in range(1, len(texto) + 1):
            var.set(texto[:i])
            if i % passo == 0 or i == len(texto):
                self.quadro()
                time.sleep(0.07)

    def fim(self) -> None:
        self.p.stdin.close()
        self.p.wait()


def esperar(app, ate, limite=60.0):
    t0 = time.time()
    while time.time() - t0 < limite:
        app.update()
        time.sleep(0.03)
        if ate():
            return True
    return False


def preparar(app, ficheiros) -> None:
    app._limpar_tudo()
    app.update()
    if ficheiros is None:
        return
    app.v_template.set(str(ficheiros[0]))
    app.v_alg.set(str(ficheiros[1]))
    app._analisar()
    esperar(app, lambda: app.prep is not None)
    app.v_nome.set("")
    app.update()


def abrir(app, nome: str, classe, geometria: str):
    app._abrir_extra(nome, classe)
    j = app.w_extras[nome]
    j.attributes("-topmost", True)
    j.geometry(geometria)
    esperar(app, lambda: False, 0.9)          # o fade-in das janelas do customtkinter
    return j


# ------------------------------------------------------------------ as cenas: (id, ficheiros, funcao(app, gravador, T))
def cena_series(a, g, T):
    g.segundos(1.8, T("Séries, prefixos e números a saltar", "Series, prefixes and skipped numbers"))
    a.v_fim.set("30")
    g.segundos(1.2, T("Menu «Extras» → «Séries, cor e logótipo…»", "Menu “Extras” → “Series, color and logo…”"))
    j = abrir(a, "opcoes", extras.Opcoes, "+660+60")
    g.segundos(1.0, T("Escreva os prefixos separados por vírgulas: cada um é uma série", "Type the prefixes separated by commas: each one is a series"))
    g.escrever(a.v_prefixos, "A-, B-", 1)
    g.segundos(1.2)
    g.legenda = T("Números que não se imprimem: 13 e de 20 a 22", "Numbers that are not printed: 13 and 20 to 22")
    g.escrever(a.v_saltar, "13, 20-22", 2)
    g.segundos(1.4)
    g.segundos(1.6, T("Cada série pode ter a sua cor", "Each series can have its own color"))
    a.v_cor_serie.set(True)
    g.segundos(1.4)
    j.destroy()
    g.segundos(3.0, T("O resumo conta só o que se imprime, série a série", "The summary counts only what gets printed, series by series"))
    a._previa()
    esperar(a, lambda: a.st_titulo[0] == "previa_titulo_n")
    g.segundos(3.6, T("A pré-visualização mostra o prefixo A- e a cor da série", "The preview shows the A- prefix and the series color"))
    g.segundos(2.4, T("Cada série sai nos seus próprios PDFs", "Each series comes out in its own PDFs"))


def cena_lista(a, g, T):
    g.segundos(1.8, T("Lista de bilhetes e folha de controlo", "Ticket list and control sheet"))
    a.v_fim.set("120")
    a.v_nome.set("")
    a.e_nome.delete(0, "end")
    a.e_nome.insert(0, T("Rifa de Natal", "Christmas raffle"))
    a.v_nome.set(a.e_nome.get())
    g.segundos(2.4, T("Não precisa de modelo: usa só o intervalo e o nome", "No template needed: it only uses the range and the name"))
    pasta = Path(tempfile.mkdtemp(prefix="rifas-video-"))
    filedialog.asksaveasfilename = lambda **k: str(pasta / k["initialfile"])
    g.segundos(1.6, T("Menu «Extras» → «Exportar lista (CSV)…»", "Menu “Extras” → “Export list (CSV)…”"))
    a._exportar_csv()
    g.segundos(3.0, T("Um bilhete por linha, com Nome, Contacto e Pago para preencher", "One ticket per row, with Name, Contact and Paid to fill in"))
    g.segundos(1.6, T("Menu «Extras» → «Folha de controlo (PDF)»", "Menu “Extras” → “Control sheet (PDF)”"))
    a._exportar_folha()
    g.segundos(3.4, T("A folha de controlo é um PDF para imprimir e ir marcando quem pagou", "The control sheet is a PDF to print and tick off who paid"))


def cena_pedido(a, g, T):
    g.segundos(1.8, T("Guardar e abrir o pedido", "Save and open your request"))
    a.v_inicio.set("1")
    a.v_fim.set("300")
    a.e_nome.delete(0, "end")
    a.e_nome.insert(0, T("Rifa de Natal", "Christmas raffle"))
    a.v_nome.set(a.e_nome.get())
    a.v_prefixos.set("A-, B-")
    g.segundos(2.6, T("Os números, o nome e as séries estão preenchidos", "The numbers, the name and the series are filled in"))
    pasta = Path(tempfile.mkdtemp(prefix="rifas-video-"))
    destino = pasta / "pedido.rifas"
    filedialog.asksaveasfilename = lambda **k: str(destino)
    filedialog.askopenfilename = lambda **k: str(destino)
    g.segundos(1.8, T("Menu «Extras» → «Guardar pedido…»", "Menu “Extras” → “Save request…”"))
    a._guardar_pedido()
    g.segundos(3.0, T("Fica um ficheiro .rifas: sem modelo, sem algarismos e sem caminhos", "A .rifas file: no template, no digits and no paths"))
    a._limpar_tudo()
    a.update()
    g.segundos(2.4, T("No ano seguinte (aqui, com tudo limpo)…", "Next year (here, with everything cleared)…"))
    g.segundos(1.8, T("Menu «Extras» → «Abrir pedido…»", "Menu “Extras” → “Open request…”"))
    a._abrir_pedido()
    g.segundos(3.6, T("Os valores voltam: só muda o que for preciso", "The values are back: change only what you need"))


def cena_marcas(a, g, T):
    g.segundos(1.8, T("Marcas de corte", "Crop marks"))
    g.segundos(3.0, T("Com uma só rifa repetida na folha, a margem deve ter 3 mm ou mais", "With a single ticket repeated on the sheet, the margin must be 3 mm or more"))
    a.v_fim.set("20")
    j = abrir(a, "opcoes", extras.Opcoes, "+660+60")
    g.segundos(1.4, T("Menu «Extras» → «Séries, cor e logótipo…» → «Marcas de corte»", "Menu “Extras” → “Series, color and logo…” → “Crop marks”"))
    a.v_marcas.set(True)
    g.segundos(1.6)
    j.destroy()
    a._previa()
    esperar(a, lambda: a.st_titulo[0] == "previa_titulo_n")
    g.segundos(4.2, T("Os traços nas margens prolongam as linhas de corte", "The marks in the margins extend the cutting lines"))


def cena_galeria(a, g, T):
    g.segundos(2.0, T("Sem modelo do Canva? Use a galeria", "No Canva template? Use the gallery"))
    g.segundos(1.2, T("Menu «Extras» → «Galeria de desenhos…»", "Menu “Extras” → “Template gallery…”"))
    j = abrir(a, "galeria", extras.Galeria, "+160+110")
    esperar(a, lambda: j._foto is not None, 8)
    j.seg.set("Natal")
    j._desenho("Natal")
    g.segundos(2.0, T("Escolha um dos 25 desenhos", "Pick one of the 25 designs"))
    g.legenda = T("Escreva o título, a organização, os prémios e a data", "Write the title, the organization, the prizes and the date")
    g.escrever(j.v["titulo"], T("Rifa de Natal", "Christmas raffle"), 2)
    j.v["organizacao"].set(T("Associação Exemplo", "Example Association"))
    j.v["p1"].set(T("1.º Prémio: Cabaz", "1st Prize: Hamper"))
    esperar(a, lambda: False, 1.6)
    g.segundos(3.0)
    j.v["preco"].set("2 €")
    esperar(a, lambda: False, 1.0)
    g.segundos(2.0, T("O preço e o n.º da autorização são opcionais", "The price and the licence number are optional"))
    j.menu_tamanho.set(core.galeria.TAMANHOS[1].rotulo())
    j._agendar(0)
    esperar(a, lambda: False, 1.0)
    g.segundos(2.4, T("Escolha 5, 8 ou 10 bilhetes por folha A4", "Choose 5, 8 or 10 tickets per A4 sheet"))
    g.segundos(1.2, T("«Usar este desenho»: o modelo e os algarismos ficam prontos", "“Use this template”: the template and the digits are ready"))
    j._usar()
    esperar(a, lambda: a.prep is not None)
    g.segundos(3.4)
    g.segundos(2.4, T("Só falta escolher os números e gerar", "All that is left is choosing the numbers and generating"))


def cena_precario(a, g, T):
    g.segundos(2.0, T("Faça o preçário da sua festa", "Make the price list for your event"))
    g.segundos(1.2, T("Menu «Extras» → «Preçário…»", "Menu “Extras” → “Price list…”"))
    j = abrir(a, "precario", extras.Precario, "+90+40")
    esperar(a, lambda: j._foto is not None, 10)
    j._escolher_ocasiao(j._nome_ocasiao(extras.precario_catalogo.OCASIOES["festa_popular"]))
    esperar(a, lambda: not j._espera and j._foto is not None, 8)
    g.segundos(2.4, T("A ocasião traz o desenho e os artigos sugeridos", "The occasion brings the design and the suggested items"))
    g.legenda = T("Escreva os preços: sem preço fica um traço", "Type the prices: with no price a line is left")
    g.escrever(j.v_preco["agua"], "1,5", 1.2)
    j.v_preco["cerveja"].set("2")
    j.v_preco["hamburguer"].set(T("4,5", "4.5"))
    esperar(a, lambda: False, 1.6)
    g.segundos(2.4)
    j.m_moeda.set("BRL (R$)")
    j._agendar(0)
    esperar(a, lambda: False, 1.4)
    g.segundos(2.6, T("A moeda é a do país, ou uma inventada como fichas", "The currency is the country's, or a made-up one like tokens"))
    j.v_inventada.set(True)
    j.v_inv_nome.set(T("fichas", "tokens"))
    esperar(a, lambda: False, 1.6)
    g.segundos(3.0)
    g.segundos(2.4, T("«Guardar PDF»: pronto a imprimir", "“Save PDF”: ready to print"))


def cena_vales(a, g, T):
    g.segundos(2.0, T("Com uma moeda inventada, faça também os vales", "With a made-up currency, make the vouchers too"))
    j = abrir(a, "precario", extras.Precario, "+90+40")
    esperar(a, lambda: j._foto is not None, 10)
    j._escolher_ocasiao(j._nome_ocasiao(extras.precario_catalogo.OCASIOES["festa_popular"]))
    j.v_inventada.set(True)
    g.escrever(j.v_inv_nome, T("fichas", "tokens"), 1)
    esperar(a, lambda: False, 1.2)
    g.segundos(2.0, T("«Vales numerados…» abre o vale com o desenho do preçário", "“Numbered vouchers…” opens the voucher in the price list's design"))
    j._vales()
    va = a.w_extras["vales"]
    va.geometry("+160+70")
    va.attributes("-topmost", True)
    esperar(a, lambda: va._foto is not None, 10)
    g.segundos(2.6)
    g.legenda = T("Escolha quantas fichas vale cada vale", "Choose how many tokens each voucher is worth")
    g.escrever(va.v["quantidade"], "2", 1)
    g.escrever(va.v["nota"], T("Válido só na festa", "Valid only at the party"), 2)
    esperar(a, lambda: not va._espera, 4)
    g.segundos(2.8)
    va._usar()
    esperar(a, lambda: a.info is not None, 10)
    g.segundos(3.4, T("O gerador numera os vales: séries, QR de verificação e folhas", "The generator numbers the vouchers: series, verification QR and sheets"))


def cena_etiquetas(a, g, T):
    g.segundos(2.0, T("Paga-se num sítio e levanta-se noutro? Faça etiquetas por artigo", "Pay in one place and pick up in another? Make a ticket per item"))
    j = abrir(a, "precario", extras.Precario, "+40+30")
    esperar(a, lambda: j._foto is not None, 10)
    j._escolher_ocasiao(j._nome_ocasiao(extras.precario_catalogo.OCASIOES["festa_popular"]))
    esperar(a, lambda: not j._espera and j._foto is not None, 8)
    g.segundos(2.0, T("Um combo junta artigos de secções diferentes", "A combo joins items from different sections"))
    j._juntar_combo(["agua", "bolo"], "")
    esperar(a, lambda: False, 1.2)
    g.segundos(2.0, T("«Etiquetas de levantamento…» abre as etiquetas do preçário", "“Pick-up tickets…” opens the price list's tickets"))
    j._etiquetas()
    et = a.w_extras["etiquetas"]
    et.geometry("+150+50")
    et.attributes("-topmost", True)
    esperar(a, lambda: et._foto is not None, 10)
    g.segundos(2.0)
    g.legenda = T("Diga onde se levanta cada secção: o bar, a cozinha…", "Say where each section is picked up: the bar, the kitchen…")
    for sec, nome in zip(et.secoes(), (T("Bar", "Bar"), T("Cozinha", "Kitchen"), T("Doces", "Sweets"), T("Jogos", "Games"), T("Extras", "Extras"))):
        g.escrever(et.v_zona[sec], nome, 0.8)
    esperar(a, lambda: not et._espera, 4)
    g.segundos(2.4)
    g.legenda = T("Escolha quantas etiquetas de cada artigo imprimir", "Choose how many tickets of each item to print")
    g.escrever(et.v_copias, "10", 1)
    esperar(a, lambda: not et._espera, 4)
    g.segundos(3.0, T("24 por folha A4, com guias de corte e uma cor por zona", "24 per A4 sheet, with cutting guides and one color per zone"))


def cena_editor(a, g, T):
    g.segundos(2.0, T("Sem Canva? Desenhe a sua rifa no editor", "No Canva? Design your ticket in the editor"))
    g.segundos(1.2, T("Menu «Extras» → «Editor de modelos…»", "Menu “Extras” → “Template editor…”"))
    j = abrir(a, "editor", extras.EditorTemplates, "960x600+150+70")
    esperar(a, lambda: j._foto is not None, 8)
    g.segundos(2.4, T("Começa com um modelo de rifa com talão", "It starts with a sample ticket with a stub"))
    titulo = next(e for e in j.m.elementos if e.texto == i18n.t("web_editor_ex_titulo"))
    x0, y0, x1, y1 = j.m.caixa(titulo.id)
    px, py = j._px((x0 + x1) / 2, (y0 + y1) / 2)
    j.tela.event_generate("<ButtonPress-1>", x=int(px), y=int(py))
    a.update()
    esperar(a, lambda: False, 0.5)
    g.legenda = T("Escolha um elemento e mude o texto", "Pick an element and change its text")
    g.escrever(j.var_texto, T("RIFA DE NATAL", "CHRISTMAS RAFFLE"), 2)
    esperar(a, lambda: not j._espera, 4)
    g.segundos(1.6)
    g.legenda = T("Arraste os elementos para o sítio (ou use as setas)", "Drag the elements into place (or use the arrow keys)")
    for i in range(1, 13):
        j.tela.event_generate("<B1-Motion>", x=int(px) + i * 8, y=int(py) + i)
        a.update()
        g.quadro()
        time.sleep(0.04)
    j.tela.event_generate("<ButtonRelease-1>", x=int(px) + 96, y=int(py) + 12)
    esperar(a, lambda: not j._espera, 4)
    g.segundos(2.0)
    g.legenda = T("Desfazer, refazer e duplicar", "Undo, redo and duplicate")
    j._a_desfazer()
    esperar(a, lambda: not j._espera, 4)
    g.segundos(1.4)
    j._a_refazer()
    j._a_duplicar()
    esperar(a, lambda: not j._espera, 4)
    g.segundos(2.0)
    j._a_apagar()
    j.acrescentar("retangulo")
    esperar(a, lambda: not j._espera, 4)
    g.segundos(2.0, T("Junte textos, retângulos, linhas e o número 0001 (uma ou duas vezes)",
                      "Add texts, rectangles, lines and the number 0001 (once or twice)"))
    j._a_apagar()
    g.segundos(1.0, T("«Usar este desenho»: o modelo e os algarismos ficam prontos", "“Use this template”: the template and the digits are ready"))
    j._usar()
    esperar(a, lambda: a.prep is not None)
    g.segundos(3.0)
    g.segundos(2.4, T("Só falta escolher os números e gerar", "All that is left is choosing the numbers and generating"))


def cena_marca(a, g, T):
    g.segundos(1.8, T("Marca própria: cor e logótipo", "Your brand: color and logo"))
    logo = Path(tempfile.mkdtemp(prefix="rifas-video-")) / "logotipo.png"
    Image.open(BASE.parent / "src" / "web" / "frontend" / "e2e" / "ficheiros" / "logotipo.png").save(logo)
    a.v_fim.set("20")
    j = abrir(a, "opcoes", extras.Opcoes, "+660+60")
    g.segundos(1.4, T("Menu «Extras» → «Séries, cor e logótipo…»", "Menu “Extras” → “Series, color and logo…”"))
    g.segundos(1.2, T("Escolha a cor dos números", "Choose the color of the numbers"))
    g.escrever(a.v_cor_numeros, "#C1121F", 2)
    g.segundos(1.4)
    g.segundos(1.2, T("Escolha o logótipo da associação (PNG ou JPG)", "Choose the association's logo (PNG or JPG)"))
    a.v_logo.set(str(logo))
    g.segundos(1.6)
    g.segundos(1.2, T("Escolha o canto e o tamanho", "Choose the corner and the size"))
    a.v_logo_pos.set("se")
    j.seg.set("↖")
    a.v_logo_tam.set("30")
    g.segundos(1.6)
    j.destroy()
    a._previa()
    esperar(a, lambda: a.st_titulo[0] == "previa_titulo_n")
    g.segundos(4.0, T("O logótipo e a cor aparecem em cada rifa", "The logo and the color appear on every ticket"))


def cena_pilha(a, g, T):
    """#498. Falta gravar em Windows com ecrã: só entra em CENAS (com UMA_RIFA) com o vídeo e com "windows" em `core/tutorial.py`, como a da cartela."""
    g.segundos(1.8, T("Numerar por pilha", "Number by stack"))
    a.v_fim.set("100")
    a._previa()
    esperar(a, lambda: a.st_titulo[0] == "previa_titulo_n")
    g.segundos(2.4, T("Folha a folha: os números seguem ao longo da folha", "Sheet by sheet: the numbers run across the sheet"))
    j = abrir(a, "opcoes", extras.Opcoes, "+660+60")
    g.segundos(1.4, T("Menu «Extras» → «Séries, cor e logótipo…» → «Ordem dos números»", "Menu “Extras” → “Series, color and logo…” → “Order of the numbers”"))
    a.v_por_pilha.set(True)
    g.segundos(1.6, T("Escolha «Por pilha»", "Choose “By stack”"))
    j.destroy()
    a._previa()
    esperar(a, lambda: a.st_titulo[0] == "previa_titulo_pilha")
    g.segundos(4.2, T("Corte juntas as folhas do PDF: cada monte sai por ordem", "Cut the PDF's sheets together: every pile comes out in order"))


def cena_verso(a, g, T):
    """#504. Falta gravar em Windows com ecrã: só entra em CENAS (com UMA_RIFA) com o vídeo e com "windows" em `core/tutorial.py`, como a da cartela."""
    g.segundos(1.8, T("Texto no verso do bilhete", "Text on the back of the ticket"))
    j = abrir(a, "opcoes", extras.Opcoes, "+660+60")
    g.segundos(1.4, T("Menu «Extras» → «Séries, cor e logótipo…» → «Texto do verso»", "Menu “Extras” → “Series, color and logo…” → “Text on the back”"))
    a.v_verso.set(T("Os prémios levantam-se até 31 de janeiro na sede.\nContacto: geral@exemplo.pt", "Collect prizes by January 31 at the club.\nContact: info@example.com"))
    g.segundos(2.0, T("Escreva as regras ou os contactos", "Type the rules or the contact details"))
    j.destroy()
    a._previa()
    esperar(a, lambda: a.st_titulo[0] == "previa_titulo_n")
    g.segundos(4.2, T("Depois de cada folha vem a do verso: imprima dos dois lados", "Each sheet is followed by its back: print on both sides"))


def cena_picotadas(a, g, T):
    """#505. Falta gravar em Windows com ecrã: só entra em CENAS (com UMA_RIFA) com o vídeo e com "windows" em `core/tutorial.py`, como a da cartela."""
    g.segundos(1.8, T("Folhas já picotadas", "Pre-perforated sheets"))
    a.v_picotada.set("a4-85x54")
    g.segundos(2.4, T("Em «Folha já picotada», escolha o formato pelas medidas", "Under “Pre-perforated sheet”, pick the format by its size"))
    g.legenda = T("Imprima a página de teste e escreva quanto desviar", "Print the test page and type how far to shift")
    g.escrever(a.v_desvio_x, "1,5", 1)
    g.segundos(1.8)
    a._previa()
    esperar(a, lambda: a.st_titulo[0] == "previa_titulo_n")
    g.segundos(3.6, T("Cada rifa cai no seu cartão", "Each ticket lands on its card"))


def cena_barras(a, g, T):
    """#506. Falta gravar em Windows com ecrã: só entra em CENAS (com o desenho da galeria) com o vídeo e com "windows" em `core/tutorial.py`, como a da cartela."""
    g.segundos(1.8, T("Código de barras no bilhete", "Barcode on the ticket"))
    a.usar_galeria("bosque", core.galeria.criar_template("bosque", core.galeria.Textos()), core.galeria.criar_algarismos())
    esperar(a, lambda: a.info is not None)
    a.v_barras.set(True)
    g.segundos(2.6, T("Em «Opções», ligue «Código de barras com o número»", "Under “Options”, turn on “Barcode with the number”"))
    a._previa()
    esperar(a, lambda: a.st_titulo[0] == "previa_titulo_n")
    g.segundos(3.6, T("Um leitor escreve o número por si", "A scanner types the number for you"))


def cena_textos(a, g, T):
    """#507. Falta gravar em Windows com ecrã: só entra em CENAS com o vídeo e com "windows" em `core/tutorial.py`, como a da cartela. Nomes inventados."""
    g.segundos(1.8, T("Um nome em cada bilhete", "A name on each ticket"))
    a._abrir_extra("opcoes", extras.Opcoes)
    a.v_fim.set("5")
    tabela = core.textos_bilhete.ler_tabela(T("Nome;Mesa\nAna Exemplo;1\nRui Modelo;1\nEva Amostra;2\nIvo Ensaio;2\nLia Teste;3\n",
                                              "Name;Table\nAnn Example;1\nRay Model;1\nEve Sample;2\nIan Trial;2\nLee Test;3\n"))
    a.w_extras["opcoes"]._usar_textos((tabela, 0))
    g.segundos(3.0, T("Cada linha da folha de cálculo dá um bilhete", "Each spreadsheet row makes one ticket"))
    a._previa()
    esperar(a, lambda: a.st_titulo[0] == "previa_titulo_n")
    g.segundos(3.6, T("A lista não fica guardada", "The list is not stored"))


def cena_pulseiras(a, g, T):
    """#516. Falta gravar em Windows com ecrã: só entra em CENAS com o vídeo e com "windows" em `core/tutorial.py`, como a da cartela."""
    g.segundos(1.8, T("Pulseiras numeradas", "Numbered wristbands"))
    a._abrir_extra("numeradas", extras.EtiquetasNumeradas)
    janela = a.w_extras["numeradas"]
    janela._mudar_formato(next(r for r, k in janela.rotulos.items() if k == core.etiquetas.FORMATO_PULSEIRA))
    janela.m_formato.set(next(r for r, k in janela.rotulos.items() if k == core.etiquetas.FORMATO_PULSEIRA))
    g.segundos(3.0, T("Escolha «Pulseira de papel»", "Pick “Paper wristband”"))
    janela._usar()
    esperar(a, lambda: a.info is not None)
    a.v_marcas.set(True)
    a._previa()
    esperar(a, lambda: a.st_titulo[0] == "previa_titulo_n")
    g.segundos(3.6, T("Dez por folha, com a cola em branco", "Ten per sheet, glue end blank"))


def cena_passo(a, g, T):
    """#503. Falta gravar em Windows com ecrã: só entra em CENAS (com UMA_RIFA) com o vídeo e com "windows" em `core/tutorial.py`, como a da cartela."""
    g.segundos(1.8, T("Numerar de 2 em 2 e sufixo", "Count by 2 and suffix"))
    a.v_fim.set("100")
    j = abrir(a, "opcoes", extras.Opcoes, "+660+60")
    g.segundos(1.4, T("Menu «Extras» → «Séries, cor e logótipo…»", "Menu “Extras” → “Series, color and logo…”"))
    g.legenda = T("«De quanto em quanto»: 2", "“Count by”: 2")
    g.escrever(a.v_passo, "2", 1)
    g.segundos(1.4)
    g.legenda = T("«Sufixo»: um texto depois dos algarismos", "“Suffix”: a text after the digits")
    g.escrever(a.v_sufixo, "-A", 1)
    g.segundos(1.4)
    j.destroy()
    g.segundos(3.0, T("O resumo diz os números e o último que existe: 0099-A", "The summary shows the numbers and the last one that exists: 0099-A"))
    a._previa()
    esperar(a, lambda: a.st_titulo[0] == "previa_titulo_n")
    g.segundos(3.6, T("Só saem os ímpares, no bilhete e no talão", "Only odd numbers are printed, on the ticket and on the stub"))


def cena_cartela(a, g, T):
    """#371. Falta gravar em Windows com ecrã: só entra em CENAS com o vídeo e com "windows" em `core/tutorial.py` (tests/test_funcionalidades.py)."""
    g.segundos(1.8, T("Cartela de 100 números", "100-number raffle sheet"))
    g.segundos(1.2, T("Menu «Extras» → «Cartela de 100 números…»", "Menu “Extras” → “100-number raffle sheet…”"))
    j = abrir(a, "cartela", extras.Cartela, "+120+40")
    esperar(a, lambda: j._foto is not None)
    g.legenda = T("Título, prémio, preço e data são opcionais", "Title, prize, price and date are optional")
    g.escrever(j.campos["titulo"], T("Rifa da Turma", "Class raffle"), 2)
    g.escrever(j.campos["premio"], T("Cabaz de Natal", "Christmas hamper"), 2)
    g.escrever(j.campos["preco"], T("1,50", "1.50"), 1)
    g.segundos(2.4, T("Cada quadrado tem espaço para o nome, escrito à mão", "Each square has room for a handwritten name"))
    j.v_inicio.set(1)
    g.segundos(2.0, T("De 00 a 99 ou de 1 a 100", "From 00 to 99 or from 1 to 100"))
    j._sorteio()
    g.segundos(3.0, T("No fim, o sorteio abre com os números certos", "At the end, the draw opens with the right numbers"))
    a.w_extras["sorteio"].destroy()
    j.destroy()


def cena_crachas(a, g, T):
    """#514. Falta gravar em Windows com ecrã: só entra em CENAS com o vídeo e com "windows" em `core/tutorial.py`, como a da cartela."""
    g.segundos(1.8, T("Crachás, certificados e marcadores", "Badges, certificates and place cards"))
    g.segundos(1.2, T("Menu «Extras» → «Crachás e certificados…»", "Menu “Extras” → “Name badges and certificates…”"))
    j = abrir(a, "crachas", extras.Crachas, "+120+40")
    j.nomes.insert("1.0", "Ana Sá\nRui Gomes\nBeatriz Lima")
    j.campos["evento"].set(T("Festa da Escola", "School party"))
    esperar(a, lambda: j._foto is not None)
    g.segundos(3.0, T("Dez crachás por folha, com marcas de corte", "Ten badges per sheet, with cut marks"))
    j.v_tipo.set("mesa")
    g.segundos(2.4, T("Marcadores de mesa, para dobrar", "Folding table place cards"))
    j.v_tipo.set("certificado")
    g.segundos(2.8, T("Certificados com data e assinatura", "Certificates with date and signature"))
    j.destroy()


def cena_bingo(a, g, T):
    """#513. Falta gravar em Windows com ecrã: só entra em CENAS com o vídeo e com "windows" em `core/tutorial.py`, como a da cartela."""
    g.segundos(1.8, T("Cartões de bingo", "Bingo cards"))
    g.segundos(1.2, T("Menu «Extras» → «Cartões de bingo…»", "Menu “Extras” → “Bingo cards…”"))
    j = abrir(a, "bingo", extras.Bingo, "+120+40")
    j.v_evento.set(T("Festa da Escola", "School party"))
    esperar(a, lambda: j._foto is not None)
    g.segundos(3.0, T("Todos diferentes, com número e código", "All different, with a number and a code"))
    j.v_tipo.set("90")
    g.segundos(2.4, T("De 75 números, de 90 ou com palavras", "75 numbers, 90 numbers or words"))
    j.destroy()


def cena_entrega(a, g, T):
    """#499. Falta gravar em Windows com ecrã: só entra em CENAS com o vídeo e com "windows" em `core/tutorial.py`, como a da cartela."""
    g.segundos(1.8, T("Folha de entrega aos vendedores", "Handout sheet for sellers"))
    a.v_fim.set("120")
    a.e_nome.delete(0, "end")
    a.e_nome.insert(0, T("Rifa de Natal", "Christmas raffle"))
    a.v_nome.set(a.e_nome.get())
    g.segundos(1.2, T("Menu «Extras» → «Folha de entrega (PDF)…»", "Menu “Extras” → “Handout sheet (PDF)…”"))
    j = abrir(a, "entrega", extras.FolhaDeEntrega, "+300+90")
    g.segundos(2.4, T("Diga quantos bilhetes leva cada bloco", "Enter how many tickets each book holds"))
    pasta = Path(tempfile.mkdtemp(prefix="rifas-video-"))
    filedialog.asksaveasfilename = lambda **k: str(pasta / k["initialfile"])
    a._exportar_entrega(j.v_por_bloco.get())
    g.segundos(3.4, T("Uma linha por bloco, para o vendedor assinar", "One row per book, for the seller to sign"))
    j.destroy()


def cena_guardados(a, g, T):
    """#266. Falta gravar em Windows com ecrã: só entra em CENAS (com UMA_RIFA) com o vídeo e com "windows" em `core/tutorial.py`, como a da cartela."""
    a.pasta_dados = Path(tempfile.mkdtemp(prefix="rifas-video-"))          # nunca os guardados de quem grava
    nome = T("Rifa de Natal", "Christmas raffle")
    g.segundos(1.8, T("Os meus guardados", "My saved raffles"))
    a.v_fim.set("500")
    a.v_prefixos.set("A-, B-")
    g.segundos(2.4, T("O modelo, os algarismos e as opções estão prontos", "The template, the digits and the options are ready"))
    g.segundos(1.2, T("Menu «Extras» → «Os meus guardados…»", "Menu “Extras” → “My saved raffles…”"))
    j = abrir(a, "guardados", extras.Guardados, "+300+90")
    g.legenda = T("Dê um nome e carregue em «Guardar como»", "Type a name and press “Save as”")
    g.escrever(j.v_nome, nome, 2)
    j.guardar()
    g.segundos(2.6)
    j.destroy()
    a._limpar_tudo()
    a.update()
    g.segundos(2.4, T("No ano seguinte (aqui, com tudo limpo)…", "Next year (here, with everything cleared)…"))
    j = abrir(a, "guardados", extras.Guardados, "+300+90")
    g.segundos(2.0, T("…carregue em «Usar»", "…press “Use”"))
    j.usar(j.lista[0])
    esperar(a, lambda: a.prep is not None)
    g.segundos(3.6, T("O modelo, os algarismos e as opções voltam", "The template, the digits and the options are back"))


def cena_sorteio(a, g, T):
    g.segundos(1.8, T("Sorteio verificável", "Verifiable draw"))
    g.segundos(1.2, T("Menu «Extras» → «Sorteio…»", "Menu “Extras” → “Draw…”"))
    j = abrir(a, "sorteio", extras.Sorteio, "+300+60")
    j.v_de.set("1")
    j.v_ate.set("500")
    j.v_quantos.set("3")
    g.segundos(2.4, T("O intervalo de números e quantos sortear", "The range of numbers and how many to draw"))
    g.legenda = T("O código público do sorteio: algo que ninguém controla, como a aleatoriedade do drand", "The public draw code: something nobody controls, like drand's randomness")
    g.escrever(j.v_semente, T("drand:5678901:9f2c4b7ae1d3", "drand:5678901:9f2c4b7ae1d3"), 2)
    g.segundos(1.0)
    j.sortear()
    g.segundos(3.2, T("Os números saem pela ordem do sorteio", "The numbers come out in draw order"))
    g.segundos(3.6, T("Quem repetir com os mesmos dados obtém sempre o mesmo resultado", "Anyone repeating it with the same data always gets the same result"))
    j.destroy()


def cena_visual(a, g, T):
    g.segundos(2.0, T("Temas visuais e Natal automático", "Visual themes and automatic Christmas"))
    g.segundos(1.4, T("Menu «Ver» → «Visual»", "Menu “View” → “Visual”"))
    for v in ("natal", "premiado", "natal"):
        a._definir_visual(v)
        esperar(a, lambda: False, 0.6)
        g.segundos(2.0, T("Premiado e Natal: a estrutura é a mesma, só mudam as cores", "Premiado and Natal: the layout is the same, only the colors change"))
    g.segundos(2.0, T("O claro e o escuro são independentes do tema", "Light and dark are independent of the theme"))
    a._definir_tema("dark")
    esperar(a, lambda: False, 0.6)
    g.segundos(2.0)
    a._definir_tema("light")
    esperar(a, lambda: False, 0.6)
    g.segundos(3.0, T("Em dezembro o Natal é o tema automático", "In December, Christmas is the automatic theme"))
    a._definir_visual("auto")


CENAS = {"series": (VARIAS, cena_series), "lista": (None, cena_lista), "marcas": (UMA_RIFA, cena_marcas), "galeria": (None, cena_galeria), "precario": (None, cena_precario), "vales": (None, cena_vales), "etiquetas": (None, cena_etiquetas), "editor": (None, cena_editor),
         "marca": (UMA_RIFA, cena_marca), "sorteio": (VARIAS, cena_sorteio), "visual": (VARIAS, cena_visual), "pedido": (None, cena_pedido)}


def main() -> int:
    ids = sys.argv[1:] or list(CENAS)
    app = A.App(usar_config=False)
    app.attributes("-topmost", True)           # o video fotografa o ecra: outra janela por cima (um jogo, o browser) estragava-o
    app.geometry(POS_APP)
    esperar(app, lambda: False, 0.6)
    SAIDA.mkdir(parents=True, exist_ok=True)
    for lg in ("pt", "en"):
        app._mudar_lingua(i18n.LINGUAS[lg])
        esperar(app, lambda: False, 0.6)
        app.geometry(POS_APP)
        for id_ in ids:
            ficheiros, cena = CENAS[id_]
            preparar(app, ficheiros)
            g = Gravador(app, SAIDA / f"windows_{id_}_{lg}.mp4")
            try:
                cena(app, g, lambda pt, en, lg=lg: pt if lg == "pt" else en)
                g.segundos(0.6, "")
            finally:
                g.fim()
            for j in list(app.w_extras.values()):
                try:
                    j.destroy()
                except Exception:
                    pass
            app.w_extras.clear()
            print(f"windows_{id_}_{lg}.mp4: {(SAIDA / f'windows_{id_}_{lg}.mp4').stat().st_size // 1024} KB", flush=True)
    app._definir_visual("auto")
    app.destroy()
    return 0


if __name__ == "__main__":
    sys.exit(main())
