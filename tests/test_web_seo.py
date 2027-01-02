"""SEO: <head> por rota, texto estatico para robos, robots.txt, sitemap.xml, 404 a serio e o que nao deve ser indexado."""
import html
import json
import re
from pathlib import Path
from xml.etree import ElementTree

import pytest

pytest.importorskip("fastapi", reason="a webapp precisa do grupo `web` (uv sync)")
from fastapi.testclient import TestClient
from web import app as modulo_app
from core import galeria, i18n, tutorial
from web import changelog, guias, seo, seo_textos
from web.app import criar_app

INDEX = (
    '<!doctype html><html lang="pt"><head><meta charset="UTF-8" />\n    <!--seo:cabecalho-->\n</head>'
    '<body><noscript>JS</noscript><div id="raiz"><!--seo:corpo--></div><script type="module" src="/assets/a.js"></script></body></html>'
)
URL = "https://rifas.exemplo.pt"


@pytest.fixture(autouse=True)
def sem_url_do_ambiente(monkeypatch):
    for nome in ("PUBLIC_URL", "RENDER_EXTERNAL_URL"):
        monkeypatch.delenv(nome, raising=False)


@pytest.fixture
def cliente(tmp_path):
    dist = tmp_path / "dist"
    (dist / "assets").mkdir(parents=True)
    (dist / "index.html").write_text(INDEX, encoding="utf-8")
    (dist / "assets" / "a.js").write_text("1", encoding="utf-8")
    return TestClient(criar_app(frontend=dist, armazenamento=tmp_path / "dados"))


@pytest.fixture
def publico(cliente, monkeypatch):
    monkeypatch.setenv("PUBLIC_URL", URL)
    monkeypatch.setenv("CONTACTO_EMAIL", "ola@exemplo.pt")        # sem e-mail o /contacto não se indexa (#354, test_web_paginas)
    return cliente


def _meta(html: str, atributo: str, nome: str) -> str:
    m = re.search(rf'<meta {atributo}="{re.escape(nome)}" content="([^"]*)"', html)
    assert m, f"falta <meta {atributo}={nome}>"
    return m.group(1)


@pytest.mark.parametrize("caminho", list(seo.ROTAS))
def test_cada_pagina_tem_titulo_descricao_canonico_og_e_um_h1(publico, caminho):
    r = publico.get(caminho)
    assert r.status_code == 200 and "text/html" in r.headers["content-type"]
    h = r.text
    titulo = re.search(r"<title>([^<]+)</title>", h).group(1)
    descricao = _meta(h, "name", "description")
    assert 10 <= len(titulo) <= 65, (caminho, len(titulo))
    assert 60 <= len(descricao) <= 160, (caminho, len(descricao))
    esperado = f"{URL}/" if caminho == "/" else f"{URL}{caminho}"
    assert f'<link rel="canonical" href="{esperado}" />' in h
    assert _meta(h, "property", "og:url") == esperado
    assert _meta(h, "property", "og:title") == titulo and _meta(h, "property", "og:description") == descricao
    assert _meta(h, "property", "og:image") == f"{URL}/landing/partilha-pt.jpg"
    assert _meta(h, "name", "twitter:card") == "summary_large_image"
    assert "index,follow" in _meta(h, "name", "robots")
    assert h.count("<title>") == 1 and h.count('rel="canonical"') == 1             # nada duplicado
    corpo = h.split('<div id="raiz">')[1].split("</div><script")[0]
    assert corpo.count("<h1>") == 1 and "seo-estatico" in corpo
    assert "<!--seo:" not in h


CODIGO_GOOGLE = "aB3_dE-fG7hI9jK1lM2nO4pQ6rS8tU0vW"


def test_verificacao_do_google_so_na_pagina_inicial_e_so_se_definida(publico, monkeypatch):
    monkeypatch.delenv("GOOGLE_VERIFICACAO", raising=False)
    assert "google-site-verification" not in publico.get("/").text
    monkeypatch.setenv("GOOGLE_VERIFICACAO", CODIGO_GOOGLE)
    for caminho in ("/", "/en"):
        h = publico.get(caminho).text
        assert _meta(h, "name", "google-site-verification") == CODIGO_GOOGLE
        assert h.count("google-site-verification") == 1
    assert "google-site-verification" not in publico.get("/tutorial").text


@pytest.mark.parametrize("valor", ['curto', 'x" /><script>alert(1)</script>' + "a" * 30, "tem espacos " * 4, "a" * 200])
def test_verificacao_do_google_invalida_e_ignorada(publico, monkeypatch, valor):
    monkeypatch.setenv("GOOGLE_VERIFICACAO", valor)
    assert "google-site-verification" not in publico.get("/").text


CODIGO_YANDEX = "d3d9014f83f32d2a"


def test_verificacao_do_yandex_so_na_pagina_inicial_e_so_se_definida(publico, monkeypatch):
    monkeypatch.delenv("YANDEX_VERIFICACAO", raising=False)
    assert "yandex-verification" not in publico.get("/").text
    monkeypatch.setenv("YANDEX_VERIFICACAO", CODIGO_YANDEX)
    for caminho in ("/", "/en"):
        h = publico.get(caminho).text
        assert _meta(h, "name", "yandex-verification") == CODIGO_YANDEX
        assert h.count("yandex-verification") == 1
    assert "yandex-verification" not in publico.get("/tutorial").text


@pytest.mark.parametrize("valor", ['curto', 'x" /><script>alert(1)</script>' + "a" * 30, "tem espacos " * 4, "a" * 200])
def test_verificacao_do_yandex_invalida_e_ignorada(publico, monkeypatch, valor):
    monkeypatch.setenv("YANDEX_VERIFICACAO", valor)
    assert "yandex-verification" not in publico.get("/").text


def test_a_pagina_inicial_tem_dados_estruturados_validos(publico):
    h = publico.get("/").text
    blocos = re.findall(r'<script type="application/ld\+json">(.*?)</script>', h)
    assert len(blocos) == 1
    d = json.loads(blocos[0])
    assert d["@context"] == "https://schema.org"
    grafo = {bloco["@type"]: bloco for bloco in d["@graph"]}
    assert set(grafo) == {"WebApplication", "Organization", "WebSite"}
    app_ = grafo["WebApplication"]
    assert app_["url"] == f"{URL}/criar" and app_["offers"]["price"] == "0"
    assert app_["offers"]["availability"] == "https://schema.org/InStock" and app_["offers"]["url"] == f"{URL}/criar"
    assert app_["mainEntityOfPage"] == f"{URL}/criar"
    assert app_["publisher"] == {"@id": f"{URL}/#organizacao"} and app_["isPartOf"] == {"@id": f"{URL}/#website"}
    assert len(app_["inLanguage"]) == len(i18n.LINGUAS) and app_["image"] == f"{URL}/landing/partilha-pt.jpg"
    org = grafo["Organization"]
    assert org["name"] == "Gerador de Rifas" and org["url"] == f"{URL}/" and org["logo"] == f"{URL}/icone-512.png"
    assert org["@id"] == f"{URL}/#organizacao"
    assert "aggregateRating" not in app_ and "review" not in app_
    site = grafo["WebSite"]
    assert site["url"] == f"{URL}/" and "potentialAction" not in site
    assert site["@id"] == f"{URL}/#website" and site["publisher"] == {"@id": f"{URL}/#organizacao"}
    for caminho in ("/sorteio", "/editor", "/termos", "/privacidade", "/contacto"):
        assert "ld+json" not in publico.get(caminho).text
    for caminho in ("/tutorial", "/video", "/sobre"):                        # so BreadcrumbList + WebPage (issue #219) e os dois nos
        h = publico.get(caminho).text                                        # que a WebPage refere (issue #323): sem outros tipos
        blocos = [json.loads(x) for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h)]
        proprios = {"VideoObject"} if caminho == "/video" else set()      # issue #322
        assert {n["@type"] for b in blocos for n in b.get("@graph", [b])} <= {"BreadcrumbList", "WebPage", "Organization", "WebSite"} | proprios


def test_o_tutorial_leva_o_texto_real_de_todos_os_topicos(publico):
    h = publico.get("/tutorial").text
    assert h.count("<section><h2>") == len(tutorial.lista_de_topicos("web")) == 8 + len(tutorial.funcionalidades("web")) and "{" not in h.split('<div id="raiz">')[1].split("<script")[0]


def test_robots_txt(publico):
    r = publico.get("/robots.txt")
    assert r.status_code == 200 and r.headers["content-type"].startswith("text/plain")
    linhas = r.text.splitlines()
    assert "User-agent: *" in linhas and "Disallow: /api/" in linhas and "Disallow: /admin" in linhas
    assert f"Sitemap: {URL}/sitemap.xml" in linhas
    assert not any(l.strip() == "Disallow: /" or "/assets" in l for l in linhas)   # os robos precisam do JS e do CSS


def test_robots_txt_deixa_entrar_nas_rotas_que_o_react_precisa_e_na_doc_da_api_publica(publico):
    # dentro de /api/ (que fica bloqueado): o que o proprio site pede ao reescrever a pagina com JS, e a doc da API v1
    # (RFC 9309: a regra Allow mais longa ganha a Disallow: /api/, por isso continuam acessiveis a quem respeita o robots.txt)
    linhas = publico.get("/robots.txt").text.splitlines()
    for rota in ("/api/linguas", "/api/textos/", "/api/guia/", "/api/guias", "/api/faq", "/api/v1/docs", "/api/v1/openapi.json"):
        assert f"Allow: {rota}" in linhas, rota


def test_sitemap_so_tem_as_paginas_publicas(publico):
    r = publico.get("/sitemap.xml")
    assert r.status_code == 200 and r.headers["content-type"].startswith("application/xml")
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    urls = [e.text for e in ElementTree.fromstring(r.text).findall("s:url/s:loc", ns)]
    paginas = ["/", "/criar", "/tutorial", "/video", "/sobre", "/api-publica", "/sorteio", "/editor", "/modelos-de-rifa", "/calculadora-de-rifa", "/calendario-de-atividades", "/cartaz", "/cartela-de-rifa", "/quadro-de-numeros", "/mapa-de-mesas", "/crachas-e-certificados", "/folhas-de-organizacao", "/cartoes-de-bingo", "/como-fazer", "/rifas-para-escolas", "/rifas-para-associacoes", "/rifas-para-clubes", "/rifas-para-bombeiros", "/rifas-para-festas", "/rifas-para-igrejas", "/precario", "/como-fazer-o-precario-de-uma-festa", "/como-numerar-bilhetes-de-rifa", "/sorteio-de-rifa-verificavel", "/quantos-bilhetes-de-rifa-fazer", "/exemplo-de-rifa-resolvido", "/rifa-ou-outra-forma-de-angariar-fundos", "/rifas-para-graficas", "/glossario-de-rifas", "/perguntas-frequentes", "/termos", "/privacidade", "/contacto", "/changelog", "/blog", "/como-usar-o-gerador-de-rifas", "/desenhar-rifa-sem-programas", "/modelos-de-rifa-sem-canva", "/numerar-milhares-de-rifas", "/rifas-com-logotipo-e-cores", "/calcular-o-preco-da-rifa", "/rifas-com-codigo-qr", "/sorteio-de-rifa-sem-suspeitas", "/gerador-de-rifas-sem-conta"]
    assert urls[::len(i18n.LINGUAS)] == [f"{URL}{c}" for c in paginas]                    # por pagina: primeiro o portugues (sem prefixo), depois as outras com prefixo (ver test_web_seo_linguas.py)
    assert len(urls) == 49 * len(i18n.LINGUAS) and len(set(urls)) == len(urls)  # issue #518: +1, /mapa-de-mesas; issue #515: +1, /folhas-de-organizacao; issue #513: +1, /cartoes-de-bingo; issue #502: +1, /quadro-de-numeros; issue #514: +1, /crachas-e-certificados; issue #356: +1, /rifas-para-graficas; issue #371: +1, /cartela-de-rifa; issue #242: +1, /api-publica; #313: +1, /modelos-de-rifa; #198: +10, o blog e os seus artigos


def test_sitemap_tem_lastmod_da_versao_atual(publico):
    r = publico.get("/sitemap.xml")
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    raiz = ElementTree.fromstring(r.text)
    datas = {e.text for e in raiz.findall("s:url/s:lastmod", ns)}
    assert datas == {changelog.entradas("pt")[0].data}                # a data da versao atual (CHANGELOG.md), igual em todas as paginas
    assert re.fullmatch(r"\d{4}-\d{2}-\d{2}", datas.pop())
    for url in raiz.findall("s:url", ns):                             # <lastmod> logo depois de <loc>, antes das alternativas de lingua
        filhos = [e.tag.split("}")[-1] for e in url]
        assert filhos[:2] == ["loc", "lastmod"]


def test_sitemap_usa_a_data_do_guia_quando_o_deploy_a_gerou(publico, tmp_path, monkeypatch):
    """`deploy.yml` escreve `guia_datas.json` (ultimo commit de cada ficheiro em `web/guias/`) antes do `docker build`; sem ele
    (como aqui, por omissao) todas as paginas usam a data global, ver `test_sitemap_tem_lastmod_da_versao_atual`."""
    alvo = tmp_path / "guia_datas.json"
    alvo.write_text(json.dumps({"escolas": "2026-01-15", "numerar": "nao-e-uma-data"}), encoding="utf-8")
    monkeypatch.setattr(seo, "GUIDE_DATES_PATH", alvo)
    r = publico.get("/sitemap.xml")
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    raiz = ElementTree.fromstring(r.text)
    por_loc = {e.find("s:loc", ns).text: e.find("s:lastmod", ns).text for e in raiz.findall("s:url", ns)}
    global_ = changelog.entradas("pt")[0].data
    assert por_loc[f"{URL}{guias.CAMINHOS['escolas']}"] == "2026-01-15"                 # data valida do ficheiro: usa-se
    assert por_loc[f"{URL}{guias.CAMINHOS['numerar']}"] == global_                      # data invalida no ficheiro: cai para a global
    assert por_loc[f"{URL}{guias.CAMINHOS['associacoes']}"] == global_                  # sem entrada no ficheiro: cai para a global
    assert por_loc[f"{URL}/"] == global_                                                # pagina sem ficheiro proprio: sempre a global


def test_llms_txt(publico):
    r = publico.get("/llms.txt")
    assert r.status_code == 200 and r.headers["content-type"].startswith("text/plain")
    assert f"{URL}/como-fazer" in r.text and f"{URL}/api/v1/docs" in r.text
    for caminho in ("/sorteio", "/editor", "/precario", "/calculadora-de-rifa", "/calendario-de-atividades", "/cartela-de-rifa", "/quadro-de-numeros", "/mapa-de-mesas", "/cartoes-de-bingo"):
        assert f"{URL}{caminho}" in r.text
    for caminho in ("/criar)", "/cartaz", "/modelos-de-rifa", "/perguntas-frequentes", "/glossario-de-rifas"):          # issue #283
        assert f"{URL}{caminho}" in r.text
    for nome in ("numerar", "sorteio", "quantos", "precario", "comparacao", "graficas"):
        assert f"{URL}{guias.CAMINHOS[nome]}" in r.text
    assert f"{len(i18n.LINGUAS)} languages" in r.text and f"{len(galeria.DESENHOS)} printable" in r.text


@pytest.mark.parametrize("lg", list(i18n.LINGUAS))
def test_uma_so_contagem_de_linguas_na_pagina_inicial_no_sobre_e_na_faq(publico, lg):
    """#283: o numero sai sempre de `i18n.LINGUAS` (o portugues do Brasil conta), e o de desenhos nunca se escreve no /sobre."""
    for chave in ("web_lp_destaque_linguas_t", "web_sobre_corpo"):
        assert "{n_linguas}" in i18n.TEXTOS[lg][chave] and "22" not in i18n.TEXTOS[lg][chave], chave
    assert "24" not in i18n.TEXTOS[lg]["web_sobre_corpo"]
    total = str(len(i18n.LINGUAS))
    assert i18n.traduzir("web_lp_destaque_linguas_t", lg, n_linguas=total) in publico.get(seo.caminho_na_lingua("/", lg)).text
    for caminho in ("/sobre", "/perguntas-frequentes"):
        corpo = publico.get(seo.caminho_na_lingua(caminho, lg)).text.split('<div class="seo-estatico">')[1]
        assert re.search(rf"(?<!\d){total}(?!\d)", corpo) and "{n_linguas}" not in corpo, caminho


def test_os_textos_que_dizem_quantos_desenhos_ha_dizem_os_que_ha():
    for lg, textos in i18n.TEXTOS.items():
        for texto in (textos["web_modelos_intro"], textos["tut_f_galeria_b"], seo_textos.CHAVES["d_modelos"][lg]):
            assert str(len(galeria.DESENHOS)) in texto, lg


def test_a_frase_dos_alunos_so_esta_no_guia_das_escolas():
    escolas = guias.guia("escolas", "pt")["fim"]
    assert "alunos" in escolas
    for nome in ("numerar", "quantos", "sorteio", "precario", "comparacao", "graficas"):
        for lg in i18n.LINGUAS:
            assert guias.guia(nome, lg)["fim"] != guias.guia("escolas", lg)["fim"], (nome, lg)
        assert guias.guia(nome, "pt")["fim"] == "O serviço é gratuito, sem registo, e não guarda os seus ficheiros. Pode começar agora mesmo."


def test_agents_md(publico):
    r = publico.get("/agents.md")
    assert r.status_code == 200 and r.headers["content-type"].startswith("text/plain")
    assert f"{URL}/api/v1/docs" in r.text and "X-API-Key" in r.text and "429" in r.text
    # issues #321: o contacto, o pedido de chave, os tipos aceites, a galeria e a relacao com o robots.txt
    assert f"{URL}/contacto" in r.text and "/sobre" not in r.text and "gallery" not in r.text.lower()
    assert f"POST {URL}/api/v1/signup" in r.text and "no self-serve" not in r.text
    assert f"POST {URL}/api/v1/signup/claim" in r.text and "claim_secret" in r.text and "not returned by the API" not in r.text
    linhas = r.text.splitlines()
    assert next(x for x in linhas if "<id>/template" in x).endswith("(binary PDF only)")
    assert "PDF" in next(x for x in linhas if "<id>/digits" in x)
    assert "crawlers" in r.text and "does not forbid calls made with an API key" in r.text


def test_rotas_desconhecidas_sao_404_a_serio_e_nao_se_indexam(publico):
    for caminho in ("/nao-existe", "/tutorial/x", "/admin/x", "/index.php"):
        r = publico.get(caminho)
        assert r.status_code == 404, caminho
        assert "noindex" in _meta(r.text, "name", "robots") and 'rel="canonical"' not in r.text


def test_barra_final_redireciona_e_index_html_e_a_pagina_inicial(publico):
    r = publico.get("/tutorial/", follow_redirects=False)
    assert r.status_code == 301 and r.headers["location"] == "/tutorial"
    r = publico.get("/index.html")
    assert r.status_code == 200 and f'<link rel="canonical" href="{URL}/" />' in r.text
    assert publico.get("/tutorial?p=3").status_code == 200                           # a query nao conta


def test_a_api_nao_se_indexa(publico):
    assert publico.get("/api/linguas").headers["x-robots-tag"] == "noindex, nofollow"
    assert publico.get("/health").headers["x-robots-tag"] == "noindex, nofollow"
    assert "x-robots-tag" not in publico.get("/tutorial").headers


def test_o_canonico_nao_se_deixa_envenenar_pelo_cabecalho_host(publico):
    h = publico.get("/", headers={"Host": "evil.example", "X-Forwarded-Host": "evil.example"}).text
    assert "evil.example" not in h and f'href="{URL}/"' in h


def test_sem_url_configurado_usa_o_do_pedido(cliente):
    h = cliente.get("/").text
    assert 'rel="canonical" href="http://testserver/"' in h


def test_render_external_url_serve_de_reserva(cliente, monkeypatch):
    monkeypatch.setenv("RENDER_EXTERNAL_URL", "https://gerador-rifas.onrender.com/")
    assert 'href="https://gerador-rifas.onrender.com/"' in cliente.get("/").text
    monkeypatch.setenv("PUBLIC_URL", URL)                                          # PUBLIC_URL ganha
    assert f'href="{URL}/"' in cliente.get("/").text


@pytest.mark.parametrize("valor", ["javascript:alert(1)", "ftp://x", "https://a b", "https://x/<script>", ""])
def test_url_publico_invalido_e_ignorado(cliente, monkeypatch, valor):
    monkeypatch.setenv("PUBLIC_URL", valor)
    assert "http://testserver/" in cliente.get("/").text


def test_o_html_nao_se_deixa_injetar_pelo_titulo_nem_pelo_url(publico):
    h = seo.renderizar(INDEX, seo.Pagina("/x", "d_inicio", lambda lg: "<h1>x</h1>", titulo_fixo='a"><script>alert(1)</script>'), 'https://a"b')
    assert "<script>alert" not in h and "&quot;&gt;&lt;script&gt;" in h


def test_o_index_real_tem_os_marcadores():
    """O frontend de verdade (`src/web/frontend/index.html`) tem de ter os dois marcadores que o servidor preenche."""
    fonte = Path(modulo_app.__file__).parent / "frontend" / "index.html"
    html = fonte.read_text(encoding="utf-8")
    assert seo.MARCADOR_CABECALHO in html and seo.MARCADOR_CORPO in html and "<title>" not in html


def test_o_aviso_sem_javascript_sai_na_lingua_da_pagina(publico, monkeypatch):
    def aviso(caminho):
        return re.search(r"<noscript>(.*?)</noscript>", publico.get(caminho).text, re.S)[1]
    assert aviso("/criar") == "<p>O Gerador de Rifas precisa de JavaScript. Ative-o no browser para criar as suas rifas.</p>"
    assert aviso("/de/criar") == "<p>Tombola-Generator benötigt JavaScript. Aktivieren Sie es im Browser, um Ihre Lose zu erstellen.</p>"
    assert len({aviso(seo.caminho_na_lingua("/criar", lg)) for lg in i18n.LINGUAS}) == len(i18n.LINGUAS)
    monkeypatch.setattr(seo, "_app_name", lambda lg: "<b>x</b>")
    assert "<b>" not in aviso("/de/criar") and "&lt;b&gt;" in aviso("/de/criar")          # escapado, como o resto


def test_a_pagina_inicial_liga_aos_guias_em_todas_as_linguas(cliente):
    """Os guias saíram do rodapé (vivem num menu do cabeçalho): o HTML estático da página inicial é o que os liga para os robôs."""
    for lg in i18n.LINGUAS:
        caminho = "/" if lg == "pt" else f"/{lg}/"
        html = cliente.get(caminho).text
        for destino in ("escolas", "associacoes", "clubes", "bombeiros", "festas", "igrejas", "numerar", "sorteio", "quantos", "precario", "exemplo"):
            caminho_guia = guias.CAMINHOS[destino]
            esperado = caminho_guia if lg == "pt" else f"/{lg}{caminho_guia}"
            assert f'href="{esperado}"' in html, (lg, destino)


def test_a_pagina_inicial_liga_tambem_ao_indice_dos_guias(cliente):
    """`/como-fazer` (o índice) não é só um guia: sem esta ligação não tinha nenhuma entrada a partir da página inicial."""
    assert 'href="/como-fazer"' in cliente.get("/").text
    assert 'href="/en/como-fazer"' in cliente.get("/en/").text


def test_os_guias_de_sorteio_e_precario_ligam_a_sua_propria_ferramenta(cliente):
    """Ao contrário dos outros guias (por público, que ligam à ferramenta «/criar»), estes dois guias são por TEMA e têm a sua própria página."""
    sorteio = cliente.get(guias.CAMINHOS["sorteio"]).text
    assert 'href="/sorteio"' in sorteio
    precario = cliente.get(guias.CAMINHOS["precario"]).text
    assert 'href="/precario"' in precario
    escolas = cliente.get(guias.CAMINHOS["escolas"]).text
    assert 'href="/criar"' in escolas


# ------------------------------------------------------------------ o índice de guias, as ligações entre guias e as migalhas de pão
def test_o_indice_lista_todos_os_guias_e_cada_guia_liga_aos_outros_e_ao_indice(cliente, publico):
    from web import guias

    indice = cliente.get("/como-fazer").text
    for nome in guias.NOMES:
        assert f'href="{guias.CAMINHOS[nome]}"' in indice
    assert "<h1>Como fazer uma rifa: guias passo a passo</h1>" in indice and f'<link rel="canonical" href="{URL}/como-fazer" />' in indice
    en = cliente.get("/en/como-fazer").text
    assert 'href="/en/rifas-para-escolas"' in en and "<h1>How to run a raffle: step-by-step guides</h1>" in en
    escolas = cliente.get("/rifas-para-escolas").text
    assert "<h2>Outros guias</h2>" in escolas and 'href="/como-fazer"' in escolas
    assert 'href="/rifas-para-clubes"' in escolas and 'href="/rifas-para-escolas"' not in escolas.split("<h2>Outros guias</h2>")[1]       # liga aos outros, nunca a si próprio


def test_as_migalhas_de_pao_dos_guias_e_do_indice():
    import json
    import re

    def migalhas(html):
        m = [json.loads(x) for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)]
        return next(x for x in m if x["@type"] == "BreadcrumbList")

    from web import seo
    base = "https://rifas.exemplo.pt"
    html_base = '<!doctype html><html lang="pt"><head><!--seo:cabecalho--></head><body><div id="raiz"><!--seo:corpo--></div></body></html>'
    guia = migalhas(seo.renderizar(html_base, seo.ROTAS["/rifas-para-escolas"], base, "pt"))
    assert [i["name"] for i in guia["itemListElement"]] == ["Gerador de Rifas", "Como fazer uma rifa: guias passo a passo", "Como fazer uma rifa para a escola"]
    assert [i["item"] for i in guia["itemListElement"]] == [f"{base}/", f"{base}/como-fazer", f"{base}/rifas-para-escolas"] and [i["position"] for i in guia["itemListElement"]] == [1, 2, 3]
    en = migalhas(seo.renderizar(html_base, seo.ROTAS["/rifas-para-escolas"], base, "en"))
    assert en["itemListElement"][2]["item"] == f"{base}/en/rifas-para-escolas"
    assert len(migalhas(seo.renderizar(html_base, seo.ROTAS["/como-fazer"], base, "pt"))["itemListElement"]) == 2
    tut = migalhas(seo.renderizar(html_base, seo.ROTAS["/tutorial"], base, "pt"))                 # issue #219: pagina de 1 nivel
    assert [i["name"] for i in tut["itemListElement"]] == ["Gerador de Rifas", "Tutorial"] and len(tut["itemListElement"]) == 2


# ------------------------------------------------------------------ Article (D1) e Organization (D2)
def _grafo(html):
    blocos = [json.loads(x) for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)]
    return next(b for b in blocos if "@graph" in b and any(n.get("@type") == "Article" for n in b["@graph"]))


def test_os_guias_tem_article_nunca_howto(publico, monkeypatch, tmp_path):
    monkeypatch.setattr(seo, "GUIDE_DATES_PATH", tmp_path / "sem-guia_datas.json")   # sem o ficheiro gerado no deploy
    base = URL
    h = publico.get("/rifas-para-escolas").text
    grafo = _grafo(h)
    artigo = next(n for n in grafo["@graph"] if n["@type"] == "Article")
    org = next(n for n in grafo["@graph"] if n["@type"] == "Organization")
    assert artigo["headline"] == "Como fazer uma rifa para a escola"
    assert artigo["url"] == f"{base}/rifas-para-escolas" and artigo["mainEntityOfPage"] == artigo["url"]
    assert artigo["inLanguage"] == "pt" and artigo["image"] == f"{base}/landing/partilha-pt.jpg"
    assert artigo["publisher"] == {"@id": f"{base}/#organizacao"} and org["@id"] == f"{base}/#organizacao"
    assert artigo["datePublished"] == guias.DATAS_CRIACAO["escolas"]
    assert artigo["dateModified"] == guias.DATAS_MODIFICACAO["escolas"]
    for caminho in seo.ROTAS:
        assert "HowTo" not in publico.get(caminho).text, caminho               # tipo descontinuado: nunca usar


def test_os_guias_sem_article_fora_das_paginas_de_guia(publico):
    assert '"@type":"Article"' not in publico.get("/tutorial").text
    assert '"@type":"Article"' not in publico.get("/").text


def test_todos_os_guias_tem_data_de_criacao_honesta_no_ficheiro():
    assert set(guias.DATAS_CRIACAO) == set(guias.CAMINHOS), "guia novo: acrescenta a data do commit que o cria a guias.DATAS_CRIACAO"
    for nome, data in guias.DATAS_CRIACAO.items():
        assert re.fullmatch(r"\d{4}-\d{2}-\d{2}", data), (nome, data)


def test_todos_os_guias_tem_data_de_modificacao_honesta_no_ficheiro():
    assert set(guias.DATAS_MODIFICACAO) == set(guias.CAMINHOS), "guia novo: acrescenta a data do ultimo commit a guias.DATAS_MODIFICACAO"
    for nome, data in guias.DATAS_MODIFICACAO.items():
        assert re.fullmatch(r"\d{4}-\d{2}-\d{2}", data), (nome, data)
        assert data >= guias.DATAS_CRIACAO[nome], (nome, data)


def test_o_dateModified_usa_o_ficheiro_gerado_no_deploy_quando_existe(publico, monkeypatch, tmp_path):
    caminho = tmp_path / "guia_datas.json"
    caminho.write_text(json.dumps({"escolas": "2099-01-02"}), encoding="utf-8")
    monkeypatch.setattr(seo, "GUIDE_DATES_PATH", caminho)
    artigo = next(n for n in _grafo(publico.get("/rifas-para-escolas").text)["@graph"] if n["@type"] == "Article")
    assert artigo["dateModified"] == "2099-01-02"


def test_o_dateModified_ignora_uma_data_sem_formato_iso_no_ficheiro_gerado(publico, monkeypatch, tmp_path):
    caminho = tmp_path / "guia_datas.json"
    caminho.write_text(json.dumps({"escolas": "lixo"}), encoding="utf-8")
    monkeypatch.setattr(seo, "GUIDE_DATES_PATH", caminho)
    artigo = next(n for n in _grafo(publico.get("/rifas-para-escolas").text)["@graph"] if n["@type"] == "Article")
    assert artigo["dateModified"] == guias.DATAS_MODIFICACAO["escolas"]


def test_o_autor_do_artigo_so_aparece_com_responsavel_configurado(publico, monkeypatch):
    monkeypatch.delenv("RESPONSAVEL", raising=False)
    artigo = next(n for n in _grafo(publico.get("/rifas-para-escolas").text)["@graph"] if n["@type"] == "Article")
    assert "author" not in artigo
    monkeypatch.setenv("RESPONSAVEL", "Ana Silva")
    artigo = next(n for n in _grafo(publico.get("/rifas-para-escolas").text)["@graph"] if n["@type"] == "Article")
    assert artigo["author"] == {"@type": "Person", "@id": f"{URL}/#fundador", "name": "Ana Silva", "jobTitle": "Founder",
                                 "sameAs": ["https://github.com/AndreNogueira/", "https://www.linkedin.com/in/andr%C3%A9-nogueira-b4b91a9a/"]}


def test_a_organizacao_tem_sameas_e_so_tem_founder_e_contactpoint_configurados(publico, monkeypatch):
    monkeypatch.delenv("RESPONSAVEL", raising=False)
    monkeypatch.delenv("CONTACTO_EMAIL", raising=False)
    h = publico.get("/").text
    blocos = re.findall(r'<script type="application/ld\+json">(.*?)</script>', h)
    org = next(json.loads(x)["@graph"] for x in blocos if '"@type":"WebApplication"' in x)
    org = next(n for n in org if n["@type"] == "Organization")
    assert org["sameAs"] == ["https://github.com/AndreNogueira/gerador-rifas-windows", "https://www.youtube.com/@RaffleTicketMaker"]
    assert "founder" not in org and "contactPoint" not in org
    monkeypatch.setenv("RESPONSAVEL", "Ana Silva")
    monkeypatch.setenv("CONTACTO_EMAIL", "ola@exemplo.pt")
    org = next(json.loads(x)["@graph"] for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', publico.get("/").text) if '"@type":"WebApplication"' in x)
    org = next(n for n in org if n["@type"] == "Organization")
    assert org["founder"] == {"@type": "Person", "@id": f"{URL}/#fundador", "name": "Ana Silva", "jobTitle": "Founder",
                               "sameAs": ["https://github.com/AndreNogueira/", "https://www.linkedin.com/in/andr%C3%A9-nogueira-b4b91a9a/"]}
    assert org["contactPoint"] == {"@type": "ContactPoint", "email": "ola@exemplo.pt", "contactType": "customer support"}


def test_a_api_dos_guias_devolve_titulo_e_resumo_na_lingua(cliente):
    pt = cliente.get("/api/guias", headers={"X-Lingua": "pt"}).json()["guias"]
    assert [g["nome"] for g in pt] == ["escolas", "associacoes", "clubes", "bombeiros", "festas", "igrejas", "numerar", "sorteio", "quantos", "precario", "exemplo", "comparacao", "graficas"] and pt[0]["caminho"] == "/rifas-para-escolas"
    assert pt[0]["titulo"] == "Como fazer uma rifa para a escola" and pt[0]["resumo"].endswith(".") and len(pt[0]["resumo"]) <= 175
    assert cliente.get("/api/guias", headers={"X-Lingua": "en"}).json()["guias"][0]["titulo"] == "How to run a raffle for your school"


def test_o_titulo_pt_br_das_festas_fala_da_mesma_festa_que_o_h1(publico):
    """Issue #316: o título prometia «festa junina» e a página fala da festa de bairro."""
    pt_br = publico.get("/pt-br/rifas-para-festas").text
    titulo = re.search(r"<title>([^<]+)</title>", pt_br).group(1)
    h1 = re.search(r"<h1>([^<]+)</h1>", pt_br).group(1)
    assert "junina" not in pt_br.lower() and "bairro" in titulo and "bairro" in h1
    assert titulo != re.search(r"<title>([^<]+)</title>", publico.get("/rifas-para-festas").text).group(1)        # issue #220


def _o_robo_pode(robots: str, caminho: str) -> bool:
    """RFC 9309: de entre as regras cujo prefixo casa, ganha a mais comprida; em empate, `Allow`."""
    regras = [l.split(": ", 1) for l in robots.splitlines() if l.startswith(("Allow: ", "Disallow: "))]
    casam = [(len(prefixo), tipo == "Allow") for tipo, prefixo in regras if caminho.startswith(prefixo)]
    return max(casam)[1] if casam else True


def test_robots_txt_abre_o_que_as_paginas_pedem_para_se_desenhar_e_nada_de_sessoes(publico):
    """Issue #317: sem estes pedidos o `/precario`, o `/tutorial` e os textos legais ficavam vazios para quem respeita o robots.txt."""
    robots = publico.get("/robots.txt").text
    for caminho in ("/api/tutorial", "/api/tutorial/recorte/pt/vazio/topo.png", "/api/pagina/termos", "/api/changelog",
                    "/api/precario/catalogo?mes=12", "/api/cartaz/catalogo", "/api/titulos", "/api/publico", "/api/linguas",
                    "/api/textos/pt", "/api/guia/escolas", "/api/guias", "/api/glossario", "/api/faq"):
        assert _o_robo_pode(robots, caminho), caminho
    for caminho in ("/api/sessoes", "/api/sessoes/abc", "/api/sessoes/abc/previa.pdf", "/api/admin/estado", "/api/admin/entrar",
                    "/api/precario/previa.png", "/api/precario/pdf", "/api/precario/partilha/abc", "/api/cartaz/previa.png",
                    "/api/galeria/previa.png", "/api/vales/previa.png", "/api/comentarios", "/api/guardados/codigo/abc", "/admin", "/v/abc"):
        assert not _o_robo_pode(robots, caminho), caminho


# ------------------------------------------------------------------ issue #319: o que o PR #184 mudou nos guias e no /sobre
def test_os_guias_mostram_o_autor_e_a_data_dos_dados_estruturados(publico, monkeypatch):
    monkeypatch.setenv("RESPONSAVEL", "Ana Silva")
    for nome in guias.CAMINHOS:
        for prefixo, lg in (("", "pt"), ("/de", "de")):
            h = publico.get(f"{prefixo}{guias.CAMINHOS[nome]}").text
            artigo = next(n for n in _grafo(h)["@graph"] if n["@type"] == "Article")
            corpo = h.split('<div id="raiz">')[1]
            data = artigo["dateModified"]
            assert f'<time datetime="{data}">{i18n.traduzir("web_guia_atualizado", lg, data=data)}</time>' in corpo, (nome, lg)
            assert i18n.traduzir("web_guia_por", lg, nome=artigo["author"]["name"]) in corpo, (nome, lg)
            api = publico.get(f"/api/guia/{nome}", headers={"X-Lingua": lg}).json()
            assert api["data_modificacao"] == data, (nome, lg)


def test_sem_responsavel_o_guia_mostra_a_data_mas_nao_o_autor(publico, monkeypatch):
    monkeypatch.delenv("RESPONSAVEL", raising=False)
    corpo = publico.get("/rifas-para-escolas").text.split('<div id="raiz">')[1]
    assert "<time datetime=" in corpo and ">Por " not in corpo


def test_o_guia_das_escolas_tem_resumo_e_o_limite_aparece_em_todas_as_linguas(publico):
    for lg in i18n.LINGUAS:
        prefixo = "" if lg == "pt" else f"/{lg}"
        frase = seo.limit_sentence(lg)
        assert frase and len(frase) < 450 and re.search(r"30[\s,.]?000|3万|3만", frase), (lg, frase)
        g = guias.guia("escolas", lg)
        escolas = publico.get(f"{prefixo}/rifas-para-escolas").text
        assert seo.html.escape(" · ".join(p["titulo"] for p in g["passos"])) in escolas, lg
        for caminho in ("/rifas-para-escolas", "/rifas-para-associacoes", "/como-fazer"):
            assert seo.html.escape(frase) in publico.get(f"{prefixo}{caminho}").text, (lg, caminho)
        assert seo.html.escape(frase) not in publico.get(f"{prefixo}/rifas-para-clubes").text, lg
        assert publico.get("/api/guia/escolas", headers={"X-Lingua": lg}).json()["frase_limite"] == frase
        assert publico.get("/api/guia/clubes", headers={"X-Lingua": lg}).json()["frase_limite"] == ""
        assert publico.get("/api/guias", headers={"X-Lingua": lg}).json()["frase_limite"] == frase


def test_o_titulo_do_sobre_diz_que_e_gratuito_e_privado_onde_o_nome_era_curto(publico):
    for prefixo, clausula in (("", "Gratuito e privado"), ("/en", "Free and private"), ("/de", "Kostenlos und privat")):
        titulo = re.search(r"<title>([^<]+)</title>", publico.get(f"{prefixo}/sobre").text).group(1)
        assert clausula in titulo, titulo
    assert "Kostenlos und privat</a>" in publico.get("/de/criar").text


def test_ha_um_so_site_e_nenhuma_referencia_fica_por_resolver(publico):
    """Issue #323: cada `@id` tem o mesmo `name` e `url` em todas as páginas e línguas, e tudo o que se refere está na própria página."""
    vistos: dict[str, tuple] = {}

    def nos(valor):
        if isinstance(valor, dict):
            yield valor
            for v in valor.values():
                yield from nos(v)
        elif isinstance(valor, list):
            for v in valor:
                yield from nos(v)

    paginas = 0
    for caminho in seo.ROTAS:
        for lg in i18n.LINGUAS:
            html = publico.get(seo.caminho_na_lingua(caminho, lg)).text
            paginas += 1
            todos = [n for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html) for n in nos(json.loads(x))]
            definidos = {n["@id"] for n in todos if "@id" in n and len(n) > 1}
            referidos = {n["@id"] for n in todos if set(n) == {"@id"}}
            assert referidos <= definidos, (caminho, lg, referidos - definidos)
            for n in todos:
                if "@id" in n and len(n) > 1:
                    identidade = (n.get("name"), n.get("url"))
                    assert vistos.setdefault(n["@id"], identidade) == identidade, (caminho, lg, n["@id"])
    assert paginas == len(seo.ROTAS) * len(i18n.LINGUAS)
    assert vistos[f"{URL}/#website"] == ("Gerador de Rifas", f"{URL}/")
    assert f'"alternateName":"{i18n.traduzir("app_nome", "en")}"' in publico.get("/en/sobre").text


def test_o_pedido_de_chave_do_agents_md_e_o_que_as_rotas_fazem(publico):
    """Segue o `agents.md`: os endereços que ele dá existem na API v1 e o pedido de chave comporta-se como lá se diz."""
    texto = publico.get("/agents.md").text
    rotas = publico.get("/api/v1/openapi.json").json()["paths"]
    for caminho in ("/signup", "/signup/claim"):
        assert f"POST {URL}/api/v1{caminho}`" in texto and "post" in rotas[caminho], caminho
    pedido = publico.post("/api/v1/signup", json={"name": "agente"})
    assert pedido.status_code == 201
    segredo = {"claim_secret": pedido.json()["claim_secret"]}
    assert publico.post("/api/v1/signup/claim", json=segredo).status_code == 202          # «answers 202 while the request waits»
    publico.app.state.servico.chaves.aprovar_pedido(pedido.json()["id"])                    # «the site owner reviews by hand»
    dada = publico.post("/api/v1/signup/claim", json=segredo)
    assert dada.status_code == 200 and dada.json()["api_key"].startswith("rk_")           # «returns the key a single time»
    assert publico.post("/api/v1/signup/claim", json=segredo).status_code == 404


def test_o_botao_dos_guias_leva_ao_gerador():
    """#279: o botao principal de um guia por publico vai para `/criar` (com o prefixo da lingua) e diz o que faz."""
    for lg, destino in (("pt", "/criar"), ("en", "/en/criar")):
        html_ = seo.ROTAS["/rifas-para-escolas"].corpo(lg)
        assert f'<a href="{destino}">{i18n.traduzir("web_lp_cta", lg)}</a>' in html_


def test_a_tabela_de_bilhetes_por_folha_tem_os_valores_do_motor(cliente):
    """#308: cada valor da tabela do guia «quantos» e o que o motor calcula para essa rifa numa folha A4, e esta no HTML inicial."""
    from types import SimpleNamespace

    from core import disposicao_da_folha, galeria
    from core.motor import MM, Ret

    def motor(largura, altura, margem):
        rifa = SimpleNamespace(n_campos=1, celula=Ret(0, 0, largura * MM, altura * MM), celula_origem="pagina")
        return disposicao_da_folha(rifa, "A4", margem).maximo

    gw, gh = galeria.LARGURA / MM, galeria.ALTURA / MM
    esperado = [("189 × 54", 5, motor(gw, gh, 5)), ("148 × 50", 0, motor(148, 50, 0)),
                ("148 × 50", 5, motor(148, 50, 5)), ("140 × 54", 5, motor(140, 54, 5))]
    assert [n for *_, n in esperado] == [5, 8, 6, 7]
    for lg in i18n.LINGUAS:
        t = guias.guia("quantos", lg)["tabela"]
        assert [(linha[0].split(" (")[0], int(linha[1]), int(linha[2])) for linha in t["linhas"]] == esperado
        assert "100" in t["exemplo"] and "{" not in t["exemplo"]
        html_ = seo.ROTAS["/quantos-bilhetes-de-rifa-fazer"].corpo(lg)
        for tamanho, margem, n in esperado:
            assert re.search(rf"<td>{tamanho}[^<]*</td><td>{margem}</td><td>{n}</td>", html_)
        assert html.escape(t["pergunta"]) in html_ and html.escape(t["nota"]) in html_
    assert cliente.get("/api/guia/quantos").json()["tabela"]["linhas"]
    assert cliente.get("/api/guia/escolas").json()["tabela"] is None


def test_canhoto_aparece_em_pt_sem_se_repetir_em_pt_br():
    """#311: o glossario e o guia de numeracao em pt usam tambem «canhoto»; em pt-br (onde «talao» ja e «canhoto») nao se repete."""
    for caminho in ("/glossario-de-rifas", "/como-numerar-bilhetes-de-rifa"):
        pt = seo.ROTAS[caminho].corpo("pt")
        assert "canhoto" in pt and "talão" in pt.lower()
        br = seo.ROTAS[caminho].corpo("pt-br").lower()
        assert "canhoto" in br and "talão" not in br
        assert "canhoto (ou canhoto)" not in br and "canhoto, também chamado canhoto" not in br
    assert seo.ROTAS["/glossario-de-rifas"].corpo("pt").count("canhoto") == 1
    assert seo.ROTAS["/como-numerar-bilhetes-de-rifa"].corpo("pt").count("canhoto") == 1


def test_a_pagina_inicial_e_os_guias_ligam_ao_llms_txt(cliente):
    """#311: `<link rel="alternate" type="text/plain" href="/llms.txt">` no cabecalho servido; a data visivel e a dos dados estruturados."""
    ligacao = '<link rel="alternate" type="text/plain" href="/llms.txt" />'
    for caminho in ("/", "/en", *guias.CAMINHOS.values()):
        html_ = cliente.get(caminho).text
        assert ligacao in html_, caminho
        if caminho in guias.CAMINHOS.values():
            data = re.search(r'"dateModified":"([^"]+)"', html_)[1]
            assert f'<time datetime="{data}">' in html_


def test_cada_guia_liga_a_pelo_menos_duas_ferramentas_dentro_dos_passos_em_todas_as_linguas():
    """#315: ligacoes no meio do texto dos passos, com o prefixo da lingua, e nenhum marcador por trocar."""
    for lg in i18n.LINGUAS:
        for nome, caminho in guias.CAMINHOS.items():
            html_ = seo.ROTAS[caminho].corpo(lg)
            passos = re.search(r"<ol>(.*?)</ol>", html_, re.S)[1]
            destinos = re.findall(r'<a href="([^"]+)">', passos)
            assert len(set(destinos)) >= 2, (lg, nome, destinos)
            assert all(d.startswith("/") and (lg == "pt" or d.startswith(f"/{lg}/")) for d in destinos), (lg, nome, destinos)
            assert "{" not in html_ and "}" not in html_, (lg, nome)


def test_cada_ferramenta_recebe_pelo_menos_tres_ligacoes_no_html_servido():
    """#315: sorteio, editor, calculadora, cartaz, calendario, precario e API publica deixam de estar so no sitemap."""
    for lg in ("pt", "en"):
        corpos = {c: p.corpo(lg) for c, p in seo.ROTAS.items()}
        for caminho, _ in guias.ligacoes.FERRAMENTAS.values():
            if "#" in caminho or caminho == "/contacto":
                continue                                                  # as duas perguntas da FAQ (#305) e o contacto (#356) nao sao ferramentas
            destino = f'<a href="{seo.caminho_na_lingua(caminho, lg)}">'
            ligam = [c for c, h in corpos.items() if c != caminho and destino in h]
            assert len(ligam) >= 3, (lg, caminho, ligam)


def _ligacoes_internas_de_entrada() -> dict[str, set[str]]:
    """{caminho do sitemap: os outros caminhos do sitemap que ligam para ele}, sem um pedido por página (gera o HTML diretamente)."""
    mapa = ElementTree.fromstring(seo.sitemap(URL))
    paginas = {loc.text.removeprefix(URL) or "/" for loc in mapa.iter("{http://www.sitemaps.org/schemas/sitemap/0.9}loc")}
    entradas: dict[str, set[str]] = {caminho: set() for caminho in paginas}
    for caminho in paginas:
        lg, resto = seo.separar_lingua(caminho.lstrip("/"))
        pagina = seo.ROTAS["/" + resto]
        for destino in re.findall(r'<a href="([^"#?]+)', seo.renderizar(INDEX, pagina, URL, lg)):
            if destino != caminho and destino in entradas:
                entradas[destino].add(caminho)
    return entradas


@pytest.mark.parametrize("email", ["ola@exemplo.pt", ""])
def test_todas_as_paginas_do_sitemap_tem_ligacoes_de_entrada(monkeypatch, email):
    monkeypatch.setenv("CONTACTO_EMAIL", email)
    entradas = _ligacoes_internas_de_entrada()
    assert [c for c, origens in entradas.items() if not origens] == []
    for lg in i18n.LINGUAS:
        for caminho in ("/termos", "/privacidade", "/changelog") + (("/contacto",) if email else ()):
            destino = seo.caminho_na_lingua(caminho, lg)
            na_lingua = [o for o in entradas[destino] if seo.separar_lingua(o.lstrip("/"))[0] == lg]
            assert len(na_lingua) >= 2, (destino, na_lingua)
        h = seo.renderizar(INDEX, seo.ROTAS["/criar"], URL, lg)
        rodape = h.split('<div class="seo-estatico">')[1].split("</main>")[1]
        assert f'<nav aria-label="{html.escape(i18n.traduzir("web_rodape_info", lg))}">' in rodape
        assert (f'href="{seo.caminho_na_lingua("/contacto", lg)}"' in h) is bool(email)


def _json_lds(h: str) -> dict[str, dict]:
    blocos = [json.loads(b) for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h)]
    return {no["@type"]: no for bloco in blocos for no in bloco.get("@graph", [bloco])}


def _texto_visivel(fragmento: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", fragmento))


@pytest.mark.parametrize("lg", list(i18n.LINGUAS))
def test_o_glossario_e_o_changelog_tem_dados_estruturados_iguais_ao_que_se_ve(lg):
    h = seo.renderizar(INDEX, seo.ROTAS["/glossario-de-rifas"], URL, lg)
    lds = _json_lds(h)
    termos = lds["DefinedTermSet"]["hasDefinedTerm"]
    assert all(t["@type"] == "DefinedTerm" for t in termos) and len(termos) >= 5
    visiveis = [(_texto_visivel(t), _texto_visivel(d)) for t, d in re.findall(r"<dt>(.*?)</dt><dd>(.*?)</dd>", h)]
    assert [(t["name"], t["description"]) for t in termos] == visiveis
    assert lds["DefinedTermSet"]["name"] == _texto_visivel(re.search(r"<h1>(.*?)</h1>", h)[1])
    assert [p["name"] for p in lds["BreadcrumbList"]["itemListElement"]][-1] == lds["DefinedTermSet"]["name"]
    assert "Article" not in lds

    h = seo.renderizar(INDEX, seo.ROTAS["/changelog"], URL, lg)
    lds = _json_lds(h)
    ultima = changelog.entradas(lg)[0].data
    assert lds["WebPage"]["dateModified"] == ultima and ultima in _texto_visivel(h.split("<main>")[1])
    assert lds["BreadcrumbList"]["itemListElement"][-1]["item"] == URL + seo.caminho_na_lingua("/changelog", lg)
    assert "Article" not in lds


@pytest.mark.parametrize("lg", [lg for lg in i18n.LINGUAS if lg not in ("zh", "ja", "ko")])
def test_as_descricoes_tem_entre_100_e_160_caracteres(lg):
    """#416: abaixo de 100 o motor de pesquisa desperdiça o espaço. Em chinês, japonês e coreano menos caracteres dizem o mesmo
    (ficam com o mínimo de `test_titulos_e_descricoes_cabem_no_resultado_de_pesquisa`, em `test_web_seo_linguas.py`)."""
    assert {c: len(p.descricao(lg)) for c, p in seo.ROTAS.items() if not 100 <= len(p.descricao(lg)) <= 160} == {}


def test_o_texto_de_um_passo_e_escapado_antes_de_levar_ligacoes():
    """O texto (pode vir do painel) nunca injeta HTML: so os marcadores conhecidos passam a ligacoes."""
    destinos = {"sorteio": {"nome": "Sorteio", "caminho": "/sorteio"}}
    saida = seo._com_ligacoes('<b> {sorteio} {sorteio:<i>} {outro}', destinos, "en")
    assert saida == '&lt;b&gt; <a href="/en/sorteio">Sorteio</a> <a href="/en/sorteio">&lt;i&gt;</a> {outro}'


def test_a_faq_responde_a_como_numerar_no_canva_e_no_word_e_o_guia_liga_la():
    """#305: as duas perguntas estao no HTML inicial, cada resposta tem menos de 60 palavras e o guia de numeracao liga a elas."""
    from web import faq

    for lg in i18n.LINGUAS:
        perguntas = {p["id"]: p for p in faq.perguntas(lg) if p["id"].startswith("numerar")}
        assert set(perguntas) == {"numerar-canva", "numerar-word"}
        canva, word = perguntas["numerar-canva"], perguntas["numerar-word"]
        assert "Canva" in canva["pergunta"] and "Word" in word["pergunta"] and "0123456789" in canva["resposta"]
        if lg not in ("zh", "ja"):                                       # linguas sem espacos entre palavras
            assert all(len(p["resposta"].split()) < 60 for p in perguntas.values()), lg
        html_faq = seo.ROTAS["/perguntas-frequentes"].corpo(lg)
        html_guia = seo.ROTAS["/como-numerar-bilhetes-de-rifa"].corpo(lg)
        for id_, p in perguntas.items():
            assert f'<h2 id="{id_}">{html.escape(p["pergunta"])}</h2><p>{html.escape(p["resposta"])}</p>' in html_faq
            destino = seo.caminho_na_lingua("/perguntas-frequentes", lg) + f"#{id_}"
            assert f'<a href="{destino}">{html.escape(p["pergunta"])}</a>' in html_guia, (lg, id_)


def _duracao_mp4(ficheiro) -> float:
    """A duração em segundos, lida do átomo `mvhd` (sem ffmpeg)."""
    dados = ficheiro.read_bytes()
    i = dados.index(b"mvhd") + 4
    if dados[i] == 1:
        escala, total = int.from_bytes(dados[i + 20:i + 24], "big"), int.from_bytes(dados[i + 24:i + 32], "big")
    else:
        escala, total = int.from_bytes(dados[i + 12:i + 16], "big"), int.from_bytes(dados[i + 16:i + 20], "big")
    return total / escala


@pytest.mark.parametrize("lg", ["pt", "pt-br", "en", "de"])
def test_video_tem_videoobject_com_valores_do_proprio_ficheiro(lg):
    """#322: os campos obrigatórios do `VideoObject`, a capa que existe e a duração que é mesmo a do vídeo."""
    cabecalho = seo.header(seo.ROTAS["/video"], URL, lg)
    blocos = [json.loads(b) for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', cabecalho, re.S)]
    video = next(b for b in blocos if b["@type"] == "VideoObject")
    lingua = "pt" if lg.startswith("pt") else "en"
    assert video["name"] and video["description"] and video["inLanguage"] == lingua
    assert video["thumbnailUrl"] == f"{URL}/capas/tutorial_{lingua}.jpg"
    assert video["contentUrl"] == f"{URL}/videos/tutorial_{lingua}.mp4"
    assert re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\+00:00", video["uploadDate"])
    raiz = Path(__file__).resolve().parents[1]
    assert (raiz / "src/web/frontend/public/capas" / f"tutorial_{lingua}.jpg").is_file()
    m = re.fullmatch(r"PT(\d+)M(\d+)S", video["duration"])
    segundos = int(m[1]) * 60 + int(m[2])
    assert abs(segundos - _duracao_mp4(raiz / "app/assets/video" / f"tutorial_{lingua}.mp4")) < 1
    assert f"/videos/tutorial_{lingua}.mp4" in seo.ROTAS["/video"].corpo(lg)


@pytest.mark.parametrize("lg", list(i18n.LINGUAS))
def test_o_sorteio_diz_o_que_faz_no_titulo_e_no_texto(lg):
    """#314: título até 60 letras, o H1 do React, texto com passos e ligações ao guia, às perguntas e a `/criar`."""
    pagina = seo.ROTAS["/sorteio"]
    titulo, corpo = pagina.titulo(lg), pagina.corpo(lg)
    assert titulo != i18n.traduzir("web_sorteio", lg) and len(titulo) <= 60, (lg, titulo)
    assert f"<h1>{html.escape(i18n.traduzir('web_sorteio_h1', lg))}</h1>" in corpo
    assert corpo.count("<h2>") >= 6 and corpo.count("<li>") == 3 and "{" not in corpo
    for destino in ("/criar", "/sorteio-de-rifa-verificavel", "/perguntas-frequentes"):
        assert f'href="{seo.caminho_na_lingua(destino, lg)}' in corpo
    if lg == "pt":
        assert len(re.sub("<[^>]+>", " ", corpo).split()) >= 300
        assert "semente" not in corpo.lower() and "lotaria" not in corpo.lower()


@pytest.mark.parametrize("lg", list(i18n.LINGUAS))
def test_o_cartaz_procura_se_como_cartaz_para_imprimir(lg):
    titulo = seo.ROTAS["/cartaz"].titulo(lg)
    assert len(titulo) <= 60 and f"<h1>{html.escape(i18n.traduzir('web_cartaz_h1', lg))}</h1>" in seo.ROTAS["/cartaz"].corpo(lg)


@pytest.mark.parametrize("lg", list(i18n.LINGUAS))
def test_a_cartela_tem_titulo_e_descricao_que_cabem_no_google_e_liga_ao_sorteio(lg):
    """#371."""
    p = seo.ROTAS["/cartela-de-rifa"]
    assert len(p.titulo(lg)) <= 60 and "100" in p.titulo(lg) and 60 <= len(p.descricao(lg)) <= 160
    corpo = p.corpo(lg)
    assert f"<h1>{html.escape(i18n.traduzir('web_cartela_h1', lg))}</h1>" in corpo
    assert f'<a href="{seo.caminho_na_lingua("/sorteio", lg)}">' in corpo


@pytest.mark.parametrize("lg", list(i18n.LINGUAS))
def test_o_quadro_de_numeros_tem_titulo_e_descricao_que_cabem_no_google_e_liga_ao_sorteio(lg):
    """#502."""
    p = seo.ROTAS["/quadro-de-numeros"]
    assert len(p.titulo(lg)) <= 60 and 60 <= len(p.descricao(lg)) <= 160
    corpo = p.corpo(lg)
    assert html.escape(i18n.traduzir("web_quadro_privado", lg)) in corpo                  # onde ficam os nomes diz-se logo no HTML inicial
    assert f'<a href="{seo.caminho_na_lingua("/sorteio", lg)}">' in corpo


@pytest.mark.parametrize("lg", ["pt", "pt-br", "en", "de"])
def test_as_ferramentas_ligam_ao_gerador_no_html_inicial(lg):
    """#281."""
    criar = f'<a href="{seo.caminho_na_lingua("/criar", lg)}">'
    for caminho in ("/sorteio", "/precario", "/calendario-de-atividades", "/cartaz", "/cartela-de-rifa", "/quadro-de-numeros", "/mapa-de-mesas", "/crachas-e-certificados", "/folhas-de-organizacao", "/cartoes-de-bingo", "/calculadora-de-rifa"):
        assert criar in seo.ROTAS[caminho].corpo(lg), caminho
    inicial = seo.ROTAS["/"].corpo(lg)
    assert html.escape(i18n.traduzir("web_lp_ferramentas_titulo", lg)) in inicial
    for caminho in ("/precario", "/cartaz", "/calendario-de-atividades", "/cartela-de-rifa", "/quadro-de-numeros", "/mapa-de-mesas", "/crachas-e-certificados", "/folhas-de-organizacao", "/cartoes-de-bingo", "/calculadora-de-rifa", "/sorteio"):
        assert f'<a href="{seo.caminho_na_lingua(caminho, lg)}">' in inicial, caminho
    for guia in ("quantos", "exemplo"):
        corpo = seo.ROTAS[guias.CAMINHOS[guia]].corpo(lg)
        assert f'<a href="{seo.caminho_na_lingua("/calculadora-de-rifa", lg)}">' in corpo, guia


@pytest.mark.parametrize("lg", list(i18n.LINGUAS))
def test_a_pagina_dos_modelos_mostra_os_25_desenhos(lg):
    """#313: 25 imagens que existem, cada uma com `alt` próprio, a ligar ao gerador com o desenho escolhido."""
    corpo = seo.ROTAS["/modelos-de-rifa"].corpo(lg)
    imagens = re.findall(r'<a href="([^"]+)"><img src="(/galeria/[^"]+)" alt="([^"]+)"', corpo)
    assert len(imagens) == 25 and len({a for _, _, a in imagens}) == 25
    publico_ = Path(__file__).resolve().parents[1] / "src/web/frontend/public"
    for destino, src, _ in imagens:
        assert destino.startswith(seo.caminho_na_lingua("/criar", lg) + "?galeria="), destino
        assert (publico_ / src.lstrip("/")).is_file(), src
    assert len(seo.ROTAS["/modelos-de-rifa"].titulo(lg)) <= 60
    for origem in ("/", "/como-fazer"):
        assert f'href="{seo.caminho_na_lingua("/modelos-de-rifa", lg)}"' in seo.ROTAS[origem].corpo(lg), origem


@pytest.mark.parametrize("lg", ["pt", "pt-br", "en", "de"])
def test_os_guias_ficam_na_pagina_inicial_e_o_gerador_so_liga_ao_indice(lg):
    """A inicial liga a cada guia uma só vez, antes das perguntas frequentes; `/criar` liga só ao índice (o mesmo que o React mostra)."""
    inicial, criar = seo.ROTAS["/"].corpo(lg), seo.ROTAS["/criar"].corpo(lg)
    for caminho in guias.CAMINHOS.values():
        ligacao = f'href="{seo.caminho_na_lingua(caminho, lg)}"'
        assert inicial.count(ligacao) == 1, caminho
        assert ligacao not in criar, caminho
    indice = f'href="{seo.caminho_na_lingua(guias.INDICE, lg)}"'
    assert inicial.count(indice) == 1 and criar.count(indice) == 1
    assert inicial.index(indice) < inicial.index(f'href="{seo.caminho_na_lingua("/perguntas-frequentes", lg)}"')


@pytest.mark.parametrize("lg", list(i18n.LINGUAS))
def test_o_mapa_de_mesas_tem_titulo_e_descricao_que_cabem_no_google(lg):
    """#518."""
    p = seo.ROTAS["/mapa-de-mesas"]
    assert len(p.titulo(lg)) <= 60 and 60 <= len(p.descricao(lg)) <= 160
    assert html.escape(i18n.traduzir("web_mesas_privado", lg)) in p.corpo(lg)                  # onde ficam os nomes diz-se logo no HTML inicial
