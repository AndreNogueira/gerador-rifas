# Quadro de números livres e ocupados

A página `/quadro-de-numeros` (#502) serve para vender rifas pequenas pelo WhatsApp: marca-se o que já tem dono, com o nome se se quiser, partilha-se uma imagem do que ainda há e, no fim, sorteia-se só entre os ocupados. Sem preços nem «pago».

| Ficheiro (`src/web/frontend/src/`) | O que faz |
| --- | --- |
| `quadro.ts` | os dados, a leitura desconfiada do ficheiro e do que está guardado, o CSV |
| `useQuadro.ts` | guardar a cada mudança, «Desfazer», dois separadores abertos |
| `quadroImagem.ts` | a imagem, desenhada em canvas |
| `Quadro.tsx` | a página |

## Onde ficam os nomes

Só no browser (`localStorage`, chave `rifas.quadro`) e no que a pessoa guardar ou partilhar. Não há nenhuma rota do servidor para isto, nem eventos de métricas. `Quadro.test.tsx` e `e2e/quadro.spec.ts` percorrem a página toda com um nome reconhecível e falham se ele aparecer num pedido, no endereço ou num aviso de erro. O campo do nome não tem corretor nem preenchimento automático, e os quadrados não se traduzem (`translate="no"`): são serviços do browser que podiam enviar os nomes a terceiros. Os nomes também não se veem nos quadrados, para uma captura do ecrã não os mostrar.

- **Dois separadores:** cada mudança parte do que está guardado nesse instante, e o evento `storage` atualiza o outro separador. O «Desfazer» recomeça quando o quadro muda noutro lado.
- **Não deixa guardar** (sem espaço, dados bloqueados): o quadro continua a funcionar na página e um aviso pede para guardar o ficheiro.
- **Não se consegue ler:** não se toca no que lá está; a pessoa escolhe entre abrir um ficheiro e apagar tudo.

## O ficheiro

JSON: `{"formato":"gerador-rifas-quadro","versao":1,"titulo":"","de":1,"ate":100,"ocupados":[[3,"Ana"],[5,""]]}`. É também o que fica no `localStorage`. Ao abrir confere-se tudo (até 1 MB, tipos, intervalo, 1000 números, 60 carateres por nome, sem repetidos) e um só erro recusa o ficheiro inteiro. Uma mudança incompatível sobe `versao`.

O CSV tem as colunas da lista de bilhetes do gerador e todos os números. Um ocupado sem nome leva «Ocupado»: em branco, o sorteio tomava-o por um bilhete por vender.

## A imagem

O WhatsApp reduz a 1600 px o lado maior e comprime. Por isso cada PNG tem 1080 px de largura e nunca passa dos 1600 de altura: 200 números por imagem (100 → 1, 500 → 3, 1000 → 5) ou, com nomes, 75 a 100, para não passar das 10 imagens que o Chrome partilha de uma vez. O ocupado é cinzento **e** riscado. Os nomes só entram com uma caixa que abre sempre desligada.

## Para o sorteio

A ligação é a do sorteio com lista (`docs/SORTEIO.md`) sem `n` nem código: `/sorteio?l=<quantos>-<impressão digital>&de=…&ate=…#lista=<dados>.<conferência>`. Abre com a lista posta, a contagem e a impressão digital à vista, e por sortear. Só leva números e, por ir no endereço, recarregar repõe a mesma lista.

## Limites

1000 números e uma série de cada vez: o sorteio também só aceita uma, e acima disso já se vende por blocos. A app Windows não tem esta página (a razão está em `core/tutorial.py`).
