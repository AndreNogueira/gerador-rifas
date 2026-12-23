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
