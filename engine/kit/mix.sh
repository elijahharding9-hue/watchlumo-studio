#!/bin/bash
# mix.sh <folder> <out name>: gentle voice mix. Steady gain instead of loudnorm's riding + hard limiting.
cd "$1"
ffmpeg -v error -y -i vo.wav -af "acompressor=threshold=-26dB:ratio=2.2:attack=12:release=180:knee=6,acompressor=threshold=-17dB:ratio=5:attack=1:release=50:knee=4" vc.wav
L=$(ffmpeg -v info -i vc.wav -af loudnorm=print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p' | jq -r .input_i)
G=$(python3 -c "print(round(-16.3-($L),2))")
ffmpeg -v error -y -i v.mp4 -i vc.wav -i fx.wav -filter_complex "[1:a]volume=${G}dB,aresample=48000[a];[2:a]volume=0.45,aresample=48000[b];[a][b]amix=inputs=2:duration=longest:normalize=0,alimiter=limit=0.89:attack=4:release=60:level=false[o]" -map 0:v -map "[o]" -c:v copy -c:a aac -b:a 192k -movflags +faststart "$2"
echo "gain $G"
