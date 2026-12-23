# Mezcla de un episodio: python3 audio_ep.py ep1  -> ep1.track.json + ep1.mix.wav
import re,sys,json,subprocess,numpy as np,wave
ep=sys.argv[1];src=open('audio.py').read();exec(src[:src.index('def build(')])  # efectos compartidos
C=json.load(open(ep+'.json'));SR=44100
TEMPO=C.get('tempo',{'N':1.1,'O':1.12});GAP=C.get('pausas',{})
TONO=C.get('tono',{})
def load(k,q,p=1):
    raw=subprocess.run(['ffmpeg','-v','error','-i',f'voces/{ep}/{k}.mp3','-af',f'aresample=44100,asetrate={int(44100*p)},aresample=44100,atempo={q/p}','-ar','44100','-ac','1','-f','s16le','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.int16)/32768
# "corta": acorta los silencios dentro de cada frase a ese máximo (s) sin tocar la velocidad de la voz
CORTA=C.get('corta')
def acorta(y):
    e=np.convolve(np.abs(y),np.ones(882)/882,'same');q=e<.018;n=len(y);keep=np.ones(n,bool);i=0;m=int((CORTA or 9)*SR)
    while i<n:
        if q[i]:
            j=i
            while j<n and q[j]:j+=1
            if j-i>m and i>0 and j<n:keep[i+m//2:j-(m-m//2)]=False
            i=j
        else:i+=1
    z=[];ed=np.flatnonzero(np.diff(np.r_[0,keep.astype(int),0]));f=int(.006*SR)
    for a,b in zip(ed[::2],ed[1::2]):
        p=y[a:b].copy();p[:f]*=np.linspace(0,1,f);p[-f:]*=np.linspace(1,0,f);z.append(p)
    return np.concatenate(z),np.r_[0,np.cumsum(keep)]/SR
t=.12;L={};words=[];mouth={};parts=[]
for l in C['lineas']:
    k,who=l['k'],l['quien'];q=TEMPO.get(who,1.05);x=norm(load(k,q,TONO.get(who,1)));e=np.convolve(np.abs(x),np.ones(882)/882,'same');on=np.where(e>.02)[0]
    a0=max(0,on[0]/SR-.03);a1=min(len(x)/SR,on[-1]/SR+.07);y=x[int(a0*SR):int(a1*SR)].copy();h=300;y[:h]*=np.linspace(0,1,h);y[-h:]*=np.linspace(1,0,h);mp=None
    if CORTA:y,mp=acorta(y);a1=a0+len(y)/SR
    L[k]=dict(s=round(t,3),e=round(t+a1-a0,3),quien=who);parts.append((t,y,k,who,a0,q,mp));t+=a1-a0+GAP.get(k,.15)
DUR=round(t*30)/30;N=int(DUR*SR);NF=int(round(DUR*30));v=np.zeros(N)
def add(m,x,t,g=1):
    i=int(t*SR)
    if i<0 or i>=N:return
    x=x[:N-i];m[i:i+len(x)]+=x*g
for t0,y,k,who,a0,q,mp in parts:
    add(v,y,t0);a=json.load(open(f'voces/{ep}/{k}.json'));o,w=mouth.setdefault(who,(np.zeros(NF),np.zeros(NF)));env=np.array([np.sqrt(np.mean(y[int(n/30*SR):int((n+1)/30*SR)]**2)) for n in range(int(len(y)/SR*30))]);env=np.clip(env/.2,0,1)**.7;env[env<.12]=0
    tag=False;cur=None
    for c,s,e in zip(a['characters'],a['character_start_times_seconds'],a['character_end_times_seconds']):
        if c=='[':tag=True
        if tag:tag=c!=']';continue
        s=max(0,s/q-a0);e=e/q-a0
        if mp is not None:s,e=(float(mp[min(len(mp)-1,max(0,int(v*SR)))]) for v in(s,e))
        if c==' ':
            if cur:words.append(cur)
            cur=None;continue
        if cur is None:cur=[c,t0+s,t0+e,k]
        else:cur[0]+=c;cur[2]=t0+e
        z=SH.get(c.lower(),(.42,.9))
        for n in range(int(s*30),min(int(e*30)+1,len(env))):
            i=int(t0*30)+n
            if i<NF:o[i]=z[0]*(.35+.65*env[n])*(env[n]>0);w[i]=z[1]
    if cur:words.append(cur)
out={k:dict(o=np.convolve(o,[.2,.6,.2],'same').round(3).tolist(),w=np.where(w==0,.9,w).round(3).tolist()) for k,(o,w) in mouth.items()}
json.dump(dict(dur=DUR,L=L,words=words,mouth=out),open(ep+'.track.json','w'))
s=np.zeros(N);m=np.zeros(N)
def crowd(d):
    t=T(d);return sum(noise(d,250+i*90,900+i*200)*(.6+.4*np.sin(2*np.pi*(2.1+i*.7)*t+i)) for i in range(4))/3*np.minimum(1,np.minimum(t/.1,(d-t)/.3))
def gavel():
    t=T(.35);return np.sin(2*np.pi*190*t)*np.exp(-t*28)+.7*np.sin(2*np.pi*420*t)*np.exp(-t*45)+.5*noise(.35,300,2500)*np.exp(-t*60)
g=globals();S={k:x['s'] for k,x in L.items()};E={k:x['e'] for k,x in L.items()}
exec(open(ep+'_sfx.py').read())
e=np.convolve(np.abs(v),np.ones(4410)/4410,'same');duck=1-.5*np.clip(e/.05,0,1);x=np.tanh((v+s+m*duck)*1.25)*.88;f=int(.05*SR);x[-f:]*=np.linspace(1,0,f)
w=wave.open(ep+'.mix.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype(np.int16).tobytes());w.close()
print(DUR,NF,{k:(round(float(x['s']),2),round(float(x['e']),2)) for k,x in L.items()})
