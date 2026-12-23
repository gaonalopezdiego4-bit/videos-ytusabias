# Genera voces: python3 voces.py ep1 [clave ...]   (gasta créditos de ElevenLabs)
import json,base64,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
ep=sys.argv[1];G=json.load(open(f'{ep}.json'));V=G['voces']
if G.get('guion'):  # "guion": "guiones/x.txt" exige la aprobación del jurado antes de gastar créditos
    import os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
    from jurado import fases
    fases.exigir_aprobado(os.path.join(os.path.dirname(os.path.abspath(__file__)),G['guion']))
def go(l):
    r=subprocess.run(['curl','-s','-X','POST',f"https://api.elevenlabs.io/v1/text-to-speech/{V[l['quien']]}/with-timestamps?output_format=mp3_44100_128",'-H','Content-Type: application/json','-d',json.dumps({'text':l['texto'],'model_id':l.get('modelo','eleven_v3'),'language_code':'es','voice_settings':{'stability':l.get('estabilidad',0.5)}})],capture_output=True).stdout
    d=json.loads(r)
    if 'audio_base64' not in d:return l['k']+' '+r[:300].decode()
    p=f"voces/{ep}/{l['k']}";open(p+'.mp3','wb').write(base64.b64decode(d['audio_base64']));json.dump(d['alignment'],open(p+'.json','w'))
    t=subprocess.run(['curl','-s','https://api.elevenlabs.io/v1/speech-to-text','-F','model_id=scribe_v1','-F','language_code=es','-F',f'file=@{p}.mp3'],capture_output=True).stdout
    return f"{l['k']} {d['alignment']['character_end_times_seconds'][-1]:.2f}s  {json.loads(t).get('text')}"
with ThreadPoolExecutor(2) as x:
    for o in x.map(go,[l for l in G['lineas'] if not sys.argv[2:] or l['k'] in sys.argv[2:]]):print(o)
