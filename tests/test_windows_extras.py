"""A app Windows 2.4: a lógica das funcionalidades «Extras» (exportar a lista, sorteio, logótipo, pré-visualização com séries, visual por
época) está em `core` e testa-se aqui sem janelas. A ligação à interface (menus, diálogos) tem o seu teste em app/testes/teste_extras.py
(precisa de ecrã). Nunca importar app.py: puxa o Tkinter."""
import ast
import io
from dataclasses import replace
from datetime import date
from pathlib import Path
from unittest.mock import Mock

import pytest
from PIL import Image

import core
from core import config, controlo, galeria, i18n, marca, pedido, series, sorteio, sorteio_lista, tema
from conftest import erro_de


def _tr(**kw):
    kw.setdefault("saida", Path("out"))
    kw.setdefault("nome", "Rifa de Natal")
    kw.setdefault("inicio", 1)
    kw.setdefault("fim", 4)
    kw.setdefault("digitos", 3)
    return core.Trabalho(**kw)


# ------------------------------------------------------------------ exportar a lista (M2)
def test_exportar_csv_nome_cabecalhos_e_bilhetes():
    tr = _tr(prefixos=("A-", "B-"), saltar=((2, 3),))
    nome, dados = controlo.exportar_csv(tr, series.bilhetes(tr), "pt")
    assert nome == "Rifa de Natal.csv"
    linhas = dados.decode("utf-8-sig").split("\r\n")
    assert linhas[0] == "Série;Número;Nome;Contacto;Pago" and linhas[1:4] == ["A;A-001;;;", "A;A-004;;;", "B;B-001;;;"]
    assert controlo.exportar_csv(_tr(nome=""), [("", "001")], "en")[0] == "rifas.csv"
    assert controlo.exportar_csv(_tr(), [("", "001")], "en")[1].decode("utf-8-sig").startswith("Series;Number;Name;Contact;Paid")


def test_exportar_folha_pdf_e_linguas_sem_as_letras_do_pdf_saem_em_ingles():
    tr = _tr()
    nome, pdf = controlo.exportar_folha(tr, series.bilhetes(tr), "pt")
    assert nome == "Controlo - Rifa de Natal.pdf" and pdf.startswith(b"%PDF")
    import pypdf
    assert "Controlo de vendas" in pypdf.PdfReader(io.BytesIO(pdf)).pages[0].extract_text()
    _, pdf_ru = controlo.exportar_folha(_tr(nome=""), [("", "001")], "ru")
    assert "Контроль продаж" in pypdf.PdfReader(io.BytesIO(pdf_ru)).pages[0].extract_text()
    _, pdf_hi = controlo.exportar_folha(_tr(nome=""), [("", "001")], "hi")             # não há letra para o hindi: inglês
    assert "Sales control sheet" in pypdf.PdfReader(io.BytesIO(pdf_hi)).pages[0].extract_text()


# ------------------------------------------------------------------ sorteio (M7)
def test_sorteio_de_campos_igual_a_referencia_e_respeita_os_saltos():
    esperado = sorteio.sortear(1, 100, 3, "lotaria", ((13, 13), (50, 60)))
    assert sorteio.pedido(" 1", "100 ", "3", "  lotaria  ", "13, 50-60") == esperado
    assert not set(esperado) & ({13} | set(range(50, 61)))


@pytest.mark.parametrize("de,ate,q,semente,saltar,chave", [
    ("1", "100", "3", "", "", "web_sorteio_erro_semente"), ("1", "100", "3", "x" * 201, "", "web_sorteio_erro_semente"),
    ("a", "100", "3", "s", "", "web_sorteio_erro_numeros"), ("100", "1", "3", "s", "", "web_sorteio_erro_numeros"),
    ("1", "10", "0", "s", "", "web_sorteio_erro_numeros"), ("1", "10", "11", "s", "", "web_sorteio_erro_numeros"),
    ("1", "2000000", "3", "s", "", "web_sorteio_erro_numeros"), ("1", "10", "101", "s", "", "web_sorteio_erro_numeros"),
])
def test_sorteio_de_campos_erros_traduzidos(de, ate, q, semente, saltar, chave):
    assert erro_de(sorteio.pedido, de, ate, q, semente, saltar)[1] == chave


def test_sorteio_saltar_invalido_e_err_saltar():
    assert erro_de(sorteio.pedido, "1", "10", "1", "s", "a-b")[1] == "err_saltar"


def test_sorteio_com_lista_textos_da_janela_e_erros():
    """#500: o que a janela do sorteio (app/extras.Sorteio) mostra e pede, sem janela."""
    texto = i18n.traduzir("web_csv_cabecalho", "pt") + "\n;0003;Ana;;sim\n;0004;;;\n;0013;Rui;;não\n;0077;Eva;;sim\n;0500;Zé;;\nx;abc;Mia;;\n"
    cab = i18n.traduzir("web_csv_cabecalho", "pt")
    x = sorteio_lista.ler(texto, cab)
    with i18n.com_lingua("pt"):
        assert list(sorteio_lista.nomes_das_colunas(x).items())[1] == ("Número", 1)
        assert sorteio_lista.nomes_das_linhas(x) == {"Todas as linhas (6)": "", "Com a coluna «Série» preenchida (1)": "0", "Com a coluna «Nome» preenchida (5)": "2",
                                                    "Com a coluna «Pago» preenchida (3)": "4", "Pago: sim (2)": "4=sim", "Pago: não (1)": "4=não"}
        frases = sorteio_lista.resumo(x, sorteio_lista.apurar_campos(x, "1", "100", "13"))
        soltos = sorteio_lista.ler("1;2\n3;4", cab)
        assert list(sorteio_lista.nomes_das_colunas(soltos).items()) == [("Coluna 1: 1", 0), ("Coluna 2: 2", 1), ("Todas as colunas", sorteio_lista.TODAS)]
        assert list(sorteio_lista.nomes_das_colunas(sorteio_lista.ler("A;A\n1;x\n", cab))) == ["A", "A [2]"]
    assert frases[0] == "Números que entram no sorteio: 2" and sorteio_lista.legivel(sorteio_lista.impressao((3, 77))) in frases[1]
    assert frases[2:] == ["Fora do intervalo ou em «Saltar números», não entram (2): 13, 500", "Não são números de rifa, não entram (1): abc"]
    assert sorted(sorteio_lista.pedido(x, "1", "100", "2", "s", "13")) == [3, 77]
    assert sorteio_lista.pedido(x, "1", "100", "2", "s", "13") == sorteio.pedido("1", "100", "2", "s", "13", (3, 77))
    for args, chave in (((None, "1", "100", "1", "s"), "web_sorteio_lista_vazia"), ((x, "1", "100", "4", "s"), "web_sorteio_lista_poucos"),
                        ((x, "a", "100", "1", "s"), "web_sorteio_erro_numeros"), ((x, "1", "100", "1", ""), "web_sorteio_erro_semente"),
                        ((x, "1", "100", "1", "s", "a-b"), "err_saltar")):
        assert erro_de(sorteio_lista.pedido, *args)[1] == chave


# ------------------------------------------------------------------ logótipo (M5)
def _png(tmp_path, tamanho=(120, 60)) -> Path:
    p = tmp_path / "logo.png"
    Image.new("RGBA", tamanho, (30, 140, 90, 255)).save(p)
    return p


def test_logotipo_a_partir_de_ficheiro(tmp_path):
    m = marca.ler_ficheiro(_png(tmp_path), "ie", 30)
    assert (m.largura, m.altura, m.posicao, m.tamanho) == (120, 60, "ie", 30)


def test_o_canto_automatico_grava_se_no_pedido_e_o_logotipo_aceita_o(tmp_path):
    from core import lugares, pedido_ficheiro
    assert marca.ler_ficheiro(_png(tmp_path), lugares.AUTO, 30).posicao == lugares.AUTO
    assert pedido_ficheiro.de_bytes(pedido_ficheiro.para_bytes({"logo_pos": lugares.AUTO, "fim": "10"}))["logo_pos"] == lugares.AUTO


def test_logotipo_inexistente_ou_que_nao_e_imagem_e_err_logotipo(tmp_path):
    assert erro_de(marca.ler_ficheiro, tmp_path / "nao-existe.png")[1] == "err_logotipo"
    falso = tmp_path / "x.png"
    falso.write_bytes(b"isto nao e uma imagem")
    assert erro_de(marca.ler_ficheiro, falso)[1] == "err_logotipo"


def test_logotipo_grande_demais_recusa_se_sem_o_ler(tmp_path):
    grande = tmp_path / "g.png"
    grande.write_bytes(b"\x89PNG\r\n\x1a\n" + b"0" * (marca.MAX_MB * 1024 * 1024 + 1))
    assert erro_de(marca.ler_ficheiro, grande)[1] == "err_logotipo"


# ------------------------------------------------------------------ galeria: os campos da janela (#350)
def _campos_galeria(**k) -> dict:
    return {"titulo": "", "organizacao": "", **{f"p{i}": "" for i in range(1, galeria.MAX_PREMIOS + 1)}, "data": "", "preco": "", "autorizacao": "", **k}


def test_os_campos_da_janela_da_galeria_dao_os_textos_do_bilhete():
    v = _campos_galeria(titulo=" Rifa ", p1="Cabaz", p3="Livro", p4="escondido", data="24/12", preco=" 2 € ", autorizacao=" 12/2026 ")
    assert galeria.textos_de_campos(v, 3) == galeria.Textos("Rifa", "", ("Cabaz", "Livro"), "24/12", "2 €", "12/2026")
    assert galeria.textos_de_campos(_campos_galeria(), 3).vazio()
    assert len(galeria.textos_de_campos(_campos_galeria(preco="9" * 50), 3).preco) == galeria.MAX_PRECO


def test_a_lista_de_tamanhos_da_janela_da_o_id_certo():
    """Issue #368."""
    assert [galeria.id_do_rotulo(t.rotulo()) for t in galeria.TAMANHOS] == ["grande", "medio", "pequeno"]
    assert galeria.id_do_rotulo("outra coisa") == "grande"


# ------------------------------------------------------------------ pré-visualização com o pedido todo (M1, M3, M5)
@pytest.fixture(scope="module")
def prep_galeria(tmp_path_factory):
    pasta = tmp_path_factory.mktemp("galeria")
    (pasta / "t.pdf").write_bytes(galeria.criar_template("natal", galeria.Textos("Rifa", "Assoc", ("1.º Prémio",), "")))
    (pasta / "a.pdf").write_bytes(galeria.criar_algarismos())
    prep = core.preparar(pasta / "t.pdf", pasta / "a.pdf")
    esc = core.escolha_folha.escolher_folha(prep.info, "A4", "5", "")          # o logotipo so se desenha em modo folha (como na app)
    return core.escolha_folha.preparado_com_folha(prep, esc.disp)


def _png_cor(png: bytes, cor, folga=60) -> int:
    """Quantos pixeis da imagem estao perto de `cor`."""
    b = Image.open(io.BytesIO(png)).convert("RGB").tobytes()
    return sum(1 for i in range(0, len(b), 3) if all(abs(b[i + k] - cor[k]) < folga for k in range(3)))


def test_previa_png_leva_o_prefixo_a_cor_e_os_numeros_saltados(prep_galeria):
    simples = pedido.previa_png(prep_galeria, _tr(fim=30, digitos=4), dpi=80)
    com_tudo = pedido.previa_png(prep_galeria, _tr(fim=30, digitos=4, prefixos=("A-",), saltar=((1, 1),), cor_numeros=(0.0, 0.0, 1.0)), dpi=80)
    assert simples.startswith(b"\x89PNG") and com_tudo.startswith(b"\x89PNG") and simples != com_tudo
    assert _png_cor(com_tudo, (0, 0, 255)) > _png_cor(simples, (0, 0, 255)) + 50          # os numeros ficaram azuis


def test_previa_png_com_logotipo(prep_galeria, tmp_path):
    sem = pedido.previa_png(prep_galeria, _tr(fim=5), dpi=80)
    com = pedido.previa_png(prep_galeria, _tr(fim=5, marca=marca.ler_ficheiro(_png(tmp_path, (200, 100)), "sd", 30)), dpi=80)
    assert _png_cor(com, (30, 140, 90), 20) > _png_cor(sem, (30, 140, 90), 20) + 100         # o logotipo (verde) aparece na rifa


def test_o_titulo_da_previa_na_app_diz_os_numeros_da_folha():
    """`App._ev_previa` tirado de app.py sem o importar (puxa o Tkinter) e corrido com uma janela a fingir."""
    ficheiro = Path(__file__).resolve().parent.parent / "app" / "app.py"
    if not ficheiro.is_file():
        pytest.skip("sem a pasta app/")
    metodo = next(n for n in ast.walk(ast.parse(ficheiro.read_text(encoding="utf-8"))) if isinstance(n, ast.FunctionDef) and n.name == "_ev_previa")
    ambiente = {"core": core, "io": io, "Image": Image}
    exec(compile(ast.Module([metodo], []), str(ficheiro), "exec"), ambiente)  # noqa: S102
    janela, png = Mock(), io.BytesIO()
    Image.new("RGB", (2, 2)).save(png, "PNG")
    ambiente["_ev_previa"](janela, png.getvalue(), _tr(fim=500, digitos=4, saltar=((1, 100),), prefixos=("A-",)), 5)
    assert janela._mostrar_pil.call_args.args[1] == ("previa_titulo_n", {"de": "A-0101", "ate": "A-0105"})


# ------------------------------------------------------------------ visual por época (F1) e contraste das paletas (M10)
def test_visual_por_epoca():
    assert tema.visual_por_epoca(date(2026, 12, 1)) == "natal" and tema.visual_por_epoca(date(2026, 12, 31)) == "natal"
    assert tema.visual_por_epoca(date(2026, 11, 30)) == "premiado" and tema.visual_por_epoca(date(2027, 1, 1)) == "premiado"
    assert tema.visual_por_epoca() in tema.VISUAIS


@pytest.mark.parametrize("visual", tema.VISUAIS)
@pytest.mark.parametrize("modo", (0, 1), ids=("claro", "escuro"))
def test_paleta_cumpre_o_contraste_wcag_aa(visual, modo):
    fixas, extras = tema.PALETAS_VISUAIS[visual]
    p = {**fixas, **extras}
    rgb = lambda nome: tema.hex_para_rgb(p[nome][modo])          # noqa: E731
    for descricao, texto, fundo, minimo in tema.pares_de_contraste(p):
        assert tema.contraste(rgb(texto), rgb(fundo)) >= minimo, f"{visual} {descricao}"
    for botao in ("acento", "acento2", "passo1", "passo2", "passo3", "passo4"):             # o texto escolhido sobre cada cor de botao/passo
        assert tema.contraste(tema.hex_para_rgb(tema.texto_sobre(rgb(botao))), rgb(botao)) >= 4.5, f"{visual} texto sobre {botao}"


def test_as_paletas_dos_visuais_tem_as_mesmas_chaves():
    (f1, e1) = tema.PALETAS_VISUAIS["premiado"]
    assert set(tema.PALETAS_VISUAIS) == set(tema.VISUAIS) == set(tema.NOMES_VISUAIS) and len(tema.VISUAIS) == 14
    for visual, (f2, e2) in tema.PALETAS_VISUAIS.items():
        assert f1.keys() == f2.keys() and e1.keys() == e2.keys(), visual
        assert all(len(par) == 2 and all(len(c) == 7 and c[0] == "#" for c in par) for par in {**f2, **e2}.values()), visual


def test_visual_no_config():
    assert config.preferencias({"visual": "natal"})["visual"] == "natal"
    assert config.preferencias({"visual": "gala"})["visual"] == "gala" and config.preferencias({"visual": "auto"})["visual"] == "auto"
    assert "visual" not in config.preferencias({"visual": "nao-existe"}) and "visual" not in config.preferencias({})
    base = dict(lingua="pt", tema="system", algarismos="", saida="", inicio="1", fim="9", digitos="4", max_ficheiro="3", modo="varios", papel="A4", margem="5")
    assert "visual" not in config.para_gravar(**base) and config.para_gravar(**base, visual="natal")["visual"] == "natal"


# ------------------------------------------------------------------ etiquetas numeradas (B8): os campos da janela «Extras → Etiquetas numeradas»
def test_etiquetas_numeradas_dos_campos_da_janela():
    from core import etiquetas
    e = etiquetas.numerada_de_campos("livre", " 30,5 ", "20", "faixa", "Bengaleiro", "", "#AA0000")
    assert (e.formato, e.largura_mm, e.altura_mm, e.estilo, e.titulo, e.cor) == ("livre", 30.5, 20.0, "faixa", "Bengaleiro", "#aa0000")
    sugerido = etiquetas.numerada_de_campos("48x25", "999", "abc", "moldura", "", "", etiquetas.COR_NUMERADA)
    assert (sugerido.largura_mm, sugerido.altura_mm) == (0.0, 0.0) and sugerido.tamanho_mm() == (48.0, 25.0)   # as medidas só contam com «livre»
    assert erro_de(etiquetas.desenho_numerada, etiquetas.numerada_de_campos("livre", "abc", "20", "moldura", "", "", "#000000"))[1] == "err_numeradas_tamanho"
    d = etiquetas.desenho_numerada(sugerido)
    assert etiquetas.criar_template_numerada(d).startswith(b"%PDF") and etiquetas.por_folha(d.largura, d.altura) == 44
    assert etiquetas.criar_algarismos_numerada().startswith(b"%PDF")
    pulseira = etiquetas.numerada_de_campos("pulseira", "abc", "", "faixa", "Festa", "", etiquetas.COR_NUMERADA)      # #516: medidas fixas
    d = etiquetas.desenho_numerada(pulseira)
    assert etiquetas.por_folha(d.largura, d.altura) == 10


# ------------------------------------------------------------------ código de barras (#506): a caixa de «Extras → Opções» e a das etiquetas numeradas
def test_codigo_de_barras_no_pedido_nos_guardados_e_na_previa():
    from core import entradas, etiquetas, guardados_armazem, lugares, pedido_ficheiro
    campos = {"inicio": "1", "fim": "50", "digitos": "4", "max_ficheiro": "300", "modo": "varios", "papel": "A4", "margem": "5", "barras": True}
    assert pedido_ficheiro.de_bytes(pedido_ficheiro.para_bytes(campos))["barras"] is True
    g = guardados_armazem.de_pedido("festa", campos, "t.pdf", "a.pdf", 1)
    assert g.guardado.barras == "1" and guardados_armazem.para_pedido(g)["barras"] is True
    e = etiquetas.numerada_de_campos("65x35", "", "", "moldura", "", "", "#000000", True)
    assert e.barras and etiquetas.cabem_barras(e)
    prep = entradas.preparar_de_bytes(etiquetas.criar_template_numerada(etiquetas.desenho_numerada(e)), etiquetas.criar_algarismos_numerada())
    assert lugares.tem_barras(prep.info)
    prep = prep.com_folha("A4", 5)
    com, sem = (pedido.previa_png(prep, _tr(digitos=4, barras=b), dpi=72) for b in (True, False))
    assert com != sem


# ------------------------------------------------------------------ calendário de atividades (B7)
def test_calendario_da_janela_windows_o_mesmo_dicionario_do_site():
    """A janela «Calendário de atividades» (app/extras.Calendario) monta o mesmo dicionário do site e passa-o a `calendario_atividades.de_dict`:
    começa pelo exemplo do `core`, avisa das atividades que se cruzam no mesmo local e grava o PDF com `criar_pdf`."""
    from dataclasses import asdict

    from core import calendario_atividades as ca
    ex = ca.exemplo("pt")
    d = asdict(ex)
    d["dias"], d["atividades"] = list(d["dias"]), [{**a, "dias": list(a["dias"])} for a in d["atividades"]]
    c = ca.de_dict(d, "pt")
    assert c == ex
    assert ca.criar_pdf(c).startswith(b"%PDF")
    assert ca.sobreposicoes(c) == []
    d["atividades"].append({"nome": "Concerto", "inicio": "22:00", "fim": "23:00", "local": "palco", "dias": [0], "destaque": False})
    assert ca.sobreposicoes(ca.de_dict(d, "pt")) == [(0, "Arraial com música", "Concerto")]
    d["atividades"].append({"nome": "Sem dia", "inicio": "10:00", "fim": "", "local": "", "dias": [], "destaque": False})
    with pytest.raises(core.ErroRifas) as e:
        ca.validar(ca.de_dict(d, "pt"))
    assert e.value.chave == "err_calendario_incompleta" and e.value.params["n"] == len(d["atividades"])          # diz qual é (#527)


def test_calendario_da_janela_windows_tem_periodo_e_dia_que_nao_conta():
    """A janela «Calendário de atividades» monta `periodo` (hora exata/manhã/tarde, `Calendario._mudar_periodo`) e `conta` (dia feriado/interrupção,
    `Calendario._mudar_conta`) no mesmo formato de dicionário que `calendario_atividades.de_dict` já lê (B11, dez. 2026): um dia «não conta» fica sem
    atividades e uma atividade com período não leva hora exata."""
    from core import calendario_atividades as ca
    d = {"titulo": "t", "subtitulo": "", "rodape": "", "desenho": "quermesse", "disposicao": "lista", "formato": "A4", "orientacao": "vertical",
        "mostrar_fim": True, "mostrar_local": True, "domingo_primeiro": False,
        "dias": [{"semana": 4, "data": "", "conta": True}, {"semana": 5, "data": "", "conta": False}],
        "atividades": [{"nome": "Manhã de jogos", "inicio": "", "fim": "", "local": "", "destaque": False, "periodo": "manha", "dias": [0]}]}
    c = ca.de_dict(d, "pt")
    assert c.dias[1].conta is False and c.atividades[0].periodo == "manha"
    assert ca.criar_pdf(c).startswith(b"%PDF")


# ------------------------------------------------------------------ cartela de 100 números (#371)
def test_cartela_da_janela_windows_o_mesmo_dicionario_do_site_e_o_sorteio_com_o_intervalo():
    """A janela (app/extras.Cartela) monta o dicionário do site a partir das caixas, desenha com `criar_pdf` e passa `cartela.intervalo` ao sorteio."""
    from core import cartela
    for inicio, numeros in ((0, range(100)), (1, range(1, 101))):
        c = cartela.de_dict({"titulo": " Rifa ", "premio": "", "preco": "1,50", "data": "", "inicio": inicio})
        assert c == cartela.Cartela(titulo="Rifa", preco="1,50", inicio=inicio) and cartela.criar_pdf(c, "pt").startswith(b"%PDF")
        de, ate = cartela.intervalo(c)
        assert sorted(sorteio.pedido(str(de), str(ate), "100", "codigo", "")) == list(numeros)
    assert erro_de(cartela.criar_pdf, cartela.de_dict({"preco": "barato"}), "pt")[1] == "web_calc_valor_invalido"


# ------------------------------------------------------------------ cartaz da festa (B10)
def test_cartaz_da_janela_windows_o_mesmo_dicionario_do_site():
    """A janela «Cartaz da festa» (app/extras.Cartaz) começa pelo exemplo do `core` (como o site), monta o mesmo dicionário de `cartaz.para_dict`
    (sem o logótipo nem a imagem de fundo, que nunca se guardam) e passa-o a `cartaz.de_dict`/`criar_pdf`; um programa sem atividade dá
    `err_cartaz_programa`."""
    from core import cartaz as cz

    titulo, subtitulo, data_hora, local = cz.EXEMPLO
    c = cz.Cartaz(titulo=titulo, subtitulo=subtitulo, data_hora=data_hora, local=local,
                  programa=(cz.ItemPrograma("21h", "Jantar"),), linhas=("Entrada livre",))
    d = cz.para_dict(c)
    assert "logotipo" not in d and "fundo" not in d
    outro = cz.de_dict(d)
    assert outro == replace(c, logo=b"", fundo=b"")
    assert cz.criar_pdf(outro).startswith(b"%PDF")
    d["programa"] = [{"hora": "22h", "atividade": ""}]
    with pytest.raises(core.ErroRifas) as e:
        cz.validar(cz.de_dict(d))
    assert e.value.chave == "err_cartaz_programa"


def test_exportar_folha_de_entrega_nome_e_blocos():
    import pypdf
    tr = _tr(prefixos=("A-", "B-"), saltar=((2, 3),))
    nome, pdf = controlo.exportar_entrega(tr, series.bilhetes(tr), "pt", 10)
    assert nome == "Entrega - Rifa de Natal.pdf" and pdf.startswith(b"%PDF")
    texto = pypdf.PdfReader(io.BytesIO(pdf)).pages[0].extract_text()
    assert "Entrega dos blocos" in texto and "A-001" in texto and "B-004" in texto


# ------------------------------------------------------------------ crachás, certificados e marcadores (#514)
def test_crachas_da_janela_windows_o_mesmo_dicionario_do_site():
    """A janela (app/extras.Crachas) monta o dicionário do site (com a lista tal como está na caixa) e passa-o a `crachas.de_dict`/`criar_pdf`."""
    from core import crachas
    d = {"tipo": "mesa", "nomes": "Ana\n\nRui", "evento": "Festa", "texto": "", "frase": "", "data": ""}
    x = crachas.de_dict(d)
    assert x == crachas.Lista(tipo="mesa", nomes="Ana\n\nRui", evento="Festa") and crachas.criar_pdf(x, "pt").startswith(b"%PDF")
    assert erro_de(crachas.criar_pdf, crachas.de_dict({**d, "nomes": "Ana\nשלום"}), "pt")[1] == "err_crachas_letra"


# ------------------------------------------------------------------ folhas de organização (#515)
def test_organizacao_da_janela_windows_o_mesmo_dicionario_do_site():
    """A janela (app/extras.Organizacao) monta o dicionário do site e passa-o a `organizacao.de_dict`/`criar_pdf`."""
    from core import organizacao
    d = {"tipo": "leva", "evento": "Festa", "data": "", "linhas": organizacao.exemplos("leva", "pt"), "em_branco": False}
    x = organizacao.de_dict(d)
    assert x.linhas[0] == ("Bolo de chocolate", "", "2") and organizacao.criar_pdf(x, "pt").startswith(b"%PDF")
    assert erro_de(organizacao.criar_pdf, organizacao.de_dict({**d, "linhas": [["שלום", "", ""]]}), "pt")[1] == "err_org_letra"


# ------------------------------------------------------------------ cartões de bingo (#513)
def test_bingo_da_janela_windows_o_mesmo_dicionario_do_site():
    """A janela (app/extras.Bingo) monta o dicionário do site e passa-o a `bingo.de_dict`/`criar_pdf`: o mesmo código dá os mesmos cartões nos dois."""
    from core import bingo
    d = {"tipo": "90", "palavras": "", "tamanho": 5, "quantos": 3, "por_folha": 4, "evento": "Festa", "codigo": bingo.codigo_de("90", 5, [], "234567")}
    x = bingo.de_dict(d)
    assert x == bingo.Bingo("90", "", 5, 3, 4, "Festa", d["codigo"]) and bingo.criar_pdf(x, "pt").startswith(b"%PDF")
    assert erro_de(bingo.criar_pdf, bingo.de_dict({**d, "tipo": "75"}), "pt")[1] == "err_bingo_codigo"


def test_o_editor_da_janela_windows_nao_aceita_medidas_impossiveis():
    """#544: «99999» deixava o desenho por atualizar e «nan» dava um erro interno."""
    from core import editor_modelo
    m = editor_modelo.Modelo()
    m.pagina(largura=float("nan"), altura=float("inf"))
    assert (m.largura, m.altura) == (535.0, 152.0)
    ret = next(e for e in m.elementos if e.tipo == "retangulo")
    assert m.definir(ret.id, w=99999.0) and ret.w == 1200
    assert not m.definir(ret.id, w=float("nan")) and ret.w == 1200
    assert m.definir(ret.id, x=-5000.0) and ret.x == -200
    m.desenho()                                                              # o desenho continua a servir


def test_uma_atividade_nova_comeca_no_primeiro_dia_que_conta():
    from core import calendario_atividades as ca
    assert ca.primeiro_dia_que_conta([False, True, True]) == (1,)
    assert ca.primeiro_dia_que_conta([True, True]) == (0,)
    assert ca.primeiro_dia_que_conta([False, False]) == ()
