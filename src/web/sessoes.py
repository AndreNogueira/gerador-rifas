"""As sessoes dos utilizadores (sem contas): um id aleatorio, uma pasta em disco e o estado da analise e da geracao.

Tudo o que o utilizador le sai daqui ja traduzido na lingua do pedido, com os textos e as regras do `core`
(`pedido`, `escolha_folha`, `i18n`). Em memoria: um reinicio (deploy, adormecer no Render) apaga as sessoes e os ficheiros;
o frontend cria uma sessao nova quando recebe 404.
"""
from __future__ import annotations

import asyncio
import json
import threading
import time
from dataclasses import dataclass, field
from pathlib import Path

import core
from core import escolha_folha, i18n, pedido, saida
from core.armazenamento import ArmazenamentoLocal

from . import config
from .modelos import (Calculo, Campos, EntregaInfo, Ficheiro, FolhaInfo, InfoTemplate, ListaInfo, PreviaInfo, Receita, Resumo, Sessao, TrabalhoEstado)
from .trabalhos import PROGRESSO

A_CORRER = ("a_gerar", "a_cancelar")


def primeira_linha(txt: str) -> str:
    return txt.strip().splitlines()[0] if txt.strip() else ""


def texto_de_erro(r: tuple, lg: str) -> str:
    """Um erro do worker (`trabalhos._erro`) como mensagem na lingua `lg`."""
    if r[0] in ("erro", "alg"):
        return i18n.traduzir(r[1], lg, **r[2])
    if r[0] == "cancelado":
        return i18n.traduzir("cancelado", lg)
    if r[0] == "motor":                                         # passou do tempo ou morreu (`rotas._falha_do_motor`): traduz-se aqui, na lingua de quem le
        return i18n.traduzir("erro_inesperado", lg, erro=i18n.traduzir(r[2], lg, **r[3]))
    return i18n.traduzir("erro_inesperado", lg, erro=r[1])      # um texto nosso ou o codigo da falha, nunca a mensagem da excecao


def texto_de_linha(linha: dict, lg: str) -> str:
    """Uma linha do registo (`{chave, params, texto}`) na lingua `lg` (as sem chave ficam como estao)."""
    if linha.get("chave"):
        try:
            return i18n.traduzir(linha["chave"], lg, **linha.get("params", {}))
        except (KeyError, IndexError, ValueError):
            pass
    return linha.get("texto", "")


@dataclass
class Geracao:
    estado: str = "livre"          # livre | a_gerar | a_cancelar | ok | erros | cancelado | falhou
    feitas: int = 0
    total: int = 0
    registo: list = field(default_factory=list)       # [{chave, params, texto}]
    erro: tuple | None = None      # com «falhou»: ("erro", chave, params) | ("motor", etiqueta, chave, params) | ("exc", id, classe)
    resultados: list = field(default_factory=list)
    entrega: saida.Entrega | None = None
    nome: str = ""


@dataclass
class SessaoEstado:
    id: str
    ultimo: float = field(default_factory=time.time)
    tpl_nome: str = ""
    alg_nome: str = ""
    logo_nome: str = ""               # o logotipo da marca propria (o ficheiro e `logotipo.png|jpg` na pasta da sessao)
    analise: tuple | None = None      # a resposta de `trabalhos.analisar`
    alg_erro: tuple | None = None     # um ficheiro de algarismos recusado pelo tipo: ("erro", chave, params, nome). Nao chegou a ser guardado: `alg_nome` continua a ser o do que esta na pasta
    troca: asyncio.Lock = field(default_factory=asyncio.Lock)      # uma troca de ficheiros de cada vez (`rotas.trocar_ficheiros`)
    previa_n: int = 0
    previa_titulo: tuple | None = None
    previa_tapa: bool = False                 # o logotipo ou o QR dessa previa fica por cima de um numero
    gerar: Geracao = field(default_factory=Geracao)
    tarefa: asyncio.Task | None = None
    dono: str = ""                    # de que IP veio, so em memoria (para o maximo por IP): nunca se grava nem se mostra; vazio = API v1
    funil: set = field(default_factory=set)      # passos do funil (issue #241) ja contados nesta sessao: cada um conta no maximo uma vez

    def tocar(self) -> None:
        self.ultimo = time.time()

    def passo_funil(self, passo: str) -> bool:
        """True so da primeira vez que esta sessao chega a `passo` (e fica registado): evita contar o mesmo passo duas vezes."""
        if passo in self.funil:
            return False
        self.funil.add(passo)
        return True

    @property
    def info(self):
        a = self.analise
        if a is None:
            return None
        return a[1] if a[0] == "ok" else (a[3] if a[0] == "alg" else None)

    @property
    def vazia(self) -> bool:
        """Aberta no site e ainda sem nenhum ficheiro: perde-la nao custa nada (o frontend cria outra)."""
        return bool(self.dono) and not (self.tpl_nome or self.alg_nome or self.logo_nome or self.a_correr)

    @property
    def a_correr(self) -> bool:
        return self.gerar.estado in A_CORRER


class Sessoes:
    """O registo das sessoes e a sua pasta em disco (`ArmazenamentoLocal`)."""

    def __init__(self, armazem: ArmazenamentoLocal, maximo: int | None = None, validade_s: float | None = None):
        self.armazem = armazem
        self.maximo = maximo if maximo is not None else config.max_sessoes()
        self.validade_s = validade_s if validade_s is not None else config.validade_min() * 60
        self.maximo_por_ip = config.max_sessoes_por_ip()
        self._todas: dict = {}
        self._trava = threading.Lock()       # `criar` corre nas threads do servidor: contar e juntar tem de ser um so passo

    def __len__(self) -> int:
        return len(self._todas)

    def _libertar_vazia(self, sessoes: list) -> bool:
        """Apaga a sessao vazia ha mais tempo sem uso. False se nao ha nenhuma."""
        velha = min((s for s in sessoes if s.vazia), key=lambda s: s.ultimo, default=None)
        if velha is not None:
            self.apagar(velha.id)
        return velha is not None

    def criar(self, dono: str = "") -> SessaoEstado | None:
        """Uma sessao nova, ou None se ha demasiadas (no total ou deste `dono`), depois de apagar as inativas e, se preciso, a vazia mais antiga."""
        with self._trava:
            if len(self._todas) >= self.maximo:
                self.limpar()
            if dono:
                dele = [s for s in list(self._todas.values()) if s.dono == dono]
                if len(dele) >= self.maximo_por_ip and not self._libertar_vazia(dele):
                    return None
            if len(self._todas) >= self.maximo and not self._libertar_vazia(list(self._todas.values())):
                return None
            s = SessaoEstado(self.armazem.nova_sessao(), dono=dono)
            self._todas[s.id] = s
            return s

    def obter(self, id_: str) -> SessaoEstado | None:
        """A sessao (que conta como usada agora), ou None se nao existe ou se a sua pasta desapareceu: sem os ficheiros, a sessao acabou."""
        s = self._todas.get(id_)
        if s is None:
            return None
        if not self.armazem.existe_sessao(id_):
            if not s.a_correr:
                self.apagar(id_)
            return None
        s.tocar()
        return s

    def apagar(self, id_: str) -> None:
        s = self._todas.pop(id_, None)
        if s is not None:
            if s.tarefa is not None and not s.tarefa.done():
                s.tarefa.cancel()
            self.armazem.apagar_sessao(id_)

    def pasta(self, s: SessaoEstado) -> Path:
        return self.armazem.pasta(s.id)

    def limpar(self, agora: float | None = None) -> int:
        """Apaga as sessoes inativas (menos as que estao a gerar) e as pastas orfas. Devolve quantas sessoes.

        Quem manda e o ultimo pedido: os ficheiros de uma sessao viva ficam, por muito antigos que sejam."""
        agora = time.time() if agora is None else agora
        velhas = [i for i, s in list(self._todas.items()) if not s.a_correr and agora - s.ultimo > self.validade_s]
        for i in velhas:
            self.apagar(i)
        self.armazem.limpar_antigas(self.validade_s, agora, vivas=set(self._todas))
        return len(velhas)


# ====================================================================== a vista da sessao em JSON (traduzida)
def _ficheiros(s: SessaoEstado, lg: str) -> tuple:
    """(Ficheiro do template, Ficheiro dos algarismos, avisos)."""
    a = s.analise
    tr = lambda chave, **kw: i18n.traduzir(chave, lg, **kw)  # noqa: E731
    if not s.tpl_nome or a is None:
        tpl = Ficheiro(nome=s.tpl_nome, estado="vazio", texto=tr("web_c1_vazio"))
    elif a[0] in ("ok", "alg"):
        info = a[1] if a[0] == "ok" else a[3]
        ok = tr("c1_ok_uma", primeiro=info.primeiro) if info.n_campos == 1 else tr("c1_ok", n=info.n_campos, primeiro=info.primeiro, ultimo=info.ultimo)
        tpl = Ficheiro(nome=s.tpl_nome, estado="ok", texto=f"{ok} · {', '.join(info.fontes)}\n{s.tpl_nome}")
    else:
        msg = texto_de_erro(a, lg)
        tpl = Ficheiro(nome=s.tpl_nome, estado="erro", texto="✖ " + primeira_linha(msg), detalhe=msg)

    if s.alg_erro is not None:
        msg = texto_de_erro(s.alg_erro, lg)
        alg = Ficheiro(nome=s.alg_erro[3], estado="erro", texto="✖ " + primeira_linha(msg), detalhe=msg)
    elif a is not None and a[0] == "ok":
        alg = Ficheiro(nome=s.alg_nome, estado="ok", texto="✔ " + "; ".join(a[2].get(lg) or a[2]["pt"]))
    elif a is not None and a[0] == "alg":
        if s.alg_nome:
            msg = texto_de_erro(a, lg)
            alg = Ficheiro(nome=s.alg_nome, estado="erro", texto="✖ " + primeira_linha(msg), detalhe=msg)
        else:
            alg = Ficheiro(estado="precisa", texto=tr("c2_precisa"))
    else:
        alg = Ficheiro(nome=s.alg_nome, estado="vazio", texto=("— " + s.alg_nome) if s.alg_nome else "—")

    avisos = []
    if a is not None and a[0] == "ok":
        avisos = [texto_de_linha(m, lg) for m in a[3] if str(m.get("texto", "")).startswith("⚠")]
    return tpl, alg, avisos


def ler_progresso(g: Geracao, pasta: Path) -> None:
    """Atualiza `g` com o `progresso.json` que o worker escreve (o progresso e o registo vivem nesse ficheiro)."""
    try:
        d = json.loads((pasta / PROGRESSO).read_text(encoding="utf-8"))
        g.feitas, g.total, g.registo = int(d["feitas"]), int(d["total"]), list(d["registo"])
    except (OSError, ValueError, KeyError):
        pass                                               # ainda nao existe, ou estava a ser trocado: fica o anterior


def _trabalho(s: SessaoEstado, lg: str, desde: int, pasta: Path) -> TrabalhoEstado:
    g = s.gerar
    if g.estado in A_CORRER:
        ler_progresso(g, pasta)
    tr = lambda chave, **kw: i18n.traduzir(chave, lg, **kw)  # noqa: E731
    texto, cor, erro = "", "suave", ""
    if g.estado == "a_gerar":
        texto = tr("est_progresso", a=g.feitas, b=g.total) if g.total else tr("est_a_gerar")
    elif g.estado == "a_cancelar":
        texto = tr("est_a_cancelar")
    elif g.estado == "ok":
        texto, cor = tr("est_ok", n=len(g.resultados)), "ok"
    elif g.estado == "erros":
        texto, cor = tr("est_erros", n=sum(1 for r in g.resultados if not r.ok)), "aviso"
    elif g.estado == "cancelado":
        texto, cor = tr("cancelado"), "aviso"
    elif g.estado == "falhou":
        texto, cor = tr("est_falhou"), "erro"
        erro = texto_de_erro(g.erro, lg) if g.erro else ""
    linhas = [texto_de_linha(m, lg) for m in g.registo[desde:]]
    entrega = None
    if g.entrega is not None and g.estado in ("ok", "erros"):
        e = g.entrega
        entrega = EntregaInfo(tipo=e.tipo, nome=e.nome, ficheiros=[f.name for f in e.ficheiros[:8]], total=len(e.ficheiros),
                              url=f"/api/sessoes/{s.id}/descarregar")
    return TrabalhoEstado(estado=g.estado, texto=texto, cor=cor, feitas=g.feitas, total=g.total, registo=linhas,
                          proximo=max(desde, len(g.registo)), erro=erro, entrega=entrega)


def vista(s: SessaoEstado, lg: str, pasta: Path, desde: int = 0) -> Sessao:
    """A sessao como o frontend a le (tudo traduzido em `lg`)."""
    tpl, alg, avisos = _ficheiros(s, lg)
    info = s.info
    tem_modelo = (pasta / "template.pdf").is_file() and s.tpl_nome != ""
    return Sessao(
        sessao=s.id, template=tpl, algarismos=alg,
        info=InfoTemplate(n_campos=info.n_campos, primeiro=info.primeiro, ultimo=info.ultimo, digitos=len(info.primeiro),
                          tem_folha=escolha_folha.tem_folha(info), tem_barras=core.lugares.tem_barras(info),
                          textos=list(core.textos_bilhete.sugestao(info)) if info.versos else []) if info is not None else None,
        pronto=s.analise is not None and s.analise[0] == "ok",
        tem_modelo=tem_modelo, modelo_url=f"/api/sessoes/{s.id}/modelo.pdf" if tem_modelo else "",
        previa=PreviaInfo(n=s.previa_n, titulo=i18n.traduzir(s.previa_titulo[0], lg, **s.previa_titulo[1]),
                          url=f"/api/sessoes/{s.id}/previa.pdf?n={s.previa_n}",
                          aviso=i18n.traduzir("aviso_tapa_numero", lg) if s.previa_tapa else "") if s.previa_titulo else None,
        avisos=avisos, logotipo=s.logo_nome, expira_em=max(0, int(s.ultimo + config.validade_min() * 60 - time.time())),
        trabalho=_trabalho(s, lg, desde, pasta))


# ====================================================================== o formulario: folha, resumo, confirmacao
def trabalho_dos_campos(c: Campos) -> core.Trabalho:
    """Os campos de texto -> `core.Trabalho` (levanta ErroRifas; chamar dentro de `i18n.com_lingua`)."""
    return pedido.trabalho_de_campos("", c.nome, c.inicio, c.fim, c.max_ficheiro, c.digitos, c.modo, c.prefixos, c.saltar, c.cor_serie == "1", c.cor_numeros,
                                     c.por_pilha == "1", c.passo, c.sufixo, c.verso)


def folha_dos_campos(info, c: Campos):
    """(Disposicao | None, EscolhaFolha | None) da folha escolhida; levanta ErroRifas se nao cabe. Chamar dentro de com_lingua."""
    if not escolha_folha.tem_folha(info):
        return None, None
    esc = escolha_folha.escolher_folha(info, c.papel, c.margem, c.porfolha, c.marcas == "1", c.picotada, c.desvio_x, c.desvio_y)
    return esc.disp, esc


def calcular(info, c: Campos, lg: str, linhas: int = 0) -> Calculo:
    """O painel da folha e o resumo do pedido para o que esta escrito (o que a app Windows mostrava a cada tecla). `linhas`: as da lista de textos, se ha uma."""
    folha, disp, tr_ = None, None, None
    receita = Receita(exemplo=pedido.exemplo_de_preco(lg))
    qr_aviso = ""
    with i18n.com_lingua(lg):
        if escolha_folha.tem_folha(info):
            try:
                esc = escolha_folha.escolher_folha(info, c.papel, c.margem, c.porfolha, c.marcas == "1", c.picotada, c.desvio_x, c.desvio_y)
                disp = esc.disp
                texto, aviso = escolha_folha.texto_da_folha(disp, esc.acima)
                folha = FolhaInfo(texto=texto, aviso=aviso, n=disp.n, maximo=disp.maximo)
            except core.ErroRifas as e:
                folha = FolhaInfo(texto="✖ " + primeira_linha(e.em(lg)), erro=True, campo=getattr(e, "onde", "") or "")
        try:
            tr_, campo = trabalho_dos_campos(c), ""
            com_qr = c.qr == "1" and info is not None and escolha_folha.tem_folha(info)
            if com_qr:
                core.qr.identificador_limpo(c.qr_id)                    # um identificador mal escrito avisa-se logo
                if core.qr.perde_letras(c.nome):
                    fica = core.qr.evento_limpo(c.nome)
                    qr_aviso = i18n.traduzir("web_qr_nome_cortado", lg, nome=fica) if fica else i18n.traduzir("web_qr_nome_vazio", lg)
            n = pedido.rifas_por_pagina(disp, info)
            texto, aviso = pedido.resumo_do_pedido(tr_, n, tem_template=info is not None, papel=disp.papel if disp is not None else "")
            if core.series.contar(tr_) > config.max_numeros():          # avisa-se logo, nao so ao carregar em «Gerar»
                texto, aviso, campo = i18n.traduzir("web_demasiados", lg, max=config.max_numeros()), True, "fim"
            else:
                core.verso.verificar(tr_.verso, info)                   # um texto que nao cabe ou sem letra avisa-se logo
                if c.barras == "1" and info is not None and core.lugares.tem_barras(info) and not core.lugares.barras_cabem(info, tr_):
                    texto, aviso, campo = i18n.traduzir("err_barras_nao_cabe", lg), True, "barras"
            if not campo and com_qr and core.series.contar(tr_) > config.max_numeros_qr():
                texto, aviso, campo = i18n.traduzir("web_demasiados", lg, max=config.max_numeros_qr()), True, "fim"
            resumo = Resumo(texto=texto, aviso=aviso, max_ativo=c.modo == "varios", campo=campo)
        except core.ErroRifas as e:
            resumo = Resumo(texto=e.em(lg), aviso=True, max_ativo=c.modo == "varios", campo=e.onde)
        try:
            preco = pedido.ler_preco(c.preco, lg)
            if preco and tr_ is not None and not resumo.campo:         # com um numero por corrigir nao ha conta a mostrar
                receita.texto = pedido.texto_da_receita(tr_, preco, lg)
        except core.ErroRifas as e:
            receita.erro = e.em(lg)
    lista = None
    if linhas and tr_ is not None and not resumo.campo:
        bilhetes = core.series.contar(tr_)
        if bilhetes > core.textos_bilhete.MAX_BILHETES:
            resumo = Resumo(texto=i18n.traduzir("err_textos_muitos", lg, max=core.textos_bilhete.MAX_BILHETES), aviso=True, max_ativo=resumo.max_ativo, campo="fim")
        if (falta := core.textos_bilhete.contagem(bilhetes, linhas)) is not None:
            lista = ListaInfo(texto=i18n.traduzir(falta[0], lg, **falta[1]), ate=str(core.textos_bilhete.fim_certo(tr_, linhas)))
    confirmar = ""
    if disp is not None and disp.n > core.AVISO_POR_PAGINA:
        confirmar = i18n.traduzir("conf_muitas", lg, n=disp.n, w=f"{disp.celula.width / core.MM:.0f}", h=f"{disp.celula.height / core.MM:.0f}")
    confirmar = "\n\n".join(x for x in (lista.texto if lista else "", confirmar) if x)
    return Calculo(folha=folha, resumo=resumo, receita=receita, lista=lista, confirmar=confirmar, qr_aviso=qr_aviso)
