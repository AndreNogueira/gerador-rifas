"""O gerador de preçários na webapp: o catálogo, a pré-visualização PNG, o PDF e a imagem descarregados, os erros traduzidos e a privacidade das métricas."""
import io
import json

import pytest

pytest.importorskip("fastapi", reason="a webapp precisa do grupo `web` (uv sync)")
from fastapi.testclient import TestClient
from pypdf import PdfReader
from web.app import criar_app
from web.trabalhos import Motor

PNG = b"\x89PNG\r\n\x1a\n"
PEDIDO = {"titulo": "Segredo da associação", "subtitulo": "Festa do bairro", "desenho": "santos", "colunas": 0,
          "linhas": [{"artigo": "sardinha", "preco": "1,5"}, {"artigo": "agua", "preco": "1"}, {"nome": "Bolo da vizinha", "categoria": "doces", "emoji": "1f370", "preco": "2.25"}]}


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


def test_o_catalogo_vem_na_lingua_do_pedido_com_desenhos_moedas_e_a_sugestao_do_mes(c):
    r = c.get("/api/precario/catalogo", params={"mes": 6}, headers={"X-Lingua": "pt-br"})
    d = r.json()
    assert r.status_code == 200 and "X-Lingua" in r.headers["vary"] and "max-age" in r.headers["cache-control"]
    ids = {a["id"] for cat in d["categorias"] for a in cat["artigos"]}
    assert "coxinha" in ids and "bifana" not in ids and d["sugerida"] == "festa_junina" and d["pais"] == "BR" and d["moeda"] == "BRL"
    assert len(d["desenhos"]) == 26 and d["desenhos"][-1] == {"id": "quadro", "nome": "Quadro negro", "cores": ["#6b4726", "#fcdb61", "#1a3029"]} and {"codigo": "BRL", "simbolo": "R$", "decimais": 2} in d["moedas"] and d["paises"]["PT"] == "EUR" and d["limites"]["linhas"] == 80
    assert d["formatos"] == ["A5", "A4", "A3", "A6x4"] and all(a["emoji"] for cat in d["categorias"] for a in cat["artigos"])
    pt = c.get("/api/precario/catalogo", headers={"X-Lingua": "pt"}).json()
    assert "bifana" in {a["id"] for cat in pt["categorias"] for a in cat["artigos"]} and pt["moeda"] == "EUR" and pt["sugerida"] == ""
    assert c.get("/api/precario/catalogo", params={"mes": 13}).status_code == 422


def test_previa_png_e_pdf_do_mesmo_pedido(c):
    r = c.post("/api/precario/previa.png", json=PEDIDO, headers={"X-Lingua": "pt"})
    assert r.status_code == 200 and r.content[:8] == PNG and r.headers["content-type"] == "image/png" and r.headers["cache-control"] == "no-store"
    r = c.post("/api/precario/pdf", json=PEDIDO, headers={"X-Lingua": "pt"})
    assert r.status_code == 200 and r.content.startswith(b"%PDF") and r.headers["content-type"] == "application/pdf" and "precario.pdf" in r.headers["content-disposition"]
    texto = PdfReader(io.BytesIO(r.content)).pages[0].extract_text()
    assert "Festa do bairro" in texto and "Sardinha assada" in texto and "1,50 €" in texto and "2,25 €" in texto and "Bolo da vizinha" in texto
    img = c.post("/api/precario/imagem.png", json=PEDIDO, params={"dpi": 100})
    assert img.status_code == 200 and img.content[:8] == PNG and "precario.png" in img.headers["content-disposition"]
    assert c.post("/api/precario/imagem.png", json=PEDIDO, params={"dpi": 400}).status_code == 422


def test_o_preco_le_se_na_lingua_do_pedido_e_a_moeda_vem_do_pedido(c):
    pedido = {"linhas": [{"artigo": "agua", "preco": "1.500"}], "titulo": "X", "moeda": {"codigo": "IDR"}}
    texto = PdfReader(io.BytesIO(c.post("/api/precario/pdf", json=pedido, headers={"X-Lingua": "id"}).content)).pages[0].extract_text()
    assert "Rp1.500" in texto
    ficha = {"linhas": [{"artigo": "agua", "preco": "3"}], "titulo": "X", "moeda": {"nome": "fichas", "decimais": 0}}
    assert "3 fichas" in PdfReader(io.BytesIO(c.post("/api/precario/pdf", json=ficha).content)).pages[0].extract_text()


@pytest.mark.parametrize("corpo", [
    {**PEDIDO, "titulo": "हिन्दी"}, {**PEDIDO, "desenho": "nao-existe"}, {**PEDIDO, "formato": "A0"}, {**PEDIDO, "linhas": []},
    {**PEDIDO, "linhas": [{"artigo": "agua", "preco": "abc"}]}, {**PEDIDO, "linhas": [{"artigo": "nao_existe"}]}, {**PEDIDO, "moeda": {"codigo": "XYZ"}},
])
def test_os_erros_sao_avisos_traduzidos_e_nada_se_desenha(c, corpo):
    for rota in ("previa.png", "pdf"):
        r = c.post(f"/api/precario/{rota}", json=corpo, headers={"X-Lingua": "en"})
        assert r.status_code == 422 and r.json()["tipo"] == "aviso" and "{" not in r.json()["detail"], (rota, r.text)
    assert "price list" in c.post("/api/precario/pdf", json={**PEDIDO, "titulo": "हिन्दी"}, headers={"X-Lingua": "en"}).json()["detail"]


@pytest.mark.parametrize("corpo", [{**PEDIDO, "colunas": 4}, {**PEDIDO, "titulo": "x" * 41}, {**PEDIDO, "linhas": [{"nome": "a"}] * 81}, {**PEDIDO, "linhas": [{"preco": "1" * 25}]},
                                   {**PEDIDO, "moeda": {"decimais": 3}}, {**PEDIDO, "rodape": "r" * 121}])
def test_os_limites_do_corpo_recusam_se_com_422(c, corpo):
    assert c.post("/api/precario/pdf", json=corpo).status_code == 422


def test_as_metricas_so_levam_o_desenho_o_formato_o_tamanho_e_a_moeda(c):
    c.post("/api/precario/pdf", json=PEDIDO)
    c.post("/api/precario/pdf", json={**PEDIDO, "moeda": {"nome": "SegredoFicha"}})
    c.post("/api/precario/previa.png", json=PEDIDO)                                  # só ver não conta
    serv = c.app.state.servico
    serv.metricas.descarregar(tudo=True)
    linhas = serv.metricas._consultar("SELECT tipo, a, b, c FROM eventos WHERE tipo IN ('precario', 'precario_moeda') ORDER BY tipo, a")
    assert set(linhas) == {("precario", "santos", "A4", "1-5"), ("precario_moeda", "inventada", "", ""), ("precario_moeda", "pais", "", "")}
    tudo = json.dumps(serv.metricas._consultar("SELECT * FROM eventos"), ensure_ascii=False)
    for segredo in ("Segredo da associação", "Festa do bairro", "Bolo da vizinha", "SegredoFicha", "sardinha", "1,5"):
        assert segredo not in tudo, segredo


def test_o_limite_de_pedidos_por_minuto_protege_o_descarregar(tmp_path, motor, monkeypatch):
    monkeypatch.setenv("RATE_PESADOS_POR_MIN", "2")
    dist = tmp_path / "dist"
    dist.mkdir()
    (dist / "index.html").write_text("<html></html>", encoding="utf-8")
    with TestClient(criar_app(frontend=dist, armazenamento=tmp_path / "dados2", motor=motor)) as cliente:
        codigos = [cliente.post("/api/precario/pdf", json=PEDIDO).status_code for _ in range(4)]
    assert codigos[:2] == [200, 200] and 429 in codigos[2:]


def test_os_cartoes_de_mesa_pelo_pdf_e_pela_previa(c):
    pedido = {"linhas": [{"artigo": "agua", "preco": "1,5"}, {"artigo": "cerveja"}], "titulo": "Festa", "formato": "A6x4"}
    r = c.post("/api/precario/pdf", json=pedido)
    assert r.status_code == 200 and r.content.startswith(b"%PDF")
    assert c.post("/api/precario/previa.png", json=pedido).status_code == 200
    muitos = {**pedido, "linhas": [{"nome": f"Artigo {i}"} for i in range(13)]}
    assert c.post("/api/precario/pdf", json=muitos, headers={"X-Lingua": "en"}).status_code == 422


def test_dois_tamanhos_pelo_pdf_e_pela_previa(c):
    pedido = {"linhas": [{"artigo": "agua", "preco": "1", "preco2": "1,8"}, {"nome": "Bolo", "preco2": "2,5"}], "tamanhos": True, "rotulos": ["Peq.", "Gde."], "titulo": "Festa"}
    r = c.post("/api/precario/pdf", json=pedido)
    assert r.status_code == 200 and r.content.startswith(b"%PDF")
    assert c.post("/api/precario/previa.png", json=pedido).status_code == 200
    assert c.post("/api/precario/pdf", json={**pedido, "rotulos": ["", "G"]}, headers={"X-Lingua": "en"}).status_code == 422
    assert c.post("/api/precario/pdf", json={**pedido, "rotulos": ["P"]}).status_code == 422
    assert c.post("/api/precario/pdf", json={**pedido, "rotulos": ["x" * 40, "G"]}).status_code == 422
    assert c.post("/api/precario/pdf", json={**pedido, "linhas": [{"artigo": "agua", "preco2": "abc"}]}).status_code == 422


def test_fotos_proprias_pelo_pdf_e_pela_previa_e_nada_fica_guardado(c):
    import base64
    import io
    from PIL import Image
    b = io.BytesIO()
    Image.new("RGB", (300, 200), (10, 120, 60)).save(b, "JPEG")
    foto = "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()
    pedido = {"linhas": [{"artigo": "agua", "preco": "1", "foto": foto}, {"nome": "Bolo", "foto": foto}], "titulo": "Festa"}
    assert c.post("/api/precario/pdf", json=pedido).status_code == 200
    assert c.post("/api/precario/previa.png", json=pedido).status_code == 200
    r = c.post("/api/precario/pdf", json={**pedido, "linhas": [{"artigo": "agua", "foto": "data:image/gif;base64,R0lGOD"}]}, headers={"X-Lingua": "en"})
    assert r.status_code == 422 and r.json()["tipo"] == "aviso"
    assert c.post("/api/precario/pdf", json={"linhas": [{"artigo": "agua", "foto": "x" * 200_001}]}).status_code == 422
    serv = c.app.state.servico
    serv.metricas.descarregar(tudo=True)
    assert "base64" not in str(serv.metricas._consultar("SELECT * FROM eventos"))


def test_as_imagens_alternativas_vem_no_catalogo_e_escolhem_se_no_pedido(c):
    artigos = {a["id"]: a for k in c.get("/api/precario/catalogo").json()["categorias"] for a in k["artigos"]}
    icones = artigos["agua"]["icones"]
    assert len(icones) >= 6 and icones[0] == artigos["agua"]["emoji"]
    assert c.post("/api/precario/pdf", json={"linhas": [{"artigo": "agua", "preco": "1", "emoji": icones[3]}]}).status_code == 200
    assert c.post("/api/precario/previa.png", json={"linhas": [{"artigo": "agua", "emoji": icones[1]}]}).status_code == 200
    r = c.post("/api/precario/pdf", json={"linhas": [{"artigo": "agua", "emoji": "1f370"}]}, headers={"X-Lingua": "en"})
    assert r.status_code == 422 and r.json()["tipo"] == "aviso"


def test_uma_imagem_de_outra_biblioteca_tambem_funciona_pelo_pdf_e_pela_previa(c):
    """Um ícone 'fluent:<código>' (automático, de outra biblioteca além do Noto) é só mais uma alternativa: PDF e pré-visualização têm de o aceitar na mesma."""
    artigos = {a["id"]: a for k in c.get("/api/precario/catalogo").json()["categorias"] for a in k["artigos"]}
    icones = artigos["agua"]["icones"]
    fluent = next((i for i in icones if i.startswith("fluent:")), None)
    assert fluent, "nenhuma alternativa Fluent em 'agua': corre scripts/gerar_icones_precario.py"
    assert c.post("/api/precario/pdf", json={"linhas": [{"artigo": "agua", "preco": "1", "emoji": fluent}]}).status_code == 200
    assert c.post("/api/precario/previa.png", json={"linhas": [{"artigo": "agua", "emoji": fluent}]}).status_code == 200


def test_cores_e_logotipo_pelo_pdf_e_pela_previa_e_o_catalogo_traz_as_cores_dos_desenhos(c):
    import base64
    from PIL import Image
    b = io.BytesIO()
    Image.new("RGB", (200, 80), (10, 60, 160)).save(b, "PNG")
    logo = "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()
    desenhos = c.get("/api/precario/catalogo").json()["desenhos"]
    assert all(len(d["cores"]) == 3 and all(x.startswith("#") and len(x) == 7 for x in d["cores"]) for d in desenhos)
    pedido = {"linhas": [{"artigo": "agua", "preco": "1"}], "cores": ["#112233", "", "#ffffee"], "logotipo": logo, "logo_lugar": "direita", "titulo": "Festa"}
    assert c.post("/api/precario/pdf", json=pedido).status_code == 200
    assert c.post("/api/precario/previa.png", json=pedido).status_code == 200
    r = c.post("/api/precario/pdf", json={**pedido, "cores": ["azul", "", ""]}, headers={"X-Lingua": "en"})
    assert r.status_code == 422 and r.json()["tipo"] == "aviso"
    assert c.post("/api/precario/pdf", json={**pedido, "logotipo": "data:image/gif;base64,R0lGOD"}).status_code == 422
    assert c.post("/api/precario/pdf", json={**pedido, "cores": ["", ""]}).status_code == 422
    serv = c.app.state.servico
    serv.metricas.descarregar(tudo=True)
    assert "base64" not in str(serv.metricas._consultar("SELECT * FROM eventos")) and "112233" not in str(serv.metricas._consultar("SELECT * FROM eventos"))


def test_combos_pelo_pdf_e_pela_previa_e_o_catalogo_tem_os_menus(c):
    categorias = c.get("/api/precario/catalogo").json()["categorias"]
    assert categorias[0]["id"] == "menus" and categorias[0]["artigos"] == []
    pedido = {"linhas": [{"combo": ["agua", "bolo"], "preco": "2,5"}, {"combo": ["cafe", "bolo"], "nome": "Café com bolo"}], "titulo": "Festa"}
    assert c.post("/api/precario/pdf", json=pedido).status_code == 200
    assert c.post("/api/precario/previa.png", json=pedido).status_code == 200
    r = c.post("/api/precario/pdf", json={"linhas": [{"combo": ["agua"]}]}, headers={"X-Lingua": "en"})
    assert r.status_code == 422 and r.json()["tipo"] == "aviso" and "combo" in r.json()["detail"].lower()
    assert c.post("/api/precario/pdf", json={"linhas": [{"combo": ["agua", "bolo", "cafe", "sumo", "cha"]}]}).status_code == 422


def test_etiquetas_de_levantamento_pelo_pdf_e_pela_previa_e_as_metricas_so_levam_a_classe(c):
    pedido = {"precario": {"linhas": [{"artigo": "agua", "preco": "1"}, {"combo": ["bifana", "cerveja"], "nome": "Menu da festa"}], "titulo": "Festa secreta"},
              "zonas": {"bebidas": "Bar", "alcool": "Bar", "comida": "Cozinha secreta"}, "copias": 6}
    r = c.post("/api/precario/etiquetas.pdf", json=pedido)
    assert r.status_code == 200 and r.headers["content-type"] == "application/pdf" and r.content.startswith(b"%PDF")
    assert len(PdfReader(io.BytesIO(r.content)).pages) == 1                      # 18 senhas
    assert c.post("/api/precario/etiquetas-previa.png", json=pedido).status_code == 200
    for mau, codigo in (({**pedido, "copias": 0}, 422), ({**pedido, "copias": 100}, 422), ({**pedido, "zonas": {"x": "Bar"}}, 422), ({**pedido, "zonas": {"bebidas": "Y" * 61}}, 422),
                        ({**pedido, "precario": {"linhas": [{"artigo": "agua"}] * 5, "titulo": "x"}, "copias": 99}, 200)):
        assert c.post("/api/precario/etiquetas.pdf", json=mau).status_code == codigo
    r = c.post("/api/precario/etiquetas.pdf", json={**pedido, "zonas": {"bebidas": "नमस्ते"}}, headers={"X-Lingua": "en"})
    assert r.status_code == 422 and r.json()["tipo"] == "aviso"
    muitos = {"precario": {"linhas": [{"nome": f"A{i}", "categoria": "extras"} for i in range(30)]}, "copias": 99}
    r = c.post("/api/precario/etiquetas.pdf", json=muitos, headers={"X-Lingua": "en"})
    assert r.status_code == 422 and "1200" in r.json()["detail"]
    serv = c.app.state.servico
    serv.metricas.descarregar(tudo=True)
    linhas = serv.metricas._consultar("SELECT tipo, a, b, c FROM eventos WHERE tipo='precario_etiquetas'")
    assert linhas and all(x[1] in ("1-24", "25-120", "121-600", "601+") and x[2] == "" for x in linhas)
    tudo = str(serv.metricas._consultar("SELECT * FROM eventos"))
    assert "secreta" not in tudo and "Bar" not in tudo


def test_os_desenhos_fazem_se_um_de_cada_vez_e_a_fila_tem_um_maximo(c, monkeypatch):
    import threading
    import time
    from concurrent.futures import ThreadPoolExecutor
    from web import rotas, rotas_precario
    trinco, vistos, largar = threading.Lock(), {"agora": 0, "maximo": 0}, threading.Event()

    def lento(d, lg):
        with trinco:
            vistos["agora"] += 1
            vistos["maximo"] = max(vistos["maximo"], vistos["agora"])
        largar.wait(20)
        with trinco:
            vistos["agora"] -= 1
        return b"%PDF-"
    monkeypatch.setattr(rotas_precario, "_criar_pdf", lento)
    serv = c.app.state.servico
    pedido = {"linhas": [{"artigo": "agua", "preco": "1"}]}
    with ThreadPoolExecutor(rotas.MAX_DESENHOS) as ex:
        futuros = [ex.submit(c.post, "/api/precario/pdf", json=pedido) for _ in range(rotas.MAX_DESENHOS)]
        try:
            limite = time.monotonic() + 20
            while serv._desenhos_pendentes < rotas.MAX_DESENHOS and time.monotonic() < limite:
                time.sleep(0.01)
            r = c.post("/api/precario/pdf", json=pedido)                       # a fila esta cheia
            assert r.status_code == 503 and r.json()["tipo"] == "aviso"
        finally:
            largar.set()
        assert [f.result().status_code for f in futuros] == [200] * rotas.MAX_DESENHOS
    assert vistos["maximo"] == 1 and serv._desenhos_pendentes == 0
    assert c.post("/api/precario/pdf", json=pedido).status_code == 200         # e volta a aceitar
