def fxs(k):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'efectos/{k}.mp3','-ac','1','-ar','44100','-f','s16le','-'],capture_output=True).stdout,np.int16)/32768;return x/np.abs(x).max()
def pista(f,a,b):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','musica/'+f,'-ac','1','-ar','44100','-f','s16le','-'],capture_output=True).stdout,np.int16)/32768;x=x*.17/np.sqrt(np.mean(x[x!=0]**2));return x[int(a*SR):int(b*SR)].copy()
def fund(x,a,b):
    n=int(a*SR);k=int(b*SR);x[:n]*=np.linspace(0,1,n);x[-k:]*=np.linspace(1,0,k);return x
def thud():
    t=T(.4);return np.sin(2*np.pi*(70+90*np.exp(-t*30))*t)*np.exp(-t*11)+.5*noise(.4,200,2500)*np.exp(-t*45)
def step():
    t=T(.09);return noise(.09,300,2200)*np.exp(-t*60)+.5*np.sin(2*np.pi*150*t)*np.exp(-t*50)
wd=lambda k,x,d:next((w[1] for w in words if w[3]==k and x in w[0].lower()),S[k]+d)
cu=wd('a','cuando',1.6);ba=wd('c','bater',2.8);un=E['e']+.95;fin=E['f'];man=wd('g','mañana',1.0)-.1
# lluvia toda la noche
h=T(man);r=noise(man,900,7000)*.05*(1+.25*np.sin(2*np.pi*.4*h));add(s,r,0,.75)
for i in range(6):add(s,step(),.15+i*.22,.25)
add(s,ding(1300),.25,.1)
for q in(cu-.05,E['c']+.12,un+.05):add(s,fxs('trueno'),q,.4 if q!=un+.05 else .5)
for i in range(3):add(s,pop(900,420,.12),cu+.2+i*.28,.16)
for q in np.arange(S['b']-.2,E['b'],.42):add(s,noise(.2,300,1800)*np.sin(np.pi*T(.2)/.2),float(q),.18)
add(s,whoosh(.4),S['c']-.2,.3)
add(s,whoosh(.35),ba-.25,.3);add(s,fxs('saxo')[:int((E['c']+.25-ba+.1)*SR)]*np.linspace(1,.6,int((E['c']+.25-ba+.1)*SR)),ba-.1,.4)
add(s,thud(),S['d']+.05,.55)
add(s,whoosh(1.0,150,1800),un-.75,.35);add(s,click(),un,.9);add(s,pop(1200,200,.2),un+.02,.5)
for i,f in enumerate((1318,1046,784)):add(s,ding(f),fin+.02+i*.13,.13)                 # sonido de apagado
add(s,thud(),fin+.62,.8);add(s,noise(.3,300,4000)*np.exp(-T(.3)*14),fin+.62,.3)
add(s,ding(1976),man+.05,.12);add(s,ding(2637),man+.15,.12)
for i in range(7):add(s,sweep(2400+300*(i%3),3300+200*(i%2),.09),man+.3+i*.19+(i%3)*.05,.035)     # pajaritos
for i,q in enumerate((S['h']+.1,S['h']+.9,S['h']+1.7)):add(s,pop(500,1300,.1),q,.16)
add(s,boing_ if False else pop(300,900,.15),E['h']+.2,.3)
# telenovela: golpe inicial en "cuando", clímax al desconectarse, corte seco al apagarse
add(m,fund(pista('2-latino.mp3',0,cu-.05),.02,.02),0,.45)
q=un+.1-(cu-.05);_c=14.0;lead=min(q,_c-1.0)
add(m,fund(pista('5-telenovela.mp3',.45,.45+max(.6,ba-.1-(cu-.05))),.02,.1),cu-.05,.75)
t1=E['c']+.12;add(m,fund(pista('5-telenovela.mp3',max(.45,_c-(un-t1)),_c+(fin-un)),.05,.02),t1,.72)
FL=13.96;t2=man-.05;add(m,fund(pista('2-latino.mp3',max(0,FL-(DUR-t2)),FL),.05,.1),t2,.6)
print('cuando',cu,'bateria',ba,'desconecta',un,'mañana',man)
