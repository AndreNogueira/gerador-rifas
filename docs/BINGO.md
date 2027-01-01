# Bingo: cartões e sorteador (#513)

Página `/cartoes-de-bingo`. Os cartões desenham-se em `src/core/bingo.py` (site e app Windows); o sorteador, a voz e a conferência são só do browser
(`src/web/frontend/src/bingo.ts` e `Bingo.tsx`). Sem preços nem prémios em dinheiro, de propósito, e com o aviso de que o bingo a dinheiro pode precisar
de autorização.

## O código

Cada cartão leva o seu número e um **código de 8 sinais** (`K7QF-M2XD`, alfabeto de 30 sem `0 O 1 I L U`). Os cartões saem **só** dele:

- os 6 primeiros sinais são a **semente**, ao acaso;
- os 2 últimos são a **conferência**: `SHA-256("bingo:" + tipo + ":" + semente)`, com `":" + tamanho + ":" + palavras` (uma por linha) no fim quando é com
  palavras; os 4 primeiros bytes, módulo 900. Apanha um código mal copiado, outro tipo ou uma lista diferente da que se imprimiu.

Por isso não se guarda nada no servidor: noutro aparelho bastam o código, o tipo e, com palavras, a mesma lista, pela mesma ordem.

## Os cartões

Um só contador `c` (0, 1, 2…) para a encomenda toda; cada inteiro em [0, m) é o do sorteio verificável (`docs/SORTEIO.md`, passo 2) com a semente
`"bingo:" + tipo + ":" + semente`. «Tirar k» é o baralhar parcial do passo 3.

- **75:** por coluna (1-15, 16-30…), tirar 5, e 4 na do meio; a casa do centro fica livre.
- **90:** três linhas, cada uma uma das 126 combinações de 5 colunas em 9 (ordem lexicográfica); repetem-se as três até nenhuma coluna ficar vazia.
  Depois, coluna a coluna (1-9, 10-19… 80-90), tiram-se os números e põem-se por ordem, de cima para baixo.
- **Palavras:** tirar 8, 16 ou 24 da lista (3 × 3, 4 × 4, 5 × 5); nos tamanhos ímpares a casa do centro fica livre.

Um cartão com os mesmos números de um anterior, nem que seja por outra ordem, deita-se fora: o cartão n.º `n` é o `n`-ésimo diferente. Python e TypeScript
dão o mesmo (`bingo.casos.json`, `tests/test_bingo.py`, `bingo.test.ts`). **Mudar isto estraga a conferência dos cartões já impressos.**

## O jogo

Guarda-se em `localStorage` (`rifas.bingo`): o pedido, a semente do jogo (16 bytes ao acaso) e **quantos** já saíram. A ordem é a de
`sortear(1, total, total, semente)`, por isso recarregar a página, ou anular o último e voltar a tirar, dá sempre a mesma. Quem abrir os dados do browser
a meio do jogo consegue saber o que vem a seguir: é uma ferramenta para a festa, não um sorteio com prova pública (para isso, `/sorteio`).

## Limites

600 cartões por pedido, 100 palavras de 30 carateres. Medido em 2027-01-01 com 600 cartões de 5 × 5 a um por folha (o pior caso), numa máquina de
desenvolvimento: 1,2 s de CPU com números e 0,6 s com palavras, mais 8 a 11 MB de memória, PDF de 0,7 a 1,1 MB. No Render (≈ 0,15 de CPU) dá cerca de 8 s.
A seis por folha é metade. O PDF passa pela fila de desenho (`Servico.desenhar`, um de cada vez) e pelo limite dos pedidos pesados.

## Fonte da frase sobre o Brasil (pt-br)

O aviso em pt-br diz que o bingo a dinheiro é, em regra, proibido. Base: art. 50 do Decreto-Lei 3.688/1941 e relatório final da CPI dos Bingos do Senado (https://senado.gov.br/comissoes/cpi/bingos/relfinalbingos.pdf). Não substitui a revisão por um jurista.
