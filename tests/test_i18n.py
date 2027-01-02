"""Caracterizacao: textos de todas as linguas (idiomas/) e i18n.t / i18n.definir.

Nota: o teste de paridade abaixo verifica os DADOS (i18n.TEXTOS). A mesma verificacao existe em app.verificar_traducoes(),
mas essa vive em app.py (Tkinter) e por isso nao se importa aqui - ver «Não testável ainda» no docs/MIGRATION_PLAN.md.
"""
import re

import pytest

import core
from core import i18n
from core.idiomas import NOMES, ORDEM, TEXTOS

PARAMS = re.compile(r"\{(\w+)\}")


def test_linguas_e_ordem():
    assert ORDEM == ["pt", "pt-br", "en", "es", "fr", "de", "it", "nl", "pl", "sv", "cs", "ro", "el", "ru", "tr", "zh", "ja", "ko", "hi", "ca", "uk", "id", "vi"]
    assert list(NOMES) == ORDEM and list(TEXTOS) == ORDEM
    assert list(i18n.LINGUAS.items())[:4] == [("pt", "Português (Portugal)"), ("pt-br", "Português (Brasil)"), ("en", "English"), ("es", "Español")]
    assert NOMES["zh"] == "简体中文" and NOMES["hi"] == "हिन्दी" and NOMES["ca"] == "Català" and NOMES["uk"] == "Українська"


def test_todas_as_linguas_tem_285_chaves_iguais_ao_portugues():
    ref = TEXTOS["pt"]
    assert len(ref) == 1314                  # issue #615: +7, web_drand_* (ronda ou hora anunciada); issue #561: +15 (página inicial: 4 cartões, vantagens e descrições das ferramentas, sem os destaques antigos); issues #571-#576: +7, web_licencas, web_a_seguir, web_passo_feito, web_falta_*, web_mais_opcoes e web_listas_partilha; issue #527: +1, err_calendario_incompleta; issue #534: +1, web_fich_entrega; issue #534: +21, web_fich_* e web_cartaz_hora_ex; issue #555: +2, web_qr_nome_*; issue #531: +3, err_entre, err_minimo e err_saltar_tudo; issue #519: +42, equipas, pares e amigo secreto; issue #518: +37, mapa de mesas; issue #507: +21, um texto em cada bilhete; issue #517: +13, convite em imagem e agenda; issue #515: +48, folhas de organização; issue #516: +4, pulseiras; issue #506: +5, código de barras; issue #512: +11, sorteio noutro site; issue #505: +19, folhas picotadas e tut_f_picotadas_*; issue #513: +39, web_bingo*, win_* e tut_f_bingo_*; issue #510: +27, web_sorteio_nomes*, win_* e tut_f_nomes_*; issue #508: +7, web_comprovativo_* e tut_f_comprovativo_* (comprovativo do bilhete em imagem); issue #511: +17, web_sorteio_img*, web_feitos_* e tut_f_sorteio_imagem_*; issue #504: +11, web_verso*, err_verso_*, web_frente_verso, resumo_verso, web_ficha_verso e tut_f_verso_*; issue #502: +41, web_quadro_* e tut_f_quadro_*; issue #514: +27, web_crachas_*, err_crachas_* e tut_f_crachas_*; issue #503: +8, web_sufixo*, web_passo*, err_sufixo, err_passo e tut_f_passo_*; issue #501: +11, web_palco_* e tut_f_palco_* (sorteio em ecra inteiro); issue #500: +27, web_sorteio_lista* e tut_f_lista_sorteio_*; issue #499: +7, folha de entrega dos blocos; issue #498: +8, web_ordem*, previa_titulo_pilha, web_ficha_ordem_pilha e tut_f_pilha_*; issue #446: +1, win_fechar_alterada; issue #266: +1, win_guardados_renomear; issue #458: +1, err_template_pagina; issue #408: +1, aviso_tapa_numero; issue #433: +1, err_foto; issue #356: +2, web_graficas_*; issue #391: +1, web_muitos_pedidos; issue #421: +3, web_base_indisponivel e web_motor_*; issue #423: +1, web_calendario_semana_cheia; issue #424: +1, web_calc_dividir; issue #337: +1, web_rodape_info; issue #371: +10, *_cartela_* (cartela de 100 numeros); onda 3E: +38 (modelos-de-rifa, texto do sorteio, ligacoes entre ferramentas); issues #274, #278, #307 e #369: +5 (/criar); issue #309: +7, web_ficha_* (numeracao, picotado e blocos); issues #382, #355 e #346: +12 (privacidade, citar um comentario, erros no browser); issue #383: +5, web_qr_id_* e err_qr_id (identificador da rifa); issue #368: +2, web_galeria_tamanho/err_galeria_nao_cabe; issue #370: +2, web_galeria_autorizacao/web_galeria_autorizacao_dica; issue #350: +1, err_galeria_numero; #349: +2, web_sobre_donativos/web_sobre_publicidade; issue #352: +2, web_sorteio_partilhar/web_sorteio_partilhar_texto; issue #336: +6, web_editor_ex_* (o modelo inicial do editor, que vai para o PDF); issue #287: +1, web_editor_elementos (lista dos elementos do editor); issue #299: +3, web_partilha_guardado/voltar/ficar (o rascunho que uma ligação partilhada substitui); issue #300: +1, web_confirmar_apagar (janela de «Recomeçar» e «Limpar tudo»); issue #285: +1, err_precario_preco (preço inválido junto ao campo); issue #319: +2, web_guia_por/web_guia_atualizado (autoria e data visíveis nos guias); issue #297: +1, web_tentar_de_novo; issue #329: +1, web_calc_valor_invalido (calculadora de rentabilidade); issue #276: +5, web_galeria_exemplo_*/web_cartaz_exemplo_*; issue #359: +1, err_cartaz_titulo; web_servidor_cheio: +1; docs/PLANO_GUARDADOS.md: +23, err_guardado_*/web_guardados_*/tut_f_guardados_* — "os meus guardados" (guardar e repor template, algarismos e opções com nome, sem contas); falta a janela da app Windows (core/guardados_armazem.py já tem a lógica), decisão do dono 2026-12-22; issue #247 (imagens da landing): +10, web_lp_img_folha/web_lp_galeria_titulo|_texto|_cta/web_lp_caso_*; issue #242: +1, web_api_texto — texto da página /api (promove a API pública v1 já existente); issues #223/#228: +25, web_lp_ver_como/web_lp_como_*/web_lp_passo[1-3]_*/web_lp_destaques_*/web_lp_destaque_linguas_*/web_lp_destaque_semconta_*/web_lp_destaque_sorteio_*/web_lp_destaque_series_*/web_lp_casos_*/web_lp_ver_guia/web_lp_faq_ver_todas/web_lp_cta_final_* — secções novas da landing (como funciona, destaques, casos de uso, faq, cta final); issue #238: +2, web_sessao_a_expirar/web_sessao_continuar — aviso de sessão perto de expirar por inatividade, só em "/criar"; 150 da app + 11 web (web_*) + 316 em web_extra.py + 66 em textos_novos.py e tutoriais.py (B5b: +3, web_lp_*; B5c: +8, web_menu_*/web_brevemente; B6: +3, web_cookies_*; B7: +31, err_calendario_*/web_calendario_*/tut_f_calendario_*; B8: +15, err_numeradas_*/web_numeradas_*/tut_f_numeradas_*; B9: +2, web_blog_canal/web_blog_video_abrir; B10: +28, err_cartaz_*/web_cartaz_*/web_precario_logo_cabecalho/tut_f_cartaz_*/win_cartaz_guardar/win_cartaz_abrir — imagem de fundo própria e janela Windows, decisão do dono 2026-12-18; B11.2: +2, resumo_unico_papel/resumo_varios_papel — estimativa de folhas de papel no resumo antes de gerar; B11.8: +1, web_sorteio_ler_voz — ler o número sorteado em voz alta, Web Speech API; B11.3: +1, web_aviso_licenca — checklist da licença no 1.º passo do gerador; B11.4: +14, err_cartao_*/web_cartao_*/tut_f_vencedor_* — cartão do vencedor, dentro da página do sorteio; B11.6: +12, web_ficha_* — ficha de encomenda para a gráfica, no passo «Números» do gerador; falta o tópico do tutorial, o seu vídeo — bloqueado pela issue #208 em e2e/videos.spec.ts — e a paridade Windows, decisão do dono 2026-12-19; B11.7: +12, web_msg_comprador_*/tut_f_whatsapp_* — mensagem pronta para WhatsApp a um comprador, no passo «Números»; falta a paridade Windows, decisão do dono 2026-12-19; B11.1: +11, web_reconciliar_*/tut_f_reconciliar_* — reconciliação de vendas em numerário, 2.ª secção da página `/calculadora-de-rifa`; falta a paridade Windows, decisão do dono 2026-12-19; B11.5: +6, web_sorteio_premio_*/tut_f_premios_* — vários prémios independentes, cada um com a sua semente, na página do sorteio; falta a paridade Windows, decisão do dono 2026-12-19; calendário — manhã/tarde e dias que não contam: +4, web_calendario_hora_exata/web_calendario_manha/web_calendario_tarde/web_calendario_nao_conta — atividades com período do dia em vez de hora exata, e dias (feriados/interrupções) que ficam em branco; falta a paridade Windows, decisão do dono 2026-12-19; crescimento: +1, web_qr_promocao — ligação ao site na página de verificação do QR; crescimento: +3, web_assinatura/tut_f_assinatura_t/tut_f_assinatura_b — caixa «mostrar o endereço do gerador no rodapé do bilhete», desligada por omissão; falta a paridade Windows, decisão do dono 2026-12-21)
    for lg, textos in TEXTOS.items():
        assert textos.keys() == ref.keys(), lg


def test_todas_as_linguas_tem_os_mesmos_parametros_que_o_portugues():
    ref = TEXTOS["pt"]
    for lg, textos in TEXTOS.items():
        for k, v in textos.items():
            assert set(PARAMS.findall(v)) == set(PARAMS.findall(ref[k])), f"{lg}: {k}"


def test_nenhum_texto_vazio():
    for lg, textos in TEXTOS.items():
        assert all(isinstance(v, str) and v.strip() for v in textos.values()), lg


def test_t_na_lingua_atual_e_com_parametros():
    assert i18n.atual() == "pt"
    assert i18n.t("nenhum") == "nenhum"
    assert i18n.t("err_digitos", max=12) == "O número de algarismos tem de estar entre 1 e 12."
    i18n.definir("en")
    assert i18n.atual() == "en"
    assert i18n.t("err_digitos", max=12) == TEXTOS["en"]["err_digitos"].format(max=12)
    assert i18n.t("err_digitos", max=12) != TEXTOS["pt"]["err_digitos"].format(max=12)


def test_singular_plural_e_casa_decimal_na_lingua():
    def pronto(lg, paginas, mb):
        return i18n.traduzir("log_pronto_ok", lg, nome="a.pdf", paginas=paginas, mb=mb)
    assert pronto("pt", 1, 0.1) == "✔ a.pdf: 1 página, 0,1 MB" and pronto("pt", 4, 12.34) == "✔ a.pdf: 4 páginas, 12,3 MB"
    assert pronto("en", 1, 0.1) == "✔ a.pdf: 1 page, 0.1 MB" and pronto("fr", 2, 0.1) == "✔ a.pdf : 2 pages, 0,1 Mo"
    assert pronto("pl", 1, 0.1) == "✔ a.pdf: 0,1 MB, strony: 1"                 # mais de duas formas: frase neutra
    assert i18n.traduzir("est_ok", "pt", n=1) == "✔ 1 PDF gerado e verificado."
    assert i18n.traduzir("est_ok", "pt-br", n=2) == "✔ 2 PDFs gerados e verificados."


def test_o_plural_escolhe_se_por_um_parametro_que_existe():
    """`{n:um|varios}` tem de ter duas palavras diferentes e usar um parametro que o portugues tambem tem."""
    ref = TEXTOS["pt"]
    for lg, textos in TEXTOS.items():
        for k, v in textos.items():
            for nome, um, varios in re.findall(r"\{(\w+):([^{}|]*)\|([^{}|]*)\}", v):
                assert "{%s}" % nome in ref[k] and um and varios and um != varios, f"{lg}: {k}"


def test_definir_lingua_desconhecida_volta_ao_portugues():
    i18n.definir("en")
    i18n.definir("xx")
    assert i18n.atual() == "pt"


def test_chave_inexistente_levanta_keyerror():
    with pytest.raises(KeyError):
        i18n.t("chave_que_nao_existe")


def test_falta_numa_lingua_usa_o_portugues(monkeypatch):
    monkeypatch.delitem(TEXTOS["en"], "nenhum")
    i18n.definir("en")
    assert i18n.t("nenhum") == "nenhum"        # cai no texto em portugues


def test_t_sem_parametros_nao_aplica_format():
    # sem kwargs devolve o texto tal e qual, mesmo com {chaves}
    assert "{max}" in i18n.t("err_digitos")


def test_t_com_parametro_em_falta_levanta_keyerror():
    with pytest.raises(KeyError):
        i18n.t("err_digitos", outro=1)


def test_cada_erro_do_motor_tem_texto_em_todas_as_linguas():
    chaves = ["err_nome", "err_intervalo", "err_digitos", "err_max", "err_max_multiplo", "err_abrir_template",
              "err_sem_paginas", "err_sem_exemplos", "err_sequencia", "err_apagar", "err_folha_varias",
              "err_rifa_grande", "err_sem_ficheiro_algarismos", "err_ficheiro_inexistente", "err_formato",
              "err_usar_ficheiro", "err_img_simbolos", "err_pasta", "err_gravar", "cancelado"]
    for lg in TEXTOS:
        for k in chaves:
            assert k in TEXTOS[lg], (lg, k)


def test_os_erros_dizem_o_passo_seguinte():
    """#282: o que falhou e, a seguir, o que fazer. Os nomes dos botoes sao os da ajuda oficial do Canva em cada lingua."""
    assert i18n.traduzir("err_abrir_template", "pt", erro="«x.pdf»") == (
        "Não foi possível abrir este ficheiro como PDF:\n«x.pdf»\n\n"
        "No Canva, abra «Partilhar», descarregue como «PDF para impressão» e carregue o ficheiro novo.")
    assert "“Share” › “Download” › “PDF Print”" in TEXTOS["en"]["err_abrir_template"]
    assert "«Compartilhar»" in TEXTOS["pt-br"]["err_abrir_template"]
    for lg, textos in TEXTOS.items():
        problema, _, passo = textos["err_abrir_template"].partition("\n\n")
        assert "{erro}" in problema and "Canv" in passo and "PDF" in passo.upper(), lg
        assert "PNG" in textos["err_editor_imagem"] and "{mb}" in textos["err_editor_imagem"] and "{px}" in textos["err_editor_imagem"], lg
        assert "{ext}" in textos["err_pedido_ficheiro"], lg
        assert len(re.findall(r"[.。।]", textos["err_guardado_codigo_invalido"])) >= 2, lg       # duas frases: o problema e o que fazer


def test_o_tutorial_da_galeria_diz_os_alfabetos_que_as_letras_aceitam():
    # #409: os desenhos aceitam grego, cirílico, chinês, japonês e coreano (`core/letras.py`), não só o latino
    grego = {"pt": "grego", "en": "Greek", "es": "griego", "fr": "grec", "de": "griechische", "it": "greco", "nl": "Griekse", "pl": "grecki", "sv": "grekiska",
             "cs": "řečtinu", "ro": "grec", "el": "ελληνικό", "ru": "греческий", "tr": "Yunan", "zh": "希腊", "ja": "ギリシャ", "ko": "그리스", "hi": "ग्रीक",
             "ca": "grec", "uk": "грецьку", "id": "Yunani", "vi": "Hy Lạp"}
    for lg, palavra in grego.items():
        assert palavra in i18n.traduzir("tut_f_galeria_b", lg, onde=""), lg


def test_detetar_devolve_uma_lingua_suportada():
    # a parte do Windows (kernel32) nao se testa; so se garante que o resultado e sempre uma lingua valida
    assert i18n.detetar() in i18n.LINGUAS


@pytest.mark.parametrize("codigo, lingua", [("pt-PT", "pt"), ("pt_BR", "pt-br"), ("pt-br", "pt-br"), ("pt", "pt"), ("zh-CN", "zh"), ("EN-us", "en"), ("de", "de"),
                                            ("xx-YY", "en"), ("", "en"), ("hi-IN", "hi")])
def test_lingua_de_codigo(codigo, lingua):
    assert i18n.lingua_de_codigo(codigo) == lingua


def test_detetar_prioridades(monkeypatch):
    monkeypatch.delenv("RIFAS_LINGUA", raising=False)
    assert i18n.detetar("pt-PT") == "pt" and i18n.detetar("ja-JP") == "ja" and i18n.detetar("xx") == "en"
    monkeypatch.setattr(i18n.locale, "getlocale", lambda: ("fr_FR", "UTF-8"))
    assert i18n.detetar() == "fr"                                  # sem codigo do sistema usa o locale do Python
    assert i18n.detetar("es-ES") == "es"                           # o codigo do sistema ganha ao locale
    monkeypatch.setattr(i18n.locale, "getlocale", lambda: (None, None))
    assert i18n.detetar() == "en"
    monkeypatch.setenv("RIFAS_LINGUA", "ko")
    assert i18n.detetar("pt-PT") == "ko"                           # a variavel de ambiente ganha a tudo
    monkeypatch.setenv("RIFAS_LINGUA", "klingon")
    assert i18n.detetar("pt-PT") == "pt"                           # valor invalido ignora-se
    assert i18n.ENV_LINGUA == "RIFAS_LINGUA"


def test_detetar_locale_que_rebenta(monkeypatch):
    monkeypatch.delenv("RIFAS_LINGUA", raising=False)

    def mau():
        raise ValueError("locale estragado")
    monkeypatch.setattr(i18n.locale, "getlocale", mau)
    assert i18n.detetar() == "en"


def test_verificar_traducoes_dados_reais_ok():
    assert i18n.verificar_traducoes() == []


def test_verificar_traducoes_deteta_problemas(monkeypatch):
    monkeypatch.delitem(TEXTOS["en"], "nenhum")
    monkeypatch.setitem(TEXTOS["de"], "chave_extra", "x")
    monkeypatch.setitem(TEXTOS["es"], "err_digitos", "sin parametros")
    assert sorted(i18n.verificar_traducoes()) == ["de: chave a mais chave_extra", "en: falta nenhum",
                                                  "es: parametros diferentes em err_digitos"]


def test_erro_rifas_traduz_com_a_lingua_global():
    e = core.ErroRifas("err_nome")
    pt = str(e)
    i18n.definir("de")
    assert str(e) != pt


def test_pt_br_negoceia_pelo_cabecalho_e_tem_etiqueta_bcp47():
    assert i18n.lingua_de_accept_language("pt-BR,pt;q=0.9,en;q=0.8") == "pt-br"
    assert i18n.lingua_de_accept_language("pt-PT,pt;q=0.9") == "pt" and i18n.lingua_de_accept_language("pt") == "pt"
    assert i18n.lingua_de_accept_language("en;q=0.9,pt-BR;q=1") == "pt-br"
    assert i18n.bcp47("pt-br") == "pt-BR" and i18n.bcp47("pt") == "pt" and i18n.bcp47("zh") == "zh"


def test_pt_br_vem_do_pt_pelo_glossario_e_as_chaves_sao_as_mesmas():
    assert set(TEXTOS["pt-br"]) == set(TEXTOS["pt"])
    assert i18n.traduzir("app_nome", "pt-br") == "Gerador de Rifas"
    pt, br = TEXTOS["pt"], TEXTOS["pt-br"]
    mudadas = [k for k in pt if pt[k] != br[k]]
    assert len(mudadas) > 50 and all(isinstance(br[k], str) for k in br)


# #280: em português o ficheiro da pessoa chama-se «modelo» (e os da galeria «desenhos»), nunca «template». A única exceção é a entrada do
# glossário «Modelo (ou template)», para quem procura a palavra inglesa.
_EXCECOES_TEMPLATE = ("Modelo (ou template)",)
_TEMPLATE = re.compile(r"(?<![\w{/.-])templat", re.I)   # não apanha {parâmetros}, nomes de chaves nem endereços


def _folhas(o):
    if isinstance(o, str):
        yield o
    elif isinstance(o, dict):
        for v in o.values():
            yield from _folhas(v)
    elif isinstance(o, (list, tuple)):
        for v in o:
            yield from _folhas(v)


def _com_template(textos):
    achados = []
    for origem, texto in textos:
        for e in _EXCECOES_TEMPLATE:
            texto = texto.replace(e, "")
        achados += [(origem, texto[max(0, m.start() - 40):m.end() + 40]) for m in _TEMPLATE.finditer(texto)]
    return achados


@pytest.mark.parametrize("lg", ["pt", "pt-br"])
def test_em_portugues_diz_se_modelo_e_nunca_template(lg):
    from core import tutorial
    from web import faq, glossario, guias, legal_partilhas, legal_preferencias, seo, textos_legais

    textos = [(f"interface {k}", v) for k, v in i18n.TEXTOS[lg].items()]
    textos += [("faq", t) for t in _folhas(faq.perguntas(lg))]
    textos += [("glossário", t) for t in _folhas(glossario.dados(lg))]
    textos += [(f"guia {n}", t) for n in guias.NOMES for t in _folhas(guias.DADOS[n][lg])]
    textos += [(f"legal {n}", t) for n in textos_legais.NOMES for t in _folhas(textos_legais.pagina(n, lg))]
    textos += [(m.__name__, t) for m in (legal_partilhas, legal_preferencias) for t in _folhas(m.TEXTOS[lg])]
    with i18n.com_lingua(lg):
        textos += [(f"tutorial {p}", t) for p in tutorial.PLATAFORMAS for t in _folhas(tutorial.lista_de_topicos(p))]
    # as páginas como o servidor as entrega (título, descrição, dados estruturados e corpo); o registo de alterações é história
    casca = '<html lang="pt"><head><!--seo:cabecalho--></head><body><div id="raiz"><!--seo:corpo--></div></body></html>'
    textos += [(f"página {p.caminho}", seo.renderizar(casca, p, "https://exemplo.pt", lg))
               for p in seo.ROTAS.values() if p.caminho not in ("/changelog", "/novidades")]
    assert not _com_template(textos), _com_template(textos)[:10]


@pytest.mark.parametrize("lg", ["es", "fr", "it", "nl", "pl"])
def test_a_interface_nao_deixa_template_perdido(lg):
    achados = _com_template((k, v) for k, v in i18n.TEXTOS[lg].items())
    assert not achados, achados


def test_um_so_bilhete_no_singular_mesmo_quando_o_numero_ja_chega_escrito():
    """O resumo passa os numeros ja formatados (`"1"`, `"1 000"`): com um so dizia «1 bilhetes» (#459)."""
    assert i18n.traduzir("web_se_vender_todos", "pt", n="1", preco="2,00 €", total="2,00 €") == "1 bilhete a 2,00 € = 2,00 € se vender todos."
    assert i18n.traduzir("web_se_vender_todos", "de", n="1 000", preco="2 €", total="2 000 €").startswith("1 000 Lose ")
    assert i18n.traduzir("est_erros", "pt", n=1).endswith("1 ficheiro.") and i18n.traduzir("est_erros", "pt", n=2).endswith("2 ficheiros.")


def test_nenhum_texto_tem_plurais_entre_parenteses():
    chaves = ("err_sequencia", "est_erros", "existem", "web_etiquetas_total")
    assert not [(lg, k) for lg in i18n.LINGUAS if lg != "ko" for k in chaves       # em coreano, «이(가)» e uma particula, nao um plural
                if re.search(r"\w\([^\W\d_]{1,4}\)|vez/veces|volta/e|foglio/i", i18n.TEXTOS[lg][k])]


def test_um_so_par_de_aspas_e_um_artigo_no_singular():
    """#532: sem «» misturado com “” no turco, hindi, indonésio e vietnamita, e nunca «1 artigos»."""
    for lg in ("tr", "hi", "id", "vi"):
        assert not [k for k, v in i18n.TEXTOS[lg].items() if "«" in v or "»" in v], lg
    assert i18n.traduzir("web_precario_escolhidos", "pt", n=1) == "Preços (1 artigo)"
    assert i18n.traduzir("web_precario_escolhidos", "pt", n=3) == "Preços (3 artigos)"


def test_o_chines_nao_chama_lotaria_do_estado_a_um_bilhete_de_rifa():
    assert not [k for k, v in i18n.TEXTOS["zh"].items() if "彩票" in v]
