"""O catálogo do preçário (`core/precario_catalogo.py` + `precario_dados.py`): os dados estão completos nas 23 línguas, a região filtra, as ocasiões apontam para desenhos e artigos que existem."""
import pytest
from core import galeria, i18n, letras, precario_catalogo as cat

LINGUAS = list(i18n.LINGUAS)


def test_os_dados_cobrem_todas_as_linguas_do_site():
    assert set(cat.LINGUAS) == set(LINGUAS)
    for item in (*cat.CATEGORIAS.values(), *cat.ARTIGOS.values(), *cat.OCASIOES.values()):
        assert set(item.nomes) == set(LINGUAS), item.id
        assert all(n.strip() and len(n) <= cat.MAX_NOME and "|" not in n for n in item.nomes.values()), item.id


def test_os_artigos_que_a_lingua_nao_oferece_levam_o_nome():
    # um combo que já os tem mantém-se ao mudar de língua (#461): a interface precisa do nome, nunca do código
    c = cat.catalogo("en")
    oferecidos = {a["id"] for x in c["categorias"] for a in x["artigos"]}
    fora = {a["id"]: a for a in c["fora"]}
    assert fora["bifana"]["nome"] == "Bifana" and fora["bifana"]["categoria"] in cat.CATEGORIAS
    assert not oferecidos & set(fora) and oferecidos | set(fora) == set(cat.ARTIGOS)


def test_o_tamanho_do_catalogo():
    assert len(cat.ARTIGOS) >= 90 and len(cat.OCASIOES) >= 12 and len(cat.CATEGORIAS) == 8
    assert {a.categoria for a in cat.ARTIGOS.values()} == set(cat.CATEGORIAS) - {"menus"}      # nenhuma categoria vazia (os «Menus e combos» só têm os combos que a pessoa junta)


def test_as_ocasioes_usam_desenhos_da_galeria_artigos_que_existem_e_meses_validos():
    for o in cat.OCASIOES.values():
        assert o.desenho in galeria.POR_ID, o.id
        assert o.meses and all(1 <= m <= 12 for m in o.meses) and 5 <= len(o.artigos) <= 14 and len(set(o.artigos)) == len(o.artigos), o.id
        for a in o.artigos:
            assert a in cat.ARTIGOS, (o.id, a)
            if o.regiao:                                                           # uma ocasião de uma região só leva artigos dela ou gerais
                assert cat.ARTIGOS[a].regiao in ("", o.regiao), (o.id, a)


def test_a_regiao_filtra_artigos_e_ocasioes():
    pt = {a.id for a in cat.artigos_da_lingua("pt")}
    br = {a.id for a in cat.artigos_da_lingua("pt-br")}
    en = {a.id for a in cat.artigos_da_lingua("en")}
    assert {"bifana", "caldo_verde", "imperial", "pastel_de_nata"} <= pt and not ({"coxinha", "quentao", "chopp"} & pt)
    assert {"coxinha", "quentao", "chopp", "pamonha", "brigadeiro"} <= br and not ({"bifana", "caldo_verde", "imperial"} & br)
    assert not ({"bifana", "coxinha"} & en) and {"agua", "cerveja", "bolo"} <= pt & br & en
    assert "santos_populares" in {o.id for o in cat.ocasioes_da_lingua("pt")} and "santos_populares" not in {o.id for o in cat.ocasioes_da_lingua("pt-br")}
    assert "festa_junina" in {o.id for o in cat.ocasioes_da_lingua("pt-br")} and "festa_junina" not in {o.id for o in cat.ocasioes_da_lingua("en")}


def test_a_ocasiao_da_epoca():
    assert cat.ocasiao_da_epoca(6, "pt").id == "santos_populares" and cat.ocasiao_da_epoca(6, "pt-br").id == "festa_junina" and cat.ocasiao_da_epoca(6, "en").id == "festa_popular"
    assert cat.ocasiao_da_epoca(12, "en").id == "natal" and cat.ocasiao_da_epoca(11, "pt").id == "magusto" and cat.ocasiao_da_epoca(11, "en").id == "natal"
    assert cat.ocasiao_da_epoca(10, "ja").id == "halloween" and cat.ocasiao_da_epoca(1, "pt").id == "inverno"
    assert all(cat.ocasiao_da_epoca(m, lg) is not None for m in range(1, 13) for lg in ("pt", "pt-br", "en"))                  # todo o mês tem uma sugestão


def test_nomes_por_lingua_e_o_pt_br_deriva_do_pt_ou_tem_o_seu():
    a = cat.ARTIGOS["sumo"]
    assert cat.nome(a, "pt") == "Sumo" and cat.nome(a, "pt-br") == "Suco" and cat.nome(a, "en") == "Juice" and cat.nome(a, "xx") == "Juice"
    assert cat.nome(cat.ARTIGOS["gelado"], "pt-br") == "Sorvete" and cat.nome(cat.ARTIGOS["agua"], "pt-br") == "Água"
    assert cat.nome(cat.ARTIGOS["bifana"], "ja") == "Bifana" and cat.nome(cat.OCASIOES["santos_populares"], "de") == "Santos Populares"      # nomes próprios


def test_o_nome_para_o_pdf_cai_para_o_ingles_se_a_letra_nao_existe():
    a = cat.ARTIGOS["cerveja"]
    assert cat.nome(a, "hi") == "बीयर" and cat.nome_imprimivel(a, "hi") == "Beer"                   # o PDF não tem devanágari
    assert cat.nome_imprimivel(a, "ja") == "ビール" and cat.nome_imprimivel(a, "ru") == "Пиво" and cat.nome_imprimivel(a, "vi") == "Bia"
    for lg in LINGUAS:
        for item in (*cat.ARTIGOS.values(), *cat.OCASIOES.values(), *cat.CATEGORIAS.values()):
            assert not letras.em_falta(cat.nome_imprimivel(item, lg)), (lg, item.id)


def test_o_catalogo_para_a_interface():
    c = cat.catalogo("pt-br", 6)
    assert [x["id"] for x in c["categorias"]] == list(cat.CATEGORIAS) and c["sugerida"] == "festa_junina"
    ids = {a["id"] for x in c["categorias"] for a in x["artigos"]}
    assert "coxinha" in ids and "bifana" not in ids and all(a["emoji"] for x in c["categorias"] for a in x["artigos"])
    junina = next(o for o in c["ocasioes"] if o["id"] == "festa_junina")
    assert set(junina["artigos"]) <= ids and junina["desenho"] == "arraial" and cat.catalogo("en")["sugerida"] == ""
    assert "bifana" in {a["id"] for x in cat.catalogo("pt")["categorias"] for a in x["artigos"]}


@pytest.mark.parametrize("lg", LINGUAS)
def test_cada_lingua_tem_o_catalogo_completo_com_nomes_diferentes_do_id(lg):
    c = cat.catalogo(lg)
    assert len(c["ocasioes"]) >= 12 and sum(len(x["artigos"]) for x in c["categorias"]) >= 60
    assert all(x["nome"].strip() for x in c["categorias"])


def test_cada_artigo_oferece_ate_5_imagens_sem_repetir_e_a_primeira_e_a_de_omissao():
    for a in cat.ARTIGOS.values():
        noto = tuple(i for i in a.icones if ":" not in i)                 # as curadas em precario_dados.ICONES (o Noto Emoji)
        assert (1 <= len(noto) <= cat.MAX_ICONES and 1 <= len(a.icones) <= cat.MAX_ICONES_TOTAL
                and len(set(a.icones)) == len(a.icones) and a.icones[0] == a.emoji), a.id
    assert sum(len(a.icones) > 1 for a in cat.ARTIGOS.values()) == len(cat.ARTIGOS)              # todos têm alternativas
    c = cat.catalogo("pt")
    assert all(x["icones"][0] == x["emoji"] for k in c["categorias"] for x in k["artigos"])


def test_fontes_usadas_so_conta_as_que_pedem_credito():
    assert cat.fontes_usadas(["1f382", "fluent:1f382"]) == set()                       # Noto e Fluent nunca pedem
    assert cat.fontes_usadas(["twemoji:1f382"]) == {"twemoji"}
    assert cat.fontes_usadas(["openmoji:1f382", "twemoji:1f382", "1f382"]) == {"openmoji", "twemoji"}
    assert cat.fontes_usadas([]) == set()
    assert cat.fontes_usadas(["naoexiste:1f382"]) == set()                             # fonte desconhecida: ignora, não rebenta


def test_texto_creditos_vazio_sem_fontes_a_creditar_e_filtra_outra_vez_por_seguranca():
    assert cat.texto_creditos(set(), "pt") == ""
    assert cat.texto_creditos({"fluent"}, "pt") == ""                                   # mesmo passando por fora de fontes_usadas
    assert cat.texto_creditos({"naoexiste"}, "pt") == ""
    t = cat.texto_creditos({"openmoji"}, "pt")
    assert t == "Ícones: OpenMoji (CC BY-SA 4.0)"
    t2 = cat.texto_creditos({"openmoji", "twemoji"}, "en")
    assert t2 == "Icons: OpenMoji (CC BY-SA 4.0), Twemoji (CC BY 4.0)"                   # ordem alfabética da fonte, estável

