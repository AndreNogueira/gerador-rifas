"""Narração de um vídeo de 60 s: lê um `.srt` em inglês (por omissão `legendas/raffle-60s.en.srt`) com a voz Kokoro (Apache 2.0, corre no computador).

Numa pasta com `kokoro-v1.0.onnx` e `voices-v1.0.bin` (github.com/thewh1teagle/kokoro-onnx, «model-files-v1.0»):

    uv run --no-project --with kokoro-onnx --with soundfile --with numpy python <repo>/docs/divulgacao/videos/voz.py [ficheiro.en.srt]

Escreve `voz.wav`. Para misturar com o vídeo sem som e com a música de `som.py` (a música baixa enquanto a voz fala):

    ffmpeg -i video-sem-som.mp4 -i som.wav -i voz.wav -filter_complex "[2:a]aresample=48000,volume=1.6,pan=stereo|c0=c0|c1=c0,asplit=2[v1][v2];
    [1:a]aresample=48000,volume=0.7[m];[m][v1]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[md];
    [md][v2]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]"
    -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -t 60 saida.mp4
"""
import sys
from pathlib import Path

import numpy as np
import soundfile
from kokoro_onnx import Kokoro

TAXA = 24000


def segundos(hora: str) -> float:
    h, m, s = hora.replace(",", ".").split(":")
    return int(h) * 3600 + int(m) * 60 + float(s)


def main() -> None:
    motor = Kokoro("kokoro-v1.0.onnx", "voices-v1.0.bin")
    ficheiro = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "legendas" / "raffle-60s.en.srt"
    srt = ficheiro.read_text(encoding="utf-8")
    pista = np.zeros(60 * TAXA, dtype=np.float32)
    for bloco in srt.strip().split("\n\n"):
        _, tempo, texto = bloco.split("\n", 2)
        inicio, fim = (segundos(x) for x in tempo.split(" --> "))
        fala, cabe, velocidade = texto.replace("0–9", "zero to nine"), fim - inicio - 0.25, 1.0
        while True:  # acelera só se a frase não couber na cena
            audio, taxa = motor.create(fala, voice="af_heart", speed=velocidade, lang="en-us")
            if len(audio) / taxa <= cabe or velocidade >= 1.3:
                break
            velocidade = min(1.3, velocidade * len(audio) / taxa / cabe + 0.01)
        assert taxa == TAXA
        i = int((inicio + 0.15) * TAXA)
        audio = audio[: len(pista) - i]
        pista[i : i + len(audio)] += audio
        print(f"{inicio:5.1f} s  {texto}")
    soundfile.write("voz.wav", pista, TAXA)


if __name__ == "__main__":
    main()
