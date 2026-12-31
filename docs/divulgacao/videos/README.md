# Vídeos para o YouTube (issue #379)

Dois vídeos verticais (1080×1920), **ainda sem som** (a faixa de áudio está em silêncio) e **não publicados**.

| Ficheiro | Língua | Duração |
|---|---|---|
| `short-rifas-canva-pt.mp4` | português | 22 s |
| `raffle-60s-en.mp4` | inglês | 60 s |
| `legendas/raffle-60s.<língua>.srt` | 23 línguas | para o vídeo de 60 s |

## Antes de publicar

- Foram gravados na versão 4.0.0: publicar só depois de ela estar em `main`.
- O canal precisa da ligação ao site no perfil (os endereços na descrição dos Shorts não são clicáveis).
- Esperar pelo domínio próprio (#366) se o endereço aparecer em algum texto.
- As traduções não foram revistas por falantes nativos.
- Falta o som.

## Textos

**Português.** Título: «Como numerar rifas do Canva automaticamente». Descrição: «Carrega o desenho e os algarismos, diz quantas rifas queres e recebes os PDFs prontos a imprimir. Link no perfil. #rifas #canva»

**Inglês.** Título: «How to number raffle tickets from Canva automatically». Descrição: «Upload your design or pick a ready-made one, generate numbered tickets and draw the winners. Link on the channel profile. #raffle #canva»

Para carregar legendas: YouTube Studio → vídeo → «Legendas» → língua → carregar ficheiro com tempos.

## Gravar outra vez

Os passos estão no topo de `gravar_60s.cjs` (precisa de `ffmpeg` e de um Chromium do Playwright). O script faz um sorteio com um código real do drand. As legendas têm tempos fixos: se mudar a duração de uma cena, é preciso ajustar os `.srt`.

O vídeo de 22 s não tem script guardado.

## Skills usadas

- `aaron-he-zhu/aaron-marketing-skills` → `short-video-scripter` (estrutura do guião)
- `rediumvex/viral-hooks-skill` → `viral-hooks` (frase de abertura)
