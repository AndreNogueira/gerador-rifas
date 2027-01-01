"""Cabeçalhos de segurança em toda a resposta, o `nosniff` sem quebrar nenhum ficheiro (cada um com o seu tipo) e HEAD nas páginas, no sitemap e nos ficheiros."""
import asyncio
import gzip
import mimetypes
from pathlib import Path
from urllib.parse import unquote

import pytest

pytest.importorskip("fastapi", reason="a webapp precisa do grupo `web` (uv sync)")
from core import i18n
from fastapi.testclient import TestClient
from web import app as modulo_app, seo
from web.app import CABECALHOS_SEGURANCA, CSP_RELATORIO, HSTS, criar_app

INDEX = '<!doctype html><html lang="pt"><head><!--seo:cabecalho--></head><body><div id="raiz"><!--seo:corpo--></div></body></html>'
FICHEIROS = {                                    # nome -> tipo esperado (o que o browser tem de ver para executar/mostrar o ficheiro)
    "assets/index-abc123.js": "text/javascript", "assets/index-abc123.css": "text/css", "assets/pdf.worker.min-xyz.mjs": "text/javascript",
    "assets/fonte-latin-400.woff2": "font/woff2", "assets/fonte-latin-400.woff": "font/woff", "galeria/bosque.webp": "image/webp",
    "icone.svg": "image/svg+xml", "icone-192.png": "image/png", "manifest.webmanifest": "application/manifest+json", "sw.js": "text/javascript",
    "fontes/Vera.ttf": "font/ttf",
}


@pytest.fixture
def c(tmp_path, monkeypatch):
    for nome in ("ADMIN_TOKEN", "CLAUDE_TOKEN", "DATABASE_URL"):
        monkeypatch.delenv(nome, raising=False)
    dist = tmp_path / "dist"
    dist.mkdir()
    (dist / "index.html").write_text(INDEX, encoding="utf-8")
    for nome in FICHEIROS:
        f = dist / nome
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_bytes(b"x" * 600)
        if nome.endswith((".js", ".css", ".mjs", ".svg")):
            Path(str(f) + ".gz").write_bytes(gzip.compress(f.read_bytes()))          # a versão pré-comprimida tem de levar o tipo do original
    return TestClient(criar_app(frontend=dist, armazenamento=tmp_path / "dados"), headers={"X-Lingua": "pt"})


def test_toda_a_resposta_leva_os_cabecalhos_de_seguranca(c):
    for caminho in ("/", "/tutorial", "/en/tutorial", "/api/publico", "/health", "/sitemap.xml", "/robots.txt", "/nao-existe", "/assets/index-abc123.js", "/icone.svg", "/api/inexistente"):
        r = c.get(caminho)
        for nome, valor in CABECALHOS_SEGURANCA.items():
            assert r.headers.get(nome) == valor, (caminho, nome)
    assert CABECALHOS_SEGURANCA["X-Frame-Options"] == "SAMEORIGIN" and "geolocation=()" in CABECALHOS_SEGURANCA["Permissions-Policy"]
    assert "autoplay" not in CABECALHOS_SEGURANCA["Permissions-Policy"] and "ads" not in CABECALHOS_SEGURANCA["Permissions-Policy"]          # não se fecha nada que os anúncios usem


def test_a_csp_e_so_de_relatorio_e_cobre_o_que_o_site_carrega(c):
    r = c.get("/")
    assert r.headers["content-security-policy-report-only"] == CSP_RELATORIO
    assert "content-security-policy" not in r.headers                                  # NUNCA a versão que bloqueia (report-only não impede nada)
    for trecho in ("default-src 'self'", "'unsafe-inline'", "googlesyndication.com", "object-src 'none'"):
        assert trecho in CSP_RELATORIO
    assert "report-uri /api/csp-relatorio" in CSP_RELATORIO                              # destino same-origin (rotas.register_csp_violation)


@pytest.mark.parametrize("diretiva,origem", [("img-src", "blob:"), ("connect-src", "https://api.drand.sh"),
                                             ("frame-src", "https://www.youtube-nocookie.com")])
def test_a_csp_nao_conta_como_violacao_o_que_o_proprio_site_faz(diretiva, origem):
    """As pré-visualizações são imagens `blob:` o sorteio vai buscar a semente ao drand (#338) e os artigos do blog abrem o leitor do YouTube (#388): sem isto, cada uso contava como uma violação."""
    diretivas = {nome: valores for nome, *valores in (d.split() for d in CSP_RELATORIO.split(";"))}
    assert origem in diretivas[diretiva] and origem not in diretivas["default-src"] + diretivas["script-src"]


def test_o_hsts_so_vai_com_https_e_sem_subdominios_nem_preload(c):
    assert "strict-transport-security" not in c.get("/").headers                            # http (desenvolvimento): nada
    r = c.get("/", headers={"X-Forwarded-Proto": "https"})                                  # atrás do proxy do Render
    assert r.headers["strict-transport-security"] == HSTS == "max-age=31536000"
    assert "includeSubDomains" not in HSTS and "preload" not in HSTS                        # o domínio onrender.com não é nosso
    assert c.get("/api/publico", headers={"X-Forwarded-Proto": "https"}).headers["strict-transport-security"] == HSTS


@pytest.mark.parametrize("nome", sorted(FICHEIROS))
def test_cada_ficheiro_sai_com_o_tipo_certo_com_e_sem_compressao(c, nome):
    esperado = FICHEIROS[nome]
    for ae in ("identity", "gzip"):
        r = c.get("/" + nome, headers={"Accept-Encoding": ae})
        tipo = r.headers["content-type"].split(";")[0]
        assert r.status_code == 200 and tipo == esperado, (nome, ae, tipo)                  # com `nosniff` um tipo errado impede o browser de usar o ficheiro
        assert r.headers["x-content-type-options"] == "nosniff"


def test_o_python_conhece_os_tipos_que_o_site_serve():
    assert mimetypes.guess_type("pdf.worker.min.mjs")[0] == "text/javascript" and mimetypes.guess_type("a.webmanifest")[0] in ("application/manifest+json", "application/x-web-app-manifest+json")


# ------------------------------------------------------------------ HEAD
@pytest.mark.parametrize("caminho", ["/", "/tutorial", "/en/tutorial", "/rifas-para-escolas", "/sitemap.xml", "/robots.txt", "/assets/index-abc123.js", "/icone.svg", "/health"])
def test_head_responde_como_get_sem_corpo(c, caminho):
    g, h = c.get(caminho, headers={"Accept-Encoding": "identity"}), c.head(caminho, headers={"Accept-Encoding": "identity"})
    assert h.status_code == g.status_code == 200 and h.content == b""
    assert h.headers["content-type"] == g.headers["content-type"] and h.headers.get("content-length") == g.headers.get("content-length")
    assert h.headers["x-content-type-options"] == "nosniff"


def test_head_de_um_caminho_que_nao_existe_e_um_404_a_serio(c):
    assert c.head("/nao-existe").status_code == 404 and c.head("/en/nao-existe").status_code == 404 and c.head("/assets/nao-existe.js").status_code == 404


def test_head_nao_conta_como_pagina_vista_e_get_sim(c):
    m = c.app.state.servico.metricas

    def paginas():
        m.descarregar(tudo=True)
        return m._consultar("SELECT COUNT(*) FROM eventos WHERE tipo = 'pagina'", atualizar=False)[0][0]
    antes = paginas()
    c.head("/tutorial")
    c.head("/")
    assert paginas() == antes
    c.get("/tutorial")
    assert paginas() == antes + 1


def test_a_api_continua_a_recusar_head_menos_o_health(c):
    assert c.head("/api/publico").status_code == 405 and c.head("/health").status_code == 200


def test_os_cabecalhos_nao_estragam_a_pagina_de_administracao(c, monkeypatch):
    monkeypatch.setenv("ADMIN_TOKEN", "palavra-passe-muito-longa-123")
    r = c.get("/admin")
    assert r.headers["cache-control"] == "no-store" and r.headers["x-robots-tag"] == "noindex, nofollow" and r.headers["x-frame-options"] == "SAMEORIGIN"
    assert modulo_app.CABECALHOS_SEGURANCA                                                      # (a política de frames não impede o próprio site de se enquadrar)


# ------------------------------------------------------------------ o sorteio que se põe noutros sites (#512): a única exceção ao `X-Frame-Options`
INCORPORADO = "/sorteio-incorporado"


def _pedir_tal_e_qual(app, metodo: str, caminho: str) -> tuple[int, dict[str, str]]:
    """Um pedido ASGI sem passar por um cliente, que arrumaria o endereço (`..`, `//`, `%2D`) antes de o mandar."""
    partes = []

    async def receber():
        return {"type": "http.request", "body": b"", "more_body": False}

    async def enviar(mensagem):
        partes.append(mensagem)
    scope = {"type": "http", "asgi": {"version": "3.0"}, "http_version": "1.1", "method": metodo, "scheme": "http", "path": unquote(caminho), "raw_path": caminho.encode(),
             "root_path": "", "query_string": b"", "headers": [(b"host", b"testserver")], "client": ("testclient", 1), "server": ("testserver", 80)}
    asyncio.run(app(scope, receber, enviar))
    return partes[0]["status"], {n.decode().lower(): v.decode() for n, v in partes[0]["headers"]}


def test_so_a_pagina_reduzida_do_sorteio_se_pode_mostrar_noutros_sites(c):
    for r in (c.get(INCORPORADO), c.head(INCORPORADO), c.get(f"{INCORPORADO}?lingua=de&de=1&ate=100&n=3&s=abc")):
        assert r.status_code == 200 and "x-frame-options" not in r.headers and "content-security-policy" not in r.headers
        for nome, valor in CABECALHOS_SEGURANCA.items():                                # os outros cabeçalhos ficam todos
            assert nome == "X-Frame-Options" or r.headers.get(nome) == valor, nome
        assert r.headers["x-robots-tag"] == "noindex, nofollow" and "set-cookie" not in r.headers


@pytest.mark.parametrize("caminho", [
    *(f"/{p}{INCORPORADO}" for p in ("en", "pt-br", "pt", "EN", "xx", "api", "admin", "assets")),
    *(f"{INCORPORADO}{fim}" for fim in ("/", "//", "/x", "/admin", "/../admin", "/%2e%2e/admin", "%2F", "%00", "%20", ".html", ";x=1", "%3Flingua=en")),
    "/Sorteio-Incorporado", "/SORTEIO-INCORPORADO", "/" + INCORPORADO, "/." + INCORPORADO, "/%2e" + INCORPORADO, "/sorteio%2Dincorporado", "/%73orteio-incorporado",
    "/x/.." + INCORPORADO, "/sorteio-incorporad%6F",
])
def test_qualquer_outra_forma_do_endereco_continua_bloqueada(c, caminho):
    """O pedido vai tal e qual, como o uvicorn o entrega; um redirecionamento também sai bloqueado."""
    for metodo in ("GET", "HEAD"):
        estado, cabecalhos = _pedir_tal_e_qual(c.app, metodo, caminho)
        assert cabecalhos.get("x-frame-options") == "SAMEORIGIN" and estado in (301, 404, 405), (metodo, caminho, estado)


def test_o_pedido_tal_e_qual_ao_endereco_certo_e_o_unico_sem_o_bloqueio(c):
    estado, cabecalhos = _pedir_tal_e_qual(c.app, "GET", INCORPORADO)
    assert estado == 200 and "x-frame-options" not in cabecalhos


def test_todo_o_resto_do_site_continua_bloqueado(c, monkeypatch):
    monkeypatch.setenv("ADMIN_TOKEN", "palavra-passe-muito-longa-123")
    fixas = [r.path for r in c.app.routes if getattr(r, "methods", None) and "GET" in r.methods and "{" not in r.path]
    linguas = [p for p in (*seo.ROTAS, *seo.SEM_INDICE) for p in (p, seo.caminho_na_lingua(p, "en"))]
    for caminho in (*linguas, *fixas, *("/" + f for f in FICHEIROS), "/admin", "/api/admin/resumo", "/api/v1/docs", "/api/inexistente", "/nao-existe", "/v/abc", "/index.html"):
        for pedido in (caminho, f"{caminho}?lingua=en&caminho={INCORPORADO}"):
            r = c.get(pedido, follow_redirects=False)
            assert r.headers.get("x-frame-options") == "SAMEORIGIN", (pedido, r.status_code)
    r = c.post(INCORPORADO)
    assert r.status_code == 405 and r.headers["x-frame-options"] == "SAMEORIGIN"


def test_um_erro_na_pagina_reduzida_sai_bloqueado(c, monkeypatch, tmp_path):
    def rebenta(*_):
        raise RuntimeError("avaria")
    monkeypatch.setattr(seo, "renderizar_incorporado", rebenta)
    r = c.get(INCORPORADO)
    assert r.status_code == 500 and r.headers["x-frame-options"] == "SAMEORIGIN"
    r = TestClient(criar_app(frontend=tmp_path / "vazio", armazenamento=tmp_path / "outros")).get(INCORPORADO)       # frontend por compilar
    assert r.status_code == 503 and r.headers["x-frame-options"] == "SAMEORIGIN"


def test_a_pagina_reduzida_nao_le_preferencias_nem_traz_ligacoes_anuncios_ou_indexacao(c, monkeypatch):
    monkeypatch.setenv("ADSENSE_CLIENTE", "ca-pub-1234567890123456")
    index = (Path(modulo_app.__file__).parent / "frontend" / "index.html").read_text(encoding="utf-8")
    assert "document.cookie" in index and "localStorage" in index and 'rel="manifest"' in index
    h = seo.renderizar_incorporado(index, "https://exemplo.pt", "de")
    assert '<html lang="de"' in h and "noindex,nofollow" in h and "<title>Ziehung" in h and '<script type="module"' in h
    for fora in ("cookie", "localStorage", "manifest", "googlesyndication", "canonical", "hreflang", 'class="casca"', "<a ", "<!--seo:"):
        assert fora not in h, fora
    assert INCORPORADO not in c.get("/sitemap.xml").text and INCORPORADO not in c.get("/robots.txt").text       # o robô tem de a poder ler para ver o `noindex`
    assert INCORPORADO not in seo.ROTAS and INCORPORADO not in seo.SEM_INDICE
    for lingua, esperada in (("en", "en"), ("pt-br", "pt-br"), ("xx", "pt"), ("", "pt"), ('"><script>', "pt")):                # língua desconhecida: português
        assert c.get(INCORPORADO, params={"lingua": lingua}).headers["content-language"] == i18n.bcp47(esperada)


def test_a_pagina_reduzida_nao_conta_como_pagina_vista(c):
    m = c.app.state.servico.metricas
    c.get(INCORPORADO)
    m.descarregar(tudo=True)
    assert m._consultar("SELECT COUNT(*) FROM eventos WHERE tipo = 'pagina'", atualizar=False)[0][0] == 0


def test_o_caminho_da_pagina_reduzida_e_o_mesmo_no_browser():
    caminhos = (Path(modulo_app.__file__).parent / "frontend" / "src" / "caminhos.ts").read_text(encoding="utf-8")
    assert f'INCORPORADO = "{seo.INCORPORADO.caminho}"' in caminhos and seo.INCORPORADO.caminho == INCORPORADO
