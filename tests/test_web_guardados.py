"""«Os meus guardados» - secao 7 do docs/PLANO_GUARDADOS.md: o codigo do servidor (so opcoes, nunca ficheiros, 90 dias)."""
import pytest

pytest.importorskip("fastapi", reason="a webapp precisa do grupo `web` (uv sync)")
from core import i18n
from fastapi.testclient import TestClient
from web import guardados_codigo
from web.app import criar_app
from web.trabalhos import Motor


@pytest.fixture(scope="module")
def motor():
    m = Motor(tempo_maximo_s=60)
    yield m
    m.parar()


def _cliente(tmp_path, motor):
    dist = tmp_path / "dist"
    dist.mkdir(exist_ok=True)
    (dist / "index.html").write_text(
        '<html><head><!--seo:cabecalho--></head><body><div id="raiz"><!--seo:corpo--></div></body></html>', encoding="utf-8")
    return TestClient(criar_app(frontend=dist, armazenamento=tmp_path / "dados", motor=motor))


@pytest.fixture
def cliente(tmp_path, motor, monkeypatch):
    monkeypatch.delenv("DATABASE_URL", raising=False)
    with _cliente(tmp_path, motor) as c:
        yield c


def _campos(**extra):
    return {"nome": "Rifa de Natal", "inicio": "1", "fim": "500", "digitos": "4", "modo": "varios",
            "por_ficheiro": "300", "papel": "A4", "margem": "5", "prefixos": "", "saltar": "",
            "cor_serie": "", "cor_numeros": "", "nome_saida": "rifa-natal"} | extra


# ------------------------------------------------------------------ nucleo (sem HTTP), com SQLite local
def test_criar_e_obter(tmp_path):
    bd = guardados_codigo.GuardadosCodigo(caminho=tmp_path / "g.sqlite3")
    codigo = bd.criar("Rifa de Natal", {"inicio": "1", "fim": "500"})
    assert len(codigo) >= 10
    assert bd.obter(codigo) == ("Rifa de Natal", {"inicio": "1", "fim": "500"})


def test_codigo_inexistente_devolve_none(tmp_path):
    bd = guardados_codigo.GuardadosCodigo(caminho=tmp_path / "g.sqlite3")
    assert bd.obter("isto-nao-existe") is None


def test_codigo_expirado_desaparece(tmp_path):
    agora = [1_800_000_000]
    bd = guardados_codigo.GuardadosCodigo(caminho=tmp_path / "g.sqlite3", relogio=lambda: agora[0])
    codigo = bd.criar("Velha", {"inicio": "1"})
    assert bd.obter(codigo) is not None
    agora[0] += guardados_codigo.DIAS * 86400 + 1
    assert bd.obter(codigo) is None


def test_criar_limpa_os_expirados_sozinho(tmp_path):
    """A limpeza acontece dentro de `criar` (nunca num ciclo periodico - AGENTS.md §4.3): nao precisa de nenhuma
    tarefa de fundo a consultar a base de X em X minutos."""
    agora = [1_800_000_000]
    bd = guardados_codigo.GuardadosCodigo(caminho=tmp_path / "g.sqlite3", relogio=lambda: agora[0])
    velho = bd.criar("Velha", {"inicio": "1"})
    agora[0] += guardados_codigo.DIAS * 86400 + 1
    bd.criar("Nova", {"inicio": "2"})           # esta escrita arrasta a limpeza da antiga
    assert bd.obter(velho) is None


def test_nunca_guarda_bytes_de_ficheiro():
    """Teste de privacidade explicito (espirito de tests/test_web_observabilidade.py): o esquema da tabela so
    tem colunas de texto/numero, nenhuma para bytes de ficheiro (BLOB)."""
    esquema = " ".join(guardados_codigo._ESQUEMA).upper()
    assert "BLOB" not in esquema
    for coluna in ("CODIGO TEXT", "NOME TEXT", "OPCOES TEXT", "CRIADO_EM BIGINT"):
        assert coluna in esquema


# ------------------------------------------------------------------ rotas HTTP
def test_post_cria_codigo_e_get_devolve_as_opcoes(cliente):
    r = cliente.post("/api/guardados/codigo", json=_campos())
    assert r.status_code == 200
    codigo = r.json()["codigo"]
    assert codigo

    r2 = cliente.get(f"/api/guardados/codigo/{codigo}")
    assert r2.status_code == 200
    corpo = r2.json()
    assert corpo["nome"] == "Rifa de Natal"
    assert corpo["opcoes"]["fim"] == "500" and corpo["opcoes"]["nome_saida"] == "rifa-natal"
    assert "template" not in corpo["opcoes"] and "algarismos" not in corpo["opcoes"]


def test_get_codigo_inexistente_e_404(cliente):
    assert cliente.get("/api/guardados/codigo/isto-nao-exi").status_code == 404


@pytest.mark.parametrize("codigo", ["abcdefghijk%00", "abc", "abcdefghijklm", "abcdefghij%C3%A7a", "abcdefghijkl%0A", "abcdefghijk'"])
def test_um_codigo_mal_formado_e_404_sem_ir_a_base(cliente, monkeypatch, codigo):
    """O Postgres recusa o carácter nulo e o pedido dava 503 «base indisponível» (#476)."""
    def consultou(*_a, **_k):
        raise RuntimeError("foi à base")

    monkeypatch.setattr(cliente.app.state.servico.guardados_codigo, "_executar", consultou)
    r = cliente.get(f"/api/guardados/codigo/{codigo}", headers={"X-Lingua": "pt"})
    assert (r.status_code, r.json()["detail"]) == (404, i18n.traduzir("err_guardado_codigo_invalido", "pt"))


def test_post_nome_vazio_e_422(cliente):
    r = cliente.post("/api/guardados/codigo", json=_campos(nome=""))
    assert r.status_code == 422


def test_post_nome_demasiado_longo_e_422(cliente):
    r = cliente.post("/api/guardados/codigo", json=_campos(nome="x" * 61))
    assert r.status_code == 422


RECENTES = {"porfolha": "2", "marcas": "1", "logo_posicao": "id", "logo_tamanho": "30", "qr": "1", "qr_posicao": "sd", "qr_tamanho": "35", "qr_id": "K7QM-2XWP",
            "assinatura": "1", "preco": "1,50"}


def test_o_codigo_leva_a_folha_as_marcas_o_logotipo_o_qr_e_a_assinatura(cliente):
    codigo = cliente.post("/api/guardados/codigo", json=_campos(**RECENTES)).json()["codigo"]
    opcoes = cliente.get(f"/api/guardados/codigo/{codigo}").json()["opcoes"]
    assert RECENTES.items() <= opcoes.items()


def test_o_codigo_de_um_guardado_antigo_nao_inventa_as_opcoes_que_faltam(cliente):
    codigo = cliente.post("/api/guardados/codigo", json=_campos()).json()["codigo"]
    opcoes = cliente.get(f"/api/guardados/codigo/{codigo}").json()["opcoes"]
    assert set(opcoes) == set(_campos()) - {"nome"}


def test_o_guardado_tem_todas_as_opcoes_do_formulario():
    """Uma opcao nova no formulario tem de entrar tambem nos guardados, senao perde-se ao repor sem ninguem dar por isso."""
    from core import guardados
    from web.modelos import Campos, GuardadoCampos
    nomes = {"nome": "nome_saida", "max_ficheiro": "por_ficheiro"}
    formulario = {nomes.get(c, c) for c in Campos.model_fields} - {"desvio_x", "desvio_y"}      # o desvio e da impressora deste aparelho, nao da rifa (#505)
    assert formulario == set(guardados.OPCOES + guardados.OPCOES_RECENTES)
    assert formulario - {"verso"} == set(GuardadoCampos.model_fields) - {"nome"}       # o texto do verso fica no aparelho: pode ter contactos (#504)


def test_o_texto_do_verso_nao_fica_no_servidor_mesmo_que_o_mandem(cliente, tmp_path):
    codigo = cliente.post("/api/guardados/codigo", json=_campos(verso="Contacto 912345678")).json()["codigo"]
    r = cliente.get(f"/api/guardados/codigo/{codigo}")
    assert r.status_code == 200 and "verso" not in r.json()["opcoes"]
    assert not any(b"912345678" in f.read_bytes() for f in tmp_path.rglob("*") if f.is_file())


# ------------------------------------------------------------------ a base de dados em baixo (#421)
FALHA_BD = "connection to server at base.exemplo.invalid failed: a frase que nunca se mostra"


def test_com_a_base_em_baixo_a_mensagem_e_da_base_na_lingua_do_pedido(cliente, monkeypatch, capfd):
    def falha(*_a, **_k):
        raise RuntimeError(FALHA_BD)

    serv = cliente.app.state.servico
    monkeypatch.setattr(serv.guardados_codigo, "criar", falha)
    monkeypatch.setattr(serv.guardados_codigo, "obter", falha)
    for lg in i18n.LINGUAS:
        for r in (cliente.post("/api/guardados/codigo", json=_campos(), headers={"X-Lingua": lg}),
                  cliente.get("/api/guardados/codigo/abcdefghijkl", headers={"X-Lingua": lg})):
            assert r.status_code == 503 and r.json()["detail"] == i18n.traduzir("web_base_indisponivel", lg)
    serv.metricas.descarregar(tudo=True)
    assert "exemplo.invalid" not in str(serv.metricas._consultar("SELECT * FROM eventos")) + str(serv.obs.livro()) + "".join(capfd.readouterr())
