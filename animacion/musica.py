# Genera música: python3 musica.py <clave>   (gasta créditos de ElevenLabs)
import json,subprocess as sp,sys
P={'1-misterio':'Playful comedy-mystery underscore for a cartoon courtroom story. Sneaky pizzicato strings, plucky upright bass, mischievous clarinet melody in G minor, light finger snaps and brushes, 100 BPM. Starts immediately with the hook, leaves space for a narrator, ends with a single low comedic hit.',
'2-latino':'Playful Colombian-flavoured cartoon mystery underscore. Sneaky acoustic guitar and tiple plucks, guacharaca scraper, soft bongos, muted trumpet with cheeky answers, upright bass, minor key, 104 BPM. Starts immediately, leaves space for a narrator, ends with a trumpet wah and a low hit.',
'3-persecucion':'Frantic cartoon chase music. Fast pizzicato strings, xylophone runs, galloping snare, tuba oom-pah and cheeky clarinet, G minor, 165 BPM. Starts instantly at full energy and stops dead with one big orchestral hit and silence.'}
U='https://api.elevenlabs.io/v1/'
c=lambda:json.loads(sp.run(['curl','-s',U+'user/subscription'],capture_output=True).stdout)['character_count']
k=sys.argv[1];a=c();f=f'musica/{k}.mp3'
print(k,sp.run(['curl','-s','-w','%{http_code} %{content_type}','-o',f,'-X','POST',U+'music?output_format=mp3_44100_128','-H','Content-Type: application/json','-d',json.dumps(dict(prompt=P[k],music_length_ms=15000,model_id='music_v1',force_instrumental=True))],capture_output=True).stdout.decode())
import time;time.sleep(4);print('creditos',a,c())
