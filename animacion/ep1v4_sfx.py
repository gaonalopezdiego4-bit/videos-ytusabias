# Mezcla del episodio 1 (guion con motivo, giro y castigos)
def fxs(k):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'efectos/{k}.mp3','-ac','1','-ar','44100','-f','s16le','-'],capture_output=True).stdout,np.int16)/32768;return x/np.abs(x).max()
# plano de llegada al tribunal, sin voz
b0=E['oe']+.25;L['b']=dict(s=round(b0,3),e=round(S['d']-.2,3),quien='N');S['b']=b0;E['b']=S['d']-.2
_j=json.load(open('ep1v4.track.json'));_j['L']['b']=L['b'];json.dump(_j,open('ep1v4.track.json','w'))
# reloj de la animación <-> reloj de la voz
wd=lambda k,x:next(w[1] for w in words if w[3]==k and x in w[0].lower())
wq=lambda k,x,d:next((w[1] for w in words if w[3]==k and x in w[0].lower()),S[k]+d)
OD=round((S['b']-.07)*30)/30;CT=E['oa']+.12
def tramo(P):
    x=np.array([a for a,_ in P]);y=np.array([b for _,b in P]);d=np.diff(y)/np.diff(x);n=np.zeros(len(x));n[1:-1]=2*d[1:]*d[:-1]/(d[1:]+d[:-1]);n[0]=d[0];n[-1]=d[-1]
    def f(t):
        i=int(np.clip(np.searchsorted(x,t,'right')-1,0,len(x)-2));h=x[i+1]-x[i];u=(t-x[i])/h
        return (2*u**3-3*u*u+1)*y[i]+(u**3-2*u*u+u)*h*n[i]+(3*u*u-2*u**3)*y[i+1]+(u**3-u*u)*h*n[i+1]
    return f
_a=tramo([(0,0),(wd('oa','termin'),2.36),(CT,3.3)]);_b=tramo([(CT,6.72),(S['ob'],7.42),(E['ob']+.05,8.58),(E['oc']+.05,11.72),(E['oc']+.85,12.5),(OD,12.95)])
warp=lambda t:_a(t) if t<CT-1e-6 else min(12.95,_b(t))
_g=np.linspace(0,OD,4000);_w=np.array([warp(q) for q in _g])
Q2=wq('c2','cinco',1.2);Q3=wq('c3','doce',1.5);F2=int(round((S['c2']-.12)*30));F3=int(round((S['c3']-.12)*30));F4=int(np.ceil((S['n']-.12)*30))
W_=[round(float(warp(i/30)),4) for i in range(int(round(OD*30)))];A_=len(W_)
W_+=[0]*(F2-A_)+[round(100+max(0,1+i/30-Q2),4) for i in range(F2,F3)]+[round(200+max(0,1+i/30-Q3),4) for i in range(F3,F4)]
json.dump(W_,open('ep1v4.warp.json','w'));json.dump([A_,F2,F4],open('ep1v4.tramos.json','w'))
TS=11.72;TB=15.62;_add=add
def add(m,x,t,g=1):
    if t<3.25 or 6.75<t<12.9:_add(m,x,float(np.interp(t,_w,_g)),g)   # los efectos se escriben en el reloj de la animación
def thud(g=1):
    t=T(.4);return g*(np.sin(2*np.pi*(70+90*np.exp(-t*30))*t)*np.exp(-t*11)+.5*noise(.4,200,2500)*np.exp(-t*45))
def step(f=1):
    t=T(.09);return noise(.09,300*f,2200*f)*np.exp(-t*60)+.5*np.sin(2*np.pi*150*f*t)*np.exp(-t*50)
def clang():
    t=T(1.1);return sum(np.sin(2*np.pi*f*t)*np.exp(-t*(3+i*1.5))/(i+1.3) for i,f in enumerate([212,331,547,803,1290]))+.6*noise(1.1,800,6000)*np.exp(-t*35)
# música: tema latino, persecución, corte en seco y vuelve el tema
def pista(f,a,b):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','musica/'+f,'-ac','1','-ar','44100','-f','s16le','-'],capture_output=True).stdout,np.int16)/32768;x=x*.17/np.sqrt(np.mean(x[x!=0]**2));return x[int(a*SR):int(b*SR)].copy()
def fund(x,a,b):
    n=int(a*SR);k=int(b*SR)
    if n:x[:n]*=np.linspace(0,1,n)
    x[-k:]*=np.linspace(1,0,k);return x
_l=pista('2-latino.mp3',0,16);FL=min(len(_l),np.where(np.abs(_l)>.03)[0][-1]+int(.25*SR))/SR
c0=S['ob']-.02;c1=E['oc']+.05
_add(m,fund(pista('2-latino.mp3',0,c0),.01,.08),0,.62);_add(m,fund(pista('3-persecucion.mp3',0,c1-c0),.005,.02),c0,.75)
for q in(.02,.18):add(s,ding(1650),q,.16)
add(s,whoosh(.4),.9,.3);add(s,sweep(400,1100,.35),.95,.07);add(s,pop(),1.74,.3);add(s,ding(1300),1.76,.08)
add(s,whoosh(.25),2.34,.35);add(s,fxs('reja'),2.52,.75);add(s,thud(),2.55,.35);add(s,whoosh(.5),3.3,.3)
h=T(1.4);add(s,np.sin(2*np.pi*4300*h)*(np.sin(2*np.pi*14*h)>0)*(np.sin(2*np.pi*1.7*h)>-.2)*np.minimum(1,np.minimum(h/.3,(1.4-h)/.3)),3.8,.02)
add(s,whoosh(.9,150,1800),4.2,.4);add(s,whoosh(.35),5.75,.25)
d=0.6;h=T(d);add(s,(.5*np.sin(2*np.pi*120*h)+.3*np.sin(2*np.pi*240*h)+.25*np.sin(2*np.pi*(620+40*np.sin(2*np.pi*5*h))*h)*.4)*np.minimum(1,np.minimum(h/.8,(d-h)/.1)),6.8,.06)
for i in range(9):add(s,step(.9),5.0+i*.154,.22)
add(s,pop(900,300,.1),6.42,.25);add(s,sweep(300,900,.3),7.12,.05);add(s,thud(),7.42,.35);add(s,clang(),7.42+.5,.08)
add(s,fxs('puerta'),8.54,.6);add(s,whoosh(.5),8.59+.05,.4)
t=8.59+.3;i=0
while t<TS:add(s,step(1.25),t,.2);(i%2==0) and t>9.1 and add(s,step(.7),t+.06,.16);t+=.115;i+=1
for q in(9.35,10.1,10.95):add(s,whoosh(.3,300,3500),q,.22)
h=T(.8);add(s,np.sin(2*np.pi*(170*h+38*np.sin(2*np.pi*13*h)*np.exp(-h*4)))*np.exp(-h*4.5),TS,.42)
add(s,whoosh(.5),TS+.28,.5);add(s,fxs('resorte'),TS-.05,.55);add(s,fxs('golpe'),TS+.74,.7)
add(s,fxs('sirena'),TS+.45,.16)
add(s,clang(),12.96,.3);add(s,whoosh(.4),14.0,.15)
for i in range(7):add(s,step(1),13.8+i*.235,.17)
add(s,pop(),TB,.4);add(s,ding(1300),TB+.02,.16);add(s,ding(1950),TB+.12,.13);add(s,sweep(400,1500,.4),TB,.07)


add=_add
def cam(t):add(s,whoosh(.28),t-.14,.2)
def boing(a=200,g=.3):
    h=T(.45);return g*np.sin(2*np.pi*np.cumsum(a+a*.8*np.sin(2*np.pi*9*h)*np.exp(-h*5))/SR)*np.exp(-h*8)
add(s,fxs('asombro'),S['b'],.18)
for k in 'bdefixyjz':cam(S[k]-.07)
for i in range(8):add(s,step(1.1),S['b']+i*.17,.2)
for q in(0,.22):add(s,gavel(),S['d']-.02+q,.6)
add(s,sweep(250,700,.6),S['d']+.8,.06)
add(s,click(),S['e']+.02,.6);add(s,ding(),S['e']+.05,.1);add(s,thud(),S['e']+.35,.3)
add(s,sweep(500,330,.3),S['f']+.5,.08);add(s,click(),E['f']+.3,.6);add(s,sweep(600,90,.5),E['f']+.31,.16)
ti=wq('i','agüita',1.2)-.15;to=wq('i','apago',2.8);h=T(to-ti);add(s,.5*np.sin(2*np.pi*120*h)+.25*np.sin(2*np.pi*240*h),ti,.06);add(s,whoosh(.4),ti-.2,.25);add(s,click(),to-.02,.4);add(s,ding(1976),to,.18);add(s,pop(),to+.4,.25)
for q in np.arange(S['y']+.0,S['j']-.4,.42):add(s,pop(1300,700,.06),float(q),.05)
h=T(1.1);add(s,np.sin(2*np.pi*np.cumsum(420+60*np.sin(2*np.pi*6*h)-120*h)/SR)*np.sin(np.pi*h/1.1)*.6,E['y']+.5,.1)   # el juez llora
add(s,gavel(),S['j']-.05,.85);add(s,pop(),S['j']+.1,.3)
for i,n in enumerate((60,64,67,72,76)):add(s,pluck(hz(n+12),.5),E['j']+i*.07,.13)
add(s,fxs('asombro'),E['j']+.1,.2);add(s,click(),S['z'],.6);add(s,ding(),S['z']+.03,.12)
tp=wq('z','pescado',2.6);add(s,boing(170),tp-.02,.5);add(s,sweep(700,240,.7),tp+.1,.08)
for q in(E['z']+.25,E['z']+.7):add(s,pop(900,300,.09),q,.22)
ig=S['m']-.1;z=T(.6);add(s,noise(.6,500,3000)*(z/.6)**2,ig-.62,.15);add(s,fxs('fuego'),ig-.05,.6);tq=wq('c1','quemar',1.6)-.1;d_=tq-ig;add(s,noise(d_,60,500),ig,.07)
for q in(0,.2):add(s,gavel(),S['c1']-.15+q,.6)
# castigos
for q in(tq,S['c2']-.12,S['c3']-.12):add(s,whoosh(.35),q-.1,.3);add(s,thud(),q+.05,.35)
for q in rng.uniform(tq,S['c2']-.2,26):add(s,noise(.012,1500,9000),q,rng.uniform(.05,.13))
tc=wq('c1','centro',3.4)-.15
for i,f0 in enumerate((2093,2637,3136,4186)):add(s,ding(f0),tc+i*.06,.07)
add(s,pop(500,1300,.1),tc+.25,.3)
b_=T(.17)
for i in range(5):add(s,np.sign(np.sin(2*np.pi*2050*b_))*np.minimum(1,np.minimum(b_/.005,(.17-b_)/.01)),Q2+i*.3,.13)
for i in range(4):add(s,step(.7),S['c2']+i*.25,.12)
add(s,boing(300),Q2+.05,.3)
for q in np.arange(S['c3'],S['n']-.3,.5):add(s,click(),float(q),.3)
for q in(0,.75):add(s,sum(np.sin(2*np.pi*f*T(1.4))*np.exp(-T(1.4)*3)/(i+1) for i,f in enumerate((196,392,588,784))),Q3+q,.16)
add(s,fxs('fuego'),S['n']-.15,.3);add(s,fxs('asombro'),S['n']-.1,.2)
for i in range(16):add(s,step(1.2),S['n']+i*.2,.13)
# música: los silencios caen justo antes de los chistes
def tema(f,a,t0,t1,g,fi=.05,fo=.05,L_=99):
    L_=min(L_-a,t1-t0);_add(m,fund(pista(f,a,a+L_),fi,fo),t0,g)
tema('2-latino.mp3',0,S['b']-.1,S['f']+.45,.6,L_=FL)
tema('4-adentro.mp3',0,S['i']-.1,S['j']-.75,.5,.2,.4,26)
tema('2-latino.mp3',4,E['j']+.05,tp-.03,.62,.03,.02,FL)
tema('3-persecucion.mp3',0,tq,S['n']-.15,.6,.03,.04,15)
D9=DUR-(S['n']-.1);_add(m,fund(pista('2-latino.mp3',FL-D9,FL),.05,.1),S['n']-.1,.65)
print(A_,F2,F4,'TP',tp)
