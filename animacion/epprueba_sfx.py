# reloj de la animación <-> reloj de la voz
wd=lambda k,x:next(w[1] for w in words if w[3]==k and x in w[0].lower())
AN=[(0,0),(wd('a','termin'),2.36),(E['a']+.2,3.66),(wd('d','vio'),5.80),(S['b'],7.42),(E['b']+.05,8.58),(E['c']+.05,11.72),(E['c']+.85,12.5),(E['e']+.25,12.96),(wd('g','inocente'),15.62),(DUR,16.8)]
_x=np.array([a for a,_ in AN]);_y=np.array([b for _,b in AN]);_d=np.diff(_y)/np.diff(_x);_m=np.zeros(len(_x));_m[1:-1]=2*_d[1:]*_d[:-1]/(_d[1:]+_d[:-1]);_m[0]=_d[0];_m[-1]=_d[-1]
def warp(t):
    i=int(np.clip(np.searchsorted(_x,t,'right')-1,0,len(_x)-2));h=_x[i+1]-_x[i];u=(t-_x[i])/h
    return (2*u**3-3*u*u+1)*_y[i]+(u**3-2*u*u+u)*h*_m[i]+(3*u*u-2*u**3)*_y[i+1]+(u**3-u*u)*h*_m[i+1]
_g=np.linspace(0,DUR,4000);_w=np.array([warp(q) for q in _g])
json.dump([round(float(warp(i/30)),4) for i in range(NF)],open('epprueba.warp.json','w'))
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
c0=E['b']+.05;c1=E['c']+.05;c2=S['g']-.1
_add(m,fund(pista('2-latino.mp3',0,c0),.01,.08),0,.62)
_add(m,fund(pista('3-persecucion.mp3',0,c1-c0),.005,.02),c0,.75)
_l=pista('2-latino.mp3',0,16);FL=min(len(_l),np.where(np.abs(_l)>.03)[0][-1]+int(.25*SR))/SR;q=DUR-c2;print('fin real del tema',FL);_add(m,fund(pista('2-latino.mp3',max(0,FL-q),FL),.25,.1),c2,.62)
for q in(.02,.18):add(s,ding(1650),q,.16)
add(s,whoosh(.4),.9,.3);add(s,sweep(400,1100,.35),.95,.07);add(s,pop(),1.74,.3);add(s,ding(1300),1.76,.08)
add(s,whoosh(.25),2.34,.35);add(s,clang(),2.55,.42);add(s,thud(),2.55,.45);add(s,whoosh(.5),3.3,.3)
h=T(1.4);add(s,np.sin(2*np.pi*4300*h)*(np.sin(2*np.pi*14*h)>0)*(np.sin(2*np.pi*1.7*h)>-.2)*np.minimum(1,np.minimum(h/.3,(1.4-h)/.3)),3.8,.02)
add(s,whoosh(.9,150,1800),4.2,.4);add(s,whoosh(.35),5.75,.25)
d=7.42-4.6;h=T(d);add(s,(.5*np.sin(2*np.pi*120*h)+.3*np.sin(2*np.pi*240*h)+.25*np.sin(2*np.pi*(620+40*np.sin(2*np.pi*5*h))*h)*.4)*np.minimum(1,np.minimum(h/.8,(d-h)/.1)),4.6,.07)
for i in range(9):add(s,step(.9),5.0+i*.154,.22)
add(s,pop(900,300,.1),6.42,.25);add(s,sweep(300,900,.3),7.12,.05);add(s,thud(),7.42,.35);add(s,clang(),7.42+.5,.08)
add(s,thud(),8.59-.02,.75);add(s,noise(.3,300,4000)*np.exp(-T(.3)*14),8.59-.02,.4);add(s,whoosh(.5),8.59+.05,.4)
t=8.59+.3;i=0
while t<TS:add(s,step(1.25),t,.2);(i%2==0) and t>9.1 and add(s,step(.7),t+.06,.16);t+=.115;i+=1
for q in(9.35,10.1,10.95):add(s,whoosh(.3,300,3500),q,.22)
h=T(.8);add(s,np.sin(2*np.pi*(170*h+38*np.sin(2*np.pi*13*h)*np.exp(-h*4)))*np.exp(-h*4.5),TS,.42)
add(s,whoosh(.5),TS+.28,.5);add(s,thud(),TS+.78,.6);add(s,clang(),TS+.8,.14)
h=T(1.1);add(s,np.sign(np.sin(2*np.pi*np.cumsum(np.where(np.sin(2*np.pi*2.6*h)>0,880,660))/SR))*np.minimum(1,np.minimum(h/.25,(1.1-h)/.25)),TS+.3,.035)
add(s,clang(),12.96,.3);add(s,whoosh(.4),14.0,.15)
for i in range(7):add(s,step(1),13.8+i*.235,.17)
add(s,pop(),TB,.4);add(s,ding(1300),TB+.02,.16);add(s,ding(1950),TB+.12,.13);add(s,sweep(400,1500,.4),TB,.07)
