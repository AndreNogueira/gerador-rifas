"""Servidor MCP de só leitura para o painel `/admin` do Gerador de Rifas (issue #233).

Embrulha as rotas `GET /api/admin/*` já existentes (`src/web/admin.py`) em ferramentas estruturadas, para um
agente de IA consultar o estado real do serviço (métricas, sistema, auditoria, quotas, erros, ...) sem ter de
simular pedidos HTTP à mão.

Autenticação: `CLAUDE_TOKEN` (a mesma variável do painel, nunca `ADMIN_TOKEN`) enviado como
`Authorization: Bearer <CLAUDE_TOKEN>` em cada pedido GET — dá acesso só de leitura; nenhuma ferramenta
aqui escreve nada (o painel já devolve 403 a qualquer tentativa de escrita com este token).

Configuração (variáveis de ambiente, nunca valores reais no código):
  RIFAS_ADMIN_URL   URL base do serviço (por omissão http://127.0.0.1:8080, sem barra final)
  CLAUDE_TOKEN      o token de leitura (obrigatório; sem ele, cada ferramenta devolve um erro claro ao ser chamada)

Correr: `uv run --project scripts/mcp_admin python scripts/mcp_admin/mcp_admin.py`
"""
from __future__ import annotations

import os

import httpx
from mcp.server.mcpserver import MCPServer

INTERVALOS = ("1h", "6h", "24h", "7d", "30d")  # os mesmos de src/web/metricas.py::INTERVALOS, para validar cedo


def url_base() -> str:
    return os.environ.get("RIFAS_ADMIN_URL", "http://127.0.0.1:8080").rstrip("/")


def claude_token() -> str:
    return os.environ.get("CLAUDE_TOKEN", "").strip()


class ErroPainelAdmin(RuntimeError):
    """Erro claro (sem stacktrace cru) ao falar com o painel /admin."""


async def _pedir(caminho: str, params: dict[str, str] | None = None) -> dict | list:
    """GET a `{RIFAS_ADMIN_URL}/api/admin{caminho}` com o `CLAUDE_TOKEN`; devolve o JSON ou levanta ErroPainelAdmin."""
    token = claude_token()
    if not token:
        raise ErroPainelAdmin("Falta a variável de ambiente CLAUDE_TOKEN (o token de leitura do painel /admin).")
    url = f"{url_base()}/api/admin{caminho}"
    try:
        async with httpx.AsyncClient(timeout=15.0) as cliente:
            resposta = await cliente.get(url, params=params, headers={"Authorization": f"Bearer {token}"})
    except httpx.RequestError as e:
        raise ErroPainelAdmin(f"Não foi possível ligar a {url_base()}: {e}") from e
    if resposta.status_code == 404:
        raise ErroPainelAdmin("O painel /admin devolveu 404: ou o serviço não tem ADMIN_TOKEN/CLAUDE_TOKEN configurado, ou o CLAUDE_TOKEN está errado.")
    if resposta.status_code == 403:
        raise ErroPainelAdmin("Acesso recusado (403): esta rota muda alguma coisa e o CLAUDE_TOKEN só dá acesso de leitura.")
    if resposta.status_code == 422:
        raise ErroPainelAdmin(f"Pedido inválido (422): {resposta.text[:300]}")
    if resposta.status_code >= 500:
        raise ErroPainelAdmin(f"O serviço respondeu com um erro ({resposta.status_code}): tenta outra vez daqui a pouco.")
    if not resposta.is_success:
        raise ErroPainelAdmin(f"Resposta inesperada ({resposta.status_code}): {resposta.text[:300]}")
    return resposta.json()


def _intervalo_valido(intervalo: str) -> str:
    if intervalo not in INTERVALOS:
        raise ErroPainelAdmin(f"intervalo deve ser um de {', '.join(INTERVALOS)}")
    return intervalo


servidor = MCPServer(
    "gerador-rifas-admin",
    title="Painel /admin do Gerador de Rifas",
    instructions=(
        "Ferramentas de só leitura sobre o estado real do serviço (gerador-rifas), via CLAUDE_TOKEN. "
        "Nenhuma delas muda nada: só leem o que o painel /admin já mostra ao dono."
    ),
)


@servidor.tool()
async def admin_estado() -> dict:
    """O que se passa agora: sistema (CPU/memória), limites configurados, proxy e desde quando há dados."""
    return await _pedir("/estado")  # type: ignore[return-value]


@servidor.tool()
async def admin_dados(intervalo: str = "6h") -> dict:
    """As séries para os gráficos, totais e distribuições de um intervalo: "1h", "6h", "24h", "7d" ou "30d"."""
    return await _pedir("/dados", {"intervalo": _intervalo_valido(intervalo)})  # type: ignore[return-value]


@servidor.tool()
async def admin_evolucao(dias: int = 30, fuso: int = 0) -> dict:
    """Tudo o que se grava na base, dia a dia, até `dias` dias atrás (pode ir à retenção completa do histórico).
    `fuso` são os minutos de diferença para UTC (local - UTC) usados para separar os dias."""
    return await _pedir("/evolucao", {"dias": str(dias), "fuso": str(fuso)})  # type: ignore[return-value]


@servidor.tool()
async def admin_objetivos() -> dict:
    """As metas diárias definidas pelo dono e como foi o último dia completo face a elas (só contagens)."""
    return await _pedir("/objetivos")  # type: ignore[return-value]


@servidor.tool()
async def admin_auditoria(limite: int = 200) -> dict:
    """O registo das ações feitas no painel (quem, o quê, quando — nunca dados de visitantes), as mais recentes primeiro."""
    return await _pedir("/auditoria", {"limite": str(limite)})  # type: ignore[return-value]


@servidor.tool()
async def admin_copia() -> dict:
    """Estado da cópia de segurança semanal: se está ligada, o bucket, a última semana feita e o último erro (nunca credenciais)."""
    return await _pedir("/copia")  # type: ignore[return-value]


@servidor.tool()
async def admin_quotas() -> dict:
    """As horas do Render usadas no mês e o espaço da base no Neon, com a projeção e os avisos."""
    return await _pedir("/quotas")  # type: ignore[return-value]


@servidor.tool()
async def admin_comentarios(estado: str = "") -> dict:
    """Os comentários dos visitantes tal como o dono os vê (só país, texto e estado — nunca quem escreveu).
    `estado` filtra por "novo", "lido", "favorito" ou "escondido"; vazio devolve todos."""
    return await _pedir("/comentarios", {"estado": estado} if estado else None)  # type: ignore[return-value]


@servidor.tool()
async def admin_relatorio() -> dict:
    """Estado do relatório diário por e-mail: se está ligado, destinos (mascarados), último envio, erros e os alertas imediatos configurados."""
    return await _pedir("/relatorio")  # type: ignore[return-value]


@servidor.tool()
async def admin_relatorio_previa(dia: str = "", tipo: str = "dia") -> dict:
    """O relatório tal como seria enviado (assunto, HTML e texto), sem enviar nada.
    `tipo`: "dia" (por omissão ontem), "semana" ou "mês" (por omissão o último completo). `dia`: AAAA-MM-DD, um dia desse período."""
    params = {"tipo": tipo}
    if dia:
        params["dia"] = dia
    return await _pedir("/relatorio/previa", params)  # type: ignore[return-value]


@servidor.tool()
async def admin_erros(intervalo: str = "24h") -> dict:
    """O livro de erros desde o último arranque, agrupados por assinatura (tipo, rota, estado, classe da exceção, ficheiro:linha:função).
    `intervalo`: "1h", "6h", "24h", "7d" ou "30d"."""
    return await _pedir("/erros", {"intervalo": _intervalo_valido(intervalo)})  # type: ignore[return-value]


@servidor.tool()
async def admin_chaves() -> list:
    """As chaves da API pública v1 (sem o segredo: só o prefixo), e o que cada uma já gastou hoje."""
    return await _pedir("/chaves")  # type: ignore[return-value]


@servidor.tool()
async def admin_seo(lingua: str = "pt") -> dict:
    """Os textos de SEO editáveis numa língua: o do código e o editado na base de dados (se houver)."""
    return await _pedir("/seo", {"lingua": lingua})  # type: ignore[return-value]


@servidor.tool()
async def admin_pedidos_chave() -> list:
    """Pedidos públicos de chave da API (POST /api/v1/signup) ainda por decidir (aprovar/recusar é escrita, fora daqui)."""
    return await _pedir("/pedidos-chave")  # type: ignore[return-value]


if __name__ == "__main__":
    servidor.run()
