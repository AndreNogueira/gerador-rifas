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

Isto muda a conclusão do ponto de partida. Olhando linha a linha (não só o resumo diário):

1. **`mem_cont` ≈ `mem_srv` + `mem_motor` (+ uma pequena folga)** em todos os dias — não é cache de página do Linux a inflacionar o número do
   cgroup (essa teoria fica descartada): é memória residente A SÉRIO dos dois processos Python.
2. **O mínimo de cada dia é igual (ou quase) ao MÁXIMO do dia anterior**: `mem_srv` mín. de 12-01 (186,7) ≈ máx. de 11-30 (187,1); mín. de
   12-02 (239,6) ≈ máx. de 12-01 (240,4). Isto é a assinatura de uma **marca de água** (*high-water mark*): depois de um pico, o processo
   fica com essa memória presa e nunca a larga — não é uma fuga que sobe sem parar dentro do dia (isso daria um mínimo a subir devagar
   DENTRO do próprio dia, não um salto só de um dia para o outro).
3. **11-29 ficou completamente plano** (`mem_srv` 121,4–122,7; `mem_motor` 90,9–91,4) ao longo de ≈ 2880 amostras de 30 em 30 s — ou seja,
   2880 execuções de TODOS os ciclos periódicos (limpeza de sessões, SEO, amostragem, relatório, alertas) sem subir 1 MB. **Isto afasta os
   ciclos periódicos como causa**: se fosse um deles a acumular, 11-29 também teria subido.
4. **Os dias que sobem são os que têm atividade a sério**: `max_disco` (espaço usado pelas sessões em disco, que só existe com um
   template/algarismos carregados) foi 9,1 MB em 11-30, 34,8 MB em 12-01 e 3,1 MB em 12-02 — exatamente os três dias em que `mem_srv` deu
   um salto. Em 11-29, com `max_disco = 0`, não subiu nada. **A correlação é com PEDIDOS PESADOS (carregar um template, gerar, descarregar),
   não com o número de sessões** (que nos dois dias que mais subiram nunca passou de 2): um único utilizador a fazer um upload grande ou
   uma geração grande já basta para deixar uma marca de água mais alta.
5. **`mem_motor` NÃO é monótono**: o seu MÍNIMO desce de 137,3 (12-01) para 122,9 (12-02), e o máximo estabiliza por volta dos 200–204 nos
   três dias de mais atividade. O processo do motor (`trabalhos.py`) parece libertar memória razoavelmente bem entre usos (ou é recriado
   com mais frequência: há OOM/tempo a reiniciá-lo) — **é o processo PRINCIPAL (`mem_srv`), não o motor, que fica com a marca de água**.

Resumindo: não é um *buffer* que cresce com o tempo nem com o número de sessões — é um **pico de memória, em dias de atividade real, que o
processo principal nunca mais larga**. Isso é o retrato clássico do alocador de memória do glibc (`malloc`): depois de um pedido que aloca
muita memória de uma vez (um upload grande, uma resposta grande), o *arena* onde essa memória viveu não é devolvido ao sistema operativo
mesmo depois de a memória Python ter sido libertada — o RSS do processo fica "cheio" para sempre, até o processo reiniciar.

## Varrimento feito ao código (o que FOI verificado, sem encontrar um *buffer* sem tecto)

Ficheiros do processo principal lidos de ponta a ponta: `metricas.py`, `observabilidade.py`, `sessoes.py`, `limites.py`, `opiniao.py`,
`chaves_api.py`, `bd_simples.py`, `historico.py`, `quotas.py`, `sistema.py`, `app.py`, `api_v1.py` (parcial, o que gere os lotes) e
`core/motor.py`/`core/saida.py` (os caminhos de upload/entrega). Para o resto do `src/web` (`rotas.py`, `rotas_*.py`, `seo.py`,
`seo_bd.py`, `assets_remotos.py`, `partilhas.py`, `alertas.py`, `relatorio*.py`, `copia.py`…) correu-se uma busca por TODAS as coleções
guardadas num atributo (`self\.\w+ *= *(\{\}|\[\]|set\(\)|deque\(\))`) e a nível de módulo, em vez de ler ficheiro a ficheiro — a lista
de resultados é a seguir, não há nenhuma de fora dela:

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
- `src/web/rotas.py` (`_TAREFAS`, um `set` a nível de módulo): guarda tarefas `asyncio` de «cancelar à força» enquanto correm e
  retira-se a si própria quando a tarefa acaba (`tarefa.add_done_callback(_TAREFAS.discard)`) — padrão correto, não acumula.
- `src/web/seo_textos.py` (`SOBREPOSTOS`, `dict` a nível de módulo): substituído por inteiro a cada 15 min (`seo_bd`/`_atualizar_seo`);
  tamanho fixo (uma entrada por rota × língua), não cresce.
- `src/web/changelog.py`, `src/web/textos_legais.py`, `src/web/rotas_ajuda.py`, `src/core/precario.py`: todos `@lru_cache` com
  `maxsize` fixo (32/32/48/64/128).
- `src/web/trabalhos.py` (`_CACHE`): só existe DENTRO do processo de trabalho, guarda UM `Preparado` (liberta o anterior antes de
  construir o novo: `_CACHE.update(chave=None, prep=None)` antes de recriar).
- `core/motor.py`: todo o acesso ao PDFium fecha o documento em `finally: doc.close()` (linhas 269, 323, 333, 586-587, 1243, 1264):
  disciplinado, não é o caso óbvio de “esquecer-se de fechar o documento”.
- `core/saida.py`: o ZIP de descarga gera-se mesmo em *streaming* (`zip_em_streaming`, bocados de 256 KiB, nunca o ficheiro inteiro em
  memória) — confirma o que o `CLAUDE.md` já dizia; não é a origem do pico.

**Candidato concreto ao pico de memória do processo principal, por dia de atividade:** `src/web/limites.py` função `ler_corpo`
(linhas 40-52). Lê o corpo do pedido para uma `list[bytes]` e no fim faz `b"".join(partes)` — para um upload de template perto do
limite (`MAX_UPLOAD_MB=25`), isto significa ter, por um instante, os bocados E o resultado unido ao mesmo tempo (até ≈ 2× os 25 MB) na
mesma função que trata o pedido HTTP, DENTRO do processo principal. Isto não é um erro — é preciso ter os bytes completos para validar
o tipo e gravar o ficheiro — mas é exatamente o tipo de alocação única e grande que, não sendo devolvida pelo alocador do glibc, fica
como nova marca de água. Isto bate com os dias que sobem serem os de upload/geração/descarga (`max_disco > 0`).

**Única folga de limpeza encontrada (não é a causa aqui, mas vale corrigir por disciplina):** `src/web/api_v1.py` (`Lotes._todos`) só
se limpa dentro de `POST /api/v1/batches` (`todos.limpar(serv)`, linha 339) — ao contrário de TODOS os outros `.limpar()`/despejos
acima, não há nenhuma ronda periódica (60 s, 5 min…) a chamá-lo. Com zero/pouquíssimo tráfego na API pública (como mostra a tabela, 1-2
sessões no total do serviço), isto não explica o crescimento medido, mas fica ali um dicionário que, em teoria, só se poda quando
alguém cria UM lote novo. Sugestão de robustez (não incluída neste PR): chamar `servico.lotes.limpar(servico)` dentro de
`app._limpeza_periodica`, como as sessões.

## Porque não há um PR de correção já aqui

Os critérios do projeto para corrigir diretamente são: UM *buffer* claramente sem tecto, claramente seguro de limitar (como os outros
do mesmo ficheiro que JÁ têm tecto). Não foi isso que se encontrou: a prova da tabela da Neon aponta para uma marca de água no processo
PRINCIPAL, que fica mais alta nos dias com um upload/geração/descarga maior — a assinatura de um **alocador de memória nativo** (glibc)
a não devolver ao sistema operativo um *arena* usado por um pedido grande, não de um objeto Python concreto esquecido num dicionário.
Confirmar isso com certeza (em vez de inferir pela forma do gráfico) exige um teste dentro do processo em produção — a opção 2 abaixo
é esse teste e demora minutos, não dias; só por ainda não ter sido corrido é que isto fica como plano e não como PR.

## Opções, por ordem (mais simples/seguro → mais trabalho)

### 1. `MALLOC_ARENA_MAX=2` no `Dockerfile` (tentar primeiro)

O glibc (o alocador de C por omissão em `python:3.15-slim`) cria um *arena* de memória por cada *thread* que aloca (até um máximo), e um
*arena* raramente devolve memória ao sistema operativo mesmo depois de todos os seus objetos serem libertados — é a causa mais comum e
mais bem documentada de “RSS de um processo Python em contentor que só sobe aos saltos, correlacionado com picos de atividade”. O
`ler_corpo` (acima) já é um exemplo concreto de onde um pico desses nasce no processo principal (um upload perto de 25 MB, com os
bocados e o resultado unido ao mesmo tempo). `MALLOC_ARENA_MAX=2` limita o número de *arenas* e, na prática, costuma travar este efeito.
**Custo: uma linha no `Dockerfile` (`ENV MALLOC_ARENA_MAX=2`), zero risco funcional.** Passo seguinte natural: aplicar, fazer deploy, e
voltar a esta tabela dentro de uma semana para ver se o mínimo diário deixa de subir depois de um dia com atividade.

### 2. Teste rápido com `malloc_trim` ANTES de decidir mais (minutos, não dias)

Antes de escrever `tracemalloc` (opção 3, que precisa de dias a correr em produção), há um teste que decide em minutos se isto é memória
presa pelo alocador ou um *leak* Python real: forçar o `malloc_trim(0)` da libc no processo principal e medir `mem_srv` antes e depois.
Por exemplo, uma chamada temporária (admin-only, nunca pública) a `ctypes.CDLL("libc.so.6").malloc_trim(0)` seguida de uma leitura do
`sistema.Observador.ler()`:
 - **Se `mem_srv` cair bastante** → é memória presa pelo alocador (confirma a opção 1 como a correção; não há nenhum objeto Python
   a acumular, só o efeito do `malloc`).
 - **Se não cair nada** → há objetos Python vivos de verdade a reter memória; a opção 1 não chega e passa-se à opção 3.
Correr isto uma vez, manualmente, depois de um dia em que `mem_srv` já subiu, decide o resto deste documento sem esperar mais uma semana.

### 3. Confirmar com `tracemalloc` se a opção 2 não resolver

Se o `malloc_trim` da opção 2 não baixar `mem_srv`, o passo seguinte é um `tracemalloc.start()` no arranque do processo principal e um
`/api/admin/...` temporário (ou um script a correr localmente com `RIFAS_METRICAS`) que tire um `tracemalloc.take_snapshot()` a cada hora
e compare (`snapshot.compare_to`): diria exatamente que linhas de código estão a reter memória. Mais caro (precisa de dias em produção
para ver a diferença) — só vale a pena se a opção 2 já tiver mostrado que não é só o alocador.

### 4. Deixar o motor reciclar-se por memória (baixa prioridade: os dados não pedem isto)

`trabalhos.py` já sabe matar e recriar o processo do motor («mata e recria o processo (OOM, tempo, cancelar tardio)», `CLAUDE.md`). Dava
para acrescentar uma condição: se `mem_motor` passar de um limite, `servico.motor.reiniciar()` na próxima vez que estiver livre. Mas a
tabela mostra `mem_motor` a NÃO ser monótono (o seu mínimo desce de 137,3 para 122,9 MB entre 12-01 e 12-02, e o máximo estabiliza perto
dos 200): o processo do motor já parece libertar ou reiniciar-se razoavelmente bem por si. É o processo PRINCIPAL que fica com a marca
de água, não o motor — por isso esta opção desce no ranking face à primeira versão deste documento; só reconsiderar se uma medição
futura mostrar `mem_motor` a comportar-se como `mem_srv` (subir e nunca mais descer o mínimo).

### 5. Mudar o caminho do PDFium para Rust (opção pedida pelo dono para constar; não é a recomendação)

O dono pediu explicitamente para esta opção constar. Não resolve nada do que a tabela mostra: o CPU já está em ≈ 0,001–0,055 de 0,15 —
**não há um problema de computação a resolver**, e a fragmentação do alocador (opção 1) continuaria a existir tal e qual, porque é o
`malloc` do processo PRINCIPAL (Python puro, sem PDFium) que fica com a marca de água segundo a tabela, não o motor. Reescrever a camada
Python à volta do PDFium em Rust nem tocaria no sítio onde o problema foi medido. Só faria sentido reconsiderar depois de a opção 3
(`tracemalloc`) mostrar uma retenção real e grande dentro do `core/motor.py`, especificamente à volta da chamada ao PDFium — o que o
varrimento de código acima (todos os `doc.close()` no sítio certo) não sugere. Fica em último por isso.

## Próximo passo sugerido

Correr o teste da opção 2 (`malloc_trim`) manualmente num dia em que `mem_srv` já tenha subido — decide em minutos se vale a pena aplicar
já a opção 1 (`MALLOC_ARENA_MAX=2`, custo quase nulo) ou passar diretamente à opção 3 (`tracemalloc`, mais cara). Só depois disso faz
sentido voltar a pensar nas opções 4 e 5.

## Nota sobre este PR e o CI

Este PR só altera ficheiros em `docs/`: pelo fluxo descrito no `CLAUDE.md` («um PR só de docs não corre» a suite do `ci.yml`), não há
*checks* a esperar — confirma-se que não aparece nenhum e segue-se para o *squash merge*.
