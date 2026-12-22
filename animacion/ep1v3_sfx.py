# Mezcla del episodio 1 completo
def fxs(k):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'efectos/{k}.mp3','-ac','1','-ar','44100','-f','s16le','-'],capture_output=True).stdout,np.int16)/32768;return x/np.abs(x).max()
# reloj de la animación <-> reloj de la voz
wd=lambda k,x:next(w[1] for w in words if w[3]==k and x in w[0].lower())
OD=round((S['b']-.1)*30)/30
AN=[(0,0),(wd('oa','termin'),2.36),(E['oa']+.2,3.66),(wd('od','vio'),5.80),(S['ob'],7.42),(E['ob']+.05,8.58),(E['oc']+.05,11.72),(E['oc']+.85,12.5),(E['oe']+.25,12.96),(wd('og','inocente'),15.62),(OD,16.8)]
_x=np.array([a for a,_ in AN]);_y=np.array([b for _,b in AN]);_d=np.diff(_y)/np.diff(_x);_m=np.zeros(len(_x));_m[1:-1]=2*_d[1:]*_d[:-1]/(_d[1:]+_d[:-1]);_m[0]=_d[0];_m[-1]=_d[-1]
def warp(t):
    i=int(np.clip(np.searchsorted(_x,t,'right')-1,0,len(_x)-2));h=_x[i+1]-_x[i];u=(t-_x[i])/h
    return (2*u**3-3*u*u+1)*_y[i]+(u**3-2*u*u+u)*h*_m[i]+(3*u*u-2*u**3)*_y[i+1]+(u**3-u*u)*h*_m[i+1]
_g=np.linspace(0,OD,4000);_w=np.array([warp(q) for q in _g])
json.dump([round(float(warp(i/30)),4) for i in range(int(round(OD*30)))],open('ep1v3.warp.json','w'))
TS=11.72;TB=15.62;_add=add
def add(m,x,t,g=1):_add(m,x,float(np.interp(t,_w,_g)),g)   # los efectos se escriben en el reloj de la animación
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
c0=E['ob']+.05;c1=E['oc']+.05;c2=S['og']-.1
_add(m,fund(pista('2-latino.mp3',0,c0),.01,.08),0,.62)
_add(m,fund(pista('3-persecucion.mp3',0,c1-c0),.005,.02),c0,.75)
_l=pista('2-latino.mp3',0,16);FL=min(len(_l),np.where(np.abs(_l)>.03)[0][-1]+int(.25*SR))/SR;q=OD-c2;print('fin real del tema',FL);_add(m,fund(pista('2-latino.mp3',max(0,FL-q),FL),.25,.1),c2,.62)
for q in(.02,.18):add(s,ding(1650),q,.16)
add(s,whoosh(.4),.9,.3);add(s,sweep(400,1100,.35),.95,.07);add(s,pop(),1.74,.3);add(s,ding(1300),1.76,.08)
add(s,whoosh(.25),2.34,.35);add(s,fxs('reja'),2.52,.75);add(s,thud(),2.55,.35);add(s,whoosh(.5),3.3,.3)
h=T(1.4);add(s,np.sin(2*np.pi*4300*h)*(np.sin(2*np.pi*14*h)>0)*(np.sin(2*np.pi*1.7*h)>-.2)*np.minimum(1,np.minimum(h/.3,(1.4-h)/.3)),3.8,.02)
add(s,whoosh(.9,150,1800),4.2,.4);add(s,whoosh(.35),5.75,.25)
d=7.42-4.6;h=T(d);add(s,(.5*np.sin(2*np.pi*120*h)+.3*np.sin(2*np.pi*240*h)+.25*np.sin(2*np.pi*(620+40*np.sin(2*np.pi*5*h))*h)*.4)*np.minimum(1,np.minimum(h/.8,(d-h)/.1)),4.6,.07)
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
# ---------- tribunal
def cam(t):add(s,whoosh(.28),t-.14,.2)
add(s,fxs('asombro'),S['b']+.6,.16)
for k in 'bdefgijln':cam(S[k]-.07)
for q in(0,.22):add(s,gavel(),S['d']-.02+q,.6)
add(s,click(),S['e']+.02,.6);add(s,ding(),S['e']+.05,.1);add(s,sweep(500,330,.3),S['f']+.5,.08)
add(s,click(),E['f']+.3,.6);add(s,sweep(600,90,.5),E['f']+.31,.16)
for i in range(8):add(s,pluck(hz(60),.15),S['g']+.3+i*.33,.12)
on=S['i']+(E['i']-S['i'])*.52;h_=T(on-S['i']);add(s,.5*np.sin(2*np.pi*120*h_)+.25*np.sin(2*np.pi*240*h_),S['i'],.05)
add(s,pop(700,200,.15),S['i']+.5,.3);add(s,ding(1976),on,.22);add(s,click(),on-.03,.3)
add(s,gavel(),S['j']-.05,.85);add(s,pop(),S['j']+.1,.3)
for i,n in enumerate((60,64,67,72,76)):add(s,pluck(hz(n+12),.5),E['j']+i*.07,.13)
ig=S['m']-.1;z=T(.6);add(s,noise(.6,500,3000)*(z/.6)**2,ig-.62,.15);add(s,fxs('fuego'),ig-.05,.6)
d_=DUR-ig-.02;add(s,noise(d_,60,500),ig,.07)
for q in rng.uniform(ig,DUR-.1,70):add(s,noise(.012,1500,9000),q,rng.uniform(.04,.12))
add(s,fxs('asombro'),S['n']-.2,.2)
# ---------- por dentro
z0,z1=S['p'],E['w']+.45;h=T(z1-S['q']);add(s,(.5*np.sin(2*np.pi*120*h)+.3*np.sin(2*np.pi*240*h))*np.minimum(1,np.minimum(h/.4,(z1-S['q']-h)/.2)),S['q'],.035)
add(s,whoosh(.6,200,2500),z0+.45,.35)
for k in 'pqrsuv':add(s,whoosh(.35),S[k]-.28,.2)
add(s,pop(),S['q']+.3,.25);add(s,sweep(200,1200,.8),S['q']+1.2,.07)
for i in range(5):add(s,ding(1200+i*130),S['r']+.9+i*.3,.03)
for k,u in((.55,1500),(.78,900)):add(s,ding(u),S['u']+(E['u']-S['u'])*k,.07)
t=S['v']
while t<E['v']:add(s,sweep(300,500,.16),t,.035);add(s,sweep(500,300,.16),t+.28,.035);t+=.56
for q in rng.uniform(S['w'],z1,28):add(s,pop(500,1400,.05),q,rng.uniform(.03,.09))
add(s,sweep(150,900,1.8),S['w']+.3,.06)
# ---------- música
add(m,fund(pista('2-latino.mp3',0,min(FL,E['f']-S['b']+.25)),.05,.06),S['b']-.1,.6)      # corte seco cuando se le olvida la prueba
a0,a1=S['p']-.05,E['w']+.5;AL=min(26.,a1-a0);add(m,fund(pista('4-adentro.mp3',0,AL),.1,.15),a0,.62)
g0=S['g']-.1;add(m,fund(pista('2-latino.mp3',4,min(FL,4+S['j']-.25-g0)),.1,.04),g0,.6)    # silencio antes del martillo
add(m,fund(pista('2-latino.mp3',0,ig-.75-(E['j']+.2)),.02,.03),E['j']+.2,.55)               # y otro antes del incendio
add(m,fund(pista('3-persecucion.mp3',max(0,15-(DUR-S['n']+.15)),15),.05,.05),S['n']-.15,.62)
print('apertura',OD,'interior',S['p'],S['g'])
