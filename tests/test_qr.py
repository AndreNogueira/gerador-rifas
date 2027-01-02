"""M6: QR de verificacao por bilhete: o codigo assinado (sem base de dados) e o desenho vetorial no PDF."""
import importlib.util
import io
import re

import pytest
from pypdf import PdfReader

import core
from core import qr
from conftest import numeros_pdf

# o segno so e preciso no servidor (grupo `web`): o venv 3.13 da app Windows nao o tem e salta o que o usa
requer_segno = pytest.mark.skipif(importlib.util.find_spec("segno") is None, reason="precisa do `segno` (uv sync)")
CHAVE = b"uma-chave-so-do-servidor-1234567890"
BASE = "https://rifas.exemplo.pt"


# ------------------------------------------------------------------ o codigo
def test_codigo_ida_e_volta_so_com_a_mesma_chave():
    c = qr.codigo(CHAVE, "Rifa Natal", "A-", "0042")
    assert re.fullmatch(r"[A-Z2-7]+\.[A-Z2-7]+", c)                                       # so A-Z, 2-7 e o ponto: cabe no modo alfanumerico
    assert qr.verificar(CHAVE, c) == ("Rifa Natal", "A-", "0042")
    assert qr.verificar(CHAVE, c.lower()) == ("Rifa Natal", "A-", "0042")                  # o endereco pode vir em minusculas
    assert qr.verificar(b"outra-chave-completamente-diferente", c) is None
    assert qr.codigo(CHAVE, "Rifa Natal", "A-", "0042") == c                               # determinista


def test_um_codigo_alterado_ou_lixo_nunca_valida_nem_levanta():
    c = qr.codigo(CHAVE, "Rifa", "", "0001")
    parte, assinatura = c.split(".")
    maus = [c[:-1] + ("A" if c[-1] != "A" else "B"),                                       # assinatura mexida
            qr.codigo(CHAVE, "Rifa", "", "0002").split(".")[0] + "." + assinatura,         # outro numero com a assinatura do 1
            parte, "." + assinatura, parte + ".", "", ".", "!!!.???", "A" * 500, "\x00\x01.\x02", parte + "." + assinatura + "." + assinatura,
            "MFRGG===.AAAA"]
    for m in maus:
        assert qr.verificar(CHAVE, m) is None, m


def test_so_se_aceita_o_que_o_servico_emitiu_mesmo_com_a_chave_certa():
    # um payload mal formado, mesmo assinado, nao e um bilhete (o formato e estrito)
    for evento, serie, numero in (("x", "9", "0001"), ("x", "A", "abc"), ("x" * 40, "A", "1"), ("", "A|B", "1")):
        payload = "|".join((evento, serie, numero)).encode()
        codigo = f"{qr._b32(payload)}.{qr._assinar(CHAVE, payload)}"
        assert qr.verificar(CHAVE, codigo) is None, (evento, serie, numero)


def test_evento_limpo_deixa_so_ascii_seguro_ate_ao_limite():
    assert qr.evento_limpo("Rifa de Natal 2026!") == "Rifa de Natal 2026"
    assert qr.evento_limpo("Ação Ñandú <b>x</b>") == "Acao Nandu bxb"                         # decisão do dono (#462): sai só o acento
    assert qr.evento_limpo("  a   b  ") == "a b" and qr.evento_limpo("日本語") == ""


def test_perde_letras_so_quando_o_qr_deixa_de_fora_parte_do_nome():
    assert qr.perde_letras("Праздник хора") and qr.perde_letras("Festa 日本") and qr.perde_letras("Κλήρωση")
    for nome in ("", "Festa de São João", "Straße 2026!", "x" * 500, "Natal 🎄", "a - b"):
        assert not qr.perde_letras(nome), nome


@pytest.mark.parametrize("nome, limpo", [
    ("Festa de São João", "Festa de Sao Joao"), ("Sa\u0303o Joa\u0303o", "Sao Joao"), ("São João", "Sao Joao"),       # o acento junto ou à parte
    ("Straße", "Strasse"), ("Łódź", "Lodz"), ("Smørrebrød", "Smorrebrod"), ("Đà Nẵng", "Da Nang"), ("Ægir œuvre", "AEgir oeuvre"),
    ("Işık", "Isik"), ("1.ª Rifa", "1a Rifa"), ("½ dúzia", "duzia"),                                                    # «½» não vira «12»
    ("Праздник 2026", "2026"), ("Γιορτή", ""), ("축제", ""), ("お祭り", ""), ("मेला", ""),                                 # sem letras ASCII correspondentes
    ("ß" * 16, "s" * qr.MAX_EVENTO), ("ﷺ" * 16, "")])
def test_o_nome_perde_so_o_acento_e_nunca_passa_do_limite(nome, limpo):
    assert qr.evento_limpo(nome) == limpo and qr.evento_limpo(limpo) == limpo
    assert qr.verificar(CHAVE, qr.codigo(CHAVE, nome, "A-", "0042")) == (limpo, "A-", "0042")


def test_os_bilhetes_impressos_com_o_nome_sem_as_letras_acentuadas_continuam_validos():
    """Feitos antes da #462, com o nome «Festa de São João»: o nome vai dentro do código, por isso continuam a mostrar o que levavam."""
    assert qr.ler(CHAVE, "IZSXG5DBEBSGKICTN4QEU33PPRAS27BQGA2DE.ZNNF2RUPTN6R3OWM") == ("Festa de So Joo", "A-", "0042", "")
    assert qr.ler(CHAVE, "75L6BTK6Z5DGK43UMEQGIZJAKNXSASTPN56ECLL4GAYDIMQ.6AZY72JGD4U3QUAL") == ("Festa de So Joo", "A-", "0042", ID)


@requer_segno
def test_o_url_vai_em_maiusculas_e_o_qr_e_pequeno():
    q = qr.Qr(BASE, CHAVE, "Rifa Natal")
    u = qr.url(q, "A-", "0001")
    assert u == u.upper() and u.startswith("HTTPS://RIFAS.EXEMPLO.PT/V/") and len(u) < 100
    m = qr.modulos(u)
    assert len(m) == len(m[0]) and len(m) <= 37                                          # versao <= 5 no modo alfanumerico
    assert qr.modulos(u) == m                                                            # determinista (mascara fixa)
    assert qr.modulos(qr.url(q, "A-", "0002")) != m


# ------------------------------------------------------------------ o identificador de cada rifa (#383)
ID, OUTRO = "K7QM2XWP", "ABCDEFG7"
# feitos antes de haver identificador: estes bilhetes ja estao impressos
IMPRESSOS = [("KJUWMYJAJZQXIYLMPRAS27BQGA2DE.2A7LGIXXAHGZDK5K", ("Rifa Natal", "A-", "0042")),
             ("PR6DC.5DZPN5YO27YX6NLV", ("", "", "1")),
             ("KJUWMYJAMRSSATTBORQWYIBSGB6ECQSDIRCS27BRGIZTINJWG44DSMBRGI.XWJJJAYXP4HGTKFH", ("Rifa de Natal 20", "ABCDE-", "123456789012"))]


@pytest.mark.parametrize("impresso, bilhete", IMPRESSOS)
def test_os_codigos_ja_impressos_continuam_a_valer_e_a_fazer_se_iguais(impresso, bilhete):
    assert qr.ler(CHAVE, impresso) == (*bilhete, "") and qr.verificar(CHAVE, impresso) == bilhete
    assert qr.codigo(CHAVE, *bilhete) == impresso                                          # sem identificador, reimprimir da o mesmo codigo


def test_duas_rifas_com_o_mesmo_nome_e_numeros_tem_codigos_diferentes():
    a, b, sem = (qr.codigo(CHAVE, "Rifa Natal", "A-", "0042", i) for i in (ID, OUTRO, ""))
    assert len({a, b, sem}) == 3 and re.fullmatch(r"[A-Z2-7]+\.[A-Z2-7]+", a)
    assert qr.ler(CHAVE, a) == ("Rifa Natal", "A-", "0042", ID) and qr.ler(CHAVE, b.lower()).identificador == OUTRO
    assert qr.codigo(CHAVE, "Rifa Natal", "A-", "0042", ID) == a                           # com o mesmo identificador reimprime-se a mesma rifa
    assert qr.ler(CHAVE, a.split(".")[0] + "." + b.split(".")[1]) is None and qr.ler(b"outra-chave-completamente-diferente", a) is None


def test_um_identificador_cortado_nunca_vale_mesmo_assinado():
    for payload in (b"\xff", b"\xffabc", b"\xffabcde", b"\xffabcdeRifa|A-", b"\xfe12345Rifa|A-|0001"):
        assert qr.ler(CHAVE, f"{qr._b32(payload)}.{qr._assinar(CHAVE, payload)}") is None, payload


def test_o_identificador_aceita_se_como_uma_pessoa_o_escreve():
    assert qr.identificador_limpo(" k7qm-2xwp ") == qr.identificador_limpo("K7QM 2XWP") == ID and qr.identificador_limpo(" ") == ""
    assert qr.identificador_legivel(ID) == "K7QM-2XWP" and qr.identificador_legivel("") == ""
    for mau in ("K7QM", "K7QM-2XW0", "K7QM-2XWPA", "K7QM|2XWP", "ÀÀÀÀÀÀÀÀ"):
        with pytest.raises(core.ErroRifas) as e:
            qr.identificador_limpo(mau)
        assert e.value.chave == "err_qr_id"


@requer_segno
@pytest.mark.parametrize("base, evento, serie, numero, modulos", [
    ("https://gerador-rifas.onrender.com", "Rifa de Natal", "A-", "0001", 33),              # um caso comum: o mesmo tamanho de QR
    ("https://gerador-rifas.onrender.com", "Rifa de Natal 20", "ABCDE-", "123456789012", 37)])      # o maior possivel: um degrau acima
def test_o_identificador_quase_nao_aperta_o_qr(base, evento, serie, numero, modulos):
    q = qr.Qr(base, CHAVE, evento, identificador=ID)
    assert len(qr.modulos(qr.url(q, serie, numero))) == modulos


# ------------------------------------------------------------------ o desenho
@pytest.fixture(scope="module")
def prep1(fx):
    return core.preparar(fx("template_exemplo_1_rifa.pdf"), fx("digitos_exemplo.pdf")).com_folha("A4", 5)


@pytest.fixture(scope="module")
def prep5(fx):
    return core.preparar(fx("template_exemplo.pdf"), fx("digitos_exemplo.pdf"))


def _gerar(tmp_path, prep, **kw):
    r = core.gerar(core.Trabalho(tmp_path, "R", 1, 5, **kw), prep)
    assert r[0].ok, r[0].erros
    return r[0].caminho


def _conteudo(caminho) -> str:
    return PdfReader(str(caminho)).pages[0].get_contents().get_data().decode("latin-1")


@requer_segno
@pytest.mark.parametrize("posicao", qr.POSICOES)
def test_cada_modulo_do_qr_esta_onde_a_matriz_diz(tmp_path, prep1, posicao):
    """Renderiza a pagina com o PDFium e confirma, modulo a modulo, que o que se ve e a matriz do QR do 1.o bilhete."""
    import pypdfium2 as pdfium
    q = qr.Qr(BASE, CHAVE, "Rifa", posicao, 30)
    pdf = _gerar(tmp_path / posicao, prep1, qr=q)
    d = prep1.disp
    x, y, _ = d.posicoes[0]                                                              # canto superior esquerdo da 1.a rifa (y para baixo)
    ch, cw = d.celula.height, d.celula.width
    lado = min(ch * q.tamanho / 100, cw * 0.45)
    esquerda = x + 5 if posicao in ("se", "ie") else x + cw - 5 - lado
    topo = y + 5 if posicao in ("se", "sd") else y + ch - 5 - lado
    matriz = qr.modulos(qr.url(q, "", "0001"))
    n, silencio = len(matriz), 3
    m = lado / (n + 2 * silencio)
    escala = 8.0
    doc = pdfium.PdfDocument(str(pdf))
    try:
        im = doc[0].render(scale=escala).to_pil().convert("L")
    finally:
        doc.close()
    erradas = 0
    for r in range(n):
        for c in range(n):
            px = (esquerda + (silencio + c + 0.5) * m) * escala
            py = (topo + (silencio + r + 0.5) * m) * escala
            escuro = im.getpixel((round(px), round(py))) < 128
            erradas += escuro != matriz[r][c]
    assert erradas == 0, f"{erradas} modulos fora do sitio"


@requer_segno
def test_cada_bilhete_tem_o_seu_qr_e_a_verificacao_dos_pdfs_continua_a_passar(tmp_path, prep1):
    q = qr.Qr(BASE, CHAVE, "Rifa")
    pdf = _gerar(tmp_path, prep1, qr=q, prefixos=("A-",))
    assert numeros_pdf(pdf, 4)[0] == sorted(f"{n:04d}" for n in range(1, 6) for _ in range(2))       # o QR nao mete algarismos no texto da pagina
    conteudo = _conteudo(pdf)
    assert conteudo.count("1 g ") >= 5                                                  # uma zona de silencio branca por bilhete
    sem = _conteudo(_gerar(tmp_path / "sem", prep1, prefixos=("A-",)))
    assert len(conteudo) > len(sem) + 5 * 2000                                          # e cinco QR a mais no desenho


def test_sem_qr_ou_em_template_de_varias_rifas_nada_muda(tmp_path, prep1, prep5):
    a, b = _gerar(tmp_path / "a", prep1), _gerar(tmp_path / "b", prep1, qr=None)
    assert _conteudo(a) == _conteudo(b)
    c = _gerar(tmp_path / "c", prep5, qr=qr.Qr(BASE, CHAVE, "Rifa"))
    assert _conteudo(c) == _conteudo(_gerar(tmp_path / "d", prep5))                     # templates de varias rifas ignoram o QR


@requer_segno
def test_previa_com_qr(prep1):
    pdf = core.pdf_da_previa(prep1, 1, 4, qr=qr.Qr(BASE, CHAVE, "Rifa"))
    assert PdfReader(io.BytesIO(pdf)).pages[0].get_contents().get_data().count(b"1 g ") >= 5
