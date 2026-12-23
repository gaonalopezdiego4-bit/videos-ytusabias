#!/bin/bash
# Prueba "Los poderes del barrio" (sin voces): dibujo 2D + dimensión 3D
set -e; cd "$(dirname "$0")"; [ -d node_modules ] || npm install
python3 epoderes_audio.py; rm -rf cuadros-epoderes; p=(); for a in 0 1 2 3; do node render.js epoderes $a:4 cuadros-epoderes & p+=($!); done; for x in "${p[@]}"; do wait $x; done
ffmpeg -v error -y -framerate 30 -i cuadros-epoderes/%04d.jpg -i epoderes.mix.wav -af "loudnorm=I=-14:TP=-1.2:LRA=9,aresample=44100" -c:v libx264 -crf 21 -maxrate 7500k -bufsize 14M -preset fast -pix_fmt yuv420p -vf "scale=in_range=pc:out_range=tv:out_color_matrix=bt709" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -ac 2 -shortest -movflags +faststart ../videos/prueba-poderes-del-barrio.mp4
