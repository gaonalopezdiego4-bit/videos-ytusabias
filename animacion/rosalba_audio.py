# Sonido de la prueba de "La otra Rosalba" (sin voces): python3 rosalba_audio.py -> eprosalba.mix.wav
import re,sys,json,subprocess,numpy as np,wave
src=open('audio.py').read();exec(src[:src.index('def build(')]);SR=44100;DUR=13.2;N=int(DUR*SR);s=np.zeros(N);m=np.zeros(N);words=[];S={}
def add(m,x,t,g=1):
    i=int(t*SR)
    if 0<=i<N:x=x[:N-i];m[i:i+len(x)]+=x*g
i0=open('epnevera_sfx.py').read();exec(i0[:i0.index("nv=W(")])
Q1,Q2,Q3=3.5,6.0,8.2;tr=fxs('trueno')
def lluvia(d,a,b):
    t=T(d);return noise(d,a,b)*(.85+.15*np.sin(2*np.pi*.6*t))*np.minimum(1,np.minimum(t/.05,(d-t)/.08))
def toc():
    t=T(.22);return np.sin(2*np.pi*(118+60*np.exp(-t*50))*t)*np.exp(-t*24)+.55*noise(.22,350,2600)*np.exp(-t*70)
add(s,lluvia(Q1,500,6500),0,.13);add(s,lluvia(Q2-Q1,200,1500),Q1,.13);add(s,lluvia(Q3-Q2,700,8500),Q2,.24);add(s,tr[:int(2*SR)],.05,.35)
paso(.1,1.25,.20,.45);paso(.1,1.3,.42,.25)
for k in(1.55,1.85,2.15):add(s,toc(),k-.01,1.0)
paso(Q1,Q1+1.0,.24,.6);paso(Q1+.55,Q1+1.15,.2,.35);add(s,noise(.25,1500,6000)*np.hanning(int(.25*SR)),Q1+1.2,.2)
add(s,tr[:int(1.5*SR)],Q2+.62,.75)
for k in range(2):add(s,noise(.36,1200,5200)*np.hanning(int(.36*SR)),Q3+.05+.50*k,.22)
add(s,toc(),Q3+1.55,.45);add(s,noise(.3,300,2000)*np.hanning(int(.3*SR)),Q3+1.45,.18)
add(s,fxs('golpe')[:int(.8*SR)],Q3+1.96,.45);add(s,fxs('asombro')[:int(.8*SR)],Q3+3.02,.30)
for k in range(3):add(s,thud(),Q3+2.95+.40*(k+1)-.02,.75)
add(s,sweep(60,170,.8),Q3+4.2,.45);add(s,tr[:int(1*SR)],Q3+4.32,.28)
add(m,fund(pista('1-misterio.mp3',0,Q3+2.9),.1,.12),0,.9);add(m,fund(pista('1-misterio.mp3',12,14.2),.2,.4),Q3+3.0,.8)
x=np.tanh((s+m)*1.2)*.88;f=int(.08*SR);x[-f:]*=np.linspace(1,0,f);w=wave.open('eprosalba.mix.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype(np.int16).tobytes());w.close();print('ok',DUR)
