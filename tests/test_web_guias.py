"""As páginas de «como fazer» (escolas e associações): 18 línguas com a mesma estrutura, a API, o HTML estático para os motores de pesquisa e o sitemap."""
import html
import io
import re
from pathlib import Path

import pytest

pytest.importorskip("fastapi", reason="a webapp precisa do grupo `web` (uv sync)")
import core
from core import i18n
from fastapi.testclient import TestClient
from web import guias, seo, seo_textos
from web.app import criar_app
from web.trabalhos import Motor

URL = "https://rifas.exemplo.pt"
LINGUAS = list(i18n.LINGUAS)


@pytest.fixture(scope="module")
def motor():
    m = Motor(tempo_maximo_s=60)
    yield m
    m.parar()


@pytest.fixture
def c(tmp_path, motor, monkeypatch):
    monkeypatch.setenv("PUBLIC_URL", URL)
    dist = tmp_path / "dist"
    dist.mkdir()
    (dist / "index.html").write_text('<html lang="pt"><head><!--seo:cabecalho--></head><body><div id="raiz"><!--seo:corpo--></div></body></html>', encoding="utf-8")
    with TestClient(criar_app(frontend=dist, armazenamento=tmp_path / "dados", motor=motor)) as cliente:
        yield cliente


@pytest.mark.parametrize("nome", guias.NOMES)
def test_cada_guia_tem_as_18_linguas(nome):
    assert set(guias.DADOS[nome]) == set(LINGUAS)


@pytest.mark.parametrize("nome", guias.NOMES)
@pytest.mark.parametrize("lg", LINGUAS)
def test_estrutura_igual_em_todas_as_linguas(nome, lg):
    g = guias.guia(nome, lg)
    assert 8 <= len(g["titulo"]) <= 60 and len(g["intro"]) > 60 and len(g["fim"]) > 10
    assert len(g["passos"]) == guias.N_PASSOS and len(g["dicas"]) == guias.N_DICAS
    for p in g["passos"]:
        assert 3 <= len(p["titulo"]) <= 70 and len(p["texto"]) > 50, (lg, p["titulo"])
    # os passos levam marcadores `{id}`/`{id:rotulo}` para as ferramentas (#315): cada um tem de ter destino, e fora deles nao ha chavetas
    for p in g["passos"]:
        assert {m[1] for m in guias.ligacoes.MARCADOR.finditer(p["texto"])} <= set(g["ligacoes"]), (lg, p["titulo"])
    passos = [p["titulo"] + guias.ligacoes.MARCADOR.sub("", p["texto"]) for p in g["passos"]]
    for texto in [g["titulo"], g["intro"], g["fim"], *g["dicas"], *passos]:
        assert "{" not in texto and "}" not in texto and "<" not in texto, (lg, texto[:40])


@pytest.mark.parametrize("nome", guias.PARA_PUBLICOS)
def test_o_primeiro_passo_manda_confirmar_a_licenca_porque_as_regras_variam(nome):
    # nao se afirma nada sobre a lei: o 1.o passo (em todas as linguas) tem de mencionar a autoridade local/licenca; verifica-se so que nao e igual ao dos outros passos
    for lg in LINGUAS:
        passos = guias.guia(nome, lg)["passos"]
        assert len({p["texto"] for p in passos}) == guias.N_PASSOS
    texto = guias.guia(nome, "pt")["passos"][0]["texto"]
    if nome == "igrejas":
        # neutralizado de proposito: a autoridade competente nao e sempre a câmara municipal (varia entre Portugal e o Brasil)
        assert "autoridade competente" in texto and "câmara municipal" not in texto
    else:
        assert "câmara municipal" in texto


@pytest.mark.parametrize("lg", LINGUAS)
def test_o_guia_de_numerar_diz_para_imprimir_em_tamanho_real(lg):
    """#307: a mesma frase que o gerador mostra por baixo de «Descarregar», ao lado do conselho da folha de teste."""
    assert guias.guia("numerar", lg)["passos"][4]["texto"].endswith(i18n.traduzir("web_imprimir_100", lg))


def test_as_linguas_nao_traduzidas_caem_no_portugues():
    assert guias.guia("escolas", "xx") == guias.guia("escolas", "pt")


def test_a_api_entrega_o_guia_na_lingua_do_pedido(c):
    r = c.get("/api/guia/escolas", headers={"X-Lingua": "en"})
    assert r.status_code == 200 and r.json()["titulo"] == "How to run a raffle for your school"
    assert len(r.json()["passos"]) == 5 and r.headers["vary"].startswith("X-Lingua")
    assert c.get("/api/guia/associacoes", headers={"X-Lingua": "ja"}).json()["titulo"].startswith("協会")
    assert c.get("/api/guia/nao-existe").status_code == 404
    assert c.get("/api/guia/..%2Fadmin").status_code == 404


@pytest.mark.parametrize("nome", guias.NOMES)
def test_o_html_estatico_leva_o_guia_inteiro_em_cada_lingua(c, nome):
    caminho = guias.CAMINHOS[nome]
    for lg in LINGUAS:
        url = caminho if lg == "pt" else f"/{lg}{caminho}"
        h = c.get(url).text
        g = guias.guia(nome, lg)
        corpo = h.split('<div class="seo-estatico">')[1]
        propria, outros = corpo.rsplit("<h2>", 1)        # o guia (o «quantos» tem um <h2> seu, a tabela), e a seguir «Outros guias» (ligações aos restantes)
        assert len(re.findall(r"<h1>", corpo)) == 1 and propria.count("<li>") == guias.N_PASSOS + guias.N_DICAS + len(g.get("metodo", {}).get("passos", [])), (lg, nome)
        assert outros.count("<li>") == len(guias.NOMES) - 1 and f'href="{url}"' not in outros, (lg, nome)
        # o <h1> (no corpo) e sempre o titulo do guia; o <title> pode ter uma variante pt-br distinta so para nao duplicar
        # com o de Portugal nos motores de busca (issue #220, `seo._ptbr_nome`) — o <h1> fica igual de proposito
        titulo_pagina = seo.ROTAS[caminho].titulo(lg)
        assert html.escape(g["titulo"]) in corpo and f"<title>{html.escape(titulo_pagina)}" in h
        assert f'<link rel="canonical" href="{URL}{url}" />' in h


def test_os_guias_estao_no_sitemap_e_na_navegacao_do_servidor(c):
    sitemap = c.get("/sitemap.xml").text
    for nome in guias.NOMES:
        assert f"{URL}{guias.CAMINHOS[nome]}</loc>" in sitemap and f"{URL}/en{guias.CAMINHOS[nome]}</loc>" in sitemap
        assert guias.CAMINHOS[nome] in seo.ROTAS


# --- Exemplo resolvido (#277): inventado (nenhuma língua o chama real) e com as contas certas ----------------------------------
# «real»/«verdadeiro» em cada língua, tal como o texto antigo o dizia
REAL = {
    "pt": "exemplo real|caso real|números reais", "pt-br": "exemplo real|caso real|números reais", "en": "real example|real numbers",
    "es": "ejemplo real|cifras reales", "fr": "exemple réel|vrais chiffres", "de": "echtes Beispiel|echten Zahlen", "it": "esempio reale|numeri reali",
    "nl": "echt voorbeeld|echte cijfers", "pl": "prawdziwy przykład|prawdziwymi", "sv": "verkligt exempel|riktiga siffror",
    "cs": "skutečný příklad|skutečnými", "ro": "exemplu real|cifre reale", "el": "πραγματικ", "ru": "реальный пример|реальными", "tr": "gerçek bir|gerçek sayı",
    "zh": "真实", "ja": "実例|実際の数字", "ko": "실제", "hi": "असली", "ca": "exemple real|xifres reals", "uk": "реальний приклад|реальними",
    "id": "contoh nyata|angka nyata", "vi": "ví dụ thật|con số thật",
}


@pytest.mark.parametrize("lingua", sorted(REAL))
def test_exemplo_nao_se_diz_real_e_tem_100_folhas(lingua):
    d = guias.guia("exemplo", lingua)
    tudo = " ".join([d["titulo"], d["intro"], d["fim"], *d["dicas"], *[x for p in d["passos"] for x in (p["titulo"], p["texto"])]])
    achado = re.search(REAL[lingua], tudo + " " + seo_textos.texto("d_guia_exemplo", lingua), re.IGNORECASE)
    assert achado is None, (lingua, achado[0])
    folhas = d["passos"][2]["texto"]
    assert "100" in folhas and not re.search(r"(?<!\d)(24|21)(?!\d)", folhas), folhas
    assert "PDF" in d["passos"][3]["texto"] and "CSV" not in d["passos"][3]["texto"]
    assert "760" in d["fim"] and "700" in d["fim"] and "86" not in d["dicas"][2]


def test_o_modelo_escola_do_exemplo_cabe_5_vezes_na_folha_a4():
    """As contas do guia: 500 bilhetes a 5 por folha A4 são 100 folhas."""
    from pypdf import PdfReader

    pdf = core.galeria.criar_template("escola", core.galeria.Textos("Escola", "Festa"), "pt")
    largura, altura = (float(v) * 25.4 / 72 for v in (PdfReader(io.BytesIO(pdf)).pages[0].mediabox[2:]))
    assert (round(largura), round(altura)) == (190, 55)
    assert int(210 // largura) * int(297 // altura) == 5


# ------------------------------------------------------------------ #310: a folha do metodo do sorteio para a camara municipal
def test_o_exemplo_e_o_codigo_da_folha_sao_um_vetor_do_teste_do_sorteio(capsys):
    from test_sorteio import VETORES
    from web.guias.sorteio_metodo import CODIGO, EXEMPLO
    args = (EXEMPLO["de"], EXEMPLO["ate"], EXEMPLO["quantos"], EXEMPLO["codigo"], ())
    assert (args, list(EXEMPLO["numeros"])) in [(a, list(r)) for a, r in VETORES]
    espaco = {}
    exec(CODIGO, espaco)                                                        # o codigo que se entrega corre tal como esta…
    assert capsys.readouterr().out.strip() == str(list(EXEMPLO["numeros"])) and f"# {list(EXEMPLO['numeros'])}" in CODIGO
    for (de, ate, quantos, codigo, *resto), esperado in VETORES:                # …e da o mesmo que o site em todos os vetores
        saltar = {n for a, b in (resto[0] if resto else ()) for n in range(a, b + 1)}
        assert espaco["sortear"](de, ate, quantos, codigo, saltar) == list(esperado)


@pytest.mark.parametrize("lg", LINGUAS)
def test_a_folha_do_metodo_em_cada_lingua(c, lg):
    m = c.get("/api/guia/sorteio", headers={"X-Lingua": lg}).json()["metodo"]
    assert "29, 38, 74" in m["exemplo"] and "semente-um" in m["exemplo"] and "{" not in m["exemplo"]
    assert m["ligacao"] == "/sorteio?de=1&ate=100&n=3&s=semente-um"
    assert "TypeScript" in m["linguagem"] and "Python" in m["linguagem"] and "drand" in m["dados"]
    assert len(m["passos"]) == 4 and "SHA-256" in m["passos"][1] and "2^64" in m["passos"][2]
    assert ":0:0" in m["passos"][1] and ":0:1" in m["passos"][2] and ":1:0" in m["passos"][3]
    caminho = guias.CAMINHOS["sorteio"]
    h = c.get(caminho if lg == "pt" else f"/{lg}{caminho}").text
    assert html.escape(m["titulo"]) in h and html.escape(m["exemplo"]) in h and html.escape(m["codigo"]) in h
    prefixo = "" if lg == "pt" else f"/{lg}"
    assert f'href="{prefixo}/sorteio?de=1&amp;ate=100&amp;n=3&amp;s=semente-um"' in h


def test_a_folha_do_metodo_nao_promete_que_a_camara_aceita(c):
    m = c.get("/api/guia/sorteio", headers={"X-Lingua": "pt"}).json()["metodo"]
    assert "Esta exigência só foi confirmada em Lisboa" in m["intro"] and "não garante a autorização" in m["intro"]
    assert c.get("/api/guia/escolas").json()["metodo"] is None


# ------------------------------------------------------------------ #303: no Brasil a licença de uma rifa não se pede à prefeitura
def test_nenhuma_pagina_do_brasil_indica_a_prefeitura_como_autoridade_da_rifa():
    """Em todas as páginas e em toda a interface (também a da app Windows). No guia do preçário a licença é a do evento: aí pode ficar."""
    preco = guias.CAMINHOS["precario"]
    com = [caminho for caminho, p in seo.ROTAS.items() if caminho != preco
           and "prefeitura" in f"{p.titulo('pt-br')} {p.descricao('pt-br')} {p.corpo('pt-br')}".lower()]
    assert com == []
    assert [k for k, v in i18n.TEXTOS["pt-br"].items() if "prefeitura" in v.lower()] == []
    assert "prefeitura" in seo.ROTAS[preco].corpo("pt-br")


def test_no_brasil_remete_para_o_ministerio_da_fazenda_sem_dizer_que_e_proibido():
    textos = [guias.guia(n, "pt-br")["passos"][0]["texto"] for n in (*guias.PARA_PUBLICOS, "sorteio")]
    textos += [guias.guia("comparacao", "pt-br")["passos"][2]["texto"], i18n.TEXTOS["pt-br"]["web_aviso_licenca"]]
    for x in textos:
        assert "Ministério da Fazenda" in x and "autorização prévia" in x and "proibid" not in x, x
    assert "Portugal" not in guias.guia("igrejas", "pt-br")["passos"][0]["texto"]


# ------------------------------------------------------------------ #304: o drand em vez da lotaria nacional
@pytest.mark.parametrize("lg", LINGUAS)
def test_o_guia_e_a_faq_explicam_o_que_e_o_drand(lg):
    """«A aleatoriedade pública do drand» não diz nada a quem vende rifas: tem de lá estar o que é (uma fonte pública de números ao acaso)."""
    from web import faq

    # o nome que a dica do campo do sorteio dá ao drand em cada língua (as declinações mudam: basta a raiz de «ao acaso»/«aleatórios»)
    fonte = {"pt": "ao acaso", "pt-br": "ao acaso", "en": "random numbers", "es": "al azar", "fr": "nombres aléatoires", "de": "Zufallszahlen", "it": "numeri casuali",
             "nl": "willekeurige getallen", "pl": "liczb losowych", "sv": "slumptal", "cs": "náhodných čísel", "ro": "numere aleatorii", "el": "τυχαίων αριθμών",
             "ru": "случайных чисел", "tr": "rastgele sayı", "zh": "公共随机数来源", "ja": "乱数源", "ko": "난수 제공처", "hi": "बेतरतीब संख्याओं", "ca": "a l'atzar",
             "uk": "випадкових чисел", "id": "angka acak", "vi": "số ngẫu nhiên"}[lg]
    assert fonte in i18n.traduzir("web_sorteio_semente_dica", lg)
    for texto in (guias.guia("sorteio", lg)["passos"][2]["texto"], next(p["resposta"] for p in faq.perguntas(lg) if "drand" in p["resposta"])):
        assert "drand" in texto and fonte in texto, texto


@pytest.mark.parametrize("lg", LINGUAS)
def test_nenhuma_pagina_sugere_a_lotaria_nacional(lg):
    sorteios = r"lotaria|eurom[iy]l|eurojackpot|totoloto|national lottery|loter[ií]a (nacional|de navidad)|loterie nationale|staatsloterij|lotteria italia|superenalotto|宝くじ|双色球"
    achadas = [(caminho, m[0]) for caminho, p in seo.ROTAS.items() if caminho != "/changelog" and (m := re.search(sorteios, p.corpo(lg), re.IGNORECASE))]
    assert achadas == []


def test_o_guia_do_sorteio_manda_combinar_o_metodo_antes_de_vender():
    """Em Portugal com a câmara municipal; no Brasil a lei federal prevê a Loteria Federal nas rifas autorizadas."""
    passo = {lg: guias.guia("sorteio", lg)["passos"][2]["texto"] for lg in ("pt", "pt-br")}
    assert "Combine o método com a câmara municipal antes de vender" in passo["pt"] and "Loteria" not in passo["pt"]
    for x in (passo["pt-br"], guias.guia("sorteio", "pt-br")["metodo"]["intro"], i18n.traduzir("web_sorteio_legal", "pt-br")):
        assert "lei federal prevê" in x and "Loteria Federal" in x, x


# ------------------------------------------------------------------ #356: a página para gráficas
@pytest.mark.parametrize("lg", LINGUAS)
def test_o_guia_das_graficas_liga_a_api_e_ao_contacto_e_nao_promete_o_que_nao_ha(lg):
    g = guias.guia("graficas", lg)
    assert {"api", "contacto", "editor"} == set(g["ligacoes"])
    tudo = " ".join([g["intro"], *g["dicas"], *[p["texto"] for p in g["passos"]]])
    assert "PDF/X" in g["dicas"][2] and tudo.count("PDF/X") == 1        # só aparece na dica que diz que não existe
    assert not re.search(r"[€$£¥]|@", tudo) and re.search(r"30[ .,\u00a0]000", tudo) and "A-0001" in tudo
    corpo = seo.ROTAS[guias.CAMINHOS["graficas"]].corpo(lg)
    for destino in ("/api-publica", "/contacto", "/editor"):
        assert f'href="{seo.caminho_na_lingua(destino, lg)}"' in corpo


@pytest.mark.parametrize("lg", LINGUAS)
def test_a_pagina_inicial_e_a_da_api_ligam_ao_guia_das_graficas(lg):
    destino = f'href="{seo.caminho_na_lingua("/rifas-para-graficas", lg)}">{html.escape(i18n.traduzir("web_graficas_t", lg))}</a>'
    assert destino in seo.ROTAS["/"].corpo(lg) and destino in seo.ROTAS["/api-publica"].corpo(lg)


def test_o_que_o_guia_das_graficas_afirma_e_o_que_o_gerador_faz():
    """Os números do texto vêm do código: se um limite ou um papel mudar, o guia (nas 22 línguas) tem de mudar com ele."""
    from web import config

    passos = [p["texto"] for p in guias.guia("graficas", "pt")["passos"]]
    assert config.max_numeros() == 30_000 and "30 000" in passos[0]
    assert ", ".join(["A4", "A3", "A5", "Letter"]) + " ou Legal" in passos[3] and set(core.motor.PAPEIS) == {"A4", "A3", "A5", "Letter", "Legal"}


def test_os_guias_nao_ensinam_prefixos_com_algarismos():
    """#536: o gerador recusa algarismos no prefixo; um exemplo como «5A-» bloqueava quem seguisse o guia."""
    for ficheiro in Path(__file__).resolve().parent.parent.joinpath("src/web/guias").glob("*.py"):
        assert not re.findall(r"(?<![A-Za-z0-9])\d+[A-Z]-", ficheiro.read_text(encoding="utf-8")), ficheiro.name
