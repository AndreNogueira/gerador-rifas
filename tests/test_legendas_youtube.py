"""O script dos vídeos do YouTube (scripts/legendas_youtube.py) e os guiões e legendas de docs/youtube/."""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

from core import i18n

RAIZ = Path(__file__).resolve().parent.parent
SCRIPT = RAIZ / "scripts" / "legendas_youtube.py"
pytestmark = pytest.mark.skipif(not SCRIPT.exists(), reason="a imagem de testes não leva os scripts nem os docs")

if SCRIPT.exists():
    spec = importlib.util.spec_from_file_location("legendas_youtube", SCRIPT)
    L = importlib.util.module_from_spec(spec)
    sys.modules["legendas_youtube"] = L       # as dataclasses procuram o módulo pelo nome
    spec.loader.exec_module(L)
    VIDEOS = L.videos()
else:
    VIDEOS = []

GUIAO = """# Primeiro
> Página inicial
Vamos fazer uma rifa inteira, do princípio ao fim.
Carregamos em {t:gerar} e esperamos um pouco.
~ 2
# Segundo
> Outro ecrã
Agora imprimimos uma folha de teste em tamanho real.
Cortamos um bilhete e pegamos nele com a mão.
# Terceiro
No fim fazemos o sorteio à frente de todas as pessoas.
E guardamos os talões durante mais algum tempo.
~ 5
"""


@pytest.fixture
def guiao():
    return L.ler_guiao(GUIAO, "pt")


@pytest.fixture
def video(tmp_path, guiao):
    fonte = tmp_path / "01-teste" / "fonte"
    fonte.mkdir(parents=True)
    for lg in ("pt", "en"):
        (fonte / f"{lg}.txt").write_text(GUIAO, encoding="utf-8")
        (fonte / f"youtube.{lg}.txt").write_text("Título\nTexto\n{capitulos}\n", encoding="utf-8")
    for lg in i18n.LINGUAS:
        if lg not in ("pt", "en", "pt-br"):
            (fonte / f"{lg}.txt").write_text("".join(f"{i:03d}| " + ("a {t:gerar}" if i == 2 else "abc") + "\n" for i in range(1, 7)), encoding="utf-8")
    return L.abrir(fonte.parent)


def test_le_o_guiao(guiao):
    assert len(guiao.legendas) == 6
    assert guiao.capitulos == [("Primeiro", 0), ("Segundo", 2), ("Terceiro", 4)]


def test_os_botoes_saem_como_na_interface():
    assert L.preencher("{t:gerar}", "pt") == "«Gerar PDFs»"
    assert L.preencher("{t:gerar}", "de") == f"„{i18n.TEXTOS['de']['gerar']}“"
    assert L.preencher("{c:web_folha_controlo}", "pt") == "«Folha de controlo»"
    assert L.preencher("{n:app_nome}", "pt") == "Gerador de Rifas"
    assert L.preencher("{t:web_calc_criar|n=300}", "pt") == "«Criar 300 bilhetes numerados»"
    with pytest.raises(L.Erro):
        L.preencher("{t:nao_existe}", "pt")


@pytest.mark.parametrize("lingua,texto", [
    ("pt", "Uma frase com mais de quarenta e dois carateres, que tem de ir em duas linhas."),
    ("ja", "このボタンを押すと、すべての番号が自動で書き込まれます"), ("zh", "点击这个按钮之后，所有号码都会自动写入票面")])
def test_parte_as_linhas_sem_perder_texto(lingua, texto):
    ls = L.linhas(texto, lingua)
    assert len(ls) == 2 and all(L.tamanho(x) <= L.largura(lingua) for x in ls)
    assert "".join(ls).replace(" ", "") == texto.replace(" ", "")
    assert ls[1][0] not in "、。，"


def test_o_hindi_conta_so_os_carateres_que_se_veem():
    assert L.tamanho("हिन्दी") < len("हिन्दी")


def test_a_estimativa_vem_das_palavras_e_das_pausas(guiao):
    tempos = L.estimar(guiao)
    n = sum(L.palavras(L.preencher(t, "pt")) for t in guiao.legendas)
    assert L.duracao(guiao) == pytest.approx(n * 60 / L.PALAVRAS_POR_MINUTO + 7)
    assert all(a[1] <= b[0] + 1e-9 for a, b in zip(tempos, tempos[1:]))
    assert tempos[2][0] - tempos[1][1] == pytest.approx(2)


def test_srt_sem_problemas_e_com_ida_e_volta(guiao):
    srt = L.escrever_srt([L.preencher(t, "pt") for t in guiao.legendas], L.estimar(guiao), "pt")
    assert L.problemas_do_srt(srt, "pt") == []
    assert [x[0] for x in L.ler_srt(srt.replace("\n", "\r\n"))] == [1, 2, 3, 4, 5, 6]


@pytest.mark.parametrize("srt,problema", [
    ("2\n00:00:00,000 --> 00:00:02,000\nOlá", "numerada"),
    ("1\n00:00:00,000 --> 00:00:03,000\nOlá\n\n2\n00:00:02,000 --> 00:00:04,000\nOlá", "antes de acabar"),
    ("1\n00:00:00,000 --> 00:00:04,000\n" + "a" * 43, "linha com 43"),
    ("1\n00:00:00,000 --> 00:00:04,000\na\nb\nc", "3 linhas"),
    ("1\n00:00:00,000 --> 00:00:01,000\n" + "a" * 40, "carateres por segundo"),
    ("1\n00:00:00,000 --> 00:00:09,000\nOlá", "dura"),
    ("1\n00:00:00,000 --> 00:00:02,000\n", "vazia"),
    ("isto não é um srt", "mal formado")])
def test_o_verificador_apanha(srt, problema):
    assert any(problema in p for p in L.problemas_do_srt(srt, "pt"))


def test_acertar_pelos_capitulos(guiao):
    tempos = L.pelos_capitulos(guiao, [0, 20, 40], 60)
    assert tempos[2][0] == pytest.approx(20) and tempos[4][0] == pytest.approx(40)
    assert all(a < b for a, b in tempos) and tempos[-1][1] <= 60
    assert all(a[1] <= b[0] + 1e-6 for a, b in zip(tempos, tempos[1:]))
    with pytest.raises(L.Erro):
        L.pelos_capitulos(guiao, [0, 20], 60)
    with pytest.raises(L.Erro):
        L.pelos_capitulos(guiao, [0, 20, 10], 60)


def test_acertar_pela_voz_com_outros_cortes_e_erros(guiao):
    """A transcrição junta frases, come palavras e ouve outras mal; cada legenda fica perto do sítio onde foi dita."""
    voz = ("1\n00:00:05,000 --> 00:00:12,000\nVamos fazer uma rifa inteira do princípio ao fim. Carregamos em gerar pê dê efes\n\n"
           "2\n00:00:12,000 --> 00:00:14,000\ne esperamos um bocado\n\n"
           "3\n00:00:20,000 --> 00:00:28,000\nagora imprimimos uma folha de teste em tamanho real cortamos o bilhete e pegamos nele com a mão\n\n"
           "4\n00:01:00,000 --> 00:01:08,000\nNo fim fazemos o sorteio à frente das pessoas e guardamos os talões durante mais algum tempo\n")
    tempos = L.pela_voz(guiao, voz)
    assert tempos[0][0] == pytest.approx(5, abs=0.1)
    assert 12 <= tempos[1][1] <= 20.1
    assert tempos[2][0] == pytest.approx(20, abs=0.1) and tempos[4][0] == pytest.approx(60, abs=0.1)
    assert all(a < b for a, b in tempos) and all(a[1] <= b[0] + 1e-6 for a, b in zip(tempos, tempos[1:]))
    with pytest.raises(L.Erro):
        L.pela_voz(guiao, "1\n00:00:00,000 --> 00:00:09,000\noutra conversa que nada tem com isto")


def test_gerar_e_acertar_um_video(video, tmp_path):
    assert L.gerar(video) == 4 + len(i18n.LINGUAS)
    assert "0:00 Primeiro" in (video.pasta / "youtube.pt.txt").read_text(encoding="utf-8")
    assert "«Gerar PDFs»" in (video.pasta / "guiao.pt.md").read_text(encoding="utf-8")
    (tmp_path / "t.txt").write_text("0:00 Primeiro\n0:15 Segundo\n0:30 Terceiro\n", encoding="utf-8")
    L.acertar(video, "en", None, tmp_path / "t.txt", "0:45")
    L.gerar(video)
    assert "0:15 Segundo" in (video.pasta / "youtube.en.txt").read_text(encoding="utf-8")
    assert len(list((video.pasta / "legendas-voz-en").glob("*.srt"))) == len(i18n.LINGUAS)
    assert L.ler_srt((video.pasta / "legendas-voz-en" / "ja.srt").read_text(encoding="utf-8"))[2][1] == pytest.approx(15)


def test_uma_traducao_com_legendas_a_menos_ou_outro_botao_e_recusada(video):
    f = video.fonte / "es.txt"
    f.write_text(f.read_text(encoding="utf-8").replace("{t:gerar}", "{t:previa}"), encoding="utf-8")
    assert any("os botões são" in p for p in L.problemas_da_fonte(video, "es"))
    f.write_text("001| abc\n", encoding="utf-8")
    with pytest.raises(L.Erro):
        video.texto("es")


@pytest.mark.parametrize("pasta", VIDEOS, ids=lambda p: p.name)
def test_os_videos_do_repositorio(pasta):
    """Sem comparar com a interface de hoje: um botão que mude de nome não parte o CI (o `verificar` avisa)."""
    assert L.verificar(L.abrir(pasta), atuais=False) == []
