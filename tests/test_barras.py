"""#506: o código de barras Code 128 no bilhete. A prova de que «se lê num leitor» é um descodificador escrito aqui, a partir da tabela da norma (não da
biblioteca que o desenha), sobre os PDFs rasterizados."""
import dataclasses

import pypdfium2 as pdfium
import pytest
from core import ErroRifas, barras, entradas, escolha_folha, etiquetas, galeria, lugares, motor, qr

# larguras (barra, espaço, barra...) dos valores 0 a 106 do Code 128
TABELA = """212222 222122 222221 121223 121322 131222 122213 122312 132212 221213 221312 231212 112232 122132 122231 113222 123122 123221 223211 221132
221231 213212 223112 312131 311222 321122 321221 312212 322112 322211 212123 212321 232121 111323 131123 131321 112313 132113 132311 211313
231113 231311 112133 112331 132131 113123 113321 133121 313121 211331 231131 213113 213311 213131 311123 311321 331121 312113 312311 332111
314111 221411 431111 111224 111422 121124 121421 141122 141221 112214 112412 122114 122411 142112 142211 241211 221114 413111 241112 134111
111242 121142 121241 114212 124112 124211 411212 421112 421211 212141 214121 412121 111143 111341 131141 114113 114311 411113 411311 113141
114131 311141 411131 211412 211214 211232 2331112""".split()
VALOR = {p: i for i, p in enumerate(TABELA)}
START_B, START_C, STOP, CODE_C, CODE_B = 104, 105, 106, 99, 100


def _simbolo(larguras: list, modulos: int = 11) -> int | None:
    m = sum(larguras) / modulos
    return VALOR.get("".join(str(max(1, min(4, round(v / m)))) for v in larguras))


def _descodificar(corridas: list) -> str | None:
    """O texto de um código que comece em `corridas[0]` (uma barra), ou None. Confirma o dígito de controlo."""
    inicio = _simbolo(corridas[:6])
    if inicio not in (START_B, START_C):
        return None
    valores, i = [], 6
    while i + 6 <= len(corridas):
        if i + 7 <= len(corridas) and _simbolo(corridas[i:i + 7], 13) == STOP:
            break
        if (v := _simbolo(corridas[i:i + 6])) is None:
            return None
        valores.append(v)
        i += 6
    else:
        return None
    if not valores or (inicio + sum(k * v for k, v in enumerate(valores[:-1], 1))) % 103 != valores[-1]:
        return None
    modo, texto = inicio, ""
    for v in valores[:-1]:
        if modo == START_C and v < 100:
            texto += f"{v:02d}"
        elif modo == START_C and v == CODE_B:
            modo = START_B
        elif modo == START_B and v == CODE_C:
            modo = START_C
        elif modo == START_B and v < 95:
            texto += chr(v + 32)
        else:
            return None
    return texto


def ler(pdf: bytes, dpi: int = 300) -> set:
    """Os códigos lidos na 1.ª página, como um leitor: linha a linha, depois de uma margem branca, e outra vez com a folha de lado (há bilhetes rodados)."""
    doc = pdfium.PdfDocument(pdf)
    im = doc[0].render(scale=dpi / 72, grayscale=True).to_pil().convert("L")
    doc.close()
    return _ler_linhas(im, dpi) | _ler_linhas(im.rotate(90, expand=True), dpi) | _ler_linhas(im.rotate(270, expand=True), dpi)


def _ler_linhas(im, dpi: int) -> set:
    largura, altura = im.size
    dados = im.tobytes()
    lidos = set()
    for y in range(0, altura, int(dpi / 25.4 * 2)):              # de 2 em 2 mm: o código tem pelo menos 6 mm de altura
        linha = dados[y * largura:(y + 1) * largura]
        corridas, cor, n = [], True, 0                           # True = escuro
        for v in linha:
            if (v < 128) == cor:
                n += 1
            else:
                corridas.append(n)
                cor, n = not cor, 1
        corridas.append(n)
        for i in range(2, len(corridas) - 6, 2):                  # índices pares = escuro (a 1.ª corrida, escura, pode ter comprimento 0)
            if corridas[i - 1] < 8 * sum(corridas[i:i + 6]) / 11:  # a margem de silêncio
                continue
            if (texto := _descodificar(corridas[i:])) is not None:
                lidos.add(texto)
    return lidos


TEXTOS = galeria.Textos("Rifa da Associação Cultural", "Grupo Desportivo", ("1.º Cabaz", "2.º Presunto", "3.º Bolo-rei"), "Sorteio a 24 de dezembro")
CHEIOS = galeria.Textos(TEXTOS.titulo, TEXTOS.organizacao, tuple(f"{i}.º Prémio" for i in range(1, 9)), TEXTOS.data, "2,50 €", "123/2026")


@pytest.fixture(scope="module")
def algarismos():
    return galeria.criar_algarismos()


def preparar(template: bytes, algarismos: bytes):
    prep = entradas.preparar_de_bytes(template, algarismos)
    return dataclasses.replace(prep, disp=escolha_folha.escolher_folha(prep.info, "A4", "5", "", False, "", "", "").disp)


def conferir(prep, inicio: int, fim: int, prefixo: str = "", sufixo: str = "", **kw):
    pdf = motor.pdf_da_previa(prep, inicio, 4, fim, prefixo=prefixo, prefixos=(prefixo,) if prefixo else (), sufixo=sufixo, barras=True, **kw)
    esperado = {prefixo + n + sufixo for n in motor.numeros_da_previa(prep.por_pagina, inicio, 4, fim)}
    assert ler(pdf) == esperado


def test_desenho_e_largura():
    d = barras.desenho("0001")
    assert d[:6] == [2, 1, 1, 2, 3, 2] and d[-7:] == [2, 3, 3, 1, 1, 1, 2]          # começa em C e acaba no STOP
    assert barras.n_modulos("0001") == 57 + 2 * barras.SILENCIO
    assert barras.modulos_do_pedido(("A-", "ABCDE-"), 4, "-Z") == barras.n_modulos("ABCDE-0000-Z")


@pytest.mark.parametrize("tamanho", [t.id for t in galeria.TAMANHOS])
def test_le_se_em_todos_os_tamanhos_da_galeria(tamanho, algarismos):
    prep = preparar(galeria.criar_template("santos", TEXTOS, "pt", tamanho), algarismos)
    assert lugares.tem_barras(prep.info)
    conferir(prep, 1, 300)
    conferir(prep, 29900, 30000)
    conferir(prep, 1, 300, prefixo="AB-", sufixo="-z")


@pytest.mark.parametrize("formato", etiquetas.FORMATOS_NUMERADAS)
@pytest.mark.parametrize("estilo", etiquetas.ESTILOS_NUMERADAS)
def test_le_se_em_todas_as_etiquetas_em_que_se_oferece(formato, estilo, algarismos):
    e = etiquetas.Numerada(formato, estilo=estilo, titulo="Bengaleiro", texto="Grupo", barras=True)
    if not etiquetas.cabem_barras(e):
        assert formato == "38x20"                    # só na mais pequena, e só com faixa e textos
        with pytest.raises(ErroRifas) as erro:
            etiquetas.desenho_numerada(e)
        assert erro.value.chave == "err_barras_nao_cabe"
        return
    prep = preparar(etiquetas.criar_template_numerada(etiquetas.desenho_numerada(e)), algarismos)
    conferir(prep, 1, 300)


def test_a_zona_nao_tem_texto_nem_numeros():
    """«Não tapa outros elementos»: em todos os desenhos e tamanhos, nenhuma letra do modelo nem os números ficam dentro de uma zona do código."""
    vistos = 0
    for desenho in galeria.DESENHOS:
        for tamanho in galeria.TAMANHOS:
            for textos in (TEXTOS, CHEIOS, galeria.Textos()):
                try:
                    pdf = galeria.criar_template(desenho.id, textos, "pt", tamanho.id)
                except ErroRifas:
                    continue
                doc = pdfium.PdfDocument(pdf)
                pagina = doc[0]
                texto = pagina.get_textpage()
                letras = [texto.get_charbox(i) for i in range(texto.count_chars()) if texto.get_text_range(i, 1).strip()]          # (x0, y0, x1, y1)
                zonas = [r for q, r in lugares.ler_zonas(doc.get_metadata_dict()["Keywords"], (0, 0, *pagina.get_size())) if q == "barras"]
                vistos += len(zonas)
                for zona in zonas:
                    assert not [c for c in letras if lugares.tocam(c, zona)], (desenho.id, tamanho.id, textos.titulo)
                texto.close()
                pagina.close()
                doc.close()
    assert vistos > 100


def test_nao_se_oferece_onde_nao_cabe(algarismos):
    cheio = preparar(galeria.criar_template("bosque", CHEIOS, "pt", "medio"), algarismos)
    assert not lugares.tem_barras(cheio.info)
    with pytest.raises(ErroRifas) as erro:
        motor.pdf_da_previa(cheio, 1, 4, 100, barras=True)
    assert erro.value.chave == "err_barras_nao_cabe"
    pequeno = preparar(galeria.criar_template("bosque", TEXTOS, "pt", "pequeno"), algarismos)
    with pytest.raises(ErroRifas) as erro:                  # um prefixo e um sufixo compridos já não cabem: nunca se encolhe até não se ler
        motor.pdf_da_previa(pequeno, 1, 12, 100, prefixo="ABCDE-", sufixo="-ABCDE", barras=True)
    assert erro.value.chave == "err_barras_nao_cabe"


def test_logotipo_e_qr_nao_tapam_o_codigo(algarismos):
    prep = preparar(galeria.criar_template("bosque", galeria.Textos(), "pt", "grande"), algarismos)
    modulos = barras.n_modulos("0001")
    codigo = lugares.lugar_barras(prep.info, prep.caixa_da_rifa, modulos)
    o_qr = qr.Qr("https://exemplo.test", b"k" * 32, posicao=lugares.AUTO)
    _, lugar_qr = lugares.lugares(prep.info, prep.caixa_da_rifa, qr=o_qr, reservado=codigo)
    assert not lugares.tocam(codigo, lugar_qr)
    canto = dataclasses.replace(o_qr, posicao="id", tamanho=40)              # escolhido pela pessoa: o código é que muda de sítio
    outro = lugares.lugar_barras(prep.info, prep.caixa_da_rifa, modulos, qr=canto)
    _, lugar_qr = lugares.lugares(prep.info, prep.caixa_da_rifa, qr=canto)
    assert outro is None or not lugares.tocam(outro, lugar_qr)
    pdf = motor.pdf_da_previa(prep, 1, 4, 100, qr=canto, barras=True) if outro else None
    assert pdf is None or ler(pdf) == set(motor.numeros_da_previa(prep.por_pagina, 1, 4, 100))


def test_gerar_com_series_verifica_e_le(tmp_path, algarismos):
    prep = preparar(galeria.criar_template("natal", TEXTOS, "pt", "medio"), algarismos)
    res = motor.gerar(motor.Trabalho(tmp_path, "r", 1, 16, prefixos=("A-", "B-"), passo=1, barras=True), prep)
    assert res and all(r.ok for r in res)
    lidos = set()
    for r in res:
        lidos |= ler(r.caminho.read_bytes())
    assert lidos == {f"{p}{n:04d}" for p in ("A-", "B-") for n in range(1, 9)}                # a 1.ª página de cada série


def test_modelo_sem_sitio_reservado_recusa(algarismos):
    d = etiquetas.desenho_numerada(etiquetas.Numerada("65x35"))
    prep = preparar(etiquetas.criar_template_numerada(d), algarismos)
    assert not lugares.tem_barras(prep.info)
    with pytest.raises(ErroRifas) as erro:
        motor.pdf_da_previa(prep, 1, 4, 10, barras=True)
    assert erro.value.chave == "err_barras_nao_cabe"


def test_amostra_da_etiqueta_le_se():
    d = etiquetas.desenho_numerada(etiquetas.Numerada("38x20", titulo="Bengaleiro", barras=True))
    assert ler(etiquetas.criar_template_numerada(d, amostra=True), 600) == {"0001"}
