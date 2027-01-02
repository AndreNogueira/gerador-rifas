# Mapa de mesas

A página `/mapa-de-mesas` (#518) serve para arrumar os convidados de um jantar de angariação: cola-se a lista (um nome por linha), diz-se quantas mesas e lugares há, «Sentar quem falta» enche as mesas pela ordem da lista (quem vem junto fica junto), muda-se quem for preciso e imprime-se o mapa e a lista por ordem alfabética.

| Ficheiro (`src/web/frontend/src/`) | O que faz |
| --- | --- |
| `mesas.ts` | os dados, as regras (sentar, mover, faltam lugares) e o que se guarda |
| `Mesas.tsx` | a página e o que sai no papel |

## Onde ficam os nomes

Só no browser (`localStorage`, chave `rifas.mesas`) e no papel que a pessoa imprimir. Não há rota do servidor nem eventos de métricas. `Mesas.test.tsx` e `e2e/mesas.spec.ts` usam a página toda com um nome reconhecível e falham se ele aparecer num pedido, no endereço ou num cookie. A caixa dos nomes não tem corretor e as listas não se traduzem (`translate="no"`). O arrasto leva só o número interno da pessoa, não o nome.

## Regras

- Cada pessoa muda de mesa na lista ao lado do nome (teclado, toque e leitor de ecrã); arrastar o nome é um atalho para o rato.
- Uma mesa pode ficar com gente a mais enquanto se arruma: a mesa avisa. Quando as pessoas não cabem nas mesas todas, um aviso diz quantos lugares faltam.
- Baixar o número de mesas não apaga nada: quem estava numa mesa que deixou de existir fica «Sem mesa» e volta se o número subir.
- Limites: 500 pessoas, 80 mesas, 50 lugares por mesa.
- Imprimir é o do browser (`window.print()`): o mapa, três mesas por linha, e a lista numa folha à parte.
