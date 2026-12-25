"""Todas as rotas que pedem ao motor uma imagem ou uma leitura (#463): ocupado e 503, passar do tempo ou morrer e 500, uma regra do motor e 422.
O motor e falso: conta so o que cada rota responde, na lingua do pedido, e o que regista nas metricas."""
import asyncio
from concurrent.futures.process import BrokenProcessPool
from pathlib import Path

import pytest

pytest.importorskip("fastapi", reason="a webapp precisa do grupo `web` (uv sync)")
from fastapi.testclient import TestClient

from core import i18n
from web import trabalhos
from web.app import criar_app
from web.trabalhos import Motor, Ocupado

FX = Path(__file__).resolve().parent / "fixtures"
PRECARIO = {"linhas": [{"nome": "Bifana", "preco": "3"}]}

# (metodo, caminho, corpo, funcao do motor, o ultimo argumento com que se chama)
IMAGENS = [
    ("GET", "/api/galeria/previa.png?desenho=bosque", None, "galeria_png", 110),
    ("GET", "/api/galeria/previa.png?desenho=bosque&tamanho=pequeno", None, "galeria_png", 160),
    ("POST", "/api/calendario/previa.png", {}, "calendario_png", 110),
    ("POST", "/api/cartaz/previa.png", {}, "cartaz_png", 110),
    ("POST", "/api/cartaz/png", {}, "cartaz_png", 150),
    ("POST", "/api/cartela/previa.png", {}, "cartela_png", "de"),
    ("POST", "/api/editor/previa.png", {}, "editor_png", 110),
    ("POST", "/api/etiquetas/previa.png", {}, "etiqueta_numerada_png", "de"),
    ("POST", "/api/vales/previa.png", {}, "vale_png", 110),
    ("POST", "/api/precario/previa.png", PRECARIO, "precario_png", 110),
    ("POST", "/api/precario/imagem.png?dpi=99", PRECARIO, "precario_png", 99),
    ("POST", "/api/precario/etiquetas-previa.png", {"precario": PRECARIO}, "etiquetas_png", 110),
    ("GET", "/api/sessoes/{s}/modelo.png", None, "png", 150),
    ("GET", "/api/sessoes/{s}/previa.png", None, "png", 150),
]
PREVIA = ("POST", "/api/sessoes/{s}/previa", {"nome": "Rifa", "inicio": "1", "fim": "20", "digitos": "4", "modo": "unico", "papel": "A4", "margem": "5"}, "previa", "")
LER = ("PUT", "/api/sessoes/{s}/template", (FX / "template_exemplo_1_rifa.pdf").read_bytes(), "analisar", "digitos_exemplo.png")
TODAS = [*IMAGENS, PREVIA, LER]


def _nome(rota) -> str:
    return f"{rota[0]} {rota[1]}" if isinstance(rota, tuple) else ""


@pytest.fixture(scope="module")
def cliente(tmp_path_factory):
    """Uma sessao pronta, com a previa feita pelo motor a serio."""
    pasta = tmp_path_factory.mktemp("motor")
    motor = Motor(tempo_maximo_s=60)
    with TestClient(criar_app(frontend=pasta / "sem_frontend", armazenamento=pasta / "dados", motor=motor), headers={"X-Lingua": "de"}) as c:
        c.servico = c.app.state.servico
        c.s = c.post("/api/sessoes").json()["sessao"]
        for o_que, ficheiro in (("template", "template_exemplo.pdf"), ("algarismos", "digitos_exemplo.png")):
            c.put(f"/api/sessoes/{c.s}/{o_que}", content=(FX / ficheiro).read_bytes(), headers={"X-Nome": ficheiro})
        assert c.post(PREVIA[1].format(s=c.s), json=PREVIA[2]).status_code == 200
        c.pasta = c.servico.sessoes.pasta(c.servico.sessoes.obter(c.s))
        yield c
    motor.parar()


@pytest.fixture
def pedir(cliente, monkeypatch):
    """Faz o pedido com um motor que responde `resposta` (ou a levanta): (resposta HTTP, eventos das metricas, chamadas ao motor)."""
    def _pedir(rota, resposta):
        metodo, caminho, corpo, *_ = rota
        eventos, chamadas = [], []

        async def curto(fn, *args):
            chamadas.append((fn, args[-1]))
            if isinstance(resposta, BaseException):
                raise resposta
            return resposta

        for png in cliente.pasta.glob("*.png"):                 # as imagens da sessao ficam em cache: sem isto nem se chegava ao motor
            if not png.name.startswith("algarismos"):
                png.unlink()
        monkeypatch.setattr(cliente.servico.motor, "curto", curto)
        monkeypatch.setattr(cliente.servico.limitador, "permitir", lambda *a: True)
        monkeypatch.setattr(cliente.servico.metricas, "evento", lambda *a, **k: eventos.append(a))
        envio = {"content": corpo} if isinstance(corpo, bytes) else {"json": corpo} if corpo is not None else {}
        return cliente.request(metodo, caminho.format(s=cliente.s), **envio), eventos, chamadas
    return _pedir


@pytest.mark.parametrize("rota", TODAS, ids=_nome)
def test_motor_ocupado_e_503(pedir, rota):
    r, eventos, chamadas = pedir(rota, Ocupado())
    assert r.status_code == 503 and r.json() == {"detail": i18n.traduzir("web_ocupado", "de"), "tipo": "aviso"}
    assert eventos == [("erro_http", "503", "aviso")]
    assert chamadas == [(getattr(trabalhos, rota[3]), rota[4])]


@pytest.mark.parametrize("excecao, chave", [(asyncio.TimeoutError, "web_motor_tempo"), (BrokenProcessPool, "web_motor_interrompido")])
@pytest.mark.parametrize("rota", TODAS, ids=_nome)
def test_motor_que_passa_do_tempo_ou_morre_e_500(pedir, rota, excecao, chave):
    r, eventos, _ = pedir(rota, excecao("detalhe interno"))
    motivo = i18n.traduzir(chave, "de", n=trabalhos.TEMPO_CURTO_S // 60)
    assert r.status_code == 500 and r.json() == {"detail": i18n.traduzir("erro_inesperado", "de", erro=motivo), "tipo": "erro"}
    assert eventos == [("erro_http", "500", "erro")]


@pytest.mark.parametrize("resposta, estado, tipo, texto", [
    (("erro", "conf_numeros", {}), 422, "aviso", i18n.traduzir("conf_numeros", "de")),
    (("exc", "abc123", "ValueError", "motor.py:1:f"), 500, "erro", i18n.traduzir("erro_inesperado", "de", erro="abc123")),
])
@pytest.mark.parametrize("rota", [*IMAGENS, PREVIA], ids=_nome)
def test_erro_do_motor_responde_com_a_mensagem_dele(pedir, rota, resposta, estado, tipo, texto):
    r, eventos, _ = pedir(rota, resposta)
    assert r.status_code == estado and r.json() == {"detail": texto, "tipo": tipo}
    da_previa = [("previa", resposta[0])] if rota is PREVIA else []       # so a previa da rifa conta tambem o resultado
    assert eventos == [*da_previa, ("erro_http", str(estado), tipo)]


@pytest.mark.parametrize("rota", IMAGENS, ids=_nome)
def test_a_imagem_do_motor_sai_tal_como_veio(pedir, rota):
    r, _, _ = pedir(rota, ("ok", b"\x89PNG-falso", 7))
    assert r.status_code == 200 and r.content == b"\x89PNG-falso" and r.headers["content-type"] == "image/png"
    assert r.headers.get("x-por-folha") == ("7" if rota[3] == "etiqueta_numerada_png" else None)
