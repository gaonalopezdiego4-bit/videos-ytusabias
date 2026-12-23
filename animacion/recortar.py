# Quita silencios largos dentro de cada frase sin acelerar la voz: python3 recortar.py epX [máximo_seg] (lee voces/epX/orig, escribe voces/epX)
import sys,json,os,shutil,subprocess,wave,numpy as np
ep=sys.argv[1];mx=float(sys.argv[2]) if len(sys.argv)>2 else .16;D=f'voces/{ep}';O=D+'/orig';os.makedirs(O,exist_ok=True)
for l in json.load(open(ep+'.json'))['lineas']:
    k=l['k'];m=l.get('hueco',mx)
    for x in('.mp3','.json'):
        if not os.path.exists(f'{O}/{k}{x}') or '--nuevas' in sys.argv and k in sys.argv:shutil.copy(f'{D}/{k}{x}',f'{O}/{k}{x}')
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{O}/{k}.mp3','-ar','44100','-ac','1','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(float);h=441
    e=np.array([np.abs(x[i:i+h]).max() for i in range(0,len(x),h)]);q=e<max(e)*.03;cut=[];i=0
    while i<len(q):
        j=i
        while j<len(q) and q[j]:j+=1
        if i and j<len(q) and (j-i)/100>m:cut.append(((i/100+m*.6),(j/100-m*.4)))
        i=max(j,i+1)
    y=[];p=0
    for a,b in cut:
        s=x[int(p*44100):int(a*44100)].copy();n=200;s[-n:]*=np.linspace(1,0,n);y.append(s);p=b
    y.append(x[int(p*44100):]);y=np.concatenate(y).astype(np.int16)
    f=lambda t:t-sum(min(max(t-a,0),b-a) for a,b in cut)
    a=json.load(open(f'{O}/{k}.json'))
    for c in('character_start_times_seconds','character_end_times_seconds'):a[c]=[f(t) for t in a[c]]
    json.dump(a,open(f'{D}/{k}.json','w'));subprocess.run(['ffmpeg','-v','error','-y','-f','s16le','-ar','44100','-ac','1','-i','-','-b:a','160k',f'{D}/{k}.mp3'],input=y.tobytes())
    print(k,round(len(x)/44100,2),'->',round(len(y)/44100,2))
