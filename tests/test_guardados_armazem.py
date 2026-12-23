"""Testes de core.guardados_armazem: «Os meus guardados» em disco (app Windows), docs/PLANO_GUARDADOS.md §5."""
import json

from core import guardados, guardados_armazem as armazem
from core.guardados_armazem import GuardadoComCaminhos
from conftest import erro_de


def _g(nome="Rifa de Natal", **kw):
    return GuardadoComCaminhos(guardados.Guardado(nome=nome, **kw))


def test_ler_sem_ficheiro_devolve_vazio(tmp_path):
    assert armazem.ler(tmp_path) == []


def test_ler_ficheiro_estragado_devolve_vazio(tmp_path):
    (tmp_path / armazem.NOME_FICHEIRO).write_text("isto não é JSON", encoding="utf-8")
    assert armazem.ler(tmp_path) == []
    (tmp_path / armazem.NOME_FICHEIRO).write_text('{"nao": "e uma lista"}', encoding="utf-8")
    assert armazem.ler(tmp_path) == []


def test_guardar_e_ler_com_caminhos(tmp_path):
    novo = GuardadoComCaminhos(
        guardados.Guardado(nome="Rifa da escola", inicio="1", fim="500"),
        template_caminho="C:\\Rifas\\modelo.pdf",
        algarismos_caminho="C:\\Rifas\\digitos.png",
    )
    armazem.guardar(tmp_path, novo)
    lista = armazem.ler(tmp_path)
    assert len(lista) == 1
    assert lista[0].nome == "Rifa da escola"
    assert lista[0].guardado.fim == "500"
    assert lista[0].template_caminho == "C:\\Rifas\\modelo.pdf"
    assert lista[0].algarismos_caminho == "C:\\Rifas\\digitos.png"


def test_cria_as_pastas_e_grava_json_legivel(tmp_path):
    pasta = tmp_path / "sub" / "pasta"
    armazem.guardar(pasta, _g())
    f = pasta / armazem.NOME_FICHEIRO
    assert f.exists()
    dados = json.loads(f.read_text(encoding="utf-8"))
    assert isinstance(dados, list) and dados[0]["nome"] == "Rifa de Natal"


def test_guardar_substitui_pelo_nome_mantendo_a_posicao(tmp_path):
    armazem.guardar(tmp_path, _g("A"))
    armazem.guardar(tmp_path, _g("B"))
    armazem.guardar(tmp_path, _g("C"))
    armazem.guardar(tmp_path, GuardadoComCaminhos(guardados.Guardado(nome="B", fim="999")))
    lista = armazem.ler(tmp_path)
    assert [g.nome for g in lista] == ["A", "B", "C"]
    assert next(g for g in lista if g.nome == "B").guardado.fim == "999"


def test_guardar_nome_invalido_levanta_erro(tmp_path):
    assert erro_de(armazem.guardar, tmp_path, _g(""))[1] == "err_guardado_nome"
    assert armazem.ler(tmp_path) == []


def test_guardar_acima_do_limite_levanta_erro(tmp_path):
    for i in range(guardados.MAX_GUARDADOS):
        armazem.guardar(tmp_path, _g(f"R{i}"))
    tipo, chave, params = erro_de(armazem.guardar, tmp_path, _g("Novo"))
    assert chave == "err_guardado_limite" and params == {"max": guardados.MAX_GUARDADOS}
    assert len(armazem.ler(tmp_path)) == guardados.MAX_GUARDADOS


def test_apagar_remove_pelo_nome(tmp_path):
    armazem.guardar(tmp_path, _g("A"))
    armazem.guardar(tmp_path, _g("B"))
    armazem.apagar(tmp_path, "A")
    assert [g.nome for g in armazem.ler(tmp_path)] == ["B"]


def test_apagar_nome_inexistente_nao_falha(tmp_path):
    armazem.guardar(tmp_path, _g("A"))
    armazem.apagar(tmp_path, "Z")
    assert [g.nome for g in armazem.ler(tmp_path)] == ["A"]


def test_renomear_muda_so_o_nome(tmp_path):
    armazem.guardar(
        tmp_path,
        GuardadoComCaminhos(guardados.Guardado(nome="Velho", fim="7"), template_caminho="t.pdf"),
    )
    armazem.renomear(tmp_path, "Velho", "Novo")
    lista = armazem.ler(tmp_path)
    assert [g.nome for g in lista] == ["Novo"]
    assert lista[0].guardado.fim == "7" and lista[0].template_caminho == "t.pdf"


def test_renomear_para_um_nome_ja_usado_levanta_erro(tmp_path):
    armazem.guardar(tmp_path, _g("A"))
    armazem.guardar(tmp_path, _g("B"))
    assert erro_de(armazem.renomear, tmp_path, "A", "B")[1] == "err_guardado_nome"
    assert [g.nome for g in armazem.ler(tmp_path)] == ["A", "B"]


def test_renomear_para_o_proprio_nome_nao_falha(tmp_path):
    armazem.guardar(tmp_path, _g("A"))
    armazem.renomear(tmp_path, "A", "A")
    assert [g.nome for g in armazem.ler(tmp_path)] == ["A"]


def test_renomear_nome_inexistente_nao_faz_nada(tmp_path):
    armazem.guardar(tmp_path, _g("A"))
    armazem.renomear(tmp_path, "Z", "Novo")
    assert [g.nome for g in armazem.ler(tmp_path)] == ["A"]


def test_lista_vem_mais_recente_primeiro(tmp_path):
    armazem.guardar(tmp_path, GuardadoComCaminhos(guardados.Guardado(nome="Antigo", atualizado_em=100)))
    armazem.guardar(tmp_path, GuardadoComCaminhos(guardados.Guardado(nome="Recente", atualizado_em=200)))
    assert [g.nome for g in armazem.ler(tmp_path)] == ["Recente", "Antigo"]


def test_as_opcoes_recentes_sobrevivem_e_um_guardado_antigo_fica_sem_elas(tmp_path):
    novo = guardados.Guardado(nome="Nova", porfolha="2", marcas="1", qr="")
    armazem.guardar(tmp_path, GuardadoComCaminhos(novo))
    lido = armazem.ler(tmp_path)[0].guardado
    assert (lido.porfolha, lido.marcas, lido.qr, lido.logo_posicao) == ("2", "1", "", None)
    (tmp_path / armazem.NOME_FICHEIRO).write_text('[{"nome": "Antiga", "digitos": "6"}]', encoding="utf-8")
    antigo = armazem.ler(tmp_path)[0].guardado
    assert antigo.digitos == "6" and antigo.porfolha is None and "porfolha" not in guardados.opcoes(antigo)
