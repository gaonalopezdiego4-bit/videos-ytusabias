#!/bin/bash
# Uso: ./hacer.sh bombillo | fosforo   (necesita node, playwright, python3+numpy y ffmpeg)
set -e; cd "$(dirname "$0")"; n=$1
[ -d node_modules ] || npm install
for m in voces/*.mp3; do ffmpeg -v error -y -i "$m" -ar 44100 -ac 1 "${m%.mp3}.wav"; done
python3 audio.py; rm -rf cuadros-$n
node render.js $n 0:2 cuadros-$n & a=$!; node render.js $n 1:2 cuadros-$n & b=$!; wait $a; wait $b
ffmpeg -v error -y -framerate 30 -i cuadros-$n/%04d.jpg -i $n.mix.wav -af "loudnorm=I=-14:TP=-1.2:LRA=9,aresample=44100" -c:v libx264 -crf 21 -maxrate 16M -bufsize 24M -preset slow -pix_fmt yuv420p -vf "hqdn3d=2:1:3:3,scale=in_range=pc:out_range=tv:out_color_matrix=bt709" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -ac 2 -t 10 -movflags +faststart ../videos/$n-ropa.mp4
