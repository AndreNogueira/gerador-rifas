"""#362: os vídeos não começam em branco e `/video` prefere o tutorial gravado do próprio site."""
import importlib.util
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[1]
SCRIPT = RAIZ / "scripts" / "videos_para_mp4.py"


def _conversor():
    spec = importlib.util.spec_from_file_location("videos_para_mp4", SCRIPT)
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


@pytest.mark.skipif(not SCRIPT.exists(), reason="a imagem de testes não leva os scripts")
def test_corte_avanca_ate_a_pagina_estar_desenhada():
    conversor = _conversor()
    branco, desenhado = bytes([255]) * 64, bytes([255, 20]) * 32
    assert conversor.primeiro_fotograma_util(branco * 3 + desenhado, 64) == 3
    assert conversor.primeiro_fotograma_util(desenhado + branco, 64) == 0
    assert conversor.primeiro_fotograma_util(branco * 4, 64) == 0      # tudo igual: não se corta nada


def test_video_do_site_ganha_ao_da_app_windows(tmp_path, monkeypatch):
    pytest.importorskip("fastapi")
    from fastapi.testclient import TestClient
    from web.app import criar_app

    pasta = tmp_path / "video"
    pasta.mkdir()
    (pasta / "tutorial_pt.mp4").write_bytes(b"x")
    monkeypatch.setenv("RIFAS_ASSETS", str(tmp_path))
    monkeypatch.setenv("RIFAS_ARMAZENAMENTO", str(tmp_path / "dados"))
    with TestClient(criar_app()) as cliente:
        assert cliente.get("/api/tutorial").json()["video"] == "/videos/tutorial_pt.mp4"
        (pasta / "site_tutorial_pt.mp4").write_bytes(b"x")
        assert cliente.get("/api/tutorial").json()["video"] == "/videos/site_tutorial_pt.mp4"
