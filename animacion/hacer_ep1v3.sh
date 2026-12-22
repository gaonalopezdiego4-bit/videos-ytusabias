#!/bin/bash
# Episodio 1 completo: apertura (epprueba.js) + tribunal (ep1.js) + interior (epdentro.js). Unos 30 min.
set -e; cd "$(dirname "$0")"; [ -d node_modules ] || npm install; python3 audio_ep.py ep1v3; rm -rf cuadros-ep1v3
read A P G <<< $(python3 -c "import json,math;L=json.load(open('ep1v3.track.json'))['L'];print(len(json.load(open('ep1v3.warp.json'))),int((L['p']['s']-.35)*30),math.ceil((L['g']['s']-.07)*30))")
t='&track=ep1v3';d=cuadros-ep1v3;p=(); for i in 0 1 2 3; do (node render.js epprueba$t $i:4:$A $d; node render.js ep1$t $((A+i)):4:$P $d; node render.js epdentro$t $((P+i)):4:$G $d; node render.js ep1$t $((G+i)):4 $d) & p+=($!); done; for x in "${p[@]}"; do wait $x; done
ffmpeg -v error -y -framerate 30 -i cuadros-ep1v3/%04d.jpg -i ep1v3.mix.wav -af "loudnorm=I=-14:TP=-1.2:LRA=9,aresample=44100" -c:v libx264 -crf 22 -maxrate 6500k -bufsize 12M -preset fast -pix_fmt yuv420p -vf "hqdn3d=2:1.5:3:3,scale=in_range=pc:out_range=tv:out_color_matrix=bt709" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -ac 2 -shortest -movflags +faststart ../videos/culpable-o-inocente-1-microondas-v3.mp4
