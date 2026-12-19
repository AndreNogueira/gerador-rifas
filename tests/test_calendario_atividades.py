"""O calendário de atividades (`core/calendario_atividades.py`, bloco B7): horas (incluindo as que passam da meia-noite), a ordem dos dias (semana tipo ou
datas), atividades que se repetem em vários dias, as faixas da grelha, as sobreposições no mesmo local, a validação e o PDF (lista e grelha, A5/A4/A3)."""
import io
from dataclasses import replace

import pytest
from core import calendario_atividades as ca, i18n
from core.calendario_atividades import Atividade, Calendario, Dia
from core.motor import ErroRifas
from pypdf import PdfReader


def texto_do_pdf(pdf: bytes) -> str:
    return "\n".join(p.extract_text() or "" for p in PdfReader(io.BytesIO(pdf)).pages)


def paginas(pdf: bytes) -> int:
    return len(PdfReader(io.BytesIO(pdf)).pages)


def semana(*atividades: Atividade, dias=(Dia(0), Dia(2)), **campos) -> Calendario:
    return Calendario(dias=dias, atividades=atividades, titulo="Horário", **campos)


def erro(c: Calendario) -> str:
    with pytest.raises(ErroRifas) as e:
        ca.validar(c)
    return e.value.chave


# ------------------------------------------------------------------ horas
@pytest.mark.parametrize("hora, mins", [("00:00", 0), ("9:05", 545), ("09:05", 545), (" 23:59 ", 1439), ("12:30", 750)])
def test_as_horas_validas_dao_minutos_desde_a_meia_noite(hora, mins):
    assert ca.minutos(hora) == mins


@pytest.mark.parametrize("hora", ["24:00", "12:60", "12h30", "", "1230", "ab:cd", None, 1230])
def test_as_horas_invalidas_dao_err_calendario_hora(hora):
    with pytest.raises(ErroRifas) as e:
        ca.minutos(hora)
    assert e.value.chave == "err_calendario_hora"


def test_uma_hora_de_fim_menor_que_a_de_inicio_acaba_no_dia_seguinte_e_sem_fim_dura_o_padrao():
    assert ca.intervalo(Atividade("Arraial", "22:00", "02:00")) == (1320, 1560)
    assert ca.intervalo(Atividade("Missa", "11:00", "")) == (660, 660 + ca.DURACAO_SEM_FIM)
    assert ca.texto_hora(1560) == "02:00" and ca.texto_hora(545) == "09:05"


# ------------------------------------------------------------------ dias e programa
def test_sem_datas_os_dias_vao_pela_ordem_da_semana_a_comecar_a_segunda_ou_ao_domingo():
    c = semana(Atividade("Zumba", "18:00", "19:00", dias=(0,)), dias=(Dia(6), Dia(0), Dia(3)))
    assert ca.ordem_dos_dias(c) == [1, 2, 0]                                   # segunda, quinta, domingo
    assert ca.ordem_dos_dias(replace(c, domingo_primeiro=True)) == [0, 1, 2]   # domingo, segunda, quinta


def test_com_datas_os_dias_vao_pela_ordem_do_calendario_e_o_dia_da_semana_e_o_da_data():
    c = semana(Atividade("Abertura", "19:00", dias=(0,)), dias=(Dia(data="2027-07-12"), Dia(data="2027-07-10")))
    assert ca.ordem_dos_dias(c) == [1, 0]
    assert ca.dia_da_semana(Dia(data="2027-07-10")) == 5                         # um sábado
    assert ca.nome_do_dia(Dia(data="2027-07-10"), "pt") == "Sábado, 10/7"
    assert ca.nome_do_dia(Dia(data="2027-07-10"), "de") == "Samstag, 10.7."
    assert ca.nome_do_dia(Dia(semana=5, titulo="  Dia  da abertura "), "pt") == "Dia da abertura"


def test_uma_atividade_de_varios_dias_aparece_em_cada_um_por_hora_de_inicio():
    zumba = Atividade("Zumba", "18:00", "19:00", dias=(0, 1))
    ioga = Atividade("Ioga", "08:00", "09:00", dias=(1,))
    prog = ca.programa(semana(zumba, ioga))
    assert [(i, [a.nome for a in lista]) for i, lista in prog] == [(0, ["Zumba"]), (1, ["Ioga", "Zumba"])]


def test_os_nomes_dos_dias_existem_nas_22_linguas_e_o_brasil_usa_os_de_portugal():
    assert set(ca.DIAS_SEMANA) == set(i18n.LINGUAS) - {"pt-br"}
    assert all(len(nomes) == 7 and all(n.strip() for n in nomes) for nomes in ca.DIAS_SEMANA.values())
    assert ca.nome_da_semana(0, "pt-br") == "Segunda-feira" and ca.nome_da_semana(6, "xx") == "Sunday"


# ------------------------------------------------------------------ grelha: faixas e horas
def test_as_atividades_que_se_cruzam_ficam_lado_a_lado_e_as_outras_ocupam_a_largura_toda():
    a = Atividade("A", "10:00", "12:00")
    b = Atividade("B", "11:00", "13:00")
    c = Atividade("C", "12:00", "14:00")                                       # cruza com B, não com A: reaproveita a faixa de A
    d = Atividade("D", "15:00", "16:00")
    assert ca.faixas([a, b, c, d]) == [(0, 2), (1, 2), (0, 2), (0, 1)]


def test_a_grelha_vai_da_hora_cheia_antes_a_hora_cheia_depois_e_passa_da_meia_noite():
    c = semana(Atividade("Arraial", "21:30", "01:00", dias=(0,)), Atividade("Jantar", "19:15", "20:00", dias=(1,)))
    assert ca.horas_da_grelha(c) == (19, 25)
    assert ca.horas_da_grelha(semana(Atividade("Curta", "10:00", "10:15", dias=(0,)))) == (10, 12)   # pelo menos 2 horas


# ------------------------------------------------------------------ sobreposições
def test_so_ha_sobreposicao_no_mesmo_dia_e_no_mesmo_local_com_horas_que_se_cruzam():
    c = semana(
        Atividade("Zumba", "18:00", "19:00", "Ginásio", (0, 1)),
        Atividade("Pilates", "18:30", "19:30", " ginásio ", (0,)),              # mesmo local escrito de outra maneira: conta
        Atividade("Futebol", "18:00", "19:00", "Campo", (0,)),                  # outro local: não conta
        Atividade("Leitura", "18:00", "19:00", "", (1,)),                       # sem local: não conta
        Atividade("Ioga", "19:00", "20:00", "Ginásio", (1,)),                   # começa quando a zumba acaba: não se cruzam
    )
    assert ca.sobreposicoes(c) == [(0, "Zumba", "Pilates")]


# ------------------------------------------------------------------ validação
def test_o_exemplo_e_valido_e_nao_tem_sobreposicoes():
    for lg in ("pt", "en", "ja"):
        c = ca.exemplo(lg)
        ca.validar(c)
        assert c.lingua == lg and ca.sobreposicoes(c) == []


@pytest.mark.parametrize("mudanca, chave", [
    ({"dias": ()}, "err_calendario_dias"),
    ({"dias": tuple(Dia(k % 7, titulo=str(k)) for k in range(ca.MAX_DIAS + 1))}, "err_calendario_dias"),
    ({"dias": (Dia(0), Dia(0))}, "err_calendario_dias"),                          # o mesmo dia duas vezes
    ({"dias": (Dia(0), Dia(data="2027-07-10"))}, "err_calendario_dias"),          # uns com data e outros sem
    ({"dias": (Dia(data="2027-02-30"),)}, "err_calendario_dias"),
    ({"dias": (Dia(7),)}, "err_calendario_dias"),
    ({"atividades": ()}, "err_calendario_atividades"),
    ({"atividades": (Atividade("Zumba", "18:00", dias=(5,)),)}, "err_calendario_atividades"),   # um dia que não existe
    ({"atividades": (Atividade("Zumba", "18:00", dias=()),)}, "err_calendario_atividades"),
    ({"atividades": (Atividade("Zumba", "18:00", dias=(0, 0)),)}, "err_calendario_atividades"),
    ({"atividades": (Atividade("   ", "18:00", dias=(0,)),)}, "err_calendario_atividades"),
    ({"atividades": (Atividade("Zumba", "25:00", dias=(0,)),)}, "err_calendario_hora"),
    ({"atividades": (Atividade("Zumba", "18:00", "18:00", dias=(0,)),)}, "err_calendario_hora"),   # zero minutos
    ({"atividades": (Atividade("Zumba", "18:00", local="x" * (ca.MAX_LOCAL + 1), dias=(0,)),)}, "err_precario_texto"),
    ({"desenho": "nao_existe"}, "err_precario_texto"),
    ({"formato": "A6x4"}, "err_precario_texto"),
    ({"disposicao": "mosaico"}, "err_precario_texto"),
    ({"cores": ("#12345", "", "")}, "err_cor"),
])
def test_o_que_nao_serve_da_um_erro_traduzivel(mudanca, chave):
    c = replace(semana(Atividade("Zumba", "18:00", "19:00", dias=(0,))), **mudanca)
    assert erro(c) == chave


def test_os_erros_novos_existem_nas_22_linguas_com_os_mesmos_parametros():
    for chave, params in (("err_calendario_hora", {"hora": "25:00"}), ("err_calendario_dias", {"max": 14}),
                          ("err_calendario_atividades", {"max": 150}), ("err_calendario_cheio", {"max": 5})):
        for lg in i18n.LINGUAS:
            assert i18n.traduzir(chave, lg, **params).strip()
        assert str(params[next(iter(params))]) in i18n.traduzir(chave, "pt", **params)


# ------------------------------------------------------------------ de dicionários (a API e a app Windows)
def test_de_dict_le_o_json_da_api():
    c = ca.de_dict({"dias": [{"semana": 0}, {"semana": 2, "titulo": "Quarta"}],
                    "atividades": [{"nome": "Zumba", "inicio": "18:00", "fim": "19:00", "local": "Ginásio", "dias": [0, 1], "destaque": True}],
                    "titulo": "Ginásio", "disposicao": "grelha", "mostrar_local": False}, "en")
    assert c.dias == (Dia(0), Dia(2, titulo="Quarta")) and c.atividades[0].dias == (0, 1) and c.atividades[0].destaque
    assert c.disposicao == "grelha" and not c.mostrar_local and c.mostrar_fim and c.lingua == "en" and c.desenho == "quermesse"
    ca.validar(c)


@pytest.mark.parametrize("d, chave", [
    ([], "err_calendario_dias"),
    ({"dias": "segunda"}, "err_calendario_dias"),
    ({"dias": [{"semana": True}]}, "err_calendario_dias"),
    ({"dias": [{"semana": 0}] * (ca.MAX_DIAS + 1)}, "err_calendario_dias"),
    ({"dias": [{"semana": 0}], "atividades": [{"nome": "x", "dias": "0"}]}, "err_calendario_atividades"),
    ({"dias": [{"semana": 0}], "atividades": [{}] * (ca.MAX_ATIVIDADES + 1)}, "err_calendario_atividades"),
    ({"dias": [{"semana": 0}], "titulo": 3}, "err_precario_texto"),
    ({"dias": [{"semana": 0}], "cores": ["", ""]}, "err_precario_texto"),
])
def test_de_dict_recusa_tipos_errados(d, chave):
    with pytest.raises(ErroRifas) as e:
        ca.de_dict(d)
    assert e.value.chave == chave


# ------------------------------------------------------------------ o PDF
@pytest.mark.parametrize("disposicao", ca.DISPOSICOES)
@pytest.mark.parametrize("formato", ca.FORMATOS)
@pytest.mark.parametrize("orientacao", ca.ORIENTACOES)
def test_o_pdf_do_exemplo_sai_numa_pagina_em_todas_as_combinacoes(disposicao, formato, orientacao):
    pdf = ca.criar_pdf(replace(ca.exemplo("pt"), disposicao=disposicao, formato=formato, orientacao=orientacao))
    assert pdf.startswith(b"%PDF-") and paginas(pdf) == 1
    texto = texto_do_pdf(pdf)
    assert "Festa de Verão" in texto and "Sexta-feira" in texto and "Arraial com música" in texto


def test_a_lista_escreve_as_horas_o_local_e_respeita_as_opcoes():
    c = ca.exemplo("pt")
    texto = texto_do_pdf(ca.criar_pdf(c))
    assert "21:30–01:00" in texto and "Largo da igreja" in texto and texto.count("Arraial com música") == 2     # sexta e sábado
    sem = texto_do_pdf(ca.criar_pdf(replace(c, mostrar_fim=False, mostrar_local=False)))
    assert "21:30" in sem and "21:30–01:00" not in sem and "Largo da igreja" not in sem


def test_os_dias_saem_na_lingua_do_pdf_e_o_hindi_cai_para_o_ingles():
    assert "Freitag" in texto_do_pdf(ca.criar_pdf(ca.exemplo("de")))
    assert "Friday" in texto_do_pdf(ca.criar_pdf(ca.exemplo("hi")))                 # as fontes do PDF não têm devanágari


def test_um_programa_comprido_passa_a_varias_paginas_e_um_enorme_da_err_calendario_cheio():
    dias = tuple(Dia(data=f"2027-07-{d:02d}") for d in range(1, 15))
    ativ = tuple(Atividade(f"Atividade {k}", f"{8 + k % 12}:{(k * 7) % 60:02d}", f"{9 + k % 12}:30", f"Sala {k % 4}", (k % 14, (k + 3) % 14))
                 for k in range(ca.MAX_ATIVIDADES))
    c = Calendario(dias, ativ, "Campo de férias")
    assert 1 < paginas(ca.criar_pdf(c)) <= ca.MAX_PAGINAS
    grelha = ca.criar_pdf(replace(c, disposicao="grelha"))
    assert paginas(grelha) == 2                                                     # 7 dias por página
    with pytest.raises(ErroRifas) as e:                                              # vertical: menos colunas por página do que horizontal (o normal)
        ca.criar_pdf(replace(c, formato="A5", orientacao="vertical"))
    assert e.value.chave == "err_calendario_cheio"


def test_um_texto_que_o_pdf_nao_escreve_da_err_precario_texto():
    c = replace(ca.exemplo("pt"), titulo="नमस्ते")
    assert erro(c) == "err_precario_texto"


def test_o_pdf_e_o_mesmo_para_o_mesmo_pedido():
    c = ca.exemplo("pt")
    assert ca.criar_pdf(c) == ca.criar_pdf(c)


# ------------------------------------------------------------------ período (manhã/tarde, em vez de hora exata)
def test_periodo_e_alternativa_a_hora_exata_na_lista_e_na_grelha():
    c = semana(Atividade("Biblioteca municipal", periodo="manha", dias=(0,)), Atividade("Quizz", periodo="tarde", dias=(0,)))
    texto = texto_do_pdf(ca.criar_pdf(c))
    assert "Manhã" in texto and "Tarde" in texto and "08:00" not in texto
    grelha = texto_do_pdf(ca.criar_pdf(replace(c, disposicao="grelha")))
    assert "Manhã" in grelha and "Tarde" in grelha


def test_periodo_entra_na_ordem_e_nas_sobreposicoes_como_hora_exata():
    tarde, manha = Atividade("A", periodo="tarde", dias=(0,)), Atividade("B", "09:00", "10:00", dias=(0,))
    c = semana(tarde, manha)                                                        # a de hora exata (9h) vem primeiro do que "tarde" (13h)
    assert [a.nome for _, doDia in ca.programa(c) if doDia for a in doDia][:2] == ["B", "A"]
    cruzam = semana(Atividade("A", periodo="manha", local="Sala", dias=(0,)), Atividade("B", "09:00", "10:00", local="Sala", dias=(0,)))
    assert ca.sobreposicoes(cruzam) == [(0, "A", "B")]


@pytest.mark.parametrize("periodo", ["manha", "tarde"])
def test_periodo_com_hora_exata_ao_mesmo_tempo_da_erro(periodo):
    assert erro(semana(Atividade("A", inicio="09:00", periodo=periodo, dias=(0,)))) == "err_calendario_atividades"
    assert erro(semana(Atividade("A", fim="10:00", periodo=periodo, dias=(0,)))) == "err_calendario_atividades"


def test_periodo_desconhecido_da_erro():
    assert erro(semana(Atividade("A", periodo="noite", dias=(0,)))) == "err_calendario_atividades"


def test_periodo_cai_para_ingles_quando_as_fontes_nao_tem_as_letras():
    c = replace(ca.exemplo("hi"), atividades=(Atividade("A", periodo="manha", dias=(0,)),))
    assert "Morning" in texto_do_pdf(ca.criar_pdf(c))


# ------------------------------------------------------------------ dias que não contam (feriados/interrupções)
def test_dia_que_nao_conta_fica_em_branco_sem_traco_nem_atividades():
    com_tudo = texto_do_pdf(ca.criar_pdf(semana(Atividade("Aula", "09:00", dias=(0, 1)))))
    assert "—" not in com_tudo                                                      # os dois dias têm atividade
    sem_nada = texto_do_pdf(ca.criar_pdf(semana(Atividade("Aula", "09:00", dias=(0,)), dias=(Dia(0), Dia(2)))))
    assert "—" in sem_nada                                                          # o dia 2 não tem nada mas conta: fica o traço
    feriado = texto_do_pdf(ca.criar_pdf(semana(Atividade("Aula", "09:00", dias=(0,)), dias=(Dia(0), Dia(2, conta=False)))))
    assert "—" not in feriado                                                       # o dia 2 não conta: nem traço nem atividade


def test_atividade_num_dia_que_nao_conta_da_erro():
    assert erro(semana(Atividade("A", "09:00", dias=(1,)), dias=(Dia(0), Dia(2, conta=False)))) == "err_calendario_atividades"


def test_de_dict_le_periodo_e_conta_com_omissao_antiga():
    c = ca.de_dict({"dias": [{"semana": 0, "conta": False}, {"semana": 1}],
                    "atividades": [{"nome": "A", "periodo": "tarde", "dias": [1]}]})
    assert c.dias[0].conta is False and c.dias[1].conta is True and c.atividades[0].periodo == "tarde"
    antigo = ca.de_dict({"dias": [{"semana": 0}], "atividades": [{"nome": "A", "inicio": "09:00", "dias": [0]}]})  # sem periodo/conta: como antes
    assert antigo.dias[0].conta is True and antigo.atividades[0].periodo == ""
