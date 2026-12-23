"""M4 na webapp: a pre-visualizacao PNG, «usar este template» na sessao e os erros dos textos."""
import time

import pytest

pytest.importorskip("fastapi", reason="a webapp precisa do grupo `web` (uv sync)")
from fastapi.testclient import TestClient
from web.app import criar_app
from web.trabalhos import Motor

PNG = b"\x89PNG\r\n\x1a\n"
TEXTOS = dict(titulo="Rifa de Natal", organizacao="Associação de Exemplo", premios=["1.º Prémio: Um cabaz"], data="Sorteio: 24/12/26")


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


@pytest.mark.parametrize("desenho", ["bosque", "quermesse", "natal", "gala"])
def test_previa_png_de_cada_desenho(c, desenho):
    r = c.get("/api/galeria/previa.png", params={"desenho": desenho, "t": "Rifa de Natal", "o": "Associação", "p": ["1.º Prémio", "2.º Prémio"], "d": "24/12/26"})
    assert r.status_code == 200 and r.content[:8] == PNG and r.headers["content-type"] == "image/png"
    assert r.headers["x-content-type-options"] == "nosniff"


def test_previa_aceita_de_3_a_10_premios_e_recusa_mais(c):
    dez = [f"{i}.º Prémio: Cabaz" for i in range(1, 11)]
    r = c.get("/api/galeria/previa.png", params={"desenho": "natal", "p": dez})
    assert r.status_code == 200 and r.content[:8] == PNG
    assert c.get("/api/galeria/previa.png", params={"desenho": "natal", "p": dez + ["11.º"]}).status_code == 422
    assert c.get("/api/galeria/previa.png", params={"desenho": "natal", "p": ["x" * 51]}).status_code == 422


def test_usar_com_10_premios_funciona_e_com_11_e_recusado(c):
    s = c.post("/api/sessoes").json()["sessao"]
    dez = [f"{i}.º Prémio: Cabaz" for i in range(1, 11)]
    r = c.post(f"/api/sessoes/{s}/galeria", json={"desenho": "bosque", "premios": dez})
    assert r.status_code == 200 and r.json()["pronto"] and r.json()["info"]["n_campos"] == 1
    assert c.post(f"/api/sessoes/{s}/galeria", json={"desenho": "bosque", "premios": dez + ["11.º"]}).status_code == 422


def test_previa_com_textos_invalidos_ou_desenho_desconhecido_e_um_aviso_traduzido(c):
    r = c.get("/api/galeria/previa.png", params={"desenho": "bosque", "t": "हिन्दी"}, headers={"X-Lingua": "en"})
    assert r.status_code == 422 and r.json()["tipo"] == "aviso" and "supported letters" in r.json()["detail"] and "ह" in r.json()["detail"]
    assert c.get("/api/galeria/previa.png", params={"desenho": "nao-existe"}).status_code == 422
    assert c.get("/api/galeria/previa.png", params={"desenho": "bosque", "t": "x" * 41}).status_code == 422       # acima do limite do campo


def test_usar_o_template_da_galeria_deixa_a_sessao_pronta_e_gera(c):
    h = {"X-Lingua": "pt"}
    s = c.post("/api/sessoes", headers=h).json()["sessao"]
    r = c.post(f"/api/sessoes/{s}/galeria", json={"desenho": "gala", **TEXTOS}, headers=h)
    assert r.status_code == 200
    d = r.json()
    assert d["template"]["estado"] == "ok" and d["algarismos"]["estado"] == "ok" and d["pronto"] and d["info"]["n_campos"] == 1
    assert d["info"]["tem_folha"] and d["template"]["nome"] == "galeria-gala.pdf"
    campos = dict(nome="Rifa", inicio="1", fim="10", digitos="4", modo="unico", max_ficheiro="300", papel="A4", margem="5", porfolha="")
    assert c.post(f"/api/sessoes/{s}/gerar", json=campos, headers=h).status_code == 202
    for _ in range(300):
        if c.get(f"/api/sessoes/{s}/trabalho").json()["estado"] in ("ok", "erros", "falhou", "cancelado"):
            break
        time.sleep(0.2)
    assert c.get(f"/api/sessoes/{s}/trabalho").json()["estado"] == "ok"


def test_usar_com_textos_que_a_letra_nao_tem_nao_mexe_na_sessao(c):
    h = {"X-Lingua": "en"}
    s = c.post("/api/sessoes", headers=h).json()["sessao"]
    r = c.post(f"/api/sessoes/{s}/galeria", json={"desenho": "natal", "titulo": "हिन्दी"}, headers=h)
    assert r.status_code == 422 and "supported letters" in r.json()["detail"]
    assert c.get(f"/api/sessoes/{s}").json()["template"]["estado"] == "vazio"
    assert c.post(f"/api/sessoes/{s}/galeria", json={"desenho": "natal", "premios": [str(i) for i in range(11)]}, headers=h).status_code == 422


def test_o_preco_vai_no_bilhete_e_um_numero_igual_ao_do_bilhete_e_recusado_com_a_razao(c):
    """Issue #350."""
    params, h = {"desenho": "bosque", "t": "Rifa"}, {"X-Lingua": "pt"}
    sem, com = c.get("/api/galeria/previa.png", params=params), c.get("/api/galeria/previa.png", params={**params, "v": "2 €"})
    assert sem.status_code == com.status_code == 200 and sem.content != com.content
    assert c.get("/api/galeria/previa.png", params={**params, "v": "x" * 21}).status_code == 422
    mau = c.get("/api/galeria/previa.png", params={**params, "v": "0001"}, headers=h)
    assert mau.status_code == 422 and mau.json()["tipo"] == "aviso" and "se confunde com o número do bilhete" in mau.json()["detail"]
    s = c.post("/api/sessoes", headers=h).json()["sessao"]
    assert c.post(f"/api/sessoes/{s}/galeria", json={"desenho": "gala", **TEXTOS, "preco": "0001"}, headers=h).status_code == 422
    r = c.post(f"/api/sessoes/{s}/galeria", json={"desenho": "gala", **TEXTOS, "preco": "0,01 €"}, headers=h)
    assert r.status_code == 200 and r.json()["pronto"] and r.json()["info"]["n_campos"] == 1


def test_a_autorizacao_vai_no_bilhete_e_0001_e_recusado_com_a_razao(c):
    """Issue #370."""
    params, h = {"desenho": "bosque", "t": "Rifa"}, {"X-Lingua": "pt"}
    sem, com = c.get("/api/galeria/previa.png", params=params), c.get("/api/galeria/previa.png", params={**params, "a": "12/2026"})
    assert sem.status_code == com.status_code == 200 and sem.content != com.content
    s = c.post("/api/sessoes", headers=h).json()["sessao"]
    mau = c.post(f"/api/sessoes/{s}/galeria", json={"desenho": "gala", **TEXTOS, "autorizacao": "Autorização 0001/2026"}, headers=h)
    assert mau.status_code == 422 and "«0001»" in mau.json()["detail"]
    r = c.post(f"/api/sessoes/{s}/galeria", json={"desenho": "gala", **TEXTOS, "autorizacao": "Autorização 1/2026"}, headers=h)
    assert r.status_code == 200 and r.json()["pronto"]


def test_o_tamanho_do_bilhete_muda_a_folha_e_os_premios_que_nao_cabem_sao_recusados(c):
    """Issue #368."""
    h = {"X-Lingua": "pt"}
    s = c.post("/api/sessoes", headers=h).json()["sessao"]
    campos = dict(nome="Rifa", inicio="1", fim="40", digitos="4", modo="unico", max_ficheiro="300", papel="A4", margem="5", porfolha="")
    for tamanho, folhas in (("grande", 8), ("medio", 5), ("pequeno", 4)):
        r = c.post(f"/api/sessoes/{s}/galeria", json={"desenho": "gala", **TEXTOS, "tamanho": tamanho}, headers=h)
        assert r.status_code == 200 and r.json()["pronto"]
        assert f"{folhas} folhas" in c.post(f"/api/sessoes/{s}/calcular", json=campos, headers=h).json()["resumo"]["texto"]
        assert c.get("/api/galeria/previa.png", params={"desenho": "gala", "tamanho": tamanho}).content[:8] == PNG
    muitos = {"desenho": "gala", "titulo": "Rifa", "premios": ["Cabaz de Natal com produtos regionais e vinhos"] * 10, "tamanho": "pequeno"}
    mau = c.post(f"/api/sessoes/{s}/galeria", json=muitos, headers=h)
    assert mau.status_code == 422 and mau.json()["tipo"] == "aviso" and "Escreva menos prémios" in mau.json()["detail"]
    assert c.get("/api/galeria/previa.png", params={"desenho": "gala", "tamanho": "gigante"}).status_code == 422


def test_o_metrico_da_galeria_so_leva_o_id_do_desenho(c, tmp_path):
    s = c.post("/api/sessoes").json()["sessao"]
    c.post(f"/api/sessoes/{s}/galeria", json={"desenho": "bosque", "titulo": "Segredo da associacao"})
    serv = c.app.state.servico
    serv.metricas.descarregar(tudo=True)
    linhas = serv.metricas._consultar("SELECT tipo, a, b, c FROM eventos WHERE tipo='galeria'")
    assert linhas == [("galeria", "bosque", "", "")]


def test_os_rotulos_do_bilhete_saem_na_lingua_do_pedido(c):
    """Issue #253: «Nº», «Nome:» e «Tel.:» saíam sempre em português."""
    params = {"desenho": "bosque", "t": "Raffle"}
    imagens = [c.get("/api/galeria/previa.png", params=params, headers={"X-Lingua": lg}) for lg in ("pt", "en", "ru")]
    assert all(r.status_code == 200 and "X-Lingua" in r.headers["vary"] for r in imagens)      # o mesmo endereço em línguas diferentes: a cache tem de as separar
    assert len({r.content for r in imagens}) == 3
