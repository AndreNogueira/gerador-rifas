"""#506: o código de barras na API: só se oferece onde há sítio, vai na geração e o resumo diz quando não cabe."""
import io

import pytest
from fastapi.testclient import TestClient
from pypdf import PdfReader
from test_barras import ler
from web.app import criar_app
from web.trabalhos import Motor

CAMPOS = {"nome": "Rifa", "inicio": "1", "fim": "10", "digitos": "4", "modo": "unico", "papel": "A4", "margem": "5", "barras": "1"}


@pytest.fixture(scope="module")
def cliente(tmp_path_factory):
    pasta = tmp_path_factory.mktemp("barras")
    motor = Motor(tempo_maximo_s=60)
    with TestClient(criar_app(frontend=pasta / "sem_frontend", armazenamento=pasta / "dados", motor=motor), headers={"X-Lingua": "pt"}) as c:
        yield c
    motor.parar()


def test_etiquetas_oferecem_so_onde_cabe_e_a_previa_leva_o_codigo(cliente):
    cabe = cliente.post("/api/etiquetas/previa.png", json={"formato": "65x35"})
    assert cabe.status_code == 200 and cabe.headers["x-barras"] == "1"
    nao = cliente.post("/api/etiquetas/previa.png", json={"formato": "livre", "largura_mm": 20, "altura_mm": 30, "estilo": "simples", "barras": True})
    assert nao.status_code == 200 and "x-barras" not in nao.headers

    s = cliente.post("/api/sessoes").json()["sessao"]
    r = cliente.post(f"/api/sessoes/{s}/etiquetas", json={"formato": "65x35", "barras": True})
    assert r.status_code == 200 and r.json()["info"]["tem_barras"]
    r = cliente.post(f"/api/sessoes/{s}/previa", json=CAMPOS)
    assert r.status_code == 200
    pdf = cliente.get(r.json()["previa"]["url"]).content
    assert len(PdfReader(io.BytesIO(pdf)).pages) == 1 and ler(pdf) == {f"{n:04d}" for n in range(1, 11)}


def test_o_resumo_e_o_gerar_dizem_quando_o_numero_ja_nao_cabe(cliente):
    s = cliente.post("/api/sessoes").json()["sessao"]
    assert cliente.post(f"/api/sessoes/{s}/etiquetas", json={"formato": "38x20", "barras": True}).status_code == 200
    longo = {**CAMPOS, "prefixos": "ABCDE-", "sufixo": "-ABCDE"}
    resumo = cliente.post(f"/api/sessoes/{s}/calcular", json=longo).json()["resumo"]
    assert resumo["campo"] == "barras" and "código de barras" in resumo["texto"]
    assert cliente.post(f"/api/sessoes/{s}/gerar", json=longo).status_code == 422
    assert cliente.post(f"/api/sessoes/{s}/previa", json={**longo, "barras": ""}).status_code == 200


def test_um_modelo_sem_sitio_ignora_a_caixa(cliente):
    s = cliente.post("/api/sessoes").json()["sessao"]
    r = cliente.post(f"/api/sessoes/{s}/etiquetas", json={"formato": "65x35"})
    assert r.status_code == 200 and not r.json()["info"]["tem_barras"]
    assert cliente.post(f"/api/sessoes/{s}/previa", json=CAMPOS).status_code == 200
