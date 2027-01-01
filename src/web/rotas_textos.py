"""#507: um texto diferente em cada bilhete (nomes, mesas...), de uma lista que o browser leu de um CSV.

Sao dados pessoais, por isso estas rotas nao passam pela sessao nem pelo disco: a lista vem no corpo do pedido, o processo do motor desenha em memoria e a
resposta E o resultado (a pre-visualizacao ou o PDF/ZIP). Acabado o pedido nao fica nada: nem na pasta da sessao, nem no progresso, nos registos, nas metricas
ou nas mensagens de erro, que so dizem numeros de linhas (`tests/test_web_textos.py`). Como nao ha progresso, o lote tem um teto (`textos_bilhete.MAX_BILHETES`).
"""
from __future__ import annotations

import asyncio
import base64
import time
from concurrent.futures.process import BrokenProcessPool

import core
from core import i18n, pedido, saida
from fastapi import APIRouter, Depends, Request, Response

from . import config, trabalhos
from .modelos import CamposTextos, ErroApi, PreviaInfo
from .rotas import (Servico, _assinatura_from_fields, _busy, _com_barras, _download_header, _falha_do_motor, _pedir_ao_motor, _qr_from_fields, _raise_error,
                    _session, _validate, generation_arguments, heavy, language, service)

router = APIRouter(prefix="/api/sessoes", tags=["sessoes"])
_SEM_CACHE = {"Cache-Control": "no-store", "X-Content-Type-Options": "nosniff"}


def _textos(c: CamposTextos) -> tuple:
    """Os argumentos de `core.textos_bilhete.Textos`: dados simples, para atravessar o processo."""
    return (tuple((n, texto) for n, texto in c.textos), c.textos_x, c.textos_y, c.textos_tamanho)


@router.post("/{id_}/textos/previa", response_model=PreviaInfo, dependencies=[Depends(heavy)])
async def preview_texts(id_: str, campos: CamposTextos, request: Request, response: Response, serv: Servico = Depends(service),
                        lg: str = Depends(language)) -> PreviaInfo:
    """A 1.a folha com os textos, dentro da propria resposta (`url` = «data:image/png…»). A lista ve-se toda: um texto que nao serve avisa-se ja aqui."""
    s, pasta = _session(serv, id_)
    if s.a_correr:
        raise _busy(lg)
    tr = _validate(s, campos, lg, pasta, geracao=False)
    qr = _qr_from_fields(campos, request, lg)
    folha = (campos.papel, campos.margem, campos.porfolha, campos.marcas == "1", (campos.picotada, campos.desvio_x, campos.desvio_y))
    opcoes = {k: getattr(tr, k) for k in ("inicio", "fim", "por_ficheiro", "digitos", "prefixos", "saltar", "passo", "sufixo", "cor_por_serie", "cor_numeros", "por_pilha", "verso")}
    opcoes["barras"] = _com_barras(s, campos)
    t0 = time.perf_counter()
    r = await _pedir_ao_motor(serv, lg, trabalhos.previa_com_textos, str(pasta), s.tpl_nome, s.alg_nome,
                              (folha, opcoes, (campos.logo_posicao, campos.logo_tamanho)), _textos(campos), qr, _assinatura_from_fields(campos, request))
    serv.metricas.evento("previa", r[0], v1=(time.perf_counter() - t0) * 1000)
    if r[0] != "ok":
        _raise_error(r, lg)
    _session(serv, id_)                                      # apagada entretanto
    if s.passo_funil("previa_vista"):
        serv.metricas.evento("funil", "previa_vista")
    response.headers.update(_SEM_CACHE)
    chave, params = pedido.titulo_da_previa(tr, r[2])
    avisos = [i18n.traduzir(k, lg) for k, sim in (("aviso_tapa_numero", r[3]), ("aviso_textos_tapam", r[4])) if sim]
    return PreviaInfo(n=0, titulo=i18n.traduzir(chave, lg, **params), url="data:image/png;base64," + base64.b64encode(r[1]).decode(), aviso=" ".join(avisos))


@router.post("/{id_}/textos/gerar", dependencies=[Depends(heavy)], response_class=Response,
             responses={200: {"content": {"application/pdf": {}, "application/zip": {}}, "description": "O PDF, ou um ZIP se sao varios"}})
async def generate_texts(id_: str, campos: CamposTextos, request: Request, serv: Servico = Depends(service), lg: str = Depends(language)) -> Response:
    s, pasta = _session(serv, id_)
    if s.a_correr:
        raise _busy(lg)
    tr = _validate(s, campos, lg, pasta, geracao=True)
    numeros = core.series.contar(tr)
    if numeros > core.textos_bilhete.MAX_BILHETES:
        raise ErroApi(422, i18n.traduzir("err_textos_muitos", lg, max=core.textos_bilhete.MAX_BILHETES), "aviso")
    args = (*generation_arguments(pasta, s, campos, tr, _qr_from_fields(campos, request, lg), _assinatura_from_fields(campos, request)), _textos(campos))
    if not serv.motor.reservar(s.id):                        # so uma geracao de cada vez em todo o servidor
        raise _busy(lg)
    if s.passo_funil("gerar_clicado"):
        serv.metricas.evento("funil", "gerar_clicado")
    t0, estado, motivo, paginas = time.perf_counter(), "falhou", "", 0
    try:
        r = await serv.motor.gerar(s.id, *args)
        if r[0] != "ok":
            estado, motivo = ("cancelado", "") if r[0] == "cancelado" else ("falhou", str(r[1] if r[0] != "exc" else r[2])[:30])
            _raise_error(r, lg)
        maus, paginas = sum(1 for x in r[1] if not x.ok), sum(x.paginas for x in r[1])
        if maus:                                             # nunca se entrega um lote a que falta um nome
            estado = "erros"
            raise ErroApi(500, i18n.traduzir("est_erros", lg, n=maus), "erro")
        estado = "ok"
    except (asyncio.TimeoutError, BrokenProcessPool) as e:
        _, motivo, chave, params = _falha_do_motor(e, config.tempo_maximo_geracao_min())
        raise ErroApi(500, i18n.traduzir("erro_inesperado", lg, erro=i18n.traduzir(chave, lg, **params)), "erro") from None
    finally:
        serv.metricas.evento("geracao", estado, motivo, "varios" if trabalhos.tamanho_do_pedido(*args)[1] else "unico", v1=time.perf_counter() - t0, v2=numeros, v3=paginas)
    _session(serv, id_)                                      # apagada entretanto
    e, dados = saida.entrega_em_memoria(r[1], tr.nome)
    serv.metricas.evento("descarga", e.tipo, v2=len(r[1]))
    if s.passo_funil("descarregado"):
        serv.metricas.evento("funil", "descarregado")
    return Response(dados, media_type=e.media_type, headers={**_SEM_CACHE, "Content-Disposition": _download_header(e.nome)})
