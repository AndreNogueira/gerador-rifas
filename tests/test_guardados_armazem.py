"""Testes de core.guardados_armazem: «Os meus guardados» em disco (app Windows), docs/PLANO_GUARDADOS.md §5."""
import json
from pathlib import Path

import pytest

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


# ------------------------------------------------------------------ nada se perde em silêncio (#428)
def _ficheiros(pasta):
    return sorted(f.name for f in pasta.iterdir())


COPIA = armazem.NOME_FICHEIRO + ".estragado"


def test_um_ficheiro_cortado_fica_numa_copia_antes_de_se_escrever_por_cima(tmp_path):
    f = tmp_path / armazem.NOME_FICHEIRO
    armazem.guardar(tmp_path, _g("a"))
    armazem.guardar(tmp_path, _g("b"))
    cortado = f.read_bytes()[:-20]
    f.write_bytes(cortado)
    assert [g.nome for g in armazem.guardar(tmp_path, _g("c"))] == ["c"]
    assert (tmp_path / COPIA).read_bytes() == cortado and b'"a"' in cortado and b'"b"' in cortado
    assert [g.nome for g in armazem.ler(tmp_path)] == ["c"]
    armazem.guardar(tmp_path, _g("d"))                                     # o ficheiro já está bom: não há mais cópias
    assert _ficheiros(tmp_path) == [armazem.NOME_FICHEIRO, COPIA]


def test_uma_copia_que_ja_existe_nao_se_perde(tmp_path):
    f = tmp_path / armazem.NOME_FICHEIRO
    for estragado in (b"[primeiro", b"[segundo", b"[primeiro"):            # o 3.º é igual ao 1.º: não se repete
        f.write_bytes(estragado)
        armazem.guardar(tmp_path, _g("x"))
    assert _ficheiros(tmp_path) == [armazem.NOME_FICHEIRO, COPIA, COPIA + "-2"]
    assert (tmp_path / COPIA).read_bytes() == b"[primeiro" and (tmp_path / (COPIA + "-2")).read_bytes() == b"[segundo"


def test_um_guardado_invalido_no_meio_nao_apaga_os_outros(tmp_path):
    f = tmp_path / armazem.NOME_FICHEIRO
    original = '[{"nome": "a", "fim": "5"}, {"nome": 7}, {"nome": "b", "atualizado_em": Infinity}, "x", {"nome": "c"}]'
    f.write_text(original, encoding="utf-8")
    assert [g.nome for g in armazem.ler(tmp_path)] == ["a", "b", "c"]
    armazem.guardar(tmp_path, _g("d"))
    assert [g.nome for g in armazem.ler(tmp_path)] == ["a", "b", "c", "d"]
    assert (tmp_path / COPIA).read_text(encoding="utf-8") == original       # os dois que não se leram ficam na cópia


def test_so_ler_ou_apagar_o_que_nao_existe_nao_mexe_num_ficheiro_estragado(tmp_path):
    (tmp_path / armazem.NOME_FICHEIRO).write_bytes(b"[cortado")
    assert armazem.ler(tmp_path) == [] and armazem.apagar(tmp_path, "a") == []
    assert _ficheiros(tmp_path) == [armazem.NOME_FICHEIRO]
    assert (tmp_path / armazem.NOME_FICHEIRO).read_bytes() == b"[cortado"


@pytest.mark.parametrize("onde", ["mkstemp", "fsync", "replace"])           # sem permissão, disco cheio, ficheiro aberto noutro programa
def test_uma_gravacao_que_falha_da_erro_e_deixa_tudo_como_estava(tmp_path, monkeypatch, onde):
    armazem.guardar(tmp_path, _g("a"))
    antes = (tmp_path / armazem.NOME_FICHEIRO).read_bytes()

    def falha(*_a, **_k):
        raise PermissionError(13, "Permission denied", str(tmp_path / "segredo"))
    monkeypatch.setattr(armazem.tempfile if onde == "mkstemp" else armazem.os, onde, falha)
    for operacao in ((armazem.guardar, tmp_path, _g("z")), (armazem.apagar, tmp_path, "a"), (armazem.renomear, tmp_path, "a", "b")):
        _tipo, chave, params = erro_de(*operacao)
        assert chave == "err_gravar" and params == {"nome": armazem.NOME_FICHEIRO, "erro": "Permission denied"}
    assert _ficheiros(tmp_path) == [armazem.NOME_FICHEIRO]                  # sem temporários
    assert (tmp_path / armazem.NOME_FICHEIRO).read_bytes() == antes


def test_se_a_copia_falhar_nao_se_escreve_por_cima(tmp_path, monkeypatch):
    f = tmp_path / armazem.NOME_FICHEIRO
    f.write_bytes(b"[cortado")
    trocar = armazem.os.replace

    def falha_na_copia(de, para):
        if str(para).endswith(".estragado"):
            raise OSError(28, "No space left on device")
        trocar(de, para)
    monkeypatch.setattr(armazem.os, "replace", falha_na_copia)
    assert erro_de(armazem.guardar, tmp_path, _g("a"))[1] == "err_gravar"
    assert f.read_bytes() == b"[cortado" and _ficheiros(tmp_path) == [armazem.NOME_FICHEIRO]


def test_um_ficheiro_que_nao_se_consegue_abrir_nao_se_substitui(tmp_path):
    (tmp_path / armazem.NOME_FICHEIRO).mkdir()                              # ler dá OSError, como um ficheiro sem permissão
    assert armazem.ler(tmp_path) == []
    assert erro_de(armazem.guardar, tmp_path, _g("a"))[1] == "err_gravar"
    assert _ficheiros(tmp_path) == [armazem.NOME_FICHEIRO]


def test_um_caminho_que_nao_se_escreve_em_utf8_da_erro(tmp_path):
    novo = GuardadoComCaminhos(guardados.Guardado(nome="a"), template_caminho="C:\\\ud800.pdf")
    assert erro_de(armazem.guardar, tmp_path, novo)[1] == "err_gravar"
    assert _ficheiros(tmp_path) == []


# ------------------------------------------------------------------ da janela da app para o guardado e de volta (#266)
CAMPOS = {"inicio": "1", "fim": "500", "digitos": "4", "max_ficheiro": "300", "modo": "unico", "papel": "A3", "margem": "7", "porfolha": "12",
          "nome": "Rifa Natal", "prefixos": "A-, B-", "saltar": "13", "cor_serie": True, "marcas": False, "cor_numeros": "#c2410c", "logo_pos": "ie", "logo_tam": "30"}


def test_os_campos_do_pedido_vao_e_voltam_pelo_ficheiro(tmp_path):
    g = armazem.de_pedido("A", CAMPOS, "m.pdf", "a.png", 123)
    assert (g.guardado.nome_saida, g.guardado.por_ficheiro, g.guardado.cor_serie, g.guardado.marcas, g.guardado.qr) == ("Rifa Natal", "300", "1", "", None)
    armazem.guardar(tmp_path, g)
    (lido,) = armazem.ler(tmp_path)
    assert lido == g and armazem.para_pedido(lido) == CAMPOS


def test_um_campo_que_nao_se_volta_a_ler_nao_se_guarda_e_um_estragado_fica_de_fora():
    assert erro_de(armazem.de_pedido, "A", {**CAMPOS, "fim": "abc"}, "", "", 0)[1] == "int_invalido"
    assert set(CAMPOS) - set(armazem.para_pedido(_g(fim="abc", papel="Z9"))) == {"fim", "papel", "porfolha", "marcas", "logo_pos", "logo_tam"}


def test_as_copias_so_se_apagam_na_pasta_delas_e_se_ninguem_as_usa(tmp_path):
    meu = tmp_path / "meu.pdf"
    meu.write_bytes(b"x")
    copia = armazem.copiar_ficheiro(tmp_path / "dados", str(meu))
    assert copia == armazem.copiar_ficheiro(tmp_path / "dados", str(meu)) and Path(copia).read_bytes() == b"x"
    g = GuardadoComCaminhos(guardados.Guardado("A"), copia, str(meu))
    armazem.apagar_copias(tmp_path / "dados", g, {copia})
    assert Path(copia).exists()
    armazem.apagar_copias(tmp_path / "dados", g, set())
    assert not Path(copia).exists() and meu.exists()
    assert erro_de(armazem.copiar_ficheiro, tmp_path / "dados", str(tmp_path / "nao.pdf"))[1] == "err_gravar"
