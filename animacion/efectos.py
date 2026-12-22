# Efectos y música del episodio (gasta créditos de ElevenLabs): python3 efectos.py [clave ...]
import json,subprocess as sp,sys
from concurrent.futures import ThreadPoolExecutor
U='https://api.elevenlabs.io/v1/'
FX=dict(saxo=('Sultry smooth romantic saxophone lick, late night, cheesy seduction, solo sax with light reverb',3.0),trueno=('Dramatic thunder crack with rain, telenovela',2.5),reja=('Heavy metal prison cell door slamming shut, big clang, short reverb',1.5),puerta=('Wooden door bursting open and flying off its hinges, cartoon crash',1.2),resorte=('Cartoon elastic cable stretching then snapping back, boing twang',1.0),golpe=('Cartoon crash landing, metal appliance and pots clattering on the ground',1.5),martillo=('Judge wooden gavel, two sharp knocks, courtroom reverb',1.2),fuego=('Sudden big fire ignition whoosh then roaring flames',2.2),asombro=('Small crowd surprised gasp then murmur',1.6),sirena=('Short cartoon police siren arriving, two wails',1.5))
MU={'5-telenovela':('Over the top Latin American telenovela score, instrumental: starts with a dramatic orchestral sting, then sorrowful piano and weeping violins in minor key, bolero feel with nylon guitar, 76 BPM, builds to a huge tragic string climax around second 14, ends on a big dramatic final chord. Leaves space for dialogue.',22000),'4-adentro':('Curious wonder underscore with light Colombian flavour: nylon guitar and tiple plucked arpeggios, marimba, soft shaker and guacharaca, upright bass, minor key turning hopeful, 104 BPM, builds slowly in intensity and ends with a bright hit. Leaves space for a narrator.',26000)}
def go(k):
    if k in FX:f,p,b=f'efectos/{k}.mp3','sound-generation',dict(text=FX[k][0],duration_seconds=FX[k][1],prompt_influence=.5)
    else:f,p,b=f'musica/{k}.mp3','music',dict(prompt=MU[k][0],music_length_ms=MU[k][1],model_id='music_v1',force_instrumental=True)
    return k,sp.run(['curl','-s','-w','%{http_code}','-o',f,'-X','POST',U+p+'?output_format=mp3_44100_128','-H','Content-Type: application/json','-d',json.dumps(b)],capture_output=True).stdout.decode()
with ThreadPoolExecutor(2) as x:print(list(x.map(go,sys.argv[1:] or [*FX,*MU])))
