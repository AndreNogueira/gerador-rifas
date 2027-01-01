"""#507: um texto diferente em cada bilhete, na webapp. Sao nomes de pessoas: o que aqui se prova e que saem no PDF e em mais lado nenhum (nem em disco, nem nos
registos, metricas, livro de erros, sessao ou respostas de erro)."""
import base64
import io
import json
import logging
import tempfile
import zipfile
from concurrent.futures.process import BrokenProcessPool
from pathlib import Path

import pytest

pytest.importorskip("fastapi", reason="a webapp precisa do grupo `web` (uv sync)")
from PIL import Image
from pypdf import PdfReader
from test_web_series import CAMPOS, _sessao_pronta, c, motor  # noqa: F401 - fixtures
from web import observabilidade, trabalhos
from web.modelos import Campos, GuardadoCampos

H = {"X-Lingua": "pt"}
SEGREDO = "Zulmira"
LISTA = [[i + 2, f"{SEGREDO} {i}"] for i in range(12)]
PEDIDO = {**CAMPOS, "textos": LISTA}


def _fotografia(pasta: Path) -> dict:
    return {str(f.relative_to(pasta)): f.stat().st_mtime_ns for f in pasta.rglob("*") if f.is_file() and "metricas" not in f.name}


def test_a_lista_sai_no_pdf_um_em_cada_bilhete(c):  # noqa: F811
    s = _sessao_pronta(c)
    assert c.get(f"/api/sessoes/{s}", headers=H).json()["info"]["textos"] == [50, 50]
    r = c.post(f"/api/sessoes/{s}/textos/previa", json=PEDIDO, headers=H)
    assert r.status_code == 200 and r.headers["cache-control"] == "no-store"
    d = r.json()
    assert "0001" in d["titulo"] and "0005" in d["titulo"] and d["aviso"] == ""
    im = Image.open(io.BytesIO(base64.b64decode(d["url"].removeprefix("data:image/png;base64,"))))
    sem = Image.open(io.BytesIO(base64.b64decode(c.post(f"/api/sessoes/{s}/textos/previa", json={**PEDIDO, "textos": [[2, ""]]}, headers=H).json()["url"][22:])))
    assert im.size == sem.size and im.tobytes() != sem.tobytes()
    r = c.post(f"/api/sessoes/{s}/textos/gerar", json={**PEDIDO, "modo": "unico"}, headers=H)
    assert r.status_code == 200 and r.headers["content-type"] == "application/pdf" and "Rifa%20-%200001%20-%200012.pdf" in r.headers["content-disposition"]
    texto = "\n".join(p.extract_text() for p in PdfReader(io.BytesIO(r.content)).pages)
    assert texto.count(SEGREDO) == 12 and r.headers["cache-control"] == "no-store"
    r = c.post(f"/api/sessoes/{s}/textos/gerar", json=PEDIDO, headers=H)                      # 5 por ficheiro: um ZIP
    z = zipfile.ZipFile(io.BytesIO(r.content))
    assert r.headers["content-type"] == "application/zip" and z.namelist() == ["Rifa - 0001 - 0005.pdf", "Rifa - 0006 - 0010.pdf", "Rifa - 0011 - 0012.pdf"]
    assert [PdfReader(io.BytesIO(z.read(n))).pages[0].extract_text().count(SEGREDO) for n in z.namelist()] == [5, 5, 2]


def test_nada_fica_em_disco_nem_na_sessao(c, tmp_path, monkeypatch):  # noqa: F811
    temp = tmp_path / "temporarios"
    temp.mkdir()
    monkeypatch.setattr(tempfile, "tempdir", str(temp))
    s = _sessao_pronta(c)
    pasta = str(c.app.state.servico.sessoes.pasta(c.app.state.servico.sessoes.obter(s)))
    antes, vista = _fotografia(tmp_path), c.get(f"/api/sessoes/{s}", headers=H).json()
    for pedido in (PEDIDO, {**PEDIDO, "textos": [[2, SEGREDO + " 🎉"]]}, {**PEDIDO, "textos": [[2, SEGREDO * 60]]}):
        for rota in ("previa", "gerar"):
            c.post(f"/api/sessoes/{s}/textos/{rota}", json=pedido, headers=H)
    # o mesmo neste processo, com a pasta temporaria a vista: o motor tambem nao escreve nada a meio
    assert trabalhos.gerar(pasta, "t.pdf", "a.pdf", "n", 1, 12, 5, 4, "A4", "5", "", textos=(tuple(map(tuple, LISTA)), 50, 50, 14))[0] == "ok"
    assert _fotografia(tmp_path) == antes                                                     # nem um ficheiro novo, nem um mudado
    depois = c.get(f"/api/sessoes/{s}", headers=H).json()
    assert {**depois, "expira_em": 0} == {**vista, "expira_em": 0} and depois["previa"] is None and depois["trabalho"]["entrega"] is None
    assert SEGREDO not in str(vars(c.app.state.servico.sessoes.obter(s)))
    assert not any(SEGREDO.encode() in f.read_bytes() for f in tmp_path.rglob("*") if f.is_file())


@pytest.mark.parametrize("lista, frase", [([[2, "Ana"], [7, SEGREDO + " 🎉"], [9, "محمد"]], "7, 9"), ([[4, (SEGREDO + " ") * 60]], "4"),
                                          ([[i, SEGREDO] for i in range(2001)], "2000")])
def test_um_texto_que_nao_serve_diz_a_linha_e_nunca_o_texto(c, lista, frase):  # noqa: F811
    s = _sessao_pronta(c)
    for rota in ("previa", "gerar"):
        r = c.post(f"/api/sessoes/{s}/textos/{rota}", json={**PEDIDO, "textos": lista}, headers=H)
        assert r.status_code == 422 and r.json()["tipo"] == "aviso" and frase in r.json()["detail"] and SEGREDO not in r.text, (rota, r.text)


def test_um_pedido_mal_feito_nao_devolve_o_que_se_enviou(c):  # noqa: F811
    s = _sessao_pronta(c)
    for mau in ({"textos": []}, {"textos": [[SEGREDO, "x"]]}, {"textos": [[1, {"a": SEGREDO}]]}, {"textos": [SEGREDO]}, {"textos_x": 101}, {"textos_tamanho": 1}, {"textos_y": "nan"}):
        r = c.post(f"/api/sessoes/{s}/textos/gerar", json={**PEDIDO, **mau}, headers=H)
        assert r.status_code == 422 and SEGREDO not in r.text
    r = c.post(f"/api/sessoes/{s}/textos/previa", content=json.dumps({**PEDIDO, "textos": [[3, f"{SEGREDO}\ud800"]]}), headers=H | {"Content-Type": "application/json"})
    assert r.status_code == 422 and SEGREDO not in r.text


def test_os_nomes_nunca_chegam_a_registos_metricas_nem_ao_livro_de_erros(c, monkeypatch):  # noqa: F811
    fluxo, eventos = io.StringIO(), []
    h = logging.StreamHandler(fluxo)
    observabilidade.configurar(True)
    registos = [logging.getLogger(), logging.getLogger("rifas"), logging.getLogger("uvicorn"), logging.getLogger("asyncio")]
    for r in registos:
        r.addHandler(h)
    serv = c.app.state.servico
    evento = serv.metricas.evento
    monkeypatch.setattr(serv.metricas, "evento", lambda *a, **kw: (eventos.append((a, kw)), evento(*a, **kw)))
    try:
        s = _sessao_pronta(c)
        for lista in (LISTA, [[2, SEGREDO + " 🎉"]], [[2, SEGREDO * 60]], [[SEGREDO, 1]]):
            for rota in ("previa", "gerar"):
                c.post(f"/api/sessoes/{s}/textos/{rota}", json={**PEDIDO, "textos": lista}, headers=H)

        async def morre(*_):
            serv.motor.geracao = None
            raise BrokenProcessPool(SEGREDO)
        monkeypatch.setattr(serv.motor, "gerar", morre)
        r = c.post(f"/api/sessoes/{s}/textos/gerar", json=PEDIDO, headers=H)
        assert r.status_code == 500 and SEGREDO not in r.text
    finally:
        for r in registos:
            r.removeHandler(h)
    geracoes = [e for e in eventos if e[0][0] == "geracao"]
    assert [e[0][1:4] for e in geracoes] == [("ok", "", "varios"), ("falhou", "err_textos_letra", "varios"), ("falhou", "err_textos_comprido", "varios"), ("falhou", "motor", "varios")]
    assert geracoes[0][1]["v2"] == 12 and SEGREDO not in str(eventos)
    assert fluxo.getvalue() and SEGREDO not in fluxo.getvalue() and SEGREDO not in str(vars(serv.obs))


def test_uma_excecao_inesperada_no_motor_so_diz_a_classe_e_o_sitio(c, monkeypatch, tmp_path):  # noqa: F811
    s = _sessao_pronta(c)
    pasta = str(c.app.state.servico.sessoes.pasta(c.app.state.servico.sessoes.obter(s)))

    def rebenta(*_):
        raise RuntimeError(SEGREDO)
    monkeypatch.setattr(trabalhos.core.textos_bilhete, "arranjar", rebenta)
    campos = (pasta, "t.pdf", "a.pdf", "n", 1, 12, None, 4, "A4", "5", "")
    r = trabalhos.gerar(*campos, textos=(((2, SEGREDO),), 50, 50, 14))
    assert r[0] == "exc" and r[2] == "RuntimeError" and SEGREDO not in str(r)
    r = trabalhos.previa_com_textos(pasta, "t.pdf", "a.pdf", (("A4", "5", ""), {"inicio": 1, "fim": 12}, ("", "25")), (((2, SEGREDO),), 50, 50, 14), None, "")
    assert r[0] == "exc" and SEGREDO not in str(r) and not (Path(pasta) / trabalhos.PROGRESSO).exists()


def test_o_calculo_so_recebe_a_contagem_e_avisa_das_linhas_a_mais_ou_a_menos(c):  # noqa: F811
    s = _sessao_pronta(c)

    def calcular(n, **kw):
        return c.post(f"/api/sessoes/{s}/calcular", json={**CAMPOS, "textos_n": n, **kw}, headers=H).json()
    assert calcular(0)["lista"] is None and calcular(12)["lista"] is None and calcular(12)["confirmar"] == ""
    mais, menos = calcular(20, saltar="3"), calcular(7)
    assert mais["lista"] == {"texto": "A lista tem mais linhas do que bilhetes. Linhas: 20. Bilhetes: 11. Linhas que ficam de fora: 9.", "ate": "21"}
    assert mais["confirmar"] == mais["lista"]["texto"] and not mais["resumo"]["campo"]
    assert "Bilhetes que saem sem texto: 5." in menos["lista"]["texto"] and menos["lista"]["ate"] == "7"
    assert calcular(7, fim="x")["lista"] is None                                                # com um numero por corrigir nao se compara


def test_com_uma_lista_ha_um_teto_de_bilhetes(c, monkeypatch):  # noqa: F811
    monkeypatch.setenv("MAX_NUMEROS", "30000")
    s = _sessao_pronta(c)
    campos = {**CAMPOS, "fim": "2001"}
    r = c.post(f"/api/sessoes/{s}/calcular", json={**campos, "textos_n": 5}, headers=H).json()["resumo"]
    assert r["campo"] == "fim" and "2000" in r["texto"]
    r = c.post(f"/api/sessoes/{s}/textos/gerar", json={**campos, "textos": LISTA}, headers=H)
    assert r.status_code == 422 and "2000" in r.json()["detail"]


def test_muitos_ficheiros_com_um_modelo_pesado_nao_enchem_a_memoria(c, monkeypatch):  # noqa: F811
    s = _sessao_pronta(c)
    pasta = str(c.app.state.servico.sessoes.pasta(c.app.state.servico.sessoes.obter(s)))
    monkeypatch.setattr(trabalhos, "MAX_EM_MEMORIA_MB", 0)
    r = trabalhos.gerar(pasta, "t.pdf", "a.pdf", "n", 1, 12, 5, 4, "A4", "5", "", textos=(((2, "Ana"),), 50, 50, 14))
    assert r == ("erro", "web_demasiado_grande", {"mb": 0})


def test_enquanto_se_gera_para_alguem_responde_ocupado(c):  # noqa: F811
    s, serv = _sessao_pronta(c), c.app.state.servico
    assert serv.motor.reservar("outra")
    try:
        for rota in ("previa", "gerar"):
            assert c.post(f"/api/sessoes/{s}/textos/{rota}", json=PEDIDO, headers=H).status_code == 503
    finally:
        serv.motor.geracao = None
    assert c.post(f"/api/sessoes/{s}/textos/gerar", json=PEDIDO, headers=H).status_code == 200 and serv.motor.geracao is None


def test_os_textos_nao_fazem_parte_do_pedido_normal_nem_dos_guardados():
    """`Campos` vai para a ligacao partilhada, para os guardados e para o separador do browser: a lista nao pode la estar."""
    assert not [k for modelo in (Campos, GuardadoCampos) for k in modelo.model_fields if "texto" in k or "nomes" in k]
