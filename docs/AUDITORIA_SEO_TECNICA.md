# Auditoria SEO técnica — gerador-rifas.onrender.com

Data: 2026-12-11. Ferramentas: claude-seo (sitemap_discovery, transport_check, parse_html, render_page), robots.txt ao vivo. Sem credenciais PSI/CrUX → Core Web Vitals não medido.

## Pontuação técnica: 86/100

| Categoria | Estado | Pontuação |
|-----------|--------|-----------|
| Crawlability | pass | 95/100 |
| Indexability | pass | 100/100 |
| Security | warn | 75/100 |
| URL Structure | pass | 100/100 |
| Mobile | pass | 90/100 |
| Core Web Vitals | não medido | — |
| Structured Data | pass | 90/100 |
| JS Rendering | warn | 70/100 |
| IndexNow | não medido | — |

## Findings

### Crawlability
robots.txt válido, `Allow: /`, allowlist sensata de `/api/`, `Disallow: /admin`, `/v/`, `/V/` (links de verificação QR, corretamente fora do índice). Sitemap declarado e encontrado, `urlset` válido, HTTP 200.

### Indexability
Canónico auto-referenciado, `meta robots: index,follow,max-image-preview:large`. hreflang: 22 línguas + `x-default`, conjunto idêntico em HTML bruto e DOM renderizado (sem conflito).

### Security (transport_check, 4 findings, 0 Critical/High)
- **Medium** — `www.gerador-rifas.onrender.com` falha o handshake TLS (certificado SAN `*.onrender.com` não cobre subdomínio de dois níveis). Não explorável, o site usa só o domínio ápice — sem necessidade de correção, só confirmar que nenhum link/canónico aponta para a forma www.
- **Low** — HSTS sem `includeSubDomains`/`preload` — intencional, política do projeto (AGENTS.md §4.2, `CABECALHOS_SEGURANCA`).
- **Low** — CSP `Report-Only` com `unsafe-inline` em script-src — também intencional (CSP nunca bloqueante, compatibilidade com scripts de anúncios).

### JS Rendering (render_page, `js_gap.significant: true`)
HTML bruto: 332 palavras, 15 links. Renderizado: 595 palavras, 28 links. 62% das palavras visíveis e 50% dos links só aparecem depois do JS correr (a lista de guias "Como fazer" é injetada por CSR). Título, canónico e meta-robots idênticos bruto vs. renderizado — sem risco de conflito. O `<noscript>` só mostra texto de aviso, não um *fallback* de conteúdo real.

**Risco:** os 14 links internos extra (guias) ficam invisíveis ao Googlebot se este saltar a renderização sob carga. Confirmar na Search Console a indexação das 13 páginas de guias ligadas da home.

### Structured Data
3 blocos JSON-LD válidos: `WebApplication` (`offers.price: "0"`, `inLanguage` com 22 códigos), `Organization` (`@id`, founder, contactPoint), `WebSite`. Todos os tipos ACTIVE, nenhum tipo descontinuado. Falta `BreadcrumbList` nas páginas `/como-fazer-...` — oportunidade, não erro.

**Validação detalhada (seo-schema):**

| Schema | Formato | Estado | Observações |
|--------|---------|--------|-------------|
| WebApplication | JSON-LD | ✅ | `offers.price:"0"`, `inLanguage` 22 códigos, URLs absolutos |
| Organization | JSON-LD | ✅ | `@id` presente (ligação de entidade); só 1 `sameAs` (repo GitHub da app Windows) |
| WebSite | JSON-LD | ✅ | Mínimo mas válido (sem `potentialAction`, correto — sem pesquisa no site) |

Sem Microdata, sem RDFa. Os 3 blocos têm `@context` + `@type`, JSON válido, sem texto placeholder, sem tipos descontinuados (sem HowTo/FAQPage/ClaimReview). Nenhuma correção de validação necessária.

## Critical Issues
Nenhum.

## High Priority (1 semana)
Nenhum.

## Medium Priority (1 mês)
- Gap de renderização JS: 62% das palavras e metade dos links internos só existem pós-render. Confirmar na GSC que a fila de renderização do Googlebot não atrasa a indexação das 13 páginas de guias.

## Low Priority (backlog)
- Adicionar `BreadcrumbList` JSON-LD nas páginas `/como-fazer-*`.
- Discrepância TLS em `www.gerador-rifas.onrender.com`: só cosmético, confirmar que nenhuma ligação/partilha usa essa forma de domínio.

---

## Auditoria claude-seo-ai (full) — Search SEO + AI Visibility

Executada via `claude-seo-ai:audit` (orquestrador + 4 agentes especializados), 12 páginas amostradas (home + 11 variantes de língua). Resultados completos em `C:\Users\Utilizador\.claude\plugins\data\claude-seo-ai-claude-seo-ai\runs\gerador-rifas.onrender.com\2026-12-11T08-10-31Z\report.md`.

**Pontuações:**
- **Search SEO: 45,9/100 (F\*, provisório — só 39% de cobertura)** — várias categorias (Indexability, CWV, Rendering, Images, Sitemaps) ficaram "sem findings" (não medidas), não "fail" a sério.
- **AI Visibility: 82,6/100 (B, 66% de cobertura)** — citável por IA, mas o ranking clássico fraco limita o alcance.

**Ações prioritárias (impacto ÷ esforço):**
1. `M10.contextual.too_few_inbody_links` (/, /pt-br, /en +9) — ligar do corpo do texto às páginas referenciadas, com texto de âncora que nomeia o destino.
2. `M10.anchor.generic_text` (/de, /nl) — substituir âncoras genéricas por texto que descreve o destino.
3. `M7.title.duplicate_across_urls` — títulos duplicados entre URLs.
4. `M7.title.length_out_of_band` (/fr) — encurtar título para ~50-60 caracteres.
5-6. `M10.semantic.missing_main` / `M7c.landmark.no_main` (todas as 12 páginas) — envolver o conteúdo principal em `<main>`.
7. `M10.orphan.no_incoming_links` (11 páginas de língua) — **ressalva:** o próprio agente técnico assinalou este veredito como pouco fiável com este orçamento de crawl (só 12 de 575 URLs do sitemap foram rastreados); as páginas de língua provavelmente estão ligadas por um seletor de idioma que o crawl pequeno não captou. Não agir sem um rerun com orçamento maior.
8. `M5.jsonld.graph_unlinked_entities` (**auto**) — adicionar `@id` + `publisher`/`isPartOf` a ligar WebApplication/WebSite ao nó Organization.
9. `M6.page.no_primary_entity` — adicionar `mainEntityOfPage`.
10-11. `M6`/`M16` sameAs do fundador fraco — precisa de confirmação do utilizador (URL de perfil), nunca inventar.
12. `M5.jsonld.offer_missing_recommended` (**auto**) — adicionar `availability`/`url` ao nó Offer.
13-14. Identidade do fundador pouco verificável; sem link visível de política de privacidade na home (a confirmar, pode estar no footer fora do snapshot).
15. `M21.agents_md.missing` — só publicar `/agents.md` se existirem instruções reais para agentes.

**Outro finding do agente técnico:** `M17.sitemap.lastmod_identical` — 575 URLs no sitemap mas só 4 valores de `<lastmod>` distintos (datas de deploy, não de alteração real por página). Severidade baixa, mas reduz a utilidade do hint para o Googlebot.

---

## Brief de conteúdo — "gerador de rifas" (homepage, modo melhoria)

Pesquisa de concorrência: visu.network (gerador de bilhetes numerados, grátis, templates fixos — concorrente direto mais forte, 30/40), Canva (galeria de modelos, sem numeração automática, 27/40), Jotform (criador de tickets genérico, requer conta, 25/40).

**Gaps identificados:**
- Nenhum concorrente permite importar o modelo Canva do próprio utilizador e numerá-lo automaticamente — diferenciador único deste site, mas não destacado logo no topo da home.
- Home tem só ~267 palavras no HTML bruto (595 pós-render) vs. ~950 da VISU; sem bloco de FAQ visível.
- Sem aviso visível sobre autorização legal para rifas (a VISU cita a Lei das Contravenções Penais); mercado português/brasileiro procura esta reassurance.
- Sem bloco de confiança explícito ("sem conta, sem marca de água, até 30 000 bilhetes") logo no topo.

**Esboço recomendado para a home:**
- Manter H1 "Gerador de Rifas" e intro atual.
- Reforçar "Como funciona": expandir cada dos 4 passos para 2-3 frases.
- Nova secção: "Porque usar o seu próprio modelo do Canva" (~120 palavras) — diferenciador único.
- Nova secção: "Precisa de autorização?" (~100 palavras) — link para `/como-fazer`.
- Nova secção: FAQ visível no HTML (5-6 perguntas, nunca escondida só por JS) — "É mesmo grátis?", "Preciso de conta?", "Quantos bilhetes posso gerar?", "Posso usar o meu próprio modelo?", "Os números podem ter cor ou QR code?", "Como numero por série?".

**Meta tags sugeridas:**
- Título: "Gerador de Rifas: bilhetes numerados em PDF do seu Canva" (58 carateres)
- Descrição: "Crie bilhetes de rifa numerados a partir do seu modelo do Canva ou da galeria. Grátis, sem conta, sem limite de modelo. Pré-visualize e descarregue." (148 carateres)

**Links internos a reforçar:** `/como-fazer`, `/como-numerar-bilhetes-de-rifa`, `/sorteio-de-rifa-verificavel`, `/quantos-bilhetes-de-rifa-fazer`.

---

## Qualidade de conteúdo e E-E-A-T — homepage

**Pontuação: 46/100.** Readiness para citação por IA: 45/100.

**Teste Who/How/Why (Google):**
- **Who:** schema `Organization` nomeia "Gerador de Rifas" + fundador "André Nogueira" + email de contacto — presente mas fraco. Sem bio, sem credenciais, sem link para perfil verificável (já assinalado: `M16.author.founder_identity_thin`, `M6.person.no_wikidata_link`).
- **How:** não divulgado. A página não diz que o template Canva nunca é guardado no servidor (facto de confiança real, já na arquitetura do projeto), nem explica como a numeração/geração de PDF funciona além da lista "Como funciona".
- **Why:** passa — lê-se como ferramenta genuína para um problema real, não conteúdo feito para atrair cliques. Sem marcadores de IA de baixa qualidade (fraseado genérico, estrutura repetitiva).

| Fator | Pontos | Sinais |
|---|---|---|
| Experience | 10/20 | "Como funciona" documenta o uso real (positivo), mas sem casos de estudo, sem antes/depois, zero imagens no HTML bruto (`images: []`). |
| Expertise | 10/25 | Fundador nomeado mas sem credenciais, sem página de bio, sem percurso profissional mostrado. |
| Authoritativeness | 8/25 | Único `sameAs` aponta para um repositório de notas de lançamento, não um perfil (`M16.org.single_weak_sameas`); sem citações externas nem menções de marca. |
| Trustworthiness | 18/30 | HTTPS ✅, email de contacto no schema ✅, sem link visível de privacidade/termos nas 15 âncoras capturadas na home (`M16.transparency.no_visible_policy_link_on_homepage` — pode estar no footer fora do snapshot, a confirmar); sem datas (aceitável, página WebApplication). |

**Problemas encontrados:**
1. Contagem de palavras no HTML bruto: 267 (mínimo orientativo para homepage: 500) — a lista "Como funciona" só existe pós-render JS (mesmo gap já registado na secção técnica).
2. Zero imagens na home — nada mostra visualmente uma folha de bilhetes numerados gerada.
3. Texto escondido: limpo. 86 carateres, 100% de um `<noscript>` legítimo ("precisa de JavaScript"), 0 de fontes suspeitas (`aria-hidden`, `inline_style`, `sr_only_class`). Não é sinal de spam.
4. Falta divulgar o facto de que o template nunca é guardado — ativo de confiança real não comunicado.
5. Identidade do fundador/Organização fraca (já registado nesta auditoria: `M16.author.founder_identity_thin`, `M16.org.single_weak_sameas`, `M6.person.no_wikidata_link`).

**Recomendações:**
1. Acrescentar 1-2 capturas reais de uma folha de bilhetes gerada, com `alt` descritivo.
2. Tornar visível que "nada do que carrega é guardado" — ganho barato de confiança, só repete o que o código já faz.
3. Mover a lista "Como funciona" para HTML servido pelo servidor (resolve défice de palavras e de citabilidade por IA ao mesmo tempo).
4. Se o utilizador fornecer um URL de perfil real, adicionar `sameAs` ao `Person` do fundador e trocar o `Organization.sameAs` — nunca inventar.
5. Confirmar que existe link de privacidade/termos a 1 clique da home (pode já existir no footer, fora deste snapshot).

---

## Acessibilidade (WCAG 2.2) — auditoria estática parcial

**Bloqueio:** sem ligação à extensão Claude in Chrome (não instalada/sem sessão) — impossível correr as camadas 2-5 (teclado, leitor de ecrã, contraste real, fluxo do formulário) contra a app real. Só análise estática do HTML já recolhido nesta sessão.

**Confirmado estaticamente:**
| Verificação | Resultado |
|---|---|
| `<html lang>` | `lang="pt"` presente — ok |
| `<meta viewport>` | presente, `width=device-width, initial-scale=1.0, viewport-fit=cover` — ok |
| `color-scheme` | `light dark` — respeita tema do sistema |
| Imagens / `alt` | **zero `<img>` em todas as 12 páginas amostradas** — problema #2 do top-10 (alt em falta) não se aplica, nada para legendar |
| Hierarquia de headings | H1→H2 na casca estática, sem saltos — mas só cobre a casca; a app real (upload, pré-visualização, gerar) é só JS e invisível a esta verificação |
| Landmarks (`<header>`, `<nav>`, `<main>`, `<footer>`) | **sem landmark `<main>` em nenhuma página amostrada** — já registado nesta auditoria (`M7c.landmark.no_main`, `M10.semantic.missing_main`) |
| Links vazios | 15 links internos de navegação, todos com texto real — sem problema na casca estática |
| Texto escondido | 86 carateres, 100% `<noscript>` legítimo — não é abuso de ARIA/visibilidade |

**Não verificável sem browser ao vivo:**
- Navegação por teclado no fluxo real do gerador (upload, dígitos, pré-visualização, gerar, cancelar, descarregar)
- Ordem e visibilidade do foco na app renderizada por JS
- Anúncio por leitor de ecrã do controlo de upload, progresso, mensagens de erro
- Contraste real do texto/UI renderizado
- Tamanho dos alvos táteis (mínimo 24×24px) nos controlos reais
- `prefers-reduced-motion`, tooltips dispensáveis, focus trap em modais

**Recomendação:** instalar/ligar a extensão Claude in Chrome (mesma conta) e correr novamente para cobrir as camadas 2-5; entretanto, corrigir o `<main>` em falta (correção estrutural de uma linha, já no backlog desta auditoria).

---

## Auditoria SEO geral (marketing:seo-audit) — pesquisa de palavras-chave, gaps e concorrência

**Resumo:** fundação técnica forte (sitemap, hreflang, schema limpos; sem crawl/security crítico) mas conteúdo e sinais de confiança fracos. Avaliação: **precisa de trabalho**.

### Oportunidades de palavra-chave (resumo, sem dados de volume — nenhuma ferramenta SEO ligada)

| Palavra-chave | Dificuldade | Oportunidade | Intenção | Tipo de conteúdo |
|---|---|---|---|---|
| gerador de rifas | moderada | alta | transacional | landing page (existe) |
| como fazer rifa online | fácil | alta | informacional | guia (existe) |
| numerar bilhetes de rifa | fácil | alta | informacional | guia (existe) |
| modelo de rifa canva | moderada | média | comercial | novo guia |
| sorteio de rifa online verificável | fácil | alta | informacional | guia (existe) |
| autorização para rifa câmara municipal | fácil | alta | informacional | FAQ/guia dedicado (falta) |
| controlo de vendas de rifa | moderada | média | transacional | nova página (feature existe, sem página) |
| rifa com qr code | moderada | média | comercial | novo guia (feature existe, sem página) |
| numbered raffle tickets pdf (EN) | moderada | alta | transacional | novo guia EN |
| vale/etiqueta numerada para festa | fácil | baixa | transacional | 2 páginas novas (features existem, sem página) |

### Lacunas de conteúdo prioritárias
1. **"Preciso de autorização?"** — hoje só 1 frase no passo 1 de um guia; devia ser FAQ visível. Prioridade alta, esforço mínimo.
2. **Controlo de vendas (CSV)** — feature `controlo.py` sem página própria. Prioridade média.
3. **QR por bilhete** — feature `qr.py` sem página própria. Prioridade média.
4. **Cluster de guias em inglês** — `/en` só tem homepage, sem os ~8 guias que o pt tem. Prioridade alta, esforço substancial.
5. **Vales e etiquetas** — `vales.py`/`etiquetas.py` sem páginas SEO. Prioridade baixa.

### Comparação com concorrentes
| Dimensão | gerador-rifas | visu.network | Canva |
|---|---|---|---|
| Profundidade de conteúdo | fraca (267 palavras na home) | melhor (FAQ visível) | forte (galeria) |
| Base técnica | forte | desconhecida | forte |
| Autoridade/backlinks | não medido | não medido | muito forte |
| **Vencedor** | base técnica | completude de conteúdo/confiança | escala/autoridade |

### Plano de ação
**Esta semana:** `<main>` landmark (já no backlog); FAQ "autorização" visível na home; 1 screenshot real com `alt`.
**Este trimestre:** cluster de guias em inglês; páginas para QR/controlo/vales/etiquetas; mover "Como funciona" para HTML renderizado no servidor; reforçar identidade do fundador (bio + `sameAs` real).

---

## Web Interface Guidelines (web-design-guidelines) — 47 ficheiros `.tsx` não-teste

`src/web/frontend/src/graficos.tsx:554` — `rotuloDia` monta data com slicing de string, não `Intl.DateTimeFormat`.

`src/web/frontend/src/Vales.tsx:132` — `<img>` de pré-visualização sem `width`/`height` → layout shift.
`src/web/frontend/src/Vales.tsx:113` — input nome da organização sem `autoComplete="organization"`.

`src/web/frontend/src/Galeria.tsx:156` — `<img>` pré-visualização sem `width`/`height`.
`src/web/frontend/src/Galeria.tsx:175` — input nome da organização sem `autoComplete="organization"`.

`src/web/frontend/src/Etiquetas.tsx:171` — `<img>` pré-visualização sem `width`/`height`.

`src/web/frontend/src/Precario.tsx:721` — `<img>` foto do artigo sem `width`/`height`.
`src/web/frontend/src/Precario.tsx:1006` — `<img>` pré-visualização principal sem `width`/`height`.

`src/web/frontend/src/CoresELogo.tsx:75` — `<img>` do logótipo sem `width`/`height`.

`src/web/frontend/src/Gerador.tsx:359` — `<img>` de fallback do visor sem `width`/`height`.
`src/web/frontend/src/Gerador.tsx:116-228` — "Limpar tudo" apaga sessão no servidor sem confirmação (sem `window.confirm`), ao contrário de outros fluxos destrutivos no projeto (`AdminComentarios.tsx` usa `window.confirm`).

`src/web/frontend/src/paginas.tsx:86` — `<img>` do tutorial só define `width` via `style` inline, nunca `height`.

**Sem problemas:** dialogos, MarcaPropria, Sorteio, PaginaTexto, main, Changelog, AdminSeo, Editor, SeletorData, Donativo, Partilhar, Problema, Comentarios, AdminRelatorio, AdminEvolucao, AdminQuotas, AdminComentarios, AdminObjetivos, AdminAuditoria, Admin, AdminCopia, Convite, rota, sessao, Anuncio, CriarCombo, SeletorDesenho, NaoEncontrada, IconesArtigo, Guia, cartoes, i18n, Glossario, IndiceGuias, Calculadora, App, Cabecalho, Faq, icones, AdminErros.

**Não verificado:** CSS/SCSS (`transition: all`/`outline: none`, fora do âmbito), `aria-hidden` interno do componente `Icone`, contagem de linhas das tabelas admin (virtualização >50 itens).

---

## Crítica de design (design:design-critique) — homepage/gerador, captura ao vivo

**Impressão geral:** tema festivo (verde-escuro/vermelho/dourado, risca de bombom, confetis) comunica propósito em 2s via 4 passos numerados. Maior oportunidade: semântica de cor invertida entre ação primária e destrutiva.

### Usabilidade
| Achado | Severidade | Recomendação |
|---|---|---|
| `Gerar PDFs` usa vermelho/maroon (cor de perigo) sem estado desativado visível, sem ficheiros escolhidos | Crítico | Mudar para cor de destaque não-vermelha; aplicar `disabled` visível até template+algarismos prontos |
| `Limpar tudo` (ação destrutiva real) é visualmente neutro | Moderado | Reservar vermelho/aviso só para ações destrutivas; destacar mais `Limpar tudo`, não menos |
| 4 badges numerados (1-4) com cores arbitrárias (rosa/verde/laranja/azul) sem significado | Menor | Cor única de progresso ou codificar por estado real |

### Hierarquia visual
- Risca de bombom repetida 4x como divisor de secção cria ruído e evoca fita de perigo numa secção neutra.
- Contador "1000 números · 4 PDF(s) · 1000 páginas" dá bom feedback vivo; CTA vermelho compete mal com a hierarquia.

### Consistência
- Cor dos botões (`Gerar PDFs` vermelho vs `Limpar tudo` neutro) inverte convenção (vermelho devia ser só para destrutivo).
- Ícone sparkle decorativo em `Gerar PDFs` sem ligação clara à ação.

### Acessibilidade
- Contraste não medido manualmente aqui; projeto já corre `pnpm e2e -g contraste` (WCAG AA, 14 temas) — risco baixo por verificação automática existente.
- Alvos táteis (swatch de cor, badges) parecem pequenos (~24px), não medidos exatamente.

### Pontos fortes
- Fluxo de 4 passos claro, feedback em tempo real do total de números/PDFs/páginas.
- Lista de guias "Como fazer uma rifa" completa e bem linkada.

### Recomendações prioritárias
1. Corrigir semântica de cor: `Gerar PDFs` não-vermelho, vermelho reservado para `Limpar tudo`.
2. Estado desativado visível em `Gerar PDFs` sem ficheiros carregados.
3. Reduzir repetição da risca de bombom entre secções.
