"""M3: marcas de corte nas margens da folha (templates de uma rifa) e o talao (numero duplicado) que o motor ja escrevia."""
import re
from dataclasses import replace

import pytest
from pypdf import PdfReader

import core
from core import escolha_folha, i18n
from conftest import erro_de, numeros_pdf

MM = core.MM


@pytest.fixture(scope="module")
def prep1(fx):
    return core.preparar(fx("template_exemplo_1_rifa.pdf"), fx("digitos_exemplo.pdf"))


def _folha(prep, marcas: bool, margem=5, espacos=False):
    p = replace(prep, disp=core.disposicao_da_folha(prep.info, "A4", margem, espacos=espacos))
    return replace(p, disp=replace(p.disp, marcas=marcas))


def _gerar(tmp_path, prep, n=5):
    r = core.gerar(core.Trabalho(tmp_path, "R", 1, n), prep)
    assert r[0].ok
    return r[0].caminho


def _tracos(caminho) -> list:
    conteudo = PdfReader(str(caminho)).pages[0].get_contents().get_data().decode("latin-1")
    return [tuple(float(v) for v in m) for m in re.findall(r"(\S+) (\S+) m (\S+) (\S+) l S", conteudo)]


def test_com_marcas_ha_tracos_so_nas_margens_a_prolongar_os_cortes(tmp_path, prep1):
    p = _folha(prep1, True)
    d = p.disp
    tracos = _tracos(_gerar(tmp_path, p))
    assert len(tracos) == 2 * 2 + 2 * 6                                   # 1 coluna x 5 linhas: 2 cortes verticais (em cima e em baixo) e 6 horizontais (esq. e dir.)
    cw, ch = d.celula.width, d.celula.height
    x0, y0 = d.posicoes[0][0], d.posicoes[0][1]
    x1, y1 = x0 + cw, d.posicoes[-1][1] + ch
    topo, fundo = d.altura - y0, d.altura - y1                            # em coordenadas do PDF (y para cima)
    for ax, ay, bx, by in tracos:
        comprimento = abs(bx - ax) + abs(by - ay)
        assert 1 <= comprimento <= 3.5 * MM + 0.01
        if ax == bx:                                                      # traco vertical: acima ou abaixo da grelha, a prolongar x0 ou x1
            assert min(ay, by) >= topo + 0.99 * MM or max(ay, by) <= fundo - 0.99 * MM
            assert round(ax, 1) in (round(x0, 1), round(x1, 1))
        else:                                                             # horizontal: a esquerda ou a direita
            assert max(ax, bx) <= x0 - 0.99 * MM or min(ax, bx) >= x1 + 0.99 * MM
        assert 0 <= min(ax, bx) and max(ax, bx) <= d.largura and 0 <= min(ay, by) and max(ay, by) <= d.altura     # dentro da folha


def test_com_espacos_ha_tambem_tracos_entre_as_rifas(tmp_path, prep1):
    # prep1 (template_exemplo_1_rifa.pdf) em A4 margem 5 da 5 rifas, 1 coluna: ha 4 cortes horizontais interiores (entre cada par)
    p = _folha(prep1, True, espacos=True)
    d = p.disp
    assert d.n == 5                                                           # continuam a ser 5 (espacos nao reduz)
    tracos = _tracos(_gerar(tmp_path, p))
    ys = sorted({round(y, 2) for _, y, _ in d.posicoes})
    assert len(ys) == 5 and all(b - a > 0.01 for a, b in zip(ys, ys[1:]))     # ha espaco real entre cada linha
    # sem espacos (teste acima) nao ha tracos nenhuns entre as rifas: com espacos ha mais tracos no total
    assert len(tracos) > len(_tracos(_gerar(tmp_path / "sem", _folha(prep1, True, espacos=False))))
    # cada rifa (menos a 1.a e a ultima) tem agora tracos por cima E por baixo (antes so a 1.a e a ultima tinham)
    ch = d.celula.height
    meio = d.posicoes[2]                                                      # a rifa do meio (3.a de 5): so tinha vizinhas, nunca a margem
    topo_meio, fundo_meio = d.altura - meio[1], d.altura - (meio[1] + ch)
    perto = lambda v, alvo: abs(v - alvo) <= 5 * MM    # noqa: E731 (a marca fica a 1-4,5 mm da rifa, nao exatamente na borda)
    assert any(perto(ay, topo_meio) or perto(by, topo_meio) for _, ay, _, by in tracos)
    assert any(perto(ay, fundo_meio) or perto(by, fundo_meio) for _, ay, _, by in tracos)
    cw = d.celula.width
    caixas = [(x, y, x + cw, y + ch) for x, y, _ in d.posicoes]                # (x, y para baixo); tracos estao em y para cima
    for ax, ay, bx, by in tracos:
        assert abs(bx - ax) + abs(by - ay) <= 3.5 * MM + 0.01
        for cx0, cy0, cx1, cy1 in caixas:
            topo, fundo = d.altura - cy0, d.altura - cy1                      # a caixa em y para cima
            fora_de_x = max(ax, bx) <= cx0 - 0.99 * MM or min(ax, bx) >= cx1 + 0.99 * MM
            fora_de_y = min(ay, by) >= topo + 0.99 * MM or max(ay, by) <= fundo - 0.99 * MM
            assert fora_de_x or fora_de_y, f"traco {(ax, ay, bx, by)} toca a rifa {(cx0, cy0, cx1, cy1)}"


def test_sem_marcas_o_pdf_e_igual_ao_de_sempre(tmp_path, prep1):
    a = _gerar(tmp_path / "a", _folha(prep1, False))
    b = _gerar(tmp_path / "b", prep1.com_folha("A4", 5))
    assert _tracos(a) == [] and PdfReader(str(a)).pages[0].get_contents().get_data() == PdfReader(str(b)).pages[0].get_contents().get_data()


def test_marcas_pedem_pelo_menos_3_mm_de_margem(prep1):
    f = lambda m, marcas=True: escolha_folha.escolher_folha(prep1.info, "A4", m, "", marcas)    # noqa: E731
    assert erro_de(f, "2") == ("ErroRifas", "err_marcas", {"min": 3})
    assert f("3").disp.marcas is True and f("0", marcas=False).disp.marcas is False            # sem marcas qualquer margem serve


def test_o_talao_e_o_canhoto_ja_levam_o_mesmo_numero_duas_vezes(tmp_path, prep1):
    assert prep1.info.n_numeros == {1: 2}                                 # o template tem o numero no canhoto e na parte principal
    pagina = numeros_pdf(_gerar(tmp_path, _folha(prep1, True)), 4)[0]
    assert pagina == sorted(f"{n:04d}" for n in range(1, 6) for _ in range(2))


def test_o_template_de_varias_rifas_nao_tem_folha_nem_marcas(fx):
    prep5 = core.preparar(fx("template_exemplo.pdf"), fx("digitos_exemplo.pdf"))
    assert prep5.disp is None and not escolha_folha.tem_folha(prep5.info)


def test_o_modelo_com_sangria_sai_cortado_pela_linha_de_corte_e_sem_a_sangria(tmp_path):
    """O que o tutorial diz da sangria (#480): a rifa é o que está dentro da TrimBox; o que está fora não chega à folha, nem com marcas de corte."""
    import pypdfium2 as pdfium
    from reportlab.pdfgen import canvas

    from core import galeria
    modelo, digitos, sangria = tmp_path / "m.pdf", tmp_path / "d.pdf", 3 * MM
    c = canvas.Canvas(str(modelo), pagesize=(200 + 2 * sangria, 100 + 2 * sangria))
    c.setFillColorRGB(1, 0, 0)                                            # a sangria a vermelho, a rifa a verde
    c.rect(0, 0, 200 + 2 * sangria, 100 + 2 * sangria, stroke=0, fill=1)
    c.setFillColorRGB(0.6, 0.9, 0.6)
    c.rect(sangria, sangria, 200, 100, stroke=0, fill=1)
    c.setFillColorRGB(0, 0, 0)
    c.setFont("Helvetica-Bold", 24)
    c.drawString(80, 50, "0001")
    c.setTrimBox((sangria, sangria, sangria + 200, sangria + 100))
    c.showPage()
    c.save()
    digitos.write_bytes(galeria.criar_algarismos())
    prep = _folha(core.preparar(modelo, digitos), True, espacos=True)
    assert (round(prep.disp.celula.width), round(prep.disp.celula.height)) == (200, 100)
    doc = pdfium.PdfDocument(core.pdf_da_previa(prep, 1, 4))
    r, g, _b = doc[0].render(scale=2).to_pil().convert("RGB").split()
    doc.close()
    vermelhos = sum(a > 200 and b < 60 for a, b in zip(r.tobytes(), g.tobytes(), strict=True))          # vermelho cheio: a borda suavizada nao conta
    assert vermelhos == 0


# a palavra da sangria em cada língua, a mesma no tutorial e no guia das gráficas
SANGRIA = {"pt": "não acrescenta sangria", "pt-br": "não acrescenta sangria", "en": "does not add bleed", "es": "no añade sangrado", "fr": "n'ajoute pas de fond perdu",
           "de": "fügt keinen Beschnitt hinzu", "it": "non aggiunge l'abbondanza", "nl": "voegt geen afloop toe", "pl": "nie dodaje spadów", "sv": "lägger inte till utfall",
           "cs": "nepřidává spadávku", "ro": "nu adaugă margini de tăiere (bleed)", "el": "δεν προσθέτει ξακρίσματα (bleed)", "ru": "не добавляет вылеты под обрез",
           "tr": "taşma payı eklemez", "zh": "不会添加出血", "ja": "塗り足しを追加", "ko": "도련(블리드)을 추가하지 않", "hi": "ब्लीड नहीं जोड़ता", "ca": "no afegeix sagnat",
           "uk": "не додає вильотів під обріз", "id": "tidak menambahkan bleed", "vi": "không thêm phần tràn lề"}


@pytest.mark.parametrize("lg", list(i18n.LINGUAS))
def test_o_tutorial_e_o_guia_das_graficas_dizem_o_mesmo_da_sangria(lg):
    graficas = pytest.importorskip("web.guias.graficas", reason="a webapp precisa do grupo `web` (uv sync)")
    assert SANGRIA[lg] in graficas.DADOS[lg]["dicas"][2]
    assert SANGRIA[lg] in i18n.TEXTOS[lg]["tut_f_marcas_b"]
