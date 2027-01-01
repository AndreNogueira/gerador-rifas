"""O cartaz da festa na webapp (B10, `web/rotas_cartaz.py`): a pré-visualização PNG, o PDF, o PNG para partilhar, os avisos traduzidos e a
privacidade das métricas (só o tema, o formato e se há QR/logótipo/imagem de fundo própria — nunca o título, a data, o local nem a ligação)."""
import io
import json

import pytest

pytest.importorskip("fastapi", reason="a webapp precisa do grupo `web` (uv sync)")
from fastapi.testclient import TestClient
from pypdf import PdfReader
from web.app import criar_app
from web.trabalhos import Motor

PNG = b"\x89PNG\r\n\x1a\n"
CARTAZ = {"titulo": "Festa de Verão", "subtitulo": "Associação Imaginária", "data_hora": "Sábado, 12 de julho", "local": "Largo da Igreja",
          "programa": [{"hora": "20h", "atividade": "Jantar"}], "linhas": ["Entrada livre"], "desenho": "quermesse", "formato": "A4"}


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


def test_o_catalogo_tem_os_25_desenhos_os_formatos_e_os_limites(c):
    r = c.get("/api/cartaz/catalogo")
    assert r.status_code == 200
    d = r.json()
    assert len(d["desenhos"]) == 25 and set(d["formatos"]) == {"A4", "A3", "A2"} and d["limites"]["titulo"] == 60


def test_previa_png_do_cartaz(c):
    r = c.post("/api/cartaz/previa.png", json=CARTAZ)
    assert r.status_code == 200 and r.content[:8] == PNG and r.headers["content-type"] == "image/png"
    assert r.headers["x-content-type-options"] == "nosniff" and r.headers["cache-control"] == "no-store"


def test_o_pdf_descarrega_se_numa_pagina_com_o_texto(c):
    r = c.post("/api/cartaz/pdf", json={**CARTAZ, "link": "https://exemplo.pt", "link_legenda": "Ver mais"})
    assert r.status_code == 200 and r.content.startswith(b"%PDF-") and r.headers["content-type"] == "application/pdf"
    assert "attachment" in r.headers["content-disposition"] and r.headers["cache-control"] == "no-store"
    texto = "\n".join(p.extract_text() for p in PdfReader(io.BytesIO(r.content)).pages)
    assert "Festa de Verão" in texto and "Jantar" in texto and "Ver mais" in texto
    assert len(PdfReader(io.BytesIO(r.content)).pages) == 1


def test_o_png_para_partilhar_descarrega_se(c):
    r = c.post("/api/cartaz/png", json=CARTAZ)
    assert r.status_code == 200 and r.content[:8] == PNG and r.headers["content-type"] == "image/png"
    assert "attachment" in r.headers["content-disposition"]


@pytest.mark.parametrize("mudanca, trecho", [
    ({"titulo": ""}, "Enter the poster title."),
    ({"link": "http://exemplo.pt"}, "https://"),
    ({"link": "https://[a.b"}, "https://"),
    ({"programa": [{"hora": "20h", "atividade": "   "}]}, ""),
    ({"titulo": "नमस्ते"}, ""),
])
def test_um_cartaz_que_nao_serve_e_um_aviso_traduzido(c, mudanca, trecho):
    for url in ("/api/cartaz/previa.png", "/api/cartaz/pdf"):
        r = c.post(url, json={**CARTAZ, **mudanca}, headers={"X-Lingua": "en"})
        assert r.status_code == 422, (url, r.text)
        assert trecho in r.json().get("detail", "")


def test_uma_linha_do_programa_ou_livre_ainda_vazia_nao_da_erro(c):
    for url in ("/api/cartaz/previa.png", "/api/cartaz/pdf"):
        assert c.post(url, json={"titulo": "Festa", "programa": [{"hora": "", "atividade": ""}], "linhas": [""]}).status_code == 200


def test_campos_acima_dos_limites_do_pedido_sao_recusados(c):
    assert c.post("/api/cartaz/pdf", json={**CARTAZ, "titulo": "x" * 200}).status_code == 422
    assert c.post("/api/cartaz/pdf", json={**CARTAZ, "linhas": ["x"] * 20}).status_code == 422
    assert c.post("/api/cartaz/pdf", json={**CARTAZ, "programa": [{"hora": "x", "atividade": "y"}] * 20}).status_code == 422
    assert c.post("/api/cartaz/pdf", json={**CARTAZ, "cores": ["", ""]}).status_code == 422
    assert c.post("/api/cartaz/pdf", json={**CARTAZ, "link": "https://" + "x" * 400}).status_code == 422


def test_as_metricas_so_levam_o_tema_o_formato_e_se_ha_qr_ou_logotipo(c):
    segredos = {**CARTAZ, "titulo": "Segredo", "subtitulo": "Associação Secreta", "local": "Cave Oculta",
                "link": "https://exemplo.pt/segredo-oculto", "link_legenda": "Ligação secreta"}
    assert c.post("/api/cartaz/pdf", json={**segredos, "formato": "A3"}).status_code == 200
    serv = c.app.state.servico
    serv.metricas.descarregar(tudo=True)
    assert serv.metricas._consultar("SELECT tipo, a, b, c FROM eventos WHERE tipo='cartaz'") == [("cartaz", "quermesse", "A3", "qr")]
    tudo = json.dumps(serv.metricas._consultar("SELECT * FROM eventos"), ensure_ascii=False).lower()
    for segredo in ("segredo", "secreta", "oculta", "exemplo.pt"):
        assert segredo not in tudo


def test_as_metricas_distinguem_qr_e_logotipo(c):
    sem_nada = {**CARTAZ}
    com_logo = {**CARTAZ, "logotipo": "data:image/png;base64," + _imagem_base64()}
    assert c.post("/api/cartaz/png", json=sem_nada).status_code == 200
    assert c.post("/api/cartaz/png", json=com_logo).status_code == 200
    serv = c.app.state.servico
    serv.metricas.descarregar(tudo=True)
    valores = {linha[3] for linha in serv.metricas._consultar("SELECT tipo, a, b, c FROM eventos WHERE tipo='cartaz'")}
    assert "nada" in valores and "logo" in valores


def test_imagem_de_fundo_propria_desenha_se_e_entra_nas_metricas_sem_se_guardar(c):
    r = c.post("/api/cartaz/pdf", json={**CARTAZ, "fundo": "data:image/png;base64," + _imagem_base64(600, 800), "link": "https://exemplo.pt"})
    assert r.status_code == 200 and r.content.startswith(b"%PDF-")
    serv = c.app.state.servico
    serv.metricas.descarregar(tudo=True)
    assert serv.metricas._consultar("SELECT tipo, a, b, c FROM eventos WHERE tipo='cartaz'") == [("cartaz", "quermesse", "A4", "qr_fundo")]


def test_imagem_de_fundo_invalida_ou_grande_demais_e_aviso_traduzido(c):
    r = c.post("/api/cartaz/pdf", json={**CARTAZ, "fundo": "data:image/png;base64,isto-nao-e-uma-imagem"}, headers={"X-Lingua": "en"})
    assert r.status_code == 422 and "background image" in r.json()["detail"]
    r = c.post("/api/cartaz/pdf", json={**CARTAZ, "fundo": "data:image/png;base64," + "A" * 12_000_000})
    assert r.status_code == 422


def _imagem_base64(largura: int = 300, altura: int = 120) -> str:
    import base64
    import io as _io
    from PIL import Image
    b = _io.BytesIO()
    Image.new("RGB", (largura, altura), (20, 60, 160)).save(b, "PNG")
    return base64.b64encode(b.getvalue()).decode()


# ------------------------------------------------------------------ imagens para o telemóvel e agenda (#517)
@pytest.mark.parametrize("forma, medidas", [("quadrada", (1080, 1080)), ("vertical", (1080, 1920))])
def test_imagem_para_o_telemovel_descarrega_se(c, forma, medidas):
    from PIL import Image
    r = c.post(f"/api/cartaz/png?forma={forma}", json=CARTAZ)
    assert r.status_code == 200 and Image.open(io.BytesIO(r.content)).size == medidas
    assert f"cartaz-{forma}.png" in r.headers["content-disposition"] and r.headers["cache-control"] == "no-store"
    assert c.post("/api/cartaz/png?forma=redonda", json=CARTAZ).status_code == 422


def test_o_ics_descarrega_se_com_a_hora_em_utc(c):
    r = c.post("/api/cartaz/agenda.ics", json={**CARTAZ, "data": "2027-07-10", "hora_inicio": "19:00", "desvio_inicio": 60, "desvio_fim": 60,
                                               "logotipo": "isto não se descodifica"})
    assert r.status_code == 200 and r.headers["content-type"] == "text/calendar; charset=utf-8"
    assert "cartaz.ics" in r.headers["content-disposition"] and r.headers["cache-control"] == "no-store" and r.headers["x-content-type-options"] == "nosniff"
    assert "DTSTART:20270710T180000Z" in r.text and "SUMMARY:Festa de Verão" in r.text


def test_sem_dia_o_ics_diz_o_que_falta_na_lingua(c):
    r = c.post("/api/cartaz/agenda.ics", json=CARTAZ, headers={"X-Lingua": "en"})
    assert r.status_code == 422 and "Party day" in r.json()["detail"]
    assert c.post("/api/cartaz/agenda.ics", json={**CARTAZ, "data": "2027-07-10", "desvio_inicio": 9999}).status_code == 422


def test_as_metricas_da_agenda_e_das_imagens_so_levam_agregados(c):
    segredos = {**CARTAZ, "titulo": "Segredo", "local": "Cave Oculta", "data": "2031-07-10", "hora_inicio": "19:37"}
    assert c.post("/api/cartaz/agenda.ics", json=segredos).status_code == 200
    assert c.post("/api/cartaz/png?forma=vertical", json=segredos).status_code == 200
    serv = c.app.state.servico
    serv.metricas.descarregar(tudo=True)
    linhas = serv.metricas._consultar("SELECT tipo, a, b, c FROM eventos WHERE tipo='cartaz'")
    assert sorted(linhas) == [("cartaz", "quermesse", "ics", "hora"), ("cartaz", "quermesse", "vertical", "nada")]
    tudo = json.dumps(serv.metricas._consultar("SELECT * FROM eventos"), ensure_ascii=False).lower()
    for segredo in ("segredo", "oculta", "2031", "19:37"):
        assert segredo not in tudo
