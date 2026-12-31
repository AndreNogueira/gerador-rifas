# ruff: noqa
"""Música e efeitos do vídeo de 60 s, todos criados por código. Correr dentro da pasta de saída de `gravar_60s.cjs`:

    uv run --no-project --with numpy --with scipy --with soundfile --with pillow python som.py <skill>/scripts

Escreve `som.wav`. Os caminhos foram ajustados depois de o som do vídeo ter sido gerado e esta cópia não voltou a ser corrida.
Juntar ao vídeo:

    ffmpeg -i raffle-60s-en.mp4 -i som.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -t 60 saida.mp4
"""
import json, re, sys, numpy as np, soundfile as sf
from PIL import Image
sys.path.insert(0, sys.argv[1])          # a pasta `scripts` da skill game-audio-procedural
import instruments as I
from music import common as C
from sequencer import Song
from mixer import render
from core import SR

# 128 BPM: 32 compassos = 60 s
s = Song("rifas", 128, 32, seed=7)
k = C.kit(kick_tone=52.0)
C.drum_tracks(s)
s.track("bass", I.DeepBass(), level=-17.0, duck=0.25)
s.track("lead", I.Pluck(), level=-17.0, reverb=0.18, delay=0.14)
s.track("keys", I.EPiano(), level=-20.0, reverb=0.15, pan=0.15, duck=0.12)
s.track("pad", I.Pad(), level=-25.0, reverb=0.3, duck=0.35, width=1.4)
s.track("bell", I.Bell(), level=-21.0, reverb=0.3, delay=0.1)
P4 = "C | G | Am | F |"
A = "E5:4 G5:2 C6:2 . . B5:2 G5:4 | D5:4 G5:2 B5:2 . . A5:2 G5:4 | C5:4 E5:2 A5:2 . . G5:2 E5:4 | F5:4 A5:2 C6:2 . . B5:2 G5:4 |"
B = "G5:2 E5:2 G5:2 C6:4 D6:2 E6:4 | D6:2 B5:2 G5:2 B5:4 D6:2 G5:4 | C6:2 A5:2 E5:2 A5:4 C6:2 E6:4 | F6:4 E6:2 D6:2 C6:4 D6:4 |"
drums_a = {"kick": "X.......X.......", "hat": "..x...x...x...x.", "clap": "....x.......x..."}
drums_b = {"kick": "X...X...X...X...", "hat": "x.x.x.x.x.x.x.x.", "clap": "....x.......x..."}
for bar in range(0, 32, 4):
    s.chords(bar, P4)
    s.sustain_chords("pad", bar, 4, center=62, vel=0.5)
    s.comp("keys", bar, 4, ". . x . . . x . . . x . . x . .", center=64, vel=0.55, gate=0.7)
for bar in range(4, 28, 4):                                   # do segundo bloco ao penultimo ha bateria e baixo
    meio = 12 <= bar < 24
    C.beat(s, bar, 4, k, drums_b if meio else drums_a, vel=0.85)
    s.groove("bass", bar, 4, "1:2 . 1 . . 5 . 1:2 . 1 . 5 . 8 .", octave=1, low=33)
    s.notes("lead", bar, B if meio else A, vel=0.75)
s.notes("lead", 0, A, vel=0.6)
s.notes("lead", 28, B, vel=0.6)
C.riser(s, 4, 1, 0.5, seed=1); C.riser(s, 16, 1, 0.45, seed=2)
for b in (4, 12, 24, 28): C.crash(s, b, 0.5)
musica = render(s, tail=2.0, target_lufs=-17.0)[: 60 * SR]
musica[-int(2.5 * SR):] *= np.linspace(1, 0, int(2.5 * SR))[:, None] ** 1.5

# efeitos
rng = np.random.default_rng(3)
def env(n, a, d): t = np.arange(n) / SR; return np.minimum(1, t / a) * np.exp(-t / d)
def clique():
    n = int(.07 * SR); t = np.arange(n) / SR
    return (np.sin(2*np.pi*1350*t) * .7 + rng.standard_normal(n) * .15) * env(n, .001, .012) * .5
def sopro():
    n = int(.45 * SR); x = rng.standard_normal(n); y = np.zeros(n); z = 0.0
    a = np.interp(np.arange(n), [0, n*.6, n], [.02, .25, .03])
    for i in range(n): z += a[i] * (x[i] - z); y[i] = z
    return y * np.sin(np.pi * np.arange(n) / n) ** 2 * .35
def sino():
    n = int(1.2 * SR); out = np.zeros(n)
    for j, f in enumerate((1046.5, 1318.5, 1568.0, 2093.0)):
        o = int(j * .09 * SR); t = np.arange(n - o) / SR
        out[o:] += (np.sin(2*np.pi*f*t) + .25*np.sin(2*np.pi*2.76*f*t)*np.exp(-t/.08)) * env(n - o, .002, .28) * .16
    return out
fx = np.zeros_like(musica)
def por(t, x, g=1.0):
    i = max(0, int(t * SR)); x = x[: len(fx) - i]; fx[i:i + len(x)] += (x * g)[:, None]
tempos = json.load(open('tempos.json'))
for k_, (a, b) in tempos.items():
    if a: por(a - .25, sopro(), .8)
por(tempos['pronto'][0] + .05, sino()); por(tempos['resultado'][0] + .05, sino())
# cliques: os fotogramas com o circulo roxo do toque
t, antes, n = 0.0, False, 0
for f, d in re.findall(r"file '([^']+)'\nduration ([\d.]+)", open('lista.txt').read()):
    px = np.asarray(Image.open(f).convert('RGB').resize((270, 480)), dtype=int)
    roxo = ((abs(px[..., 0]-106) < 28) & (abs(px[..., 1]-53) < 28) & (abs(px[..., 2]-245) < 22)).sum()
    toque = roxo > 60
    if toque and not antes: por(t, clique()); n += 1
    antes = toque; t += float(d)
mix = musica + fx
mix *= min(1.0, 10 ** (-1.5 / 20) / np.abs(mix).max())
sf.write('som.wav', mix, SR)
print('cliques', n, 'duracao', round(len(mix) / SR, 2))
