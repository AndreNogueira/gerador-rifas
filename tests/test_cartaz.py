"""O cartaz da festa (`core/cartaz.py`, bloco B10): a validação (título obrigatório, programa, linhas livres, link https://, cores, logótipo),
a legibilidade do painel sobre o fundo cheio (`d.principal`, ou `d.papel` com imagem de fundo própria), o PDF nos 3 formatos verticais, o QR
genérico, a imagem de fundo própria (cobre a página, nunca se guarda) e o ficheiro `.cartaz`."""
import base64
import ctypes
import io
from dataclasses import replace

import pypdfium2 as pdfium
import pytest
from core import cartaz as cz, i18n, precario
from core.cartaz import Cartaz, ItemPrograma
from core.motor import ErroRifas
from pypdf import PdfReader


def texto_do_pdf(pdf: bytes) -> str:
    return "\n".join(p.extract_text() or "" for p in PdfReader(io.BytesIO(pdf)).pages)


def paginas(pdf: bytes) -> int:
    return len(PdfReader(io.BytesIO(pdf)).pages)


def erro(c: Cartaz) -> str:
    with pytest.raises(ErroRifas) as e:
        cz.validar(c)
    return e.value.chave


def _logo(lado=(300, 120), cor=(20, 60, 160)) -> bytes:
    from PIL import Image
    b = io.BytesIO()
    Image.new("RGB", lado, cor).save(b, "PNG")
    return b.getvalue()


def _fundo(lado=(600, 900), cor=(180, 30, 30)) -> bytes:
    return _logo(lado, cor)


# ------------------------------------------------------------------ o exemplo
def test_sem_nada_escrito_ou_exemplo_da_a_festa_inventada_e_com_algo_fica_como_esta():
    vazio = Cartaz().ou_exemplo()
    assert vazio.titulo == "Festa de Verão" and vazio.local == "Largo da Igreja" and vazio.desenho == "quermesse"
    cz.validar(vazio)
    escrito = Cartaz(titulo="Festa da escola", desenho="escola")
    assert escrito.ou_exemplo() == escrito


def test_o_exemplo_respeita_o_formato_as_cores_as_imagens_e_a_ligacao():
    """#386: só os textos são de exemplo; o resto é o que a pessoa escolheu."""
    escolhas = Cartaz(subtitulo="  ", formato="A2", desenho="natal", cores=("#102030", "", "#FFFFFF"), logo=_logo(), logo_lugar="rodape", fundo=_fundo(),
                      link="https://exemplo.pt", link_legenda="Ver mais")
    titulo, subtitulo, data_hora, local = cz.EXEMPLO
    assert escolhas.ou_exemplo() == replace(escolhas, titulo=titulo, subtitulo=subtitulo, data_hora=data_hora, local=local)
    pagina = PdfReader(io.BytesIO(cz.criar_pdf(escolhas))).pages[0]
    assert (float(pagina.mediabox.width), float(pagina.mediabox.height)) == pytest.approx(cz.FORMATOS["A2"], abs=0.1)
    assert "Festa de Verão" in pagina.extract_text() and "Ver mais" in pagina.extract_text()


# ------------------------------------------------------------------ validação do link
@pytest.mark.parametrize("link", [
    "https://exemplo.pt", "https://exemplo.pt/rifa?id=1", "https://sub.exemplo.pt:8080/x",
])
def test_os_links_https_bem_formados_passam(link):
    cz.validar_link(link)


@pytest.mark.parametrize("link", [
    "http://exemplo.pt", "ftp://exemplo.pt", "exemplo.pt", "https://", "https://x", "javascript:alert(1)",
    "https://exemplo .pt", "https://exemplo.pt\n", "https://[a.b", "https://a]b.pt", "", "x" * 301, "https://" + "x" * 300,
])
def test_os_links_invalidos_dao_err_cartaz_link(link):
    with pytest.raises(ErroRifas) as e:
        cz.validar_link(link)
    assert e.value.chave == "err_cartaz_link"


# ------------------------------------------------------------------ validação geral
def _base(**campos) -> Cartaz:
    return Cartaz(titulo="Festa de Verão", **campos)


@pytest.mark.parametrize("mudanca, chave", [
    ({"titulo": ""}, "err_cartaz_titulo"),
    ({"titulo": "   "}, "err_cartaz_titulo"),
    ({"titulo": "x" * (cz.MAX_TITULO + 1)}, "err_cartaz_texto"),
    ({"titulo": "नमस्ते"}, "err_cartaz_texto"),                                            # sem letra (devanágari)
    ({"subtitulo": "x" * (cz.MAX_SUBTITULO + 1)}, "err_cartaz_texto"),
    ({"data_hora": "x" * (cz.MAX_DATA_HORA + 1)}, "err_cartaz_texto"),
    ({"local": "x" * (cz.MAX_LOCAL + 1)}, "err_cartaz_texto"),
    ({"desenho": "nao_existe"}, "err_cartaz_texto"),
    ({"formato": "A5"}, "err_cartaz_texto"),
    ({"logo_lugar": "meio"}, "err_cartaz_texto"),
    ({"cores": ("#12345", "", "")}, "err_cor"),
    ({"cores": ("azul", "", "")}, "err_cor"),
    ({"cores": ("", "")}, "err_cartaz_texto"),                                            # só 2 cores
    ({"linhas": ()}, None),                                                                # linhas vazias: válido (são opcionais)
    ({"linhas": ("x",) * (cz.MAX_LINHAS + 1)}, "err_cartaz_linhas"),
    ({"linhas": ("   ",)}, "err_cartaz_linhas"),
    ({"linhas": ("x" * (cz.MAX_LINHA + 1),)}, "err_cartaz_texto"),
    ({"linhas": ["lista em vez de tuplo"]}, "err_cartaz_linhas"),
    ({"programa": ()}, None),                                                              # programa vazio: válido (é opcional)
    ({"programa": (ItemPrograma("20h", "x"),) * (cz.MAX_PROGRAMA + 1)}, "err_cartaz_programa"),
    ({"programa": (ItemPrograma("20h", "   "),)}, "err_cartaz_programa"),                   # sem atividade
    ({"programa": (ItemPrograma("x" * (cz.MAX_HORA + 1), "Jantar"),)}, "err_cartaz_texto"),
    ({"programa": (ItemPrograma("20h", "x" * (cz.MAX_ATIVIDADE + 1)),)}, "err_cartaz_texto"),
    ({"programa": [ItemPrograma("20h", "Jantar")]}, "err_cartaz_programa"),                 # lista em vez de tuplo
    ({"link": "http://exemplo.pt"}, "err_cartaz_link"),
    ({"link": "https://exemplo.pt", "link_legenda": "x" * (cz.MAX_LEGENDA_LINK + 1)}, "err_cartaz_texto"),
])
def test_o_que_nao_serve_da_um_erro_traduzivel(mudanca, chave):
    c = replace(_base(), **mudanca)
    if chave is None:
        cz.validar(c)                      # não deve levantar
    else:
        assert erro(c) == chave


def test_o_link_vazio_nao_exige_validacao_nem_legenda():
    cz.validar(_base(link="", link_legenda="x" * 1000))        # a legenda só se valida se houver link


def test_os_erros_novos_existem_em_todas_as_linguas_com_os_mesmos_parametros():
    for chave, params in (("err_cartaz_texto", {"car": "x"}), ("err_cartaz_titulo", {}), ("err_cartaz_link", {}),
                          ("err_cartaz_programa", {"max": cz.MAX_PROGRAMA}), ("err_cartaz_linhas", {"max": cz.MAX_LINHAS})):
        for lg in i18n.LINGUAS:
            assert i18n.traduzir(chave, lg, **params).strip()
        if params:
            assert str(params[next(iter(params))]) in i18n.traduzir(chave, "pt", **params)


# ------------------------------------------------------------------ de e para dicionários
def test_de_dict_le_o_json_da_api():
    c = cz.de_dict({
        "titulo": "Festa", "subtitulo": "Clube", "data_hora": "Sábado", "local": "Largo",
        "programa": [{"hora": "20h", "atividade": "Jantar"}], "linhas": ["Entrada livre"],
        "desenho": "natal", "formato": "A3", "cores": ["#112233", "", ""],
        "link": "https://exemplo.pt", "link_legenda": "Ver mais",
    })
    assert c.titulo == "Festa" and c.programa == (ItemPrograma("20h", "Jantar"),) and c.linhas == ("Entrada livre",)
    assert c.desenho == "natal" and c.formato == "A3" and c.cores == ("#112233", "", "") and c.link == "https://exemplo.pt"
    cz.validar(c)


def test_de_dict_sem_nada_cai_nos_valores_por_omissao():
    c = cz.de_dict({})
    assert c.titulo == "" and c.desenho == "quermesse" and c.formato == "A4" and c.logo_lugar == "cabecalho" and c.cores == ("", "", "")


@pytest.mark.parametrize("d, chave", [
    ([], "err_cartaz_texto"),
    ({"titulo": 3}, "err_cartaz_texto"),
    ({"subtitulo": 3}, "err_cartaz_texto"),
    ({"desenho": 3}, "err_cartaz_texto"),
    ({"cores": ["", ""]}, "err_cartaz_texto"),
    ({"cores": "nao e lista"}, "err_cartaz_texto"),
    ({"linhas": "nao e lista"}, "err_cartaz_linhas"),
    ({"linhas": [3]}, "err_cartaz_linhas"),
    ({"programa": "nao e lista"}, "err_cartaz_programa"),
    ({"programa": [3]}, "err_cartaz_programa"),
    ({"programa": [{"hora": 3, "atividade": "Jantar"}]}, "err_cartaz_texto"),
])
def test_de_dict_recusa_tipos_errados(d, chave):
    with pytest.raises(ErroRifas) as e:
        cz.de_dict(d)
    assert e.value.chave == chave


def test_de_dict_le_o_logotipo_em_base64_e_recusa_o_que_nao_e_imagem():
    dados = "data:image/png;base64," + base64.b64encode(_logo()).decode()
    c = cz.de_dict({"titulo": "Festa", "logotipo": dados})
    assert c.logo
    with pytest.raises(ErroRifas) as e:
        cz.de_dict({"titulo": "Festa", "logotipo": "data:image/png;base64,nao-e-base64"})
    assert e.value.chave == "err_logotipo"


def test_de_dict_le_o_fundo_em_base64_e_recusa_o_que_nao_e_imagem():
    dados = "data:image/png;base64," + base64.b64encode(_fundo()).decode()
    c = cz.de_dict({"titulo": "Festa", "fundo": dados})
    assert c.fundo
    with pytest.raises(ErroRifas) as e:
        cz.de_dict({"titulo": "Festa", "fundo": "data:image/png;base64,nao-e-base64"})
    assert e.value.chave == "err_cartaz_fundo"


def test_para_dict_e_o_inverso_de_de_dict_sem_o_logotipo_nem_o_fundo():
    c = cz.de_dict({"titulo": "Festa", "programa": [{"hora": "20h", "atividade": "Jantar"}], "linhas": ["Entrada livre"],
                     "cores": ["#112233", "", ""], "link": "https://exemplo.pt",
                     "logotipo": "data:image/png;base64," + base64.b64encode(_logo()).decode(),
                     "fundo": "data:image/png;base64," + base64.b64encode(_fundo()).decode()})
    outro = cz.de_dict(cz.para_dict(c))
    assert outro == replace(c, logo=b"", fundo=b"")


# ------------------------------------------------------------------ o ficheiro `.cartaz`
def test_o_ficheiro_vai_e_volta_e_nunca_leva_o_logotipo_nem_o_fundo():
    c = cz.de_dict({"titulo": "Festa", "link": "https://exemplo.pt",
                     "logotipo": "data:image/png;base64," + base64.b64encode(_logo()).decode(),
                     "fundo": "data:image/png;base64," + base64.b64encode(_fundo()).decode()})
    conteudo = cz.para_bytes(c)
    assert b"base64" not in conteudo
    outro = cz.de_bytes(conteudo)
    assert outro == replace(c, logo=b"", fundo=b"") and not outro.logo and not outro.fundo


@pytest.mark.parametrize("dados", [b"", b"nao e json", b"[]", b'{"formato": "outro", "cartaz": {}}',
                                    b'{"formato": "gerador-de-rifas-cartaz"}', b"x" * (cz.MAX_BYTES + 1)])
def test_um_ficheiro_estragado_da_err_pedido_ficheiro(dados):
    with pytest.raises(ErroRifas) as e:
        cz.de_bytes(dados)
    assert e.value.chave == "err_pedido_ficheiro" and ".cartaz" in e.value.em("pt")          # diz que ficheiro escolher


@pytest.mark.parametrize("mau,chave", [(Cartaz(), "err_cartaz_titulo"), (Cartaz(titulo="Festa", link="www.festa.pt"), "err_cartaz_link"),
                                       (Cartaz(titulo="Festa", programa=(ItemPrograma("21h", ""),)), "err_cartaz_programa")])
def test_um_cartaz_que_nao_se_voltava_a_abrir_nao_se_escreve(mau, chave):
    """#447."""
    with pytest.raises(ErroRifas) as e:
        cz.para_bytes(mau)
    assert e.value.chave == chave


# ------------------------------------------------------------------ a legibilidade do painel (contraste sobre o fundo cheio, nunca sobre papel)
@pytest.mark.parametrize("id_", [d.id for d in cz.DESENHOS])
def test_o_texto_do_painel_le_se_bem_sobre_o_fundo_cheio_em_todos_os_temas(id_):
    d = cz.POR_ID[id_]
    assert precario._contraste(cz._cor_sobre(d.principal), d.principal) >= 4.5
    assert precario._contraste(cz._cor_suave_sobre(d.principal), d.principal) >= 4.5
    assert precario._contraste(cz._cor_realce_sobre(d, d.principal), d.principal) >= 3.0


@pytest.mark.parametrize("id_", [d.id for d in cz.DESENHOS])
def test_com_imagem_de_fundo_o_texto_do_painel_le_se_bem_sobre_o_papel_do_tema(id_):
    """Uma fotografia não garante contraste nenhum: com imagem de fundo, `_blocos_do_painel` passa `d.papel` (o cartão opaco que `criar_pdf`
    desenha por baixo), não `d.principal`."""
    d = cz.POR_ID[id_]
    assert precario._contraste(cz._cor_sobre(d.papel), d.papel) >= 4.5
    assert precario._contraste(cz._cor_suave_sobre(d.papel), d.papel) >= 4.5
    assert precario._contraste(cz._cor_realce_sobre(d, d.papel), d.papel) >= 3.0


@pytest.mark.parametrize("cor", ["#000000", "#ffffff", "#808080", "#767676", "#ffff00", "#0000ff", "#ff0000", "#00a0a0"])
def test_o_texto_secundario_le_se_tambem_sobre_as_cores_escolhidas_por_quem_usa(cor):
    d = cz._desenho(Cartaz(titulo="x", cores=(cor, "", "")))
    suave = cz._cor_suave_sobre(d.principal)
    assert all(0.0 <= v <= 1.0 for v in suave) and precario._contraste(suave, d.principal) >= 4.5


def test_as_cores_escolhidas_mudam_o_contraste_calculado_sobre_elas():
    d = cz._desenho(Cartaz(titulo="x", desenho="natal", cores=("#808080", "", "")))
    assert precario.hex_de(d.principal) == "#808080"
    assert precario._contraste(cz._cor_sobre(d.principal), d.principal) >= 4.5


def _cor_do_titulo_no_pdf(pdf: bytes, titulo: str) -> tuple:
    """A cor de preenchimento com que a primeira letra do título ficou mesmo escrita."""
    doc = pdfium.PdfDocument(pdf)
    try:
        tp = doc[0].get_textpage()
        i = tp.get_text_range().index(titulo)
        r, g, b, a = (ctypes.c_uint() for _ in range(4))
        assert pdfium.raw.FPDFText_GetFillColor(tp, i, r, g, b, a)
        return tuple(v.value / 255 for v in (r, g, b))
    finally:
        doc.close()


@pytest.mark.parametrize("principal, papel", [
    ("#F5D76E", "#FFFDF5"), ("#FFFFFF", "#FFFFFF"), ("#000000", "#000000"), ("#808080", "#808080"), ("#767676", "#777777"), ("#FF0000", "#00A000"),
    ("#102040", "#000000"), ("#FFFF00", "#FFFFFF"), ("#FFFFFF", ""), ("", "#123456"), ("#1F5A3A", "#FFFDF5"), ("#0000FF", "#0000F0")])
def test_o_titulo_le_se_com_quaisquer_cores_proprias(principal, papel):
    for destaque in ("", principal):                               # as três iguais também
        c = Cartaz(titulo="Festa", local="Largo", cores=(principal, destaque, papel))
        cor = _cor_do_titulo_no_pdf(cz.criar_pdf(c), "Festa")
        assert precario._contraste(cor, cz._desenho(c).papel) >= 2.99       # 3:1; o PDFium devolve a cor arredondada a 8 bits


def test_o_titulo_so_muda_de_cor_quando_nao_se_lia():
    for d in cz.DESENHOS:
        assert cz._cor_do_titulo(d) == d.principal, d.id
    bom = cz._desenho(Cartaz(titulo="x", cores=("#1F5A3A", "", "#FFFDF5")))
    assert cz._cor_do_titulo(bom) == bom.principal


# ------------------------------------------------------------------ o PDF
@pytest.mark.parametrize("formato", cz.FORMATOS)
def test_o_pdf_do_exemplo_sai_numa_pagina_vertical_em_todos_os_formatos(formato):
    c = replace(Cartaz().ou_exemplo(), formato=formato)
    pdf = cz.criar_pdf(c)
    assert pdf.startswith(b"%PDF-") and paginas(pdf) == 1
    larg, alt = cz.FORMATOS[formato]
    assert alt > larg                                           # sempre vertical
    texto = texto_do_pdf(pdf)
    assert "Festa de Verão" in texto and "Largo da Igreja" in texto


@pytest.mark.parametrize("id_", [d.id for d in cz.DESENHOS])
def test_todos_os_temas_da_galeria_rendem_sem_falhar(id_):
    c = replace(Cartaz().ou_exemplo(), desenho=id_)
    assert cz.criar_pdf(c).startswith(b"%PDF-")


def test_o_programa_e_as_linhas_livres_aparecem_no_pdf():
    c = Cartaz(titulo="Festa", programa=(ItemPrograma("20h", "Jantar"), ItemPrograma("", "Sorteio")),
               linhas=("Entrada livre", "Haverá tômbola"))
    texto = texto_do_pdf(cz.criar_pdf(c))
    assert "20h" in texto and "Jantar" in texto and "Sorteio" in texto
    assert "Entrada livre" in texto and "Haverá tômbola" in texto


def test_o_qr_so_aparece_com_link_e_muda_o_pdf():
    base = Cartaz(titulo="Festa")
    sem_link = cz.criar_pdf(base)
    com_link = cz.criar_pdf(replace(base, link="https://exemplo.pt", link_legenda="Ver mais"))
    assert com_link != sem_link
    assert "Ver mais" in texto_do_pdf(com_link)
    outro_link = cz.criar_pdf(replace(base, link="https://outro.pt"))
    assert outro_link != com_link                                # o desenho do QR muda com a URL


def test_o_logotipo_desenha_se_no_cabecalho_ou_no_rodape():
    logo = _logo()
    sem = cz.criar_pdf(Cartaz(titulo="Festa"))
    cabecalho = cz.criar_pdf(Cartaz(titulo="Festa", logo=logo, logo_lugar="cabecalho"))
    rodape = cz.criar_pdf(Cartaz(titulo="Festa", logo=logo, logo_lugar="rodape", link="https://exemplo.pt"))
    assert len({sem, cabecalho, rodape}) == 3


# ------------------------------------------------------------------ a imagem de fundo própria (decisão do dono, 2026-12-18)
def test_a_imagem_de_fundo_muda_o_pdf_e_continua_numa_pagina_so():
    c = Cartaz(titulo="Festa", subtitulo="Associação", data_hora="Sábado", local="Largo", link="https://exemplo.pt", link_legenda="Ver mais")
    sem_fundo = cz.criar_pdf(c)
    com_fundo = cz.criar_pdf(replace(c, fundo=_fundo()))
    assert com_fundo != sem_fundo
    assert com_fundo.startswith(b"%PDF-") and paginas(com_fundo) == 1
    texto = texto_do_pdf(com_fundo)
    assert "Festa" in texto and "Associação" in texto and "Ver mais" in texto             # o painel continua legível por cima da foto


@pytest.mark.parametrize("lado", [(300, 900), (900, 300), (500, 500)])                     # retrato, paisagem e quadrado: todos cobrem a página
def test_a_imagem_de_fundo_cobre_a_pagina_seja_qual_for_a_proporcao(lado):
    c = Cartaz(titulo="Festa", fundo=_fundo(lado))
    assert cz.criar_pdf(c).startswith(b"%PDF-")


def test_a_imagem_de_fundo_grande_demais_ou_invalida_da_err_cartaz_fundo():
    with pytest.raises(ErroRifas) as e:
        precario.fundo_de_bytes(b"nao e uma imagem")
    assert e.value.chave == "err_cartaz_fundo"
    with pytest.raises(ErroRifas) as e:
        precario.fundo_de_bytes(b"x" * (precario.MAX_FUNDO_BYTES + 1))
    assert e.value.chave == "err_cartaz_fundo"


def _caixas(pdf: bytes) -> list[tuple[str, tuple]]:
    """Cada letra do PDF com a sua caixa (esquerda, baixo, direita, cima), em pt do papel."""
    doc = pdfium.PdfDocument(pdf)
    try:
        tp = doc[0].get_textpage()
        return [(tp.get_text_range(i, 1), tp.get_charbox(i)) for i in range(tp.count_chars()) if tp.get_text_range(i, 1).strip()]
    finally:
        doc.close()


COMPLETO = Cartaz(
    titulo="Grande Festa Solidária dos Bombeiros Voluntários de Vale", subtitulo="Associação Imaginária", data_hora="12/07", local="Largo",
    programa=tuple(ItemPrograma(f"{h}h", "Jantar") for h in range(15, 23)), linhas=("Entrada livre",), link="https://exemplo.pt", link_legenda="Ver mais")


@pytest.mark.parametrize("formato", ["A3", "A2"])
@pytest.mark.parametrize("c", [COMPLETO, Cartaz(titulo="Festa", data_hora="12/07", local="Largo")])
def test_o_a3_e_o_a2_sao_o_a4_ampliado(c, formato):
    """Cada letra fica no mesmo sítio da página e com a mesma proporção: nada fica com a letra do A4 num papel maior."""
    a4, maior = _caixas(cz.criar_pdf(c)), _caixas(cz.criar_pdf(replace(c, formato=formato)))
    (l4, h4), (lm, hm) = cz.FORMATOS["A4"], cz.FORMATOS[formato]
    assert [x for x, _ in a4] == [x for x, _ in maior] and len(a4) > 10
    for (_, k), (_, g) in zip(a4, maior, strict=True):
        assert (k[0] / l4, k[1] / h4, k[2] / l4, k[3] / h4) == pytest.approx((g[0] / lm, g[1] / hm, g[2] / lm, g[3] / hm), abs=0.002)


def test_um_titulo_comprido_sai_em_duas_linhas_com_letra_grande():
    linhas = cz._titulo_grande(COMPLETO.titulo, True, cz.TITULO_MAX, cz.FORMATOS["A4"][0] - 60, cz.TITULO_MIN)
    assert len(linhas) == 2 and " ".join(x for x, _ in linhas) == COMPLETO.titulo
    assert linhas[0][1] == linhas[1][1] >= 28


@pytest.mark.parametrize("titulo", ["Festa", "Festa de Verão", "Arraial de São João"])
def test_um_titulo_que_cabe_bem_continua_numa_linha(titulo):
    assert len(cz._titulo_grande(titulo, True, cz.TITULO_MAX, cz.FORMATOS["A4"][0] - 60, cz.TITULO_MIN)) == 1


@pytest.mark.parametrize("titulo", ["Um Título Bem Comprido Para a Grande Festa de Verão", "GRANDE FESTA DOS SANTOS POPULARES", "M" * 29 + " " + "W" * 30, "祭り" * 10 + " " + "祭り" * 10])
def test_as_duas_linhas_do_titulo_ficam_na_faixa_do_topo_e_dentro_da_pagina(titulo):
    pdf = cz.criar_pdf(Cartaz(titulo=titulo))
    assert paginas(pdf) == 1
    larg, alt = cz.FORMATOS["A4"]
    caixas = [k for _, k in _caixas(pdf)]
    assert min(k[1] for k in caixas) > alt * 0.78 + 8 and max(k[3] for k in caixas) < alt * (1 - 0.22 * 0.42)          # abaixo do ícone e acima da faixa de enfeite
    assert min(k[0] for k in caixas) >= 29 and max(k[2] for k in caixas) <= larg - 29


# ------------------------------------------------------------------ o que falta diz-se pelo nome, e uma linha acabada de acrescentar não estraga nada
def test_sem_titulo_o_erro_pede_o_titulo():
    for d in ({"data_hora": "12 de julho", "local": "Largo"}, {"programa": [{"hora": "20h", "atividade": "Jantar"}]}, {"linhas": ["Entrada livre"]}):
        with pytest.raises(ErroRifas) as e:
            cz.criar_pdf(cz.de_dict(d))
        assert e.value.chave == "err_cartaz_titulo"


def test_as_linhas_vazias_ignoram_se():
    c = cz.de_dict({"titulo": "Festa", "programa": [{"hora": "", "atividade": " "}, {"hora": "20h", "atividade": "Jantar"}], "linhas": ["", "  ", "Entrada livre"]})
    assert c.programa == (ItemPrograma("20h", "Jantar"),) and c.linhas == ("Entrada livre",)
    cz.validar(c)
    so_vazias = cz.de_dict({"programa": [{"hora": "", "atividade": ""}], "linhas": [""]})
    assert so_vazias.ou_exemplo().titulo == cz.EXEMPLO[0]                                      # continua a ser um cartaz por escrever


def test_o_maximo_de_tudo_ao_mesmo_tempo_ainda_cabe_numa_pagina():
    c = Cartaz(
        titulo="x" * cz.MAX_TITULO, subtitulo="x" * cz.MAX_SUBTITULO, data_hora="x" * cz.MAX_DATA_HORA, local="x" * cz.MAX_LOCAL,
        programa=tuple(ItemPrograma("x" * cz.MAX_HORA, "x" * cz.MAX_ATIVIDADE) for _ in range(cz.MAX_PROGRAMA)),
        linhas=tuple("x" * cz.MAX_LINHA for _ in range(cz.MAX_LINHAS)),
        link="https://" + "x" * 280 + ".pt", link_legenda="x" * cz.MAX_LEGENDA_LINK,
    )
    for formato in cz.FORMATOS:
        pdf = cz.criar_pdf(replace(c, formato=formato))
        assert pdf.startswith(b"%PDF-") and paginas(pdf) == 1


def test_um_texto_que_o_pdf_nao_escreve_da_err_cartaz_texto():
    c = Cartaz(titulo="नमस्ते")
    assert erro(c) == "err_cartaz_texto"


def test_o_pdf_e_o_mesmo_para_o_mesmo_pedido():
    c = Cartaz().ou_exemplo()
    assert cz.criar_pdf(c) == cz.criar_pdf(c)


# ------------------------------------------------------------------ as imagens para o telemóvel (#517)
@pytest.mark.parametrize("forma, medidas", [("quadrada", (1080, 1080)), ("vertical", (1080, 1920))])
def test_imagem_para_o_telemovel_com_os_pixeis_certos_e_o_desenho_do_cartaz(forma, medidas):
    from PIL import Image
    c = Cartaz(titulo="Festa", subtitulo="Clube", data_hora="Sábado", local="Largo", desenho="natal", formato="A2", link="https://exemplo.pt",
               programa=tuple(ItemPrograma("20h", "Atividade " + "x" * 40) for _ in range(cz.MAX_PROGRAMA)), linhas=("y" * cz.MAX_LINHA,) * cz.MAX_LINHAS)
    im = Image.open(io.BytesIO(cz.criar_imagem(c, forma))).convert("RGB")
    assert im.size == medidas                                                  # o formato do papel não conta
    principal = tuple(round(v * 255) for v in cz._desenho(c).principal)
    assert im.getpixel((5, medidas[1] // 2)) == principal                      # o fundo cheio do tema
    texto = texto_do_pdf(cz.criar_pdf(c, forma))
    assert all(x in texto for x in ("Festa", "Clube", "Sábado", "Largo", "Atividade", "yyyy"))
    assert paginas(cz.criar_pdf(c, forma)) == 1


def test_uma_forma_de_imagem_que_nao_ha():
    with pytest.raises(ErroRifas):
        cz.criar_pdf(Cartaz(titulo="Festa"), "redonda")


def test_o_dia_e_as_horas_guardam_se_no_cartaz_mas_nao_se_desenham():
    c = Cartaz(titulo="Festa", data="2027-07-10", hora_inicio="19:00", hora_fim="23:00")
    assert cz.de_bytes(cz.para_bytes(c)) == c
    assert "2027" not in texto_do_pdf(cz.criar_pdf(c))
    assert cz.de_dict({"titulo": "Festa"}).data == ""                          # um ficheiro antigo continua a abrir
