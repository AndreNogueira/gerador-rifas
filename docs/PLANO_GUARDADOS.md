# Plano: "Os meus guardados" — algarismos + template + opções entre sessões, sem contas (2026-12-22)

Planeado numa sessão na nuvem a pedido do dono, para ser **implementado noutra sessão** (fica aqui tudo o que foi decidido,
para não se perder nada entre sessões). Não tem nenhum PR aberto ainda.

## 1. Porquê

`AGENTS.md` §2 lista como «falta»: *"guardar os algarismos entre sessões (a app Windows lembra o ficheiro)"*. A app Windows já
tem uma memória simples (um só "último usado", via `config.json`/`core/config.py::preferencias()`/`para_gravar()` — mas só para
**1** preferência global, e sem o ficheiro dos algarismos em si, só o caminho). A webapp não tem nada disto: cada visita começa do
zero.

Isto surgiu de uma análise mais ampla ao risco de criar já contas de utilizador (login por e-mail+password ou OAuth), pedida pelo
dono no mesmo dia — ver `docs/PENDENTE.md` §2, nota de 2026-12-22. Conclusão dessa análise: **não é boa altura para contas**
(sem dado pessoal nenhum guardado hoje = sem superfície de roubo; contas trariam essa superfície do zero, antes de as Fases 0/1
do `docs/PLANO_PRODUTO.md` terem validado procura, e antes do parecer jurídico sobre rifas em Portugal). Mas a única necessidade
concreta identificada — lembrar o que já se usou numa rifa anterior — **não precisa de contas**: dá para resolver de forma leve.
Este documento é esse desenho.

## 2. Decisões já tomadas (perguntadas ao dono nesta conversa, não as repitas)

| Pergunta | Decisão |
|---|---|
| O que guardar | **Tudo**: template + algarismos + opções (`inicio`, `fim`, `por_ficheiro`, `digitos`, `prefixos`, `saltar`, `cor_serie`, `cor_numeros`, **e também `nome`** — o nome do ficheiro de saída, escrito pelo utilizador) |
| Onde guardar | **As duas**: localmente no browser (IndexedDB, com os ficheiros) **e** um código no servidor (só as opções, nunca ficheiros) |
| Comportamento | **Explícito**: botões "Guardar para a próxima vez" / "Os meus guardados" — nunca automático/silencioso |
| Quantos guardados | **Vários, com nome** (ex.: "Rifa de Natal", "Rifa da escola") — não um só slot que se substitui sempre |
| Vale a pena o código do servidor já, dado que só guarda opções? | **Sim, as duas partes no mesmo bloco/PR** |
| TTL do código no servidor | **90 dias**, depois apaga-se sozinho |
| Paridade na app Windows | **Sim, a sério**: a app Windows ganha também vários guardados com nome (não só justificação formal) — ver §5 |

## 3. O conflito que isto teve de resolver primeiro

Há uma promessa pública já feita (FAQ + política de privacidade, 22 línguas — `src/web/faq.py`, `seo_textos.py`,
citada em `docs/AUDITORIA_SEO_TECNICA.md` como "ativo de confiança real"):

> *"O template e os algarismos servem só para gerar as suas rifas e são apagados do servidor passados {min} minutos sem
> atividade, ou quando carrega em «Limpar tudo»."*

Guardar ficheiros no servidor para além da sessão **quebraria isto**. Por isso a decisão (§2) é um híbrido: os **ficheiros**
(template, algarismos) nunca saem do dispositivo do utilizador (só IndexedDB, nunca servidor); o **código do servidor** guarda
só as opções (texto/números, nada que a promessa cubra). A promessa fica intacta sem ter de reescrever nada do que já existe —
mas a política de privacidade precisa de uma secção **nova** a explicar este código (ver §6).

## 4. Núcleo partilhado — `src/core/guardados.py` (novo módulo)

Lógica pura, sem IO (sem Windows, sem FastAPI — `tests/test_core_puro.py` tem de continuar a passar). Usado pela app Windows e
pela webapp, cada uma com o seu próprio armazenamento:

- Estrutura `Guardado`: `nome`, `inicio`, `fim`, `por_ficheiro`, `digitos`, `prefixos`, `saltar`, `cor_serie`, `cor_numeros`,
  `nome_saida`, `papel`, `modo`, `margem`, `atualizado_em`.
- Validação do nome: não vazio, **até 60 carateres** (default meu, a confirmar/ajustar ao implementar).
- Limite máximo de guardados por utilizador/dispositivo: **proponho 20** (default meu, a confirmar/ajustar ao implementar) —
  evita crescimento sem fim; mostrar mensagem amigável ao atingir o limite ("apague um guardado antes de criar outro").

## 5. App Windows (`app/`) — paridade real

Estende o `config.json`/`core/config.py` atual (que hoje só lembra 1 preferência global) para uma **lista de guardados com
nome**, cada um com o caminho real dos algarismos (fica no disco do utilizador, como já acontece hoje — sem o problema de
privacidade do browser, porque a app já tem acesso real ao sistema de ficheiros). Guardar em `guardados.json` (ou secção nova
dentro do próprio `config.json`) na pasta `RIFAS_DADOS`.

- UI nova em `app/extras.py` (ou onde fizer mais sentido no menu "Extras"): lista de guardados, "Guardar como…", "Usar",
  "Apagar", "Renomear".
- Testes: lógica do `core/guardados.py` é testável normalmente (Linux incluído); a UI só é verificável com Windows e ecrã —
  **local-only**, como o resto da regra §4.4 do `AGENTS.md` para a app Windows.
- Ficheiros a tocar: `app/extras.py`, `app/testes/teste_extras.py`, `tests/test_windows_extras.py`.

## 6. Webapp — parte local (IndexedDB)

Módulo novo `src/web/frontend/src/guardados.ts`: **IndexedDB nativo, sem dependência nova** (o projeto evita dependências de
frontend além de `react`/`react-dom` em produção). Esquema: um registo por nome, com os bytes do template, os bytes dos
algarismos e as opções.

- UI: botão "Guardar para a próxima vez" (pede o nome) perto do upload; ecrã "Os meus guardados" (lista com data, "Usar" e
  "Apagar"; confirmação antes de substituir um nome já existente ou de apagar).
- "Usar": repõe as opções no formulário e volta a enviar os ficheiros guardados para os endpoints de upload **já existentes**
  (como se fosse um upload novo). Primeiro os ficheiros e só depois as opções (`formulario.ts::repor`): um template novo traz os
  seus algarismos e a folha por omissão.
- "Guardar": os ficheiros vêm da própria sessão (`GET /api/sessoes/{id}/ficheiro/template|algarismos`, só com o id dela e
  `no-store`), porque a página pode ter sido recarregada ou o template ter vindo da galeria, do editor, dos vales ou das
  etiquetas (#328). O servidor não guarda nada a mais: acabada a sessão, acabam os ficheiros. O logótipo não fica no guardado
  (só a posição e o tamanho dele).
- Uma opção nova em `Campos` entra também em `core.guardados` (`OPCOES_RECENTES`), `GuardadoCampos` e `guardados.ts` (exceção: `verso`, que pode ter contactos e não vai no `GuardadoCampos`)
  (`tests/test_web_guardados.py` verifica-o nos dois primeiros); um guardado antigo, sem ela, deixa o formulário como está.
- Risco a avisar no texto da funcionalidade: o Safari/iOS pode apagar o IndexedDB sozinho se o telemóvel ficar com pouco
  espaço — isto não é um backup garantido.
- Testes: Vitest para `guardados.ts` (precisa de mock de IndexedDB — avaliar se vale a pena uma dependência de *dev* como
  `fake-indexeddb`, já que é só de teste, não de produção) + e2e (`pnpm e2e -g guardados`) cobrindo guardar → recarregar
  página → usar.

## 7. Webapp — parte servidor (código, só opções, sem ficheiros)

- Tabela nova (Neon em produção / SQLite local sem `DATABASE_URL`, padrão já usado por `metricas.py`):
  `guardados_codigo(codigo TEXT PK, nome TEXT, opcoes JSONB, criado_em BIGINT)`. **Nunca guarda bytes de ficheiro.**
- Código gerado com `secrets.token_urlsafe` (mesmo padrão de `src/web/chaves_api.py`).
- Rotas novas: `POST /api/guardados/codigo` (opções+nome → código) e `GET /api/guardados/codigo/{codigo}` (devolve
  opções+nome). Rate limit "leve" (`RATE_LEVES_POR_MIN`), como as outras rotas leves.
- Limpeza: estender a `_limpeza_periodica` já existente em `src/web/app.py` para apagar códigos com mais de 90 dias.
- UI: depois de "Guardar para a próxima vez", oferecer "Quer usar isto noutro telemóvel ou computador? O seu código: ABCD-1234"
  (deixar claro que ainda é preciso voltar a carregar o template e os algarismos nesse outro aparelho). No ecrã "Os meus
  guardados", um campo para colar um código de outro aparelho.
- Testes: `tests/test_web_guardados.py` novo — rota, TTL, limpeza, e um teste de privacidade explícito confirmando que nunca
  se guarda nenhum byte de ficheiro, só os campos de opções (no espírito de `tests/test_web_observabilidade.py`).

## 8. Textos, i18n e regra §4.4 do `AGENTS.md`

Isto é uma funcionalidade nova visível ao utilizador → dispara a regra "tutorial + vídeo + changelog + Windows" do
`AGENTS.md` §4.4:

- Chaves novas (22 línguas): botões, confirmações (substituir/apagar), "guardado com sucesso", "o seu código:", "cole aqui o
  código", erro de limite atingido. Atualizar `tests/test_i18n.py`/`tests/test_web_api.py` (contagem de chaves).
- Tópico novo em `core/tutorial.py::FUNCIONALIDADES` (plataformas `web` **e** `windows`, já que a paridade é real) +
  `core/idiomas/tutoriais.py` nas 22 línguas.
- Vídeo: web em pt/en (gravável nesta sessão/numa sessão na nuvem, como os outros); Windows em pt/en — **local-only**.
- Changelog: entrada na secção `4.0.0` já aberta (22 línguas) — **não** sobe `VERSAO`, seguindo a regra da Fase 4.0 em curso
  no `AGENTS.md` §6 (confirmar se essa nota ainda está em vigor quando isto for implementado).

## 9. Política de privacidade (nova secção, 22 línguas)

Explicar a diferença, claramente, entre:
- O que fica **só no browser** do utilizador (IndexedDB) — nunca sai do dispositivo, nunca o servidor o vê.
- O que o **código do servidor** guarda, se o utilizador pedir um — só as opções (números, cores, nome do ficheiro de saída),
  **nunca ficheiros**, até 90 dias, apagável a qualquer momento (apagando o guardado local que o gerou, ou deixando expirar).

Seguir o padrão já usado para outras secções opcionais (ex.: `web_assinatura`) em `legal_*.py`.

## 10. Ordem sugerida (para não bloquear)

1. `core/guardados.py` (todos os passos seguintes dependem disto).
2. Em paralelo: webapp local (IndexedDB + UI) · webapp servidor (código) · app Windows.
3. Por último: i18n + tutorial + vídeo + changelog + privacidade — só depois dos campos/textos estarem fechados nas 3
   plataformas (evita retrabalho de tradução).

## 11. Modelo por bloco

Tudo isto é **Sonnet** — é CRUD sobre padrões já existentes no projeto (`chaves_api.py`, `config.py`,
`_limpeza_periodica`), sem decisão de arquitetura nova por tomar (já foi tomada nesta conversa, ver §2–3). Não há
justificação para Opus aqui, a menos que surja alguma dúvida de desenho não prevista neste documento.

## 12. Antes de começar a implementar

Confirmar com o dono, ao abrir a primeira sessão que pegue nisto:
- O limite de 20 guardados e os 60 carateres no nome (§4) — defaults meus, nunca confirmados a sério.
- Se a nota temporária da Fase 4.0 no `AGENTS.md` §6 ainda está em vigor (muda se o Changelog sobe `VERSAO` ou abre
  secção própria).
- Se entretanto já foi criada alguma infraestrutura relacionada (ex.: outra sessão pode ter mexido em `core/config.py` por
  outro motivo) — reler o código antes de desenhar os ficheiros exatos a tocar.
