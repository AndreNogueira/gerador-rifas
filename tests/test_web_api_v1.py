"""A API pública v1 (`/api/v1`): chaves, quotas, limites e a geração em lote com o motor a sério (itens em fila, descarga, cancelar, apagar)."""
import asyncio
import io
import logging
import threading
import time
import zipfile
from concurrent.futures import ThreadPoolExecutor
from concurrent.futures.process import BrokenProcessPool
from pathlib import Path
from types import SimpleNamespace

import pytest

pytest.importorskip("fastapi", reason="a webapp precisa do grupo `web` (uv sync)")
from conftest import eventos_gravados, numeros_pdf
from fastapi.testclient import TestClient
from pypdf import PdfReader
from web import chaves_api
from web.app import criar_app
from web.trabalhos import Motor

FX = Path(__file__).resolve().parent / "fixtures"
PDF_MULTI, DIGITOS = "template_exemplo.pdf", "digitos_exemplo.png"


@pytest.fixture(autouse=True)
def _tetos(monkeypatch):
    monkeypatch.setenv("MAX_NUMEROS", "1000")
    monkeypatch.delenv("API_MAX_NUMEROS_LOTE", raising=False)
    monkeypatch.setenv("API_ESPERA_MIN", "1")


@pytest.fixture(scope="module")
def motor():
    m = Motor(tempo_maximo_s=60)
    yield m
    m.parar()


@pytest.fixture
def cliente(tmp_path, motor):
    with TestClient(criar_app(frontend=tmp_path / "sem_frontend", armazenamento=tmp_path / "dados", motor=motor)) as c:
        c.serv = c.app.state.servico
        c.chave = c.serv.chaves.criar("teste", 100)[1]
        c.h = {"X-API-Key": c.chave, "X-Lingua": "en"}
        yield c


def _itens(*intervalos, **extra):
    return {"items": [dict(name=f"Rifa {i}", first=a, last=b, digits=4, per_file=10) | extra for i, (a, b) in enumerate(intervalos)]}


def _preparar(c, corpo, template=PDF_MULTI):
    r = c.post("/api/v1/batches", json=corpo, headers=c.h)
    assert r.status_code == 201, r.text
    id_ = r.json()["id"]
    assert c.put(f"/api/v1/batches/{id_}/template", content=(FX / template).read_bytes(), headers=c.h).status_code == 200
    r = c.put(f"/api/v1/batches/{id_}/digits", content=(FX / DIGITOS).read_bytes(), headers=c.h)
    assert r.status_code == 200 and r.json()["state"] == "ready", r.text
    return id_


def _esperar(c, id_, estados=("done", "done_with_errors", "failed", "cancelled"), limite=90):
    fim = time.time() + limite
    while time.time() < fim:
        d = c.get(f"/api/v1/batches/{id_}", headers=c.h).json()
        if d["state"] in estados:
            return d
        time.sleep(0.2)
    raise AssertionError(f"o lote nao acabou a tempo: {d}")


# ------------------------------------------------------------------ chaves
def test_so_se_guarda_o_hash_da_chave(tmp_path):
    ch = chaves_api.Chaves(caminho=tmp_path / "k.sqlite3")
    info, chave = ch.criar("gráfica", 50)
    assert chave.startswith("rk_") and info.prefixo == chave[:7] and len(chave) > 30
    assert chave.encode() not in (tmp_path / "k.sqlite3").read_bytes()               # nem em claro no disco
    assert ch.autenticar(chave).id == info.id and ch.autenticar(chave + "x") is None and ch.autenticar("rk_curta") is None
    assert ch.autenticar("") is None and ch.autenticar("não-é-ascii-" + "é" * 30) is None


def test_revogar_vale_logo_e_a_quota_e_atomica(tmp_path):
    ch = chaves_api.Chaves(caminho=tmp_path / "k.sqlite3")
    info, chave = ch.criar("a", 100)
    assert ch.consumir(info, 60) and not ch.consumir(info, 41) and ch.uso_hoje(info) == (60, 1)      # passaria de 100: nada se gasta
    assert ch.consumir(info, 40) and ch.uso_hoje(info) == (100, 2) and not ch.consumir(info, 1)
    ch.devolver(info, 40)
    assert ch.uso_hoje(info) == (60, 1)
    assert not ch.consumir(info, 101)
    assert ch.revogar(info.id) and not ch.revogar(info.id)
    assert ch.autenticar(chave) is None


def test_a_quota_recomeca_no_dia_seguinte(tmp_path):
    agora = [1_800_000_000.0]
    ch = chaves_api.Chaves(caminho=tmp_path / "k.sqlite3", relogio=lambda: agora[0])
    info, _ = ch.criar("a", 10)
    assert ch.consumir(info, 10) and not ch.consumir(info, 1)
    agora[0] += 86400
    assert ch.consumir(info, 10)


def test_o_uso_por_dia_soma_todas_as_chaves(tmp_path):
    agora = [1_800_000_000.0]
    ch = chaves_api.Chaves(caminho=tmp_path / "k.sqlite3", relogio=lambda: agora[0])
    a, _ = ch.criar("a", 1000)
    b, _ = ch.criar("b", 1000)
    ch.consumir(a, 10)
    ch.consumir(a, 5)
    ch.consumir(b, 20)
    agora[0] += 86400
    ch.consumir(a, 7)
    hoje = int(1_800_000_000 // 86400)
    assert ch.uso_por_dia(hoje) == [(hoje, 35, 3, 2), (hoje + 1, 7, 1, 1)]          # (dia UTC, números, lotes, chaves usadas)
    assert ch.uso_por_dia(hoje + 1) == [(hoje + 1, 7, 1, 1)]


def _aprovar_em_simultaneo(ch, n=20):
    """Cada pedido e aprovado por duas linhas de execucao ao mesmo tempo. Devolve quantas aprovacoes deram certo em cada um."""
    ids = [ch.pedir(f"pedido {i}").id for i in range(n)]
    saida = []
    with ThreadPoolExecutor(2) as linhas:
        for id_ in ids:
            partida = threading.Barrier(2)

            def aprovar(id_=id_, partida=partida):
                partida.wait()
                return ch.aprovar_pedido(id_)
            saida.append(sum(f.result() is not None for f in [linhas.submit(aprovar) for _ in range(2)]))
    return saida


def _levantar_em_simultaneo(ch, n=20):
    """Cada segredo de um pedido aprovado e apresentado por duas linhas de execucao ao mesmo tempo. Devolve quantas receberam uma chave em cada um."""
    pedidos, saida = [ch.pedir(f"pedido {i}") for i in range(n)], []
    with ThreadPoolExecutor(2) as linhas:
        for p in pedidos:
            assert ch.aprovar_pedido(p.id, 10).chave is None
            partida = threading.Barrier(2)

            def levantar(p=p, partida=partida):
                partida.wait()
                return ch.levantar(p.segredo)
            saida.append(sum(f.result() is not None for f in [linhas.submit(levantar) for _ in range(2)]))
    return saida


def _sem_segredo(ch, id_):
    """Poe um pedido como os que ja estavam na base antes de haver segredo de levantamento."""
    ch._executar("DELETE FROM api_levantamentos WHERE pedido_id = %s", (id_,))


def test_duas_aprovacoes_em_simultaneo_so_contam_uma(tmp_path):
    ch = chaves_api.Chaves(caminho=tmp_path / "k.sqlite3")
    assert _aprovar_em_simultaneo(ch) == [1] * 20


def test_dois_levantamentos_em_simultaneo_dao_uma_so_chave(tmp_path):
    ch = chaves_api.Chaves(caminho=tmp_path / "k.sqlite3")
    assert _levantar_em_simultaneo(ch) == [1] * 20 and len(ch.listar()) == 20


def test_o_segredo_e_a_chave_nunca_ficam_em_claro_na_base(tmp_path):
    ch = chaves_api.Chaves(caminho=tmp_path / "k.sqlite3")
    p = ch.pedir("a")
    assert ch.levantar(p.segredo) == "pendente" and p.segredo not in repr(p)
    ch.aprovar_pedido(p.id, 55)
    assert ch.listar() == []                                                          # aprovado: a chave ainda nao existe
    info, chave = ch.levantar(p.segredo)
    assert info.quota == 55 and ch.autenticar(chave).id == info.id
    disco = (tmp_path / "k.sqlite3").read_bytes()
    assert chave.encode() not in disco and p.segredo.encode() not in disco
    assert ch.levantar(p.segredo) is None                                             # uma so vez


def test_um_pedido_recusado_ou_fora_do_prazo_nao_se_levanta(tmp_path):
    agora = [1_800_000_000.0]
    ch = chaves_api.Chaves(caminho=tmp_path / "k.sqlite3", relogio=lambda: agora[0])
    recusado, velho = ch.pedir("r"), ch.pedir("v")
    ch.recusar_pedido(recusado.id)
    ch.aprovar_pedido(velho.id)
    agora[0] += chaves_api.DIAS_PEDIDO * 86400 + 1
    assert [ch.levantar(x) for x in (recusado.segredo, velho.segredo, "", "rcs_" + "x" * 32, "rk_" + "x" * 32)] == [None] * 5
    ch.pedir("novo")                                                                  # a limpeza leva os segredos dos pedidos apagados
    assert len(ch._executar("SELECT * FROM api_levantamentos")) == 1


def test_um_pedido_antigo_sem_segredo_entrega_a_chave_ao_dono(tmp_path):
    ch = chaves_api.Chaves(caminho=tmp_path / "k.sqlite3")
    p = ch.pedir("antigo")
    _sem_segredo(ch, p.id)
    info, chave = ch.aprovar_pedido(p.id, 30).chave
    assert info.quota == 30 and ch.autenticar(chave).id == info.id and ch.levantar(p.segredo) is None


def test_se_a_criacao_da_chave_falhar_nada_fica_a_meio(tmp_path, monkeypatch):
    ch = chaves_api.Chaves(caminho=tmp_path / "k.sqlite3")
    p, antigo = ch.pedir("a"), ch.pedir("antigo")
    _sem_segredo(ch, antigo.id)
    ch.aprovar_pedido(p.id)

    def falhar(*_):
        raise RuntimeError("sem base")
    with monkeypatch.context() as m:
        m.setattr(ch, "_inserir_chave", falhar)
        for tentar in (lambda: ch.levantar(p.segredo), lambda: ch.aprovar_pedido(antigo.id)):
            with pytest.raises(RuntimeError):
                tentar()
    assert [x.id for x in ch.listar_pedidos()] == [antigo.id] and ch.listar() == []       # volta a ficar por decidir
    assert ch.aprovar_pedido(antigo.id).chave is not None and ch.levantar(p.segredo) is not None and len(ch.listar()) == 2


# ------------------------------------------------------------------ autenticacao e documentacao
def test_sem_chave_ou_com_chave_errada_e_401(cliente):
    assert cliente.post("/api/v1/batches", json=_itens((1, 10))).status_code == 401
    assert cliente.get("/api/v1/usage", headers={"X-API-Key": "rk_" + "x" * 40}).status_code == 401
    assert cliente.get("/api/v1/usage", headers=cliente.h).status_code == 200


def test_muitas_falhas_do_mesmo_ip_dao_429(cliente):
    codigos = [cliente.get("/api/v1/usage", headers={"X-API-Key": "rk_" + "y" * 40}).status_code for _ in range(25)]
    assert codigos[0] == 401 and codigos[-1] == 429


def test_cabecalhos_de_limite_de_taxa_em_toda_a_resposta(cliente, monkeypatch):
    monkeypatch.setenv("API_PEDIDOS_POR_MIN", "5")
    r1 = cliente.get("/api/v1/usage", headers=cliente.h)
    assert r1.headers["x-ratelimit-limit"] == "5" and r1.headers["x-ratelimit-remaining"] == "4" and int(r1.headers["x-ratelimit-reset"]) == 0
    r2 = cliente.get("/api/v1/usage", headers=cliente.h)
    assert r2.headers["x-ratelimit-remaining"] == "3"
    for _ in range(3):
        cliente.get("/api/v1/usage", headers=cliente.h)
    esgotado = cliente.get("/api/v1/usage", headers=cliente.h)
    assert esgotado.status_code == 429 and esgotado.headers["x-ratelimit-remaining"] == "0" and int(esgotado.headers["x-ratelimit-reset"]) > 0
    sem_chave = cliente.get("/api/v1/usage", headers={"X-API-Key": "rk_" + "z" * 40})
    assert sem_chave.status_code == 401 and "x-ratelimit-limit" not in sem_chave.headers


def test_usage_mostra_a_janela_de_pedidos_por_minuto(cliente, monkeypatch):
    monkeypatch.setenv("API_PEDIDOS_POR_MIN", "10")
    u = cliente.get("/api/v1/usage", headers=cliente.h).json()
    assert u["requests_per_minute_limit"] == 10 and u["requests_remaining_this_minute"] == 9


def test_swagger_e_openapi_da_v1_com_o_esquema_de_seguranca(cliente):
    assert cliente.get("/api/v1/docs").status_code == 200
    d = cliente.get("/api/v1/openapi.json").json()
    assert d["components"]["securitySchemes"]["APIKeyHeader"] == {"type": "apiKey", "in": "header", "name": "X-API-Key", "description": d["components"]["securitySchemes"]["APIKeyHeader"]["description"]}
    assert {"/batches", "/batches/{id_}", "/batches/{id_}/template", "/batches/{id_}/digits", "/batches/{id_}/start", "/batches/{id_}/cancel",
            "/batches/{id_}/download", "/batches/{id_}/items/{n}/download", "/usage"} <= set(d["paths"])
    assert cliente.get("/api/docs").status_code == 200                                # o Swagger interno continua
    assert cliente.get("/api/v1/usage", headers=cliente.h).headers["x-robots-tag"].startswith("noindex")


def test_o_openapi_chega_para_gerar_um_cliente(cliente):
    d = cliente.get("/api/v1/openapi.json").json()
    rotas = {(m, c): op for c, ms in d["paths"].items() for m, op in ms.items()}
    assert set(rotas[("put", "/batches/{id_}/template")]["requestBody"]["content"]) == {"application/pdf"}
    assert set(rotas[("put", "/batches/{id_}/digits")]["requestBody"]["content"]) == {"image/png", "image/jpeg", "application/pdf"}
    com_chave = {k: op for k, op in rotas.items() if op.get("security")}
    assert set(rotas) - set(com_chave) == {("post", "/signup"), ("post", "/signup/claim")}
    for k, op in com_chave.items():
        assert {"401", "429"} <= set(op["responses"]), k
        assert k == ("get", "/usage") or k[1] == "/batches" or k[0] == "delete" or "404" in op["responses"], k
    for k in (("put", "/batches/{id_}/template"), ("put", "/batches/{id_}/digits"), ("post", "/batches/{id_}/start")):
        assert "409" in rotas[k]["responses"], k
    for k in (("put", "/batches/{id_}/template"), ("put", "/batches/{id_}/digits"), ("post", "/batches")):
        assert {"413", "503"} <= set(rotas[k]["responses"]), k
    cabecalhos = {k: {p["name"] for p in op.get("parameters", []) if p["in"] == "header"} for k, op in rotas.items()}
    assert cabecalhos[("post", "/batches")] == {"Idempotency-Key", "X-Lingua"} and "X-Lingua" in cabecalhos[("get", "/batches/{id_}")]
    for k, op in rotas.items():                                                          # nenhuma rota declara o 422 do FastAPI, que nao e o que sai
        for codigo, resposta in op["responses"].items():
            esquema = resposta.get("content", {}).get("application/json", {}).get("schema", {})
            nomes = {x["$ref"].rsplit("/", 1)[-1] for x in esquema.get("anyOf", [esquema]) if "$ref" in x}
            if codigo[0] in "45":
                assert nomes == ({"ApiError", "ValidationError"} if codigo == "422" else {"ApiError"}), (k, codigo)
    assert "application/json" not in rotas[("get", "/batches/{id_}/download")]["responses"]["200"]["content"]


def test_os_erros_tem_mesmo_o_formato_declarado(cliente):
    from web.api_v1 import ApiError, ValidationError
    sem_chave = cliente.get("/api/v1/usage")
    regra = cliente.post("/api/v1/batches", json={"items": [dict(name="x", first=10, last=1)]}, headers=cliente.h)
    forma = cliente.post("/api/v1/batches", json={"items": []}, headers=cliente.h)
    assert [r.status_code for r in (sem_chave, regra, forma)] == [401, 422, 422]
    ApiError(**sem_chave.json())
    ApiError(**regra.json())
    assert ValidationError(**forma.json()).detail[0].loc == ["body", "items"]


def test_admin_cria_lista_e_revoga_chaves(tmp_path, motor, monkeypatch):
    monkeypatch.setenv("ADMIN_TOKEN", "uma-palavra-passe-longa-123")
    with TestClient(criar_app(frontend=tmp_path / "f", armazenamento=tmp_path / "d", motor=motor)) as c:
        assert c.get("/api/admin/chaves").status_code == 404 and c.post("/api/admin/chaves", json={"nome": "x"}).status_code == 404
        assert c.post("/api/admin/entrar", json={"token": "uma-palavra-passe-longa-123"}).status_code == 200
        criada = c.post("/api/admin/chaves", json={"nome": "Associação X", "quota_dia": 500}).json()
        assert criada["chave"].startswith("rk_") and criada["quota_dia"] == 500
        lista = c.get("/api/admin/chaves").json()
        assert [x["nome"] for x in lista] == ["Associação X"] and "chave" not in lista[0] and lista[0]["usados_hoje"] == 0
        assert c.get("/api/v1/usage", headers={"X-API-Key": criada["chave"]}).json()["daily_quota_numbers"] == 500
        assert c.delete(f"/api/admin/chaves/{criada['id']}").status_code == 204
        assert c.get("/api/v1/usage", headers={"X-API-Key": criada["chave"]}).status_code == 401
        assert c.delete(f"/api/admin/chaves/{criada['id']}").status_code == 404


def test_quem_pede_levanta_a_chave_uma_so_vez_depois_de_aprovada(tmp_path, motor, monkeypatch, caplog):
    monkeypatch.setenv("ADMIN_TOKEN", "uma-palavra-passe-longa-123")
    with TestClient(criar_app(frontend=tmp_path / "f", armazenamento=tmp_path / "d", motor=motor)) as c:
        monkeypatch.setattr(logging.getLogger("rifas"), "propagate", True)                          # o registo estruturado tambem passa pelo `caplog`
        r = c.post("/api/v1/signup", json={"name": "Associação Y"})
        assert r.status_code == 201 and r.headers["cache-control"] == "no-store" and "/signup/claim" in r.json()["message"]
        id_, segredo = r.json()["id"], {"claim_secret": r.json()["claim_secret"]}
        espera = c.post("/api/v1/signup/claim", json=segredo)
        assert espera.status_code == 202 and espera.json()["state"] == "pending" and espera.json()["api_key"] == ""
        c.post("/api/admin/entrar", json={"token": "uma-palavra-passe-longa-123"})
        pendentes = c.get("/api/admin/pedidos-chave").json()
        assert [p["nome"] for p in pendentes] == ["Associação Y"] and segredo["claim_secret"] not in str(pendentes)
        aprovado = c.post(f"/api/admin/pedidos-chave/{id_}/aprovar", json={"quota_dia": 777}).json()
        assert aprovado == {"nome": "Associação Y", "quota_dia": 777, "por_levantar": True}         # o painel nao ve a chave
        assert c.get("/api/admin/pedidos-chave").json() == [] and c.get("/api/admin/chaves").json() == []
        assert c.post(f"/api/admin/pedidos-chave/{id_}/aprovar", json={}).status_code == 404         # ja decidido
        dada = c.post("/api/v1/signup/claim", json=segredo)
        assert dada.status_code == 200 and dada.headers["cache-control"] == "no-store" and dada.json()["daily_quota_numbers"] == 777
        chave = dada.json()["api_key"]
        assert c.get("/api/v1/usage", headers={"X-API-Key": chave}).json()["name"] == "Associação Y"
        outra_vez = c.post("/api/v1/signup/claim", json=segredo)
        errado = c.post("/api/v1/signup/claim", json={"claim_secret": "rcs_" + "x" * 32})
        assert outra_vez.status_code == errado.status_code == 404 and outra_vez.json() == errado.json()      # nao se distinguem
        assert errado.headers["cache-control"] == "no-store"
        registos = caplog.text + repr(eventos_gravados(c.app.state.servico.metricas, "chave_levantada")) + str(c.get("/api/admin/auditoria").json())
        assert "chave_levantada" in caplog.text and chave[:20] not in registos and segredo["claim_secret"][:20] not in registos     # o evento corta aos 40


def test_levantar_tem_limite_de_pedidos_por_ip(cliente):
    codigos = [cliente.post("/api/v1/signup/claim", json={"claim_secret": "rcs_" + "x" * 32}).status_code for _ in range(12)]
    assert codigos == [404] * 10 + [429] * 2


def test_o_caracter_nulo_no_nome_do_pedido_recusa_se_antes_da_base(cliente, monkeypatch):
    """#457: o Postgres nao o guarda (erro 500); o SQLite dos testes aceita-o, por isso se confirma que nem la chega."""
    chegaram = []
    monkeypatch.setattr(cliente.serv.chaves, "pedir", chegaram.append)
    r = cliente.post("/api/v1/signup", json={"name": "Clube\x00"})
    assert r.status_code == 422 and r.json()["detail"][0]["loc"] == ["body", "name"] and chegaram == []


def test_recusar_pedido_nao_cria_chave(tmp_path, motor, monkeypatch):
    monkeypatch.setenv("ADMIN_TOKEN", "uma-palavra-passe-longa-123")
    with TestClient(criar_app(frontend=tmp_path / "f", armazenamento=tmp_path / "d", motor=motor)) as c:
        id_ = c.post("/api/v1/signup", json={"name": "Z"}).json()["id"]
        c.post("/api/admin/entrar", json={"token": "uma-palavra-passe-longa-123"})
        assert c.post(f"/api/admin/pedidos-chave/{id_}/recusar").status_code == 204
        assert c.get("/api/admin/pedidos-chave").json() == []
        assert c.post(f"/api/admin/pedidos-chave/{id_}/recusar").status_code == 404


def test_signup_tem_limite_de_pedidos_por_ip_e_claude_token_e_so_leitura(tmp_path, motor, monkeypatch):
    monkeypatch.setenv("ADMIN_TOKEN", "uma-palavra-passe-longa-123")
    monkeypatch.setenv("CLAUDE_TOKEN", "um-token-de-leitura-longo-456")
    with TestClient(criar_app(frontend=tmp_path / "f", armazenamento=tmp_path / "d", motor=motor)) as c:
        codigos = [c.post("/api/v1/signup", json={"name": "x"}).status_code for _ in range(7)]
        assert codigos[:5] == [201] * 5 and codigos[5:] == [429, 429]
        c.post("/api/admin/entrar", json={"token": "uma-palavra-passe-longa-123"})
        pedido = c.get("/api/admin/pedidos-chave").json()[0]["id"]
        c.post("/api/admin/entrar", json={"token": "um-token-de-leitura-longo-456"})
        assert c.get("/api/admin/pedidos-chave").status_code == 200                                 # leitura: continua a ver
        assert c.post(f"/api/admin/pedidos-chave/{pedido}/aprovar", json={}).status_code == 403      # escrita: recusado
        assert c.post(f"/api/admin/pedidos-chave/{pedido}/recusar").status_code == 403


# ------------------------------------------------------------------ o lote de ponta a ponta
def test_a_ordem_por_pilha_e_por_item_e_por_ficheiro(cliente, tmp_path):
    from core.motor import linhas_de_numeros

    def folhas_do(pdf: bytes) -> list:
        (tmp_path / "x.pdf").write_bytes(pdf)
        return [sorted(set(x)) for x in numeros_pdf(tmp_path / "x.pdf", 4)]
    corpo = _itens((1, 10), (1, 13))
    corpo["items"][1] |= {"order": "stack"}
    id_ = _preparar(cliente, corpo)
    assert cliente.post(f"/api/v1/batches/{id_}/start", headers=cliente.h).status_code == 202 and _esperar(cliente, id_)["state"] == "done"
    folhas = []
    for i in range(2):
        r = cliente.get(f"/api/v1/batches/{id_}/items/{i}/download", headers=cliente.h)
        pdfs = [r.content] if r.content.startswith(b"%PDF") else [z.read(n) for z in [zipfile.ZipFile(io.BytesIO(r.content))] for n in sorted(z.namelist())]
        folhas.append([folhas_do(p) for p in pdfs])
    n = len(folhas[0][0][0])
    assert folhas == [[linhas_de_numeros(1, 10, n, 4)], [linhas_de_numeros(1, 10, n, 4, True), linhas_de_numeros(11, 13, n, 4, True)]]
    corpo["items"][1]["order"] = "random"
    assert cliente.post("/api/v1/batches", json=corpo, headers=cliente.h).status_code == 422


def test_step_e_suffix_contam_so_os_numeros_que_existem(cliente, tmp_path):
    corpo = _itens((1, 20))
    corpo["items"][0] |= {"step": 3, "suffix": "-A", "per_file": None}
    ensaio = cliente.post("/api/v1/batches?dry_run=true", json=corpo, headers=cliente.h).json()
    assert ensaio["numbers_total"] == 7
    id_ = _preparar(cliente, corpo)
    assert cliente.post(f"/api/v1/batches/{id_}/start", headers=cliente.h).status_code == 202 and _esperar(cliente, id_)["state"] == "done"
    pdf = cliente.get(f"/api/v1/batches/{id_}/items/0/download", headers=cliente.h).content
    (tmp_path / "x.pdf").write_bytes(pdf)
    assert sorted({n for folha in numeros_pdf(tmp_path / "x.pdf", 4) for n in folha}) == ["0001", "0004", "0007", "0010", "0013", "0016", "0019"]
    assert "0019-A" in "".join(PdfReader(io.BytesIO(pdf)).pages[-1].extract_text().split())
    for mau in ({"step": 0}, {"step": 1001}, {"suffix": "A1"}, {"suffix": "ABCDEFG"}):
        assert cliente.post("/api/v1/batches", json={"items": [corpo["items"][0] | mau]}, headers=cliente.h).status_code == 422, mau


def test_back_text_da_uma_folha_do_verso_por_folha(cliente):
    corpo = _itens((1, 12))
    corpo["items"][0] |= {"back_text": "Prizes until 31/1\nCall 912 345 678", "per_file": None}
    id_ = _preparar(cliente, corpo)
    assert cliente.post(f"/api/v1/batches/{id_}/start", headers=cliente.h).status_code == 202
    d = _esperar(cliente, id_)
    assert d["state"] == "done" and d["items"][0]["total"] == d["items"][0]["done"] == 6
    paginas = PdfReader(io.BytesIO(cliente.get(f"/api/v1/batches/{id_}/items/0/download", headers=cliente.h).content)).pages
    assert [("912" in p.extract_text()) for p in paginas] == [False, True] * 3
    corpo["items"][0]["back_text"] = "Olá 🎉 912345678"
    id_ = _preparar(cliente, corpo)
    r = cliente.post(f"/api/v1/batches/{id_}/start", headers=cliente.h)
    assert r.status_code == 422 and "[items/0]" in r.text and "912345678" not in r.text
    assert cliente.post("/api/v1/batches", json={"items": [corpo["items"][0] | {"back_text": "x" * 601}]}, headers=cliente.h).status_code == 422


def test_lote_de_ponta_a_ponta(cliente):
    id_ = _preparar(cliente, _itens((1, 20), (101, 125)))
    r = cliente.post(f"/api/v1/batches/{id_}/start", headers=cliente.h)
    assert r.status_code == 202 and r.json()["state"] in ("running",)
    d = _esperar(cliente, id_)
    assert d["state"] == "done" and [i["state"] for i in d["items"]] == ["done", "done"], d
    assert d["numbers_total"] == 45 and d["download_url"].endswith(f"/batches/{id_}/download")
    assert d["items"][0]["files"] == ["Rifa 0_0001-0010.pdf", "Rifa 0_0011-0020.pdf"] or len(d["items"][0]["files"]) == 2
    # cada item: 20 numeros em ficheiros de 10 -> ZIP; 25 em ficheiros de 10 -> 3 PDFs
    z0 = cliente.get(f"/api/v1/batches/{id_}/items/0/download", headers=cliente.h)
    assert z0.status_code == 200 and z0.headers["content-type"] == "application/zip"
    assert len(zipfile.ZipFile(io.BytesIO(z0.content)).namelist()) == 2
    tudo = cliente.get(f"/api/v1/batches/{id_}/download", headers=cliente.h)
    nomes = zipfile.ZipFile(io.BytesIO(tudo.content)).namelist()
    assert tudo.status_code == 200 and len(nomes) == 5 and all(n.endswith(".pdf") for n in nomes)
    pdf = zipfile.ZipFile(io.BytesIO(tudo.content)).read(nomes[0])
    assert len(PdfReader(io.BytesIO(pdf)).pages) >= 1
    u = cliente.get("/api/v1/usage", headers=cliente.h).json()
    assert u["used_today_numbers"] == 45 and u["remaining_today_numbers"] == 55 and u["active_batches"] == 1
    assert cliente.delete(f"/api/v1/batches/{id_}", headers=cliente.h).status_code == 204
    assert cliente.get(f"/api/v1/batches/{id_}", headers=cliente.h).status_code == 404
    assert cliente.get("/api/v1/usage", headers=cliente.h).json()["active_batches"] == 0


@pytest.mark.parametrize("o_que, ficheiro", [("template", "template_exemplo_1_rifa.pdf"), ("digits", "digitos_exemplo.pdf")])
def test_com_o_motor_ocupado_o_lote_fica_com_os_ficheiros_que_tinha(cliente, motor, o_que, ficheiro):
    id_ = _preparar(cliente, _itens((1, 10)))
    url, pasta = f"/api/v1/batches/{id_}", next(p for p in (cliente.serv.sessoes.armazem.raiz).iterdir() if (p / "template.pdf").is_file())
    antes, disco = cliente.get(url, headers=cliente.h).json(), {p.name: p.read_bytes() for p in pasta.iterdir()}
    assert motor.reservar("outra-pessoa")
    try:
        assert cliente.put(f"{url}/{o_que}", content=(FX / ficheiro).read_bytes(), headers=cliente.h).status_code == 503
    finally:
        motor.geracao = None
    assert cliente.get(url, headers=cliente.h).json() == antes and {p.name: p.read_bytes() for p in pasta.iterdir()} == disco


def test_um_envio_que_acaba_depois_de_o_lote_arrancar_e_recusado(cliente, monkeypatch):
    from web import api_v1
    id_ = _preparar(cliente, _itens((1, 10)))
    api = next(r.app for r in cliente.app.routes if getattr(r, "name", "") == "api_v1")
    lote = api.state.lotes.obter(id_, api.state.servico.chaves.autenticar(cliente.chave).id)

    async def corpo_lento(*_):
        lote.fase = "running"
        return (FX / "template_exemplo_1_rifa.pdf").read_bytes()

    monkeypatch.setattr(api_v1, "ler_corpo", corpo_lento)
    s = cliente.serv.sessoes._todas[lote.sessao]
    analise = s.analise
    assert cliente.put(f"/api/v1/batches/{id_}/template", content=b"x", headers=cliente.h).status_code == 409
    assert s.analise is analise
    lote.fase = "preparing"


def test_lote_de_vales_numerados_sem_upload(cliente):
    corpo = _itens((1, 5), per_file=None) | {"voucher": {"design": "arraial", "title": "Festa", "amount": 2, "currency": "ficha", "currency_plural": "fichas"}}
    r = cliente.post("/api/v1/batches", json=corpo, headers=cliente.h)
    assert r.status_code == 201 and r.json()["state"] == "ready" and r.json()["template"]["state"] == "ok"           # pronto sem PUT nenhum
    id_ = r.json()["id"]
    assert cliente.post(f"/api/v1/batches/{id_}/start", headers=cliente.h).status_code == 202
    d = _esperar(cliente, id_)
    assert d["state"] == "done", d
    assert cliente.app.state.servico.metricas._consultar("SELECT tipo FROM eventos WHERE tipo IN ('funil', 'template', 'algarismos')") == []      # o funil é o do site (#453)


def test_lote_de_etiquetas_numeradas_sem_upload(cliente):
    corpo = _itens((1, 24), per_file=None) | {"label": {"format": "65x35", "title": "Bengaleiro", "text": "Guarde este talão"}}
    r = cliente.post("/api/v1/batches", json=corpo, headers=cliente.h)
    assert r.status_code == 201 and r.json()["state"] == "ready"
    id_ = r.json()["id"]
    assert cliente.post(f"/api/v1/batches/{id_}/start", headers=cliente.h).status_code == 202
    d = _esperar(cliente, id_)
    assert d["state"] == "done", d


def test_voucher_e_label_juntos_ou_invalidos_dao_422(cliente):
    corpo = _itens((1, 5)) | {"voucher": {"design": "arraial"}, "label": {"format": "65x35"}}
    r = cliente.post("/api/v1/batches", json=corpo, headers=cliente.h)
    assert r.status_code == 422 and "voucher" in r.json()["detail"] and "label" in r.json()["detail"]
    r = cliente.post("/api/v1/batches", json=_itens((1, 5)) | {"voucher": {"design": "inexistente"}}, headers=cliente.h)
    assert r.status_code == 422
    assert cliente.get("/api/v1/usage", headers=cliente.h).json()["active_batches"] == 0                             # nada ficou por limpar
    r = cliente.post("/api/v1/batches?dry_run=true", json=_itens((1, 5)) | {"voucher": {"design": "arraial"}}, headers=cliente.h)
    assert r.status_code == 422


def test_item_unico_descarrega_o_pdf_direto(cliente):
    id_ = _preparar(cliente, {"items": [dict(name="Só um", first=1, last=8, digits=4)]})
    cliente.post(f"/api/v1/batches/{id_}/start", headers=cliente.h)
    d = _esperar(cliente, id_)
    r = cliente.get(d["items"][0]["download_url"], headers=cliente.h)
    assert d["state"] == "done" and r.headers["content-type"] == "application/pdf" and r.content.startswith(b"%PDF-")


def test_o_lote_so_e_visto_pela_chave_que_o_criou(cliente):
    id_ = _preparar(cliente, _itens((1, 5)))
    outra = cliente.serv.chaves.criar("outra", 100)[1]
    assert cliente.get(f"/api/v1/batches/{id_}", headers={"X-API-Key": outra}).status_code == 404
    assert cliente.delete(f"/api/v1/batches/{id_}", headers={"X-API-Key": outra}).status_code == 204       # nao apaga o de outra chave
    assert cliente.get(f"/api/v1/batches/{id_}", headers=cliente.h).status_code == 200


# ------------------------------------------------------------------ limites
def test_limites_do_lote(cliente, monkeypatch):
    monkeypatch.setenv("API_MAX_ITENS", "2")
    assert cliente.post("/api/v1/batches", json=_itens((1, 5), (1, 5), (1, 5)), headers=cliente.h).status_code == 422
    assert cliente.post("/api/v1/batches", json=_itens((1, 2000)), headers=cliente.h).status_code == 422          # MAX_NUMEROS=1000
    assert cliente.post("/api/v1/batches", json={"items": []}, headers=cliente.h).status_code == 422
    monkeypatch.setenv("API_MAX_NUMEROS_LOTE", "30")
    assert cliente.post("/api/v1/batches", json=_itens((1, 20), (1, 20)), headers=cliente.h).status_code == 422
    r = cliente.post("/api/v1/batches", json={"items": [dict(name="x", first=10, last=1)]}, headers=cliente.h)
    assert r.status_code == 422 and r.json()["detail"].startswith("[items/0]")


@pytest.mark.parametrize("prefixos", [["A" * 121], ["A" * 6 + " " * 120, "B1"]])
def test_um_prefixo_comprido_demais_e_um_aviso_do_item(cliente, prefixos):
    """#457: passava do tamanho do campo do site e dava erro 500."""
    itens = _itens((1, 5))
    itens["items"].append(dict(name="x", first=1, last=5, prefixes=prefixos))
    r = cliente.post("/api/v1/batches", json=itens, headers=cliente.h)
    assert r.status_code == 422 and r.json()["tipo"] == "aviso" and r.json()["detail"].startswith("[items/1]"), r.text


def test_os_espacos_a_volta_dos_prefixos_nao_contam(cliente):
    r = cliente.post("/api/v1/batches", json=_itens((1, 5), prefixes=["A-" + " " * 200, "B-"]), headers=cliente.h)
    assert r.status_code == 201 and r.json()["numbers_total"] == 10, r.text


def test_a_quota_diaria_recusa_o_arranque_sem_gastar(cliente):
    id_ = _preparar(cliente, _itens((1, 60), (1, 60)))                                # 120 > quota 100
    r = cliente.post(f"/api/v1/batches/{id_}/start", headers=cliente.h)
    assert r.status_code == 429 and "Daily quota" in r.json()["detail"]
    assert cliente.get("/api/v1/usage", headers=cliente.h).json()["used_today_numbers"] == 0
    assert cliente.get(f"/api/v1/batches/{id_}", headers=cliente.h).json()["state"] == "ready"


def test_lotes_ativos_por_chave(cliente, monkeypatch):
    monkeypatch.setenv("API_LOTES_ATIVOS", "2")
    ids = [cliente.post("/api/v1/batches", json=_itens((1, 5)), headers=cliente.h) for _ in range(3)]
    assert [r.status_code for r in ids] == [201, 201, 429]
    cliente.delete(f"/api/v1/batches/{ids[0].json()['id']}", headers=cliente.h)
    assert cliente.post("/api/v1/batches", json=_itens((1, 5)), headers=cliente.h).status_code == 201


def test_dry_run_nao_cria_nada_nem_gasta_vaga_de_lote(cliente, monkeypatch):
    monkeypatch.setenv("API_LOTES_ATIVOS", "1")
    r = cliente.post("/api/v1/batches?dry_run=true", json=_itens((1, 20), (101, 125)), headers=cliente.h)
    assert r.status_code == 201 and r.json() == {"dry_run": True, "items": [
        {"index": 0, "name": "Rifa 0", "numbers": 20}, {"index": 1, "name": "Rifa 1", "numbers": 25}], "numbers_total": 45}
    assert cliente.get("/api/v1/usage", headers=cliente.h).json()["active_batches"] == 0           # nenhum lote ficou para tras
    assert cliente.post("/api/v1/batches", json=_itens((1, 5)), headers=cliente.h).status_code == 201     # a vaga continua livre
    r = cliente.post("/api/v1/batches?dry_run=true", json={"items": [dict(name="x", first=10, last=1)]}, headers=cliente.h)
    assert r.status_code == 422 and r.json()["detail"].startswith("[items/0]")                     # os erros continuam a aparecer


def test_idempotency_key_repete_o_mesmo_lote_sem_duplicar(cliente, monkeypatch):
    monkeypatch.setenv("API_LOTES_ATIVOS", "10")
    cab = cliente.h | {"Idempotency-Key": "pedido-1"}
    r1 = cliente.post("/api/v1/batches", json=_itens((1, 5)), headers=cab)
    r2 = cliente.post("/api/v1/batches", json=_itens((1, 999)), headers=cab)                       # corpo diferente: ignorado, devolve o 1o
    assert r1.status_code == r2.status_code == 201 and r1.json()["id"] == r2.json()["id"]
    assert cliente.get("/api/v1/usage", headers=cliente.h).json()["active_batches"] == 1           # um so lote, nao dois
    outro = cliente.post("/api/v1/batches", json=_itens((1, 5)), headers=cliente.h | {"Idempotency-Key": "pedido-2"})
    assert outro.status_code == 201 and outro.json()["id"] != r1.json()["id"]                      # chave diferente: lote novo
    sem_chave = [cliente.post("/api/v1/batches", json=_itens((1, 5)), headers=cliente.h) for _ in range(2)]
    assert sem_chave[0].json()["id"] != sem_chave[1].json()["id"]                                  # sem a chave: nunca repete


def test_uploads_invalidos_e_fora_de_ordem(cliente):
    id_ = cliente.post("/api/v1/batches", json=_itens((1, 5)), headers=cliente.h).json()["id"]
    assert cliente.put(f"/api/v1/batches/{id_}/template", content=b"nao e um pdf", headers=cliente.h).status_code == 422
    assert cliente.put(f"/api/v1/batches/{id_}/digits", content=b"nem uma imagem", headers=cliente.h).status_code == 422
    assert cliente.post(f"/api/v1/batches/{id_}/start", headers=cliente.h).status_code == 409           # sem ficheiros
    assert cliente.get(f"/api/v1/batches/{id_}", headers=cliente.h).json()["state"] == "waiting_files"
    assert cliente.get(f"/api/v1/batches/{id_}/download", headers=cliente.h).status_code == 404
    assert cliente.get("/api/v1/batches/inexistente", headers=cliente.h).status_code == 404


def test_um_lote_nao_arranca_duas_vezes(cliente):
    id_ = _preparar(cliente, _itens((1, 5)))
    assert cliente.post(f"/api/v1/batches/{id_}/start", headers=cliente.h).status_code == 202
    assert cliente.post(f"/api/v1/batches/{id_}/start", headers=cliente.h).status_code == 409
    assert cliente.put(f"/api/v1/batches/{id_}/template", content=(FX / PDF_MULTI).read_bytes(), headers=cliente.h).status_code == 409
    _esperar(cliente, id_)


# ------------------------------------------------------------------ fila atras do site, cancelar, apagar
def test_o_lote_espera_pela_vez_do_motor(cliente):
    id_ = _preparar(cliente, _itens((1, 5)))
    assert cliente.serv.motor.reservar("alguem-do-site")                              # o site esta a gerar
    try:
        cliente.post(f"/api/v1/batches/{id_}/start", headers=cliente.h)
        time.sleep(0.8)
        d = cliente.get(f"/api/v1/batches/{id_}", headers=cliente.h).json()
        assert d["state"] == "running" and d["items"][0]["state"] == "queued"
    finally:
        cliente.serv.motor.geracao = None
    assert _esperar(cliente, id_)["state"] == "done"


def test_cancelar_um_lote_em_fila_nao_gera_nada(cliente):
    id_ = _preparar(cliente, _itens((1, 5), (6, 10)))
    assert cliente.serv.motor.reservar("alguem-do-site")
    try:
        cliente.post(f"/api/v1/batches/{id_}/start", headers=cliente.h)
        time.sleep(0.5)
        assert cliente.post(f"/api/v1/batches/{id_}/cancel", headers=cliente.h).json()["state"] in ("cancelling", "cancelled")
        d = _esperar(cliente, id_, ("cancelled",))
    finally:
        cliente.serv.motor.geracao = None
    assert [i["state"] for i in d["items"]] == ["cancelled", "cancelled"] and d["download_url"] == ""


def test_a_espera_pelo_motor_tem_limite(cliente, monkeypatch):
    import web.api_v1 as v1
    monkeypatch.setattr(v1.config, "api_espera_motor_min", lambda: 0)               # desiste logo
    id_ = _preparar(cliente, _itens((1, 5)))
    assert cliente.serv.motor.reservar("alguem-do-site")
    try:
        cliente.post(f"/api/v1/batches/{id_}/start", headers=cliente.h)
        d = _esperar(cliente, id_, ("failed",))
    finally:
        cliente.serv.motor.geracao = None
    assert d["items"][0]["state"] == "failed" and "busy" in d["items"][0]["error"]


# ------------------------------------------------------------------ a quota do que nao se gerou
def _gastos(c):
    return c.get("/api/v1/usage", headers=c.h).json()["used_today_numbers"]


def _motor_falso(monkeypatch, *respostas):
    """Cada geracao gasta uma resposta: `None` gera a serio, uma excecao faz de motor morto, qualquer outra coisa fica a gerar ate ser cancelada."""
    import web.api_v1 as v1
    a_serio, fila = v1.rotas._internal_generation, list(respostas)

    async def gerar(serv, s, pasta, args):
        r = fila.pop(0)
        if r is None:
            return await a_serio(serv, s, pasta, args)

        async def correr(*_):
            try:
                if isinstance(r, BaseException):
                    raise r
                while s.gerar.estado == "a_gerar":
                    await asyncio.sleep(0.02)
                return ("cancelado",)
            finally:
                serv.motor.geracao = None
        falso = SimpleNamespace(motor=SimpleNamespace(gerar=correr))
        return await a_serio(falso, s, pasta, args)
    monkeypatch.setattr(v1.rotas, "_internal_generation", gerar)


def _esperar_item(c, id_, i, estado):
    for _ in range(100):
        if c.get(f"/api/v1/batches/{id_}", headers=c.h).json()["items"][i]["state"] == estado:
            return
        time.sleep(0.05)
    raise AssertionError(f"o item {i} nunca ficou {estado}")


def test_um_lote_que_falha_por_o_motor_estar_ocupado_devolve_a_quota(cliente, monkeypatch):
    import web.api_v1 as v1
    monkeypatch.setattr(v1.config, "api_espera_motor_min", lambda: 0)
    id_ = _preparar(cliente, _itens((1, 60), (1, 40)))
    assert cliente.serv.motor.reservar("alguem-do-site")
    try:
        assert cliente.post(f"/api/v1/batches/{id_}/start", headers=cliente.h).status_code == 202
        assert _gastos(cliente) == 100
        _esperar(cliente, id_, ("failed",))
    finally:
        cliente.serv.motor.geracao = None
    assert _gastos(cliente) == 0


def test_o_motor_morto_a_meio_devolve_a_quota_e_um_lote_parcial_so_paga_o_que_entregou(cliente, monkeypatch):
    _motor_falso(monkeypatch, BrokenProcessPool(), None, BrokenProcessPool())
    id_ = _preparar(cliente, _itens((1, 60)))
    cliente.post(f"/api/v1/batches/{id_}/start", headers=cliente.h)
    assert _esperar(cliente, id_)["state"] == "failed" and _gastos(cliente) == 0
    id_ = _preparar(cliente, _itens((1, 5), (1, 90)))
    cliente.post(f"/api/v1/batches/{id_}/start", headers=cliente.h)
    d = _esperar(cliente, id_)
    assert [i["state"] for i in d["items"]] == ["done", "failed"] and _gastos(cliente) == 5


def test_cancelar_em_fila_devolve_tudo(cliente):
    id_ = _preparar(cliente, _itens((1, 60), (1, 40)))
    assert cliente.serv.motor.reservar("alguem-do-site")
    try:
        cliente.post(f"/api/v1/batches/{id_}/start", headers=cliente.h)
        cliente.post(f"/api/v1/batches/{id_}/cancel", headers=cliente.h)
        _esperar(cliente, id_, ("cancelled",))
    finally:
        cliente.serv.motor.geracao = None
    assert _gastos(cliente) == 0


@pytest.mark.parametrize("como", ["cancel", "delete"])
def test_interromper_a_meio_paga_o_item_que_estava_a_gerar_e_devolve_os_outros(cliente, monkeypatch, como):
    _motor_falso(monkeypatch, "a gerar")
    id_ = _preparar(cliente, _itens((1, 30), (1, 70)))
    cliente.post(f"/api/v1/batches/{id_}/start", headers=cliente.h)
    _esperar_item(cliente, id_, 0, "running")
    if como == "cancel":
        cliente.post(f"/api/v1/batches/{id_}/cancel", headers=cliente.h)
        _esperar(cliente, id_, ("cancelled",))
    else:
        assert cliente.delete(f"/api/v1/batches/{id_}", headers=cliente.h).status_code == 204
    assert _gastos(cliente) == 30


def test_a_quota_devolve_se_ao_dia_em_que_se_gastou(tmp_path):
    agora = [1_800_000_000.0]
    ch = chaves_api.Chaves(caminho=tmp_path / "k.sqlite3", relogio=lambda: agora[0])
    info, _ = ch.criar("a", 100)
    ontem = ch.hoje()
    ch.consumir(info, 80, ontem)
    agora[0] += 86400
    ch.consumir(info, 50)
    ch.devolver(info, 30, ontem, 0)
    assert ch.uso_por_dia(ontem) == [(ontem, 50, 1, 1), (ontem + 1, 50, 1, 1)]            # o lote continua a contar como pedido


def test_sem_base_a_devolucao_falha_mas_o_lote_acaba(cliente, monkeypatch):
    _motor_falso(monkeypatch, BrokenProcessPool())

    def sem_base(*_):
        raise OSError("sem base")
    monkeypatch.setattr(cliente.serv.chaves, "devolver", sem_base)
    id_ = _preparar(cliente, _itens((1, 5)))
    cliente.post(f"/api/v1/batches/{id_}/start", headers=cliente.h)
    assert _esperar(cliente, id_)["state"] == "failed"
    eventos_gravados(cliente.serv.metricas, "quota_por_devolver")


def test_apagar_um_lote_a_correr_liberta_o_motor(cliente):
    cliente.h["X-API-Key"] = cliente.serv.chaves.criar("grande", 1000)[1]              # a quota de 100 da `cliente` nem deixava arrancar
    id_ = _preparar(cliente, _itens((1, 900)))                                         # demora o suficiente
    assert cliente.post(f"/api/v1/batches/{id_}/start", headers=cliente.h).status_code == 202
    for _ in range(50):
        if cliente.get(f"/api/v1/batches/{id_}", headers=cliente.h).json()["items"][0]["state"] == "running":
            break
        time.sleep(0.1)
    assert cliente.get(f"/api/v1/batches/{id_}", headers=cliente.h).json()["items"][0]["state"] == "running"
    antes = cliente.serv.motor.reinicios
    assert cliente.delete(f"/api/v1/batches/{id_}", headers=cliente.h).status_code == 204
    assert cliente.serv.motor.reinicios == antes + 1                                   # o processo que gerava foi morto, nao se esperou que acabasse
    assert cliente.serv.motor.geracao is None
    nova = _preparar(cliente, _itens((1, 5)))                                          # o servidor continua a gerar
    cliente.post(f"/api/v1/batches/{nova}/start", headers=cliente.h)
    assert _esperar(cliente, nova)["state"] == "done"


def test_as_metricas_da_api_nao_levam_a_chave(cliente):
    id_ = _preparar(cliente, _itens((1, 5)))
    cliente.post(f"/api/v1/batches/{id_}/start", headers=cliente.h)
    _esperar(cliente, id_)
    texto = repr(eventos_gravados(cliente.serv.metricas, "api_geracao"))
    assert cliente.chave not in texto and cliente.chave[:7] not in texto.replace("api_v1", "") and "Rifa 0" not in texto
    assert "lote_arrancado" in texto and "api_geracao" in texto


# ------------------------------------------------------------------ callback_url (B12.4)
def test_callback_url_tem_de_ser_https(cliente):
    r = cliente.post("/api/v1/batches", json=_itens((1, 5)) | {"callback_url": "http://inseguro.exemplo/hook"}, headers=cliente.h)
    assert r.status_code == 422 and "https" in r.json()["detail"]


def test_callback_e_chamado_com_o_resultado_final_do_lote(cliente, monkeypatch):
    import web.api_v1 as v1
    chamadas = []

    def falso_enviar(url, corpo, **_kw):
        chamadas.append((url, corpo))
        return True
    monkeypatch.setattr(v1.callback, "enviar_com_repeticoes", falso_enviar)
    id_ = _preparar(cliente, _itens((1, 5)) | {"callback_url": "https://exemplo.pt/hook"})
    cliente.post(f"/api/v1/batches/{id_}/start", headers=cliente.h)
    _esperar(cliente, id_)
    fim = time.time() + 5
    while not chamadas and time.time() < fim:                     # a entrega corre numa tarefa a parte, depois do lote acabar
        time.sleep(0.05)
    assert len(chamadas) == 1
    url, corpo = chamadas[0]
    assert url == "https://exemplo.pt/hook"
    assert corpo["event"] == "batch.finished"
    assert corpo["batch"]["id"] == id_ and corpo["batch"]["state"] == "done"


def test_sem_callback_url_nao_chama_nada(cliente, monkeypatch):
    import web.api_v1 as v1
    chamadas = []
    monkeypatch.setattr(v1.callback, "enviar_com_repeticoes", lambda *a, **kw: chamadas.append(a) or True)
    id_ = _preparar(cliente, _itens((1, 5)))
    cliente.post(f"/api/v1/batches/{id_}/start", headers=cliente.h)
    _esperar(cliente, id_)
    time.sleep(0.3)
    assert chamadas == []


# ------------------------------------------------------------------ o mesmo SQL no Postgres a sério (precisa de TEST_DATABASE_URL; o CI tem um contentor)
import os  # noqa: E402

URL_PG = os.environ.get("TEST_DATABASE_URL", "")


@pytest.mark.skipif(not URL_PG, reason="sem TEST_DATABASE_URL")
def test_chaves_e_quotas_no_postgres():
    ch = chaves_api.Chaves(url_bd=URL_PG)
    ch._executar("DELETE FROM api_uso")
    ch._executar("DELETE FROM api_chaves")
    info, chave = ch.criar("pg", 100)
    assert ch.autenticar(chave).id == info.id and ch.autenticar(chave + "x") is None
    assert [c.nome for c in ch.listar()] == ["pg"]
    assert ch.consumir(info, 60) and not ch.consumir(info, 41) and ch.uso_hoje(info) == (60, 1)
    assert ch.consumir(info, 40) and not ch.consumir(info, 1)
    ch.devolver(info, 40)
    assert ch.uso_hoje(info) == (60, 1)
    ch.devolver(info, 10, ch.hoje(), 0)
    assert ch.uso_hoje(info) == (50, 1)
    assert ch.revogar(info.id) and not ch.revogar(info.id) and ch.autenticar(chave) is None
    assert chave.encode() not in repr(ch._executar("SELECT * FROM api_chaves")).encode()           # so o hash na base


@pytest.mark.skipif(not URL_PG, reason="sem TEST_DATABASE_URL")
def test_aprovacoes_e_levantamentos_em_simultaneo_no_postgres():
    ch = chaves_api.Chaves(url_bd=URL_PG)
    ch._executar("DELETE FROM api_chaves")
    ch._executar("DELETE FROM api_pedidos")
    assert _aprovar_em_simultaneo(ch) == [1] * 20
    assert _levantar_em_simultaneo(ch) == [1] * 20 and len(ch.listar()) == 20
    p = ch.pedir("pg")
    assert ch.levantar(p.segredo) == "pendente"
    _sem_segredo(ch, p.id)
    assert ch.aprovar_pedido(p.id).chave is not None and ch.levantar(p.segredo) is None
