"""#505: a folha picotada na webapp, do formulario ao PDF descarregado, e a pagina de teste."""
import io

import pytest

pytest.importorskip("fastapi", reason="a webapp precisa do grupo `web` (uv sync)")
from core import galeria
from pypdf import PdfReader
from test_web_series import CAMPOS, _ate_ao_fim, c, motor  # noqa: F401 - fixtures

H = {"X-Lingua": "pt"}


def _uma_rifa(c) -> str:  # noqa: F811
    """Sessao com um modelo de UMA rifa (so esses tem folha para escolher)."""
    s = c.post("/api/sessoes", headers=H).json()["sessao"]
    modelo = galeria.criar_template("natal", galeria.Textos("Rifa", "Escola", ("Cabaz",), "20 de dezembro"), "pt", "medio")
    cab = {**H, "Content-Type": "application/octet-stream"}
    assert c.put(f"/api/sessoes/{s}/template", content=modelo, headers={**cab, "X-Nome": "t.pdf"}).status_code == 200
    assert c.put(f"/api/sessoes/{s}/algarismos", content=galeria.criar_algarismos(), headers={**cab, "X-Nome": "d.pdf"}).json()["pronto"]
    return s
PICOTADA = {**CAMPOS, "modo": "unico", "picotada": "a4-85x54", "desvio_x": "1,5", "desvio_y": "-1"}


def test_no_resumo_na_previa_no_pdf_e_na_ficha(c):  # noqa: F811
    s = _uma_rifa(c)
    calculo = c.post(f"/api/sessoes/{s}/calcular", json=PICOTADA, headers=H).json()
    assert calculo["folha"]["n"] == calculo["folha"]["maximo"] == 10 and "85 × 54 mm" in calculo["folha"]["texto"]
    assert c.post(f"/api/sessoes/{s}/previa", json=PICOTADA, headers=H).status_code == 200
    assert c.post(f"/api/sessoes/{s}/gerar", json=PICOTADA, headers=H).status_code == 202
    assert _ate_ao_fim(c, s)["estado"] == "ok"
    pgs = PdfReader(io.BytesIO(c.get(f"/api/sessoes/{s}/descarregar").content)).pages
    assert len(pgs) == 2 and round(float(pgs[0].mediabox.width)) == 595                            # 12 numeros, 10 por folha A4
    ficha = PdfReader(io.BytesIO(c.post(f"/api/sessoes/{s}/ficha-encomenda.pdf", json=PICOTADA, headers=H).content)).pages[0].extract_text()
    assert "não cortar" in " ".join(ficha.split())


def test_um_desvio_mal_escrito_avisa_e_nao_gera(c):  # noqa: F811
    s = _uma_rifa(c)
    mau = {**PICOTADA, "desvio_x": "50"}
    folha = c.post(f"/api/sessoes/{s}/calcular", json=mau, headers=H).json()["folha"]
    assert folha["erro"] and "-10 e 10" in folha["texto"]
    for rota in ("previa", "gerar", "ficha-encomenda.pdf", "folha-de-teste.pdf"):
        r = c.post(f"/api/sessoes/{s}/{rota}", json=mau, headers=H)
        assert r.status_code == 422 and "-10 e 10" in r.text, (rota, r.text)


def test_a_pagina_de_teste_nao_precisa_de_modelo(c):  # noqa: F811
    s = c.post("/api/sessoes", headers=H).json()["sessao"]
    r = c.post(f"/api/sessoes/{s}/folha-de-teste.pdf", json=PICOTADA, headers=H)
    assert r.status_code == 200 and r.headers["content-disposition"].startswith("attachment") and r.headers["cache-control"] == "no-store"
    assert len(PdfReader(io.BytesIO(r.content)).pages) == 1
    com_verso = c.post(f"/api/sessoes/{s}/folha-de-teste.pdf", json={**PICOTADA, "verso": "x"}, headers=H)
    assert len(PdfReader(io.BytesIO(com_verso.content)).pages) == 2
    for mau in ({**PICOTADA, "picotada": "x"}, {**PICOTADA, "picotada": ""}):
        assert c.post(f"/api/sessoes/{s}/folha-de-teste.pdf", json=mau, headers=H).status_code == 422
