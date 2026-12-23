# Sonido de la prueba "Modo avión" (sin voces): python3 epavion_audio.py -> epavion.mix.wav
import subprocess,wave,numpy as np
src=open('audio.py').read();exec(src[:src.index('def build(')])
DUR=12.6;N=int(DUR*SR);s=np.zeros(N);m=np.zeros(N)
def lee(f,q='anull'):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af',q,'-ac','1','-ar','44100','-f','s16le','-'],capture_output=True).stdout,np.int16)/32768
def fx(k,d=None):
    x=lee(f'efectos/{k}.mp3');x=x/np.abs(x).max();return x if d is None else x[:int(d*SR)]*np.linspace(1,0,min(len(x),int(d*SR)))**.5
def pista(f,a,d,g,q='anull'):
    x=lee('musica/'+f,q);x=x*.17/np.sqrt(np.mean(x[x!=0]**2));x=x[int(a*SR):int((a+d)*SR)].copy();n=int(.03*SR);x[:n]*=np.linspace(0,1,n);x[-n:]*=np.linspace(1,0,n);return x*g
def thud():
    t=T(.5);return np.sin(2*np.pi*np.cumsum(50+110*np.exp(-t*25))/SR)*np.exp(-t*8)
def motor(d,a,b):
    t=T(d);f=np.linspace(a,b,len(t));p=2*np.pi*np.cumsum(f)/SR;return (sum(np.sin(p*k+k)/k for k in(1,2,3,4,5))*.25+.5*noise(d,200,2600))*np.minimum(1,np.minimum(t/.15,(d-t)/.15))
def acorde(ns,d):
    t=T(d);return sum(np.sin(2*np.pi*hz(n)*t+.6*np.sin(2*np.pi*hz(n)*2*t)*np.exp(-t*2)) for n in ns)/len(ns)*np.minimum(t/.02,1)*np.exp(-t*1.1)
SW,TA,BU,AR,TB,TC,TD=1.75,2.75,3.4,6.4,7.35,9.75,10.75
# cuarto: lluvia y regaño
for a,b in((0,TA),(TD,DUR)):add(s,noise(b-a,900,7000)*.04,a)
add(s,pop(300,900,.15),.1,.5);add(s,thud(),.14,.4);add(s,pop(500,1300,.1),1.25,.4);add(s,click(),SW,1.0);add(s,ding(1318),SW+.02,.3);add(s,ding(1976),SW+.14,.3)
add(s,sweep(160,1900,TA-SW-.1),SW+.1,.3);add(s,whoosh(1.0,300,5000),SW+.1,.6)
# el mundo se vuelve una lámina, y se rompe
add(s,thud(),TA,.9);add(s,whoosh(.65,150,1400),TA,.7)
add(s,thud(),BU,1.2);add(s,fx('trueno',1.6),BU,.5)
for i in range(26):add(s,ding(1500+2600*rng.random()),BU+.02+.03*i*rng.random()*1.6,.05)
add(s,motor(TB-BU,70,150),BU,.35)
for q in(3.72,4.55,5.2,5.8,6.3):add(s,whoosh(.55,300,4200),q-.1,.55)
add(s,sweep(300,1500,.4),3.72,.25);add(s,thud(),4.25,.9);add(s,acorde((57,64,69,73,76),1.8),4.25,.55)
for i in range(20):add(s,click(),AR-.25+.035*i,.25)
add(s,sweep(1800,300,.3),6.98,.3);add(s,thud(),TB,.8)
# pila que baja y alarma
for i in range(6):add(s,ding(900-i*70),7.9+i*.22,.12)
for q in(9.2,9.36,9.52):add(s,pop(900,880,.12),q,.5)
# regreso
add(s,thud(),TC,1.0);add(s,sweep(1500,110,TD-TC),TC,.4);add(s,motor(TD-TC,150,40)*(np.sin(2*np.pi*9*T(TD-TC))>-.2),TC,.45);add(s,whoosh(1.0,300,5000),TC,.6)
add(s,thud(),TD+.1,1.3);add(s,fx('resorte',.6),TD+.15,.3);add(s,pop(300,1000,.14),TD+.75,.6)
# música
add(m,pista('1-misterio.mp3',0,TA,.7),0);add(m,pista('3-persecucion.mp3',2,TB-BU,.75),BU);add(m,pista('2-latino.mp3',4,TC-TB,1.2,'atempo=1.18'),TB);add(m,pista('3-persecucion.mp3',7,TD-TC,.6,'asetrate=33000,aresample=44100'),TC);add(m,pista('2-latino.mp3',12.4,1.5,.6),TD+.95)
x=np.tanh((s*.8+m)*1.2)*.88;f=int(.05*SR);x[-f:]*=np.linspace(1,0,f);w=wave.open('epavion.mix.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype(np.int16).tobytes());w.close();print(DUR,len(x)/SR)
