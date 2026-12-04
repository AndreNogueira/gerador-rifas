"""O glossário do livro de erros (`web/erros_glossario.py`): explicações conhecidas e a entrada por omissão para o resto."""
import pytest

pytest.importorskip("fastapi", reason="a webapp precisa do grupo `web` (uv sync)")
from web import erros_glossario


def test_assinaturas_conhecidas_tem_explicacao_especifica():
    r = erros_glossario.explicar("http", 503, "erro", "")
    assert "ocupado" in r["explicacao"] and r["ignoravel"] == "depende"

    r = erros_glossario.explicar("geracao", 0, "falhou", "tempo")
    assert "tempo limite" in r["explicacao"]

    r = erros_glossario.explicar("geracao", 0, "erros", "err_rifa_grande")
    assert r["ignoravel"] is True and "regra do motor" in r["explicacao"]

    r = erros_glossario.explicar("excecao", 500, "BrokenProcessPool", "trabalhos.py:10:f")
    assert "motor" in r["explicacao"]

    r = erros_glossario.explicar("motor_reiniciado", 0, "", "")
    assert "reiniciado" in r["explicacao"]


def test_assinatura_desconhecida_cai_na_entrada_por_omissao():
    r = erros_glossario.explicar("excecao", 500, "UmaExcecaoQualquerNuncaVista", "x.py:1:f")
    assert r == {"explicacao": "Erro não catalogado — ver o sítio no código.", "ignoravel": "depende"}


def test_nunca_devolve_dados_que_nao_recebeu():
    """O glossário só interpreta os códigos que já tem: nunca inventa nem repete uma mensagem/IP (não há onde a buscar)."""
    r = erros_glossario.explicar("excecao", 500, "ValueError", "C:/Users/Alguem/ficheiro.py:1:f")
    assert "Alguem" not in r["explicacao"] and "C:/Users" not in r["explicacao"]
