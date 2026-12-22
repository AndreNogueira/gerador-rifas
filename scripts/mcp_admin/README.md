# Servidor MCP do painel `/admin` (issue #233)

Um servidor MCP pequeno e local a este repositório que embrulha as rotas de **leitura** `/api/admin/*` do
Gerador de Rifas (`src/web/admin.py`) em ferramentas estruturadas, para um agente de IA (ex. uma sessão do
Claude Code) consultar o estado real do serviço — métricas, sistema, auditoria, quotas, erros, SEO — sem ter
de simular pedidos HTTP à mão.

Não escreve nada: usa só o `CLAUDE_TOKEN`, que o próprio painel já limita a leitura (qualquer rota que mude
alguma coisa responde 403 a este token). Este servidor é independente do projeto principal (tem o seu
próprio `pyproject.toml` e `uv.lock`) para não acrescentar as suas dependências (`mcp`, `httpx`) ao
`uv.lock` da webapp/core, que só um agente usa.

## Configuração

Duas variáveis de ambiente, nunca valores reais no código ou em exemplos:

| Variável | Obrigatória | Omissão | O que é |
|---|---|---|---|
| `CLAUDE_TOKEN` | sim | — | o mesmo token de leitura do painel `/admin` (ver `AGENTS.md` §4.2 e §7) |
| `RIFAS_ADMIN_URL` | não | `http://127.0.0.1:8080` | URL base do serviço (produção, staging ou local) |

Sem `CLAUDE_TOKEN`, cada ferramenta devolve um erro claro ao ser chamada (não arranca "às cegas" nem falha
com um stacktrace).

## Instalar e correr

```sh
cd scripts/mcp_admin
uv sync
CLAUDE_TOKEN=o-token-de-leitura-do-render RIFAS_ADMIN_URL=https://gerador-rifas.onrender.com \
  uv run python mcp_admin.py
```

Por omissão fala `stdio` (o transporte habitual de um cliente MCP local, como o Claude Code). Para ligar a
um serviço local em vez de produção, arranca primeiro a webapp (`uv run python -m src.web`, na raiz do
repositório) e usa o `RIFAS_ADMIN_URL` por omissão.

## Ligar a um cliente MCP

Num ficheiro de configuração de servidores MCP (ex. `.mcp.json` ou equivalente do cliente):

```json
{
  "mcpServers": {
    "gerador-rifas-admin": {
      "command": "uv",
      "args": ["run", "--project", "scripts/mcp_admin", "python", "scripts/mcp_admin/mcp_admin.py"],
      "env": {
        "CLAUDE_TOKEN": "o-token-de-leitura",
        "RIFAS_ADMIN_URL": "https://gerador-rifas.onrender.com"
      }
    }
  }
}
```

(Ajustar o `command`/`args` ao formato do cliente concreto; o importante é que `CLAUDE_TOKEN` chegue como
variável de ambiente ao processo, nunca escrito em claro num ficheiro versionado.)

## Ferramentas expostas

Uma ferramenta por rota de leitura do painel (parâmetros opcionais entre parênteses):

- `admin_estado` — sistema (CPU/memória), limites configurados, proxy, desde quando há dados.
- `admin_dados(intervalo)` — séries para os gráficos, totais e distribuições (`1h`, `6h`, `24h`, `7d`, `30d`).
- `admin_evolucao(dias, fuso)` — tudo o que se grava na base, dia a dia.
- `admin_objetivos` — metas diárias do dono e o último dia completo face a elas.
- `admin_auditoria(limite)` — registo de ações no painel (nunca dados de visitantes).
- `admin_copia` — estado da cópia de segurança semanal (nunca credenciais).
- `admin_quotas` — horas do Render e espaço do Neon usados no mês.
- `admin_comentarios(estado)` — comentários dos visitantes tal como o dono os vê.
- `admin_relatorio` — estado do relatório diário por e-mail e dos alertas imediatos.
- `admin_relatorio_previa(dia, tipo)` — o relatório tal como seria enviado, sem enviar nada.
- `admin_erros(intervalo)` — livro de erros desde o último arranque.
- `admin_chaves` — chaves da API pública v1 (sem o segredo) e o uso de hoje.
- `admin_seo(lingua)` — textos de SEO editáveis numa língua.
- `admin_pedidos_chave` — pedidos públicos de chave da API v1 ainda por decidir (aprovar/recusar fica fora, é escrita).

## Testes

```sh
cd scripts/mcp_admin
uv run pytest
```

Os testes usam um transporte HTTP falso (`httpx.MockTransport`): não precisam de nenhum serviço real a
correr nem de um `CLAUDE_TOKEN` verdadeiro.
