# O que falta de verdade (auditoria consolidada, B14 — 2026-12-19; revista em 2026-12-22)

Este documento substitui a lista de "por fazer" espalhada por vários `docs/PLANO_*.md` e pelo `ROADMAP.md`. Cada um desses documentos
continua a existir como registo histórico das decisões e do desenho técnico (nenhum foi apagado), mas o que neles estava descrito como "por
fazer" foi aqui confrontado com o estado real do código (o mesmo método do `docs/PLANO_PROXIMA_VERSAO.md` §1, repetido para todos os planos) e
reunido numa lista só, para não se perder nenhum item entre tantos documentos. Quando um documento antigo ficar 100 % feito, pode ser arquivado
ou apagado — nenhum dos listados abaixo está nesse ponto, porque todos têm pelo menos um resíduo genuíno.

**Como ler:** cada secção diz a razão de ainda não estar feito — **por decidir pelo dono**, **por aprovar**, **bloqueado** por outra coisa,
**local** (só feito fora desta sessão na nuvem) ou **contínuo** (sem fim definido, tipo revisão de qualidade).

## 1. Fase "4.0" (`docs/PLANO_PROXIMA_VERSAO.md` §6) — por fechar

O trabalho de produto dos blocos B1–B12 está entregue em `release/4.0.0` (ver `src/web/CHANGELOG.md` 4.0.0). O que falta para fechar
a fase:

| O que falta | Razão | Bloco |
|---|---|---|
| Reverter a nota temporária do `AGENTS.md` §6 ("Fase 4.0 em curso") e abrir o PR final `release/4.0.0` → `main` | **por decidir pelo dono**: esta sessão (2026-12-19) escreveu os changelogs e fez a auditoria (B13/B14) mas foi explicitamente instruída a **não fazer merge para `main`** — o dono quer continuar a acrescentar funcionalidades/correções antes de fechar a fase | B13 |
| Vídeo Windows (`fazer_videos_windows.py`) + `teste_extras.py` + entrada "windows" em `core/tutorial.py::FUNCIONALIDADES` para o **calendário de atividades** (B7) e as **etiquetas numeradas** (B8) | **local**: precisa de Windows com ecrã; não verificável numa sessão na nuvem | B7-local, B8-local |
| Idem para o **cartaz da festa** (B10): janela "Cartaz da festa" já existe na app Windows, falta só o vídeo/`teste_extras.py` | **local** | B10-local |
| Vídeos do **convite em imagem e agenda** (#517), site e Windows, e o registo em `core/tutorial.py::FUNCIONALIDADES` (tópico `tut_f_agenda_*` já traduzido); provar o `.ics` em agendas a sério (Google, Apple, Outlook) | **bloqueado** como o da cartela (chave do bucket; o de Windows também precisa de ecrã); a cena do site está mais abaixo | #517 |
| Vídeos da **cartela de 100 números** (#371), site e Windows, e o registo em `core/tutorial.py::FUNCIONALIDADES` (sem ele o tópico, já traduzido, não aparece no tutorial) | **bloqueado**: gravar e publicar o `.zip` precisa da chave do bucket (`docs/ASSETS.md`); o de Windows precisa também de ecrã. As cenas estão escritas: `cena_cartela` em `fazer_videos_windows.py` e a do site mais abaixo | #371 |
| Vídeos de **numerar por pilha** (#498), site e Windows, e o registo em `core/tutorial.py::FUNCIONALIDADES` (sem ele o tópico, já traduzido, não aparece no tutorial) | **bloqueado**, como a cartela: a chave do bucket e, para o de Windows, um ecrã. As cenas estão escritas: `cena_pilha` em `fazer_videos_windows.py` e a do site mais abaixo | #498 |
| Vídeos da **folha de entrega dos blocos** (#499), site e Windows, e o registo em `core/tutorial.py::FUNCIONALIDADES` (o tópico `tut_f_entrega_*` já está traduzido); a janela `app/extras.py::FolhaDeEntrega` falta provar num Windows com ecrã (`teste_extras.py`) | **bloqueado**: chave do bucket (`docs/ASSETS.md`) e, no Windows, ecrã. Cenas: `cena_entrega` em `fazer_videos_windows.py` e a do site mais abaixo | #499 |
| Vídeos de **sortear só os bilhetes vendidos** (#500), site e Windows, e o registo `lista_sorteio` em `core/tutorial.py::FUNCIONALIDADES` | **bloqueado**: como a cartela, falta a chave do bucket e, para o de Windows, um ecrã. A cena do site está mais abaixo; a de Windows está por escrever | #500 |
| Vídeos do **texto no verso do bilhete** (#504), site e Windows, e o registo em `core/tutorial.py::FUNCIONALIDADES` (o tópico `tut_f_verso_*` já está traduzido); a caixa «Texto do verso» de `app/extras.py::Opcoes` falta provar num Windows com ecrã (`teste_extras.py`) | **bloqueado**, como a cartela: a chave do bucket e, para o de Windows, um ecrã. As cenas estão escritas: `cena_verso` em `fazer_videos_windows.py` e a do site mais abaixo | #504 |
| Vídeos das **folhas já picotadas** (#505), site e Windows, e o registo em `core/tutorial.py::FUNCIONALIDADES` (o tópico `tut_f_picotadas_*` já está traduzido); a lista, o desvio e o botão «Página de teste» na app Windows falta prová-los num Windows com ecrã (`teste_extras.py`) | **bloqueado**, como a cartela: a chave do bucket e, para o de Windows, um ecrã. As cenas estão escritas: `cena_picotadas` em `fazer_videos_windows.py` e a do site mais abaixo | #505 |
| **Prova em papel** das folhas picotadas (#505): imprimir a página de teste e um lote numa folha de cada formato, confirmar o desvio na frente e no verso | **pelo dono**: precisa de impressora e das folhas | #505 |
| Vídeos do **código de barras no bilhete** (#506), site e Windows, e o registo em `core/tutorial.py::FUNCIONALIDADES` (o tópico `tut_f_barras_*` já está traduzido); a caixa de «Extras → Opções» e a das etiquetas numeradas na app Windows falta prová-las num Windows com ecrã (`teste_extras.py`) | **bloqueado**, como a cartela: a chave do bucket e, para o de Windows, um ecrã. As cenas estão escritas: `cena_barras` em `fazer_videos_windows.py` e a do site mais abaixo | #506 |
| Vídeos do **nome em cada bilhete** (#507), site e Windows, e o registo `textos` em `core/tutorial.py::FUNCIONALIDADES` (o tópico `tut_f_textos_*` já está traduzido); a caixa de «Extras → Séries, cor e logótipo» na app Windows falta prová-la num Windows com ecrã (`teste_extras.py`) | **bloqueado**, como a cartela: a chave do bucket e, para o de Windows, um ecrã. As cenas estão escritas: `cena_textos` em `fazer_videos_windows.py` e a do site mais abaixo | #507 |
| **Prova com um leitor a sério** do código de barras (#506): imprimir a 100 % um bilhete de cada tamanho da galeria e uma etiqueta 38×20 e lê-los com o leitor da festa ou um telemóvel (a leitura foi provada só sobre o PDF rasterizado) | **pelo dono**: precisa de impressora e leitor | #506 |
| Vídeos de **numerar de 2 em 2 e sufixo** (#503), site e Windows, e o registo em `core/tutorial.py::FUNCIONALIDADES` (sem ele o tópico, já traduzido, não aparece no tutorial) | **bloqueado**, como a cartela: a chave do bucket e, para o de Windows, um ecrã. As cenas estão escritas: `cena_passo` em `fazer_videos_windows.py` e a do site mais abaixo | #503 |
| Vídeo do **quadro de números** (#502), só do site, e o registo `quadro` em `core/tutorial.py::FUNCIONALIDADES` | **bloqueado**: como a cartela, falta a chave do bucket. A cena está mais abaixo | #502 |
| Vídeo do **comprovativo do bilhete em imagem** (#508), só do site, e o registo `comprovativo` em `core/tutorial.py::FUNCIONALIDADES` | **bloqueado**: como a cartela, falta a chave do bucket. A cena está no fim deste documento. Na app Windows não existe (a mensagem para o comprador, B11.7, também não) | #508 |
| Vídeo do **mapa de mesas** (#518), só do site, e o registo `mesas` em `core/tutorial.py::FUNCIONALIDADES` | **bloqueado**: como a cartela, falta a chave do bucket. A cena está mais abaixo | #518 |
| Vídeo de **equipas, pares e amigo secreto** (#519), site, e o registo `grupos` em `core/tutorial.py::FUNCIONALIDADES`; a janela `app/extras.py::Grupos` falta provar num Windows com ecrã (`teste_extras.py`) e gravar | **bloqueado**: como a cartela, falta a chave do bucket e, para o de Windows, um ecrã. A cena do site está no fim deste documento; a de Windows está por escrever | #519 |
| Vídeos de **«Os meus guardados»** na app Windows (#266) e `"windows"` no registo `guardados` de `core/tutorial.py` | **bloqueado**: precisa de um Windows com ecrã. A janela (`app/extras.py::Guardados`) e a cena (`cena_guardados` em `fazer_videos_windows.py`) estão feitas |
| Vídeo do **sorteio em ecrã inteiro** (#501), só do site, e o registo `palco` em `core/tutorial.py::FUNCIONALIDADES` | **bloqueado**: como a cartela, falta a chave do bucket. A cena está mais abaixo | #501 |
| Vídeo da **imagem do sorteio e histórico no aparelho** (#511), só do site, e o registo `sorteio_imagem` em `core/tutorial.py::FUNCIONALIDADES` | **bloqueado**: como a cartela, falta a chave do bucket. A cena está mais abaixo | #511 |
| Vídeo de **sortear nomes** (#510), site, e o registo `nomes` em `core/tutorial.py::FUNCIONALIDADES`; a janela `app/extras.py::SorteioNomes` falta provar num Windows com ecrã (`teste_extras.py`) e gravar | **bloqueado**: como a cartela, falta a chave do bucket e, para o de Windows, um ecrã. A cena do site está mais abaixo; a de Windows está por escrever | #510 |
| Vídeo de **pôr o sorteio noutro site** (#512), só no site, e o registo `sorteio_site` em `core/tutorial.py::FUNCIONALIDADES` | **bloqueado**: como a cartela, falta a chave do bucket. A cena está mais abaixo. Não existe na app Windows (a razão está no comentário de `core/tutorial.py`) | #512 |
| Paridade na app Windows do **sorteio em ecrã inteiro** (#501) | **por decidir pelo dono**: só no site por agora (não há ecrã para o provar) | #501 |
| Paridade na app Windows (`app/extras.py` + `app.tutorial.py`) para: ficha de encomenda (B11.6), mensagem WhatsApp (B11.7), reconciliação de vendas em numerário (B11.1), vários prémios no sorteio (B11.5) | **por decidir pelo dono** (decisão de 2026-12-19 registada na tabela de progresso: "ambiente sem ecrã, não verificável aqui") — ou justificação formal de que não faz sentido (ex.: B11.7/B11.1 são só-browser por natureza) | B11.1/.5/.6/.7 |
| Nomes de rotas internas em inglês (B1): confirmar que nenhuma página nova desde B1 nasceu com nome em português | **contínuo**: cada bloco novo tem de seguir a convenção | B1 |

**Nota (2026-12-22):** entretanto fecharam-se mais issues sobre a landing da B5b (#247, página final com imagens e textos mais
diretos, e #254, imagens por língua + partilhar + comentar) — a landing já reflete isto, fora do que esta tabela cobre.

## 2. Monetização (fora da "4.0", `docs/PLANO_PRODUTO.md`)

**Por decidir pelo dono** — explicitamente adiada (2026-12-12): "a monetização (D1 contas + D2 packs pré-pagos) fica fora de 4.0, por decidir
depois". Continua tudo válido: Render pago, Stripe Checkout, contas e histórico, parecer legal/fiscal sobre rifas em Portugal (Decreto-Lei
n.º 310/2002 não confirma cobertura), MB Way/Multibanco, Livro de Reclamações Eletrónico. Ver `docs/PLANO_PRODUTO.md` §4–9 para os detalhes
e as perguntas concretas ao dono (§9).

**Nota (2026-12-22):** analisado em profundidade o risco de avançar já para contas de utilizador (login por email+password ou OAuth),
a pedido do dono. Conclusão: **não é boa altura** — hoje o serviço não guarda nenhum dado pessoal (nada para roubar); contas criam essa
superfície do zero (passwords/tokens OAuth, obrigações RGPD/LGPD) antes de as Fases 0/1 (sem contas) terem validado procura, e antes do
parecer jurídico sobre rifas em Portugal. A única necessidade concreta já identificada (guardar os algarismos entre sessões, §1 do
`AGENTS.md`) não precisa de contas — ver plano próprio abaixo nesta secção.

### Guardar os algarismos entre sessões, sem contas (`AGENTS.md` §2, "Falta")

Planeado com o dono (2026-12-22): plano completo e já decidido em **`docs/PLANO_GUARDADOS.md`**
("Os meus guardados" — algarismos + template + opções, vários guardados com nome, local no browser + código leve no servidor
só para as opções, com paridade real na app Windows). **Feito** no site e na app Windows; só faltam os vídeos da app (tabela acima).

## 3. Conteúdo para a AdSense (`docs/PLANO_CONTEUDO_ADSENSE.md`)

Feito: #0 (guia de associações reescrito), #1 (FAQ), #2 (calculadora de rentabilidade), #3 (glossário), #4 (exemplo resolvido:
`/exemplo-de-rifa-resolvido`, 22 línguas), #5 (comparação: `/rifa-ou-outra-forma-de-angariar-fundos`, 22 línguas). **Por fazer**
(nenhum depende de decisão do dono, são só PRs por abrir):

| # | Ideia | Tam. |
|---|---|---|
| #6 | Checklist descarregável em PDF ("o que preparar, do início ao sorteio") | S/M |
| #7 | Guias por público que faltam: misericórdias, IPSS, juntas de freguesia, ranchos folclóricos, equipas amadoras — **cada um precisa de um briefing de diferenciação próprio antes do texto**, para não repetir o erro do guia de associações antigo | M cada |
| #8 | Infográfico "como funciona uma rifa verificável" | S/M |

## 4. Crescimento sem custo (`docs/CRESCIMENTO.md`)

Feito: botão «Partilhar» (3.38.0); ligação na página de verificação do QR (`/v/<código>`: "Feito com o Gerador de Rifas: faça as
suas, grátis", 22 línguas); assinatura opcional no bilhete (caixa `web_assinatura`, desligada por omissão, rodapé de cada rifa em
modo folha — core, web, frontend, 22 línguas, tópico do tutorial e vídeo web feitos em 2026-12-21). **Falta** desta última: a
paridade na app Windows (`app/extras.py` + entrada "windows" em `core/tutorial.py::FUNCIONALIDADES`) — decisão do dono, ambiente
sem ecrã, não verificável nesta sessão na nuvem (mesmo padrão de B11.1/.5/.6/.7 acima).

**Por fazer, fora do código** (ações manuais do dono, sem prazo — ver `docs/CRESCIMENTO.md` para os textos prontos): Search Console + Bing
Webmaster Tools, vídeos no YouTube, quadro no Pinterest, respostas em grupos/fóruns, e-mails a câmaras/federações/IPSS.

## 5. Qualidade e infraestrutura

| O que falta | Razão |
|---|---|
| **F8** — confirmar o proxy e o anti-sono no Render (`docs/ONLINE.md`) | **confirmado indiretamente em 2026-12-19** via Render/Neon (ver nota abaixo): só falta ver os dois valores no próprio painel `/admin` ("Proxy e limite por IP"/"Anti-sono"), que precisa do `ADMIN_TOKEN` — só o dono o tem |
| **Revisão nativa das traduções `web_*`** (≈ 250 chaves, 22 línguas) | **contínuo**, precisa de falantes nativos |
| **Monitorização do `MALLOC_ARENA_MAX=2`** (`docs/PLANO_MEMORIA.md`) | aplicado em 2026-12-04 (PR #171); **reconfirmado em 2026-12-19** (ver nota abaixo) com sinal positivo mas não conclusivo — repetir depois de um período mais longo sem deploys |
| **Português do Brasil**: revisão por brasileiros, revisão jurídica das páginas legais, guias com exemplos próprios do Brasil (festa junina, condomínio), decisão sobre a lei das rifas no Brasil (`docs/PLANO_PTBR.md`) | infraestrutura feita (3.69.0); o resto precisa de falantes/juristas brasileiros e de uma decisão do dono |
| **Título/descrição `pt`/`pt-br` idênticos** (issue #220): 18 páginas saíam com o mesmo `<title>`/`<meta description>` nas duas línguas | **corrigido em código** (`_ptbr_nome`, PR #248, em `release/4.0.0`); só falta chegar a `main`/produção para o efeito em indexação poder ser medido |
| **Zero páginas indexadas no Google** (issue [#231](https://github.com/AndreNogueira/gerador-rifas/issues/231)): 0 cliques/impressões em 3 meses, zero *backlinks* confirmados (DataForSEO) | **por investigar/construir, maioritariamente fora do código**: tecnicamente tudo correto (robots, sitemap, hreflang — issue #223); a causa provável é falta de autoridade/ligações externas, que a Google exige antes de indexar — ação é sobretudo de marketing/divulgação ao longo de semanas, não mais um PR |
| **Domínio próprio e redirecionamento do `onrender.com`** (issue [#221](https://github.com/AndreNogueira/gerador-rifas/issues/221)): 301 de `onrender.com` para `PUBLIC_URL` assim que houver domínio próprio | **por decidir pelo dono**: preserva o que o Bing já indexou e evita conteúdo duplicado; 5 hipóteses de DNS grátis (Cloudflare, Namecheap, Porkbun, ClouDNS, ou `www` + *URL forwarding* universal); ligado à secção 3 (AdSense): subdomínios gratuitos reduzem a probabilidade de aprovação |
| ~~Letra Vera não cobre `Đ`/`Ď`/`ď`~~ (issue #252) e ~~rótulos do bilhete da galeria sempre em português~~ (issue #253) | **feito** (PR #255, `src/core/letras.py` e `src/core/galeria.py`), fora desta sessão |

**Nota (2026-12-19):** sem o `ADMIN_TOKEN`, consultei diretamente o Render (`get_metrics`, `list_deploys`) e a tabela
`sistema` no Neon (só agregados — CPU, memória, sessões; nada de privacidade). Em 7 dias a tabela recebeu escrita a
cada ~30 s quase sem falhas; a única falha foi de 1151 s em 2026-12-14 às 16:13 UTC, sem nenhum deploy nessa altura
(a lista de deploys não mostra nenhum entre 12-12 e 12-15) — a memória cai para perto do valor de arranque logo a
seguir à falha, o que indica um reinício do contentor por fora dos nossos deploys (Render ou falta de memória), não
um adormecer de inatividade: se o anti-sono estivesse a falhar veríamos falhas de ~15 min repetidas nas horas de
pouco tráfego, não uma única e isolada. É uma confirmação razoável de que o F8 está a funcionar, mas não substitui
ver os dois indicadores no próprio `/admin`. Quanto à memória, a `memory_usage` do Render mostra patamares (sobe e
estabiliza) em vez de subida sem fim dentro de cada instância, e o troço mais longo sem deploys (12-18 a 12-19)
mostra `mem_srv` praticamente plano — positivo, mas esta semana teve muitos deploys a repor a memória, por isso
vale a pena repetir esta leitura depois de um período mais longo sem deploys.

## 6. Documentos não encontrados neste repositório

`docs/PLANO_PROXIMA_VERSAO.md` §6 (B14) pede também a releitura de `youtube-shorts/PLANO_EXECUCAO.md`; esse ficheiro/pasta **não existe
neste checkout** (procurado em toda a árvore). Pode ter ficado noutro repositório, ter sido apagado, ou nunca ter sido commitado — a confirmar
com o dono antes de o dar como perdido.

## 7. Como manter este documento vivo

Sempre que um item daqui for feito, risca-o ou remove-o (com a entrada correspondente no Changelog). Sempre que surgir um item novo "por
fazer" que não caiba num PR já em curso, acrescenta-o aqui em vez de o deixar só na cabeça de quem o descobriu. O `ROADMAP.md` aponta para
aqui em vez de duplicar esta lista.

## Cena do vídeo da cartela (#371), a pôr em `e2e/videos.spec.ts`

Entra na lista `CENAS`, depois da do cartaz, no mesmo commit que os vídeos `web_cartela_pt.mp4`/`web_cartela_en.mp4` e que a
`Funcionalidade("cartela", …)`: `tests/test_funcionalidades.py` recusa uma cena sem funcionalidade e uma funcionalidade sem vídeo.

```ts
  {
    id: "cartela",
    rodar: async (page, T, lg) => {
      await page.goto(lg === "pt" ? "/cartela-de-rifa" : `/${lg}/cartela-de-rifa`);
      await expect(page.getByTestId("cartela-previa")).toBeVisible();
      await legenda(page, T("Cartela de 100 números", "100-number raffle sheet"), 2000);
      await escrever(page, page.getByTestId("cartela-titulo"), T("Rifa da Turma", "Class raffle"));
      await escrever(page, page.getByTestId("cartela-premio"), T("Cabaz de Natal", "Christmas hamper"));
      await escrever(page, page.getByTestId("cartela-preco"), T("1,50", "1.50"));
      await legenda(page, T("O que deixar vazio não se imprime", "Anything left empty is not printed"), 1800);
      await ir(page, page.getByTestId("cartela-previa"));
      await legenda(page, T("Cada quadrado tem espaço para um nome", "Each square has room for a name"), 2400);
      await clicar(page, page.getByTestId("cartela-inicio-1"));
      await legenda(page, T("De 00 a 99 ou de 1 a 100", "From 00 to 99 or from 1 to 100"), 2000);
      await ir(page, page.getByTestId("cartela-pdf"));
      await legenda(page, T("Pronta a imprimir em PDF", "Ready to print as a PDF"), 2000);
      await clicar(page, page.getByTestId("cartela-sorteio"));
      await expect(page.getByTestId("sorteio-ate")).toHaveValue("100");
      await legenda(page, T("No fim, o sorteio com os números certos", "At the end, the draw with the right numbers"), 2400);
    },
  },
```

## Cena do vídeo de numerar por pilha (#498), a pôr em `e2e/videos.spec.ts`

Entra na lista `CENAS`, depois da das séries, no mesmo commit que os vídeos `web_pilha_pt.mp4`/`web_pilha_en.mp4` e que a
`Funcionalidade("pilha", …)`, pela mesma razão que a da cartela.

```ts
  {
    id: "pilha",
    template: UMA_RIFA,
    rodar: async (page, T) => {
      await legenda(page, T("Numerar por pilha", "Number by stack"));
      await escrever(page, page.getByTestId("ate"), "100");
      await clicar(page, page.getByTestId("previa"));
      await expect(page.getByTestId("titulo-visor")).toContainText("0005");
      await legenda(page, T("Folha a folha: os números seguem ao longo da folha", "Sheet by sheet: the numbers run across the sheet"), 2400);
      await clicar(page, page.getByTestId("ordem-pilha"));
      await legenda(page, T("Por pilha: cada posição segue de folha em folha", "By stack: each position continues from sheet to sheet"), 1600);
      await clicar(page, page.getByTestId("previa"));
      await expect(page.getByTestId("titulo-visor")).toContainText("0021");
      await legenda(page, T("Corte juntas as folhas do PDF: cada monte sai por ordem", "Cut the PDF's sheets together: every pile comes out in order"), 3600);
    },
  },
```

## Cena do vídeo da folha de entrega (#499), a pôr em `e2e/videos.spec.ts`

Entra na lista `CENAS`, depois da `lista`, no mesmo commit que os vídeos `web_entrega_pt.mp4`/`web_entrega_en.mp4` e que a
`Funcionalidade("entrega", …)`.

```ts
  {
    id: "entrega",
    rodar: async (page, T, lg) => {
      await page.goto(lg === "pt" ? "/criar" : `/${lg}/criar`);
      await legenda(page, T("Folha de entrega aos vendedores", "Handout sheet for sellers"), 2000);
      await escrever(page, page.getByTestId("ate"), "120");
      await escrever(page, page.getByTestId("nome"), T("Rifa de Natal", "Christmas raffle"));
      await ir(page, page.getByTestId("por-bloco"));
      await escrever(page, page.getByTestId("por-bloco"), "20");
      await legenda(page, T("Diga quantos bilhetes leva cada bloco", "Enter how many tickets each book holds"), 2200);
      const [pdf] = await Promise.all([
        page.waitForEvent("download"),
        clicar(page, page.getByTestId("exportar-entrega")),
      ]);
      await pdf.path();
      await legenda(page, T("Uma linha por bloco, para o vendedor assinar", "One row per book, for the seller to sign"), 3200);
    },
  },
```

## Cena do vídeo de sortear só os vendidos (#500), a pôr em `e2e/videos.spec.ts`

Entra na lista `CENAS`, depois da da cartela, no mesmo commit que os vídeos `web_lista_sorteio_pt.mp4`/`web_lista_sorteio_en.mp4` e que a
`Funcionalidade("lista_sorteio", …)` do comentário em `core/tutorial.py`.

```ts
  {
    id: "lista_sorteio",
    rodar: async (page, T, lg) => {
      await page.goto(lg === "pt" ? "/sorteio" : `/${lg}/sorteio`);
      await expect(page.getByTestId("sorteio-usa-lista")).toBeVisible();
      await legenda(page, T("Sortear só os bilhetes vendidos", "Draw only the tickets sold"), 2000);
      await clicar(page, page.getByTestId("sorteio-usa-lista"));
      await escrever(page, page.getByTestId("sorteio-lista-texto"), "3, 7, 12-20, 41, 58, 90");
      await ir(page, page.getByTestId("sorteio-lista-prova"));
      await legenda(page, T("Vê logo quantos números entram", "See at once how many numbers are included"), 2400);
      await escrever(page, page.getByTestId("sorteio-semente"), "drand:5000000:abcdef");
      await clicar(page, page.getByTestId("sorteio-sortear"));
      await ir(page, page.getByTestId("sorteio-prova"));
      await legenda(page, T("A ligação leva só números, nunca nomes", "The link carries only numbers, never names"), 2400);
    },
  },
```

## Cena do vídeo do sorteio em ecrã inteiro (#501), a pôr em `e2e/videos.spec.ts`

Entra na lista `CENAS`, depois da do sorteio, no mesmo commit que os vídeos `web_palco_pt.mp4`/`web_palco_en.mp4` e que a
`Funcionalidade("palco", …)` do comentário em `core/tutorial.py`.

```ts
  {
    id: "palco",
    rodar: async (page, T, lg) => {
      await page.goto(lg === "pt" ? "/sorteio" : `/${lg}/sorteio`);
      await expect(page.getByTestId("sorteio-sortear")).toBeVisible();
      await legenda(page, T("Sorteio em ecrã inteiro, para projetar", "Full-screen draw, to project"), 2000);
      await escrever(page, page.getByTestId("sorteio-n"), "2");
      await escrever(page, page.getByTestId("sorteio-semente"), "drand:5000000:abcdef");
      await escrever(page, page.getByTestId("sorteio-palco-titulo"), T("Rifa da Turma", "Class raffle"));
      await clicar(page, page.getByTestId("sorteio-palco"));
      await expect(page.getByTestId("palco-vencedor")).toBeVisible({ timeout: 8000 });
      await legenda(page, T("Um prémio de cada vez", "One prize at a time"), 2400);
      await clicar(page, page.getByTestId("palco-avancar"));
      await expect(page.getByTestId("palco-vencedor")).toBeVisible({ timeout: 8000 });
      await legenda(page, T("Enter ou Espaço avança, Esc sai", "Enter or Space moves on, Esc leaves"), 2400);
      await clicar(page, page.getByTestId("palco-avancar"));
      await legenda(page, T("No fim, todos os números", "At the end, all the numbers"), 2400);
    },
  },
```

## Cena do vídeo do texto no verso (#504), a pôr em `e2e/videos.spec.ts`

Entra na lista `CENAS`, depois da das séries, no mesmo commit que os vídeos `web_verso_pt.mp4`/`web_verso_en.mp4` e que a
`Funcionalidade("verso", …)`, pela mesma razão que a da cartela.

```ts
  {
    id: "verso",
    template: UMA_RIFA,
    rodar: async (page, T) => {
      await legenda(page, T("Texto no verso do bilhete", "Text on the back of the ticket"));
      await escrever(page, page.getByTestId("verso"), T("Os prémios levantam-se até 31 de janeiro na sede.", "Collect prizes by January 31 at the club."));
      await legenda(page, T("Escreva as regras ou os contactos", "Type the rules or the contact details"), 1800);
      await expect(page.getByTestId("resumo")).toContainText(T("frente e verso", "double-sided"));
      await clicar(page, page.getByTestId("previa"));
      await expect(page.getByTestId("titulo-visor")).toContainText("0001");
      await legenda(page, T("Depois de cada folha vem a do verso: imprima dos dois lados", "Each sheet is followed by its back: print on both sides"), 3600);
    },
  },
```

## Cena do vídeo das folhas picotadas (#505), a pôr em `e2e/videos.spec.ts`

Entra na lista `CENAS`, no mesmo commit que os vídeos `web_picotadas_pt.mp4`/`web_picotadas_en.mp4` e que a
`Funcionalidade("picotadas", …)`, pela mesma razão que a da cartela.

```ts
  {
    id: "picotadas",
    template: UMA_RIFA,
    rodar: async (page, T) => {
      await legenda(page, T("Folhas já picotadas", "Pre-perforated sheets"));
      await page.getByTestId("picotada").selectOption("a4-85x54");
      await legenda(page, T("Escolha o formato pelas medidas", "Pick the format by its size"), 2000);
      await escrever(page, page.getByTestId("desvio_x"), "1,5");
      await legenda(page, T("Imprima a página de teste e escreva quanto desviar", "Print the test page and type how far to shift"), 2400);
      await clicar(page, page.getByTestId("previa"));
      await expect(page.getByTestId("titulo-visor")).toContainText("0001");
      await legenda(page, T("Cada rifa cai no seu cartão", "Each ticket lands on its card"), 3600);
    },
  },
```

## Cena do vídeo de numerar de 2 em 2 e sufixo (#503), a pôr em `e2e/videos.spec.ts`

Entra na lista `CENAS`, depois da das séries, no mesmo commit que os vídeos `web_passo_pt.mp4`/`web_passo_en.mp4` e que a
`Funcionalidade("passo", …)`, pela mesma razão que a da cartela.

```ts
  {
    id: "passo",
    template: UMA_RIFA,
    rodar: async (page, T) => {
      await legenda(page, T("Numerar de 2 em 2 e sufixo", "Count by 2 and suffix"));
      await escrever(page, page.getByTestId("ate"), "100");
      await escrever(page, page.getByTestId("passo"), "2");
      await legenda(page, T("«De quanto em quanto»: 2", "“Count by”: 2"), 1600);
      await escrever(page, page.getByTestId("sufixo"), "-A");
      await legenda(page, T("«Sufixo»: um texto depois dos algarismos", "“Suffix”: a text after the digits"), 1600);
      await expect(page.getByTestId("resumo")).toContainText("0099-A");
      await legenda(page, T("O resumo diz o último que existe: 0099-A", "The summary shows the last one that exists: 0099-A"), 2400);
      await clicar(page, page.getByTestId("previa"));
      await expect(page.getByTestId("titulo-visor")).toContainText("0003-A");
      await legenda(page, T("Só saem os ímpares, no bilhete e no talão", "Only odd numbers are printed, on the ticket and on the stub"), 3600);
    },
  },
```

## Cena do vídeo dos crachás e certificados (#514), a pôr em `e2e/videos.spec.ts`

Entra na lista `CENAS`, depois da da cartela, no mesmo commit que os vídeos `web_crachas_pt.mp4`/`web_crachas_en.mp4` e que a
`Funcionalidade("crachas", …)`, pela mesma razão que a da cartela. Os nomes do vídeo são inventados.

```ts
  {
    id: "crachas",
    rodar: async (page, T, lg) => {
      await page.goto(lg === "pt" ? "/crachas-e-certificados" : `/${lg}/crachas-e-certificados`);
      await legenda(page, T("Crachás, certificados e marcadores", "Badges, certificates and place cards"), 2000);
      await page.getByTestId("crachas-nomes").fill("Ana Sá\nRui Gomes\nBeatriz Lima");
      await escrever(page, page.getByTestId("crachas-evento"), T("Festa da Escola", "School party"));
      await ir(page, page.getByTestId("crachas-previa"));
      await legenda(page, T("Dez crachás por folha, com marcas de corte", "Ten badges per sheet, with cut marks"), 2400);
      await clicar(page, page.getByTestId("crachas-tipo-mesa"));
      await legenda(page, T("Marcadores de mesa, para dobrar", "Folding table place cards"), 2400);
      await clicar(page, page.getByTestId("crachas-tipo-certificado"));
      await legenda(page, T("Certificados com data e assinatura", "Certificates with date and signature"), 2400);
      await ir(page, page.getByTestId("crachas-pdf"));
      await legenda(page, T("Um só PDF; a lista não é guardada", "A single PDF; the list is not stored"), 2400);
    },
  },
```

## Cena do vídeo do quadro de números (#502), a pôr em `e2e/videos.spec.ts`

Entra na lista `CENAS`, depois da de sortear só os vendidos, no mesmo commit que os vídeos `web_quadro_pt.mp4`/`web_quadro_en.mp4` e que a
`Funcionalidade("quadro", …)` do comentário em `core/tutorial.py`.

```ts
  {
    id: "quadro",
    rodar: async (page, T, lg) => {
      await page.goto(lg === "pt" ? "/quadro-de-numeros" : `/${lg}/quadro-de-numeros`);
      const numero = (n: number) => page.locator(`.quadro-grelha [data-n="${n}"]`);
      await expect(numero(1)).toBeVisible();
      await legenda(page, T("Quadro de números livres e ocupados", "Board of free and taken numbers"), 2000);
      for (const n of [3, 7, 12]) await clicar(page, numero(n));
      await escrever(page, page.getByTestId("quadro-nome"), "Ana");
      await legenda(page, T("Os nomes ficam só no seu aparelho", "Names stay only on your device"), 2200);
      await clicar(page, page.getByTestId("quadro-fazer-imagem"));
      await ir(page, page.getByTestId("quadro-imagens"));
      await legenda(page, T("A imagem mostra só números", "The image shows only numbers"), 2400);
      await clicar(page, page.getByTestId("quadro-sortear"));
      await ir(page, page.getByTestId("sorteio-lista-prova"));
      await legenda(page, T("No fim, sorteie só entre os ocupados", "At the end, draw only among the taken ones"), 2400);
    },
  },
```

## Cena do vídeo da imagem do sorteio (#511), a pôr em `e2e/videos.spec.ts`

Entra na lista `CENAS`, depois da do sorteio em ecrã inteiro, no mesmo commit que os vídeos `web_sorteio_imagem_pt.mp4`/`web_sorteio_imagem_en.mp4`
e que a `Funcionalidade("sorteio_imagem", …)` do comentário em `core/tutorial.py`.

```ts
  {
    id: "sorteio_imagem",
    rodar: async (page, T, lg) => {
      await page.goto(lg === "pt" ? "/sorteio" : `/${lg}/sorteio`);
      await expect(page.getByTestId("sorteio-sortear")).toBeVisible();
      await legenda(page, T("Imagem do resultado para as redes sociais", "A result image for social media"), 2000);
      await escrever(page, page.getByTestId("sorteio-n"), "3");
      await escrever(page, page.getByTestId("sorteio-semente"), "drand:5000000:abcdef");
      await escrever(page, page.getByTestId("sorteio-palco-titulo"), T("Rifa da Turma", "Class raffle"));
      await clicar(page, page.getByTestId("sorteio-sortear"));
      await clicar(page, page.getByTestId("sorteio-imagem-fazer"));
      await ir(page, page.getByTestId("sorteio-imagem-previa"));
      await legenda(page, T("Quadrada ou vertical, sem nomes", "Square or vertical, without names"), 2400);
      await ir(page, page.getByTestId("sorteios-feitos"));
      await legenda(page, T("Os sorteios ficam neste aparelho", "Draws stay on this device"), 2400);
    },
  },
```

## Cena do vídeo do comprovativo em imagem (#508), a pôr em `e2e/videos.spec.ts`

Entra na lista `CENAS`, depois da `whatsapp`, no mesmo commit que os vídeos `web_comprovativo_pt.mp4`/`web_comprovativo_en.mp4` e que a
`Funcionalidade("comprovativo", …)` do comentário em `core/tutorial.py`.

```ts
  {
    id: "comprovativo",
    rodar: async (page, T, lg) => {
      await page.goto(lg === "pt" ? "/criar" : `/${lg}/criar`);
      await escrever(page, page.getByTestId("nome"), T("Rifa da Turma", "Class raffle"));
      await clicar(page, page.getByTestId("abrir-mensagem-comprador"));
      await legenda(page, T("Comprovativo do bilhete em imagem", "Ticket receipt as an image"), 2000);
      await escrever(page, page.getByTestId("msg-comprador-numero"), "0047");
      await escrever(page, page.getByTestId("msg-comprador-quando"), T("sábado às 20h", "Saturday at 8pm"));
      await clicar(page, page.getByTestId("comprovativo-fazer"));
      await ir(page, page.getByTestId("comprovativo-previa"));
      await legenda(page, T("Sem o nome do comprador nem preço", "No buyer name and no price"), 2600);
      await ir(page, page.getByTestId("comprovativo-descarregar"));
      await legenda(page, T("Partilhe ou descarregue; não substitui o bilhete em papel", "Share or download; it does not replace the paper ticket"), 2800);
    },
  },
```

## Cena do vídeo de sortear nomes (#510), a pôr em `e2e/videos.spec.ts`

Entra na lista `CENAS`, depois da da imagem do sorteio, no mesmo commit que os vídeos `web_nomes_pt.mp4`/`web_nomes_en.mp4` e que a
`Funcionalidade("nomes", …)` do comentário em `core/tutorial.py`.

```ts
  {
    id: "nomes",
    rodar: async (page, T, lg) => {
      await page.goto(lg === "pt" ? "/sorteio" : `/${lg}/sorteio`);
      await clicar(page, page.getByTestId("sorteio-de-nomes"));
      await legenda(page, T("Sortear nomes", "Draw names"), 2000);
      await page.getByTestId("nomes-lista").fill("Ana\nBruno\nCarla\nDiogo\nEva\nFilipe\nGabriela\nHugo");
      await legenda(page, T("Cole a lista, um nome por linha", "Paste the list, one name per line"), 2400);
      await escrever(page, page.getByTestId("nomes-codigo"), "drand:5000000:abcdef");
      await clicar(page, page.getByTestId("nomes-palco"));
      await expect(page.getByTestId("palco-vencedor")).toBeVisible({ timeout: 10000 });
      await legenda(page, T("A roleta para no nome já calculado", "The wheel stops at the name already worked out"), 2400);
      await clicar(page, page.getByTestId("palco-avancar"));
      await ir(page, page.getByTestId("nomes-aviso"));
      await legenda(page, T("Os nomes só vão na ligação se quiser", "Names only go in the link if you want"), 2400);
      await clicar(page, page.getByTestId("nomes-tirar"));
      await legenda(page, T("Tire quem já saiu e sorteie outra vez", "Remove who was drawn and draw again"), 2400);
    },
  },
```

## Cena do vídeo dos cartões de bingo (#513), a pôr em `e2e/videos.spec.ts`

Entra na lista `CENAS`, depois da dos crachás, no mesmo commit que os vídeos `web_bingo_pt.mp4`/`web_bingo_en.mp4` e que a
`Funcionalidade("bingo", …)` do comentário em `core/tutorial.py`, pela mesma razão que a da cartela.

```ts
  {
    id: "bingo",
    rodar: async (page, T, lg) => {
      await page.goto(lg === "pt" ? "/cartoes-de-bingo" : `/${lg}/cartoes-de-bingo`);
      await legenda(page, T("Cartões de bingo e sorteador", "Bingo cards and number caller"), 2000);
      await escrever(page, page.getByTestId("bingo-evento"), T("Festa da Escola", "School party"));
      await ir(page, page.getByTestId("bingo-previa"));
      await legenda(page, T("Todos diferentes, com número e código", "All different, with a number and a code"), 2400);
      await ir(page, page.getByTestId("bingo-abrir-palco"));
      await clicar(page, page.getByTestId("bingo-abrir-palco"));
      for (let i = 0; i < 5; i++) await clicar(page, page.getByTestId("bingo-palco-tirar"));
      await legenda(page, T("Para projetar, com voz", "For the big screen, with voice"), 2400);
      await clicar(page, page.getByTestId("bingo-palco-conferir"));
      await escrever(page, page.getByTestId("bingo-conferir-n"), "12");
      await legenda(page, T("Escreva o número do cartão para o conferir", "Type the card number to check it"), 2400);
      await clicar(page, page.getByTestId("bingo-palco-fechar"));
    },
  },
```

## Cena do vídeo de pôr o sorteio noutro site (#512), a pôr em `e2e/videos.spec.ts`

Entra na lista `CENAS`, depois da de sortear nomes, no mesmo commit que os vídeos `web_sorteio_site_pt.mp4`/`web_sorteio_site_en.mp4` e que a
`Funcionalidade("sorteio_site", …)` do comentário em `core/tutorial.py`.

```ts
  {
    id: "sorteio_site",
    rodar: async (page, T, lg) => {
      await page.goto(lg === "pt" ? "/sorteio" : `/${lg}/sorteio`);
      await legenda(page, T("Pôr o sorteio no seu site", "Put the draw on your website"), 2000);
      await page.getByTestId("sorteio-n").fill("3");
      await escrever(page, page.getByTestId("sorteio-semente"), "drand:5000000:abcdef");
      await clicar(page, page.getByTestId("sorteio-sortear"));
      await clicar(page, page.getByTestId("sorteio-site"));
      await legenda(page, T("Copie o código HTML", "Copy the HTML code"), 2400);
      const codigo = await page.getByTestId("sorteio-site-codigo").inputValue();
      await clicar(page, page.getByTestId("sorteio-site-copiar"));
      await page.goto(/src="([^"]+)"/.exec(codigo)?.[1]?.replaceAll("&amp;", "&") ?? "");
      await expect(page.getByTestId("incorporado-resultado")).toBeVisible();
      await legenda(page, T("É isto que aparece no seu site", "This is what appears on your website"), 2400);
      await ir(page, page.getByTestId("incorporado-conferir"));
      await legenda(page, T("Qualquer pessoa pode confirmar o resultado", "Anyone can check the result"), 2400);
    },
  },
```

## Cena do vídeo do código de barras (#506), a pôr em `e2e/videos.spec.ts`

Entra na lista `CENAS`, no mesmo commit que os vídeos `web_barras_pt.mp4`/`web_barras_en.mp4` e que a `Funcionalidade("barras", …)`, pela mesma razão que a da cartela.

```ts
  {
    id: "barras",
    rodar: async (page, T) => {
      await legenda(page, T("Código de barras no bilhete", "Barcode on the ticket"));
      await clicar(page, page.getByTestId("galeria").locator("summary"));
      await clicar(page, page.getByTestId("galeria-usar"));
      await expect(page.getByTestId("barras")).toBeVisible();
      await clicar(page, page.getByTestId("barras"));
      await legenda(page, T("Um leitor escreve o número por si. Não é o QR", "A scanner types the number for you. Not the QR code"), 2600);
      await clicar(page, page.getByTestId("previa"));
      await legenda(page, T("Imprima a 100 %", "Print at 100%"), 3600);
    },
  },
```

## Cena do vídeo do nome em cada bilhete (#507), a pôr em `e2e/videos.spec.ts`

Entra na lista `CENAS`, no mesmo commit que os vídeos `web_textos_pt.mp4`/`web_textos_en.mp4` e que a `Funcionalidade("textos", …)`, pela mesma razão que a da cartela.
Os nomes são inventados: nunca gravar com uma lista a sério.

```ts
  {
    id: "textos",
    rodar: async (page, T) => {
      await legenda(page, T("Um nome em cada bilhete", "A name on each ticket"));
      await clicar(page, page.getByTestId("galeria").locator("summary"));
      await clicar(page, page.getByTestId("galeria-usar"));
      await clicar(page, page.getByTestId("dialogo-ok")); // o bilhete de exemplo
      await escrever(page, page.getByTestId("ate"), "5");
      const lista = T("Nome;Mesa\nAna Exemplo;1\nRui Modelo;1\nEva Amostra;2\nIvo Ensaio;2\nLia Teste;3\n", "Name;Table\nAnn Example;1\nRay Model;1\nEve Sample;2\nIan Trial;2\nLee Test;3\n");
      await page.getByTestId("abrir-textos").setInputFiles({ name: T("convidados.csv", "guests.csv"), mimeType: "text/csv", buffer: Buffer.from(lista) });
      await legenda(page, T("Cada linha da folha de cálculo dá um bilhete", "Each spreadsheet row makes one ticket"), 2600);
      await page.getByTestId("textos-y").fill("70");
      await expect(page.getByTestId("visor")).toHaveAttribute("src", /^blob:/);
      await legenda(page, T("A lista não fica guardada", "The list is not stored"), 3600);
    },
  },
```

## Cena do vídeo das pulseiras numeradas (#516), a pôr em `e2e/videos.spec.ts`

Entra na lista `CENAS`, no mesmo commit que os vídeos `web_pulseiras_pt.mp4`/`web_pulseiras_en.mp4` e que a `Funcionalidade("pulseiras", …)`, pela mesma razão que a da cartela.

```ts
  {
    id: "pulseiras",
    rodar: async (page, T) => {
      await legenda(page, T("Pulseiras numeradas", "Numbered wristbands"));
      await clicar(page, page.getByTestId("numeradas").locator("summary"));
      await page.getByTestId("numeradas-formato").selectOption("pulseira");
      await legenda(page, T("Escolha «Pulseira de papel»: a ponta da cola fica em branco", "Pick “Paper wristband”: the glue end stays blank"), 3000);
      await clicar(page, page.getByTestId("numeradas-usar"));
      await clicar(page, page.getByTestId("previa"));
      await legenda(page, T("Imprima a 100 %, recorte e cole", "Print at 100%, cut out and glue"), 3600);
    },
  },
```

## Pulseiras numeradas (#516): falta a prova em papel

As medidas vêm do molde da ID&C (19 × 256 mm; ver o comentário em `core/etiquetas.py`). O dono tem de imprimir uma folha a 100 %, recortar, colar uma pulseira e confirmar que o número se lê com ela posta.
    },
  },
```

## Cena do vídeo das folhas de organização (#515), a pôr em `e2e/videos.spec.ts`

Entra na lista `CENAS`, depois da dos cartões de bingo, no mesmo commit que os vídeos `web_organizacao_pt.mp4`/`web_organizacao_en.mp4` e que a
`Funcionalidade("organizacao", …)` do comentário em `core/tutorial.py`, pela mesma razão que a da cartela. Os nomes do vídeo são inventados.

```ts
  {
    id: "organizacao",
    rodar: async (page, T, lg) => {
      await page.goto(lg === "pt" ? "/folhas-de-organizacao" : `/${lg}/folhas-de-organizacao`);
      await legenda(page, T("Presenças, tarefas e quem leva o quê", "Attendance, tasks and who brings what"), 2000);
      await escrever(page, page.getByTestId("org-evento"), T("Festa da Escola", "School party"));
      await clicar(page, page.getByTestId("org-tipo-tarefas"));
      await escrever(page, page.getByTestId("org-celula-0-1"), "Ana");
      await ir(page, page.getByTestId("org-previa"));
      await legenda(page, T("Preencha, ou imprima em branco", "Fill it in, or print it blank"), 2400);
      await ir(page, page.getByTestId("org-pdf"));
    },
  },
```

## Cena do vídeo do convite e agenda (#517), a pôr em `e2e/videos.spec.ts`

Entra na lista `CENAS`, depois da do cartaz, no mesmo commit que os vídeos `web_agenda_pt.mp4`/`web_agenda_en.mp4` e que a
`Funcionalidade("agenda", ("web",), "web_cartaz_titulo")`, pela mesma razão que a da cartela.

```ts
  {
    id: "agenda",
    caminho: "/cartaz",
    rodar: async (page, T) => {
      await legenda(page, T("Imagem para o telemóvel e agenda", "Phone image and calendar"));
      await escrever(page, page.getByTestId("cartaz-titulo"), T("Festa de Verão", "Summer party"));
      await clicar(page, page.getByTestId("cartaz-data"));
      await clicar(page, page.getByTestId("cartaz-data-hoje"));
      await escrever(page, page.getByTestId("cartaz-hora-inicio"), "19:00");
      await legenda(page, T("Imagem quadrada ou vertical, com o desenho do cartaz", "Square or vertical image, with the poster's design"), 2400);
      await clicar(page, page.getByTestId("cartaz-quadrada"));
      await legenda(page, T("O ficheiro abre na agenda do telemóvel ou do computador", "The file opens in your phone or computer calendar"), 3000);
      await clicar(page, page.getByTestId("cartaz-agenda"));
    },
  },
```

## Cena do vídeo do mapa de mesas (#518), a pôr em `e2e/videos.spec.ts`

Entra na lista `CENAS` no mesmo commit que os vídeos `web_mesas_pt.mp4`/`web_mesas_en.mp4` e que a `Funcionalidade("mesas", …)` do comentário
em `core/tutorial.py`.

```ts
  {
    id: "mesas",
    rodar: async (page, T, lg) => {
      await page.goto(lg === "pt" ? "/mapa-de-mesas" : `/${lg}/mapa-de-mesas`);
      await legenda(page, T("Mapa de mesas para o jantar", "Table plan for your dinner"), 2000);
      await escrever(page, page.getByTestId("mesas-nomes"), "Ana\nRui\nEva\nJoão\nMarta\nPedro");
      await clicar(page, page.getByTestId("mesas-juntar"));
      await escrever(page, page.getByTestId("mesas-quantas"), "2");
      await escrever(page, page.getByTestId("mesas-lugares"), "4");
      await legenda(page, T("Os nomes ficam só no seu aparelho", "Names stay only on your device"), 2200);
      await clicar(page, page.getByTestId("mesas-sentar"));
      await ir(page, page.getByTestId("mesas-zonas"));
      await page.getByRole("combobox", { name: /Ana/ }).selectOption("2");
      await legenda(page, T("Mude alguém de mesa quando quiser", "Move anyone to another table"), 2400);
      await ir(page, page.getByTestId("mesas-imprimir"));
      await legenda(page, T("No fim, imprima o mapa e a lista", "Then print the plan and the list"), 2400);
    },
  },
```

## Cena do vídeo das equipas, pares e amigo secreto (#519), a pôr em `e2e/videos.spec.ts`

Entra na lista `CENAS` no mesmo commit que os vídeos `web_grupos_pt.mp4`/`web_grupos_en.mp4` e que a `Funcionalidade("grupos", …)` do comentário
em `core/tutorial.py`.

```ts
  {
    id: "grupos",
    caminho: "/sorteio?grupos",
    rodar: async (page, T) => {
      await legenda(page, T("Equipas, pares e amigo secreto", "Teams, pairs and Secret Santa"), 2000);
      await escrever(page, page.getByTestId("grupos-lista"), "Ana\nRui\nEva\nJoão\nMarta\nPedro");
      await clicar(page, page.getByTestId("grupos-sortear"));
      await ir(page, page.getByTestId("grupos-saida"));
      await legenda(page, T("No amigo secreto, cada pessoa recebe a sua ligação", "In Secret Santa, each person gets their own link"), 2400);
      await clicar(page, page.getByTestId("grupos-amigo"));
      await page.getByTestId("regra-quem").selectOption("Ana");
      await page.getByTestId("regra-nao").selectOption("Rui");
      await clicar(page, page.getByTestId("regra-juntar"));
      await clicar(page, page.getByTestId("grupos-sortear"));
      await ir(page, page.getByTestId("amigo-lista"));
      await legenda(page, T("Aqui não se vê quem calhou a quem", "Who drew whom is never shown here"), 2600);
    },
  },
```
