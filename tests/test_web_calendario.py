"""O calendário de atividades na webapp (B7, `web/rotas_calendario.py`): a pré-visualização PNG, o PDF, os avisos traduzidos e a privacidade das métricas."""
import io
import json

import pytest

pytest.importorskip("fastapi", reason="a webapp precisa do grupo `web` (uv sync)")
from fastapi.testclient import TestClient
from pypdf import PdfReader
from web.app import criar_app
from web.rotas_calendario import classe_de_atividades
from web.trabalhos import Motor

PNG = b"\x89PNG\r\n\x1a\n"
CAL = {
    "dias": [{"semana": 0}, {"semana": 2}],
    "atividades": [
        {"nome": "Zumba", "inicio": "18:00", "fim": "19:00", "local": "Ginásio", "dias": [0, 1]},
        {"nome": "Ioga", "inicio": "08:30", "fim": "", "local": "", "dias": [1], "destaque": True},
    ],
    "titulo": "Horário do clube",
    "subtitulo": "Época 2027",
    "desenho": "quermesse",
}


@pytest.fixture(scope="module")
def motor():
    m = Motor(tempo_maximo_s=60)
    yield m
    m.parar()


@pytest.fixture
def c(tmp_path, motor):
    dist = tmp_path / "dist"
    dist.mkdir()
    (dist / "index.html").write_text('<html><head><!--seo:cabecalho--></head><body><div id="raiz"><!--seo:corpo--></div></body></html>', encoding="utf-8")
    with TestClient(criar_app(frontend=dist, armazenamento=tmp_path / "dados", motor=motor)) as cliente:
        yield cliente


def test_previa_png_do_calendario(c):
    for disposicao in ("lista", "grelha"):
        r = c.post("/api/calendario/previa.png", json={**CAL, "disposicao": disposicao})
        assert r.status_code == 200 and r.content[:8] == PNG and r.headers["content-type"] == "image/png"
        assert r.headers["x-content-type-options"] == "nosniff" and r.headers["cache-control"] == "no-store"


def test_o_pdf_descarrega_se_com_os_dias_na_lingua_do_pedido(c):
    r = c.post("/api/calendario/pdf", json=CAL, headers={"X-Lingua": "en"})
    assert r.status_code == 200 and r.content.startswith(b"%PDF-") and r.headers["content-type"] == "application/pdf"
    assert "attachment" in r.headers["content-disposition"] and r.headers["cache-control"] == "no-store"
    texto = "\n".join(p.extract_text() for p in PdfReader(io.BytesIO(r.content)).pages)
    assert "Monday" in texto and "Wednesday" in texto and "Zumba" in texto and "Horário do clube" in texto


@pytest.mark.parametrize("mudanca, trecho", [
    ({"atividades": [{"nome": "Zumba", "inicio": "25:00", "dias": [0]}]}, "25:00"),
    ({"dias": []}, "1 to 14"),
    ({"atividades": []}, "1 to 150"),
    ({"atividades": [{"nome": "Zumba", "inicio": "18:00", "dias": [7]}]}, "1 to 150"),
    ({"titulo": "नमस्ते"}, ""),
])
def test_um_calendario_que_nao_serve_e_um_aviso_traduzido(c, mudanca, trecho):
    for url in ("/api/calendario/previa.png", "/api/calendario/pdf"):
        r = c.post(url, json={**CAL, **mudanca}, headers={"X-Lingua": "en"})
        assert r.status_code == 422 and r.json()["tipo"] == "aviso", (url, r.text)
        assert trecho in r.json()["detail"]


def test_campos_acima_dos_limites_do_pedido_sao_recusados(c):
    assert c.post("/api/calendario/pdf", json={**CAL, "titulo": "x" * 200}).status_code == 422
    assert c.post("/api/calendario/pdf", json={**CAL, "dias": [{"semana": 0}] * 40}).status_code == 422
    assert c.post("/api/calendario/pdf", json={**CAL, "cores": ["", ""]}).status_code == 422


def test_as_metricas_so_levam_a_disposicao_o_formato_e_a_classe_de_atividades(c):
    segredos = {**CAL, "titulo": "Segredo", "subtitulo": "Associacao Secreta",
                "atividades": [{"nome": "Reuniao Escondida", "inicio": "21:45", "local": "Cave Oculta", "dias": [0]}]}
    assert c.post("/api/calendario/pdf", json={**segredos, "disposicao": "grelha", "formato": "A3"}).status_code == 200
    serv = c.app.state.servico
    serv.metricas.descarregar(tudo=True)
    assert serv.metricas._consultar("SELECT tipo, a, b, c FROM eventos WHERE tipo='calendario'") == [("calendario", "grelha", "A3", "1-5")]
    tudo = json.dumps(serv.metricas._consultar("SELECT * FROM eventos"), ensure_ascii=False).lower()
    for segredo in ("segredo", "secreta", "escondida", "oculta", "21:45"):
        assert segredo not in tudo


def test_as_classes_de_atividades():
    assert [classe_de_atividades(n) for n in (1, 5, 6, 20, 21, 60, 61, 150)] == ["1-5", "1-5", "6-20", "6-20", "21-60", "21-60", "61+", "61+"]


def test_periodo_em_vez_de_hora_exata_e_um_dia_que_nao_conta(c):
    pedido = {
        "dias": [{"semana": 0}, {"semana": 2, "conta": False}],
        "atividades": [{"nome": "Biblioteca municipal", "periodo": "manha", "dias": [0]}],
        "titulo": "Interrupção letiva",
    }
    r = c.post("/api/calendario/pdf", json=pedido, headers={"X-Lingua": "en"})
    assert r.status_code == 200 and r.content.startswith(b"%PDF-")
    texto = "\n".join(p.extract_text() for p in PdfReader(io.BytesIO(r.content)).pages)
    assert "Morning" in texto and "—" not in texto                                   # o 2.º dia não conta: sem traço


def test_periodo_com_hora_exata_ao_mesmo_tempo_e_um_aviso_traduzido(c):
    pedido = {**CAL, "atividades": [{"nome": "Zumba", "inicio": "18:00", "periodo": "tarde", "dias": [0]}]}
    r = c.post("/api/calendario/pdf", json=pedido, headers={"X-Lingua": "en"})
    assert r.status_code == 422 and r.json()["tipo"] == "aviso"
