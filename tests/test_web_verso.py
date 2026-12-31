"""#504: o texto do verso no site, do formulario ao PDF descarregado. O texto e da pessoa (pode ter um telefone): nunca aparece em registos, metricas nem erros."""
import io
import json
import logging

import pytest

pytest.importorskip("fastapi", reason="a webapp precisa do grupo `web` (uv sync)")
from PIL import Image
from pypdf import PdfReader
from test_web_series import CAMPOS, _ate_ao_fim, _sessao_pronta, c, motor  # noqa: F401 - fixtures
from web import observabilidade

H = {"X-Lingua": "pt"}
SEGREDO = "912345678"
VERSO = f"Prémios até 31/1\nContacto {SEGREDO}"


def test_no_resumo_na_previa_no_pdf_e_na_ficha(c):  # noqa: F811
    s = _sessao_pronta(c)
    campos = {**CAMPOS, "modo": "unico", "verso": VERSO}
    r = c.post(f"/api/sessoes/{s}/calcular", json=campos, headers=H).json()["resumo"]
    assert r == {"texto": "12 números · 1 PDF com 6 páginas · frente e verso: 3 folhas de papel", "aviso": False, "max_ativo": False, "campo": ""}
    assert c.post(f"/api/sessoes/{s}/previa", json=campos, headers=H).status_code == 200
    pgs = PdfReader(io.BytesIO(c.get(f"/api/sessoes/{s}/previa.pdf").content)).pages
    assert len(pgs) == 2 and SEGREDO not in pgs[0].extract_text() and pgs[1].extract_text().count(SEGREDO) == 5
    com = Image.open(io.BytesIO(c.get(f"/api/sessoes/{s}/previa.png").content))              # sem visor de PDF: as duas faces na mesma imagem
    assert com.height > 2.5 * com.width
    modelo = Image.open(io.BytesIO(c.get(f"/api/sessoes/{s}/modelo.png").content))
    assert modelo.height < 1.5 * modelo.width
    ficha = PdfReader(io.BytesIO(c.post(f"/api/sessoes/{s}/ficha-encomenda.pdf", json=campos, headers=H).content)).pages[0].extract_text()
    assert "margem comprida: 3 folhas de papel" in " ".join(ficha.split()) and "FRENTE E VERSO" in ficha and SEGREDO not in ficha
    assert c.post(f"/api/sessoes/{s}/gerar", json=campos, headers=H).status_code == 202
    t = _ate_ao_fim(c, s)
    assert t["estado"] == "ok" and (t["feitas"], t["total"]) == (6, 6) and SEGREDO not in json.dumps(t)
    pgs = PdfReader(io.BytesIO(c.get(f"/api/sessoes/{s}/descarregar").content)).pages
    assert [p.extract_text().count(SEGREDO) for p in pgs] == [0, 5, 0, 5, 0, 2]                # a ultima folha so tem dois bilhetes


@pytest.mark.parametrize("verso, frase", [("Olá 🎉 " + SEGREDO, "«🎉»"), (f"{SEGREDO} " * 60 + "\n" * 59 + "x", "não cabe"), (f"{SEGREDO}\ud800", "")])
def test_um_texto_que_nao_serve_avisa_no_campo_e_nao_gera(c, verso, frase):  # noqa: F811
    s = _sessao_pronta(c)
    corpo = json.dumps({**CAMPOS, "verso": verso[:600]})
    r = c.post(f"/api/sessoes/{s}/calcular", content=corpo, headers=H | {"Content-Type": "application/json"})
    assert SEGREDO not in r.text and r.status_code in (200, 422)
    if frase:
        assert r.json()["resumo"]["campo"] == "verso" and r.json()["resumo"]["aviso"] and frase in r.json()["resumo"]["texto"]
    for rota in ("previa", "gerar", "ficha-encomenda.pdf"):
        r = c.post(f"/api/sessoes/{s}/{rota}", content=corpo, headers=H | {"Content-Type": "application/json"})
        assert r.status_code == 422 and SEGREDO not in r.text and frase in r.text, (rota, r.text)
    assert c.post(f"/api/sessoes/{s}/calcular", json={**CAMPOS, "verso": SEGREDO + "x" * 600}, headers=H).status_code == 422


def test_o_texto_nunca_chega_a_registos_metricas_nem_ao_livro_de_erros(c, tmp_path, monkeypatch):  # noqa: F811
    fluxo, eventos = io.StringIO(), []
    h = logging.StreamHandler(fluxo)
    observabilidade.configurar(True)
    logging.getLogger().addHandler(h)
    logging.getLogger("rifas").addHandler(h)
    serv = c.app.state.servico
    evento = serv.metricas.evento
    monkeypatch.setattr(serv.metricas, "evento", lambda *a, **kw: (eventos.append((a, kw)), evento(*a, **kw)))
    try:
        s = _sessao_pronta(c)
        for verso in (VERSO, "🎉 " + SEGREDO, SEGREDO * 70):
            for rota in ("calcular", "previa", "gerar"):
                c.post(f"/api/sessoes/{s}/{rota}", json={**CAMPOS, "verso": verso}, headers=H)
            _ate_ao_fim(c, s)
    finally:
        logging.getLogger().removeHandler(h)
        logging.getLogger("rifas").removeHandler(h)
    assert eventos and SEGREDO not in str(eventos)
    assert fluxo.getvalue() and SEGREDO not in fluxo.getvalue()
    assert SEGREDO not in str(vars(serv.obs))
    # no disco so esta nos PDFs (comprimido), nunca no registo do progresso nem na base das metricas
    assert not any(SEGREDO.encode() in f.read_bytes() for f in tmp_path.rglob("*") if f.is_file())
