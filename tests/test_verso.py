"""#504: o verso do bilhete. Um erro aqui sai impresso em centenas de folhas: le-se nos PDFs onde ficou cada letra do verso, vira-se a folha pela margem
comprida como faz a impressora e confirma-se que cai no bilhete certo, na parte de quem compra e com o cimo do mesmo lado. O sitio dos bilhetes na frente
tira-se dos numeros la impressos (e, com linhas a delimita-los, do desenho), nunca das contas do verso."""
import io
import re

import pypdfium2 as pdfium
import pytest
from PIL import Image

import core
from conftest import erro_de
from core import escolha_folha, ficha_encomenda, galeria, guardados, guardados_armazem, i18n, marca, pedido, pedido_ficheiro, qr, verso

TEXTO = "Os prémios levantam-se até 31 de janeiro.\nContacto: 912 345 678 · 0007"


@pytest.fixture(scope="module")
def da_galeria():
    textos = galeria.Textos("Rifa", "Escola", ("Cabaz", "Bola"), "Sorteio a 20 de dezembro")
    return {t: core.entradas.preparar_de_bytes(galeria.criar_template(d, textos, "pt", t), galeria.criar_algarismos())
            for t, d in (("grande", "bosque"), ("medio", "natal"), ("pequeno", "gala"))}


def _folha(prep, papel="A4", margem="5", porfolha="", marcas=False):
    return escolha_folha.preparado_com_folha(prep, escolha_folha.escolher_folha(prep.info, papel, margem, porfolha, marcas).disp)


def _letras(pdf, i: int) -> tuple:
    """((largura, altura), [(letra, x, y)]) da pagina `i`: o centro de cada letra (e dos espacos), y para baixo."""
    doc = pdfium.PdfDocument(pdf if isinstance(pdf, bytes) else str(pdf))
    pg = doc[i]
    tp, (larg, alt) = pg.get_textpage(), pg.get_size()
    x0, y0, *_ = pg.get_mediabox()
    letras = []
    for k in range(tp.count_chars()):
        c = tp.get_text_range(k, 1)
        a, b, d, e = tp.get_charbox(k)
        letras.append(("-" if c == "\ufffe" else c or " ", (a + d) / 2 - x0, alt - ((b + e) / 2 - y0)))          # U+FFFE: um hifen no fim da linha
    tp.close(); pg.close(); doc.close()                                                # noqa: E702
    return (larg, alt), letras


def _so_letras(letras: list) -> list:
    return [x for x in letras if x[0].strip()]


def _virada(letras: list, larg: float, alt: float) -> list:
    """O que se ve a contraluz: a folha virada pela margem comprida (a da direita/esquerda ao alto; a de cima/baixo deitada)."""
    return [(c, larg - x, y) if larg <= alt else (c, x, alt - y) for c, x, y in letras]


def _numeros(letras: list, digitos: int = 4) -> dict:
    """numero -> [centro] de cada vez que esta impresso na frente."""
    saida: dict = {}
    for m in re.finditer(rf"(?<!\d)\d{{{digitos}}}(?!\d)", "".join(c for c, *_ in letras)):
        pts = letras[m.start():m.end()]
        saida.setdefault(m[0], []).append((sum(p[1] for p in pts) / digitos, sum(p[2] for p in pts) / digitos))
    return saida


def _blocos(letras: list, tamanho: int) -> list:
    assert len(letras) % tamanho == 0
    return [letras[i:i + tamanho] for i in range(0, len(letras), tamanho)]


def _caixa(pts: list) -> tuple:
    return min(p[1] for p in pts), min(p[2] for p in pts), max(p[1] for p in pts), max(p[2] for p in pts)


def _prova(r, prep, nums_por_folha: list, zona: tuple) -> set:
    """`zona`: a parte do bilhete de quem compra em relacao ao numero principal, lida a mao no modelo direito: (x0, y0, x1, y1). Devolve as rotacoes vistas."""
    so_letras = re.sub(r"\s", "", TEXTO)
    rotacoes = set()
    for f, nums in enumerate(nums_por_folha):
        (larg, alt), frente = _letras(r.caminho, 2 * f)
        tam, atras = _letras(r.caminho, 2 * f + 1)
        assert tam == (larg, alt)
        achados = _numeros(frente)
        blocos = _blocos(_virada(_so_letras(atras), larg, alt), len(so_letras))
        assert len(blocos) == len(nums) and set(nums) <= set(achados)                  # um texto por bilhete impresso, nem mais nem menos
        for num, bloco in zip(nums, blocos):
            cadeia = "".join(c for c, *_ in bloco)
            assert sorted(cadeia) == sorted(so_letras)                                   # o PDFium pode ler as linhas por outra ordem
            talao, principal = _talao_e_principal(achados[num], prep)
            # o bilhete esta direito ou rodado 90 graus? Diz a linha que vai do numero do talao ao principal
            dx, dy = principal[0] - talao[0], principal[1] - talao[1]
            modelo = _no_modelo(prep)
            rodado = abs(dx - modelo[0]) + abs(dy - modelo[1]) > 6
            if rodado:                                                                 # anti-horario: (a, b) -> (b, -a)
                assert abs(dx - modelo[1]) + abs(dy + modelo[0]) <= 6
            rotacoes.add(90 if rodado else 0)
            # as letras do verso, vistas a contraluz, no referencial do bilhete direito
            no_bilhete = [(c, -(y - principal[1]), x - principal[0]) if rodado else (c, x - principal[0], y - principal[1]) for c, x, y in bloco]
            x0, y0, x1, y1 = _caixa(no_bilhete)
            assert zona[0] < x0 and zona[1] < y0 and x1 < zona[2] and y1 < zona[3], (num, (x0, y0, x1, y1), zona)
            # de cima para baixo como na frente e, a contraluz, da direita para a esquerda: quem vira o bilhete como uma pagina le-o direito
            i, j = cadeia.index("Osprémios"), cadeia.index("·0007")
            primeira, ultima = no_bilhete[i:i + 9], no_bilhete[j:j + 5]
            assert sum(p[2] for p in primeira) / 9 < sum(p[2] for p in ultima) / 5 - 3
            assert primeira[0][1] > primeira[-1][1]
    return rotacoes


def _no_modelo(prep) -> tuple:
    """(dx, dy) do numero do talao ao principal, no 1.o bilhete do modelo."""
    a, b = [s for s in prep.info.slots if s.campo == 1]
    ca, cb = a.caixa(0), b.caixa(0)
    ps = sorted([((ca.x0 + ca.x1) / 2, (ca.y0 + ca.y1) / 2), ((cb.x0 + cb.x1) / 2, (cb.y0 + cb.y1) / 2)])
    return ps[1][0] - ps[0][0], ps[1][1] - ps[0][1]


def _talao_e_principal(pontos: list, prep) -> tuple:
    """Nos modelos destes testes o talao esta a esquerda; rodado 90 graus, fica em baixo."""
    assert len(pontos) == 2
    mx, my = _no_modelo(prep)
    for a, b in (pontos, pontos[::-1]):
        dx, dy = b[0] - a[0], b[1] - a[1]
        if abs(dx - mx) + abs(dy - my) <= 6 or abs(dx - my) + abs(dy + mx) <= 6:
            return a, b
    raise AssertionError(pontos)


# ------------------------------------------------------------------ prova por coordenadas
# a zona de quem compra a volta do numero principal: medida nos modelos (bosque 535 x 152, talao de 62; natal e gala de meia largura, talao de 48)
@pytest.mark.parametrize("tamanho, papel, margem, porfolha, marcas, deitada", [
    ("grande", "A4", "5", "", False, False), ("grande", "A3", "8", "", True, True), ("grande", "Letter", "5", "3", True, False),
    ("medio", "A4", "5", "", False, False), ("medio", "A5", "3", "", True, False), ("medio", "A3", "5", "", False, None),
    ("pequeno", "A4", "10", "7", True, None), ("pequeno", "Legal", "3", "", True, None), ("pequeno", "A4", "20", "", False, None),
])
def test_em_folha_cada_verso_cai_no_seu_bilhete(tmp_path, da_galeria, tamanho, papel, margem, porfolha, marcas, deitada):
    prep = _folha(da_galeria[tamanho], papel, margem, porfolha, marcas)
    d = prep.disp
    if deitada is not None:
        assert (d.largura > d.altura) == deitada
    total = 2 * d.n + max(1, d.n // 2)                                                  # a ultima folha fica incompleta
    r = core.gerar(core.Trabalho(tmp_path, "R", 1, total, verso=TEXTO), prep)[0]
    assert r.ok, r.erros
    folhas = -(-total // d.n)
    assert r.paginas == 2 * folhas
    nums = [f"{i:04d}" for i in range(1, total + 1)]
    s = next(s for s in prep.info.slots if s.campo == 1 and s.rot == 0)
    cx, cy = (s.caixa(0).x0 + s.caixa(0).x1) / 2, (s.caixa(0).y0 + s.caixa(0).y1) / 2
    talao = 62 if tamanho == "grande" else 48
    zona = (talao - cx, -cy, prep.info.largura - cx, prep.info.altura - cy)
    vistas = _prova(r, prep, [nums[i:i + d.n] for i in range(0, total, d.n)], zona)
    assert vistas == {rot for *_, rot in d.posicoes}


def test_bilhetes_rodados_ao_alto_e_deitados(tmp_path, da_galeria):
    """A arrumacao mistura direitos e rodados: procuram-se folhas que os tenham, nas duas orientacoes."""
    vistos = set()
    for tamanho in ("grande", "medio", "pequeno"):
        for papel in ("A4", "A3", "A5", "Letter", "Legal"):
            for margem in ("0", "5", "12", "25"):
                try:
                    prep = _folha(da_galeria[tamanho], papel, margem)
                except core.ErroRifas:
                    continue
                d = prep.disp
                caso = (d.largura > d.altura, bool(d.rodadas), d.rodadas == d.n)
                if not d.rodadas or caso in vistos:
                    continue
                vistos.add(caso)
                s = next(s for s in prep.info.slots if s.campo == 1 and s.rot == 0)
                c = s.caixa(0)
                cx, cy, talao = (c.x0 + c.x1) / 2, (c.y0 + c.y1) / 2, 62 if tamanho == "grande" else 48
                pasta = tmp_path / f"{len(vistos)}"
                r = core.gerar(core.Trabalho(pasta, "R", 1, d.n, verso=TEXTO), prep)[0]
                assert r.ok
                _prova(r, prep, [[f"{i:04d}" for i in range(1, d.n + 1)]], (talao - cx, -cy, prep.info.largura - cx, prep.info.altura - cy))
    assert {deitada for deitada, *_ in vistos} == {True, False}, vistos


# zona do bilhete de quem compra em relacao ao centro do numero principal, medida no desenho de cada modelo (o traco do contorno e o picotado)
MODELOS = {"template_exemplo": ("digitos_exemplo.pdf", 5, (-388, -37, 86, 118)), "aleatorio_s1": ("aleatorio_s1_algarismos.pdf", 2, (-644, -254, 43, 23)),
           "aleatorio_s9": ("aleatorio_s9_algarismos.pdf", 12, (-181, -105, 45, 15))}


@pytest.mark.parametrize("modelo", MODELOS)
@pytest.mark.parametrize("por_pilha", [False, True])
def test_modelos_com_varios_bilhetes_por_pagina(tmp_path, fx, modelo, por_pilha):
    alg, n, zona = MODELOS[modelo]
    prep = core.preparar(fx(modelo + ".pdf"), fx(alg))
    digitos = len(prep.info.primeiro)
    total = 2 * n + max(1, n // 2)
    r = core.gerar(core.Trabalho(tmp_path, "R", 1, total, verso=TEXTO, por_pilha=por_pilha), prep)[0]
    assert r.ok, r.erros
    linhas = core.motor.linhas_de_numeros(1, total, n, 4, por_pilha)
    assert digitos in (4, 8) and [len(x) for x in linhas] == [n, n, total - 2 * n]
    _prova(r, prep, linhas, zona)


@pytest.mark.parametrize("larg, alt", [(595, 842), (842, 595), (500, 500)])
def test_virar_duas_vezes_da_a_frente(larg, alt):
    ret = (10, 20, 110, 70)
    assert verso.espelhar(verso.espelhar(ret, larg, alt), larg, alt) == ret
    assert all(verso.rotacao_espelhada(verso.rotacao_espelhada(r, larg, alt), larg, alt) == r for r in (0, 90, 180, 270))


def test_a_matriz_enche_o_retangulo_em_todas_as_rotacoes():
    ret = (10, 20, 110, 70)                                                             # 100 x 50, numa pagina de 200 de alto
    for rot in (0, 90, 180, 270):
        a, b, c, d, e, f = verso.matriz(ret, rot, 200)
        w, h = (100, 50) if rot % 180 == 0 else (50, 100)
        cantos = [(a * x + c * y + e, b * x + d * y + f) for x in (0, w) for y in (0, h)]
        assert (min(p[0] for p in cantos), min(p[1] for p in cantos), max(p[0] for p in cantos), max(p[1] for p in cantos)) == (10, 130, 110, 180)
        assert (a, b) == {0: (1, 0), 90: (0, 1), 180: (-1, 0), 270: (0, -1)}[rot]


# ------------------------------------------------------------------ onde acaba cada bilhete
def _modelo(caixas: list, numero, pagina=(595, 842), fundo=True, borda=True, desvio_do_picote=60, picote=True) -> bytes:
    """Um modelo feito a mao: `caixas` = [(x, y, w, h)] dos bilhetes (y para baixo); `numero` = onde vai o numero principal dentro de cada um."""
    from reportlab.pdfgen import canvas
    b = io.BytesIO()
    c = canvas.Canvas(b, pagesize=pagina)
    if fundo:
        c.setFillColorRGB(.8, .9, 1)
        c.rect(0, 0, *pagina, stroke=0, fill=1)
    c.setFillColorRGB(0, 0, 0)
    for i, (x, y, w, h) in enumerate(caixas, 1):
        yb = pagina[1] - y - h
        if borda:
            c.rect(x, yb, w, h)
        if picote:
            c.setDash(3, 3)
            c.line(x + desvio_do_picote, yb + 4, x + desvio_do_picote, yb + h - 4)
            c.setDash()
        c.setFont("Helvetica", 14)
        c.drawString(x + 10, yb + h / 2, f"{i:04d}")
        c.drawString(x + numero[0], yb + h - numero[1], f"{i:04d}")
    c.save()
    return b.getvalue()


def _partes(tmp_path, *a, **k) -> tuple:
    f = tmp_path / "m.pdf"
    f.write_bytes(_modelo(*a, **k))
    return core.motor.analisar_template(f).versos


def _dentro(parte: tuple, x: float, y: float, w: float, h: float) -> bool:
    return x < parte[0] < parte[2] < x + w and y < parte[1] < parte[3] < y + h


def test_uma_grelha_que_nao_esta_ao_centro_da_pagina(tmp_path):
    """Fundo de pagina inteira, margem de 15 pt em cima e 120 em baixo, colunas encostadas a direita: valem as linhas dos bilhetes, nao o centro."""
    caixas = [(80 + c * 255, 15 + l * 175, 245, 165) for l in range(4) for c in range(2)]
    partes = _partes(tmp_path, caixas, (190, 30))
    assert len(partes) == 8
    for p, (x, y, w, h) in zip(partes, caixas):
        assert _dentro(p, x + 60, y, w - 60, h) and p[2] - p[0] > (w - 60) * .8 and p[3] - p[1] > h * .8


def test_sem_fundo_vale_a_tinta(tmp_path):
    caixas = [(30, 40 + l * 150, 400, 140) for l in range(3)]
    partes = _partes(tmp_path, caixas, (330, 30), fundo=False)
    assert all(_dentro(p, x + 60, y, w - 60, h) for p, (x, y, w, h) in zip(partes, caixas))


def test_sem_picotado_o_texto_fica_a_seguir_ao_numero_do_talao(tmp_path):
    (p,) = _partes(tmp_path, [(50, 50, 400, 140)], (330, 30), picote=False, fundo=False)
    assert p[0] > 50 + 10 + 4 * 14 * .556 and p[2] < 450


def test_talao_a_direita_e_um_so_numero(fx, tmp_path):
    p = core.motor.analisar_template(fx("aleatorio_s3.pdf")).versos[0]                   # o picotado esta aos 663 pt; a direita dele e o talao
    assert p[2] < 663 and p[0] < 40
    from reportlab.pdfgen import canvas
    c = canvas.Canvas(str(tmp_path / "um.pdf"), pagesize=(300, 120))
    c.rect(1, 1, 298, 118)
    c.drawString(200, 60, "0001")
    c.save()
    (p,) = core.motor.analisar_template(tmp_path / "um.pdf").versos
    assert p[0] < 15 and p[2] > 285


def test_numeros_fora_de_uma_grelha_nao_se_adivinha(tmp_path):
    f = tmp_path / "torto.pdf"
    f.write_bytes(_modelo([(20, 20, 250, 140), (300, 90, 250, 140), (40, 300, 250, 140)], (190, 30)))
    info = core.motor.analisar_template(f)
    assert info.n_campos == 3 and info.versos == ()
    assert erro_de(verso.verificar, TEXTO, info)[1] == "err_verso_modelo"
    verso.verificar("", info)                                                           # sem texto nao ha nada a recusar


# ------------------------------------------------------------------ sem verso, tudo como antes
def test_sem_texto_os_bytes_sao_os_mesmos(tmp_path, fx, da_galeria):
    """Os bytes conferidos com o commit anterior a #504 (30 000 numeros, docs/MEDICOES.md); aqui, que o campo vazio nao muda nada."""
    prep = core.preparar(fx("template_exemplo.pdf"), fx("digitos_exemplo.pdf"))
    a = core.gerar(core.Trabalho(tmp_path / "a", "R", 1, 12), prep)[0]
    b = core.gerar(core.Trabalho(tmp_path / "b", "R", 1, 12, verso=verso.limpo(" \n\u200b\n ")), prep)[0]
    assert a.caminho.read_bytes() == b.caminho.read_bytes() and a.paginas == b.paginas == 3


def test_as_paginas_da_frente_sao_as_mesmas_com_e_sem_verso(tmp_path, da_galeria):
    from pypdf import PdfReader
    prep = _folha(da_galeria["grande"], marcas=True)
    com, sem = (PdfReader(str(core.gerar(core.Trabalho(tmp_path / str(i), "R", 1, 12, verso=v), prep)[0].caminho)) for i, v in enumerate((TEXTO, "")))
    assert [p.get_contents().get_data() for p in com.pages[::2]] == [p.get_contents().get_data() for p in sem.pages]
    assert all(b"/Bg" not in p.get_contents().get_data() and b" l S" not in p.get_contents().get_data() for p in com.pages[1::2])   # nem fundo nem marcas


def test_o_texto_entra_uma_so_vez_no_ficheiro(tmp_path, da_galeria):
    from pypdf import PdfReader
    prep = _folha(da_galeria["grande"])
    r = core.gerar(core.Trabalho(tmp_path, "R", 1, 52, verso=TEXTO), prep)[0]
    pgs = PdfReader(str(r.caminho)).pages[1::2]
    versos = {p["/Resources"]["/XObject"].raw_get("/Verso").idnum for p in pgs}
    conteudos = [p.raw_get("/Contents").idnum for p in pgs]
    assert len(versos) == 1 and len(set(conteudos[:-1])) == 1 and conteudos[-1] != conteudos[0]      # as folhas cheias partilham ate o conteudo


# ------------------------------------------------------------------ a verificacao
def test_um_numero_de_bilhete_escrito_no_verso_nao_confunde_a_verificacao(tmp_path, fx):
    prep = core.preparar(fx("template_exemplo.pdf"), fx("digitos_exemplo.pdf"))
    r = core.gerar(core.Trabalho(tmp_path, "R", 1, 10, verso="0001 0002 0003\n0004 9999"), prep)[0]
    assert r.ok and r.paginas == 4
    linhas = core.motor.linhas_de_numeros(1, 10, 5, 4)
    assert core.verificar(r.caminho, linhas, prep, 4, 2) == []
    assert core.verificar(r.caminho, linhas, prep, 4) != []                              # sem contar com o verso, faltam e sobram paginas
    assert core.verificar(r.caminho, linhas[::-1], prep, 4, 2) != []
    assert core.verificar(r.caminho, [linhas[0], linhas[1][:4]], prep, 4, 2) != []       # um verso a mais na ultima folha


def test_logotipo_qr_series_e_varios_ficheiros(tmp_path, da_galeria):
    prep = _folha(da_galeria["grande"], marcas=True)
    b = io.BytesIO()
    Image.new("RGB", (40, 40), (200, 0, 0)).save(b, "PNG")
    tr = core.Trabalho(tmp_path, "R", 1, 12, por_ficheiro=5, prefixos=("A-", "B-"), verso=TEXTO, marca=marca.ler_logotipo(b.getvalue(), "", 25),
                       qr=qr.Qr("https://exemplo.pt", b"chave-de-teste-comprida", "Rifa"), assinatura="exemplo.pt")
    feitas = []
    res = core.gerar(tr, prep, progresso=lambda a, t: feitas.append((a, t)))
    assert [(r.paginas, r.ok) for r in res] == [(2, True), (2, True), (2, True)] * 2
    assert feitas[-1] == (12, 12) and feitas[0] == (2, 12)


# ------------------------------------------------------------------ o texto: cabe inteiro ou avisa
def test_o_texto_comprido_encolhe_e_por_fim_e_recusado(fx):
    info = core.motor.analisar_template(fx("aleatorio_s5.pdf"))                         # 24 bilhetes numa A5
    larg, alt = verso.caixa_do_texto(info)
    tamanhos = []
    for n in range(1, 30):
        texto = " ".join(["Regulamento do sorteio."] * n)[:600].strip()
        try:
            a = verso.arranjar(texto, larg, alt)
        except core.ErroRifas as e:
            assert e.chave == "err_verso_comprido"
            break
        tamanhos.append(a.tamanho)
        assert " ".join(t for t, _ in a.linhas) == texto                                 # nada se perdeu
        assert len(a.linhas) * a.tamanho * verso.ENTRELINHA <= alt + 1e-6
        for t, f in a.linhas:
            from reportlab.pdfbase.pdfmetrics import stringWidth
            assert stringWidth(t, f, a.tamanho) <= larg + 1e-6
    else:
        raise AssertionError("coube tudo")
    assert tamanhos == sorted(tamanhos, reverse=True) and tamanhos[0] == verso.TAMANHO_MAX and tamanhos[-1] >= verso.TAMANHO_MIN
    e = erro_de(verso.verificar, "x " * 299, info)
    assert e[1] == "err_verso_comprido"


def test_gerar_recusa_antes_de_escrever_seja_o_que_for(tmp_path, fx):
    prep = core.preparar(fx("aleatorio_s5.pdf"), fx("aleatorio_s5_algarismos.pdf"))
    for texto, chave in (("Regulamento " * 50, "err_verso_comprido"), ("Olá 🎉", "err_verso_letra"), ("नमस्ते", "err_verso_letra")):
        assert erro_de(core.gerar, core.Trabalho(tmp_path / "x", "R", 1, 12, verso=verso.limpo(texto)), prep)[1] == chave
    assert not list(tmp_path.rglob("*.pdf"))


@pytest.mark.parametrize("texto", ["Правила: призы до 31 января.", "Κανόνες: δώρα έως 31/1", "奖品请于一月三十一日前领取。" * 6, "賞品は一月三十一日まで。", "경품은 1월 31일까지",
                                   "Nagrody odbierz do 31 stycznia. Żółć", "https://www.exemplo.pt/" + "regulamento-do-sorteio-" * 6, "(a) \\ (b)"])
def test_as_linguas_e_os_enderecos_compridos_saem_inteiros(tmp_path, da_galeria, texto):
    prep = _folha(da_galeria["medio"])
    r = core.gerar(core.Trabalho(tmp_path, "R", 1, 1, verso=texto), prep)[0]
    assert r.ok
    assert "".join(c for c, *_ in _so_letras(_letras(r.caminho, 1)[1])) == re.sub(r"\s", "", texto)


def test_cada_paragrafo_pode_ter_a_sua_letra_mas_uma_que_falta_avisa_se():
    a = verso.arranjar("Żółć\n奖品请领取", 200, 100)
    assert len({f for _, f in a.linhas}) == 2 and "?" not in "".join(t for t, _ in a.linhas)
    e = erro_de(verso.verificar, "Prémios\nשלום 912345678")
    assert e[1] == "err_verso_letra"
    with pytest.raises(core.ErroRifas) as x:
        verso.verificar("Contacto secreto 912345678 שלום")
    for lg in i18n.LINGUAS:
        assert "912345678" not in x.value.em(lg) and "secreto" not in x.value.em(lg) and "ש" in x.value.em(lg)
    assert x.value.onde == "verso" and len(x.value.params["car"]) == 1


def test_o_texto_limpo():
    assert verso.limpo("\r\n  Regras   gerais \r\n\r\nCafe\u0301\u200b\t2️⃣\n\n") == "Regras gerais\n\nCafé 2\u20e3"
    assert verso.limpo(" \n ") == ""


# ------------------------------------------------------------------ resumo, ficha, pre-visualizacao, guardar
def test_o_resumo_e_a_ficha_contam_folhas_e_paginas(tmp_path):
    tr = core.Trabalho(tmp_path, "R", 1, 23, verso=TEXTO)
    sem = core.Trabalho(tmp_path, "R", 1, 23)
    with i18n.com_lingua("pt"):
        assert pedido.resumo_do_pedido(tr, 5, True)[0] == "23 números · 1 PDF com 10 páginas · frente e verso: 5 folhas de papel"
        assert pedido.resumo_do_pedido(tr, 5, True, "A4")[0] == "23 números · 1 PDF com 5 folhas de papel A4 · frente e verso"
        assert pedido.resumo_do_pedido(sem, 5, True)[0] == "23 números · 1 PDF com 5 páginas"
        assert pedido.resumo_do_pedido(core.Trabalho(tmp_path, "R", 1, 3, verso=TEXTO), 5, True)[0].endswith("2 páginas · frente e verso: 1 folha de papel")
    assert ficha_encomenda.quantidade_e_paginas(tr, 5) == (23, 10) and ficha_encomenda.quantidade_e_paginas(sem, 5) == (23, 5)


def test_a_ficha_com_tudo_cabe_numa_pagina_em_todas_as_linguas():
    pytest.importorskip("fastapi", reason="a webapp precisa do grupo `web` (uv sync)")
    from pypdf import PdfReader
    from web import rotas
    for lg in i18n.LINGUAS:
        rotulos = {**rotas._rotulos_ficha(lg, True, 6000), "rodape": "RODAPE"}
        paginas = PdfReader(io.BytesIO(ficha_encomenda.gerar(ficha_encomenda.Pedido(30000, 12000, "", True, True), rotulos))).pages
        alturas = {}
        paginas[0].extract_text(visitor_text=lambda t, _cm, tm, _f, _s: alturas.setdefault(tm[5], t) if t.strip() else None)
        *corpo, rodape = sorted((y for y, t in alturas.items()), reverse=True)
        assert len(paginas) == 1 and corpo[-1] > rodape + 14, (lg, corpo[-1])
        assert "6000" in rotulos["verso"]


def test_a_previa_traz_a_frente_e_o_verso(tmp_path, da_galeria):
    prep = _folha(da_galeria["grande"])
    tr = core.Trabalho(tmp_path, "R", 1, 12, verso=TEXTO)
    previa = core.pdf_da_previa(prep, 1, 4, 12, verso=TEXTO)
    real = core.gerar(tr, prep)[0].caminho
    assert [_letras(previa, i) for i in (0, 1)] == [_letras(real, i) for i in (0, 1)]
    a, b = Image.open(io.BytesIO(pedido.previa_png(prep, tr, 60))), Image.open(io.BytesIO(core.png_de_pagina(previa, 60)))
    assert a.width == b.width and a.height > 2 * b.height


def test_guardar_e_abrir_o_pedido(tmp_path):
    campos = {"inicio": "1", "fim": "9", "verso": TEXTO}
    assert pedido_ficheiro.de_bytes(pedido_ficheiro.para_bytes(campos)) == campos
    assert "verso" not in pedido_ficheiro.de_bytes(pedido_ficheiro.para_bytes({**campos, "verso": "x" * 601}))
    assert erro_de(pedido_ficheiro.normalizar, {"verso": "x" * 601})[1] == "err_verso_comprido"
    g = guardados_armazem.de_pedido("R", campos, "", "", 1)
    assert guardados_armazem.para_pedido(g)["verso"] == TEXTO and "verso" not in guardados.opcoes(guardados.Guardado("velho"))
