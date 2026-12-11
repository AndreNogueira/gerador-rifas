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
