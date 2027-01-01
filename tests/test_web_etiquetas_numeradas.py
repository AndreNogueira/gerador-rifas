"""B8 na webapp: a pré-visualização PNG da etiqueta numerada (com quantas cabem por folha), «usar estas etiquetas» na sessão (e gerar a partir
dela, com a folha cheia), o template próprio do editor e a privacidade das métricas."""
import json
import time

import pytest

pytest.importorskip("fastapi", reason="a webapp precisa do grupo `web` (uv sync)")
from fastapi.testclient import TestClient
from web.app import criar_app
from web.trabalhos import Motor

PNG = b"\x89PNG\r\n\x1a\n"
ETIQUETA = dict(formato="48x25", estilo="faixa", titulo="Inventário", texto="Escola de Exemplo", cor="#1f6fb2")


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


def _esperar(c, s):
    for _ in range(300):
        estado = c.get(f"/api/sessoes/{s}/trabalho").json()["estado"]
        if estado in ("ok", "erros", "falhou", "cancelado"):
            return estado
        time.sleep(0.2)
    return estado


def test_previa_png_e_quantas_cabem_por_folha(c):
    r = c.post("/api/etiquetas/previa.png", json=ETIQUETA)
    assert r.status_code == 200 and r.content[:8] == PNG and r.headers["content-type"] == "image/png"
    assert r.headers["x-content-type-options"] == "nosniff" and r.headers["cache-control"] == "no-store"
    assert r.headers["x-por-folha"] == "44"
    assert c.post("/api/etiquetas/previa.png", json={"formato": "livre", "largura_mm": 100, "altura_mm": 140}).headers["x-por-folha"] == "4"   # deitadas


@pytest.mark.parametrize("campos, pedaco", [
    ({"formato": "livre", "largura_mm": 10, "altura_mm": 10}, "between 20 × 12 mm and 200 × 280 mm"),
    ({"titulo": "Mesa 012"}, "0123"),
    ({"estilo": "neon"}, "estilo"),
    ({"formato": "livre", "largura_mm": 20, "altura_mm": 12, "titulo": "Associação Recreativa Unida"}, "does not fit"),
])
def test_uma_etiqueta_que_nao_presta_e_um_aviso_traduzido(c, campos, pedaco):
    r = c.post("/api/etiquetas/previa.png", json={**ETIQUETA, **campos}, headers={"X-Lingua": "en"})
    assert r.status_code == 422 and r.json()["tipo"] == "aviso" and pedaco in r.json()["detail"]


def test_campos_acima_dos_limites_do_pedido_sao_recusados(c):
    assert c.post("/api/etiquetas/previa.png", json={**ETIQUETA, "titulo": "x" * 80}).status_code == 422
    assert c.post("/api/etiquetas/previa.png", json={**ETIQUETA, "cor": "#12345678"}).status_code == 422


def test_usar_as_etiquetas_deixa_a_sessao_pronta_e_gera_a_folha_cheia(c):
    h = {"X-Lingua": "pt"}
    s = c.post("/api/sessoes", headers=h).json()["sessao"]
    r = c.post(f"/api/sessoes/{s}/etiquetas", json=ETIQUETA, headers=h)
    assert r.status_code == 200
    d = r.json()
    assert d["template"]["estado"] == "ok" and d["algarismos"]["estado"] == "ok" and d["pronto"] and d["info"]["n_campos"] == 1
    assert d["info"]["tem_folha"] and d["template"]["nome"] == "etiquetas-48x25.pdf"
    campos = dict(nome="Etiquetas", inicio="1", fim="50", digitos="4", modo="unico", max_ficheiro="300", papel="A4", margem="5", porfolha="", prefixos="")
    folha = c.post(f"/api/sessoes/{s}/calcular", json=campos, headers=h).json()["folha"]
    assert folha["n"] == folha["maximo"] == 44                       # «por folha» vazio: o máximo que cabe, a mesma conta da pré-visualização
    assert c.post(f"/api/sessoes/{s}/gerar", json=campos, headers=h).status_code == 202
    assert _esperar(c, s) == "ok"


def test_o_template_proprio_vem_do_editor_com_os_limites_das_etiquetas(c):
    s = c.post("/api/sessoes").json()["sessao"]
    desenho = dict(largura=85, altura=42, fundo="#ffffff", elementos=[dict(tipo="numero", x=42, y=30, tamanho=16, alinhamento="c")])
    r = c.post(f"/api/sessoes/{s}/etiquetas", json={"desenho": desenho})
    assert r.status_code == 200 and r.json()["template"]["nome"] == "etiquetas-proprio.pdf" and r.json()["info"]["tem_folha"]
    sem_numero = {**desenho, "elementos": []}
    assert c.post("/api/etiquetas/previa.png", json={"desenho": sem_numero}).status_code == 422


def test_dados_invalidos_nao_mexem_na_sessao(c):
    h = {"X-Lingua": "en"}
    s = c.post("/api/sessoes", headers=h).json()["sessao"]
    r = c.post(f"/api/sessoes/{s}/etiquetas", json={**ETIQUETA, "formato": "livre", "largura_mm": 5, "altura_mm": 5}, headers=h)
    assert r.status_code == 422 and "200 × 280 mm" in r.json()["detail"]
    assert c.get(f"/api/sessoes/{s}").json()["template"]["estado"] == "vazio"
    assert c.post("/api/sessoes/nao-existe/etiquetas", json=ETIQUETA).status_code == 404


def test_as_metricas_so_levam_o_formato_e_quantas_cabem(c):
    s = c.post("/api/sessoes").json()["sessao"]
    c.post(f"/api/sessoes/{s}/etiquetas", json={**ETIQUETA, "titulo": "Segredo", "texto": "Associacao Secreta"})
    serv = c.app.state.servico
    serv.metricas.descarregar(tudo=True)
    linhas = serv.metricas._consultar("SELECT tipo, a, b, c, v1 FROM eventos WHERE tipo='etiquetas_numeradas'")
    assert linhas == [("etiquetas_numeradas", "48x25", "", "", 44.0)]
    tudo = json.dumps(serv.metricas._consultar("SELECT * FROM eventos"), ensure_ascii=False).lower()
    for segredo in ("segredo", "secreta"):
        assert segredo not in tudo


def test_os_formatos_do_frontend_sao_os_do_core():
    import re
    from pathlib import Path

    from core import etiquetas
    tsx = (Path(__file__).resolve().parent.parent / "src" / "web" / "frontend" / "src" / "EtiquetasNumeradas.tsx").read_text(encoding="utf-8")
    no_frontend = {i: (float(l), float(a)) for i, l, a in re.findall(r'\{ id: "([0-9a-z]+)", l: (\d+), a: (\d+) \}', tsx)}
    assert no_frontend == etiquetas.FORMATOS_NUMERADAS
    assert f'useState("{etiquetas.FORMATO_PADRAO}")' in tsx and f'useState("{etiquetas.COR_NUMERADA}")' in tsx
