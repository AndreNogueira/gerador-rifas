"""Os ficheiros de cada sessao: ficam enquanto a sessao viver, trocam-se por inteiro ou nada, e so quem tem o id os volta a receber."""
import json
import os
import shutil
import time
import urllib.parse
from pathlib import Path

import pytest

pytest.importorskip("fastapi", reason="a webapp precisa do grupo `web` (uv sync)")
from fastapi.testclient import TestClient

import core
from web import trabalhos
from web.app import criar_app
from web.trabalhos import Motor

FX = Path(__file__).resolve().parent / "fixtures"
PDF_MULTI, PDF_UMA = "template_exemplo.pdf", "template_exemplo_1_rifa.pdf"
PT = {"X-Lingua": "pt"}


@pytest.fixture(scope="module")
def motor():
    m = Motor(tempo_maximo_s=60)
    yield m
    m.parar()


@pytest.fixture
def cliente(tmp_path, motor):
    with TestClient(criar_app(frontend=tmp_path / "sem_frontend", armazenamento=tmp_path / "dados", motor=motor)) as c:
        c.dados, c.servico = tmp_path / "dados", c.app.state.servico
        yield c


def _enviar(c, s, o_que, ficheiro, nome=""):
    return c.put(f"/api/sessoes/{s}/{o_que}", content=(FX / ficheiro).read_bytes(), headers={"X-Nome": urllib.parse.quote(nome or ficheiro), **PT})


def _pronta(c, template=PDF_MULTI):
    s = c.post("/api/sessoes").json()["sessao"]
    assert _enviar(c, s, "template", template).status_code == 200
    assert _enviar(c, s, "algarismos", "digitos_exemplo.png").json()["pronto"]
    return s


def _campos(**kw):
    return {"nome": "Rifa", "inicio": "1", "fim": "20", "digitos": "4", "modo": "unico", "papel": "A4", "margem": "5", **kw}


def _gerar(c, s, **kw):
    r = c.post(f"/api/sessoes/{s}/gerar", json=_campos(**kw), headers=PT)
    assert r.status_code == 202, r.text
    fim = time.time() + 60
    while time.time() < fim:
        t = c.get(f"/api/sessoes/{s}/trabalho", headers=PT).json()
        if t["estado"] not in ("a_gerar", "a_cancelar"):
            return t
        time.sleep(0.1)
    raise AssertionError("a geracao nao acabou a tempo")


# ------------------------------------------------------------------ a sessao viva guarda os seus ficheiros (#327)
def _envelhecer(pasta, segundos):
    ha_tempos = time.time() - segundos
    for p in [*pasta.rglob("*"), pasta]:
        os.utime(p, (ha_tempos, ha_tempos))


def test_sessao_ativa_com_ficheiros_antigos_continua_a_previsualizar_e_a_descarregar(cliente):
    s, orfa = _pronta(cliente), "o" * 24
    assert _gerar(cliente, s)["estado"] == "ok"
    (cliente.dados / orfa).mkdir()
    _envelhecer(cliente.dados / s, 7200)
    _envelhecer(cliente.dados / orfa, 7200)
    cliente.servico.sessoes._todas[s].ultimo = time.time() - 60          # tocada ha 1 minuto
    assert cliente.servico.sessoes.limpar() == 0
    assert not (cliente.dados / orfa).exists()                             # a pasta de ninguem continua a ser apagada
    assert cliente.get(f"/api/sessoes/{s}").json()["tem_modelo"] is True
    assert cliente.get(f"/api/sessoes/{s}/descarregar").content.startswith(b"%PDF-")
    assert cliente.post(f"/api/sessoes/{s}/previa", json=_campos()).status_code == 200


@pytest.mark.parametrize("metodo, rota", [("get", ""), ("post", "/previa"), ("post", "/gerar"), ("get", "/descarregar"), ("get", "/modelo.pdf")])
def test_se_a_pasta_desapareceu_a_sessao_expirou(cliente, metodo, rota):
    s = _pronta(cliente)
    shutil.rmtree(cliente.dados / s)
    r = cliente.request(metodo, f"/api/sessoes/{s}{rota}", **({"json": _campos()} if metodo == "post" else {}))
    assert r.status_code == 404 and not (cliente.dados / s).exists()


def test_uma_falha_inesperada_so_mostra_um_codigo(cliente, caplog):
    """O texto da excecao traz o caminho do ficheiro no servidor: nem o utilizador nem o registo o recebem."""
    s = _pronta(cliente)
    (cliente.dados / s / "template.pdf").unlink()
    r = cliente.post(f"/api/sessoes/{s}/previa", json=_campos(), headers=PT)
    codigo = r.json()["detail"].removeprefix("Erro inesperado: ")
    assert r.status_code == 500 and len(codigo) == 8 and int(codigo, 16) >= 0
    erro = _gerar(cliente, s)["erro"]
    assert "template" not in erro and "FileNotFound" not in erro and str(cliente.dados) not in erro
    livro = cliente.servico.obs.livro()
    assert [e for e in livro["erros"] if e["tipo"] == "excecao" and e["excecao"] == "FileNotFoundError"]      # para o dono: a classe e o sitio
    assert [e for e in livro["erros"] if e["tipo"] == "geracao" and e["onde"] == "FileNotFoundError"]
    assert str(cliente.dados) not in json.dumps(livro)


def test_um_erro_do_sistema_dentro_de_uma_mensagem_nao_traz_o_caminho():
    try:
        try:
            raise OSError(28, "No space left on device", "/pasta/do/servidor/rifa.pdf")
        except OSError as e:
            raise core.ErroRifas("err_gravar", nome="rifa.pdf", erro=str(e)) from e
    except core.ErroRifas as e:
        assert trabalhos._erro(e) == ("erro", "err_gravar", {"nome": "rifa.pdf", "erro": "No space left on device"})


# ------------------------------------------------------------------ trocar os ficheiros: tudo ou nada (#331)
def _estado(c, s):
    d = c.get(f"/api/sessoes/{s}", headers=PT).json()
    d.pop("expira_em")
    return d


def _no_disco(c, s):
    return {str(p.relative_to(c.dados / s)): p.read_bytes() for p in (c.dados / s).rglob("*") if p.is_file()}


VALE = {"desenho": "arraial", "titulo": "Festa", "moeda": "ficha", "moeda_plural": "fichas"}
TROCAS = {
    "template": lambda c, s: _enviar(c, s, "template", PDF_UMA, "NOVO.pdf"),
    "algarismos": lambda c, s: _enviar(c, s, "algarismos", "digitos_exemplo.pdf", "NOVOS.pdf"),
    "galeria": lambda c, s: c.post(f"/api/sessoes/{s}/galeria", json={"desenho": "natal"}),
    "editor": lambda c, s: c.post(f"/api/sessoes/{s}/editor", json={"elementos": [{"tipo": "numero", "x": 20, "y": 20, "tamanho": 20}]}),
    "vales": lambda c, s: c.post(f"/api/sessoes/{s}/vales", json=VALE),
    "etiquetas": lambda c, s: c.post(f"/api/sessoes/{s}/etiquetas", json={}),
}


def _eventos(c):
    c.servico.metricas.descarregar(tudo=True)
    return c.servico.metricas._consultar("SELECT tipo, a, b, c, v1, v2, v3 FROM eventos WHERE tipo IN ('template', 'algarismos', 'funil') ORDER BY rowid")


@pytest.mark.parametrize("origem", ["galeria", "editor", "vales", "etiquetas"])
def test_quem_nao_carrega_ficheiros_tambem_entra_no_funil(cliente, origem):
    """O funil e «Modelos carregados» só conheciam os uploads (#453). Só contagens: nem títulos, nem nomes de ficheiros, nem qual a origem."""
    s = cliente.post("/api/sessoes").json()["sessao"]
    assert TROCAS[origem](cliente, s).json()["pronto"]
    linhas = _eventos(cliente)
    assert [x[:2] for x in linhas] == [("template", "ok"), ("algarismos", "ok"), ("funil", "upload_concluido"), ("funil", "algarismos_concluido")]
    assert all(x[2:4] == ("", "") and x[4] == x[6] == 0 for x in linhas) and linhas[0][5] > 0
    tudo = json.dumps(cliente.servico.metricas._consultar("SELECT * FROM eventos"), ensure_ascii=False).lower()
    assert not any(x in tudo for x in (".pdf", "festa", "ficha", s.lower()))
    resumo = {f["chave"]: f["n"] for f in cliente.servico.metricas.resumo(0)["funil"]}
    assert resumo["Modelo carregado"] == resumo["Algarismos prontos"] == 1
    assert TROCAS[origem](cliente, s).status_code == 200                                    # outra vez na mesma sessão: conta mais um modelo, mas o passo do funil só uma vez
    assert [x[0] for x in _eventos(cliente)].count("funil") == 2


@pytest.mark.parametrize("troca", TROCAS)
def test_com_o_motor_ocupado_a_sessao_fica_como_estava(cliente, motor, troca):
    s = _pronta(cliente)
    assert cliente.post(f"/api/sessoes/{s}/previa", json=_campos()).status_code == 200
    antes, disco = _estado(cliente, s), _no_disco(cliente, s)
    assert motor.reservar("outra-pessoa")
    try:
        assert TROCAS[troca](cliente, s).status_code == 503
        assert _estado(cliente, s) == antes and _no_disco(cliente, s) == disco
    finally:
        motor.geracao = None
    assert _gerar(cliente, s)["estado"] == "ok"
    resumo = cliente.post(f"/api/sessoes/{s}/calcular", json=_campos(), headers=PT).json()["resumo"]["texto"]
    from pypdf import PdfReader
    paginas = len(PdfReader(cliente.servico.sessoes._todas[s].gerar.entrega.ficheiros[0]).pages)
    assert f"{paginas} " in resumo and paginas == -(-20 // antes["info"]["n_campos"])      # o modelo antigo, com as contas dele
    assert TROCAS[troca](cliente, s).json()["pronto"] is True                              # com o motor livre, troca-se
    assert not [p for p in (cliente.dados / s).iterdir() if p.is_dir() and p.name.startswith("troca-")]


def test_o_primeiro_template_com_o_motor_ocupado_nao_deixa_nada(cliente, motor):
    s = cliente.post("/api/sessoes").json()["sessao"]
    antes = _estado(cliente, s)
    assert motor.reservar("outra-pessoa")
    try:
        assert _enviar(cliente, s, "template", PDF_MULTI).status_code == 503
    finally:
        motor.geracao = None
    assert _estado(cliente, s) == antes and _no_disco(cliente, s) == {}


@pytest.mark.parametrize("o_que, corpo", [("template", b"%PDF-1.4 outro"), ("template", b"nao e um PDF"), ("algarismos", b"\x89PNG\r\n\x1a\n"),
                                          ("algarismos", b"isto nao e nada")])
def test_um_envio_lento_que_acaba_a_meio_da_geracao_nao_mexe_em_nada(cliente, monkeypatch, o_que, corpo):
    """Dois separadores: o envio comeca antes da geracao e o corpo so acaba de chegar quando ela ja vai a meio."""
    from web import rotas
    s = _pronta(cliente)
    sessao = cliente.servico.sessoes._todas[s]
    disco = _no_disco(cliente, s)

    async def corpo_lento(*_):
        sessao.gerar = rotas.Geracao(estado="a_gerar")
        return corpo

    monkeypatch.setattr(rotas, "ler_corpo", corpo_lento)
    assert cliente.put(f"/api/sessoes/{s}/{o_que}", content=b"x").status_code == 503
    assert sessao.gerar.estado == "a_gerar" and _no_disco(cliente, s) == disco and sessao.alg_erro is None
    sessao.gerar = rotas.Geracao()


@pytest.mark.parametrize("durante, estado", [("gerar", 503), ("apagar", 404)])
def test_o_que_acontece_durante_a_analise_ganha_a_troca(cliente, motor, monkeypatch, durante, estado):
    from web import rotas
    s = _pronta(cliente)
    sessao, analise = cliente.servico.sessoes._todas[s], cliente.servico.sessoes._todas[s].analise
    a_serio = motor.curto

    async def curto(*args):
        r = await a_serio(*args)
        if durante == "gerar":
            sessao.gerar = rotas.Geracao(estado="a_gerar")
        else:
            cliente.servico.sessoes.apagar(s)
        return r

    monkeypatch.setattr(motor, "curto", curto)
    assert _enviar(cliente, s, "template", PDF_UMA, "NOVO.pdf").status_code == estado
    assert sessao.analise is analise and sessao.tpl_nome == PDF_MULTI
    if durante == "gerar":
        assert sessao.gerar.estado == "a_gerar" and (cliente.dados / s / "template.pdf").read_bytes() == (FX / PDF_MULTI).read_bytes()
        sessao.gerar = rotas.Geracao()
    else:
        assert not (cliente.dados / s).exists()


def test_dois_envios_ao_mesmo_tempo_acabam_com_a_analise_dos_dois(cliente):
    from concurrent.futures import ThreadPoolExecutor
    s = cliente.post("/api/sessoes").json()["sessao"]
    with ThreadPoolExecutor(2) as fios:
        envios = [fios.submit(_enviar, cliente, s, *x) for x in (("template", PDF_MULTI), ("algarismos", "digitos_exemplo.png"))]
        assert [e.result().status_code for e in envios] == [200, 200]
    assert cliente.get(f"/api/sessoes/{s}").json()["pronto"] is True


def test_algarismos_recusados_nao_mudam_o_nome_dos_que_ficaram(cliente):
    s = _pronta(cliente)
    d = cliente.put(f"/api/sessoes/{s}/algarismos", content=b"nada", headers={"X-Nome": "mau.txt"}).json()
    assert d["algarismos"]["nome"] == "mau.txt" and d["algarismos"]["estado"] == "erro"
    assert cliente.servico.sessoes._todas[s].alg_nome == "digitos_exemplo.png"


def test_a_analise_feita_a_parte_serve_a_previa_seguinte(tmp_path):
    """Trocar os ficheiros nao obriga a ler o template outra vez (no Render custa segundos): a cache do worker vale antes e depois da troca."""
    from core.armazenamento import ArmazenamentoLocal
    a = ArmazenamentoLocal(tmp_path)
    s = a.nova_sessao()
    novos = {"template.pdf": (FX / PDF_MULTI).read_bytes(), "algarismos.png": (FX / "digitos_exemplo.png").read_bytes()}
    with a.troca(s, novos) as t:
        antes = trabalhos._preparado(str(t.pasta), "t.pdf", "d.png")
        t.aplicar()
    assert trabalhos._preparado(str(a.pasta(s)), "t.pdf", "d.png") is antes
    trabalhos._CACHE.update(chave=None, prep=None)


# ------------------------------------------------------------------ devolver a quem os carregou os ficheiros da sua sessao (#328)
def _ficheiro(c, s, qual):
    return c.get(f"/api/sessoes/{s}/ficheiro/{qual}")


def test_a_sessao_devolve_os_seus_ficheiros_iguais_e_com_o_nome(cliente):
    s = cliente.post("/api/sessoes").json()["sessao"]
    for qual in ("template", "algarismos"):
        r = _ficheiro(cliente, s, qual)
        assert r.status_code == 204 and r.content == b""
    _enviar(cliente, s, "template", PDF_MULTI, "Rifa São João.pdf")
    _enviar(cliente, s, "algarismos", "digitos_exemplo.png", "os meus.png")
    for qual, ficheiro, tipo, nome in (("template", PDF_MULTI, "application/pdf", "Rifa%20S%C3%A3o%20Jo%C3%A3o.pdf"),
                                       ("algarismos", "digitos_exemplo.png", "image/png", "os%20meus.png")):
        r = _ficheiro(cliente, s, qual)
        assert r.status_code == 200 and r.content == (FX / ficheiro).read_bytes()
        assert r.headers["content-type"] == tipo and r.headers["cache-control"] == "no-store" and r.headers["x-content-type-options"] == "nosniff"
        assert r.headers["content-disposition"].startswith("attachment;") and r.headers["content-disposition"].endswith(f"filename*=UTF-8''{nome}")


def test_os_ficheiros_da_galeria_tambem_se_devolvem_e_repoem_a_mesma_sessao(cliente):
    a, b = (cliente.post("/api/sessoes").json()["sessao"] for _ in range(2))
    assert cliente.post(f"/api/sessoes/{a}/galeria", json={"desenho": "natal"}).json()["pronto"]
    for qual in ("template", "algarismos"):
        assert cliente.put(f"/api/sessoes/{b}/{qual}", content=_ficheiro(cliente, a, qual).content).status_code == 200
    da, db = (cliente.get(f"/api/sessoes/{s}").json() for s in (a, b))
    assert db["pronto"] and da["info"] == db["info"]


def test_ficheiros_so_com_o_id_da_sessao_e_so_os_dois(cliente):
    s = _pronta(cliente)
    assert _ficheiro(cliente, "z" * 24, "template").status_code == 404
    for qual in ("progresso.json", "logotipo", "..%2Ftemplate", "template.pdf"):
        assert _ficheiro(cliente, s, qual).status_code in (404, 422)
    cliente.delete(f"/api/sessoes/{s}")
    assert _ficheiro(cliente, s, "template").status_code == 404


def test_um_ficheiro_que_nao_se_leu_nao_se_devolve(cliente):
    s = cliente.post("/api/sessoes").json()["sessao"]
    _enviar(cliente, s, "template", "digitos_exemplo.pdf")                     # um PDF sem numeros de exemplo
    assert _ficheiro(cliente, s, "template").status_code == 204
    s = _pronta(cliente)
    cliente.put(f"/api/sessoes/{s}/algarismos", content=b"nada")                # recusados: valem os que la estavam
    assert _ficheiro(cliente, s, "algarismos").content == (FX / "digitos_exemplo.png").read_bytes()


# ------------------------------------------------------------------ o titulo da previa (#444)
@pytest.mark.parametrize("campos, titulo", [
    (dict(fim="500", saltar="1-100"), "números 0101 a 0105"), (dict(fim="500", prefixos="A-, B-"), "números A-0001 a A-0005"),
])
def test_o_titulo_da_previa_diz_os_numeros_que_a_folha_mostra(cliente, campos, titulo):
    r = cliente.post(f"/api/sessoes/{_pronta(cliente)}/previa", json=_campos(**campos), headers=PT)
    assert r.status_code == 200 and r.json()["previa"]["titulo"].endswith(titulo), r.text


def test_saltar_todos_os_numeros_e_um_aviso_e_nao_uma_folha_vazia(cliente):
    r = cliente.post(f"/api/sessoes/{_pronta(cliente)}/previa", json=_campos(saltar="1-20"), headers=PT)
    assert (r.status_code, r.json()["tipo"]) == (422, "aviso"), r.text
