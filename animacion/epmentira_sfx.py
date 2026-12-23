def fxs(k):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'efectos/{k}.mp3','-ac','1','-ar','44100','-f','s16le','-'],capture_output=True).stdout,np.int16)/32768;return x/np.abs(x).max()
def pista(f,a,b,q=1):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','musica/'+f,'-af',f'atempo={q}','-ac','1','-ar','44100','-f','s16le','-'],capture_output=True).stdout,np.int16)/32768;x=x*.17/np.sqrt(np.mean(x[x!=0]**2));return x[int(a*SR):int(b*SR)].copy()
def fund(x,a,b):
    n=int(a*SR);k=int(b*SR);x[:n]*=np.linspace(0,1,n);x[-k:]*=np.linspace(1,0,k);return x
def thud():
    t=T(.4);return np.sin(2*np.pi*(70+90*np.exp(-t*30))*t)*np.exp(-t*11)+.5*noise(.4,200,2500)*np.exp(-t*45)
def step():
    t=T(.09);return noise(.09,300,2200)*np.exp(-t*60)+.5*np.sin(2*np.pi*150*t)*np.exp(-t*50)
wd=lambda k,x,d:next((w[1] for w in words if w[3]==k and x in w[0].lower()),S[k]+d)
def paso(a,b,d,gn):
    for q in np.arange(a,b,d):add(s,step(),float(q),gn)
def bip(d,f=1980):  # pito de microondas
    t=T(d);return (np.sin(2*np.pi*f*t)+.33*np.sin(2*np.pi*f*3*t)*.6)*np.minimum(1,np.minimum(t/.004,(d-t)/.01))
def motor(d,a,b):  # centrifugado: zumbido que sube, con golpeteo
    t=T(d);f=a+(b-a)*(t/d);ph=2*np.pi*np.cumsum(f)/SR;return (.6*np.sin(ph)+.3*np.sin(2*ph)+.25*noise(d,200,1600))*(.65+.35*np.sin(2*np.pi*11*t))*np.minimum(1,np.minimum(t/.08,(d-t)/.08))
y=wd('a','él',3.3)-.45;p1=wd('a','pita',3.8)-.05;p2=E['c']+.06;p3=E['e']+.05;ce=wd('i','cené',2)-.14;ol=S['j']-.06;pi=E['l']+.72;na=S['m']-.06;tu=wd('m','tú',2.5)-.08;bl=pi+.42;n2=na+.36*(tu-na);n3=na+.68*(tu-na);fin=E['m']+.14
# foto, mancha y llegada en puntillas
add(s,ding(1318),.02,.14);add(s,ding(1760),.14,.12);add(s,whoosh(.35),.4,.4);add(s,fxs('asombro')[:int(.8*SR)],.55,.12);add(s,pop(400,1200,.12),.5,.3)
paso(y,p1,.35,.3)
for q,d,k in((p1,.34,.5),(p2,.34,.5),(p3,.2,.5),(p3+.27,.26,.5),(fin,.34,.5)):add(s,bip(d),q,k*.5)
add(s,pop(300,1100,.14),p1,.25);add(s,thud(),p1+.33,.4);add(s,thud(),p2+.34,.4)
add(s,whoosh(.35),S['b']-.12,.5);add(s,thud(),S['b']+.15,.5);add(s,whoosh(.3),S['d']-.12,.35)
add(s,motor(S['e']-S['d'],45,60),S['d'],.10);add(s,motor(S['f']-S['e'],50,70),S['e'],.10)
# centrifugado y persecución
add(s,motor(S['g']-S['f']+.1,70,170),S['f']-.06,.34);paso(S['f'],S['g'],.085,.3);add(s,motor(E['g']-S['g']+.1,170,60),S['g']+.02,.14);add(s,thud(),S['g']-.02,.8)
# silencio: gotera y reloj
for q in(E['g']+.3,E['g']+.65):add(s,pop(900,1500,.05),q,.3)
add(s,pop(500,300,.12),wd('i','salsa',1),.2)
# la cena, la ventana y el corazón roto
add(s,whoosh(.35),ce-.1,.4)
for q in np.arange(ce+.1,ol-.1,.29):add(s,pop(500,280,.07),float(q),.22);
for q in np.arange(ce+.2,ol-.1,.45):add(s,ding(2300),float(q),.05)
add(s,fxs('puerta')[:int(.7*SR)],ol-.05,.25);add(s,fxs('golpe')[:int(1.0*SR)],wd('j','repit',.5),.28)
add(s,sweep(700,300,.5),S['k']-.1,.06)
# cuenta regresiva, pito eterno y apagón en todo el barrio
for i in range(3):add(s,thud(),E['l']+.03+i*.235,.45)
add(s,bip(na-pi),pi,.30);add(s,motor(bl-pi,80,260),pi,.2);add(s,click(),bl,1.0);add(s,sweep(900,50,.6),bl,.4);add(s,thud(),bl+.02,1.0);add(s,noise(.4,400,4000)*np.exp(-T(.4)*9),bl+.35,.35)
# tres noches
add(s,thud(),na+.02,.8);add(s,whoosh(.3),na+.26,.4)
for q in(na,n2,n3):add(s,ding(784),q,.16)
d=T(n3-n2);add(s,noise(n3-n2,900,7000)*np.minimum(1,np.minimum(d/.08,(n3-n2-d)/.08)),n2,.09)
for q in np.arange(n3+.1,DUR,.62):add(s,noise(.42,120,500)*np.sin(np.pi*T(.42)/.42)**2,float(q),.18)
add(s,pop(500,1300,.1),tu,.25)
# música: misterio, telenovela, persecución, silencio, latina, tragedia, corte y misterio
add(m,fund(pista('1-misterio.mp3',.5,.5+p1),.02,.02),0,.75)
add(m,fund(pista('5-telenovela.mp3',.45,.45+S['f']-S['b']),.03,.04),S['b']-.05,.6)
add(m,fund(pista('3-persecucion.mp3',2,2+E['g']-S['f'],1.1),.01,.02),S['f']-.05,.75)
add(m,fund(pista('1-misterio.mp3',6,6+ce-S['h']),.1,.02),S['h'],.55)
add(m,fund(pista('2-latino.mp3',4,4+S['k']-ce-.2),.01,.02),ce,.85)
add(m,fund(pista('5-telenovela.mp3',14-(E['l']-S['k']),14),.05,.02),S['k'],.75)
add(m,fund(pista('2-latino.mp3',13.96-(DUR-na),13.96),.05,.1),na,.6)
