# Plano: próxima fase ("4.0" — landing, menu, navegação, cookies, calendário, etiquetas, blog, cartaz, 8 ideias, API v1) e correção de planos desatualizados

**Estado em 2026-12-04 (v3.104.0).** Este documento junta três coisas: (1) uma auditoria rápida — vários `docs/PLANO_*.md` e o `ROADMAP.md`
descrevem estado de 11-13/11-28, e o código já avançou muito mais; (2) a recomendação de qual é a "próxima versão major" real (o produto
não usa major do semver — fica sempre em `3.x.0` — mas há um salto de fase genuíno a decidir); (3) 8 ideias de funcionalidades novas,
fora do que já está nos outros planos, geradas com a lente JTBD/SCAMPER do `product-management:product-brainstorming`.

## 1. Auditoria: o que os planos dizem "por fazer" e já está feito

| Documento | Diz que falta | Estado real (verificado no código) |
|---|---|---|
| `PLANO_FEATURES.md` (snapshot 11-13) | D3 (API/lote para gráficas) "difícil, por fazer" | **Feito**: `api_v1.py`, `docs/API.md`, chaves por `chaves_api.py`. Só falta decidir preço/quota. |
| `PLANO_CONTEUDO_ADSENSE.md` §0 (11-28) | `/rifas-para-associacoes` "nunca foi reescrito" | **Feito no mesmo dia** (Changelog 3.98.0, 2026-11-28): guia reescrito com voz própria. |
| `PLANO_CONTEUDO_ADSENSE.md` #1, #2, #3 | FAQ, calculadora, glossário "a fazer" | **Feitos**: `/perguntas-frequentes` (3.102.0), `/calculadora-de-rifa` (3.101.0), `/glossario-de-rifas` (3.100.0). |
| `PLANO_MEMORIA.md` | Memória a crescer, recomenda `MALLOC_ARENA_MAX=2` como 1.º passo | **Já aplicado** (commit `9a387a8`, PR #171, 2026-12-04, mesmo dia). **Em atraso (era para 2026-12-11, hoje é 2026-12-12):** reler a tabela `sistema` para confirmar que o mínimo diário deixou de subir — é preciso ~1 semana de dados pós-fix. |
| `PLANO_PTBR.md` | pt-BR "por decidir" | **Feito**: `core/ptbr.py`, rotas `/pt-br/…`, `pt_br.py` em `idiomas/`. 23.ª língua ativa. |
| `PLANO_PRECARIO.md` | preçário "proposta, 9 fases" | **Feito** (`CLAUDE.md` descreve-o como funcionalidade viva, com vales e etiquetas incluídos). |
| `CRESCIMENTO.md` item "ligação na página de verificação do QR" | "falta 1 PR" | **Confirmado em falta**: `rotas_verificar.py` não tem nenhuma ligação ao site na página `/v/<código>`. Continua válido. |
| `CRESCIMENTO.md` item "assinatura opcional no bilhete" | "falta 1 PR" | **Confirmado em falta**: não há nenhuma opção desse tipo em `motor.py`/`pedido.py`. Continua válido. |
| Guiões do `youtube-shorts/` | "24 modelos", "22 línguas" | **Errado**: `core/galeria.py` tem `assert len(POR_ID) == len(DESENHOS) == 25`; línguas ativas em `core/idiomas/` = 23 (ver plano de execução do YouTube). |

**Ação imediata recomendada (XS, sem decisão do dono):** atualizar `ROADMAP.md` e `PLANO_FEATURES.md` para remover os itens já feitos (D3, M9, pt-BR,
preçário) e manter só o que falta de verdade. Um `ROADMAP.md` atualizado é, já por si, o primeiro passo desta fase.

## 2. O que falta de verdade (depois da auditoria)

- **F8** — confirmar proxy/anti-sono no Render (XS, precisa de 30 min sem visitas; `docs/ONLINE.md`).
- **CRESCIMENTO**: ligação no `/v/<código>` + assinatura opcional no bilhete (2× S, cada uma com 23 traduções).
- **Revisão nativa das traduções `web_*`** (contínuo).
- **Cartaz da festa** (`PLANO_CARTAZ.md`): **totalmente especificado, D1–D6 ainda por aprovar pelo dono**, reaproveita quase tudo do preçário.
  É a funcionalidade de produto mais barata e pronta a avançar hoje.
- **Conteúdo AdSense restante** (`PLANO_CONTEUDO_ADSENSE.md`): #4 exemplo resolvido, #5 comparação com outras angariações, #6 checklist PDF,
  #7 guias por público que faltam (misericórdias, IPSS, juntas de freguesia), #8 infográfico do sorteio verificável.
- **Monitorização do `MALLOC_ARENA_MAX=2`**: reler `sistema` ~2026-12-11.
- **D1 (contas) e D2 (packs Stripe)**: ver secção 3 — é o candidato a "próxima major".

## 3. Qual é a "próxima major" (revisto em 2026-12-12 — decisão do dono)

O projeto não salta de major no semver (fica sempre `3.x.0`); "major" aqui só pode significar **o próximo salto de fase genuíno**.
**A "4.0" já não é a monetização** — o dono decidiu (2026-12-12) que o próximo salto é o conjunto de funcionalidades da secção 6
(landing, menu, navegação unificada, cookies, calendário, etiquetas numeradas, blog, cartaz da festa, as 8 ideias da secção 4, as
melhorias da API v1 da secção 5). A monetização (D1 contas + D2 packs pré-pagos, `PLANO_PRODUTO.md` §4) fica **fora de 4.0**, por
decidir depois — não se perde, só deixa de ser "a próxima" por agora.

**Conflito herdado da versão anterior deste documento, ainda válido:** os guiões de vídeo do YouTube (ver `youtube-shorts/
PLANO_EXECUCAO.md`) prometiam "sem registo, sem pagar, sem anúncios a sério", o que já não dependia da secção 4.0 original. Sem
mudança aqui — continua a aplicar-se quando a monetização avançar, mais tarde.

**Conflito a resolver antes de publicar material promocional evergreen (inclui os vídeos do YouTube, ver `youtube-shorts/PLANO_EXECUCAO.md`):**
os guiões de vídeo e o próprio produto hoje prometem "sem registo, sem pagar, sem anúncios a sério" — e a fase de monetização muda isso.
Duas saídas:
1. Publicar os vídeos **agora**, só com as afirmações que resistem à fase 1 de `PLANO_PRODUTO.md` (packs pré-pagos SEM conta — "sem
   registo" continua verdade; só deixa de ser "tudo grátis sem limites").
2. Esperar pela decisão de monetização antes de gravar qualquer vídeo evergreen.
Recomendo (1): os packs pré-pagos (fase 1) preservam "sem conta"; só a fase 2 (contas, D1) quebra essa promessa, e essa é a mais distante.

## 4. Oito ideias novas (fora do que já está nos outros planos)

Geradas com a lente **JTBD** ("quando organizo uma rifa, quero correr o ciclo completo sem perder confiança nem tempo de voluntários") e
**SCAMPER** (combinar, eliminar, adaptar) sobre o que já existe (sorteio verificável, QR, galeria, controlo de vendas, API), para diferenciar
de concorrentes que vendem números online (Funraise, RallyUp) — este produto é **impressão + privacidade**, não venda online.

| # | Ideia | Porquê diferencia | Tam. |
|---|---|---|---|
| 1 | **Reconciliação de vendas em numerário**: o vendedor introduz quanto dinheiro entregou vs. bilhetes vendidos (a partir da folha de controlo já exportada); a ferramenta calcula a diferença. | Funraise/RallyUp tratam de dinheiro *online*; isto resolve a dor real do tesoureiro de uma rifa **física** (reconciliar numerário), que nenhum concorrente cobre. | M |
| 2 | **Estimativa de folhas/papel antes de gerar** ("este lote vai usar ≈ X folhas A4"): no resumo, antes do PDF. | Ajuda o orçamento de impressão de uma comissão de festas; zero concorrência faz isto. | S |
| 3 | **Checklist da licença integrado no fluxo** (não só na página do guia): um aviso contextual no 1.º passo do gerador, "confirmou a licença na câmara?", sem guardar resposta. | Reforça a posição legal já assumida (`CLAUDE.md`: "a lei varia, nada se afirma") sem criar responsabilidade nova. | XS |
| 4 | **Cartão do vencedor** (depois do sorteio verificável): PDF com o prémio, o número sorteado e o QR de verificação, pronto para mostrar no palco/cerimónia. | Liga sorteio + QR + galeria, hoje três funcionalidades separadas; nenhum concorrente junta "sorteio verificável" a um cartão de apresentação do prémio. | S |
| 5 | **Rifa com vários prémios, sorteios independentes** (1.º, 2.º, 3.º prémio, cada um com a sua semente/verificação, sobre o mesmo lote de bilhetes). | O `core/sorteio.py` de hoje parece pensado para um sorteio por lote; isto é o padrão real de muitas rifas (vários prémios) e falta. | M |
| 6 | **Ficha de encomenda para a gráfica**: um PDF de 1 página com as especificações do lote (quantidade, tamanho, cor, acabamento sugerido) para entregar a uma gráfica local. | Ponte de baixo custo para o segmento que mais paga (D3/gráficas), sem precisar da API nem de parcerias ainda. | S |
| 7 | **Mensagem pronta para WhatsApp aos compradores**: a partir da folha de controlo (que já tem contacto), um botão gera o texto "o seu bilhete nº X está confirmado; o sorteio é às…", só no browser, sem backend nem dados novos guardados. | Fecha o ciclo comprador→sorteio sem violar "zero rastreio"; feature puramente de cliente. | S |
| 8 | **Ler o número sorteado em voz alta** (Web Speech API do browser, nas línguas já suportadas): um botão "ler em voz alta" no resultado do sorteio, útil em salões ruidosos (bombeiros, festas de escola). | Zero backend, zero dado novo; diferenciador de acessibilidade/experiência ao vivo que a concorrência não tem. | XS |

**Sugestão de ordem:** 2 e 8 são XS/S e isoladas (fazer já); 4 e 6 ligam funcionalidades existentes com esforço S; 1 e 5 são as de mais
valor mas tocam no `core` (precisam de testes antes/depois, regra do `CLAUDE.md`); 3 e 7 são quase grátis e reforçam posicionamento.

## 5. API pública v1 — melhorias sugeridas

Geradas ao construir `/agents.md` (instruções acionáveis para agentes autónomos usarem a API — `docs/AUDITORIA_SEO_TECNICA.md`
`M21.agents_md.missing`) a partir do que `docs/API.md`/`src/web/api_v1.py` já oferecem hoje. A maior fricção real, ao escrever
as instruções, foi perceber que **não há adesão self-service**: hoje só o dono cria chaves à mão (`POST /api/admin/chaves`).

| # | Ideia | Porquê | Tam. |
|---|---|---|---|
| 1 | **Adesão self-service** (pedir chave sem o dono intervir): formulário público → chave com quota pequena por omissão, ou pelo menos um pedido assíncrono que o dono aprova num clique no `/admin`. | É a maior fricção para um agente/integrador descobrir a API e começar a usá-la sozinho; hoje exige contacto humano. | M |
| 2 | **Endpoint de estado da chave** (`GET /api/v1/me` ou semelhante): quota diária restante, lotes ativos, janela de rate limit — hoje só o `/admin` vê isto, a própria chave não. | Um agente não consegue autorregular-se (parar antes do 429) sem saber o que já gastou. | S |
| 3 | **Cabeçalhos de limite de taxa** (`X-RateLimit-Remaining`, `X-RateLimit-Reset`) em cada resposta, não só ao bater no 429. | Convenção comum (GitHub/Stripe); deixa um agente recuar antes de falhar, não depois. | XS |
| 4 | **Callback/webhook no fim do lote** (`callback_url` opcional no `POST /batches`), em vez de só *polling*. | O fluxo de hoje (`GET` até `state=done`) desperdiça pedidos e atrasa integrações orientadas a eventos. | M |
| 5 | **Chave de idempotência** (`Idempotency-Key` no `POST /batches`): repetir o mesmo pedido após uma falha de rede não cria um lote duplicado. | Agentes retentam automaticamente; sem isto arriscam duplicar a quota gasta. | S |
| 6 | **Modo de validação sem custo** (`POST /batches?dry_run=1` ou endpoint próprio): valida os itens (datas, intervalos, limites) sem gastar quota nem ocupar uma vaga de lote. | Deixa um agente testar a forma do pedido antes de comprometer quota real — hoje só descobre erros depois de criar o lote. | S |
| 7 | **Vales e etiquetas pela API** (hoje só rifas numeradas; `core/vales.py`/`core/etiquetas.py` já existem para o site). | Mesma motivação do D3 original (gráficas/associações que automatizam): a API fica incompleta face ao que o site já oferece. | M |

**Sempre**: qualquer destas que avance segue a mesma regra de testes do `core`/`api_v1.py` (CLAUDE.md §4.1) — não precisa das 23
traduções (API é só em inglês) nem de vídeo/tutorial (não é funcionalidade de interface de utilizador).

## Sempre / Nunca

- **Sempre**: cada item novo (cartaz, ideias 1–8) segue a regra do `CLAUDE.md` — tutorial + vídeo pt/en + Changelog + 23 traduções antes de
  ser considerado "feito".
- **Nunca**: nenhuma funcionalidade nova guarda dados pessoais, IP ou texto de utilizador fora do que já está documentado em `docs/ADMIN.md`/
  `docs/OBSERVABILIDADE.md`; nenhuma afirmação legal nova sem "a lei varia, nada se afirma".

## 6. Plano 4.0 — execução em blocos (decidido em 2026-12-12, ramo `release/4.0.0`)

Este plano cobre tudo o que entra na "4.0": a lista pedida pelo dono (landing page, etiquetas numeradas com template próprio, nomes
de rotas internas em inglês, cookies para língua/tema/contraste, tutorial+ajuda unificados, menu superior a ocupar o cabeçalho
todo, calendário de atividades, admin paginado, emails/robôs/países, botão de voltar ao topo, blog) **mais** o que já estava
especificado noutros planos e ainda não feito — o Cartaz da Festa (secção 2 acima, `PLANO_CARTAZ.md`), as 8 ideias de produto
(secção 4) e as 7 melhorias da API v1 (secção 5) — e, como último bloco, uma auditoria a todos os documentos de planeamento do
projeto para unificar o que já está feito e produzir um documento novo só com o que ainda falta.

O trabalho é executável em blocos que sessões diferentes do Claude Code (incluindo a partir do telemóvel, via `claude.ai/code`)
podem pegar sem colidir, sempre a partir do ramo `release/4.0.0`, que só funde para `main` (e despoleta o deploy) no bloco final.

### Decisões já tomadas (perguntadas ao dono em 2026-12-12)

1. **Landing:** `/` passa a ser a landing page explicativa; o Gerador muda para outra rota (ex. `/criar`). 301 cuidadosos; sitemap/
   canonical atualizados no mesmo PR.
2. **Rotas internas em inglês:** só identificadores no código (constantes, nomes de ficheiros de rotas, variáveis tipo `d_tutorial`).
   **As URLs públicas pt-PT ficam exatamente como estão** — não tocar em `seo.ROTAS`, hreflang, sitemap nem nos slugs traduzidos.
3. **Robôs no email:** alargar a lista fechada em `web/metricas.py::nome_do_robo` (GPTBot, ClaudeBot, Bytespider, YandexBot,
   Amazonbot, meta-externalagent, …) — sem guardar User-Agent em bruto.
4. **Blog:** 23 línguas desde o início.

### Como escolher o modelo por bloco

Regra geral: **Sonnet** para trabalho mecânico/plumbing/frontend com padrão já existente a copiar (renomear, CRUD de UI, seguir
um pipeline já feito noutro sítio); **Opus** para blocos que tocam `core/` com lógica nova não trivial, decisões de arquitetura/SEO
com trade-offs, ou síntese/leitura crítica de muita informação (a auditoria final). Nenhum bloco precisa de Haiku (tudo aqui tem
consequência real: código em produção ou documentos de decisão) nem do nível `max`/`ultra` de review (reservados só se o dono
pedir explicitamente, por `CLAUDE.md`).

### B0 — Bloqueadores a resolver primeiro — **Modelo: Sonnet** (feito nesta sessão)

1. `AGENTS.md` §6 autorizava squash-merge direto para `main` por qualquer sessão — acrescentada nota temporária: base = `release/
   4.0.0`, nenhum PR para `main` exceto o PR final. Reverter no bloco final (B13).
2. `HANDOFF.md` está no `.gitignore` — uma sessão na nuvem nunca o vê. Progresso e próximos passos ficam na tabela abaixo e neste
   documento, ambos committed.
3. `pull_request.branches` em `.github/workflows/ci.yml` não tem filtro de ramo — já corre em PRs para `release/4.0.0`, nada a
   mudar.
4. **Ficheiros "hotspot"** (evitar conflitos entre sessões paralelas): `VERSAO` (`src/web/__init__.py`), os 22 ficheiros de
   `src/web/changelog/` + `src/web/CHANGELOG.md`, a contagem fixa de chaves em `test_i18n.py`/`test_web_api.py`,
   `servidor-falso.ts`, `seo.ROTAS`, `App.tsx`, `Cabecalho.ORDEM`/`SAI_PRIMEIRO`, `core/tutorial.py::FUNCIONALIDADES`,
   `core/idiomas/tutoriais.py`. **Importante (verificado em `tests/test_web_changelog.py`): nenhum bloco de feature toca em
   `VERSAO` nem nos changelogs.** `test_o_ficheiro_real_esta_bem_formado_e_a_1a_versao_e_a_do_servico` exige que a 1.ª entrada
   tenha `versao == VERSAO` **e** que todas as secções tenham itens não vazios — uma secção `## 4.0.0` vazia feita
   antecipadamente falharia logo este teste. `VERSAO` só passa a `4.0.0` no bloco final (B13), já com as entradas reais de tudo
   o que foi entregue, nas 22 línguas (`test_o_changelog_traduzido_tem_as_mesmas_versoes_seccoes_e_itens_que_o_portugues` exige
   contagens idênticas). Cada bloco reconta as chaves de i18n antes de abrir PR.
   **Substituído em 2026-12-19:** vale a regra do `AGENTS.md` §6: `VERSAO` já está em `4.0.0` e os itens novos entram na secção
   `## 4.0.0` que já existe, em todas as línguas; nos trabalhos em vários PRs, num só PR no fim (#459).
5. **Ambiente na nuvem é só Linux:** usar `sh scripts/verificar.sh`; não correm lá testes Windows, Nuitka, `teste_extras.py`,
   `fazer_videos_windows.py`. Cada bloco está marcado **web-ok** ou **local-only**.

### Ordem recomendada dos blocos

Cada bloco tem: ficheiros próprios, hotspots que toca, se é `web-ok`/`local-only`, obrigações do §4.4 do `AGENTS.md`
(tutorial+vídeo+changelog+Windows) ou justificação de isenção, comandos de verificação, modelo recomendado, e um prompt inicial
pronto a colar no telemóvel (ver template ao fundo).

#### B1 — Nomes de rotas internas em inglês — **Modelo: Sonnet**
Renomear identificadores no código (não URLs): funções/constantes em `src/web/rotas_*.py`, variáveis internas de `seo.py`,
`App.tsx`/`paginas.tsx`. Fazer primeiro para as páginas novas já nascerem com nomenclatura final. **Não tocar** em `/v/<código>`
nem em `/api/*`. Sem obrigação do §4.4 (não é funcionalidade visível nova).
- Depende de: B0. web-ok. Verificação: `uv run pytest`, `pnpm tipos`.

#### B2 — Admin: tabela paginada de registos diários — **Modelo: Sonnet**
`AdminEvolucao.tsx`/`Admin.tsx`, `admin.py`/`historico.py`. Tabela ordenada da mais recente para a mais antiga, paginada. Só
português, só admin — isento do §4.4. CRUD de UI sobre dados já existentes — Sonnet.
- Depende de: B0 (independente de B1). web-ok. Verificação: `pnpm teste`, `uv run pytest`.

#### B3 — Emails unificados + países corretos + robôs sem "outros" — **Modelo: Sonnet**
Um só gerador de HTML partilhado por `relatorio.py`/`relatorio_periodo.py` (hoje divergem); corrigir nomes de países
(`nomesDosPaises` do frontend ou equivalente server-side único); alargar a lista fechada em `metricas.py::nome_do_robo`. Teste
novo: as três cadências de email partilham as mesmas secções. Isento do §4.4 (emails internos).
- Depende de: B0. web-ok. Verificação: `uv run pytest` (inclui `test_web_observabilidade.py`).

#### B4 — Botão de voltar ao topo — **Modelo: Sonnet**
Componente novo no frontend, canto inferior direito, aparece ao fazer scroll. Justificar no PR a ausência de equivalente Windows
(não há scroll numa janela desktop com tudo visível) — cumpre §4.4 com essa justificação explícita, sem vídeo/tutorial novo.
- Depende de: B0 (independente dos outros). web-ok. Verificação: `pnpm teste`, `pnpm e2e -g topo` (novo teste e2e).

#### B5 — Menu + navegação (sequencial: B5a → B5b → B5c, mesmos hotspots)
**B5a — Unificar tutorial e ajuda — Modelo: Sonnet.** Fundir `/tutorial` e `AJUDA`/`rotas_ajuda.py` numa só secção coerente.
§4.4 completo (23 línguas, tutorial/vídeo já existem — atualizar). Reestruturação de conteúdo já existente — Sonnet.
**B5b — Landing page em `/` — Modelo: Opus.** Gerador muda para `/criar`; `/` fica com conteúdo explicativo + CTA; 301 de rotas
antigas; sitemap/canonical/IndexNow no mesmo PR. §4.4: tutorial, vídeo pt/en, changelog, parity Windows ou justificação. Decisão
de SEO com risco real (perder posição de `/` no Google) — merece Opus pela avaliação de trade-offs, não só execução.
**B5c — Menu superior full-width + hambúrguer por categorias — Modelo: Opus.** Grupos sugeridos (confirmar com o dono antes de
construir):
- **Criar** ▸ Rifas / Etiquetas / Vales / Preçário / Calendário
- **Aprender** ▸ Ajuda/Tutorial (fundido em B5a) / Blog / Guias / FAQ
- **Ferramentas** ▸ Sorteio / Calculadora
- Sobre / Comentários / Reportar / Donativo / Partilhar (como hoje)
- Língua / Visual / Tema à direita (como hoje)

Reescreve `Cabecalho.ORDEM`/`SAI_PRIMEIRO`/`ItemId`; `e2e/cabecalho.spec.ts` (10 línguas × 4 larguras) continua a passar. É
reestruturação de navegação existente, não funcionalidade nova isolada — risco de regressão em tudo o resto do site, decisão
de arquitetura de UI — Opus.
- Depende de: B1, B0. B5a antes de B5b antes de B5c (todos editam `Cabecalho.tsx`/`App.tsx`).
- Verificação: `pnpm e2e -g cabecalho`, `pnpm build`, `uv run pytest tests/test_funcionalidades.py tests/test_traducoes_paginas.py`.

#### B6 — Cookies para língua/tema/contraste + aviso — **Modelo: Opus**
Passar língua/tema/contraste de `localStorage` para cookies, com aviso. A língua **tem de continuar a vir da URL** para SEO — o
cookie só sugere o redirecionamento inicial a partir de `/`, nunca substitui o prefixo de URL. Verificar cache do service worker
(`sw.js`) e `Vary`. Atualizar política de privacidade nas 22/23 línguas. Trade-off SEO/privacidade real — Opus.
- Depende de: B0, idealmente depois de B5b. web-ok. Verificação: `uv run pytest` (textos legais), `pnpm e2e` do fluxo de língua/tema.

#### B7 — Calendário de atividades — **Modelo: Opus**
Criar calendário de atividades para vários dias da semana, várias configurações. Reaproveitar `SeletorData.tsx`/`calendario.ts` e
`core/precario.py`/`core/vales.py` como referência de pipeline PDF. Novo `core/calendario_atividades.py` + `rotas_calendario.py` +
`Calendario.tsx`, padrão de `vales.py`/`rotas_vales.py`. Lógica de `core/` nova (combinações de dias/configurações) — Opus; depois
de estabilizada, sub-blocos de polimento podem ser Sonnet.
- Depende de: B0. Toca `core/` → testes antes/depois obrigatórios (§4.1). §4.4 completo (tutorial, vídeo pt/en, changelog,
  `app/extras.py` ou justificação).
- Sub-bloco **B7-local — Modelo: Sonnet** (mecânico): vídeo Windows (`fazer_videos_windows.py`), `teste_extras.py`.
- web-ok (núcleo) / local-only (B7-local). Verificação: `uv run pytest`, `pytest tests/test_core_puro.py`, `pnpm teste`; depois
  local: `app/.venv/Scripts/python.exe -m pytest`.

#### B8 — Etiquetas numeradas com template próprio — **Modelo: Opus**
`core/etiquetas.py` só tem etiquetas fixas 24/A4 sem numeração. Nova: sugestão de template OU template próprio (tamanho/formato à
escolha) **com numeração automática**, maximizando etiquetas por página. Reaproveitar `core/editor.py` (desenho custom) e
`core/escolha_folha.py` (arrumação de folha) em vez de motor novo. Mudar uma limitação documentada do `core` com impacto no motor
de arrumação — Opus.
- Depende de: B0. Toca `core/` → testes obrigatórios. §4.4 completo (`app/extras.py::Etiquetas` já existe sem numeração — estender).
- Sub-bloco **B8-local — Modelo: Sonnet**: vídeo Windows, `teste_extras.py`.
- Verificação: igual ao B7.

#### B9 — Blog com artigos a partir dos vídeos do YouTube — **Modelo: Sonnet**
23 línguas. Páginas novas estilo `src/web/guias/` ou pasta `blog/` própria, indexadas em `seo.ROTAS` (slugs pt-PT corretos) +
sitemap. Embutir vídeos com `youtube-nocookie.com` e *facade* de clique-para-carregar (liga-se ao B6). **URLs dos vídeos vêm do
dono** — nunca inventar. Padrão replicável de página SEO já existente várias vezes no projeto — Sonnet.
- Depende de: B6 (padrão de consentimento), B1. web-ok. §4.4: sem vídeo/tutorial novo (vídeos já existem no YouTube), entra no
  changelog. Verificação: `uv run pytest tests/test_traducoes_paginas.py`, `pnpm build`, `scripts/verificar-dist.mjs`.

#### B10 — Cartaz da festa — **Modelo: Sonnet**
`docs/PLANO_CARTAZ.md` já tem D1–D6 totalmente especificado e reaproveita quase tudo do preçário (`core/precario.py`,
`core/precario_dados.py`, `precario_catalogo.py`, ícones). Como a especificação já existe por completo, é sobretudo seguir um
plano detalhado e um pipeline já construído — Sonnet; só escalar para Opus se, ao abrir `PLANO_CARTAZ.md`, surgir ambiguidade
não resolvida nas D1–D6 (nesse caso, parar e perguntar ao dono antes de decidir por conta própria, como o próprio plano já exige).
- Depende de: B0 (pode correr em paralelo com B7/B8, outro core). Toca `core/` → testes obrigatórios (§4.1). §4.4 completo.
- web-ok (núcleo) + sub-bloco **B10-local — Modelo: Sonnet** (vídeo Windows/`teste_extras.py`).
- Verificação: igual ao B7/B8.

#### B11 — As 8 ideias de produto (secção 4 acima) — sub-blocos independentes
Ordem recomendada na secção 4: XS/S isoladas primeiro, depois as que ligam funcionalidades existentes, por fim as que tocam o
`core`. Cada sub-bloco é um PR próprio para `release/4.0.0`.
- **B11.2 — Modelo: Sonnet.** Estimativa de folhas/papel antes de gerar (S).
- **B11.8 — Modelo: Sonnet.** Ler o número sorteado em voz alta, Web Speech API (XS).
- **B11.3 — Modelo: Sonnet.** Checklist da licença no fluxo (XS).
- **B11.4 — Cartão do vencedor — Modelo: Sonnet.** Liga sorteio+QR+galeria já existentes (S); juntar PDFs já feitos, sem lógica nova.
- **B11.6 — Modelo: Sonnet.** Ficha de encomenda para a gráfica (S).
- **B11.7 — Modelo: Sonnet.** Mensagem pronta para WhatsApp aos compradores, só no browser (S).
- **B11.1 — Reconciliação de vendas em numerário — Modelo: Opus.** Toca `core`/cálculo de diferenças com dinheiro real (M) —
  precisão importa, usar Opus e testes antes/depois (§4.1).
- **B11.5 — Vários prémios, sorteios independentes — Modelo: Opus.** Muda a forma como `core/sorteio.py` pensa um lote (M); risco
  de regressão no sorteio verificável (vetores espelhados em `sorteador.ts` a manter sincronizados) — Opus.
- Depende de: B0. Cada sub-bloco pode correr em paralelo com os outros (ficheiros próprios na maioria); B11.4/B11.5 dependem do
  sorteio verificável e QR já existentes, sem mudança de hotspot entre si.

#### B12 — Melhorias da API pública v1 (secção 5 acima) — sub-blocos independentes
API só em inglês, sem 23 traduções nem vídeo/tutorial (não é interface de utilizador) — todas isentas do §4.4.
- **B12.3 — Cabeçalhos de limite de taxa — Modelo: Sonnet** (XS, convenção comum).
- **B12.2 — Endpoint de estado da chave (`GET /api/v1/me`) — Modelo: Sonnet** (S).
- **B12.5 — Chave de idempotência — Modelo: Sonnet** (S, mecânico mas exige cuidado com chaves duplicadas — testar bem).
- **B12.6 — Modo de validação sem custo — Modelo: Sonnet** (S; nota: pode ser o mesmo trabalho do B11.6 se convergirem no mesmo
  endpoint — verificar antes de duplicar).
- **B12.1 — Adesão self-service — Modelo: Opus** (M; decisão de produto/segurança: quota por omissão, abuso potencial do
  formulário público — avaliar com cuidado).
- **B12.4 — Callback/webhook no fim do lote — Modelo: Opus** (M; entrega assíncrona fiável, retries, segurança do `callback_url`
  contra SSRF — ver skill de segurança antes de implementar).
- **B12.7 — Vales e etiquetas pela API — Modelo: Sonnet** (M mas segue exatamente o padrão já existente de `core/vales.py`/
  `core/etiquetas.py` expostos via API, replicando o que já existe para rifas numeradas).
- Depende de: B0. Pode correr em paralelo com os outros blocos (ficheiros `api_v1.py`/`chaves_api.py` próprios).

#### B13 — Changelog final + fecho da fase (sequencial, por último antes do merge) — **Modelo: Sonnet**
Escrever as entradas 4.0.0 reais nos 22 changelogs (uma por funcionalidade entregue, incluindo cartaz/8 ideias/API v1 que tenham
avançado), atualizar `ROADMAP.md`/`PLANO_FEATURES.md`, reverter a nota temporária do `AGENTS.md` §6, correr
`scripts/verificar.ps1 -E2e -Docker` completo localmente, e só então abrir o PR final `release/4.0.0` → `main`. Recomendo **merge
commit** (não squash) neste PR final — excepção à regra habitual do §6, documentada no próprio PR, porque squash juntaria ~15
funcionalidades distintas num só commit, impossível de revert parcialmente. Trabalho de redação/checklist — Sonnet.
- Depende de: todos os blocos de feature fundidos em `release/4.0.0` (B1–B12, tanto quanto tiverem avançado).
- **Nota (2026-12-19):** feito tudo exceto reverter a nota do `AGENTS.md` §6 e abrir o PR final — instrução explícita do dono para não
  fazer merge para `main` enquanto a fase continuar a receber mais funcionalidades/correções. Repetir esses dois últimos passos quando o
  dono decidir fechar a fase.

#### B14 — Auditoria final de todos os documentos + novo documento consolidado — **Modelo: Opus** (último bloco, depois do merge)
**Nota (2026-12-19):** por instrução do dono, este bloco correu **antes** do merge final (o B13 não chegou a mergear para `main`), na
mesma sessão que fez o B13. O resultado (`docs/PENDENTE.md`) reflete o estado do código em `release/4.0.0` nessa data.
Reler todos os `docs/PLANO_*.md` (`PLANO_FEATURES.md`, `PLANO_CONTEUDO_ADSENSE.md`, `PLANO_MEMORIA.md`, `PLANO_PTBR.md`,
`PLANO_PRECARIO.md`, `PLANO_PRODUTO.md`, este documento, `PLANO_CARTAZ.md`), `ROADMAP.md`, `CRESCIMENTO.md` e qualquer outro plano
de execução referenciado (`youtube-shorts/PLANO_EXECUCAO.md`, etc.), confrontando cada item "por fazer" com o estado real do
código (o mesmo método já usado na secção 1 deste documento, repetido para **todos** os planos, não só um). Produzir:
1. Uma lista do que está confirmado feito em cada documento antigo (para arquivar/apagar essas secções, não para as manter
   desatualizadas).
2. Um documento novo único — `docs/PENDENTE.md` (ou nome equivalente a decidir) — só com o que genuinamente continua por fazer
   em qualquer plano, com a razão de ainda não estar feito (por decidir pelo dono, por aprovar, bloqueado por outra coisa, por
   falta de tempo, etc.), para não se perder nenhum item entre tantos documentos.
3. Atualizar `ROADMAP.md` para apontar para este documento novo em vez de repetir o conteúdo.

### Modelo de bloco para colar no telemóvel

```
Executa o bloco B<N> de docs/PLANO_PROXIMA_VERSAO.md (secção 6, "Plano 4.0").
Usa o modelo <Sonnet|Opus> indicado para este bloco.
Branch: feat/4.0-b<N> a partir de release/4.0.0.
Abrir PR para release/4.0.0 (não para main).
Antes de abrir PR: recontar chaves i18n, correr sh scripts/verificar.sh.
```

### Verificação end-to-end desta fase

1. Cada bloco: comandos de verificação listados nessa secção, mais `sh scripts/verificar.sh` (Linux/nuvem) ou
   `powershell -File scripts/verificar.ps1 -E2e` (local, antes do B13).
2. B13: `scripts/verificar.ps1 -E2e -Docker` completo + `app/.venv/Scripts/python.exe -m pytest` + vídeos Windows pendentes
   (B7/B8/B10-local) gravados e convertidos.
3. Depois do merge final para `main`: confirmar deploy no Render (`GET /health`), reler a tabela `sistema` no Render
   (verificação do `MALLOC_ARENA_MAX`, em atraso desde 2026-12-11), e só depois correr o B14 (auditoria final).

## Progresso

| Fase/Bloco | Modelo | Estado |
|---|---|---|
| Auditoria secção 1 | — | feita em 2026-12-04 |
| Decisão "4.0" (secção 3) | — | decidida pelo dono em 2026-12-12 |
| B0 (branch, AGENTS.md, CI) | Sonnet | feito em 2026-12-12 |
| B1 (nomes de rotas em inglês) | Sonnet | feito em 2026-12-17 |
| B2 (admin: tabela paginada) | Sonnet | feito em 2026-12-17 |
| B3 (emails unificados + robôs + países) | Sonnet | feito em 2026-12-17 |
| B4 (botão voltar ao topo) | Sonnet | feito em 2026-12-17 |
| B5a (tutorial+ajuda) | Sonnet | feito em 2026-12-17 |
| B5b (landing) | Opus | feito em 2026-12-17 |
| B5c (menu) | Opus | feito em 2026-12-17 |
| B6 (cookies) | Opus | feito em 2026-12-18 |
| B7 (calendário de atividades) | Opus | feito em 2026-12-18 (B7-local por fazer: vídeo Windows, `teste_extras.py`, entrada "windows" em `core/tutorial.py`) |
| B8 (etiquetas numeradas com template) | Opus | feito em 2026-12-18 (B8-local por fazer: vídeo Windows, `teste_extras.py`; `.zip` dos assets de B7+B8 já publicado) |
| B9 (blog) | Sonnet | feito em 2026-12-18 (só a infraestrutura: índice, artigo de exemplo `em-breve` sem vídeo, API, SEO fora do sitemap em `SEM_INDICE`; artigos a sério por acrescentar depois — os URLs dos vídeos vêm do dono, nunca se inventam) |
| B10 (cartaz da festa) | Sonnet | feito em 2026-12-18 (composições próprias por desenho, QR para qualquer https:// com atalho do preçário, A4/A3/A2, programa estruturado e imagem de fundo própria — decisões do dono; janela "Cartaz da festa" na app Windows; B10-local por fazer: vídeo Windows, `teste_extras.py`, entrada "windows" em `core/tutorial.py`) |
| B11.2 (estimativa de folhas/papel antes de gerar) | Sonnet | feito em 2026-12-18 (`core.pedido.resumo_do_pedido` ganha `papel: str = ""`; so no modo folha, sem template — o resumo passa a dizer "X folhas de papel A4" em vez de "X páginas"; enhancement a comportamento existente, sem entrada nova em `core/tutorial.py::FUNCIONALIDADES` — precedente B2/B3/B4/B6) |
| B11.8 (ler o número sorteado em voz alta) | Sonnet | feito em 2026-12-18 (botão "Ler em voz alta" na página do Sorteio, Web Speech API — `SpeechSynthesisUtterance` com `document.documentElement.lang`; sem suporte no browser, o botão nem aparece; zero backend, enhancement sem entrada em `core/tutorial.py::FUNCIONALIDADES`) |
| B11.3 (checklist da licença no fluxo) | Sonnet | feito em 2026-12-18 (aviso contextual "web_aviso_licenca" no 1.º passo do gerador, `cartoes.tsx::CartaoTemplate`; só texto informativo, sem checkbox nem resposta guardada) |
| B11.4 (cartão do vencedor) | Sonnet | feito em 2026-12-19 (`core/cartao_vencedor.py`: PDF A5 de 1 página com prémio + número sorteado, liga o desenho da galeria (`core.galeria`) e o QR de verificação já existente (`core.qr`, desenhado com `canvas.rect` a partir de `qr.modulos()`) só quando há evento e o servidor tem `VERIFICACAO_CHAVE` — a verificação em si usa a página `/V/...` sem alterações; rota `POST /api/cartao-vencedor.pdf` sem sessão, como o preçário; UI dentro da página do Sorteio; entrada em `core/tutorial.py::FUNCIONALIDADES` (web-only, justificado) + vídeo pt/en gravado) |
| B11.6 (ficha de encomenda para a gráfica) | Sonnet | feito em 2026-12-19 (`core/ficha_encomenda.py`: PDF A5 de 1 página com quantidade, páginas, tamanho do papel, cor dos números e acabamento sugerido — reaproveita a aritmética de `pedido.resumo_do_pedido` e as cores da galeria, como o cartão do vencedor; rota `POST /api/sessoes/{id}/ficha-encomenda.pdf`, botão no passo «Números»; falta o tópico do tutorial e o vídeo — bloqueados pela issue #208 em `e2e/videos.spec.ts` (`preparar()` navega para "/", que desde o B5b é a landing, não `/criar`) — e a paridade na app Windows (decisão do dono 2026-12-19: ambiente sem ecrã, não verificável aqui) |
| B11.7 (mensagem pronta para WhatsApp) | Sonnet | feito em 2026-12-19 (botão "Mensagem para o comprador (WhatsApp)" no passo «Números», ao lado dos outros exportáveis: número do bilhete + nome opcional + hora do sorteio compõem o texto no próprio browser e abrem `wa.me` com a mensagem pronta — sem pedido ao servidor, sem guardar nada; entrada em `core/tutorial.py::FUNCIONALIDADES` + vídeo pt/en gravado, a cena navega direto para `/criar` sem template, por isso não é afetada pela issue #208; falta a paridade na app Windows, mesma decisão do dono de 2026-12-19 do B11.6) |
| B11.1 (reconciliação de vendas em numerário) | Opus | feito em 2026-12-19 (Sonnet: 2.ª secção da página `/calculadora-de-rifa`, ao lado da calculadora de rentabilidade — preço do bilhete, quantos venderam e quanto dinheiro entregaram; `core/reconciliacao.py` define e testa o cálculo, espelhado em `reconciliacao.ts`, tudo calculado no browser, sem sessão nem pedido ao servidor; entrada em `core/tutorial.py::FUNCIONALIDADES` + vídeo pt/en gravado; falta a paridade na app Windows, mesma decisão do dono de 2026-12-19 do B11.6/B11.7) |
| B11.5 (vários prémios, sorteios independentes) | Opus | feito em 2026-12-19 (Sonnet: `core/sorteio.py::sortear_premios` reutiliza `sortear` (quantos=1) sem mudar o algoritmo nem os vetores de M7 — cada prémio sorteia-se com a sua própria semente, excluindo os números já saídos aos prémios anteriores; espelhado em `sorteador.ts::sortearPremios` com os mesmos vetores; na página do sorteio, a opção «Vários prémios, cada um com a sua semente» troca o campo único de semente por uma lista de sementes, uma por prémio, com «Acrescentar prémio»/«Remover» — o resto da página (resultado, ler em voz alta, cartão do vencedor) não muda, porque continua a receber a mesma lista de números; entrada em `core/tutorial.py::FUNCIONALIDADES` + vídeo pt/en gravado; falta a paridade na app Windows, mesma decisão do dono de 2026-12-19 do B11.1/B11.6/B11.7) |
| B12.2/B12.3/B12.5/B12.6/B12.7 (janela de pedidos, cabeçalhos de limite, idempotência, dry-run, vales/etiquetas) | Sonnet | feito em 2026-12-18 (PR #203) |
| B12.1 (adesão self-service: `POST /api/v1/signup` + painel para aprovar/recusar e gerir chaves à mão) | Sonnet | feito em 2026-12-18 |
| B12.4 (callback/webhook no fim do lote) | Opus | feito em 2026-12-18 (Sonnet: defesas SSRF — só https, IPs públicos verificados no momento, nunca seguir redirecionamentos — e repetições; `src/web/callback.py`) |
| B13 (changelog final + merge) | Sonnet | **feito em 2026-12-19, exceto o merge**: entrada 4.0.0 real nos 22 changelogs (`VERSAO` já em `4.0.0`), `ROADMAP.md`/`PLANO_FEATURES.md` atualizados. **Não revertida** a nota temporária do `AGENTS.md` §6 nem aberto o PR final `release/4.0.0` → `main` — instrução explícita do dono (2026-12-19) para não fazer merge enquanto a fase continuar a receber funcionalidades/correções. Fica para quando o dono decidir fechar a fase (ver `docs/PENDENTE.md` §1). |
| B14 (auditoria final + `docs/PENDENTE.md`) | Opus | feito em 2026-12-19 (nesta mesma sessão, antes do merge final — o método da secção 1 deste documento repetido para todos os `docs/PLANO_*.md`, `ROADMAP.md` e `CRESCIMENTO.md`; `youtube-shorts/PLANO_EXECUCAO.md` não existe neste repositório). Resultado: `docs/PENDENTE.md` |
