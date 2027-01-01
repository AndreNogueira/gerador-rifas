"""Folhas de organização de uma festa (issue #515): presenças, tarefas e «quem leva o quê», num PDF A4 ao alto, pronto a colar na parede.

Cada folha é uma tabela de quatro colunas: as três primeiras podem levar texto (o que a pessoa preencheu no ecrã ou as linhas de exemplo) e a quarta
fica para escrever à mão (assinatura, ou um quadrado para assinalar). O resto da última folha enche-se de linhas em branco. Com `em_branco` sai só a
folha vazia, sem as linhas (o nome da festa e a data, se escritos, ficam). **O texto nunca se corta:** as células e os cabeçalhos passam a várias linhas (uma palavra maior do que a
coluna parte-se entre letras) e a linha da tabela cresce.

**Nada se guarda:** o que a pessoa escreve só entra no PDF; os erros dizem só os números das linhas."""
from __future__ import annotations

import io
import unicodedata
from dataclasses import dataclass

from . import i18n, letras
from .motor import ErroRifas

MM = 72 / 25.4
A4 = (210 * MM, 297 * MM)
TIPOS = ("presencas", "tarefas", "leva")
# (chave do cabeçalho, largura em mm) das quatro colunas (180 mm ao todo); a última é para escrever à mão
COLUNAS = {
    "presencas": (("web_org_col_funcao", 46), ("web_org_col_nome", 60), ("web_org_col_hora", 26), ("web_crachas_assinatura", 48)),
    "tarefas": (("web_org_col_tarefa", 70), ("web_org_col_quem", 46), ("web_org_col_quando", 40), ("web_org_col_feito", 24)),
    "leva": (("web_org_col_coisa", 66), ("web_org_col_quem", 52), ("web_org_col_quantidade", 34), ("web_org_col_confirmado", 28)),
}
COM_QUADRADO = ("tarefas", "leva")
# as linhas de exemplo de cada folha: o que começa por «web_» traduz-se, o resto fica como está (o mesmo que `web/frontend/src/organizacao.json`)
EXEMPLOS = {
    "presencas": (("web_org_ex_bar", "", "18:00"), ("web_org_ex_cozinha", "", "17:00"), ("web_org_ex_banca", "", "18:00"),
                  ("web_org_ex_entrada", "", "18:00"), ("web_org_ex_som", "", "17:30")),
    "tarefas": (("web_org_ex_licenca", "", "web_org_ex_q_mes"), ("web_org_ex_reservar_som", "", "web_org_ex_q_semanas"),
                ("web_org_ex_bebidas", "", "web_org_ex_q_vespera"), ("web_org_ex_mesas", "", "web_org_ex_q_dia"),
                ("web_org_ex_limpar", "", "web_org_ex_q_fim")),
    "leva": (("web_org_ex_bolo", "", "2"), ("web_org_ex_sumos", "", "6 L"), ("web_org_ex_pratos", "", "50"),
             ("web_org_ex_salgados", "", "30"), ("web_org_ex_toalhas", "", "8")),
}
MAX_LINHAS, MAX_CELULA, MAX_EVENTO, MAX_DATA = 100, 60, 60, 60
LINHAS_NO_ERRO = 8
_AZUL, _PRETO, _LINHA, _FUNDO = (0.10, 0.32, 0.55), (0.08, 0.08, 0.08), (0.55, 0.55, 0.55), (0.90, 0.92, 0.95)
_MARGEM, _LINHA_MIN, _CORPO, _CABECALHO = 15 * MM, 9 * MM, 11.0, 10.0


@dataclass(frozen=True)
class Folha:
    tipo: str = "presencas"
    evento: str = ""
    data: str = ""
    linhas: tuple[tuple[str, str, str], ...] = ()
    em_branco: bool = False                  # imprimir em branco: ignora as linhas


def de_dict(d: dict) -> Folha:
    """A `Folha` do JSON do site (ou das caixas da app Windows); tipos errados dão `ErroRifas`."""
    if not isinstance(d, dict):
        raise ErroRifas("err_org_texto")
    tipo, evento, data, linhas = d.get("tipo", "presencas"), d.get("evento") or "", d.get("data") or "", d.get("linhas") or []
    if not (isinstance(tipo, str) and isinstance(evento, str) and isinstance(data, str) and isinstance(linhas, (list, tuple))
            and all(isinstance(li, (list, tuple)) and len(li) == 3 and all(isinstance(c, str) for c in li) for li in linhas)):
        raise ErroRifas("err_org_texto")
    return Folha(tipo, evento, data, tuple(tuple(li) for li in linhas), bool(d.get("em_branco")))


def exemplos(tipo: str, lingua: str) -> list[list[str]]:
    """As linhas com que cada folha começa, na língua pedida."""
    return [[i18n.traduzir(c, lingua) if c.startswith("web_") else c for c in linha] for linha in EXEMPLOS[tipo]]


def _limpo(texto: str) -> str:
    return " ".join(unicodedata.normalize("NFC", texto.replace("\ufeff", "")).split())


def _celula(texto: str, lingua: str) -> str:
    """O texto de uma célula. Um exemplo ainda por mexer numa língua sem letra no PDF (hindi) sai em inglês, para a folha se poder imprimir."""
    texto = _limpo(texto)
    if texto and letras.em_falta(texto):
        for linhas in EXEMPLOS.values():
            for chave in (c for linha in linhas for c in linha if c.startswith("web_")):
                if texto == i18n.traduzir(chave, lingua):
                    return i18n.traduzir(chave, "en")
    return texto


def validar(x: Folha, lingua: str) -> list[list[str]]:
    """As linhas a imprimir (nenhuma se for em branco), ou `ErroRifas`: `err_org_texto` (tipo, limites, nome da festa ou data) ou `err_org_letra`
    (com os números das linhas que têm letras que o PDF não sabe desenhar)."""
    letras.registar()
    if x.tipo not in TIPOS:
        raise ErroRifas("err_org_texto")
    for texto, maximo in ((x.evento, MAX_EVENTO), (x.data, MAX_DATA)):
        if len(texto) > maximo or letras.em_falta(_limpo(texto)):
            raise ErroRifas("err_org_texto")
    if x.em_branco:
        return []
    if len(x.linhas) > MAX_LINHAS or any(len(c) > MAX_CELULA for linha in x.linhas for c in linha):
        raise ErroRifas("err_org_texto")
    linhas = [[_celula(c, lingua) for c in linha] for linha in x.linhas]
    sem_letra = [n for n, linha in enumerate(linhas, 1) if any(letras.em_falta(c) for c in linha)]
    if sem_letra:
        nums = ", ".join(map(str, sem_letra[:LINHAS_NO_ERRO])) + ("…" if len(sem_letra) > LINHAS_NO_ERRO else "")
        raise ErroRifas("err_org_letra", linhas=nums)
    return linhas


# ------------------------------------------------------------------ texto que quebra
def partir(texto: str, negrito: bool, tamanho: float, largura: float) -> list[str]:
    """As linhas em que o texto cabe na largura: entre palavras, e uma palavra maior do que a coluna (ou chinês, sem espaços) entre letras."""
    linhas, atual = [], ""
    for palavra in texto.split():
        junta = f"{atual} {palavra}" if atual else palavra
        if letras.largura(junta, negrito, tamanho) <= largura:
            atual = junta
            continue
        if atual:
            linhas.append(atual)
        atual = ""
        for c in palavra:
            if atual and letras.largura(atual + c, negrito, tamanho) > largura:
                linhas.append(atual)
                atual = ""
            atual += c
    return [*linhas, atual] if atual else linhas


def _tamanho_que_cabe(texto: str, negrito: bool, maximo: float, largura: float) -> float:
    """O maior tamanho (até `maximo`) em que a palavra mais comprida do texto cabe inteira: para os cabeçalhos não se partirem a meio."""
    mais_larga = max((letras.largura(p, negrito, 1.0) for p in texto.split()), default=0)
    return min(maximo, largura / mais_larga) if mais_larga else maximo


def _linhas_de_texto(cv, linhas: list[str], negrito: bool, tamanho: float, x: float, topo: float) -> None:
    for i, linha in enumerate(linhas):
        cv.setFont(letras.fonte(linha, negrito), tamanho)
        cv.drawString(x, topo - tamanho * (0.95 + i * 1.2), linha)


def _topo(cv, x: Folha, lingua: str) -> float:
    """O título da folha, o nome da festa e a data (ou o espaço para os escrever). Devolve o y onde a tabela começa."""
    largura, y = A4[0] - 2 * _MARGEM, A4[1] - _MARGEM
    titulo = letras.rotulo(f"web_org_{x.tipo}", lingua)
    tam = _tamanho_que_cabe(titulo, True, 22, largura)
    linhas = partir(titulo, True, tam, largura)
    cv.setFillColorRGB(*_AZUL)
    _linhas_de_texto(cv, linhas, True, tam, _MARGEM, y)
    y -= len(linhas) * tam * 1.2 + 4 * MM
    cv.setFillColorRGB(*_PRETO)
    for chave, valor in (("web_org_doc_festa", x.evento), ("web_calendario_data", x.data)):
        rotulo = letras.rotulo(chave, lingua) + ":"
        x0 = _MARGEM + letras.largura(rotulo, True, 12) + 3 * MM
        cv.setFont(letras.fonte(rotulo, True), 12)
        cv.drawString(_MARGEM, y - 12, rotulo)
        valores = partir(_limpo(valor), False, 12, A4[0] - _MARGEM - x0)
        _linhas_de_texto(cv, valores, False, 12, x0, y - 12 + 12 * 0.95)
        if not valores:
            cv.setStrokeColorRGB(*_LINHA)
            cv.setLineWidth(0.6)
            cv.line(x0, y - 13, _MARGEM + largura * 0.75, y - 13)
        y -= max(1, len(valores)) * 12 * 1.2 + 3 * MM
    return y - 2 * MM


def _cabecalho(cv, x: Folha, lingua: str, y: float) -> float:
    """A linha dos nomes das colunas, com fundo. Devolve o y por baixo dela."""
    celulas = []
    for chave, mm in COLUNAS[x.tipo]:
        texto, larg = letras.rotulo(chave, lingua), mm * MM - 3 * MM
        tam = _tamanho_que_cabe(texto, True, _CABECALHO, larg)
        celulas.append((partir(texto, True, tam, larg), tam, mm * MM))
    alt = max(_LINHA_MIN, max(len(li) * tam * 1.2 for li, tam, _ in celulas) + 3 * MM)
    cv.setFillColorRGB(*_FUNDO)
    cv.rect(_MARGEM, y - alt, A4[0] - 2 * _MARGEM, alt, stroke=0, fill=1)
    cv.setFillColorRGB(*_PRETO)
    px = _MARGEM
    for linhas, tam, larg in celulas:
        _linhas_de_texto(cv, linhas, True, tam, px + 1.5 * MM, y - (alt - len(linhas) * tam * 1.2) / 2)
        px += larg
    _grade(cv, x, y, alt)
    return y - alt


def _grade(cv, x: Folha, y: float, alt: float) -> None:
    cv.setStrokeColorRGB(*_LINHA)
    cv.setLineWidth(0.6)
    px = _MARGEM
    for _, mm in COLUNAS[x.tipo]:
        cv.rect(px, y - alt, mm * MM, alt, stroke=1, fill=0)
        px += mm * MM


def _linha(cv, x: Folha, y: float, alt: float, celulas: list[list[str]]) -> None:
    px = _MARGEM
    cv.setFillColorRGB(*_PRETO)
    for (_, mm), linhas in zip(COLUNAS[x.tipo], [*celulas, []]):
        _linhas_de_texto(cv, linhas, False, _CORPO, px + 1.5 * MM, y - 1.5 * MM)
        px += mm * MM
    _grade(cv, x, y, alt)
    if x.tipo in COM_QUADRADO:
        lado = 4 * MM
        cv.rect(A4[0] - _MARGEM - COLUNAS[x.tipo][3][1] * MM / 2 - lado / 2, y - alt / 2 - lado / 2, lado, lado, stroke=1, fill=0)


def _paginas(x: Folha, linhas: list[list[str]], lingua: str) -> list[list[tuple[float, list[list[str]]]]]:
    """[[(altura, células já partidas)]] por página, com as linhas em branco a encher a última. Mede-se antes de desenhar."""
    from reportlab.pdfgen import canvas
    ensaio = canvas.Canvas(io.BytesIO(), pagesize=A4)
    disponivel = _cabecalho(ensaio, x, lingua, _topo(ensaio, x, lingua)) - _MARGEM
    paginas, atual, resto = [], [], disponivel
    for linha in linhas:
        celulas = [partir(c, False, _CORPO, mm * MM - 3 * MM) for c, (_, mm) in zip(linha, COLUNAS[x.tipo])]
        alt = max(_LINHA_MIN, max(len(c) for c in celulas) * _CORPO * 1.2 + 3 * MM)
        if alt > resto and atual:
            paginas.append(atual)
            atual, resto = [], disponivel
        atual.append((alt, celulas))
        resto -= alt
    while resto >= _LINHA_MIN:
        atual.append((_LINHA_MIN, [[], [], []]))
        resto -= _LINHA_MIN
    return [*paginas, atual]


def criar_pdf(x: Folha, lingua: str, so_primeira: bool = False) -> bytes:
    """O PDF da folha (`so_primeira`: só a 1.ª página, para a pré-visualização; o texto valida-se sempre todo). Levanta `ErroRifas` (ver `validar`)."""
    linhas = validar(x, lingua)
    from reportlab.pdfgen import canvas
    paginas = _paginas(x, linhas, lingua)
    total = len(paginas)
    saida = io.BytesIO()
    cv = canvas.Canvas(saida, pagesize=A4, pageCompression=1, invariant=1)
    cv.setTitle(i18n.traduzir(f"web_org_{x.tipo}", lingua))          # nunca o que a pessoa escreveu nos metadados
    for n, pagina in enumerate(paginas[:1] if so_primeira else paginas, 1):
        y = _cabecalho(cv, x, lingua, _topo(cv, x, lingua))
        for alt, celulas in pagina:
            _linha(cv, x, y, alt, celulas)
            y -= alt
        if total > 1:
            cv.setFillColorRGB(*_PRETO)
            cv.setFont("Vera", 9)
            cv.drawRightString(A4[0] - _MARGEM, _MARGEM / 2, f"{n}/{total}")
        cv.showPage()
    cv.save()
    return saida.getvalue()
