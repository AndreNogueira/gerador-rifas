"""B11.4: o cartao do vencedor liga o sorteio (o numero vem de fora), o QR de verificacao e as cores da galeria num PDF de 1 pagina."""
import io

import pypdfium2 as pdfium
import pytest
from pypdf import PdfReader

import core
from core import cartao_vencedor, galeria, letras, qr
from core.cartao_vencedor import Pedido

pytest.importorskip("segno")

CHAVE = b"chave-de-teste-bem-comprida-para-o-hmac"


def _texto(pdf: bytes) -> str:
    doc = pdfium.PdfDocument(io.BytesIO(pdf))
    try:
        tp = doc[0].get_textpage()
        return tp.get_text_range()
    finally:
        doc.close()


def test_validar_recusa_premio_vazio_ou_longo_demais():
    with pytest.raises(core.ErroRifas) as e:
        cartao_vencedor.validar(Pedido(premio="", numero="7"))
    assert e.value.chave == "err_cartao_premio"
    with pytest.raises(core.ErroRifas) as e:
        cartao_vencedor.validar(Pedido(premio="x" * (cartao_vencedor.MAX_PREMIO + 1), numero="7"))
    assert e.value.chave == "err_cartao_premio"


def test_validar_recusa_numero_que_nao_e_so_algarismos():
    for numero in ("", "12a", "1" * 13, "²", "٣"):
        with pytest.raises(core.ErroRifas) as e:
            cartao_vencedor.validar(Pedido(premio="Bicicleta", numero=numero))
        assert e.value.chave == "err_cartao_numero"


def test_validar_recusa_evento_longo_demais():
    with pytest.raises(core.ErroRifas) as e:
        cartao_vencedor.validar(Pedido(premio="Bicicleta", numero="7", evento="x" * (cartao_vencedor.MAX_EVENTO + 1)))
    assert e.value.chave == "err_cartao_evento"


def test_validar_recusa_letra_sem_cobertura():
    with pytest.raises(core.ErroRifas) as e:
        cartao_vencedor.validar(Pedido(premio="Bicicleta العربية", numero="7"))
    assert e.value.chave == "err_cartao_texto"


def test_validar_aceita_um_pedido_normal():
    cartao_vencedor.validar(Pedido(premio="Bicicleta", numero="42", evento="Festa"))


@pytest.mark.parametrize("desenho", [d.id for d in galeria.DESENHOS])
def test_cada_desenho_da_galeria_da_um_pdf_valido_com_o_premio_e_o_numero(desenho):
    pdf = cartao_vencedor.gerar(Pedido(premio="Bicicleta Azul", numero="42", desenho=desenho),
                                rotulo_premio="PRÉMIO", rotulo_numero="NÚMERO SORTEADO")
    assert pdf.startswith(b"%PDF-")
    t = _texto(pdf)
    assert "Bicicleta Azul" in t and "42" in t and "PRÉMIO" in t and "NÚMERO SORTEADO" in t


def _caixas(pdf: bytes) -> list[tuple[str, tuple]]:
    """Cada letra visivel da pagina com a sua caixa (esquerda, baixo, direita, cima)."""
    doc = pdfium.PdfDocument(io.BytesIO(pdf))
    try:
        tp = doc[0].get_textpage()
        letras = [(tp.get_text_range(i, 1), tp.get_charbox(i)) for i in range(tp.count_chars())]
        return [(x, caixa) for x, caixa in letras if x.strip()]
    finally:
        doc.close()


LONGO = "Fim de semana para duas pessoas no Gerês com pensão completa"      # 60 carateres, o maximo do campo


@pytest.mark.parametrize("premio", [LONGO, LONGO.upper(), "W" * 60, "Um " + "W" * 57, "数" * 60, "Спа-выходные для двоих в горах с завтраком, обедом и ужином",
                                    "Bicicleta"])
@pytest.mark.parametrize("com_qr", [False, True])
def test_premio_e_numero_compridos_ficam_dentro_da_moldura_e_sem_se_sobreporem(premio, com_qr):
    """#360: o premio parte-se em linhas e o numero encolhe; antes perdiam-se o inicio e o fim fora da pagina."""
    evento = "W" * cartao_vencedor.MAX_EVENTO if com_qr else ""
    cfg = qr.Qr("https://exemplo.pt", CHAVE, qr.evento_limpo("W" * 20)) if com_qr else None
    pdf = cartao_vencedor.gerar(Pedido(premio=premio, numero="123456789012", evento=evento, qr=cfg),
                                rotulo_premio="Prémio", rotulo_numero="Número sorteado")
    caixas = _caixas(pdf)
    esquerda, direita = cartao_vencedor.MARGEM, cartao_vencedor.LARGURA - cartao_vencedor.MARGEM
    assert all(esquerda < a and c < direita for _, (a, _b, c, _d) in caixas)
    corrido = "".join(x for x, _ in caixas)
    esperado = "PRÉMIO" + premio.replace(" ", "") + "NÚMEROSORTEADO" + "123456789012" + evento
    assert corrido == esperado                                              # nada se perdeu, e por esta ordem
    # de cima para baixo: rotulo, premio, rotulo, numero, evento, QR; nenhum bloco toca no seguinte
    blocos, i = [], 0
    for n in (6, len(premio.replace(" ", "")), 14, 12, len(evento)):
        bloco = [c for _, c in caixas[i:i + n]]
        i += n
        if bloco:
            blocos.append((min(c[1] for c in bloco), max(c[3] for c in bloco)))
    assert all(baixo > cima for (baixo, _), (_, cima) in zip(blocos, blocos[1:]))
    assert blocos[-1][0] > cartao_vencedor.MARGEM + (16 + cartao_vencedor.LADO_QR if com_qr else 0)


def test_o_premio_so_parte_uma_palavra_quando_ela_nao_cabe_inteira():
    from core import letras
    letras.registar()
    linhas, tamanho = cartao_vencedor._linhas_do_premio(LONGO, "VeraBd")
    assert 2 <= len(linhas) <= cartao_vencedor.PREMIO_LINHAS and " ".join(linhas) == LONGO
    assert tamanho >= cartao_vencedor.PREMIO_MIN
    assert cartao_vencedor._linhas_do_premio("Bicicleta", "VeraBd") == (["Bicicleta"], cartao_vencedor.PREMIO_MAX)


def test_desenho_desconhecido_cai_no_bosque_em_vez_de_rebentar():
    pdf = cartao_vencedor.gerar(Pedido(premio="Bicicleta", numero="1", desenho="não-existe"))
    assert pdf.startswith(b"%PDF-")


def test_sem_evento_nao_sai_qr_nem_o_evento_no_pdf():
    pdf = cartao_vencedor.gerar(Pedido(premio="Bicicleta", numero="42"))
    assert "Festa" not in _texto(pdf)


def test_com_evento_mas_sem_qr_mostra_o_evento_em_texto_simples():
    pdf = cartao_vencedor.gerar(Pedido(premio="Bicicleta", numero="42", evento="Festa da Escola"))
    assert "Festa da Escola" in _texto(pdf)


def test_com_evento_e_qr_o_pdf_cresce_e_o_codigo_verifica_com_a_mesma_chave():
    base = cartao_vencedor.gerar(Pedido(premio="Bicicleta", numero="42"))
    cfg = qr.Qr("https://exemplo.pt", CHAVE, qr.evento_limpo("Festa da Escola"))
    com_qr = cartao_vencedor.gerar(Pedido(premio="Bicicleta", numero="42", evento="Festa da Escola", qr=cfg))
    assert len(com_qr) > len(base)                 # os quadrados do QR entram a mais no PDF
    codigo = qr.url(cfg, "", "42").removeprefix("HTTPS://EXEMPLO.PT/V/")
    assert qr.verificar(CHAVE, codigo) == (qr.evento_limpo("Festa da Escola"), "", "42")


@pytest.mark.parametrize("lingua", list(core.i18n.LINGUAS))
def test_as_legendas_leem_se_no_pdf_em_todas_as_linguas(lingua):
    """#398: saíam sempre na Vera, em quadradinhos em russo, grego, chinês… Uma língua sem letra no motor (hindi) usa o inglês."""
    chaves = ("web_cartao_premio", "web_cartao_rotulo_numero")
    legendas = [letras.rotulo(k, lingua) for k in chaves]
    for chave, legenda in zip(chaves, legendas, strict=True):
        assert not letras.em_falta(legenda.upper())
        assert legenda == core.i18n.traduzir(chave, "en" if lingua == "hi" else lingua)
    letra_de = _letras_do_pdf(cartao_vencedor.gerar(Pedido(premio="Bicicleta", numero="42"), *legendas))
    for legenda in legendas:                                                   # o texto está lá e na letra que o sabe desenhar, não só no «ToUnicode»
        assert _face(letras.fonte(legenda.upper())) in letra_de[legenda.upper()]


def _face(fonte: str) -> str:
    from reportlab.pdfbase import pdfmetrics
    nome = pdfmetrics.getFont(fonte).face.name
    return nome.decode() if isinstance(nome, bytes) else nome


def _letras_do_pdf(pdf: bytes) -> dict:
    """{texto: nome da letra com que está escrito} da 1.ª página."""
    achados = {}

    def ver(texto, _cm, _tm, fonte, _tam):
        if texto.strip():
            achados[texto.strip()] = str((fonte or {}).get("/BaseFont", ""))
    PdfReader(io.BytesIO(pdf)).pages[0].extract_text(visitor_text=ver)
    return achados
