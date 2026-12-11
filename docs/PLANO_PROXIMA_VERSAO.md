# Plano: próxima fase (rumo à "4.0" — monetização) e correção de planos desatualizados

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
| `PLANO_MEMORIA.md` | Memória a crescer, recomenda `MALLOC_ARENA_MAX=2` como 1.º passo | **Já aplicado** (commit `9a387a8`, PR #171, 2026-12-04, mesmo dia). **Por fazer:** reler a tabela `sistema` por volta de 2026-12-11 para confirmar que o mínimo diário deixou de subir — é preciso ~1 semana de dados pós-fix. |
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

## 3. Qual é a "próxima major"

O projeto não salta de major no semver (fica sempre `3.x.0`); "major" aqui só pode significar **o próximo salto de fase genuíno**. O
`CLAUDE.md` já o diz: *"Serviço público e sem palavra-passe (decisão de 2026-11-07; mais tarde será pago, sem contas por agora)"*. A
monetização (D1 contas + D2 packs pré-pagos, `PLANO_PRODUTO.md` §4) é o único item que muda a natureza do produto — tudo o resto (cartaz,
conteúdo, correções) é incremento dentro da fase atual.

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

## Progresso

| Fase | Estado |
|---|---|
| Auditoria (secção 1) | feita nesta sessão |
| Atualizar `ROADMAP.md`/`PLANO_FEATURES.md` | por fazer |
| Decisão de monetização (secção 3) | por decidir pelo dono |
| Cartaz (D1–D6) | por aprovar pelo dono |
| 8 ideias novas | por priorizar pelo dono |
