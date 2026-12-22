import numpy as np, json, wave
SR=44100;N=SR*10;FPS=30;NF=300;rng=np.random.default_rng(3)
def rd(k):
    w=wave.open('voces/'+k+'.wav');return np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768
def norm(x,r=.17):
    a=np.abs(x)>.02;x=x*(r/np.sqrt(np.mean(x[a]**2)));return np.tanh(x*1.1)/1.1
def T(d):return np.arange(int(d*SR))/SR
def noise(d,lo,hi):
    n=int(d*SR);f=np.fft.rfft(rng.standard_normal(n));q=np.fft.rfftfreq(n,1/SR)
    f*=np.exp(-(lo/np.maximum(q,1))**4)*np.exp(-(q/hi)**4);x=np.fft.irfft(f,n);return x/np.abs(x).max()
def pluck(f,d=.5):
    t=T(d);return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(7+5*k))/k for k in(1,2,3))*np.minimum(t/.003,1)
def add(m,x,t,g=1):
    i=int(t*SR);x=x[:max(0,N-i)];m[i:i+len(x)]+=x*g
def pop(a=300,b=900,d=.12):
    t=T(d);return np.sin(2*np.pi*np.cumsum(a+(b-a)*t/d)/SR)*np.exp(-t*22)
def ding(f=1568):
    t=T(1.1);return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.01*t))*np.exp(-t*5)
def click():
    x=noise(.05,1500,8000)*np.exp(-T(.05)*120);y=np.zeros(int(.12*SR));y[:len(x)]+=x;i=int(.045*SR);y[i:i+len(x)]+=.6*x;return y
def sweep(a,b,d):
    t=T(d);return np.sin(2*np.pi*np.cumsum(a*(b/a)**(t/d))/SR)*np.sin(np.pi*t/d)
def whoosh(d,lo=300,hi=3500):
    t=T(d);return noise(d,lo,hi)*np.sin(np.pi*t/d)**2
def hz(n):return 440*2**((n-69)/12)
def music(m,t0,t1,ch,g,bt=.25):
    i=0;t=t0
    while t<t1-.05:
        c=ch[(i//8)%len(ch)];add(m,pluck(hz(c[[0,1,2,1,3,1,2,1][i%8]]+12)),t,g)
        if i%4==0:add(m,pluck(hz(c[0]-12),.6),t,g*1.6)
        t+=bt;i+=1
SH={'a':(1,1),'á':(1,1),'e':(.7,1.1),'é':(.75,1.1),'i':(.45,1.15),'í':(.45,1.15),'o':(.85,.62),'ó':(.95,.65),'u':(.5,.45),'ú':(.5,.45),'m':(0,.9),'b':(.05,.9),'p':(0,.9)}
def build(name,lines):
    v=np.zeros(N);tr={};words=[]
    for k,t0,a0,a1,who in lines:
        x=norm(rd(k))[int(a0*SR):int(a1*SR)].copy();h=300;x[:h]*=np.linspace(0,1,h);x[-h:]*=np.linspace(1,0,h);add(v,x,t0)
        a=json.load(open('voces/'+k+'.json'));tag=False;cur=None
        o,w=tr.setdefault(who,(np.zeros(NF),np.zeros(NF)))
        env=np.array([np.sqrt(np.mean(x[int(n/FPS*SR):int((n+1)/FPS*SR)]**2)) for n in range(int(len(x)/SR*FPS))]);env=np.clip(env/.2,0,1)**.7;env[env<.12]=0
        for c,s,e in zip(a['characters'],a['character_start_times_seconds'],a['character_end_times_seconds']):
            if c=='[':tag=True
            if tag:
                tag=c!=']';continue
            if e<=a0 or s>=a1:continue
            s-=a0;e-=a0
            if c==' ':
                if cur:words.append(cur)
                cur=None;continue
            if cur is None:cur=[c,t0+s,t0+e,k]
            else:cur[0]+=c;cur[2]=t0+e
            z=SH.get(c.lower(),(.42,.9))
            for n in range(int(s*FPS),min(int(e*FPS)+1,len(env))):
                q=int(t0*FPS)+n
                if q<NF:o[q]=z[0]*(.35+.65*env[n])*(env[n]>0);w[q]=z[1]
        if cur:words.append(cur)
    out={}
    for who,(o,w) in tr.items():
        o=np.convolve(o,[.2,.6,.2],'same');w=np.where(w==0,.9,w);out[who]=dict(o=o.round(3).tolist(),w=w.round(3).tolist())
    json.dump(dict(mouth=out,words=words),open(name+'.track.json','w'));return v
def fin(name,v,s,mu):
    e=np.convolve(np.abs(v),np.ones(4410)/4410,'same');duck=1-.5*np.clip(e/.05,0,1)
    x=np.tanh((v+s+mu*duck)*1.25)*.88;f=int(.03*SR);x[-f:]*=np.linspace(1,0,f)
    w=wave.open(name+'.mix.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype(np.int16).tobytes());w.close()
v=build('bombillo',[('n1',.3,0,9,'N'),('n2',1.75,0,9,'N'),('b2',4.5,0,9,'B'),('b3',6.5,.6,1.7,'B'),('n3',8.08,0,9,'N')])
s=np.zeros(N);m=np.zeros(N)
def cricket(t,t1):
    while t<t1:
        for i in range(3):
            z=T(.035);add(s,np.sin(2*np.pi*4300*z)*np.sin(np.pi*z/.035),t+i*.05,.03)
        t+=.55
cricket(.05,3.4);cricket(8.2,9.8)
music(m,.1,3.6,[(57,60,64,69),(53,57,60,65)],.03,.3)
for a in(.9,2.6):add(s,pop(700,500,.06),a,.1)
add(s,click(),3.73,.7);add(s,ding(),3.76,.12);add(s,sweep(200,900,.35),3.76,.12)
add(s,whoosh(.3),4.27,.25);add(s,pop(),4.75,.3);add(s,ding(2093),4.8,.09)
music(m,4.4,6.4,[(60,64,67,72)],.055,.2)
add(s,sweep(500,330,.3),7.0,.08)
for a in(7.45,7.62,7.8):add(s,noise(.07,2000,9000)*np.exp(-T(.07)*30),a,.2)
add(s,click(),7.95,.7);add(s,sweep(600,90,.6),7.97,.18)
fin('bombillo',v,s,m)
v=build('fosforo',[('m1',.05,0,9,'N'),('m2',2.95,0,9,'B'),('f3',5.05,0,9,'F'),('f4',7.85,2.08,9,'F'),('m3',8.85,.18,9,'N')])
s=np.zeros(N);m=np.zeros(N)
music(m,0,2.9,[(60,64,67,72),(65,69,72,77)],.05,.3)
add(s,whoosh(.28),2.76,.22)
t=T(.65);add(s,noise(.65,500,3000)*(t/.65)**2,4.38,.16);add(s,sweep(150,700,.6),4.4,.1)
t=T(.8);add(s,noise(.8,120,4000)*np.minimum(t/.03,1)*np.exp(-t*4),5.0,.6)
add(s,noise(2.1,60,500),5.0,.09)
for q in rng.uniform(5.1,7.1,45):add(s,noise(.012,1500,9000),q,rng.uniform(.05,.2))
add(s,whoosh(.3),6.8,.25);add(s,noise(.55,300,5000)*np.exp(-T(.55)*5),7.18,.6)
add(s,noise(.9,3500,12000)*np.exp(-T(.9)*4),7.25,.28)
for q in(8.0,8.5,9.2,9.6):add(s,pop(500,1100,.07),q,.08)
fin('fosforo',v,s,m)
