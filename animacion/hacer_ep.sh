#!/bin/bash
# Uso: ./hacer_ep.sh ep1 nombre-del-video   (unos 15 min; las voces se generan antes con voces.py)
set -e; cd "$(dirname "$0")"; e=$1; [ -d node_modules ] || npm install
python3 audio_ep.py $e; rm -rf cuadros-$e; p=(); for a in 0 1 2 3; do node render.js $e $a:4 cuadros-$e & p+=($!); done; for x in "${p[@]}"; do wait $x; done
ffmpeg -v error -y -framerate 30 -i cuadros-$e/%04d.jpg -i $e.mix.wav -af "loudnorm=I=-14:TP=-1.2:LRA=9,aresample=44100" -c:v libx264 -crf 22 -maxrate 7500k -bufsize 12M -preset fast -pix_fmt yuv420p -vf "hqdn3d=2:1.5:3:3,scale=in_range=pc:out_range=tv:out_color_matrix=bt709" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -ac 2 -shortest -movflags +faststart ../videos/$2.mp4
