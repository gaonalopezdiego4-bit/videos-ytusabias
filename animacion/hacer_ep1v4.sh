#!/bin/bash
# Episodio 1 (historia con motivo, giro y castigos absurdos). Unos 25 min.
set -e; cd "$(dirname "$0")"; [ -d node_modules ] || npm install; python3 audio_ep.py ep1v4; rm -rf cuadros-ep1v4
read A B C <<< $(python3 -c "import json;print(*json.load(open('ep1v4.tramos.json')))")
t='&track=ep1v4';d=cuadros-ep1v4;p=(); for i in 0 1 2 3; do (node render.js epprueba$t $i:4:$A $d; node render.js ep1$t $((A+i)):4:$B $d; node render.js epprueba$t $((B+i)):4:$C $d; node render.js ep1$t $((C+i)):4 $d) & p+=($!); done; for x in "${p[@]}"; do wait $x; done
ffmpeg -v error -y -framerate 30 -i cuadros-ep1v4/%04d.jpg -i ep1v4.mix.wav -af "loudnorm=I=-14:TP=-1.2:LRA=9,aresample=44100" -c:v libx264 -crf 22 -maxrate 6500k -bufsize 12M -preset fast -pix_fmt yuv420p -vf "hqdn3d=2:1.5:3:3,scale=in_range=pc:out_range=tv:out_color_matrix=bt709" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -ac 2 -shortest -movflags +faststart ../videos/culpable-o-inocente-1-microondas-v5.mp4
