# Como fazer um vídeo vertical novo

Resumo do processo usado nos dois primeiros vídeos (ver [`README.md`](README.md)). Os guiões por gravar estão em [`GUIOES.md`](GUIOES.md).

## O que é preciso

`ffmpeg`, `uv`, Node, um Chromium do Playwright e o site a correr no computador:

```sh
uv sync
pnpm --dir src/web/frontend install && pnpm --dir src/web/frontend build
PORT=8127 KEEPALIVE=0 uv run python -m src.web      # demora alguns segundos: esperar por http://127.0.0.1:8127/health
```

Para a voz, numa pasta fora do repositório: `kokoro-v1.0.onnx` (cerca de 325 MB) e `voices-v1.0.bin` (28 MB), de `github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0`.

## Passos

1. **Guião.** Escolher um de `GUIOES.md`. `python guioes.py <pasta>` cria o `guiao-NN.en.srt`. Para um guião novo: frase de abertura (o gancho) nos primeiros 3 segundos, uma ideia por cena, frases de até 13 palavras, fecho com «Link on the channel profile».
2. **Gravar o ecrã.** Partir de [`gravar_60s.cjs`](gravar_60s.cjs): viewport de 360×640 com `deviceScaleFactor: 3` (dá 1080×1920), um fotograma por passo, com a duração de cada um numa lista `concat` do `ffmpeg`. O script desenha o título grande no topo e um círculo onde se toca. Os passos do site são específicos de cada guião: é a parte que se reescreve. Ajudam: [`preparar.py`](preparar.py) (modelo de exemplo em inglês e imagens das folhas).
3. **Narração.** [`voz.py`](voz.py) lê o `.srt` em inglês e escreve `voz.wav` (voz `af_heart`; só acelera se a frase não couber).
4. **Música e efeitos.** [`som.py`](som.py) usa a skill `game-audio-procedural` e escreve `som.wav`. Lê o `tempos.json` e a `lista.txt` da gravação: os nomes das cenas `pronto` e `resultado` e o número de compassos são os do primeiro vídeo e têm de ser ajustados. **Esta cópia do script não foi corrida depois de os caminhos serem ajustados.**
5. **Misturar.** A música baixa enquanto a voz fala:

   ```sh
   ffmpeg -i video-sem-som.mp4 -i som.wav -i voz.wav -filter_complex "[2:a]aresample=48000,volume=1.6,pan=stereo|c0=c0|c1=c0,asplit=2[v1][v2];[1:a]aresample=48000,volume=0.7[m];[m][v1]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[md];[md][v2]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -t 60 -movflags +faststart final.mp4
   ```

6. **Legendas.** Traduzir as frases para um `traducoes.json` e correr [`legendas.py`](legendas.py). As 23 línguas: `pt, pt-BR, es, fr, de, it, nl, pl, sv, cs, ro, el, ru, tr, zh-CN, ja, ko, hi, ca, uk, id, vi` e o inglês.
7. **Verificar.**
   - Duração e volume: `ffmpeg -i final.mp4 -af ebur128=peak=true -f null -` (alvo: cerca de -14 LUFS, pico abaixo de -1 dBFS).
   - Ver alguns fotogramas de cada cena: texto cortado, legendas tapadas, endereço local à vista.
   - Ouvir o vídeo todo. Uma transcrição automática (`faster-whisper`) confirma que a voz se percebe, não que soa bem.

## Cuidados

- O que aparece tem de ser verdade: gravar gerações reais e usar valores reais do drand (não inventar códigos).
- Não prometer «grátis para sempre», não dizer «legal» nem «aprovado pela câmara», e no sorteio usar o drand, não a lotaria.
- Não mostrar o endereço `onrender.com` (o domínio próprio está na #366).
- Modelo e textos de exemplo na língua do vídeo. Os nomes dos desenhos da galeria aparecem em português.
- Publicar só o que já está no site público. No YouTube, assinalar conteúdo sintético se o formulário o pedir (a voz é gerada).
- Vídeos no repositório pesam no histórico (cerca de 10 MB cada): para muitos vídeos, guardar fora (por exemplo, no YouTube ou no armazenamento de ficheiros) e deixar aqui só os guiões e as legendas.

## Skills usadas

Instalam-se em `.claude/skills/` (fora do git). Antes de instalar outra, ver a análise de segurança em skills.sh e ler o código.

| Skill | Repositório (versão usada) | Para quê |
|---|---|---|
| `short-video-scripter` | `aaron-he-zhu/aaron-marketing-skills` (`92f22cc`) | estrutura do guião |
| `viral-hooks` | `rediumvex/viral-hooks-skill` (`e26b339`) | frase de abertura |
| `game-audio-procedural` | `itsjavi/skills` (`390f059`) | música e efeitos por código |

O Kokoro (voz, Apache 2.0) e o ffmpeg são programas, não skills.
