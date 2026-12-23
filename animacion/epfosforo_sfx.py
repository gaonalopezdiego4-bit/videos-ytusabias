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
hoy=W('a','hoy',2.2)-.08;of=W('b','calentar',1.7)-.06;cs=W('c','casi',3.3)-.08;ol=W('d','olvid',2.3)-.35;cb=W('d','por',3)-.06;pe=W('e','pero',1.6)-.05;un=W('e','uno',2.3)-.05;ci=W('e','ciento',2.8)+.12;cu=W('f','culp',1.3)-.12;pg=W('g','quién',1.2)-.12;mi=W('h','mío',.5)-.05;li=W('h','limón',1.2)-.3;pa=W('h','patac',1.9)-.12;tq=W('j','tranq',1.2)+.1;q1=W('k','culp',1.3)-.05;q2=W('k','inoc',2.4)-.05
def hip():
    t=T(.14);return np.sin(2*np.pi*(420+900*t/.14)*t)*np.sin(np.pi*t/.14)
def bip(d,f=1980):
    t=T(d);return (np.sin(2*np.pi*f*t)+.2*np.sin(2*np.pi*f*3*t))*np.minimum(1,np.minimum(t/.004,(d-t)/.01))
def motor(d,a,b):
    t=T(d);f=a+(b-a)*(t/d);ph=2*np.pi*np.cumsum(f)/SR;return (.6*np.sin(ph)+.3*np.sin(2*ph)+.25*noise(d,200,1600))*(.65+.35*np.sin(2*np.pi*11*t))*np.minimum(1,np.minimum(t/.08,(d-t)/.08))
# tienda: brinco, botella, hipo; una nota por cada verdad (la vela crece)
add(s,whoosh(.35),0,.5);add(s,thud(),.42,.8);add(s,ding(1568),.5,.10);add(s,ding(2093),1.4,.08)
for q in(1.32,hoy-.1,S['f']+.05):add(s,hip(),float(q),.16)
for i,q in enumerate((hoy,cs,cb,ci,cu,mi)):add(s,ding(660*2**(i*2/12)),q,.10)
paso(hoy,E['a'],.17,.25)
# tribunal y peste
add(s,whoosh(.4),S['b']-.15,.6);add(s,gavel(),S['b']+.1,.7);add(s,crowd(1.4),S['b'],.10)
add(s,sweep(200,90,1.2),of,.12);add(s,pop(500,180,.2),of+.1,.3);paso(of,S['c']-.1,.11,.3);add(s,thud(),of+.85,.6)
# Lavadora
add(s,fxs('puerta')[:int(.8*SR)],S['c']-.1,.3);paso(S['c'],S['c']+.9,.11,.45);add(s,thud(),S['c']+.9,.7);add(s,motor(cs-S['c']-.9,60,90),S['c']+.9,.12)
add(s,motor(S['d']-.62-cs,90,230),cs-.05,.34)
for i in range(3):add(s,whoosh(.28),cs+i*.24,.45)
add(s,thud(),S['d']-.32,.7);add(s,whoosh(.3),S['d']-.65,.5)
# Bombillo
paso(S['d'],S['d']+1.05,.11,.4);add(s,ding(1760),S['d']+1.05,.2);add(s,ding(2217),S['d']+1.15,.16);add(s,click(),ol+.28,.9);add(s,sweep(900,120,.45),ol+.28,.22)
for i in range(3):add(s,pop(500+130*i,900+130*i,.1),ol+.5+i*.12,.22)
add(s,whoosh(.3),cb-.05,.5);add(s,thud(),cb+.4,.5)
# Celular
paso(S['e'],S['e']+.9,.11,.4)
for i in range(3):add(s,bip(.07,1200-200*i),pe+.05+i*.13,.14)
add(s,sweep(1200,140,.5),pe+.35,.2);add(s,fxs('golpe')[:int(1*SR)],pe+.83,.32);paso(pe+.45,pe+1.05,.1,.35);add(s,pop(300,1100,.14),un,.25)
add(s,whoosh(.3),ci-.08,.45)
# ¡culpable!
add(s,whoosh(.35),cu-.15,.6);add(s,gavel(),cu+.12,1.2);add(s,gavel(),cu+.5,1.1);add(s,fxs('fuego')[:int(1.1*SR)],cu+.1,.3);add(s,crowd(1.2),cu+.15,.22)
# Doña Olla y la verdad
add(s,whoosh(.3),S['g']-.1,.4);paso(S['g'],S['g']+.7,.18,.25);add(s,ding(784),E['g'],.14)
paso(mi,li,.13,.3);add(s,bip(.3),li+.05,.12);add(s,pop(500,180,.2),li+.1,.3);paso(pa,S['i'],.12,.35)
# lo oyeron
add(s,fxs('asombro')[:int(1*SR)],S['i']-.05,.22);add(s,thud(),S['i']+.4,1.0);add(s,fxs('golpe')[:int(1*SR)],S['i']+.4,.22);add(s,crowd(2.0),S['i'],.14)
for i in range(7):add(s,step(),S['j']+.1+i*.16,.22)
add(s,fxs('fuego')[:int(1.4*SR)],tq,.5);add(s,whoosh(.4),tq-.05,.8);add(s,thud(),tq,.8)
# juicio al revés
add(s,gavel(),S['k']+.12,1.1);add(s,gavel(),q1+.05,1.1);add(s,gavel(),q2+.05,1.2);add(s,crowd(DUR-S['k']-.05),S['k'],.2);add(s,ding(1318),E['k'],.2)
# música
add(m,fund(pista('2-latino.mp3',.5,.5+S['b']),.02,.03),0,.7)
add(m,fund(pista('1-misterio.mp3',.5,.5+S['c']-S['b']),.02,.02),S['b']-.05,.65)
add(m,fund(pista('3-persecucion.mp3',2,2+ol+.28-S['c'],1.05),.02,.01),S['c']-.05,.7)
add(m,fund(pista('2-latino.mp3',4,4+pe-cb),.02,.02),cb,.6)
add(m,fund(pista('5-telenovela.mp3',3,3+cu-pe),.02,.02),pe,.7)
add(m,fund(pista('1-misterio.mp3',6,6+mi-S['g']),.05,.02),S['g'],.6)
add(m,fund(pista('3-persecucion.mp3',9,9+S['i']-mi,1.05),.02,.01),mi,.75)
add(m,fund(pista('5-telenovela.mp3',14-(tq-S['j']),14),.05,.02),S['j'],.45)
add(m,fund(pista('2-latino.mp3',13.96-(DUR-S['k']),13.96),.02,.1),S['k'],.75)
