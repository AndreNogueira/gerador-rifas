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

## Mais 50 skills: segurança, qualidade, línguas e crescimento (2026-12-22)

Continuação da lista de cima (31 a 80), sem repetir as que já lá estão nem as de SEO. As páginas foram lidas no [skills.sh](https://www.skills.sh/) nesta data, mas **nenhuma destas 50 foi instalada nem testada aqui**. A coluna «Snyk» tem o mesmo significado (✅ passou, ⚠️ aviso, ❌ falhou).

| # | Repositório | Skill | Para que serve aqui | Snyk |
|---|---|---|---|---|
| | **Segurança e privacidade** | | | |
| 31 | `addyosmani/agent-skills` | `security-and-hardening` | endurecer uploads, API pública e painel `/admin` | ⚠️ |
| 32 | `openai/skills` | `security-best-practices` | regras de segurança por linguagem e *framework* (Python, FastAPI, React) | ⚠️ |
| 33 | `cloudflare/security-audit-skill` | `security-audit` | procurar falhas com prova e correção mínima; é só leitura do código | ❌ |
| 34 | `securityskills/skills` | `stride-threat-modeling` | mapear ameaças antes de haver contas e pagamento | ✅ |
| 35 | `superagent-ai/skills` | `ci-cd-security` | rever `ci.yml` e `deploy.yml` (permissões, *secrets*, tags das Actions) | ✅ |
| 36 | `superagent-ai/skills` | `skill-security` | verificar uma skill **antes** de a instalar; útil para esta própria lista | ⚠️ |
| 37 | `trailofbits/skills` | `supply-chain-risk-auditor` | risco das dependências npm e PyPI | ⚠️ |
| 38 | `github/awesome-copilot` | `gdpr-compliant` | RGPD: recolher e guardar menos (métricas, comentários, cópias) | ✅ |
| | **Backend, base de dados e operação** | | | |
| 39 | `fastapi/fastapi` | `fastapi` | boas práticas oficiais do FastAPI | ⚠️ |
| 40 | `wshobson/agents` | `python-performance-optimization` | medir CPU e memória do motor (512 MB, 0,1 CPU no Render) | ✅ |
| 41 | `wshobson/agents` | `async-python-patterns` | rotas, filas e *streaming* sem bloquear o servidor | ✅ |
| 42 | `wshobson/agents` | `error-handling-patterns` | falhas de rede e novas tentativas (#296, #297) | ✅ |
| 43 | `supabase/agent-skills` | `supabase-postgres-best-practices` | regras gerais de Postgres (ignorar as do Supabase) | ⚠️ |
| 44 | `neondatabase/agent-skills` | `neon-postgres-egress-optimizer` | gastar menos tráfego do Neon gratuito | ✅ |
| 45 | `addyosmani/agent-skills` | `api-and-interface-design` | evoluir a `/api/v1` sem partir quem já a usa | ✅ |
| 46 | `wshobson/agents` | `openapi-spec-generation` | documentação e exemplos do Swagger | ✅ |
| 47 | `github/awesome-copilot` | `multi-stage-dockerfile` | imagem Docker mais pequena e segura | ✅ |
| 48 | `addyosmani/agent-skills` | `observability-and-instrumentation` | o que medir no painel e nos alertas, sem dados pessoais | ✅ |
| | **Testes e qualidade** | | | |
| 49 | `mattpocock/skills` | `tdd` | escrever primeiro o teste que falha | ✅ |
| 50 | `wshobson/agents` | `python-testing-patterns` | *fixtures* e testes parametrizados em pytest | ✅ |
| 51 | `github/awesome-copilot` | `pytest-coverage` | encontrar linhas do `core` sem teste | ✅ |
| 52 | `antfu/skills` | `vitest` | testes do frontend | ✅ |
| 53 | `anthropics/skills` | `webapp-testing` | testar a app no browser com Playwright | ⚠️ |
| 54 | `addyosmani/agent-skills` | `code-review-and-quality` | revisão em cinco eixos antes do *merge* | ⚠️ |
| 55 | `openai/skills` | `gh-fix-ci` | diagnosticar um CI vermelho a partir dos registos | ⚠️ |
| 56 | `affaan-m/ecc` | `windows-desktop-e2e` | ideias para testar a app Windows (não cobre Tkinter diretamente) | ⚠️ |
| | **Frontend, acessibilidade e línguas** | | | |
| 57 | `antfu/skills` | `vite` | Vite 8 e divisão do *bundle* | ✅ |
| 58 | `vercel-labs/agent-skills` | `vercel-composition-patterns` | dividir componentes grandes (`Gerador.tsx`, `Precario.tsx`) | ✅ |
| 59 | `alinaqi/maggy` | `pwa-development` | uso sem rede e instalação no telemóvel | ✅ |
| 60 | `addyosmani/web-quality-skills` | `accessibility` | WCAG 2.2, teclado e leitor de ecrã | ⚠️ |
| 61 | `addyosmani/web-quality-skills` | `best-practices` | cabeçalhos, compatibilidade e erros na consola | ⚠️ |
| 62 | `sickn33/agentic-awesome-skills` | `i18n-localization` | textos esquecidos e chaves em falta nas 23 línguas | ✅ |
| | **Documentos, impressão e conteúdos** | | | |
| 63 | `anthropics/skills` | `canvas-design` | novos desenhos de rifa e cartazes em PDF | ✅ |
| 64 | `kajisho5/ffmpeg-skill` | `ffmpeg-skill` | cortar e comprimir os vídeos do tutorial | ⚠️ |
| 65 | `content-designer/ux-writing-skill` | `ux-writing` | mensagens de erro, botões e ajudas | ✅ |
| 66 | `addyosmani/agent-skills` | `documentation-and-adrs` | registar o porquê das decisões em `docs/` | ✅ |
| 67 | `riekelt/technical-writer` | `writing-changelogs` | changelog claro antes de o traduzir | ✅ |
| | **Utilizadores e experiências** | | | |
| 68 | `refoundai/lenny-skills` | `usability-testing` | ver cinco pessoas a criar uma rifa | ✅ |
| 69 | `uxpilot-ai/user-interview-skill` | `user-interview-guide` | guião de entrevista a escolas e associações | ⚠️ |
| 70 | `coreyhaines31/marketingskills` | `analytics` | que eventos medir, só com as métricas próprias | ⚠️ |
| 71 | `coreyhaines31/marketingskills` | `ab-testing` | saber se há visitas suficientes para um teste A/B | ⚠️ |
| | **Crescimento e receita** | | | |
| 72 | `coreyhaines31/marketingskills` | `marketing-plan` | plano a 12 meses, por fases | ⚠️ |
| 73 | `coreyhaines31/marketingskills` | `marketing-ideas` | ideias de baixo custo para escolher | ✅ |
| 74 | `coreyhaines31/marketingskills` | `launch` | lançamento público da 4.0.0 | ⚠️ |
| 75 | `coreyhaines31/marketingskills` | `community-marketing` | chegar a pais, escuteiros, bombeiros e paróquias | ⚠️ |
| 76 | `coreyhaines31/marketingskills` | `co-marketing` | parcerias com gráficas e associações | ⚠️ |
| 77 | `coreyhaines31/marketingskills` | `referrals` | convite a partir da página do QR e da assinatura no bilhete | ⚠️ |
| 78 | `coreyhaines31/marketingskills` | `competitor-profiling` | comparar com outros geradores de rifas | ⚠️ |
| 79 | `coreyhaines31/marketingskills` | `pricing` | preços, quando o serviço passar a ser pago | ⚠️ |
| 80 | `coreyhaines31/marketingskills` | `emails` | mensagens por email, só com autorização de quem as recebe | ✅ |

### Por onde começar

1. **Antes da 4.0.0:** 31 e 35 (segurança), 42 (falhas de rede) e 60 (acessibilidade).
2. **No lançamento:** 72 e 74, com o `product-marketing` (16) já feito.
3. **Antes de haver pagamentos:** 34, 38 e 79.

Instala-se como na lista anterior, uma ou duas de cada vez: muitas skills ativas ao mesmo tempo dão conselhos contraditórios.

### Cuidados

- **Mandam as regras do `AGENTS.md`:** nada de Tailwind, bibliotecas de i18n ou novas dependências só porque a skill as usa.
- **`analytics` e `ab-testing`:** sugerem ferramentas de terceiros. O Microsoft Clarity foi retirado por gravar visitas sem pedir consentimento (#324); usar só as métricas próprias.
- **`security-audit`:** falhou no Snyk e o motivo não foi investigado; ler o `SKILL.md` inteiro antes de a instalar.
- **`gdpr-compliant` e `stride-threat-modeling`:** ajudam na parte técnica, não substituem um jurista.

### Excluídas desta ronda

- `getsentry/skills` → `security-review`: falhou no Snyk e no Socket.
- `coreyhaines31/marketingskills` → `social`: falhou a auditoria Gen Agent Trust Hub.
- `coreyhaines31/marketingskills` → `directory-submissions` e `link-building`: falharam no Snyk.
- `anthropics/skills` → `pdf`: falhou no Snyk, e o motor de PDF deste projeto é próprio (`src/core`).
- `mattpocock/skills` → `diagnosing-bugs` e `improve-codebase-architecture`: falharam no Snyk.
- `neondatabase/agent-skills` → `neon-postgres`: falhou no Snyk.

## Mais 20 skills: revisão de código (2026-12-24)

Fonte: skills.sh, com o resultado do Snyk visto a 2026-12-24. Nenhuma foi instalada neste repositório.

| # | Repositório | Skill | Para que serve aqui | Snyk |
|---|---|---|---|---|
| | **Revisão geral** | | | |
| 81 | `mattpocock/skills` | `code-review` | rever uma alteração contra as regras do repositório e contra a issue | ⚠️ |
| 82 | `getsentry/skills` | `find-bugs` | procurar bugs e falhas de segurança nas alterações do ramo | ✅ |
| 83 | `sanyuan0704/sanyuan-skills` | `code-review-expert` | revisão por gravidade: desenho, segurança e código morto | ✅ |
| 84 | `awesome-skills/code-review-skill` | `code-review-skill` | guias de revisão por linguagem (Python, React, TypeScript) | ✅ |
| 85 | `cursor/plugins` | `thermo-nuclear-code-quality-review` | revisão muito exigente da estrutura e da facilidade de manter | ✅ |
| 86 | `addyosmani/agent-skills` | `doubt-driven-development` | tentar desmentir cada conclusão antes de a aceitar | ⚠️ |
| 87 | `obra/superpowers` | `receiving-code-review` | confirmar cada comentário de revisão antes de o aplicar | ⚠️ |
| | **Python, FastAPI e Postgres** | | | |
| 88 | `existential-birds/beagle` | `fastapi-code-review` | rotas, validação e trabalho pesado em rotas `async` | ✅ |
| 89 | `existential-birds/beagle` | `review-python` | tipos, erros e exceções engolidas (no skills.sh ainda aparece como `python-code-review`) | ✅ |
| 90 | `existential-birds/beagle` | `pytest-code-review` | qualidade dos testes, *fixtures* e *mocks* | ✅ |
| 91 | `wshobson/agents` | `python-anti-patterns` | lista de más práticas em Python | ✅ |
| 92 | `github/awesome-copilot` | `postgresql-code-review` | consultas, índices e tipos do Postgres | ✅ |
| | **React e TypeScript** | | | |
| 93 | `dotneet/claude-code-marketplace` | `typescript-react-reviewer` | efeitos, estado e tipos no React 19 (repositório pequeno) | ✅ |
| 94 | `giuseppe-trisciuoglio/developer-kit` | `react-code-review` | componentes, *hooks*, acessibilidade e desempenho | ✅ |
| | **Segurança** | | | |
| 95 | `trailofbits/skills` | `differential-review` | segurança de uma alteração, com o histórico do código | ⚠️ |
| 96 | `trailofbits/skills` | `variant-analysis` | a partir de um bug, procurar outros iguais | ✅ |
| 97 | `trailofbits/skills` | `fp-check` | decidir se um achado é real ou falso alarme | ⚠️ |
| 98 | `trailofbits/skills` | `sharp-edges` | API e configurações fáceis de usar mal (aviso no Socket) | ✅ |
| | **Simplificar** | | | |
| 99 | `addyosmani/agent-skills` | `code-simplification` | simplificar sem mudar o que o código faz | ✅ |
| 100 | `cursor/plugins` | `deslop` | retirar comentários e defesas inúteis | ✅ |

### O que encontraram

Leu-se o `SKILL.md` de cada uma e aplicaram-se em conjunto à `release/4.0.0`, numa só revisão, sem as instalar nem correr os seus scripts.
Só se abriu issue do que se confirmou, quase sempre a reproduzir o problema:

| Issue | Problema |
|---|---|
| #420 | Pedidos com séries: o motor não se recicla e o painel conta números a menos |
| #421 | Base de dados em baixo: a mensagem culpa a memória do motor, em português |
| #422 | `/editor`: uma ligação partilhada recusada dá erro 500 |
| #423 | Calendário: data de amanhã à noite e dias repetidos |
| #424 | Calculadora: percentagem acima de 100 e formato do dinheiro |
| #425 | Folha de controlo: nomes noutros alfabetos saem com «?» |
| #426 | Cartaz: título ilegível com cores próprias |
| #427 | Painel: os cartazes não aparecem |
| #428 | «Os meus guardados» no Windows: perda de dados e falha escondida |
| #429 | Dados estruturados no glossário e no changelog (veio do relatório do Ahrefs) |

**O que ficou por ler:** a revisão deu prioridade ao código novo da 4.0.0. Não cobriu por inteiro o motor (`motor.py`, `pdftexto.py`), o preçário, a galeria, o SEO,
os relatórios, os ecrãs do painel nem a interface da app Windows.

### Por onde começar com estas

1. **Primeiro o que já vem com o Claude Code:** `/code-review`, `/security-review` e `/simplify`.
2. **Se for para instalar três:** 82 (bugs), 88 (FastAPI) e 96 (bugs repetidos).
3. **Não instalar as 20:** muitas repetem-se e algumas dão conselhos contrários ao `AGENTS.md`.

### Excluídas da revisão de código

Falharam no Snyk: `obra/superpowers` → `requesting-code-review`, `google-gemini/gemini-cli` → `code-reviewer`, `millionco/react-doctor` → `react-doctor` e
`coderabbitai/skills` → `code-review`.

## Mais 6 skills: uso real, línguas e vídeo (2026-12-25)

Fonte: [skills.sh](https://www.skills.sh/), com o resultado do Snyk visto a 2026-12-25.

| # | Repositório | Skill | Para que serve aqui | Snyk (2026-12-25) |
|---|---|---|---|---|
| | **Uso real e línguas** | | | |
| 101 | `petrkindlmann/qa-skills` | `exploratory-testing` | usar o site como uma pessoa, à procura de falhas | ✅ |
| 102 | `formatjs/formatjs` | `localization-review` | rever traduções, só leitura | ✅ |
| | **Vídeo** | | | |
| 103 | `yaxeen/storytelling-skills` | `long-form-youtube` | guião de vídeos longos | ✅ |
| 104 | `yaxeen/storytelling-skills` | `retention-audit` | onde as pessoas desistem do vídeo (só depois de publicar) | ✅ |
| 105 | `affaan-m/ecc` | `video-editing` | montagem de gravações | ✅ |
| 106 | `kostja94/marketing-skills` | `youtube-seo` | título, descrição e capítulos (no repositório está em `skills/platforms/youtube`) | ✅ |

Três das listas de cima, vistas outra vez na mesma data, não mudaram: 14 `break-ui` ✅, 31 `security-and-hardening` ⚠️ e 60 `accessibility` ⚠️.

### O que se leu antes de instalar

| Skill | Conclusão |
|---|---|
| 14, 31, 60, 101 a 104 e 106 | só texto e exemplos, sem scripts: podem instalar-se |
| 105 `video-editing` | **não instalar**: pede a chave `ELEVENLABS_API_KEY`, envia texto para a ElevenLabs e a fal.ai, e traz instaladores Lua que escrevem fora do projeto. Os comandos de FFmpeg servem para consulta |

As skills ficam em `.claude/skills`. O `.gitignore` já ignora a pasta `.claude/` toda (a primeira regra é `/*`), tal como o `skills-lock.json` que o instalador cria.

### O que encontraram

Correram-se cinco (14, 31, 60, 101 e 102) na `release/4.0.0`. As issues #524 a #532, #534 e #535 têm o que se reproduziu; o índice, com o que ficou por cobrir, é a #533.

### Excluídas desta ronda

- `remotion-dev/skills` → `remotion-best-practices`: falhou no Snyk.
- `openai/skills` → `speech` e `elevenlabs/skills` → `text-to-speech`: falharam no Snyk e dependem de serviços externos.
- `heygen-com/hyperframes` → `hyperframes`: tem aviso no Snyk e envia dados de utilização ao fabricante se não se recusar.
