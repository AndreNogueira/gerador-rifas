"""`core/reconciliacao.py` (B11.1): comparar o que o vendedor entregou com o que devia ter, a partir do preço do
bilhete e de quantos foram vendidos. Tudo em inteiros (nunca float)."""
import pytest
from core.moeda import ErroMoeda
from core.reconciliacao import Reconciliacao, reconciliar


def test_bate_certo():
    assert reconciliar(preco_bilhete=250, vendidos=10, entregue=2500) == Reconciliacao(esperado=2500, diferenca=0)


def test_falta_dinheiro():
    r = reconciliar(preco_bilhete=250, vendidos=10, entregue=2400)
    assert r.esperado == 2500
    assert r.diferenca == -100


def test_sobra_dinheiro():
    r = reconciliar(preco_bilhete=250, vendidos=10, entregue=2600)
    assert r.diferenca == 100


def test_sem_bilhetes_vendidos():
    assert reconciliar(preco_bilhete=250, vendidos=0, entregue=0) == Reconciliacao(esperado=0, diferenca=0)


@pytest.mark.parametrize("preco_bilhete, vendidos, entregue", [(-1, 10, 0), (250, -1, 0), (250, 10, -1)])
def test_valor_negativo_da_erro(preco_bilhete, vendidos, entregue):
    with pytest.raises(ErroMoeda):
        reconciliar(preco_bilhete=preco_bilhete, vendidos=vendidos, entregue=entregue)
