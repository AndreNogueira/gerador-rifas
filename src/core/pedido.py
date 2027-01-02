"""O pedido do utilizador (campos de texto -> core.Trabalho) e o resumo que se mostra antes de gerar.

Extraido de app.py (App._trabalho e App._resumo) sem alterar o comportamento: a interface le os campos e mostra o
resultado; as regras ficam aqui, sem Tkinter. Os erros sao ErroRifas (chave + parametros), traduzidos so ao mostrar.
"""
from __future__ import annotations

import math
from contextlib import contextmanager
from pathlib import Path

from .i18n import t, traduzir
from . import marca, moeda, series, verso as modulo_verso
from .motor import ErroRifas, InfoTemplate, Trabalho, numeros_da_previa, MAX_DIGITOS


@contextmanager
def _no_campo(onde: str):
    """Os erros que sairem daqui dizem a que campo do formulario pertencem (`ErroRifas.onde`), para a interface o assinalar."""
    try:
        yield
    except ErroRifas as e:
        e.onde = onde
        raise


def inteiro_ou_nada(txt: str, maximo: int = 12) -> int | None:
    """Um numero escrito so com algarismos ASCII, ate `maximo` deles; senao None. Para o que vem de fora sem um campo a assinalar (tamanhos, cursores,
    cabecalhos): `isdigit()` sozinho aceita «²», que o `int()` recusa, e textos de qualquer tamanho (#436)."""
    return int(txt) if txt.isascii() and txt.isdigit() and len(txt) <= maximo else None


def ler_inteiro(txt: str, campo: str) -> int:
    """int(txt.strip()), com o erro `int_invalido` (e o nome traduzido do campo) se nao for um inteiro.
    Aceita o que o int() do Python aceita: «+5», « 12 », «1_000»; recusa «1.0» e «»."""
    try:
        return int(txt.strip())
    except ValueError:
        raise ErroRifas("int_invalido", campo=campo)


def trabalho_de_campos(saida: str, nome: str, inicio: str, fim: str, max_ficheiro: str, digitos: str, modo: str,
                       prefixos: str = "", saltar: str = "", cor_serie: bool = False, cor_numeros: str = "",
                       por_pilha: bool = False, passo: str = "", sufixo: str = "", verso: str = "") -> Trabalho:
    """Os 6 campos de texto + o modo («varios» | «unico») -> Trabalho. A ordem em que os campos se leem (e portanto qual
    o erro que aparece primeiro) e: De, Ate, Maximo por ficheiro (so no modo «varios»), Algarismos e, por fim, os prefixos
    (series), os numeros a saltar, de quanto em quanto se conta e o sufixo (opcionais: vazios nao mudam nada).
    O texto do verso so se confirma com o modelo a frente: `verso.verificar`."""
    saida = saida.strip()
    with _no_campo("inicio"):
        de = ler_inteiro(inicio, t("de"))
    with _no_campo("fim"):
        ate = ler_inteiro(fim, t("ate"))
    with _no_campo("max_ficheiro"):
        por_ficheiro = ler_inteiro(max_ficheiro, t("max_ficheiro")) if modo == "varios" else None
    with _no_campo("digitos"):
        n_digitos = ler_inteiro(digitos, t("algarismos"))
    tr = Trabalho(
        saida=Path(saida) if saida else Path(""),
        nome=nome.strip(),
        inicio=de, fim=ate, por_ficheiro=por_ficheiro, digitos=n_digitos)
    with _no_campo("prefixos"):
        tr.prefixos = series.ler_prefixos(prefixos)
    with _no_campo("saltar"):
        tr.saltar = series.ler_saltar(saltar)
    with _no_campo("passo"):
        tr.passo = series.ler_passo(passo)
    with _no_campo("sufixo"):
        tr.sufixo = series.ler_sufixo(sufixo)
    tr.cor_por_serie = bool(cor_serie)
    tr.cor_numeros = marca.cor_de_hex(cor_numeros)
    tr.por_pilha = bool(por_pilha)
    tr.verso = modulo_verso.limpo(verso)
    return tr


def rifas_por_pagina(disp, info: InfoTemplate | None) -> int:
    """Numeros por pagina de saida para o resumo: a folha escolhida, senao os bilhetes do template, senao 1."""
    return disp.n if disp is not None else (info.n_campos if info else 1)


def resumo_do_pedido(tr: Trabalho, n: int, tem_template: bool, papel: str = "") -> tuple:
    """(texto, aviso) do resumo. `aviso` = True se o texto e um aviso (a interface pinta-o de outra cor).
    Levanta ErroRifas (err_intervalo, err_saltar_tudo, err_digitos, err_max) - a interface mostra o erro como aviso.
    Nao chama core.validar (por isso, p.ex., inicio < 0 nao e recusado aqui).
    Sem contar de 1 em 1, diz tambem que numeros sao (`series.amostra`): o ultimo pode nao ser o que se escreveu em «Ate».
    `papel` (p.ex. "A4"): quando se conhece o formato de papel da folha (modo sem template), o resumo diz logo
    quantas folhas desse papel o lote vai gastar, em vez de so "paginas" (B11.2). Com texto no verso as paginas sao o dobro das folhas:
    diz-se quantas sao umas e outras."""
    if tr.fim < tr.inicio:
        with _no_campo("fim"):
            raise ErroRifas("err_intervalo")
    por_serie = series.quantos(tr.inicio, tr.fim, tr.saltar, tr.passo)
    if por_serie < 1:
        with _no_campo("saltar"):
            raise ErroRifas("err_saltar_tudo")                         # os numeros a saltar comem o intervalo todo
    if not 1 <= tr.digitos <= MAX_DIGITOS:
        with _no_campo("digitos"):
            raise ErroRifas("err_digitos", max=MAX_DIGITOS)            # avisa-se no resumo, e nao so ao gerar
    n_series = max(1, len(tr.prefixos))
    qtd = por_serie * n_series
    folhas = math.ceil(por_serie / n) * n_series
    paginas = folhas if papel else folhas * tr.faces                   # com `papel` o resumo ja conta folhas, que se imprimem dos dois lados
    quais = f" · {series.amostra(tr)}" if tr.passo != 1 else ""
    if tr.verso:
        quais += " · " + (t("web_frente_verso") if papel else t("resumo_verso", folhas=folhas))
    chave_varios = "resumo_varios_papel" if papel else "resumo_varios"
    chave_unico = "resumo_unico_papel" if papel else "resumo_unico"
    if tr.por_ficheiro is None:
        if n_series > 1:                                               # um PDF por serie
            return t(chave_varios, qtd=qtd, ficheiros=n_series, paginas=paginas, papel=papel) + quais, False
        return t(chave_unico, qtd=qtd, paginas=paginas, papel=papel) + quais, False
    if tr.por_ficheiro < 1:
        with _no_campo("max_ficheiro"):
            raise ErroRifas("err_max")
    txt = t(chave_varios, qtd=qtd, ficheiros=math.ceil(por_serie / tr.por_ficheiro) * n_series, paginas=paginas, papel=papel)
    if tem_template and tr.por_ficheiro % n:
        return t("resumo_multiplo", n=n), True
    return txt + quais, False


def ler_preco(txt: str, lingua: str) -> tuple[int, moeda.Moeda] | None:
    """O «Preco de cada bilhete» -> (milesimos, moeda), ja arredondado as casas da moeda; None se esta vazio ou e zero (nao ha conta a fazer).
    Le como a lingua escreve («1.500» sao mil e quinhentos em portugues). Levanta web_calc_valor_invalido se nao se percebe."""
    if not txt.strip():
        return None
    m, valor = moeda.moeda_escrita(txt, lingua), moeda.valor_de_texto(txt, lingua)
    if m is not None and valor is not None:
        casa = 10 ** (3 - m.decimais)
        valor = (valor + casa // 2) // casa * casa
    if m is None or valor is None or valor > moeda.MAX_VALOR:         # arredondado, pode passar do teto («9999999,999»)
        with _no_campo("preco"):
            raise ErroRifas("web_calc_valor_invalido", exemplo=exemplo_de_preco(lingua))
    return (valor, m) if valor else None


def exemplo_de_preco(lingua: str) -> str:
    """Um preco escrito como se escreve na lingua («1,50 €»): diz de uma vez a moeda e o formato."""
    m = moeda.moeda_por_omissao(lingua)
    return moeda.formatar(1500 if m.decimais else 1_000_000, m, lingua)


def texto_da_receita(tr: Trabalho, preco: tuple[int, moeda.Moeda], lingua: str) -> str:
    """Quanto se angaria se todos os bilhetes do lote (series contadas, saltados de fora) forem vendidos. Uma conta, nao uma previsao."""
    valor, m = preco
    n = series.contar(tr)
    total = valor * n
    return traduzir("web_se_vender_todos", lingua, n=moeda.numero(n * 1000, 0, lingua, n * 1000), preco=moeda.formatar(valor, m, lingua),
                    total=moeda.formatar(total, m, lingua, total))


def titulo_da_previa(tr: Trabalho, n: int) -> tuple[str, dict]:
    """(chave, parametros) do titulo da pre-visualizacao do pedido `tr` com `n` rifas por pagina: o primeiro e o ultimo numero que la estao
    desenhados, com o prefixo da 1.a serie e o sufixo. Por pilha a folha salta de monte em monte: dizem-se os primeiros. Igual na app Windows e na webapp."""
    nums = numeros_da_previa(n, tr.inicio, tr.digitos, tr.fim, tr.saltar, tr.por_pilha, tr.por_ficheiro, tr.passo)
    nums = [f"{tr.prefixos[0] if tr.prefixos else ''}{x}{tr.sufixo}" for x in nums]
    if tr.por_pilha:
        return "previa_titulo_pilha", {"numeros": ", ".join(nums[:3]) + ("…" if len(nums) > 3 else "")}
    return "previa_titulo_n", {"de": nums[0], "ate": nums[-1]}


def previa_png(prep, tr: Trabalho, dpi: int = 200) -> bytes:
    """O PNG da pre-visualizacao do pedido `tr` (1.a pagina): com o prefixo e a cor da 1.a serie, o sufixo, os numeros saltados e o logotipo.
    E o que a app Windows mostra no visor; a webapp faz o mesmo em PDF (trabalhos.previa)."""
    from .motor import pagina_previa
    return pagina_previa(prep, tr.inicio, tr.digitos, tr.fim, dpi, tr.prefixos[0] if tr.prefixos else "",
                         series.cor_da_serie(tr, 0) or tr.cor_numeros, tr.saltar, tr.marca, tr.assinatura, tr.prefixos,
                         tr.por_pilha, tr.por_ficheiro, tr.passo, tr.sufixo, tr.verso, tr.barras, tr.textos)
