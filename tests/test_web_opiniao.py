"""Comentários dos visitantes e problemas reportados: a privacidade (só o país, e só no painel; nunca o IP), as defesas e o issue do GitHub."""
import json
import os
import re
import urllib.error
from pathlib import Path

import pytest

pytest.importorskip("fastapi", reason="a webapp precisa do grupo `web` (uv sync)")
from core import i18n
from fastapi.testclient import TestClient
from web import config, github_issues, legal_opiniao, opiniao, seo, textos_legais
from web.app import criar_app
from web.opiniao import Comentarios, LimiteHorario, limpar_texto, numero_de_visitante

TOKEN = "palavra-passe-muito-longa-123"
LEITURA = "token-so-de-leitura-muito-comprido-9876"
INDEX = '<!doctype html><html lang="pt"><head><!--seo:cabecalho--></head><body><div id="raiz"><!--seo:corpo--></div></body></html>'


@pytest.fixture(autouse=True)
def _ambiente(monkeypatch):
    for nome in ("ADMIN_TOKEN", "CLAUDE_TOKEN", "GITHUB_ISSUES_TOKEN", "GITHUB_REPO", "DATABASE_URL", "PUBLIC_URL", "RENDER_EXTERNAL_URL"):
        monkeypatch.delenv(nome, raising=False)


def _cliente(tmp_path):
    dist = tmp_path / "dist"
    dist.mkdir(exist_ok=True)
    (dist / "index.html").write_text(INDEX, encoding="utf-8")
    return TestClient(criar_app(frontend=dist, armazenamento=tmp_path / "dados"), headers={"X-Lingua": "pt"})


@pytest.fixture
def c(tmp_path):
    return _cliente(tmp_path)


def comentar(c, texto="Gostei muito da aplicação!", anonimo=True, nome="", **extra):
    return c.post("/api/comentarios", json={"texto": texto, "anonimo": anonimo, "nome": nome, **extra})


# ------------------------------------------------------------------ comentarios: a pagina publica
def test_um_comentario_anonimo_aparece_sem_nome_e_sem_ip(c):
    assert comentar(c, anonimo=True, nome="Maria Silva").status_code == 201          # o nome é ignorado em quem escolhe o anonimato
    d = c.get("/api/comentarios").json()
    assert d["total"] == 1 and d["seguinte"] == ""
    item = d["itens"][0]
    assert item["anonimo"] is True and item["nome"] == "" and item["visitante"] == 0 and item["texto"] == "Gostei muito da aplicação!"
    assert set(item) == {"id", "criado", "anonimo", "nome", "visitante", "texto"}             # nada de IP
    assert "testclient" not in json.dumps(d) and "Maria" not in json.dumps(d)


def test_com_nome_mostra_o_nome_e_sem_nome_da_um_visitante_estavel(c):
    comentar(c, "Muito útil para a nossa escola.", anonimo=False, nome="  Ana   Costa ")
    comentar(c, "Podia ter mais temas, obrigado.", anonimo=False, nome="")
    itens = {i["texto"]: i for i in c.get("/api/comentarios").json()["itens"]}
    sem_nome, com_nome = itens["Podia ter mais temas, obrigado."], itens["Muito útil para a nossa escola."]
    assert com_nome["nome"] == "Ana Costa" and com_nome["visitante"] == 0 and not com_nome["anonimo"]
    assert sem_nome["nome"] == "" and 1000 <= sem_nome["visitante"] <= 9999 and not sem_nome["anonimo"]
    assert numero_de_visitante("abc") == numero_de_visitante("abc") != numero_de_visitante("abd")


def test_o_texto_e_limpo_e_cortado(c):
    comentar(c, "olá\x00 mundo‮!\n\n\n\n\nfim" + "x" * 2500)
    t = c.get("/api/comentarios").json()["itens"][0]["texto"]
    assert "\x00" not in t and "‮" not in t and "\n\n\n" not in t and len(t) <= opiniao.TEXTO_MAX
    assert limpar_texto("  a \t b  ", 10, uma_linha=True) == "a b"


def test_texto_curto_ou_vazio_e_recusado_na_lingua_do_pedido(c):
    for texto in ("", "ola", "!!!!!!!!!!", "   "):
        r = comentar(c, texto)
        assert r.status_code == 422 and r.json()["tipo"] == "aviso" and r.json()["detail"] == i18n.TEXTOS["pt"]["web_op_curto"], texto
    r = c.post("/api/comentarios", json={"texto": "abc"}, headers={"X-Lingua": "de"})
    assert r.json()["detail"] == i18n.TEXTOS["de"]["web_op_curto"]
    assert c.get("/api/comentarios").json()["total"] == 0


def test_o_campo_isco_apanha_robos_sem_lhes_dizer(c):
    r = comentar(c, "Compre já os meus óculos baratos!", site="http://spam")
    assert r.status_code == 201 and c.get("/api/comentarios").json()["total"] == 0


def test_no_maximo_tres_por_ip_e_hora(c):
    for i in range(3):
        assert comentar(c, f"Comentário número {i} da pessoa").status_code == 201
    r = comentar(c, "Um quarto comentário seguido")
    assert r.status_code == 429 and r.json()["detail"] == i18n.TEXTOS["pt"]["web_erro_envios"]
    assert c.get("/api/comentarios").json()["total"] == 3


def test_paginacao_dos_mais_recentes_para_os_mais_antigos_mesmo_no_mesmo_segundo(tmp_path):
    base = [1_800_000_000]
    cm = Comentarios(caminho=tmp_path / "c.sqlite3", relogio=lambda: base[0])
    for i in range(25):
        base[0] += 0 if i % 5 else 10                          # grupos de 5 comentarios no mesmo segundo
        cm.criar(f"Comentário {i:02d} de teste", True, "", "PT")
    vistos, cursor = [], ""
    for _ in range(5):
        pagina = cm.publicos(cursor, 7)
        vistos += pagina
        if len(pagina) < 7:
            break
        cursor = f'{pagina[-1]["criado"]}~{pagina[-1]["id"]}'
    assert len(vistos) == 25 and len({x["texto"] for x in vistos}) == 25                      # nenhum se perde nem repete
    ordem = [(x["criado"], x["id"]) for x in vistos]
    assert ordem == sorted(ordem, reverse=True) and len({c for c, _ in ordem}) == 5            # 5 datas; no mesmo segundo desempata o id


def test_guarda_se_o_pais_e_nunca_o_ip(tmp_path):
    import sqlite3

    cm = Comentarios(caminho=tmp_path / "c.sqlite3")
    cm.criar("Comentário de Portugal", False, "Rui", "PT")
    cm.criar("Comentário sem país", True, "", "")
    assert {x["texto"]: x["pais"] for x in cm.para_admin()} == {"Comentário de Portugal": "PT", "Comentário sem país": "??"}
    with sqlite3.connect(tmp_path / "c.sqlite3") as lig:
        colunas = [c[1] for c in lig.execute("PRAGMA table_info(comentarios)")]
    assert colunas == ["id", "criado", "anonimo", "nome", "texto", "pais", "estado", "citar", "organizacao"]                   # não há coluna de IP


def test_uma_tabela_da_primeira_versao_perde_a_coluna_do_ip_e_os_ips(tmp_path):
    import sqlite3

    ficheiro = tmp_path / "velha.sqlite3"
    with sqlite3.connect(ficheiro) as lig:
        lig.execute("CREATE TABLE comentarios(id TEXT PRIMARY KEY, criado BIGINT NOT NULL, anonimo INTEGER NOT NULL, nome TEXT NOT NULL, texto TEXT NOT NULL, ip TEXT NOT NULL)")
        lig.execute("INSERT INTO comentarios VALUES ('a', 1800000000, 1, '', 'Um comentário antigo', '203.0.113.7')")
    cm = Comentarios(caminho=ficheiro)
    assert cm.para_admin() == [{"id": "a", "pais": "??", "texto": "Um comentário antigo", "estado": "novo", "citar": False, "organizacao": ""}]       # o texto fica; do IP já nada
    cm.criar("Um novo, depois da migração", True, "", "BR")
    with sqlite3.connect(ficheiro) as lig:
        assert "ip" not in [c[1] for c in lig.execute("PRAGMA table_info(comentarios)")]
        assert "203.0.113.7" not in str(lig.execute("SELECT * FROM comentarios").fetchall())
    assert Comentarios(caminho=ficheiro).total() == 2                                          # abrir outra vez não parte nada


def test_o_limite_horario():
    lh = LimiteHorario(2, janela_s=60)
    assert lh.permitir("a", 0) and lh.permitir("a", 1) and not lh.permitir("a", 2) and lh.permitir("b", 2)
    assert lh.permitir("a", 100)                              # a janela passou


def test_um_comentario_conta_se_nas_metricas_sem_texto(c):
    comentar(c, "O meu segredo é 4242 4242", anonimo=False, nome="Joana")
    resumo = c.app.state.servico.metricas.evolucao(1)
    painel = next(p for p in resumo["paineis"] if p["id"] == "comentarios")
    assert {s["nome"]: sum(s["valores"]) for s in painel["series"]} == {"Com nome": 1}
    assert "segredo" not in json.dumps(resumo) and "Joana" not in json.dumps(resumo)


# ------------------------------------------------------------------ a pagina de privacidade e o SEO
@pytest.mark.parametrize("lg", list(i18n.LINGUAS))
def test_a_privacidade_explica_os_comentarios_e_o_pais_em_todas_as_linguas(lg):
    p = textos_legais.pagina("privacidade", lg)
    ultima = p["seccoes"][-1]
    assert ultima["titulo"] and len(ultima["paragrafos"]) == 3
    assert "PT" in ultima["paragrafos"][0] and "GitHub" in ultima["paragrafos"][2]
    assert "90" not in ultima["paragrafos"][0]                    # já não há prazo para apagar IPs: não se guardam


@pytest.mark.parametrize("lg", list(i18n.LINGUAS))
def test_a_privacidade_diz_como_retirar_a_autorizacao_so_com_as_vias_que_existem(lg, monkeypatch):
    monkeypatch.delenv("CONTACTO_EMAIL", raising=False)
    c = legal_opiniao.CITACAO[lg]
    sem = textos_legais.pagina("privacidade", lg)["seccoes"][-1]["paragrafos"][1]
    assert sem == f"{c['texto']} {c['sem_email']}" and "@" not in sem and "{" not in sem
    monkeypatch.setenv("CONTACTO_EMAIL", "ola@exemplo.pt")
    com = textos_legais.pagina("privacidade", lg)["seccoes"][-1]["paragrafos"][1]
    assert com.startswith(c["texto"]) and "ola@exemplo.pt" in com and c["sem_email"] not in com and "{" not in com


def test_as_paginas_dos_visitantes_existem_mas_ficam_fora_do_google_e_do_sitemap(c):
    for caminho in ("/comentarios", "/opiniao", "/reportar-problema"):
        r = c.get(caminho)
        assert r.status_code == 200 and "noindex" in r.text, caminho
        assert caminho not in c.get("/sitemap.xml").text
        assert c.get(f"/en{caminho}").status_code == 200
    # o blog (B9) tambem fica aqui por agora, sem nenhum artigo a serio ainda: ver tests/test_web_blog.py
    assert set(seo.SEM_INDICE) == {"/comentarios", "/opiniao", "/reportar-problema", "/blog", "/blog-em-breve"} and not set(seo.SEM_INDICE) & set(seo.ROTAS)


# ------------------------------------------------------------------ o painel: país e texto, nada mais
@pytest.fixture
def admin(tmp_path, monkeypatch):
    monkeypatch.setenv("ADMIN_TOKEN", TOKEN)
    monkeypatch.setenv("CLAUDE_TOKEN", LEITURA)
    return _cliente(tmp_path)


def test_o_painel_so_mostra_pais_e_texto(admin):
    comentar(admin, "Texto para o dono ler", anonimo=False, nome="Fulano")
    admin.post("/api/comentarios", json={"texto": "Outro, vindo de Espanha", "anonimo": True, "nome": "", "site": ""}, headers={"CF-IPCountry": "es"})
    assert admin.get("/api/admin/comentarios").status_code == 404                              # sem sessao: nao existe
    admin.post("/api/admin/entrar", json={"token": TOKEN})
    d = admin.get("/api/admin/comentarios").json()
    assert d["total"] == 2 and all(set(i) == {"id", "pais", "texto", "estado", "citar", "organizacao"} for i in d["itens"])
    assert {i["texto"]: i["pais"] for i in d["itens"]} == {"Texto para o dono ler": "??", "Outro, vindo de Espanha": "ES"}   # sem cabeçalho: «??»
    assert "Fulano" not in json.dumps(d) and "testclient" not in json.dumps(d)                 # nem quem escreveu nem o IP


def test_o_pais_so_aceita_o_codigo_de_duas_letras(admin):
    for cabecalho in ("PT<script>", "XX", "portugal"):                     # 3 comentarios: é o máximo por IP e hora
        admin.post("/api/comentarios", json={"texto": f"Cabeçalho {cabecalho or 'vazio'} aqui", "anonimo": True, "nome": "", "site": ""}, headers={"CF-IPCountry": cabecalho})
    admin.post("/api/admin/entrar", json={"token": TOKEN})
    assert {i["pais"] for i in admin.get("/api/admin/comentarios").json()["itens"]} == {"??"}


def test_so_o_dono_apaga_e_a_leitura_so_ve(admin):
    comentar(admin, "Comentário a apagar depois")
    id_ = admin.get("/api/comentarios").json()["itens"][0]["id"]
    ler = {"Authorization": f"Bearer {LEITURA}"}
    assert admin.get("/api/admin/comentarios", headers=ler).status_code == 200
    assert admin.delete(f"/api/admin/comentarios/{id_}", headers=ler).status_code == 404       # por bearer só há GET
    admin.post("/api/admin/entrar", json={"token": LEITURA})
    assert admin.delete(f"/api/admin/comentarios/{id_}").status_code == 403                    # a leitura nao apaga
    admin.post("/api/admin/sair")
    admin.post("/api/admin/entrar", json={"token": TOKEN})
    assert admin.delete(f"/api/admin/comentarios/{id_}").status_code == 204
    assert admin.delete(f"/api/admin/comentarios/{id_}").status_code == 404
    assert admin.get("/api/comentarios").json()["total"] == 0


# ------------------------------------------------------------------ a autorização para citar (#355)
def test_sem_autorizacao_o_painel_diz_nao_citar_e_nem_guarda_a_organizacao(admin):
    comentar(admin, "Sem dizer nada sobre citar")
    comentar(admin, "Com organização mas sem autorizar", organizacao="escola")
    comentar(admin, "Podem citar, somos um clube", citar=True, organizacao="clube")
    publico = admin.get("/api/comentarios")
    assert all(set(i) == {"id", "criado", "anonimo", "nome", "visitante", "texto"} for i in publico.json()["itens"])       # a página pública não o mostra
    assert '"citar"' not in publico.text and "organizacao" not in publico.text
    admin.post("/api/admin/entrar", json={"token": TOKEN})
    d = admin.get("/api/admin/comentarios").json()["itens"]
    assert {i["texto"]: (i["citar"], i["organizacao"]) for i in d} == {
        "Sem dizer nada sobre citar": (False, ""), "Com organização mas sem autorizar": (False, ""), "Podem citar, somos um clube": (True, "clube")}


def test_so_o_dono_retira_a_autorizacao_e_ninguem_a_da_pelo_painel(admin):
    comentar(admin, "Podem citar este texto", citar=True, organizacao="escola")
    id_ = admin.get("/api/comentarios").json()["itens"][0]["id"]
    admin.post("/api/admin/entrar", json={"token": LEITURA})
    assert admin.post(f"/api/admin/comentarios/{id_}/nao-citar").status_code == 403
    admin.post("/api/admin/sair")
    admin.post("/api/admin/entrar", json={"token": TOKEN})
    assert admin.post(f"/api/admin/comentarios/{id_}/nao-citar").json() == {"citar": False}
    assert admin.post("/api/admin/comentarios/nao-existe/nao-citar").status_code == 404
    admin.patch(f"/api/admin/comentarios/{id_}", json={"estado": "lido", "citar": True})             # um campo a mais não a volta a dar
    i = admin.get("/api/admin/comentarios").json()["itens"][0]
    assert (i["citar"], i["organizacao"], i["estado"]) == (False, "", "lido")
    assert admin.get("/api/admin/auditoria").json()["itens"][1]["texto"] == "Retirou a autorização para citar um comentário"


def test_um_tipo_de_organizacao_inventado_e_recusado_e_a_lista_do_formulario_e_a_mesma(c):
    assert comentar(c, citar=True, organizacao="Escola da Maria").status_code == 422
    assert c.get("/api/comentarios").json()["total"] == 0
    fonte = (Path(__file__).resolve().parents[1] / "src/web/frontend/src/Comentarios.tsx").read_text(encoding="utf-8")
    lista = re.search(r"export const ORGANIZACOES = \[(.*?)\];", fonte, re.S)[1]
    assert tuple(re.findall(r'"(\w+)"', lista)) == opiniao.ORGANIZACOES
    assert all(f"web_op_org_{o}" in c.get("/api/textos/pt").json()["textos"] for o in opiniao.ORGANIZACOES)


# ------------------------------------------------------------------ problemas -> GitHub
PROBLEMA = {"resumo": "O botão Gerar não faz nada", "descricao": "Carrego em Gerar e nada acontece depois do template.", "passos": "1. carregar\n2. gerar",
            "tecnica": "Chrome 150 / 1440x900", "pagina": "/"}


@pytest.fixture
def gh(tmp_path, monkeypatch):
    """Um cliente com o GitHub ligado e um `criar_issue` falso (o GitHub nunca é chamado a sério)."""
    monkeypatch.setenv("GITHUB_ISSUES_TOKEN", "github_pat_segredo_do_teste")
    monkeypatch.setenv("GITHUB_REPO", "dono/repositorio")
    cl = _cliente(tmp_path)
    chamadas = []

    def falso(token, repo, titulo, corpo):
        chamadas.append((token, repo, titulo, corpo))
        return 42
    cl.app.state.servico.criar_issue = falso
    cl.chamadas = chamadas
    return cl


def test_sem_token_a_funcao_esta_desligada_e_diz_se(c):
    assert c.get("/api/publico").json()["problemas"] is False
    r = c.post("/api/problemas", json=PROBLEMA)
    assert r.status_code == 503 and r.json()["detail"] == i18n.TEXTOS["pt"]["web_bug_indisponivel"]


def test_com_token_cria_o_issue_e_devolve_o_numero(gh):
    assert gh.get("/api/publico").json()["problemas"] is True
    r = gh.post("/api/problemas", json=PROBLEMA, headers={"X-Lingua": "en"})
    assert r.status_code == 201 and r.json() == {"numero": 42}
    token, repo, titulo, corpo = gh.chamadas[0]
    assert (token, repo, titulo) == ("github_pat_segredo_do_teste", "dono/repositorio", "O botão Gerar não faz nada")
    assert "Carrego em Gerar" in corpo and "Chrome 150" in corpo and "Língua: en" in corpo and "Versão:" in corpo
    assert "testclient" not in corpo and "github_pat" not in corpo and "github_pat" not in r.text      # nem o IP nem o token
    assert gh.app.state.servico.metricas.evolucao(1) and "O botão" not in json.dumps(gh.app.state.servico.metricas.evolucao(1))


def test_problema_demasiado_curto_e_recusado(gh):
    r = gh.post("/api/problemas", json={**PROBLEMA, "descricao": "mau"})
    assert r.status_code == 422 and r.json()["detail"] == i18n.TEXTOS["pt"]["web_bug_curto"] and not gh.chamadas


def test_o_isco_dos_problemas_nao_cria_nada(gh):
    assert gh.post("/api/problemas", json={**PROBLEMA, "site": "x"}).status_code == 201 and not gh.chamadas


def test_no_maximo_tres_problemas_por_ip_e_hora(gh):
    assert [gh.post("/api/problemas", json=PROBLEMA).status_code for _ in range(4)] == [201, 201, 201, 429]
    assert len(gh.chamadas) == 3


def test_se_o_github_falha_o_visitante_nao_ve_detalhes(gh):
    def estraga(*_):
        raise github_issues.ErroGithub("HTTPError")
    gh.app.state.servico.criar_issue = estraga
    r = gh.post("/api/problemas", json=PROBLEMA)
    assert r.status_code == 502 and r.json()["detail"] == i18n.TEXTOS["pt"]["web_bug_falhou"] and "HTTPError" not in r.text


# ------------------------------------------------------------------ github_issues: o texto de terceiros nunca é interpretado
def test_o_titulo_nao_notifica_ninguem_nem_faz_markdown():
    t = github_issues.neutralizar_titulo("## @dono olha para #123\n\n```x")
    assert "@​" in t and "#​" in t and "\n" not in t and not t.startswith("#")
    assert github_issues.neutralizar_titulo("   ") == "Problema reportado no site" and len(github_issues.neutralizar_titulo("a" * 500)) <= 100


def test_o_corpo_vai_em_blocos_de_codigo_com_vedacao_maior_que_o_texto():
    corpo = github_issues.corpo_do_issue("Feche ````` e depois @dono ![x](http://evil) #1", "", "", "3.51.0", "pt", "/")
    assert "``````text\nFeche" in corpo                          # vedação de 6 crases: o texto tem uma sequência de 5
    assert "### Como repetir" not in corpo and "### Informação técnica" in corpo
    assert github_issues.bloco("a ``` b").startswith("````text")


def test_criar_issue_envia_o_pedido_certo_e_nunca_deixa_o_token_nos_erros():
    pedidos = []

    class Resposta:
        def __enter__(self):
            return self

        def __exit__(self, *_):
            return False

        def read(self):
            return b'{"number": 7, "html_url": "https://github.com/x/y/issues/7"}'

    def abre(req, timeout):
        pedidos.append((req, timeout))
        return Resposta()
    assert github_issues.criar_issue("tok", "dono/repo", "T", "B", abrir=abre) == 7
    req, timeout = pedidos[0]
    assert req.full_url == "https://api.github.com/repos/dono/repo/issues" and timeout == 10 and req.get_method() == "POST"
    assert req.get_header("Authorization") == "Bearer tok"
    assert json.loads(req.data) == {"title": "T", "body": "B", "labels": ["bug-do-site"]}

    def recusa(req, timeout):
        raise urllib.error.HTTPError(req.full_url, 401, "Bad credentials tok", {}, None)
    with pytest.raises(github_issues.ErroGithub) as e:
        github_issues.criar_issue("tok", "dono/repo", "T", "B", abrir=recusa)
    assert str(e.value) == "HTTPError" and "tok" not in str(e.value)
    with pytest.raises(github_issues.ErroGithub):
        github_issues.criar_issue("tok", "dono/repo", "T", "B", abrir=lambda r, timeout: type("R", (), {"__enter__": lambda s: s, "__exit__": lambda s, *a: False, "read": lambda s: b"nao json"})())


@pytest.mark.parametrize("valor, esperado", [("dono/repo", "dono/repo"), ("dono/re.po-1_x", "dono/re.po-1_x"), ("sem-barra", ""), ("a/b/c", ""), ("../x", ""),
                                             ("dono/repo ", "dono/repo"), ("dono/repo;rm", ""), ("", "")])
def test_so_aceita_um_repositorio_valido(monkeypatch, valor, esperado):
    monkeypatch.setenv("GITHUB_REPO", valor)
    assert config.github_repo() == esperado


def test_o_token_nunca_aparece_nas_respostas_publicas(gh):
    for caminho in ("/api/publico", "/health", "/api/openapi.json"):
        assert "github_pat" not in gh.get(caminho).text


# ------------------------------------------------------------------ a tabela a sério, no Postgres (TEST_DATABASE_URL: um Postgres descartável)
URL_PG = os.environ.get("TEST_DATABASE_URL", "")


@pytest.mark.skipif(not URL_PG, reason="sem TEST_DATABASE_URL")
def test_postgres_comentarios_criar_listar_paginar_apagar_e_migrar():
    import psycopg

    with psycopg.connect(URL_PG, autocommit=True) as lig:                                     # uma tabela da 1.ª versao (com IP) a migrar
        lig.execute("DROP TABLE IF EXISTS comentarios")
        lig.execute("CREATE TABLE comentarios(id TEXT PRIMARY KEY, criado BIGINT NOT NULL, anonimo INTEGER NOT NULL, nome TEXT NOT NULL, texto TEXT NOT NULL, ip TEXT NOT NULL)")
        lig.execute("INSERT INTO comentarios VALUES ('velho', 1800000000, 1, '', 'Antigo com IP', '203.0.113.7')")
    t = [1_800_000_000]
    cm = Comentarios(url_bd=URL_PG, relogio=lambda: t[0])
    assert cm.para_admin() == [{"id": "velho", "pais": "??", "texto": "Antigo com IP", "estado": "novo", "citar": False, "organizacao": ""}]
    with psycopg.connect(URL_PG) as lig:
        colunas = {c for (c,) in lig.execute("SELECT column_name FROM information_schema.columns WHERE table_name='comentarios'").fetchall()}
    assert colunas == {"id", "criado", "anonimo", "nome", "texto", "pais", "estado", "citar", "organizacao"}                    # a coluna do IP desapareceu
    ids = []
    for i in range(5):
        ids.append(cm.criar(f"Comentário {i} no Postgres", i % 2 == 0, f"Nome{i}", "PT"))
    primeira = cm.publicos("", 3)
    assert len(primeira) == 3 and cm.total() == 6
    resto = cm.publicos(f'{primeira[-1]["criado"]}~{primeira[-1]["id"]}', 9)
    assert {x["id"] for x in primeira + resto} == set(ids) | {"velho"}                       # todos, sem repetir, no mesmo segundo
    assert all("pais" not in x and "ip" not in x for x in primeira + resto)
    assert cm.na_ultima_hora() >= 5
    autorizado = cm.criar("Podem citar isto", True, "", "PT", True, "escola")
    assert [(i["citar"], i["organizacao"]) for i in cm.para_admin() if i["id"] == autorizado] == [(True, "escola")]
    assert cm.nao_citar(autorizado) and not cm.nao_citar("nao-existe") and not any(i["citar"] for i in cm.para_admin())
    assert cm.apagar(autorizado)
    assert cm.apagar(ids[0]) and not cm.apagar(ids[0]) and cm.total() == 5


# ------------------------------------------------------------------ o estado de cada comentário (novo, lido, favorito, escondido)
def test_os_comentarios_novos_chegam_como_novo_e_o_dono_filtra_por_estado(admin):
    for t in ("Primeiro comentário", "Segundo comentário"):
        comentar(admin, t)
    admin.post("/api/admin/entrar", json={"token": TOKEN})
    d = admin.get("/api/admin/comentarios").json()
    assert d["por_ler"] == 2 and d["escondidos"] == 0 and {i["estado"] for i in d["itens"]} == {"novo"}
    id_ = d["itens"][0]["id"]
    assert admin.patch(f"/api/admin/comentarios/{id_}", json={"estado": "favorito"}).status_code == 200
    assert [i["id"] for i in admin.get("/api/admin/comentarios", params={"estado": "favorito"}).json()["itens"]] == [id_]
    assert admin.get("/api/admin/comentarios").json()["por_ler"] == 1
    assert len(admin.get("/api/admin/comentarios", params={"estado": "lixo"}).json()["itens"]) == 2        # um filtro inválido não filtra


def test_um_comentario_escondido_some_da_pagina_publica_mas_fica_para_o_dono(admin):
    comentar(admin, "Para esconder daqui a pouco")
    comentar(admin, "Este fica visível sempre")
    admin.post("/api/admin/entrar", json={"token": TOKEN})
    id_ = next(i["id"] for i in admin.get("/api/admin/comentarios").json()["itens"] if "esconder" in i["texto"])
    assert admin.patch(f"/api/admin/comentarios/{id_}", json={"estado": "escondido"}).status_code == 200
    publico = admin.get("/api/comentarios").json()
    assert publico["total"] == 1 and [i["texto"] for i in publico["itens"]] == ["Este fica visível sempre"]
    dono = admin.get("/api/admin/comentarios").json()
    assert dono["total"] == 2 and dono["escondidos"] == 1                                             # o dono continua a vê-lo
    admin.patch(f"/api/admin/comentarios/{id_}", json={"estado": "lido"})                             # desfaz-se
    assert admin.get("/api/comentarios").json()["total"] == 2


def test_a_paginacao_publica_ignora_os_escondidos(tmp_path):
    cm = Comentarios(caminho=tmp_path / "c.sqlite3")
    ids = [cm.criar(f"Comentário {i:02d} de teste", True, "", "PT") for i in range(6)]
    cm.definir_estado(ids[2], "escondido")
    primeira = cm.publicos("", 3)
    resto = cm.publicos(f'{primeira[-1]["criado"]}~{primeira[-1]["id"]}', 9)
    assert {x["id"] for x in primeira + resto} == set(ids) - {ids[2]} and cm.total_publico() == 5 and cm.total() == 6


def test_marcar_todos_como_lidos_e_estados_invalidos(admin):
    for t in ("Um comentário qualquer", "Outro comentário qualquer"):
        comentar(admin, t)
    admin.post("/api/admin/entrar", json={"token": TOKEN})
    id_ = admin.get("/api/admin/comentarios").json()["itens"][0]["id"]
    assert admin.patch(f"/api/admin/comentarios/{id_}", json={"estado": "apagado"}).status_code == 422
    assert admin.patch("/api/admin/comentarios/nao-existe", json={"estado": "lido"}).status_code == 404
    assert admin.post("/api/admin/comentarios/lidos").json() == {"marcados": 2}
    assert admin.get("/api/admin/comentarios").json()["por_ler"] == 0 and admin.post("/api/admin/comentarios/lidos").json() == {"marcados": 0}


def test_a_leitura_ve_os_estados_mas_nao_os_muda(admin):
    comentar(admin, "Um comentário para a leitura")
    ler = {"Authorization": f"Bearer {LEITURA}"}
    assert admin.get("/api/admin/comentarios", headers=ler).json()["por_ler"] == 1
    admin.post("/api/admin/entrar", json={"token": LEITURA})
    id_ = admin.get("/api/admin/comentarios").json()["itens"][0]["id"]
    assert admin.patch(f"/api/admin/comentarios/{id_}", json={"estado": "escondido"}).status_code == 403
    assert admin.post("/api/admin/comentarios/lidos").status_code == 403
    assert admin.get("/api/comentarios").json()["total"] == 1


def test_uma_tabela_sem_a_coluna_estado_ganha_a_e_os_antigos_ficam_novos(tmp_path):
    import sqlite3

    ficheiro = tmp_path / "meio.sqlite3"
    with sqlite3.connect(ficheiro) as lig:
        lig.execute("CREATE TABLE comentarios(id TEXT PRIMARY KEY, criado BIGINT NOT NULL, anonimo INTEGER NOT NULL, nome TEXT NOT NULL, texto TEXT NOT NULL, pais TEXT NOT NULL DEFAULT '')")
        lig.execute("INSERT INTO comentarios VALUES ('a', 1800000000, 1, '', 'Já existia', 'PT')")
    cm = Comentarios(caminho=ficheiro)
    assert cm.para_admin() == [{"id": "a", "pais": "PT", "texto": "Já existia", "estado": "novo", "citar": False, "organizacao": ""}] and cm.por_ler() == 1


# ------------------------------------------------------------------ #436 e #457: um cursor que não é nosso mostra a primeira página
CURSORES_MAUS = ["²~a", "9" * 30 + "~a", "1800000000~a\x00b", "1800000000~", "~a", "x~a", "-5~a"]


@pytest.mark.parametrize("antes", CURSORES_MAUS)
def test_um_cursor_invalido_mostra_a_primeira_pagina(c, antes):
    comentar(c)
    r = c.get("/api/comentarios", params={"antes": antes})
    assert r.status_code == 200 and len(r.json()["itens"]) == 1


def test_um_cursor_com_o_caracter_nulo_nem_chega_a_base(tmp_path, monkeypatch):
    """O SQLite aceita-o; o Postgres recusa-o com um erro (#457)."""
    cm = Comentarios(caminho=tmp_path / "c.sqlite3")
    args = []
    monkeypatch.setattr(cm, "_executar", lambda sql, a=(): args.append(a) or [])
    cm.publicos("1800000000~a\x00b")
    assert args == [(opiniao.POR_PAGINA,)]


@pytest.mark.skipif(not URL_PG, reason="sem TEST_DATABASE_URL")
@pytest.mark.parametrize("antes", CURSORES_MAUS)
def test_postgres_um_cursor_invalido_mostra_a_primeira_pagina(antes):
    cm = Comentarios(url_bd=URL_PG)
    id_ = cm.criar("Um comentário no Postgres", True, "", "PT")
    try:
        assert any(x["id"] == id_ for x in cm.publicos(antes))
    finally:
        cm.apagar(id_)
