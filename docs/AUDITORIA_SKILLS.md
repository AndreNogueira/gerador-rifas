# Skills do Claude Code para auditar e crescer o site

Lista de skills instaladas, por ordem de prioridade, só as que **não** precisam de MCP externo com credenciais (sem `dataforseo`, `PostHog`, Search Console/GA4/CrUX). Correr uma a uma, ler o relatório antes de aplicar qualquer alteração ao código.

## Ordem de prioridade

1. **`claude-seo:seo-technical`** — crawlability, indexação, CWV, mobile. Base: sem isto o resto não serve de nada.
2. **`claude-seo:seo-schema`** — valida e propõe JSON-LD. Ganho rápido e barato.
3. **`claude-seo-ai:audit`** — acesso de *crawlers* de IA, elegibilidade para AI Overviews/ChatGPT/Perplexity.
4. **`claude-seo:seo-sitemap`** — valida o sitemap XML (16 páginas × 22 línguas).
5. **`claude-seo:seo-hreflang`** — valida `hreflang` nas 22 línguas; risco real de erro aqui.
6. **`claude-seo:seo-content-brief`** / **`claude-seo:seo-content`** — qualidade/E-E-A-T das páginas e guias «Como fazer».
7. **`design-skills:accessibility-audit`** — 2.ª opinião sobre acessibilidade, cruzar com o teste WCAG próprio do projeto.
8. **`web-design-guidelines`** — confere o frontend contra boas práticas gerais de UI/UX.
9. **`antislop-ui`** — deteta padrões genéricos/"IA óbvia" no visual (cores, espaçamento, componentes clichê).
10. **`design:design-critique`** — crítica visual qualitativa de ecrãs específicos (Gerador, Precario, Editor, …).
11. **`marketing:seo-audit`** ou **`content-strategy`** — plano de conteúdo/crescimento, só depois do técnico resolvido.

## Como correr

```
/claude-seo:seo-technical
/claude-seo:seo-schema
/claude-seo-ai:audit
/claude-seo:seo-sitemap
/claude-seo:seo-hreflang
/claude-seo:seo-content-brief
/design-skills:accessibility-audit
/web-design-guidelines
/antislop-ui
/design:design-critique
/marketing:seo-audit
```

Cada comando é um *slash command* do plugin (prefixo antes de `:` é o nome do plugin). Correr um de cada vez, ler o relatório, decidir se vale abrir PR com as correções antes de avançar para o próximo.

## Fora desta lista (excluídos de propósito)

- `claude-seo:seo-dataforseo`, `claude-seo:seo-posthog`, `claude-seo:seo-google` — exigem MCP externo com chave/credencial (DataForSEO, PostHog, Google Search Console/GA4/CrUX). Só usar depois de configurar essas credenciais.
- `claude-seo-ai:seo-fix-apply` — escreve ficheiros; só depois de confirmares as mudanças propostas pelos audits acima, nunca à cabeça.

## Lista alargada: design, telemóvel, textos e performance (2026-12-22)

Trinta skills públicas do [skills.sh](https://www.skills.sh/), que **não** repetem as de cima. A coluna «Snyk» é o resultado mostrado no skills.sh nessa data (✅ passou, ⚠️ aviso, ❌ falhou): muda com o tempo, por isso vê-o outra vez e lê o `SKILL.md` antes de instalar uma ⚠️ ou ❌.

| # | Repositório | Skill | Para que serve aqui | Snyk |
|---|---|---|---|---|
| | **Design** | | | |
| 1 | `pbakaus/impeccable` | `impeccable` | 24 comandos (`critique`, `audit`, `polish`, `adapt`, `clarify`…); a principal para interfaces que já existem | ❌ |
| 2 | `anthropics/skills` | `frontend-design` | direção visual própria, para a página inicial | ✅ |
| 3 | `jakubkrehel/skills` | `better-interface` | revisão geral que encaminha para as outras `better-*` | ⚠️ |
| 4 | `jakubkrehel/skills` | `better-layout` | alinhamento, espaços e layout traduzido | ✅ |
| 5 | `jakubkrehel/skills` | `better-typography` | escala, quebras de linha e fontes | ✅ |
| 6 | `jakubkrehel/skills` | `better-colors` | paletas e contraste medido (14 temas) | ✅ |
| 7 | `jakubkrehel/skills` | `better-ui` | acabamento de superfícies e ícones | ✅ |
| 8 | `jakubkrehel/skills` | `better-accessibility` | teclado, leitor de ecrã, foco, formulários | ✅ |
| 9 | `nextlevelbuilder/ui-ux-pro-max-skill` | `ui-ux-pro-max` | catálogo de estilos e regras de UX, só para consulta | ✅ |
| 10 | `emilkowalski/skills` | `emil-design-eng` | pormenores de interação | ⚠️ |
| 11 | `emilkowalski/skills` | `review-animations` | revisão só das animações | ✅ |
| | **Telemóvel** | | | |
| 12 | `emilkowalski/skills` | `mobile-native` | a webapp parecer uma app (combina com a PWA) | ✅ |
| 13 | `jakubkrehel/skills` | `viewport-audit` | varrimento de 320 px a ecrã largo | ❌ |
| 14 | `emilkowalski/skills` | `break-ui` | interface com dados difíceis | ✅ |
| 15 | `wshobson/agents` | `responsive-design` | *container queries*, tamanhos fluidos, grelhas | ✅ |
| | **Textos e marketing** | | | |
| 16 | `coreyhaines31/marketingskills` | `product-marketing` | posicionamento que as outras desta coleção leem; **correr primeiro** | ⚠️ |
| 17 | `coreyhaines31/marketingskills` | `copywriting` | títulos, propostas de valor, botões | ✅ |
| 18 | `coreyhaines31/marketingskills` | `copy-editing` | melhorar textos que já existem | ⚠️ |
| 19 | `coreyhaines31/marketingskills` | `cro` | porque é que uma página não converte | ⚠️ |
| 20 | `coreyhaines31/marketingskills` | `marketing-psychology` | persuasão com ética | ✅ |
| 21 | `coreyhaines31/marketingskills` | `customer-research` | palavras dos utilizadores (comentários) | ⚠️ |
| 22 | `coreyhaines31/marketingskills` | `onboarding` | chegar mais depressa à primeira folha gerada | ✅ |
| 23 | `coreyhaines31/marketingskills` | `free-tools` | ferramentas grátis que atraem visitas | ✅ |
| 24 | `coreyhaines31/marketingskills` | `ai-seo` | ser citado por motores de IA | ⚠️ |
| 25 | `jakubkrehel/skills` | `better-writing` | rótulos, erros, estados vazios | ✅ |
| 26 | `miqdadbadjuber/anti-slop` | `antislop-copywriting` | retirar frases com ar de IA | ✅ |
| | **Performance** | | | |
| 27 | `addyosmani/web-quality-skills` | `core-web-vitals` | LCP, INP e CLS | ⚠️ |
| 28 | `addyosmani/web-quality-skills` | `performance` | fontes, imagens, cache, JavaScript | ⚠️ |
| 29 | `emilkowalski/skills` | `fix-layout-shift` | saltos de layout em ligação lenta | ⚠️ |
| 30 | `vercel-labs/agent-skills` | `vercel-react-best-practices` | regras de React (ignorar as de Next.js) | ✅ |

### Instalar

```sh
# a partir da raiz; vai para .claude/skills (ignorada pelo Git); DISABLE_TELEMETRY desliga a telemetria do instalador
DISABLE_TELEMETRY=1 npx -y skills add <repositório> --skill <skill> [<skill>...] -a claude-code --copy -y
```

- **`impeccable`:** o lançador `scripts/impeccable` descarrega um binário próprio. Para uma auditoria bastam os guias em `reference/`; não é preciso executá-lo.
- **Ecrãs:** correr contra a branch de *staging* (`release/4.0.0` durante a Fase 4.0), em local, para não gastar os limites nem sujar as métricas do serviço.

### Correr em 4 passagens

Trinta corridas separadas repetem as mesmas críticas. Juntar por área, só leitura, e dar a todos as mesmas capturas e medições:

| Passagem | Skills | Modelo |
|---|---|---|
| Design visual | 1–7, 9–11 | o mais capaz (pede juízo) |
| Telemóvel e acessibilidade | 8, 12–15 | intermédio |
| Textos e conversão | 16–26 | o mais capaz (pede juízo) |
| Performance | 27–30 | intermédio |

Cada achado precisa de prova (captura, medição ou forma de reproduzir) e de `ficheiro:linha` antes de virar *issue*.

### Excluídas

- `leonxlnx/taste-skill` → `redesign-existing-projects`: descontinuada pelo autor.
- `leonxlnx/taste-skill` → `design-taste-frontend`: falhou a auditoria Gen Agent Trust Hub.
- `uxpilot-ai/frontend-design-skill` → `ui-design`: precisa de um serviço externo.
- `autonnel/autonnel-skills` → `landing-page-conversion-audit`: 170 mil instalações para 12 estrelas no GitHub, e falhou no Snyk.
