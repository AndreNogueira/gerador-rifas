# API pública v1 (geração em lote)

Para automatizar: um lote de N pedidos de rifas a partir de **um só template**. Swagger em **`/api/v1/docs`** (contrato em `/api/v1/openapi.json`;
o Swagger interno do site, `/api/docs`, é outra coisa). Código: `src/web/api_v1.py`, chaves em `src/web/chaves_api.py`, testes em `tests/test_web_api_v1.py`.
Os nomes e descrições da API são em inglês (contrato público); as mensagens sobre o template e os números saem na língua do cabeçalho `X-Lingua`.

**Divulgação (issue #242):** página pública `/api-publica` (`seo._body_api`, `Api.tsx`, ligada no rodapé do site) explica em português simples o que
esta API faz e para quem é, e aponta para `/api/v1/docs`; sem formulário próprio de pedido de chave (o Swagger já tem o `POST /signup` abaixo pronto
a experimentar).

## Como o dono dá acesso

1. No Render: `ADMIN_TOKEN` definido (já é preciso para o painel). Com `DATABASE_URL` as chaves ficam no Neon; sem ela, num SQLite efémero.
2. Criar uma chave (aparece **uma única vez**; só o SHA-256 fica guardado):
   ```
   curl -c c.txt -H "Content-Type: application/json" -d '{"token":"<ADMIN_TOKEN>"}' https://<site>/api/admin/entrar
   curl -b c.txt -H "Content-Type: application/json" -d '{"nome":"Associação X","quota_dia":50000}' https://<site>/api/admin/chaves
   ```
3. Listar (`GET /api/admin/chaves`: prefixo e uso de hoje, nunca o segredo) e revogar (`DELETE /api/admin/chaves/<id>`, vale logo).

### Pedir uma chave sem contactar o dono (`POST /signup` e `POST /signup/claim`)

Sem `X-API-Key`, sem conta e sem e-mail (não se recolhe nenhum contacto):

```
curl -H "Content-Type: application/json" -d '{"name":"Associação X"}' https://<site>/api/v1/signup
# 201 -> {"id": "...", "claim_secret": "rcs_...", ...}        guardar o claim_secret: só aparece aqui
curl -H "Content-Type: application/json" -d '{"claim_secret":"rcs_..."}' https://<site>/api/v1/signup/claim
# 202 -> {"state": "pending", ...}                            ainda à espera do dono
# 200 -> {"state": "approved", "api_key": "rk_...", ...}      aprovado: a chave, uma única vez
```

1. O pedido fica pendente e o dono decide no painel (secção «Chaves da API pública», pedidos por decidir).
2. **Aprovar** fixa a quota (por omissão 2000 números/dia) mas **não cria nem mostra a chave**: o dono não tem nada a entregar. Recusar também não cria nada.
3. A chave **nasce no levantamento** e segue logo nessa resposta. Nunca esteve em claro na base: guarda-se só o SHA-256 da chave e, até ao levantamento,
   o do `claim_secret` (tabela `api_levantamentos`). A partir daí aparece em «Chaves ativas» e pode ser revogada.

- `404` igual para tudo o resto: segredo errado, pedido recusado, chave já levantada ou prazo passado (90 dias a contar do pedido). O `id` do pedido é só uma
  referência e não dá acesso a nada.
- Se a resposta com a chave se perder pelo caminho, não há segunda via: o dono revoga essa chave e faz-se outro pedido.
- Aprovar e levantar são transações: dois pedidos ao mesmo tempo nunca dão duas chaves e uma falha a meio não deixa nada por metade.
- Limites por IP: `/signup` 5 por minuto e 5 por hora (30 por hora no site todo); `/signup/claim` 10 por minuto. Respostas com `Cache-Control: no-store`.
- **Pedidos feitos antes de existir o `claim_secret`**: ao aprová-los a chave cria-se logo e aparece uma vez no painel, como dantes, para o dono a entregar.
- **Criar uma chave à mão** (acima) continua igual: a chave aparece uma vez ao dono.

## Fluxo de quem usa

```
curl -H "X-API-Key: rk_..." -H "Content-Type: application/json" https://<site>/api/v1/batches -d '{"items":[
   {"name":"Rifa Natal","first":1,"last":500,"digits":4,"per_file":100,"prefixes":["A-","B-"]},
   {"name":"Rifa Páscoa","first":1,"last":300}]}'                      # -> {"id": "...", "state": "waiting_files", ...}
curl -X PUT -H "X-API-Key: rk_..." --data-binary @template.pdf  https://<site>/api/v1/batches/<id>/template
curl -X PUT -H "X-API-Key: rk_..." --data-binary @digitos.png    https://<site>/api/v1/batches/<id>/digits
curl -X POST -H "X-API-Key: rk_..." https://<site>/api/v1/batches/<id>/start          # 202
curl -H "X-API-Key: rk_..." https://<site>/api/v1/batches/<id>                         # até state = done
curl -H "X-API-Key: rk_..." -o tudo.zip https://<site>/api/v1/batches/<id>/download
curl -X DELETE -H "X-API-Key: rk_..." https://<site>/api/v1/batches/<id>
```

Estados do lote: `waiting_files` → `ready` → `running` (`cancelling`) → `done` | `done_with_errors` | `failed` | `cancelled`.
Estados de cada item: `pending`, `queued` (à espera da vez do motor), `running`, `done`, `errors`, `failed`, `cancelled`.
Ordem dos números de cada item (`order`): `"sheet"` (por omissão, seguidos ao longo de cada folha) ou `"stack"` (por pilha: ao cortar juntas todas as folhas de
um PDF, cada monte sai por ordem; é por ficheiro, ver `per_file`). As listas e a contagem não mudam.
Contar de N em N (`step`, de 1 a 1000, 1 por omissão): `first` 1, `last` 1000 e `step` 2 dão 1, 3, 5… 999. `numbers` e a quota contam só os que existem, e
`skip` não desloca os seguintes. Texto depois dos algarismos (`suffix`, até 6 caracteres, os mesmos dos prefixos): igual em todas as séries e fora do nome dos ficheiros.
Texto do verso (`back_text`, até 600 caracteres, com mudanças de linha): depois de cada folha vem a do verso, para imprimir dos dois lados a virar pela margem
comprida; `total` e `done` contam as páginas do PDF, que passam ao dobro. Se o texto não couber no bilhete, o `start` responde 422 e diz porquê.
Fica de fora, por agora: logótipo e QR de verificação por item (só no site e na app Windows).

## Erros

O contrato (`/api/v1/openapi.json`) diz, rota a rota, os erros que cada uma devolve, o corpo dos uploads (o ficheiro em bruto, sem formulário) e os cabeçalhos
`Idempotency-Key` e `X-Lingua`: chega para gerar um cliente ou para experimentar tudo no Swagger. O formato é `{"detail": "texto", "tipo": "aviso" | "erro"}`
(`aviso`: corrige-se ou espera-se e tenta-se outra vez).

**O 422 tem dois formatos**: `detail` é um **texto** quando é uma regra do serviço a recusar (intervalo inválido, números a mais) e uma **lista**
`[{"type", "loc", "msg"}]` quando o pedido não tem a forma certa (campo em falta, tipo errado). Mantém-se assim para não partir clientes.

## Quando é que a quota se gasta

O `start` desconta logo todos os números do lote (é o que impede dois lotes ao mesmo tempo de passarem da quota). Quando o lote acaba, devolve-se o que não
se deve pagar, no dia (UTC) em que foi descontado:

| Item | Conta para a quota? |
|---|---|
| `done` ou `errors` (há ficheiros para descarregar) | sim |
| `failed` (motor ocupado demasiado tempo, motor morto, erro interno, nenhum PDF passou a verificação) | não |
| `cancelled` antes de começar (à espera da vez ou ainda por chegar a ele) | não |
| interrompido **enquanto estava a ser gerado**, com `cancel` ou `DELETE` | **sim**: senão, arrancar e cancelar em ciclo usava o motor de graça |

A devolução faz-se antes de o lote aparecer como acabado, por isso `GET /usage` já está certo quando o estado é final. Se o servidor reiniciar a meio de um
lote (os lotes vivem em memória) ou a base de dados não responder nesse momento, não há devolução.

## Validar sem gastar quota (`dry_run`)

`POST /batches?dry_run=true` valida os itens (nome, intervalo, prefixos, tetos) e devolve `{"dry_run": true, "items": [...], "numbers_total": N}` —
nada é criado, nenhuma vaga de `API_LOTES_ATIVOS` é gasta. Os mesmos erros 422 de sempre continuam a aparecer. Não aceita `Idempotency-Key`
(não há nada para repetir).

## Repetir um pedido sem duplicar (`Idempotency-Key`)

Um `POST /batches` com o cabeçalho `Idempotency-Key: <qualquer texto até 200 carateres>` guarda, por chave da API, qual foi o lote criado para
essa chave de idempotência. Repetir o mesmo pedido (ex.: depois de uma falha de rede, sem saber se chegou a criar o lote) devolve **o mesmo lote**
em vez de criar um duplicado — mesmo que o corpo do pedido seja diferente da primeira vez. Sem o cabeçalho, cada `POST` cria sempre um lote novo.

## Ser avisado quando o lote acaba (`callback_url`)

`POST /batches` aceita `"callback_url": "https://..."`: quando o lote chega a um estado final (`done`, `done_with_errors`, `failed` ou
`cancelled`), o servidor faz um `POST` para esse URL com `{"event": "batch.finished", "batch": {...a mesma forma de GET /batches/{id}...}}`
(sempre em inglês). Entrega por tentativas (até 3, com intervalo crescente); nunca bloqueia `GET /batches/{id}`, que mostra o estado final
assim que o lote acaba, quer a entrega do aviso tenha ou não acontecido já.

Só aceita `https://` (rejeitado logo com 422 senão) e, no momento de entregar, o anfitrião tem de resolver só para IPs públicos — nunca uma
rede privada, `localhost` ou o IP de metadados de uma nuvem (`169.254.169.254`) — e nunca se seguem redirecionamentos: o destino não pode
reencaminhar o pedido para dentro de uma rede interna. Um `callback_url` que falhe esta verificação simplesmente não recebe nada (sem erro
visível no lote, que já terminou com sucesso de qualquer forma).

## Vales e etiquetas numeradas, sem upload

`POST /batches` aceita `voucher` (campos de `core/vales.py`: `design`, `title`, `organization`, `currency`, `currency_plural`, `amount`, `note`) ou
`label` (campos de `core/etiquetas.py`: `format`, `width_mm`, `height_mm`, `style`, `title`, `text`, `color`) — nunca os dois no mesmo pedido. Com
qualquer um, o servidor gera logo o template e os algarismos (o lote nasce já `ready`, sem `PUT .../template` nem `.../digits`) e cada item é
numerado nesse vale/etiqueta, tal como no site (`/precario`). Um desenho próprio do editor (etiqueta customizada) não está disponível por esta via,
só os formatos sugeridos. Não combina com `dry_run`.

## Estado da chave e limite de pedidos

`GET /usage` devolve, além da quota diária e dos lotes ativos, a janela de pedidos por minuto (`requests_per_minute_limit`,
`requests_remaining_this_minute`) — para uma chave se autorregular antes de bater no 429, não só depois. Toda a resposta autenticada leva também
`X-RateLimit-Limit`, `X-RateLimit-Remaining` e `X-RateLimit-Reset` (segundos até haver vaga), convenção comum (GitHub/Stripe).

## Limites e defesas (todas por variável de ambiente)

| Variável | Por omissão | O que limita |
|---|---|---|
| `API_PEDIDOS_POR_MIN` | 120 | pedidos por minuto por chave (429) |
| quota da chave | 100 000 | **números por dia** (UTC) por chave, definida ao criar; um `start` que passaria dela é recusado sem gastar nada (429) |
| `API_MAX_ITENS` | 20 | itens por lote |
| `MAX_NUMEROS` | 30 000 | números por item (o mesmo teto do site) |
| `API_MAX_NUMEROS_LOTE` | 3 × `MAX_NUMEROS` | números somados num lote |
| `API_LOTES_ATIVOS` | 3 | lotes por chave (a gerar ou por descarregar) |
| `API_ESPERA_MIN` | 20 | quanto um item espera pela vez do motor antes de falhar |
| `JOB_MAX_MIN`, `JOB_TTL_MIN`, `MAX_UPLOAD_MB` | 10, 30, 25 | tempo de cada item, validade dos ficheiros sem acessos, tamanho dos uploads |

- **Uma geração de cada vez no servidor**: os itens de um lote entram na fila do mesmo motor do site (nunca o travam: quem usa o site passa à frente entre dois itens).
- Falhas de autenticação: 20 por minuto por IP e depois 429. O lote de uma chave é invisível (404) para as outras.
- **Privacidade**: nada do template, dos números ou dos nomes vai para logs ou métricas; as métricas só têm códigos e totais, nunca a chave nem o prefixo.
- Os ficheiros vivem em disco efémero (sessão do lote) e apagam-se ao fim de `JOB_TTL_MIN` sem acessos ou com `DELETE`.
