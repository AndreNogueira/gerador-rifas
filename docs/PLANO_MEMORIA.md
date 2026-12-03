# Plano: crescimento de memória no serviço do Render (por decidir)

**Estado:** investigado em 2026-12-03, sem código alterado. Nenhuma das hipóteses abaixo tem uma correção de uma linha claramente segura
(ver «Porque não há um PR de correção» no fim); este documento serve para o dono decidir o próximo passo.

## O sintoma

Medido pela API de métricas do Render (instância `srv-dbnna23rjlhs739b1kn0-hx96m`, uma amostra por minuto):

| dia | min MiB | max MiB | avg MiB |
|---|---|---|---|
| 2026-11-30 | 196,9 | 316,1 | 247,5 |
| 2026-12-01 | 313,7 | 434,8 | 376,2 |
| 2026-12-02 | 362,6 | 438,3 | 387,7 |
| 2026-12-03 | 364,4 | 378,0 | 367,7 (dia parcial; reinício por deploys) |

O MÍNIMO e a MÉDIA sobem todos os dias sem nunca voltarem à base entre dias; só um reinício do processo (deploy) os repõe. O CPU no mesmo
período ficou sempre ≈ 0,001–0,055 de um limite de 0,15 CPU: não é um problema de computação, é memória que fica presa.

## O que a própria aplicação já tinha medido (prova decisiva)

A tabela `sistema` (`src/web/metricas.py`) grava de 30 em 30 s, e **separa** a memória do processo principal (`mem_srv`), a do processo do
motor/PDFium (`mem_motor`) e a do contentor inteiro (`mem_cont`, cgroup). Consultando-a na base Neon deste projeto (`Gerador_Rifas`,
`tiny-glade-42298342`) para a mesma janela:

| dia | mín `mem_srv` | máx `mem_srv` | mín `mem_motor` | máx `mem_motor` | mín `mem_cont` | máx `mem_cont` | sessões em simultâneo (máx.) |
|---|---|---|---|---|---|---|---|
| 11-28 | 85,3 | 130,6 | 13,4 | 106,1 | 79,9 | 211,9 | 17 |
| 11-29 | 121,4 | 122,7 | 90,9 | 91,4 | 197,6 | 202,0 | **1** |
| 11-30 | 117,7 | 187,1 | 90,4 | 140,8 | 199,4 | 327,4 | **2** |
| 12-01 | 186,7 | 240,4 | 137,3 | 204,2 | 316,1 | 470,4 | **2** |
| 12-02 | 239,6 | 249,1 | 122,9 | 203,5 | 366,2 | 442,3 | **1** |
| 12-03 | 85,4 | 255,6 | 14,9 | 126,8 | 75,1 | 382,5 | **2** |

Isto muda a conclusão do ponto de partida:

1. **`mem_cont` ≈ `mem_srv` + `mem_motor` (+ uma pequena folga)** em todos os dias — não é cache de página do Linux a inflacionar o número do
   cgroup (essa teoria fica descartada): é memória residente A SÉRIO dos dois processos Python.
2. **As DUAS memórias sobem em paralelo** (processo principal `mem_srv` E o processo do motor `mem_motor`, que corre isolado por
   `ProcessPoolExecutor` em `trabalhos.py`), com quase nenhuma sessão em simultâneo (1 a 2, nunca mais). Isto **afasta qualquer teoria
   ligada ao Nº DE SESSÕES ou a um *buffer* por sessão/por IP**: com 1-2 sessões não há centenas de IPs nem de sessões a acumular em
   dicionários.
3. Como os dois processos sobem **juntos** apesar de o motor PDFium correr isolado (ver `CLAUDE.md`: «PDFium não é thread-safe → todas as
   chamadas ao motor vão para um processo de trabalho»), a explicação mais provável não é um objeto Python concreto esquecido num
   dicionário (varri-se o código abaixo e não há nenhum à vista), mas sim um efeito que acontece nos DOIS processos por igual:
   repetição de muitos pedidos pequenos (pré-visualização a cada tecla, `/calcular`, `/previa.pdf`) ao longo de HORAS de uma sessão viva,
   com o alocador de memória do glibc (ou a biblioteca nativa do PDFium) a nunca devolver ao sistema operativo a memória que já não usa.

## Varrimento feito ao código (o que FOI verificado, sem encontrar um *buffer* sem tecto)

Lido todo o `src/web/*.py` (± 10 300 linhas) à procura de qualquer coleção (lista/dicionário/deque) que só cresça:

- `src/web/metricas.py`: `_eventos`/`_amostras`/`_pedidos` (buffer antes de ir para a base) ficam esvaziados a cada `descarregar()` —
  no SQLite local (sem `DATABASE_URL`) isso é a CADA chamada de `descarregar_periodico()` (30 em 30 s), nunca cresce. `_recentes`
  (`deque(maxlen=2000/200)`), `_memoria_recente` (`maxlen=120`), `_cliente` (`maxlen=5000`): todos com `maxlen`.
- `src/web/observabilidade.py`: livro de erros `_assinaturas` tem `MAX_ASSINATURAS=200` com despejo do mais antigo; `_recentes`
  é `deque(maxlen=50)`.
- `src/web/limites.py` (`Limitador._pedidos`) e `src/web/opiniao.py` (`LimiteHorario._filas`): dicionários por `(ip, categoria)`/chave,
  SEM `maxlen`, mas com a MESMA defesa escrita à mão nos dois sítios: ao passar de 5000 chaves, apagam-se até 2500 das que já
  expiraram. Desenhados de propósito contra este problema.
- `src/web/sessoes.py` (`Sessoes._todas`): tecto por `config.max_sessoes()` (200) e `limpar()` chamado de 60 em 60 s
  (`app._limpeza_periodica`); as sessões «vivas» na tabela acima nunca passaram de 2.
- `src/web/chaves_api.py` (`Chaves._cache`): tecto de 500 entradas (`len(self._cache) > 500: self._cache.clear()`).
- `src/web/changelog.py`, `src/web/textos_legais.py`, `src/web/rotas_ajuda.py`, `src/core/precario.py`: todos `@lru_cache` com
  `maxsize` fixo (32/32/48/64/128).
- `src/web/trabalhos.py` (`_CACHE`): só existe DENTRO do processo de trabalho, guarda UM `Preparado` (liberta o anterior antes de
  construir o novo: `_CACHE.update(chave=None, prep=None)` antes de recriar).
- `core/motor.py`: todo o acesso ao PDFium fecha o documento em `finally: doc.close()` (linhas 269, 323, 333, 586-587, 1243, 1264):
  disciplinado, não é o caso óbvio de “esquecer-se de fechar o documento”.

**Única folga encontrada (não é a causa aqui, mas vale corrigir por disciplina):** `src/web/api_v1.py` (`Lotes._todos`) só se limpa
dentro de `POST /api/v1/batches` (`todos.limpar(serv)`, linha 339) — ao contrário de TODOS os outros `.limpar()`/despejos acima, não há
nenhuma ronda periódica (60 s, 5 min…) a chamá-lo. Com zero/pouquíssimo tráfego na API pública (como mostra a tabela, 1-2 sessões no
total do serviço), isto não explica o crescimento medido, mas fica ali um dicionário que, em teoria, só se poda quando alguém cria
UM lote novo. Sugestão de robustez (não incluída neste PR): chamar `servico.lotes.limpar(servico)` dentro de
`app._limpeza_periodica`, como as sessões.

## Porque não há um PR de correção já aqui

Os critérios do projeto para corrigir diretamente são: UM *buffer* claramente sem tecto, claramente seguro de limitar (como os outros
do mesmo ficheiro que JÁ têm tecto). Não foi isso que se encontrou: a prova da tabela da Neon aponta para um fenómeno que acontece nos
DOIS processos à vez, sem ligação ao número de sessões, o que é a assinatura de um problema de **alocador de memória nativo** (glibc, ou
a biblioteca C do PDFium) e não de um objeto Python concreto esquecido num dicionário. Confirmar qual dos dois exige medir dentro do
processo (`tracemalloc`) ou mudar a configuração do contentor e voltar a medir — nenhuma das duas é "uma correção de uma linha óbvia",
por isso ficam como opções, não como PR.

## Opções, por ordem (mais simples/seguro → mais trabalho)

### 1. `MALLOC_ARENA_MAX=2` no `Dockerfile` (tentar primeiro)

O glibc (o alocador de C por omissão em `python:3.15-slim`) cria um *arena* de memória por cada *thread* que aloca (até um máximo), e um
*arena* raramente devolve memória ao sistema operativo mesmo depois de todos os seus objetos serem libertados — é a causa mais comum e
mais bem documentada de “RSS de um processo Python em contentor que só sobe” sem nenhum *leak* real em Python. O servidor usa várias
threads (via `asyncio.to_thread` nos ciclos periódicos, no *threadpool* do `anyio`/Starlette para pedidos síncronos); o motor usa o
PDFium, uma biblioteca C que também aloca muita memória temporária (bitmaps de pré-visualização). `MALLOC_ARENA_MAX=2` limita o número de
*arenas* e, na prática, costuma travar este efeito. **Custo: uma linha no `Dockerfile` (`ENV MALLOC_ARENA_MAX=2`), zero risco funcional.**
Passo seguinte natural: aplicar, fazer deploy, e voltar a esta tabela dentro de uma semana para ver se o mínimo diário deixa de subir.

### 2. Confirmar com `tracemalloc` antes de decidir mais (opção de diagnóstico, não de correção)

Se a opção 1 não resolver, o próximo passo é provar se há mesmo objetos Python vivos a acumular (um *leak* real) ou só memória nativa
presa (opção 1 não ajudaria nesse caso, mas pelo menos descarta a hipótese). Um `tracemalloc.start()` no arranque do processo principal
e um `/api/admin/...` temporário (ou um script correndo localmente com `RIFAS_METRICAS`) que tire um `tracemalloc.take_snapshot()` a cada
hora e compare (`snapshot.compare_to`) diria exatamente que linhas de código estão a reter memória, se for esse o caso. Não se fez aqui
porque exige correr em produção durante dias para ver a diferença — decisão do dono se vale a pena face à opção 1.

### 3. Deixar o motor reciclar-se por memória, não só por tempo/OOM/cancelamento

`trabalhos.py` já sabe matar e recriar o processo do motor («mata e recria o processo (OOM, tempo, cancelar tardio)», `CLAUDE.md`). A
amostra de sistema já mede `mem_motor` a cada 30 s (`metricas.py`/`sistema.py`). Dava para acrescentar uma condição: se `mem_motor`
passar de um limite (p. ex. 200 MB, bem acima do que uma geração normal usa — ver `docs/MEDICOES.md`: pico medido ≈ 187 MiB em TODO o
contentor para 30 000 números), `servico.motor.reiniciar()` na próxima vez que estiver livre. Isto não corrige a causa, mas CONTÉM o
processo do motor a um tecto conhecido (como as outras estruturas já capadas no código) — só vale a pena se a opção 1 não resolver
sozinha, para não mascarar o problema a meio da investigação.

### 4. Mudar o caminho do PDFium para Rust (opção pedida pelo dono para constar; não é a recomendação)

O dono pediu explicitamente para esta opção constar. Não resolve nada do que a tabela mostra: o CPU já está em ≈ 0,001–0,055 de 0,15 —
**não há um problema de computação a resolver**, e tanto a fragmentação do alocador (opção 1) como uma eventual retenção nativa do
PDFium (que é C, não Python — reescrever a CAMADA PYTHON em Rust não troca a biblioteca PDFium por baixo) continuariam a existir. Só
faria sentido se o `tracemalloc` (opção 2) mostrasse uma retenção real e grande dentro do código Python do `core/motor.py` especificamente
à volta da chamada ao PDFium — o que o varrimento acima (todos os `doc.close()` no sítio certo) não sugere. Fica em último por isso:
é a opção mais cara e a menos provável de ser a causa, dado o que já se mediu.

## Próximo passo sugerido

Aplicar a opção 1 (`MALLOC_ARENA_MAX=2`) por ser de custo e risco quase nulos, voltar a consultar a tabela `sistema` dentro de uma
semana e só então decidir entre as opções 2 e 3 se o mínimo diário continuar a subir.
