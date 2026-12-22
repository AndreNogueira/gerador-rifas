"""«Os meus guardados»: nucleo partilhado (core/guardados.py), sem IO - docs/PLANO_GUARDADOS.md."""
import pytest

from core import guardados
from core.guardados import MAX_GUARDADOS, MAX_NOME, Guardado
from conftest import erro_de


def _g(nome="Rifa de Natal", **kw):
    return Guardado(nome=nome, **kw)


def test_validar_nome_tira_espacos_das_pontas():
    assert guardados.validar_nome("  Rifa da escola  ") == "Rifa da escola"


@pytest.mark.parametrize("nome", ["", "   ", "x" * (MAX_NOME + 1)])
def test_validar_nome_invalido(nome):
    assert erro_de(guardados.validar_nome, nome)[1] == "err_guardado_nome"


def test_validar_nome_no_limite_e_valido():
    assert guardados.validar_nome("x" * MAX_NOME) == "x" * MAX_NOME


def test_opcoes_nao_inclui_nome_nem_atualizado_em():
    campos = guardados.opcoes(_g(inicio="1", fim="500", nome_saida="rifa.pdf", atualizado_em=123))
    assert "nome" not in campos and "atualizado_em" not in campos
    assert campos["inicio"] == "1" and campos["fim"] == "500" and campos["nome_saida"] == "rifa.pdf"


def test_guardar_acrescenta_novo():
    lista = guardados.guardar([], _g("A"))
    lista = guardados.guardar(lista, _g("B"))
    assert [g.nome for g in lista] == ["A", "B"]


def test_guardar_substitui_mantendo_a_posicao():
    lista = [_g("A", inicio="1"), _g("B", inicio="1"), _g("C", inicio="1")]
    lista = guardados.guardar(lista, _g("B", inicio="999"))
    assert [g.nome for g in lista] == ["A", "B", "C"]
    assert lista[1].inicio == "999"


def test_guardar_tira_espacos_das_pontas_do_nome():
    lista = guardados.guardar([], _g("  Rifa  "))
    assert lista[0].nome == "Rifa"


def test_guardar_nao_muda_a_lista_original():
    original = [_g("A")]
    guardados.guardar(original, _g("B"))
    assert [g.nome for g in original] == ["A"]


def test_guardar_nome_invalido_levanta_erro():
    assert erro_de(guardados.guardar, [], _g(""))[1] == "err_guardado_nome"


def test_guardar_no_limite_ainda_cabe():
    lista = [_g(f"R{i}") for i in range(MAX_GUARDADOS)]
    # substituir um existente nunca bate no limite
    lista = guardados.guardar(lista, _g("R0", inicio="2"))
    assert len(lista) == MAX_GUARDADOS and lista[0].inicio == "2"


def test_guardar_acima_do_limite_levanta_erro():
    lista = [_g(f"R{i}") for i in range(MAX_GUARDADOS)]
    tipo, chave, params = erro_de(guardados.guardar, lista, _g("Novo"))
    assert chave == "err_guardado_limite" and params == {"max": MAX_GUARDADOS}
    assert len(lista) == MAX_GUARDADOS           # a lista original nao mudou


def test_apagar_remove_pelo_nome():
    lista = [_g("A"), _g("B")]
    assert [g.nome for g in guardados.apagar(lista, "A")] == ["B"]


def test_apagar_nome_inexistente_nao_falha():
    lista = [_g("A")]
    assert guardados.apagar(lista, "Z") == lista
