# Voces provisionales de robot (sin créditos) para marcar los tiempos: python3 provisional.py epNOMBRE. Las reales las reemplazan con voces.py
import json,sys,re,os,subprocess
ep=sys.argv[1];C=json.load(open(ep+'.json'));os.makedirs('voces/'+ep,exist_ok=True)
V=dict(N=('es-419',38,150),H=('es-419+m3',58,160),M=('es+m7',8,140),A=('es-419+f2',45,150),F=('es-419+f2',58,165),D=('es-419+f2',36,120))
for l in C['lineas']:
    k=l['k'];tx=re.sub(r'\[.*?\] ?','',l['texto']);v,p,s=V.get(l['quien'],V['N']);w=f'/tmp/{ep}-{k}.wav'
    subprocess.run(['espeak-ng','-v',v,'-p',str(p),'-s',str(s),'-w',w,tx],check=True);subprocess.run(['ffmpeg','-v','error','-y','-i',w,f'voces/{ep}/{k}.mp3'],check=True);os.remove(w)
    d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'voces/{ep}/{k}.mp3'],capture_output=True).stdout)-.25
    pe=[4 if c in '…' else 2.2 if c in ',.' else .5 if c in '¿¡' else 1 for c in tx];T=sum(pe);a=0;ini=[];fin=[]
    for q in pe:ini.append(a/T*d);a+=q;fin.append(a/T*d)
    json.dump(dict(characters=list(tx),character_start_times_seconds=ini,character_end_times_seconds=fin),open(f'voces/{ep}/{k}.json','w'))
