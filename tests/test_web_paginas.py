"""Termos, privacidade e contacto: o texto vem de uma so fonte, nada pessoal esta no repositorio e a configuracao (env) e validada."""
import re

import pytest

pytest.importorskip("fastapi", reason="a webapp precisa do grupo `web` (uv sync)")
from fastapi.testclient import TestClient
from core import i18n
from web import config, textos_legais
from web.app import criar_app


PT = {"X-Lingua": "pt"}          # sem cabeçalho a língua é a do browser (inglês por omissão): estes testes verificam o texto português


@pytest.fixture
def c(tmp_path):
    with TestClient(criar_app(armazenamento=tmp_path)) as cliente:
        yield cliente


def test_sem_configuracao_nao_ha_donativo_nem_contacto(c, monkeypatch):
    for v in ("DONATIVO_URL", "CONTACTO_EMAIL", "RESPONSAVEL"):
        monkeypatch.delenv(v, raising=False)
    assert c.get("/api/publico").json() == {"donativo_url": "", "contacto": False, "qr": False, "anuncios_cliente": "", "anuncios_slot": "", "partilha_editor": False, "problemas": False, "responsavel": "", "max_numeros": 30000}
    d = c.get("/api/pagina/contacto", headers=PT).json()
    assert "não há um contacto público" in d["seccoes"][0]["paragrafos"][0]


def test_a_configuracao_aparece_e_so_se_for_valida(c, monkeypatch):
    monkeypatch.setenv("DONATIVO_URL", "https://exemplo.pt/doar")
    monkeypatch.setenv("CONTACTO_EMAIL", "ola@exemplo.pt")
    monkeypatch.setenv("RESPONSAVEL", "Ana <b>Silva</b>\nOutra linha")
    assert c.get("/api/publico").json() == {"donativo_url": "https://exemplo.pt/doar", "contacto": True, "qr": False, "anuncios_cliente": "", "anuncios_slot": "", "partilha_editor": False, "problemas": False, "responsavel": "Ana bSilva/bOutra linha", "max_numeros": 30000}
    texto = str(c.get("/api/pagina/termos", headers=PT).json()) + str(c.get("/api/pagina/contacto", headers=PT).json())
    assert "ola@exemplo.pt" in texto and "Ana bSilva/bOutra linha" in texto and "<b>" not in texto
    for mau in ("http://inseguro.pt", "javascript:alert(1)", "https://a b.pt", ""):
        monkeypatch.setenv("DONATIVO_URL", mau)
        assert config.donativo_url() == ""
    for mau in ("sem-arroba", "a@b", "a@b.pt\nBcc: x@y.pt", "<a@b.pt>"):
        monkeypatch.setenv("CONTACTO_EMAIL", mau)
        assert config.contacto_email() == ""


def test_paginas_de_texto_tem_titulo_e_seccoes_e_o_desconhecido_e_404(c):
    for nome in textos_legais.PAGINAS:
        d = c.get(f"/api/pagina/{nome}", headers=PT).json()
        assert d["titulo"] and d["seccoes"] and all(s["titulo"] and s["paragrafos"] for s in d["seccoes"])
    assert c.get("/api/pagina/segredo").status_code == 404
    assert "provisória" in c.get("/api/pagina/termos", headers=PT).json()["aviso"]       # o aviso de que falta revisao juridica nao pode desaparecer


def test_o_texto_estatico_do_seo_escapa_html(monkeypatch, tmp_path):
    monkeypatch.setenv("RESPONSAVEL", "A&B")
    dist = tmp_path / "dist"
    dist.mkdir()
    (dist / "index.html").write_text('<html><head><!--seo:cabecalho--></head><body><div id="raiz"><!--seo:corpo--></div></body></html>', encoding="utf-8")
    with TestClient(criar_app(frontend=dist, armazenamento=tmp_path / "dados")) as c:
        h = c.get("/termos").text
        assert "A&amp;B" in h and "A&B" not in h.split('<div id="raiz">')[1]


def test_o_repositorio_nao_tem_dados_pessoais_nas_paginas():
    for f in textos_legais.PAGINAS.values():
        assert "@" not in str(f()) or config.contacto_email(), "nenhum e-mail escrito no codigo"


def test_o_sobre_so_diz_quem_o_faz_com_responsavel_configurado(monkeypatch, tmp_path):
    monkeypatch.delenv("RESPONSAVEL", raising=False)
    dist = tmp_path / "dist"
    dist.mkdir()
    (dist / "index.html").write_text('<html><head><!--seo:cabecalho--></head><body><div id="raiz"><!--seo:corpo--></div></body></html>', encoding="utf-8")
    with TestClient(criar_app(frontend=dist, armazenamento=tmp_path / "dados")) as c:
        sem = c.get("/sobre", headers=PT).text
        assert "Quem o faz" not in sem and c.get("/api/publico").json()["responsavel"] == ""
        monkeypatch.setenv("RESPONSAVEL", "Ana Silva")
        com = c.get("/sobre", headers=PT).text
        assert "Ana Silva" in com and "Quem o faz" in com
        assert c.get("/api/publico").json()["responsavel"] == "Ana Silva"


def _com_frontend(tmp_path):
    dist = tmp_path / "dist"
    dist.mkdir()
    (dist / "index.html").write_text('<html><head><!--seo:cabecalho--></head><body><div id="raiz"><!--seo:corpo--></div></body></html>', encoding="utf-8")
    return criar_app(frontend=dist, armazenamento=tmp_path / "dados")


def test_sem_email_o_contacto_sai_dos_motores_e_da_vias_que_funcionam(monkeypatch, tmp_path):
    """#354: sem CONTACTO_EMAIL nada de «volte mais tarde»: noindex, fora do sitemap, e ligação aos comentários (e ao relato, se houver)."""
    for v in ("CONTACTO_EMAIL", "GITHUB_ISSUES_TOKEN", "GITHUB_REPO"):
        monkeypatch.delenv(v, raising=False)
    with TestClient(_com_frontend(tmp_path)) as c:
        d = c.get("/api/pagina/contacto", headers=PT).json()
        assert [v["para"] for v in d["ligacoes"]] == ["/opiniao"] and "mais tarde" not in str(d) and "comentários são públicos" in str(d)
        h = c.get("/contacto").text
        assert 'content="noindex,nofollow"' in h and 'href="/opiniao"' in h and 'rel="canonical"' not in h
        assert "/contacto<" not in c.get("/sitemap.xml").text
        monkeypatch.setenv("GITHUB_ISSUES_TOKEN", "x" * 40)
        monkeypatch.setenv("GITHUB_REPO", "dono/repo")
        assert [v["para"] for v in c.get("/api/pagina/contacto", headers=PT).json()["ligacoes"]] == ["/opiniao", "/reportar-problema"]


def test_com_email_o_contacto_e_indexavel_e_convida_associacoes(monkeypatch, tmp_path):
    monkeypatch.setenv("CONTACTO_EMAIL", "ola@exemplo.pt")
    with TestClient(_com_frontend(tmp_path)) as c:
        d = c.get("/api/pagina/contacto", headers=PT).json()
        assert d["ligacoes"] == [] and "ola@exemplo.pt" in str(d) and "uma associação, uma câmara ou uma gráfica" in str(d)
        h = c.get("/contacto").text
        assert 'content="index,follow' in h and "ola@exemplo.pt" in h
        assert "/contacto</loc>" in c.get("/sitemap.xml").text


@pytest.mark.parametrize("donativo,anuncios", [("", ""), ("https://exemplo.pt/doar", ""), ("", "ca-pub-1234567890123456"),
                                               ("https://exemplo.pt/doar", "ca-pub-1234567890123456")])
def test_o_sobre_so_fala_do_financiamento_que_esta_ligado(monkeypatch, tmp_path, donativo, anuncios):
    """#349: «Acerca de» não diz que há donativos nem publicidade se não estiverem configurados (HTML inicial, nas 22 línguas)."""
    monkeypatch.setenv("DONATIVO_URL", donativo)
    monkeypatch.setenv("ADSENSE_CLIENTE", anuncios)
    with TestClient(_com_frontend(tmp_path)) as c:
        for lg, caminho in (("pt", "/sobre"), ("de", "/de/sobre")):
            h = c.get(caminho).text.split('<div id="raiz">')[1]
            assert (i18n.traduzir("web_sobre_donativos", lg) in h) == bool(donativo)
            assert (i18n.traduzir("web_sobre_publicidade", lg) in h) == bool(anuncios)
            assert ("donativo" in h.lower() or "Spende" in h) == bool(donativo)
    assert textos_legais.financiamento("en") == [i18n.traduzir(k, "en") for k, v in (("web_sobre_donativos", donativo), ("web_sobre_publicidade", anuncios)) if v]


@pytest.mark.parametrize("lingua", list(i18n.LINGUAS))
def test_os_termos_dizem_o_que_o_site_faz_e_a_contribuicao_nao_promete_gratuidade(lingua, monkeypatch):
    """#349/#367: os Termos deixam de dizer que só faz bilhetes de um PDF; o botão do donativo não promete que será sempre gratuito."""
    p = textos_legais.pagina("termos", lingua)["seccoes"][0]["paragrafos"][0]
    assert "PDF" not in p and len(p) > 90, p
    promessa = {"pt": "gratuito", "pt-br": "gratuito", "en": "free", "es": "gratuito", "fr": "gratuit", "de": "kostenlos", "it": "gratuito"}
    if lingua in promessa:
        assert promessa[lingua] not in i18n.traduzir("web_donativo_chamada", lingua)


@pytest.mark.parametrize("lingua", list(i18n.LINGUAS))
def test_o_changelog_e_a_404_saem_limpos_e_o_titulo_inicial_cabe(lingua, tmp_path):
    """#312: sem `**` nem crases à vista no changelog, a 404 liga à inicial e aos guias, e o título de «/» não passa das 60 letras."""
    prefixo = "" if lingua == "pt" else f"/{lingua}"
    with TestClient(_com_frontend(tmp_path)) as c:
        h = c.get(f"{prefixo}/changelog").text.split('<div id="raiz">')[1]
        assert "**" not in h and "`" not in h and 'id="4.0.0"' in h
        e404 = c.get(f"{prefixo}/nao-existe")
        assert e404.status_code == 404
        corpo = e404.text.split('<div id="raiz">')[1]
        assert f'href="{prefixo or "/"}"' in corpo and f'href="{prefixo}/como-fazer"' in corpo
        titulo = re.search(r"<title>([^<]+)</title>", c.get(prefixo or "/").text)[1]
        assert len(titulo) <= 60, (lingua, titulo)


def test_a_faq_diz_a_quem_pedir_a_licenca_em_portugal_com_a_fonte(c):
    """#306: só em português de Portugal, com o diploma oficial, sem prazos de um município e sem perder a ressalva."""
    pt = c.get("/api/faq", headers=PT).json()["perguntas"]
    (r,) = [p for p in pt if p["fonte"]]
    assert "câmara municipal (Decreto-Lei n.º 98/2018)" in r["resposta"] and r["resposta"].endswith("não é aconselhamento legal.")
    assert r["fonte"]["para"].startswith("https://diariodarepublica.pt/") and not re.search(r"\b\d+ dias|€", r["resposta"])
    outras = c.get("/api/faq", headers={"X-Lingua": "en"}).json()["perguntas"]
    assert all(p["fonte"] is None for p in outras)
    for lg in ("pt-br", "en"):
        assert "98/2018" not in c.get("/api/faq", headers={"X-Lingua": lg}).text


def test_a_faq_do_brasil_liga_ao_ministerio_da_fazenda(c):
    """#303: a licença de uma rifa não se pede à prefeitura; remete para a fonte oficial, sem dar aconselhamento."""
    (r,) = [p for p in c.get("/api/faq", headers={"X-Lingua": "pt-br"}).json()["perguntas"] if p["fonte"]]
    assert r["fonte"]["para"].startswith("https://www.gov.br/fazenda/") and "autorização prévia" in r["resposta"]
    assert "prefeitura" not in r["resposta"] and r["resposta"].endswith("não é aconselhamento legal.")
    from web import seo
    assert f'href="{r["fonte"]["para"]}"' in seo.ROTAS["/perguntas-frequentes"].corpo("pt-br")


@pytest.mark.parametrize("lingua", list(i18n.LINGUAS))
def test_a_faq_so_fala_de_donativos_configurados_e_diz_como_se_escolhe_a_lingua(lingua, monkeypatch):
    """#367 e #312: sem plano de cobrar; donativos só com DONATIVO_URL; o endereço principal abre em português (não segue o browser)."""
    from web import faq

    monkeypatch.delenv("DONATIVO_URL", raising=False)
    monkeypatch.delenv("ADSENSE_CLIENTE", raising=False)
    sem = faq.perguntas(lingua)
    frase = i18n.traduzir("web_sobre_donativos", lingua)
    assert frase not in sem[0]["resposta"] and not any("{" in p["resposta"] for p in sem)
    monkeypatch.setenv("DONATIVO_URL", "https://exemplo.pt/doar")
    com = faq.perguntas(lingua)
    assert com[0]["resposta"].startswith(sem[0]["resposta"]) and com[0]["resposta"].endswith(frase)
    if lingua in ("pt", "pt-br"):
        assert "abre em português" in sem[9]["resposta"] and "cobrar" not in sem[0]["resposta"]
