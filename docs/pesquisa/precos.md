# Base para um preço futuro

22-dez-2026. Não há preços decididos nem prova de quanto as pessoas pagam. Aqui só se diz o que serve de medida e o que as promessas atuais deixam fazer. Valores de partida e fiscalidade: `docs/PLANO_PRODUTO.md`.

## Medida de valor
**Números gerados por rifa** é a melhor candidata: cresce com o tamanho da angariação, percebe-se logo e já é medida (`rotas.py`, evento `geracao`). Pagar **por rifa ou campanha** casa com o uso de uma ou duas vezes por ano; a GoTombola também cobra por campanha ([tarifas](https://gotombola.co/pt-pt/tarifas/)).
Medidas fracas: por utilizador (não há contas), por mês (uso sazonal), por página (depende da folha).

## Limites e funções atuais

| Hoje | Serve de base? | Porquê |
|---|---|---|
| 30 000 números por pedido (`MAX_NUMEROS`) | Sim, com teto gratuito mais baixo | Sem contas, dividir em vários pedidos contorna-o, e a FAQ sugere mesmo «faça vários pedidos» |
| 10 000 com QR (`MAX_NUMEROS_QR`) | Talvez | Custa CPU e só interessa a quem quer verificar bilhetes |
| API: 100 000 por dia por chave; 2 000 em pedidos aprovados | **Sim, o mais pronto** | Já há chave, quota e contagem por cliente; serve gráficas |
| Uma geração de cada vez, 30 pedidos pesados por minuto | Não | É proteção do servidor. Vender prioridade exige fila que não existe |
| 25 MB por ficheiro | Não | Não cresce com o valor |
| Séries, folha de controlo, sorteio | Manter grátis | São o que nos distingue dos gratuitos |
| Marca de água | Não usar | Já decidido no plano |
| Guardar e repetir a rifa | Mais tarde | Hoje fica no browser, sem contas |

## Hipótese a testar (não é recomendação de preço)
1. Grátis até um teto que cubra a rifa comum. Os concorrentes gratuitos param em 1 000.
2. Pagamento único por rifa acima do teto, com código, sem conta.
3. Gráficas: quota da API por mês ou por volume.

O teto só deve sair de dados. O painel soma os números, mas não diz quantas rifas passam de 500, 1 000 ou 5 000, e os registos apagam-se aos 90 dias. Os de dezembro perdem-se em março (achado em mercado.json).

## Promessas que complicam a mudança

| Onde | O que diz | Problema |
|---|---|---|
| FAQ (`faq.py:20`) | «hoje é gratuito… O plano é vir a cobrar uma versão mais tarde» | Nenhum. É a frase que abre caminho; manter |
| Termos, Alterações | «será dito de forma clara antes de cobrar» | Compatível. Falta dizer com quanta antecedência; decidir com apoio jurídico |
| Termos, Uso permitido | «O serviço é gratuito» | Mudar no mesmo dia do preço |
| /sobre | «gratuito e vive de donativos e de alguma publicidade» | Falso onde não há donativo nem anúncios, e contradiz a Privacidade (achado) |
| Botão de donativo (`web_extra.py:1684`) | «Ajude a manter o serviço gratuito» | Quem doar por esta razão pode sentir-se enganado se depois houver preço (achado) |
| FAQ, conta | «não há contas, e-mails nem palavras-passe» | Um pagamento por código precisa de um e-mail para recibo. Mudar FAQ e Privacidade juntas |
| Títulos, partilha, `Offer` com preço 0 (`seo.py:575`) | «grátis», «sem conta» em 22 línguas | Verdade enquanto houver nível gratuito; rever com o preço |
| Endereço impresso no bilhete | Só o endereço, opcional | Sem «grátis» no papel. Está bem assim |

## Antes de haver preço
Parecer jurídico e contabilista (já no plano), pagamento real e não opinião, alojamento que não adormeça. Entrevistas não provam quanto alguém pagaria.
