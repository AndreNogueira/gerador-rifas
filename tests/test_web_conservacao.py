"""A Política de privacidade diz quanto tempo se guarda cada coisa (#382): compara-se, tabela a tabela e nas 22 línguas, o prazo do código com o do texto."""
import re
from datetime import date, timedelta

import pytest

pytest.importorskip("fastapi", reason="a webapp precisa do grupo `web` (uv sync)")
from core import i18n
from web import (auditoria, chaves_api, copia, guardados_codigo, historico, legal_conservacao, legal_partilhas, legal_preferencias, metricas, objetivos,
                 opiniao, partilhas, seo_bd, textos_legais)

LINGUAS = list(i18n.LINGUAS)
MARCADOR = re.compile(r"\{(\w+)\}")
# o prazo de cada tabela, em dias, tal como o código a apaga (None = nada a apaga sozinha)
PRAZOS_DO_CODIGO = {
    "comentarios": None, "guardados_codigo": guardados_codigo.DIAS, "partilhas": partilhas.DIAS, "api_pedidos": chaves_api.DIAS_PEDIDO,
    "api_levantamentos": chaves_api.DIAS_PEDIDO, "auditoria": auditoria.RETENCAO_S // 86400, "api_chaves": None, "api_uso": None,
    "eventos": metricas.RETENCAO_EVENTOS_S // 86400, "pedidos": metricas.RETENCAO_SISTEMA_S // 86400, "sistema": metricas.RETENCAO_SISTEMA_S // 86400,
    "historico_diario": None,
}


@pytest.fixture
def com_copias(monkeypatch):
    monkeypatch.setenv("DATABASE_URL", "postgresql://u:p@localhost:5432/x")
    for nome, valor in (("ENDPOINT", "https://s3.exemplo.test"), ("BUCKET", "copias"), ("REGION", "eu"), ("ACCESS_KEY_ID", "id"), ("SECRET_ACCESS_KEY", "segredo")):
        monkeypatch.setenv(f"BACKUP_S3_{nome}", valor)
    assert copia.ativa()


def _numeros(texto: str) -> set[int]:
    return {int(n) for n in re.findall(r"\d+", texto)}


def test_cada_tabela_da_base_tem_uma_linha_na_politica_ou_nao_tem_nada_dos_visitantes():
    assert set(legal_conservacao.TABELAS) == set(copia.TABELAS) | set(copia.EXCLUIDAS)
    assert {t for t, v in legal_conservacao.TABELAS.items() if v} == set(PRAZOS_DO_CODIGO)
    assert set(copia.PRAZOS) <= set(PRAZOS_DO_CODIGO) and all(PRAZOS_DO_CODIGO[t] == dias for t, (_, dias) in copia.PRAZOS.items())


@pytest.mark.parametrize("lg", LINGUAS)
def test_o_prazo_da_politica_e_o_do_codigo_tabela_a_tabela(lg, com_copias):
    ditos = legal_conservacao.paragrafos(lg)
    for tabela, dias in PRAZOS_DO_CODIGO.items():
        paragrafo, marcador = legal_conservacao.TABELAS[tabela]
        assert (marcador is None) == (dias is None), tabela
        assert dias is None or dias in _numeros(ditos[paragrafo]), (lg, tabela)
    assert not _numeros(ditos["comentarios"])                                  # sem prazo: não promete nenhum número
    # os prazos que outras secções já escreviam à mão continuam certos
    guardados = textos_legais._modulo(lg).TEXTOS["privacidade"]["seccoes"][3]["paragrafos"][1]
    assert guardados_codigo.DIAS in _numeros(guardados) and partilhas.DIAS in _numeros(legal_partilhas.TEXTOS[lg]["paragrafos"][0])


def test_mudar_um_prazo_no_codigo_muda_a_politica(monkeypatch):
    monkeypatch.setattr(chaves_api, "DIAS_PEDIDO", 45)
    assert 45 in _numeros(legal_conservacao.paragrafos("pt")["pedidos"])


@pytest.mark.parametrize("lg", LINGUAS)
def test_cada_lingua_tem_os_mesmos_paragrafos_e_marcadores_que_o_portugues(lg):
    pt, d = legal_conservacao.TEXTOS["pt"], legal_conservacao.TEXTOS[lg]
    assert list(d) == list(pt)
    for k in pt:
        assert sorted(MARCADOR.findall(d[k])) == sorted(MARCADOR.findall(pt[k])), (lg, k)
        assert d[k].strip() and (lg in ("pt", "pt-br") or d[k] != pt[k]), (lg, k)
    assert "api.drand.sh" in d["drand"] and "IP" in d["drand"]


def test_o_tempo_nas_copias_e_o_pior_caso_das_posicoes_a_serio(com_copias):
    """Uma linha apagada logo a seguir a uma cópia só sai dela quando a mesma posição volta a ser escrita: percorrem-se 60 anos de segundas-feiras."""
    escrita, pior, segunda = {}, 0, date(2026, 1, 5)
    for _ in range(60 * 52):
        p = copia.posicao(segunda)
        pior = max(pior, (segunda - escrita.get(p, segunda)).days // 7)
        escrita[p] = segunda
        segunda += timedelta(weeks=1)
    assert pior == legal_conservacao.semanas_na_copia() == copia.POSICOES == 8     # também na passagem de ano (com a semana do ano eram 13)
    assert all(max(_numeros(legal_conservacao.paragrafos(lg)["copias"])) == pior for lg in LINGUAS)     # o japonês escreve «1回»


@pytest.mark.parametrize("lg", LINGUAS)
def test_so_se_fala_do_que_esta_ligado(lg, monkeypatch, com_copias):
    com = textos_legais.privacidade(lg)["seccoes"]
    d = legal_conservacao.TEXTOS[lg]
    i = [s["titulo"] for s in com].index(d["titulo"])
    assert len(com[i]["paragrafos"]) == 7 and com[i + 1]["titulo"] == d["drand_titulo"] and not any("{" in p for s in com for p in s["paragrafos"])
    base = textos_legais._modulo(lg).TEXTOS["privacidade"]["seccoes"]
    assert (com[i - 1]["titulo"], com[i + 2]["titulo"]) == (base[4]["titulo"], base[5]["titulo"])      # entre «Base legal» e «Os seus direitos»
    assert i18n.traduzir("web_sorteio_drand", lg) in com[i + 1]["paragrafos"][0]                        # o nome do botão, tal como aparece
    for nome in ("BACKUP_S3_BUCKET", "DATABASE_URL"):
        monkeypatch.delenv(nome)
    sem = legal_conservacao.paragrafos(lg)
    assert "copias" not in sem and "partilhas" not in sem and len(sem) == 5


@pytest.mark.parametrize("lg", LINGUAS)
def test_a_politica_diz_o_que_se_guarda_do_aparelho_e_os_rascunhos(lg):
    paragrafos = [p for s in textos_legais.privacidade(lg)["seccoes"] for p in s["paragrafos"]]
    assert sum("iPhone" in p and "Windows" in p for p in paragrafos) == 1
    assert len(legal_preferencias.TEXTOS[lg]["browser"]) > 60 and any(p.startswith(legal_preferencias.TEXTOS[lg]["browser"]) for p in paragrafos)


def test_nenhum_modulo_com_tabela_ficou_de_fora():
    """As tabelas criadas nos módulos que guardam alguma coisa são as que a política conhece."""
    criadas = set()
    for m in (auditoria, chaves_api, guardados_codigo, historico, metricas, objetivos, opiniao, partilhas, seo_bd):
        criadas |= set(re.findall(r"CREATE TABLE IF NOT EXISTS (\w+)", open(m.__file__, encoding="utf-8").read()))
    assert criadas <= set(legal_conservacao.TABELAS)


# «o nome» em cada língua, na frase do código de «Os meus guardados»
NOME_DO_GUARDADO = {
    "pt": "o nome", "pt-br": "o nome", "en": "the name", "es": "el nombre", "fr": "le nom", "de": "Name", "it": "il nome", "nl": "de naam", "pl": "nazwa",
    "sv": "namnet", "cs": "název", "ro": "numele", "el": "το όνομα", "ru": "название", "tr": "ad ", "zh": "名称", "ja": "名前", "ko": "이름", "hi": "नाम",
    "ca": "el nom", "uk": "назва", "id": "nama", "vi": "tên",
}


@pytest.mark.parametrize("lg", LINGUAS)
def test_os_guardados_dizem_que_o_nome_tambem_fica_no_servidor(lg):
    """`guardados_codigo` guarda o nome e as opções: a frase da política tem de dizer as duas coisas (#283)."""
    frase = next(p for s in textos_legais.pagina("privacidade", lg)["seccoes"] for p in s["paragrafos"] if "90" in p and re.search(r"[(（]", p.split("90")[0]))
    assert NOME_DO_GUARDADO[lg] in frase, (lg, frase)
