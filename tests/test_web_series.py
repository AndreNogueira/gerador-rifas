"""Series, prefixos e saltos ate ao fim: o pedido da webapp (calcular, pre-visualizar, gerar) e o ZIP que se descarrega."""
import io
import time
import urllib.parse
import zipfile
from pathlib import Path

import pytest

pytest.importorskip("fastapi", reason="a webapp precisa do grupo `web` (uv sync)")
from fastapi.testclient import TestClient
from web.app import criar_app
from web.trabalhos import Motor

FX = Path(__file__).resolve().parent / "fixtures"
CAMPOS = dict(nome="Rifa", inicio="1", fim="12", digitos="4", modo="varios", max_ficheiro="5", papel="A4", margem="5", porfolha="")


@pytest.fixture(scope="module")
def motor():
    m = Motor(tempo_maximo_s=60)
    yield m
    m.parar()


@pytest.fixture
def c(tmp_path, motor, monkeypatch):
    monkeypatch.setenv("MAX_NUMEROS", "100")
    dist = tmp_path / "dist"
    dist.mkdir()
    (dist / "index.html").write_text('<html><head><!--seo:cabecalho--></head><body><div id="raiz"><!--seo:corpo--></div></body></html>', encoding="utf-8")
    with TestClient(criar_app(frontend=dist, armazenamento=tmp_path / "dados", motor=motor)) as cliente:
        yield cliente


def _sessao_pronta(c) -> str:
    h = {"X-Lingua": "pt"}
    s = c.post("/api/sessoes", headers=h).json()["sessao"]
    cab = {"X-Nome": urllib.parse.quote("t.pdf"), "Content-Type": "application/octet-stream", "X-Lingua": "pt"}
    assert c.put(f"/api/sessoes/{s}/template", content=(FX / "template_exemplo.pdf").read_bytes(), headers=cab).status_code == 200
    assert c.put(f"/api/sessoes/{s}/algarismos", content=(FX / "digitos_exemplo.pdf").read_bytes(), headers=cab).json()["pronto"]
    return s


def test_o_resumo_conta_series_e_saltos(c):
    s = _sessao_pronta(c)
    r = c.post(f"/api/sessoes/{s}/calcular", json={**CAMPOS, "prefixos": "A-, B-", "saltar": "3"}, headers={"X-Lingua": "pt"}).json()
    assert r["resumo"]["texto"] == "22 números · 6 PDFs · 6 páginas no total"      # 11 por serie x 2; 3 ficheiros de 5, 5 e 1 por serie
    erro = c.post(f"/api/sessoes/{s}/calcular", json={**CAMPOS, "prefixos": "A1"}, headers={"X-Lingua": "pt"}).json()["resumo"]
    assert erro["aviso"] and "prefixo" in erro["texto"]
    en = c.post(f"/api/sessoes/{s}/calcular", json={**CAMPOS, "saltar": "x"}, headers={"X-Lingua": "en"}).json()["resumo"]
    assert en["aviso"] and "Skip" in en["texto"]                                     # traduzido para a lingua do pedido


def test_o_teto_de_numeros_conta_as_series(c):
    s = _sessao_pronta(c)
    campos = {**CAMPOS, "fim": "60", "prefixos": "A,B,C"}                           # 180 > 100
    texto = c.post(f"/api/sessoes/{s}/calcular", json=campos, headers={"X-Lingua": "pt"}).json()["resumo"]
    assert texto["aviso"] and "100" in texto["texto"]
    assert c.post(f"/api/sessoes/{s}/gerar", json=campos, headers={"X-Lingua": "pt"}).status_code == 422


def test_previa_e_gerar_com_series_dao_um_zip_com_um_pdf_por_serie(c):
    s = _sessao_pronta(c)
    h = {"X-Lingua": "pt"}
    campos = {**CAMPOS, "fim": "6", "max_ficheiro": "5", "prefixos": "A-, B-", "saltar": "3", "cor_serie": "1"}
    assert c.post(f"/api/sessoes/{s}/previa", json=campos, headers=h).status_code == 200
    assert c.post(f"/api/sessoes/{s}/gerar", json=campos, headers=h).status_code == 202
    for _ in range(300):
        if c.get(f"/api/sessoes/{s}/trabalho").json()["estado"] in ("ok", "erros", "falhou", "cancelado"):
            break
        time.sleep(0.2)
    assert c.get(f"/api/sessoes/{s}/trabalho").json()["estado"] == "ok"
    z = zipfile.ZipFile(io.BytesIO(c.get(f"/api/sessoes/{s}/descarregar").content))
    assert sorted(z.namelist()) == ["Rifa - A - 0001 - 0006.pdf", "Rifa - B - 0001 - 0006.pdf"]


def test_o_resumo_diz_que_campo_corrigir(c):
    """#272: o `campo` do resumo e o que o formulario marca com `aria-invalid`; sem nada a corrigir vem vazio."""
    s = _sessao_pronta(c)
    campo = lambda **kw: c.post(f"/api/sessoes/{s}/calcular", json={**CAMPOS, **kw}, headers={"X-Lingua": "pt"}).json()["resumo"]["campo"]  # noqa: E731
    assert campo() == ""
    assert campo(inicio="abc") == "inicio" and campo(fim="999999") == "fim" and campo(saltar="x") == "saltar"
    assert campo(max_ficheiro="7") == ""                      # «multiplo de 5» e um conselho, nao um campo mal escrito


def test_a_receita_aparece_com_o_preco_e_nao_estorva_o_resto(c):
    """#369: a conta usa os numeros verdadeiros do lote; um preco mal escrito e so do seu campo; sem preco (ou com um numero por corrigir) nao ha conta."""
    s = _sessao_pronta(c)
    calc = lambda lg="pt", **kw: c.post(f"/api/sessoes/{s}/calcular", json={**CAMPOS, **kw}, headers={"X-Lingua": lg}).json()  # noqa: E731
    assert calc()["receita"] == {"texto": "", "erro": "", "exemplo": "1,50 €"}
    assert calc(preco="2", prefixos="A-, B-", saltar="3")["receita"]["texto"] == "22 bilhetes a 2,00 € = 44,00 € se vender todos."
    assert calc("en", preco="2")["receita"]["texto"] == "12 tickets at $2.00 = $24.00 if you sell them all."
    mau = calc(preco="dois")
    assert "1,50 €" in mau["receita"]["erro"] and mau["receita"]["texto"] == "" and mau["resumo"]["campo"] == ""
    assert calc(preco="2", inicio="abc")["receita"]["texto"] == "" and calc(preco="2", fim="5000")["receita"]["texto"] == ""


def test_o_preco_nao_vai_para_as_metricas(c, monkeypatch):
    s = _sessao_pronta(c)
    eventos = []
    monkeypatch.setattr(c.app.state.servico.metricas, "evento", lambda *a, **kw: eventos.append((a, kw)))
    assert c.post(f"/api/sessoes/{s}/gerar", json={**CAMPOS, "preco": "7,77"}, headers={"X-Lingua": "pt"}).status_code == 202
    for _ in range(100):
        if c.get(f"/api/sessoes/{s}/trabalho").json()["estado"] == "ok":
            break
        time.sleep(0.1)
    assert eventos and "7,77" not in str(eventos) and "7770" not in str(eventos)


# ------------------------------------------------------------------ #498: numerar por pilha
def _ate_ao_fim(c, s) -> dict:
    for _ in range(300):
        t = c.get(f"/api/sessoes/{s}/trabalho").json()
        if t["estado"] in ("ok", "erros", "falhou", "cancelado"):
            return t
        time.sleep(0.1)
    raise AssertionError("a geracao nao acabou")


def test_por_pilha_na_previa_no_zip_na_lista_e_na_ficha(c, tmp_path):
    from conftest import numeros_pdf
    from core.motor import linhas_de_numeros
    from pypdf import PdfReader

    def folhas_do(pdf: bytes) -> list:
        (tmp_path / "x.pdf").write_bytes(pdf)
        return [sorted(set(x)) for x in numeros_pdf(tmp_path / "x.pdf", 4)]
    s, h = _sessao_pronta(c), {"X-Lingua": "pt"}
    campos = {**CAMPOS, "fim": "23", "max_ficheiro": "15", "por_pilha": "1"}
    r = c.post(f"/api/sessoes/{s}/previa", json=campos, headers=h)
    assert r.status_code == 200 and r.json()["previa"]["titulo"] == "Pré-visualização · por pilha, 1.ª folha: 0001, 0004, 0007…"
    previa = c.get(r.json()["previa"]["url"]).content
    assert c.post(f"/api/sessoes/{s}/gerar", json=campos, headers=h).status_code == 202 and _ate_ao_fim(c, s)["estado"] == "ok"
    z = zipfile.ZipFile(io.BytesIO(c.get(f"/api/sessoes/{s}/descarregar").content))
    assert sorted(z.namelist()) == ["Rifa - 0001 - 0015.pdf", "Rifa - 0016 - 0023.pdf"]
    for nome, a, b in (("Rifa - 0001 - 0015.pdf", 1, 15), ("Rifa - 0016 - 0023.pdf", 16, 23)):
        folhas = folhas_do(z.read(nome))
        assert folhas == linhas_de_numeros(a, b, 5, 4, True)                          # cada ficheiro e uma pilha
        if a == 1:
            assert folhas_do(previa) == folhas[:1]
    listas = [c.post("/api/exportar/lista.csv", json={**campos, "por_pilha": v}, headers=h).content for v in ("", "1")]
    assert listas[0] == listas[1]                                                    # a lista continua crescente
    fichas = [PdfReader(io.BytesIO(c.post(f"/api/sessoes/{s}/ficha-encomenda.pdf", json={**campos, "por_pilha": v}, headers=h).content)).pages[0].extract_text()
              for v in ("", "1")]
    assert "ORDEM DOS NÚMEROS" not in fichas[0] and "ORDEM DOS NÚMEROS" in fichas[1] and "Por pilha: cortar juntas" in fichas[1]


# ------------------------------------------------------------------ #503: de quanto em quanto e sufixo
def test_passo_e_sufixo_no_resumo_na_previa_no_zip_nas_listas_e_na_ficha(c, tmp_path):
    from conftest import numeros_pdf
    from pypdf import PdfReader
    s, h = _sessao_pronta(c), {"X-Lingua": "pt"}
    campos = {**CAMPOS, "fim": "24", "max_ficheiro": "10", "passo": "2", "sufixo": "-X", "preco": "2"}
    r = c.post(f"/api/sessoes/{s}/calcular", json=campos, headers=h).json()
    assert r["resumo"]["texto"] == "12 números · 2 PDFs · 3 páginas no total · 0001-X, 0003-X… 0023-X"
    assert r["receita"]["texto"] == "12 bilhetes a 2,00 € = 24,00 € se vender todos."
    r = c.post(f"/api/sessoes/{s}/previa", json=campos, headers=h)
    assert r.json()["previa"]["titulo"] == "Pré-visualização · números 0001-X a 0009-X"
    assert c.post(f"/api/sessoes/{s}/gerar", json=campos, headers=h).status_code == 202 and _ate_ao_fim(c, s)["estado"] == "ok"
    z = zipfile.ZipFile(io.BytesIO(c.get(f"/api/sessoes/{s}/descarregar").content))
    assert sorted(z.namelist()) == ["Rifa - 0001 - 0019.pdf", "Rifa - 0021 - 0023.pdf"]
    (tmp_path / "x.pdf").write_bytes(z.read("Rifa - 0021 - 0023.pdf"))
    assert [sorted(set(x)) for x in numeros_pdf(tmp_path / "x.pdf", 4)] == [["0021", "0023"]]
    linhas = c.post("/api/exportar/lista.csv", json=campos, headers=h).text.splitlines()[1:]
    assert [x.split(";")[1] for x in linhas] == [f"{n:04d}-X" for n in range(1, 24, 2)]
    ficha = PdfReader(io.BytesIO(c.post(f"/api/sessoes/{s}/ficha-encomenda.pdf", json=campos, headers=h).content)).pages[0].extract_text()
    assert "12" in ficha and "24" not in ficha


def test_o_teto_conta_os_numeros_que_existem_e_o_erro_diz_o_campo(c):
    s = _sessao_pronta(c)
    calc = lambda **kw: c.post(f"/api/sessoes/{s}/calcular", json={**CAMPOS, **kw}, headers={"X-Lingua": "pt"}).json()["resumo"]  # noqa: E731
    assert calc(fim="200")["campo"] == "fim" and calc(fim="200", passo="2")["campo"] == "" and calc(fim="201", passo="2")["campo"] == "fim"      # MAX_NUMEROS = 100
    assert calc(passo="0")["campo"] == "passo" and calc(sufixo="A1")["campo"] == "sufixo"
    assert c.post(f"/api/sessoes/{s}/gerar", json={**CAMPOS, "passo": "0"}, headers={"X-Lingua": "pt"}).status_code == 422
    antigo = {k: v for k, v in CAMPOS.items() if k not in ("passo", "sufixo")}                                       # quem ainda tem a pagina anterior aberta
    assert c.post(f"/api/sessoes/{s}/calcular", json=antigo, headers={"X-Lingua": "pt"}).json()["resumo"]["texto"].startswith("12 números")


def test_as_metricas_contam_os_numeros_com_o_passo():
    from core import pedido
    from web import rotas, trabalhos
    from web.modelos import Campos
    from web.sessoes import trabalho_dos_campos
    campos = Campos(**{**CAMPOS, "fim": "1000", "passo": "5", "sufixo": "-A", "prefixos": "A-, B-", "por_pilha": "1"})
    estado = type("S", (), {"tpl_nome": "t", "alg_nome": "a"})()
    tr = trabalho_dos_campos(campos)
    assert trabalhos.tamanho_do_pedido(*rotas.generation_arguments(Path("x"), estado, campos, tr, None, "exemplo.pt")) == (400, True)
    assert pedido.series.contar(tr) == 400
