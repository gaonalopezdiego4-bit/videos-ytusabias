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
def ovacion(a,d,k):  # público: murmullo con silbidos
    add(s,crowd(d),a,k)
    for i in range(int(d*3)):
        add(s,sweep(900+250*(i%4),1500+300*(i%3),.16),a+.1+i*d/max(1,int(d*3)),.03)
# mismos tiempos que epfinal.js
hu=wd('a','falta',2.3)-.08;tun=wd('b','leo',1.8)-.05;ent=wd('c','aura',1.3)-.12;luz=wd('c','luz',2.6)-.02;vu=S['d']-.02;dm=wd('d','diez',.9);bai=wd('d','ganamos',2.1)-.08;tra=E['d']-.12;arr=S['e']+.05;cor=E['e']+.05;ojo=wd('f','abri',.8);sube=E['f']+.02;w1=sube+.85;w2=w1+.42;osc=E['h']+.08;ven=wd('i','yo',.9)-.1;na=S['j']-.02;hu2=wd('j','comenta',1.2)-.05;com=wd('j','hay',2.8)-.06;d3=wd('h','tres',1.4);hi=S['h']-.05
ovacion(0,hu,.16);add(s,thud(),.02,.8);add(s,ding(1318),.05,.15);add(s,whoosh(.4),1.0,.3)
paso(hu,S['b'],.09,.25);add(s,pop(400,1200,.14),hu,.35);add(s,whoosh(.4),S['b'],.3);ovacion(S['b']+.3,tun-S['b']-.3,.14)
add(s,fxs('golpe')[:int(1.2*SR)],tun,.4);paso(tun,ent,.22,.4);add(s,whoosh(.6),ent-.25,.5);add(s,thud(),ent+.38*(luz-ent),1.0);add(s,sweep(300,1700,.5),ent+.1,.1)
add(s,click(),luz,1.0);add(s,sweep(700,60,.45),luz,.3)
add(s,click(),vu,.8);ovacion(vu,tra-vu+.2,.26);add(s,ding(1046),dm,.2);add(s,ding(1568),dm+.1,.2);add(s,ding(2093),dm+.2,.2)
for q in np.arange(vu+.25,tra,.5):add(s,thud(),float(q),.28)
paso(tra,arr,.08,.35);add(s,noise(.5,500,3500)*np.exp(-T(.5)*5),arr,.35);add(s,sweep(900,400,.4),arr,.07)
add(s,fxs('asombro')[:int(1.0*SR)],cor,.22);add(s,ding(1976),ojo,.3);add(s,thud(),ojo,.6)
paso(sube,w1,.2,.18);add(s,sweep(350,1100,.38),w1,.14);add(s,thud(),w2,.6);add(s,pop(700,250,.15),w2+.02,.4)
for i in range(3):add(s,ding(988+i*160),hi+i*(osc-hi)/3,.16)
add(s,noise(.35,1200,5000)*np.sign(np.sin(2*np.pi*16*T(.35)))*.6,d3+.2,.12)
# tejados: viento, pasos y trueno
d=ven-osc;tt=T(d);add(s,noise(d,250,1300)*np.sin(np.pi*tt/d),osc,.28);paso(osc,ven,.13,.35);add(s,fxs('trueno'),ven,.42)
add(s,whoosh(.4),na-.05,.5);add(s,thud(),na+.42,1.0);add(s,fxs('golpe')[:int(1.0*SR)],na+.42,.3)
paso(hu2,com,.055,.34);add(s,whoosh(.6),hu2-.1,.4);add(s,fxs('trueno'),com,.4);add(s,thud(),com,.7);add(s,pop(500,1300,.1),com+.1,.3)
# música: persecución de apertura, corte en el apagón, latina de fiesta, silencio, misterio, persecución
add(m,fund(pista('3-persecucion.mp3',2,2+luz),.01,.02),0,.62)
add(m,fund(pista('2-latino.mp3',4,4+cor-vu,1.15),.01,.02),vu,.8)
add(m,fund(pista('1-misterio.mp3',.5,.5+osc-sube),.1,.05),sube,.75)
add(m,fund(pista('3-persecucion.mp3',2,2+DUR-na,1.12),.02,.25),na,.8)
add(m,fund(pista('1-misterio.mp3',6,6+na-osc,1.2),.02,.02),osc,.9)
