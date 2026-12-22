#!/bin/bash
# Episodio 1 completo: tribunal (ep1.js) + corte interior (epdentro.js). Unos 25 min.
set -e; cd "$(dirname "$0")"; [ -d node_modules ] || npm install; python3 audio_ep.py ep1; rm -rf cuadros-ep1
read A B <<< $(python3 -c "import json,math;L=json.load(open('ep1.track.json'))['L'];print(int((L['p']['s']-.35)*30),math.ceil((L['e']['s']-.07)*30))")
p=(); for i in 0 1 2 3; do (node render.js ep1 $i:4:$A cuadros-ep1; node render.js 'epdentro&track=ep1' $((A+i)):4:$B cuadros-ep1; node render.js ep1 $((B+i)):4 cuadros-ep1) & p+=($!); done; for x in "${p[@]}"; do wait $x; done
ffmpeg -v error -y -framerate 30 -i cuadros-ep1/%04d.jpg -i ep1.mix.wav -af "loudnorm=I=-14:TP=-1.2:LRA=9,aresample=44100" -c:v libx264 -crf 22 -maxrate 7500k -bufsize 12M -preset fast -pix_fmt yuv420p -vf "hqdn3d=2:1.5:3:3,scale=in_range=pc:out_range=tv:out_color_matrix=bt709" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -ac 2 -shortest -movflags +faststart ../videos/culpable-o-inocente-1-microondas-v2.mp4
