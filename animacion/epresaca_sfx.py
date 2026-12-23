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
W=lambda k,x,d:wd(k,x,d)
def hip():
    t=T(.14);return np.sin(2*np.pi*(420+900*t/.14)*t)*np.sin(np.pi*t/.14)
def bip(d,f=1980):
    t=T(d);return (np.sin(2*np.pi*f*t)+.2*np.sin(2*np.pi*f*3*t))*np.minimum(1,np.minimum(t/.004,(d-t)/.01))
def motor(d,a,b):
    t=T(d);f=a+(b-a)*(t/d);ph=2*np.pi*np.cumsum(f)/SR;return (.6*np.sin(ph)+.3*np.sin(2*ph)+.25*noise(d,200,1600))*(.65+.35*np.sin(2*np.pi*11*t))*np.minimum(1,np.minimum(t/.08,(d-t)/.08))
te=W('a','terrib',1.8)-.15;hoy=W('a','hoy',2.7)-.12;yo=W('b','yo',2.6)-.45;tq=W('b','tranq',3.4)-.1;al=W('c','alguien',1.1)-.08;mi=W('c','esposo',2.7)-.2;cu=W('d','culpable',1.2)-.3;ba=W('d','barrer',2)-.08;pe=W('f','peluca',1.4)-.22;pr=W('g','pero',1.2)-.1;t2=W('i','muy',.8)-.05;es=W('j','estoy',1.8)-.35;pz=E['j']+.02;ig=pz+.45;dd=W('k','cuatro',1.6)-.1;co=W('k','tú',2.5)-.06
def barre(d=.32):
    t=T(d);return noise(d,1500,6500)*np.sin(np.pi*t/d)**2
# anoche
paso(0,te,.17,.3);add(s,hip(),.9,.16);add(s,ding(1568),.1,.1);add(s,pop(500,180,.2),te,.3);add(s,hip(),te+.75,.16)
# hoy: guayabo
add(s,whoosh(.35),hoy-.12,.6);add(s,gavel(),hoy+.08,.6);add(s,sweep(300,120,.8),hoy+.1,.12)
# el pescadito
add(s,whoosh(.3),S['b']+.5,.5);add(s,thud(),S['b']+.85,.7);add(s,bip(.12),S['b']+.95,.1);add(s,hip(),yo-.25,.2);paso(yo,tq,.14,.35)
add(s,fxs('fuego')[:int(1.1*SR)],tq,.35);add(s,whoosh(.4),tq+.95,.6);add(s,fxs('golpe')[:int(1*SR)],tq+1.35,.3);add(s,thud(),tq+1.4,.9)
# la denuncia
add(s,fxs('puerta')[:int(.8*SR)],S['c']-.1,.3);paso(S['c'],S['c']+.75,.1,.45);add(s,thud(),S['c']+.8,.6);add(s,motor(al-S['c'],70,120),S['c'],.14)
add(s,whoosh(.3),al-.08,.5);add(s,sweep(200,90,1),al,.1);add(s,pop(400,900,.14),al+.7,.3);add(s,whoosh(.3),mi-.08,.45);add(s,crowd(.9),mi,.14)
# la sentencia
add(s,whoosh(.3),cu-.05,.5);add(s,thud(),cu+.42,.8)
for q in(.55,.85,1.1):
    if cu+q<ba:add(s,gavel(),cu+q,.7)
add(s,whoosh(.35),ba-.1,.6);add(s,ding(1568),ba,.14)
for q in np.arange(ba+.1,S['e']-.2,.45):add(s,barre(),float(q),.3)
add(s,pop(300,1100,.14),ba+.45,.25)
paso(S['e'],S['e']+.7,.16,.3);add(s,ding(587),E['e'],.16)
# el juramento
add(s,whoosh(.35),S['f'],.5);add(s,thud(),S['f']+.42,.8);add(s,gavel(),pe,1.0);add(s,ding(1046),pe+.1,.16);add(s,ding(1318),pe+.2,.14)
# el testigo
add(s,thud(),S['g']+.42,.6);add(s,pop(300,1100,.14),pr,.25);add(s,crowd(1.2),pr,.12)
add(s,whoosh(.3),S['h']-.1,.5);add(s,thud(),S['h']+.36,.7)
# el recuerdo
add(s,sweep(300,1500,.35),S['i']-.2,.14);add(s,hip(),S['i']+.1,.14);paso(S['i'],E['i'],.16,.28);add(s,fxs('fuego')[:int(1.2*SR)],t2+.15,.32)
# silencio: solo pasos nerviosos y corazón
add(s,fxs('asombro')[:int(.9*SR)],S['j']-.05,.18);add(s,thud(),S['j']+.35,.4)
for i,q in enumerate(np.arange(S['j']+.7,pz,.42)):add(s,thud(),float(q),.35+.05*i)
# cae el pescado y se prende
add(s,sweep(900,250,.35),pz,.2);add(s,thud(),pz+.37,1.0);add(s,pop(500,180,.2),pz+.4,.45);add(s,fxs('asombro')[:int(.8*SR)],pz+.3,.2)
add(s,fxs('fuego')[:int(1.0*SR)],ig,.55);add(s,whoosh(.4),ig-.05,.8);add(s,crowd(1.0),ig,.22)
# a barrer
add(s,ding(1568),S['k'],.14)
for q in np.arange(S['k']+.05,DUR-.3,.45):add(s,barre(),float(q),.34)
add(s,pop(300,1100,.14),S['k']+.4,.25);add(s,ding(1046),dd,.14);add(s,pop(300,1100,.14),co,.25);add(s,ding(1318),E['k'],.2)
# música: misterio, latino en la borrachera, corte en seco para el remate
add(m,fund(pista('1-misterio.mp3',.5,.5+hoy),.02,.02),0,.7)
add(m,fund(pista('1-misterio.mp3',8,8+S['b']-hoy),.02,.02),hoy,.5)
add(m,fund(pista('2-latino.mp3',.5,.5+S['c']-S['b']-.4),.02,.01),S['b'],.7)
add(m,fund(pista('3-persecucion.mp3',2,2+ba-S['c'],1.05),.02,.02),S['c'],.65)
add(m,fund(pista('2-latino.mp3',4,4+S['e']-ba),.02,.02),ba,.6)
add(m,fund(pista('5-telenovela.mp3',3,3+S['g']-S['e']),.02,.02),S['e'],.65)
add(m,fund(pista('1-misterio.mp3',6,6+S['i']-S['g']),.03,.02),S['g'],.65)
add(m,fund(pista('2-latino.mp3',.5,.5+S['j']-S['i']),.02,.005),S['i'],.7)
add(m,fund(pista('3-persecucion.mp3',9,9+S['k']-ig,1.05),.01,.02),ig,.8)
add(m,fund(pista('2-latino.mp3',13.96-(DUR-S['k']),13.96),.02,.1),S['k'],.75)
