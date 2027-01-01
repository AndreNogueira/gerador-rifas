"""B8: as etiquetas numeradas (`core/etiquetas.py`, no fim). Daqui só sai o template de UMA etiqueta com o 0001 (uma sugestão a partir do tamanho, do estilo
e dos textos, ou um desenho próprio do editor com os limites das etiquetas); quem numera e enche a folha com o máximo que couber é o motor das rifas."""
import io

import pytest
from PIL import Image, ImageOps

import core
from conftest import erro_de, numeros_pdf
from core import editor, escolha_folha, etiquetas, i18n, lugares, marca, qr
from core.etiquetas import FORMATOS_NUMERADAS, Numerada
from core.motor import MM


@pytest.fixture(scope="module")
def algarismos(tmp_path_factory):
    p = tmp_path_factory.mktemp("numeradas") / "algarismos.pdf"
    p.write_bytes(etiquetas.criar_algarismos_numerada())
    return p


def _template(tmp_path, desenho: editor.Desenho):
    p = tmp_path / "etiqueta.pdf"
    p.write_bytes(etiquetas.criar_template_numerada(desenho))
    return p


# ------------------------------------------------------------------ a sugestão de template
@pytest.mark.parametrize("formato", list(FORMATOS_NUMERADAS))
@pytest.mark.parametrize("estilo", etiquetas.ESTILOS_NUMERADAS)
def test_cada_sugestao_tem_o_tamanho_do_formato_e_o_numero_uma_so_vez(formato, estilo):
    d = etiquetas.desenho_numerada(Numerada(formato=formato, estilo=estilo, titulo="Festa de Verão", texto="Bengaleiro"))
    w, h = FORMATOS_NUMERADAS[formato]
    assert d.largura == pytest.approx(w * MM) and d.altura == pytest.approx(h * MM)
    numeros = [e for e in d.elementos if e.tipo == "numero"]
    assert len(numeros) == 1 and numeros[0].texto == "0001" and numeros[0].alinhamento == "c"
    for e in d.elementos:                                                  # nada sai da etiqueta (as linhas de base ficam lá dentro)
        if e.tipo in ("texto", "numero"):
            meia = editor.largura_do_texto(e.texto, e.negrito, e.tamanho) / 2
            assert 0 < e.x - meia and e.x + meia < d.largura and e.tamanho <= e.y < d.altura, (formato, estilo, e.texto)


def test_o_numero_e_o_maior_texto_e_sem_titulo_nem_linha_cresce():
    com = etiquetas.desenho_numerada(Numerada(titulo="Festa", texto="Guarde esta senha"))
    sem = etiquetas.desenho_numerada(Numerada())
    tam = {e.tipo if e.tipo == "numero" else e.texto: e.tamanho for e in com.elementos if e.tipo in ("texto", "numero")}
    assert tam["numero"] > tam["Festa"] > tam["Guarde esta senha"]
    assert next(e.tamanho for e in sem.elementos if e.tipo == "numero") > tam["numero"]
    assert [e.tipo for e in sem.elementos] == ["retangulo", "numero"]        # moldura (o estilo por omissão) e o número


def test_estilos_faixa_com_texto_legivel_e_simples_sem_contorno():
    faixa = etiquetas.desenho_numerada(Numerada(estilo="faixa", titulo="Bar", cor="#ffd400"))
    assert faixa.elementos[0].tipo == "retangulo" and faixa.elementos[0].cor == "#ffd400" and faixa.elementos[0].y == 0
    assert next(e for e in faixa.elementos if e.texto == "Bar").cor == "#1f1f1f"          # amarelo claro: o título sai escuro
    escura = etiquetas.desenho_numerada(Numerada(estilo="faixa", titulo="Bar", cor="#202060"))
    assert next(e for e in escura.elementos if e.texto == "Bar").cor == "#ffffff"
    simples = etiquetas.desenho_numerada(Numerada(estilo="simples", titulo="Bar"))
    assert not any(e.tipo == "retangulo" for e in simples.elementos)


def test_tamanho_livre_dentro_dos_limites():
    d = etiquetas.desenho_numerada(Numerada(formato="livre", largura_mm=30, altura_mm=15))
    assert d.largura == pytest.approx(30 * MM) and d.altura == pytest.approx(15 * MM)
    for w, h in ((19.9, 20), (40, 11), (201, 40), (40, 281), (float("nan"), 20), (float("inf"), 20)):
        tipo, chave, par = erro_de(etiquetas.desenho_numerada, Numerada(formato="livre", largura_mm=w, altura_mm=h))
        assert chave == "err_numeradas_tamanho" and par == {"lmin": "20", "amin": "12", "lmax": "200", "amax": "280"}
    assert erro_de(etiquetas.desenho_numerada, Numerada(formato="livre"))[1] == "err_numeradas_tamanho"     # «livre» sem medidas


@pytest.mark.parametrize("campos,chave", [
    (dict(formato="99x99"), "err_editor_limite"), (dict(estilo="neon"), "err_editor_limite"), (dict(cor="azul"), "err_editor_limite"),
    (dict(titulo="x" * 31), "err_editor_limite"), (dict(texto="x" * 41), "err_editor_limite"), (dict(titulo="a\nb"), "err_editor_limite"),
    (dict(titulo="Mesa 012"), "err_editor_digitos"),                       # o motor confundiria o «012» com o número
    (dict(titulo="नमस्ते"), "err_editor_letra"),                              # hindi: nenhuma letra o escreve (docs/LETRAS.md)
    (dict(formato="livre", largura_mm=20, altura_mm=12, titulo="Associação Recreativa Unida"), "err_numeradas_cabe"),
])
def test_o_que_nao_serve_da_um_aviso_traduzivel(campos, chave):
    assert erro_de(etiquetas.desenho_numerada, Numerada(**campos))[1] == chave


def test_as_mensagens_novas_existem_e_levam_os_parametros_em_todas_as_linguas():
    for lg in i18n.LINGUAS:
        assert "200" in i18n.traduzir("err_numeradas_tamanho", lg, lmin="20", amin="12", lmax="200", amax="280")
        assert "XYZ" in i18n.traduzir("err_numeradas_cabe", lg, texto="XYZ")
        assert "75" in i18n.traduzir("web_numeradas_por_folha", lg, n=75)


# ------------------------------------------------------------------ quantas cabem (a conta do motor)
def test_os_formatos_sugeridos_enchem_uma_a4_com_a_margem_por_omissao():
    contas = {f: etiquetas.por_folha(w * MM, h * MM) for f, (w, h) in FORMATOS_NUMERADAS.items()}
    assert contas == {"38x20": 75, "48x25": 44, "65x35": 24, "90x50": 12, "95x65": 9, "pulseira": 10}
    assert etiquetas.por_folha(65 * MM, 35 * MM, "A4", 0) == 27                         # sem margem cabem mais (com algumas rodadas)
    assert etiquetas.por_folha(65 * MM, 35 * MM, "A3") > 24
    assert etiquetas.por_folha(300 * MM, 300 * MM) == 0                                 # maior do que a folha
    assert erro_de(etiquetas.por_folha, 100, 100, "B5")[1] == "err_editor_limite"


@pytest.mark.parametrize("formato", ["38x20", "65x35", "95x65"])
def test_o_motor_aceita_a_etiqueta_numera_e_enche_a_folha_com_o_maximo(tmp_path, algarismos, formato):
    d = etiquetas.desenho_numerada(Numerada(formato=formato, titulo="Inventário", texto="Escola Básica"))
    prep = core.preparar(_template(tmp_path, d), algarismos)
    assert prep.info.n_campos == 1 and prep.info.n_numeros == {1: 1} and escolha_folha.tem_folha(prep.info)
    esperado = etiquetas.por_folha(d.largura, d.altura)
    escolha = escolha_folha.escolher_folha(prep.info, "A4", "5", "")                     # «por folha» vazio = o máximo, como no gerador
    assert escolha.disp.n == escolha.disp.maximo == esperado and not escolha.acima
    n = esperado + 3                                                                      # uma folha cheia e mais 3 na seguinte
    r = core.gerar(core.Trabalho(tmp_path / "out", "Etiquetas", 1, n, digitos=4), escolha_folha.preparado_com_folha(prep, escolha.disp))
    assert [x.ok for x in r] == [True]
    paginas = numeros_pdf(r[0].caminho, 4)
    assert [len(p) for p in paginas] == [esperado, 3]
    assert sorted(x for p in paginas for x in p) == [f"{i:04d}" for i in range(1, n + 1)]


@pytest.mark.parametrize("estilo", etiquetas.ESTILOS_NUMERADAS)
def test_o_motor_usa_o_tamanho_escolhido_e_nao_so_o_da_tinta(tmp_path, algarismos, estilo):
    """Num estilo «simples» a tinta não chega aos cantos: sem a TrimBox o motor mediria só a tinta e meteria mais etiquetas (e mais pequenas) do que as escolhidas."""
    d = etiquetas.desenho_numerada(Numerada(formato="48x25", estilo=estilo, titulo="Bar"))
    info = core.preparar(_template(tmp_path, d), algarismos).info
    assert info.celula_origem == "trim" and info.celula.width == pytest.approx(d.largura, abs=0.01) and info.celula.height == pytest.approx(d.altura, abs=0.01)
    assert escolha_folha.escolher_folha(info, "A4", "5", "").disp.maximo == 44


def test_numeros_com_mais_algarismos_cabem(tmp_path, algarismos):
    prep = core.preparar(_template(tmp_path, etiquetas.desenho_numerada(Numerada(formato="38x20"))), algarismos)
    r = core.gerar(core.Trabalho(tmp_path / "out", "E", 99998, 100001, digitos=6), prep.com_folha("A4", 5))
    assert [x.ok for x in r] == [True]
    assert numeros_pdf(r[0].caminho, 6)[0] == ["099998", "099999", "100000", "100001"]


# ------------------------------------------------------------------ o template próprio (desenho do editor) e o pedido da API
def _proprio(**kw) -> dict:
    return dict(largura=30 * MM, altura=15 * MM, fundo="#ffffff",
                elementos=[dict(tipo="numero", x=42, y=30, tamanho=16, alinhamento="c")]) | kw


def test_o_desenho_proprio_tem_os_limites_das_etiquetas_e_as_regras_do_editor(tmp_path, algarismos):
    d = etiquetas.desenho_proprio(_proprio())
    assert d.largura < editor.LARGURA_MIN                                                 # mais pequeno do que uma rifa do editor
    assert erro_de(editor.de_dict, _proprio())[1] == "err_editor_limite"                  # o editor de rifas continua com os seus limites
    assert core.preparar(_template(tmp_path, d), algarismos).info.n_numeros == {1: 1}
    assert erro_de(etiquetas.desenho_proprio, _proprio(largura=10))[1] == "err_editor_limite"
    assert erro_de(etiquetas.desenho_proprio, _proprio(elementos=[]))[1] == "err_editor_numero"


def test_numeradas_de_dict():
    codigo, d = etiquetas.numeradas_de_dict({"formato": "48x25", "estilo": "faixa", "titulo": "Bar", "texto": "", "cor": "#aa0000"})
    assert codigo == "48x25" and d.largura == pytest.approx(48 * MM)
    codigo, d = etiquetas.numeradas_de_dict({"formato": "livre", "largura_mm": 50, "altura_mm": 30.5})
    assert codigo == "livre" and d.altura == pytest.approx(30.5 * MM)
    assert etiquetas.numeradas_de_dict({})[0] == etiquetas.FORMATO_PADRAO
    assert etiquetas.numeradas_de_dict({"desenho": _proprio()})[0] == "proprio"
    for mau in ([], {"titulo": 3}, {"largura_mm": "50", "formato": "livre"}, {"altura_mm": True}):
        assert erro_de(etiquetas.numeradas_de_dict, mau)[1] == "err_editor_limite"


def test_o_template_e_sempre_o_mesmo_para_o_mesmo_pedido():
    d = etiquetas.desenho_numerada(Numerada(titulo="Festa"))
    assert etiquetas.criar_template_numerada(d) == etiquetas.criar_template_numerada(d)


# ------------------------------------------------------------------ a pulseira de papel (#516): medidas da ID&C, a ponta da cola em branco
PULSEIRAS = [dict(estilo=e, titulo=t, texto=x, barras=b) for e in etiquetas.ESTILOS_NUMERADAS for t, x in (("", ""), ("Festa de Verão", "Bar")) for b in (False, True)]


@pytest.mark.parametrize("campos", PULSEIRAS, ids=lambda c: f"{c['estilo']}-{'textos' if c['titulo'] else 'vazia'}-{'barras' if c['barras'] else 'sem'}")
def test_a_pulseira_so_tem_tinta_na_zona_que_se_ve_posta(campos):
    d = etiquetas.desenho_numerada(Numerada(formato="pulseira", **campos))
    assert d.largura == pytest.approx(256 * MM) and d.altura == pytest.approx(19 * MM)
    png = Image.open(io.BytesIO(core.png_de_pagina(etiquetas.criar_template_numerada(d, amostra=True), 100))).convert("L")
    tinta = ImageOps.invert(png).point(lambda v: 255 if v > 8 else 0).getbbox()
    px = png.width / (256 + 2 * etiquetas.FOLGA_PT / MM)
    folga = etiquetas.FOLGA_PT / MM
    esquerda, cima, direita, baixo = (v / px - folga for v in tinta)
    assert 58 - 0.5 <= esquerda and direita <= 158 + 0.5            # nada na ponta da cola (até aos 58 mm) nem na parte que se tapa
    assert 2 - 0.5 <= cima and baixo <= 17 + 0.5


def test_a_pulseira_enche_a_folha_com_dez_e_o_logotipo_e_o_qr_nunca_vao_para_a_cola(tmp_path, algarismos):
    for titulo in ("", "Festa"):
        d = etiquetas.desenho_numerada(Numerada(formato="pulseira", titulo=titulo, barras=True))
        assert etiquetas.por_folha(d.largura, d.altura) == 10
        prep = core.preparar(_template(tmp_path, d), algarismos)
        assert lugares.tem_barras(prep.info)
        prep = prep.com_folha("A4", 5)
        logo = marca.Marca(b"\0\0\0", None, 1, 1, lugares.AUTO, 60)
        codigo = qr.Qr("https://example.org", b"k" * 32, posicao=lugares.AUTO, tamanho=70)
        postos = lugares.lugares(prep.info, prep.caixa_da_rifa, logo, codigo, prefixos=("AB-",))
        numeros = lugares.caixas_dos_numeros(prep.info, ("AB-",), "", prep.caixa_da_rifa)
        for r in postos:
            assert r[0] - prep.caixa_da_rifa[0] >= 58 * MM - 0.5 and not any(lugares.tocam(r, n) for n in numeros)
        assert not lugares.tocam(*postos)
        visivel = (prep.caixa_da_rifa[0] + 58 * MM, prep.caixa_da_rifa[0] + 158 * MM)
        assert all(visivel[0] <= n[0] and n[2] <= visivel[1] for n in numeros)          # com prefixo, o número continua à vista


def test_a_pulseira_aceita_codigo_de_barras_e_nao_depende_das_medidas_livres():
    assert etiquetas.cabem_barras(Numerada(formato="pulseira", titulo="Festa de São João", texto="Entrada e bar"))
    assert etiquetas.numeradas_de_dict({"formato": "pulseira", "largura_mm": 1, "altura_mm": 1})[0] == "pulseira"
