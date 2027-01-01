"""O ficheiro para a agenda (`core/agenda.py`, #517): a RFC 5545 (CRLF, dobragem a 75 octetos, TEXT escapado) e a hora certa (UTC a partir do desvio)."""
from datetime import datetime, timezone

import pytest
from core import agenda, cartaz as cz
from core.motor import ErroRifas

AGORA = datetime(2027, 1, 2, 3, 4, 5, tzinfo=timezone.utc)


def ler(dados: bytes) -> dict:
    """As propriedades do evento, já desdobradas."""
    texto = dados.decode("utf-8").replace("\r\n ", "")
    return dict(linha.split(":", 1) for linha in texto.split("\r\n") if linha)


def desfazer(valor: str) -> str:
    saida, i = "", 0
    while i < len(valor):
        if valor[i] == "\\":
            saida += "\n" if valor[i + 1] in "nN" else valor[i + 1]
            i += 2
        else:
            saida += valor[i]
            i += 1
    return saida


def erro(**kw) -> str:
    with pytest.raises(ErroRifas) as e:
        agenda.criar("Festa", **kw)
    return e.value.chave


def test_estrutura_crlf_e_campos_obrigatorios():
    dados = agenda.criar("Festa", "2027-07-10", "19:00", "23:00", agora=AGORA)
    assert dados.startswith(b"BEGIN:VCALENDAR\r\nVERSION:2.0\r\nPRODID:") and dados.endswith(b"END:VEVENT\r\nEND:VCALENDAR\r\n")
    assert b"\n" not in dados.replace(b"\r\n", b"")                          # nunca um LF ou CR soltos
    p = ler(dados)
    assert p["DTSTAMP"] == "20270102T030405Z" and p["UID"].endswith("@gerador-de-rifas") and p["SUMMARY"] == "Festa"
    assert "METHOD" not in p and "LOCATION" not in p and "DESCRIPTION" not in p and "URL" not in p


def test_a_hora_vai_em_utc_com_o_desvio_do_dia():
    verao = ler(agenda.criar("F", "2027-07-10", "19:00", "23:30", desvio_inicio=60, desvio_fim=60))          # Lisboa no verão
    assert (verao["DTSTART"], verao["DTEND"]) == ("20270710T180000Z", "20270710T223000Z")
    inverno = ler(agenda.criar("F", "2027-12-10", "19:00", "23:30"))
    assert inverno["DTSTART"] == "20271210T190000Z"
    brasil = ler(agenda.criar("F", "2027-07-10", "22:00", "23:00", desvio_inicio=-180, desvio_fim=-180))      # o dia em UTC é o seguinte
    assert (brasil["DTSTART"], brasil["DTEND"]) == ("20270711T010000Z", "20270711T020000Z")
    india = ler(agenda.criar("F", "2027-07-10", "09:00", desvio_inicio=330, desvio_fim=330))
    assert (india["DTSTART"], india["DTEND"]) == ("20270710T033000Z", "20270710T063000Z")


def test_depois_da_meia_noite_sem_fim_e_com_a_mudanca_da_hora():
    noite = ler(agenda.criar("F", "2027-12-31", "22:00", "02:00"))
    assert (noite["DTSTART"], noite["DTEND"]) == ("20271231T220000Z", "20280101T020000Z")
    sem_fim = ler(agenda.criar("F", "2027-07-10", "19:00", desvio_inicio=60))
    assert sem_fim["DTEND"] == "20270710T210000Z"                            # 3 horas, em UTC
    # de 30 para 31 de outubro de 2027 Lisboa atrasa o relógio: das 23:00 (+1) às 03:00 (+0) são 5 horas
    muda = ler(agenda.criar("F", "2027-10-30", "23:00", "03:00", desvio_inicio=60, desvio_fim=0))
    assert (muda["DTSTART"], muda["DTEND"]) == ("20271030T220000Z", "20271031T030000Z")


def test_o_desvio_local_segue_a_hora_de_verao(monkeypatch):
    import time
    if not hasattr(time, "tzset"):
        pytest.skip("sem tzset (Windows): o fuso é o do sistema")
    monkeypatch.setenv("TZ", "Europe/Lisbon")
    time.tzset()
    try:
        assert agenda.desvio_local(datetime(2027, 7, 10, 19)) == 60
        assert agenda.desvio_local(datetime(2027, 1, 10, 19)) == 0
    finally:
        monkeypatch.undo()
        time.tzset()


def test_sem_hora_e_o_dia_inteiro_sem_fusos():
    p = ler(agenda.criar("F", "2028-02-28", desvio_inicio=600))
    assert p["DTSTART;VALUE=DATE"] == "20280228" and p["DTEND;VALUE=DATE"] == "20280229"   # o fim já não conta
    assert "DTSTART" not in p


def test_texto_escapado_e_caracteres_especiais():
    titulo = 'Festa; do "Zé", e\\ou Ana'
    p = ler(agenda.criar(titulo, "2027-07-10", local="Rua A, 2; r/c", descricao="um\r\ndois\ntrês\u2028quatro\x07\x00"))
    assert p["SUMMARY"] == 'Festa\\; do "Zé"\\, e\\\\ou Ana' and desfazer(p["SUMMARY"]) == titulo
    assert desfazer(p["LOCATION"]) == "Rua A, 2; r/c"
    assert desfazer(p["DESCRIPTION"]) == "um\ndois\ntrês\nquatro"


def test_um_texto_nao_injeta_linhas_no_ficheiro():
    dados = agenda.criar("F\r\nEND:VEVENT", "2027-07-10", local="x\nATTENDEE:mailto:a@b.c", ligacao="https://a.pt/\x01\r\nX")
    linhas = dados.decode().split("\r\n")
    assert linhas.count("END:VEVENT") == 1 and not any(x.startswith(("ATTENDEE", "X")) for x in linhas)


@pytest.mark.parametrize("texto", ["é" * 200, "🎉" * 80, "日本語の長い題名" * 20, "a" * 75, "a" * 76])
def test_dobragem_a_75_octetos_sem_cortar_letras(texto):
    dados = agenda.criar(texto, "2027-07-10", descricao=texto)
    for linha in dados.split(b"\r\n"):
        assert len(linha) <= 75
        linha.decode("utf-8")                                                # cada bocado é UTF-8 inteiro
    assert ler(dados)["SUMMARY"] == texto and ler(dados)["DESCRIPTION"] == texto


def test_o_uid_e_o_mesmo_ao_mudar_a_hora_e_muda_com_o_dia():
    a = ler(agenda.criar("F", "2027-07-10", "19:00"))["UID"]
    assert ler(agenda.criar("F", "2027-07-10", "20:00"))["UID"] == a
    assert ler(agenda.criar("F", "2027-07-11", "19:00"))["UID"] != a


@pytest.mark.parametrize("data", ["", "10/07/2027", "2027-02-30", "20270710", "0027-07-10", "9999-12-31"])
def test_sem_dia_ou_com_um_dia_que_nao_existe(data):
    assert erro(data=data) == "err_agenda_data"


@pytest.mark.parametrize("kw", [{"inicio": "7pm"}, {"inicio": "24:00"}, {"fim": "23:00"}, {"inicio": "19:00", "desvio_inicio": 900}])
def test_horas_que_nao_servem(kw):
    assert erro(data="2027-07-10", **kw) == "err_agenda_hora"


def test_o_ics_do_cartaz_leva_o_titulo_o_local_e_o_resto_na_descricao():
    c = cz.Cartaz(titulo="Arraial, 2027", subtitulo="Clube", data_hora="Sábado à noite", local="Largo; coreto", data="2027-07-10",
                  hora_inicio="19:00", programa=(cz.ItemPrograma("20h", "Jantar"), cz.ItemPrograma("", "Baile")), linhas=("Entrada livre",),
                  link="https://exemplo.pt/p?a=1,2;b", link_legenda="Preçário")
    p = ler(cz.criar_ics(c, 60, 60))
    assert desfazer(p["SUMMARY"]) == "Arraial, 2027" and desfazer(p["LOCATION"]) == "Largo; coreto" and p["URL"] == c.link
    assert desfazer(p["DESCRIPTION"]).split("\n") == ["Clube", "Sábado à noite", "20h Jantar", "Baile", "Entrada livre",
                                                      "Preçário https://exemplo.pt/p?a=1,2;b"]
    assert p["DTSTART"] == "20270710T180000Z"


def test_o_ics_aceita_letras_que_o_pdf_nao_tem_mas_exige_titulo_dia_e_ligacao_boa():
    c = cz.Cartaz(titulo="नमस्ते مرحبا", data="2027-07-10")
    assert "नमस्ते مرحبا" in cz.criar_ics(c).decode()
    for mudanca, chave in (({"titulo": " "}, "err_cartaz_titulo"), ({"data": ""}, "err_agenda_data"), ({"link": "http://a.pt"}, "err_cartaz_link")):
        with pytest.raises(ErroRifas) as e:
            cz.criar_ics(cz.Cartaz(**{"titulo": "F", "data": "2027-07-10", **mudanca}))
        assert e.value.chave == chave
