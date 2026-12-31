# Vídeos longos para o YouTube

Guiões de cerca de 10 minutos, prontos a gravar, para o canal [@RaffleTicketMaker](https://www.youtube.com/@RaffleTicketMaker). Nada aqui está gravado nem publicado.

> **As legendas são traduções por rever por falantes nativos.** O português e o inglês são os guiões; o português do Brasil deriva-se do de Portugal.

> **Gravar só depois de a 4.0 estar no endereço público.** Os guiões mostram páginas que a versão 3 não tem, e o endereço de testes não pode aparecer no ecrã.

## Estado

A ordem é a das sugestões de pesquisa do YouTube em português e em inglês (dezembro de 2026): primeiro «como fazer rifas», depois «rifas no Canva», e assim por diante.

| N.º | Vídeo | Duração estimada (pt / en) | Estado |
|---|---|---|---|
| 01 | [Como fazer rifas numeradas, do preço ao sorteio](01-primeira-rifa/README.md) | 9:39 / 10:08 | Pronto a gravar |
| 02 | [Rifas no Canva: como pôr números diferentes em cada bilhete](02-modelo-do-canva/README.md) | 9:34 / 10:05 | Pronto a gravar |
| 03 | [Fazer rifas sem Canva: desenho pronto ou bilhete à medida?](03-sem-canva/README.md) | 9:20 / 9:50 | Pronto a gravar |
| 04 | [Imprimir e cortar rifas numeradas sem trocar a ordem](04-imprimir-cortar-blocos/README.md) | 10:18 / 10:48 | Pronto a gravar |
| 05 | [Sorteio de rifa que qualquer pessoa pode confirmar](05-sorteio-verificavel/README.md) | 10:20 / 10:42 | Pronto a gravar |
| 06 | [Rifas por equipas: séries, cores e números a saltar](06-series-e-numeros/README.md) | 10:46 / 11:14 | Pronto a gravar |
| 07 | [Rifa da escola: 5 semanas, da reunião ao sorteio](07-rifa-da-escola/README.md) | 9:19 / 9:45 | Pronto a gravar |
| 08 | [Rifas: controlar as vendas e fechar as contas ao cêntimo](08-vendas-e-contas/README.md) | 9:43 / 10:26 | Pronto a gravar |
| 09 | [Preçário, vales e etiquetas para a festa, sem filas](09-precario-vales-etiquetas/README.md) | 9:16 / 9:57 | Pronto a gravar |
| 10 | [Cartaz e programa da festa, prontos a imprimir](10-cartaz-e-calendario/README.md) | 9:11 / 9:25 | Pronto a gravar |
| 11 | [Código QR nos bilhetes da rifa: como pôr e o que confirma](11-qr-nos-bilhetes/README.md) | 10:14 / 10:50 | Pronto a gravar |

## O que há em cada pasta

- `README.md`: títulos, miniatura, para quem é e o que preparar antes de gravar.
- `guiao.pt.md` e `guiao.en.md`: o texto a ler, palavra por palavra, ao lado do que se vê e clica.
- `youtube.pt.txt` e `youtube.en.txt`: a primeira linha é o título; o resto é a descrição, com os capítulos.
- `legendas/`: um `.srt` por cada uma das 23 línguas.
- `fonte/`: de onde tudo isto se gera. É aqui que se corrige um texto.

## Depois de gravar

Os tempos são uma estimativa: 150 palavras por minuto, mais as pausas do guião. Para os acertar pela gravação:

```sh
# com as legendas automáticas da sua voz (o YouTube ou um transcritor dão o .srt)
uv run python scripts/legendas_youtube.py acertar 01 --voz-lingua pt --voz gravacao.srt

# ou só com o tempo real de cada capítulo (uma linha por capítulo: «1:05 Título») e o fim da última frase
uv run python scripts/legendas_youtube.py acertar 01 --voz-lingua en --capitulos tempos.txt --fim 10:12
```

O primeiro é mais certo. As legendas para a voz portuguesa ficam em `legendas/`, as para a voz inglesa em `legendas-voz-en/`. Os capítulos da descrição acertam-se também. Uma transcrição automática serve só para os tempos: o texto continua a ser o do guião.

## Corrigir um texto

Mude o ficheiro em `fonte/` e corra:

```sh
uv run python scripts/legendas_youtube.py gerar 01
uv run python scripts/legendas_youtube.py verificar
```

`verificar` confirma a numeração, os tempos sem sobreposição, no máximo 2 linhas de 42 carateres (16 em chinês, 18 em japonês, 20 em coreano), a velocidade de leitura (18 carateres por segundo; 9, 8,5 e 12 nessas três) e o mesmo número de legendas em todas as línguas. Também avisa quando um botão mudou de nome no site: nesse caso basta `gerar`.

Os nomes dos botões nunca se escrevem à mão: `{t:gerar}` sai «Gerar PDFs» em português e o nome certo em cada língua. O formato da fonte está explicado no início de `scripts/legendas_youtube.py`.
