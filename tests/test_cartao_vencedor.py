"""B11.4: o cartao do vencedor liga o sorteio (o numero vem de fora), o QR de verificacao e as cores da galeria num PDF de 1 pagina."""
import io

import pypdfium2 as pdfium
import pytest

import core
from core import cartao_vencedor, galeria, qr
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
    for numero in ("", "12a", "1" * 13):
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
