"""Assinatura opcional no bilhete (crescimento sem custo, docs/CRESCIMENTO.md): uma linha pequena e cinzenta com o
endereco do site no rodape de cada rifa, desligada por omissao e so desenhada em modo folha (tal como o logotipo e o QR)."""
import io
import re

from pypdf import PdfReader

import core


def _pagina(caminho):
    return PdfReader(str(caminho)).pages[0]


def _gerar(tmp_path, prep, **kw):
    r = core.gerar(core.Trabalho(tmp_path, "R", 1, 5, **kw), prep)
    assert r[0].ok
    return r[0].caminho


def _linhas_assinatura(pagina) -> list:
    conteudo = pagina.get_contents().get_data().decode("latin-1")
    return re.findall(r"BT /FH \S+ Tf 0\.55 0\.55 0\.55 rg [^(]*\(([^)]*)\) Tj ET", conteudo)


def test_sem_assinatura_nada_muda(fx, tmp_path):
    prep = core.preparar(fx("template_exemplo_1_rifa.pdf"), fx("digitos_exemplo.pdf")).com_folha("A4", 5)
    a = _gerar(tmp_path / "a", prep)
    b = _gerar(tmp_path / "b", prep, assinatura="")
    assert _pagina(a).get_contents().get_data() == _pagina(b).get_contents().get_data()


def test_a_assinatura_aparece_em_cada_rifa_da_folha(fx, tmp_path):
    prep = core.preparar(fx("template_exemplo_1_rifa.pdf"), fx("digitos_exemplo.pdf")).com_folha("A4", 5)
    pagina = _pagina(_gerar(tmp_path, prep, assinatura="exemplo.com"))
    linhas = _linhas_assinatura(pagina)
    assert len(linhas) == 5 and all(l == "exemplo.com" for l in linhas)


def test_sem_folha_a_assinatura_e_ignorada(fx, tmp_path):
    prep5 = core.preparar(fx("template_exemplo.pdf"), fx("digitos_exemplo.pdf"))
    pagina = _pagina(_gerar(tmp_path, prep5, assinatura="exemplo.com"))
    assert _linhas_assinatura(pagina) == []


def test_fica_dentro_da_rifa_num_canto_fixo(fx, tmp_path):
    prep = core.preparar(fx("template_exemplo_1_rifa.pdf"), fx("digitos_exemplo.pdf")).com_folha("A4", 5)
    pagina = _pagina(_gerar(tmp_path, prep, assinatura="exemplo.com"))
    conteudo = pagina.get_contents().get_data().decode("latin-1")
    m = re.search(r"BT /FH \S+ Tf 0\.55 0\.55 0\.55 rg 1 0 0 1 (\S+) (\S+) Tm", conteudo)
    assert m is not None
    x, y = float(m[1]), float(m[2])
    cel = prep.disp.celula
    assert 0 <= x < cel.width and 0 <= y < cel.height and x > cel.width / 2               # metade direita da rifa


def test_previa_com_assinatura(fx):
    prep = core.preparar(fx("template_exemplo_1_rifa.pdf"), fx("digitos_exemplo.pdf")).com_folha("A4", 5)
    pdf = core.pdf_da_previa(prep, 1, 4, assinatura="exemplo.com")
    pagina = PdfReader(io.BytesIO(pdf)).pages[0]
    assert len(_linhas_assinatura(pagina)) == 5


def test_parentesis_e_barra_invertida_sao_escapados(fx, tmp_path):
    prep = core.preparar(fx("template_exemplo_1_rifa.pdf"), fx("digitos_exemplo.pdf")).com_folha("A4", 5)
    pagina = _pagina(_gerar(tmp_path, prep, assinatura="a(b)c\\d"))
    conteudo = pagina.get_contents().get_data().decode("latin-1")
    assert r"a\(b\)c\\d" in conteudo
