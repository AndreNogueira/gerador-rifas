"""Testes do servidor MCP de /admin (issue #233): montagem dos pedidos e tratamento de erros, sem precisar de um
serviço real a correr (usa um transporte HTTP falso)."""
from __future__ import annotations

import httpx
import pytest

import mcp_admin as ma


def _falso(pedidos: list[httpx.Request], resposta_para: dict | None = None, estado: int = 200):
    """Transporte httpx falso: regista cada pedido e devolve `resposta_para[caminho]` (ou {} se não houver mapa)."""
    def lidar(req: httpx.Request) -> httpx.Response:
        pedidos.append(req)
        corpo = (resposta_para or {}).get(req.url.path, {"ok": True})
        return httpx.Response(estado, json=corpo)
    return httpx.MockTransport(lidar)


@pytest.fixture(autouse=True)
def _token(monkeypatch):
    monkeypatch.setenv("CLAUDE_TOKEN", "um-token-de-teste-com-24-caracteres")
    monkeypatch.setenv("RIFAS_ADMIN_URL", "http://servico.de.teste")


_ClienteOriginal = httpx.AsyncClient


@pytest.fixture
def cliente_falso(monkeypatch):
    pedidos: list[httpx.Request] = []

    def novo_cliente(*args, **kwargs):
        kwargs["transport"] = _falso(pedidos)
        return _ClienteOriginal(*args, **kwargs)

    monkeypatch.setattr(ma.httpx, "AsyncClient", novo_cliente)
    return pedidos


async def test_sem_claude_token_recusa_sem_pedir_nada(monkeypatch, cliente_falso):
    monkeypatch.delenv("CLAUDE_TOKEN")
    with pytest.raises(ma.ErroPainelAdmin, match="CLAUDE_TOKEN"):
        await ma.admin_estado()
    assert cliente_falso == []


async def test_admin_estado_pede_o_caminho_certo_com_bearer(cliente_falso):
    resultado = await ma.admin_estado()
    assert resultado == {"ok": True}
    assert len(cliente_falso) == 1
    pedido = cliente_falso[0]
    assert pedido.url.path == "/api/admin/estado"
    assert pedido.headers["authorization"] == "Bearer um-token-de-teste-com-24-caracteres"


async def test_admin_dados_passa_o_intervalo(cliente_falso):
    await ma.admin_dados("24h")
    assert dict(cliente_falso[0].url.params) == {"intervalo": "24h"}


async def test_admin_dados_intervalo_invalido_nao_chega_a_pedir(cliente_falso):
    with pytest.raises(ma.ErroPainelAdmin, match="intervalo"):
        await ma.admin_dados("3 semanas")
    assert cliente_falso == []


async def test_admin_comentarios_sem_filtro_nao_manda_parametro(cliente_falso):
    await ma.admin_comentarios()
    assert dict(cliente_falso[0].url.params) == {}


async def test_admin_comentarios_com_filtro(cliente_falso):
    await ma.admin_comentarios("favorito")
    assert dict(cliente_falso[0].url.params) == {"estado": "favorito"}


async def test_admin_relatorio_previa_so_manda_dia_se_dado(cliente_falso):
    await ma.admin_relatorio_previa()
    assert dict(cliente_falso[0].url.params) == {"tipo": "dia"}
    await ma.admin_relatorio_previa(dia="2026-12-01", tipo="mes")
    assert dict(cliente_falso[1].url.params) == {"tipo": "mes", "dia": "2026-12-01"}


@pytest.mark.parametrize(
    ("estado", "pedaco"),
    [(404, "ADMIN_TOKEN"), (403, "leitura"), (422, "inválido"), (500, "erro"), (418, "inesperada")],
)
async def test_erros_http_viram_mensagens_claras(monkeypatch, estado, pedaco):
    def novo_cliente(*args, **kwargs):
        kwargs["transport"] = httpx.MockTransport(lambda req: httpx.Response(estado, json={}))
        return _ClienteOriginal(*args, **kwargs)

    monkeypatch.setattr(ma.httpx, "AsyncClient", novo_cliente)
    with pytest.raises(ma.ErroPainelAdmin, match=pedaco):
        await ma.admin_quotas()


async def test_falha_de_ligacao_vira_mensagem_clara(monkeypatch):
    def novo_cliente(*args, **kwargs):
        def lidar(req):
            raise httpx.ConnectError("recusado", request=req)
        kwargs["transport"] = httpx.MockTransport(lidar)
        return _ClienteOriginal(*args, **kwargs)

    monkeypatch.setattr(ma.httpx, "AsyncClient", novo_cliente)
    with pytest.raises(ma.ErroPainelAdmin, match="Não foi possível ligar"):
        await ma.admin_erros()


async def test_todas_as_ferramentas_registadas_no_servidor():
    ferramentas = await ma.servidor.list_tools()
    nomes = {t.name for t in ferramentas}
    esperadas = {
        "admin_estado", "admin_dados", "admin_evolucao", "admin_objetivos", "admin_auditoria",
        "admin_copia", "admin_quotas", "admin_comentarios", "admin_relatorio", "admin_relatorio_previa",
        "admin_erros", "admin_chaves", "admin_seo", "admin_pedidos_chave",
    }
    assert esperadas <= nomes
