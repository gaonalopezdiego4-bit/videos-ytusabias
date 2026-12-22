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
le=lambda a,b,u:a+(b-a)*u
# mismos tiempos que epcargador2.js
mi=wd('a','mi',1.3)-.1;cu=wd('a','cuando',2)-.05;tr=le(cu,E['a'],.55);te=wd('b','te',1.4)-.05;su=wd('e','te',1)-.05;ve=wd('e','veinte',2)-.05;no=wd('f','no',1.6)-.05
un=E['g']+.12;off=E['h'];day=E['i']+.12;ch=wd('j','chao',1)-.05;tq=wd('m','termina',1.2)-.1;pe=E['m']+.02;on=wd('i','once',1.3);di0,di1=ve,S['g']-.3
def paso(a,b,d,gn):
    for q in np.arange(a,b,d):add(s,step(),float(q),gn)
# sofá: conteo que cae, susto y caída
add(s,pop(500,1300,.1),.05,.2)
for i in range(9):add(s,click(),.38+i*.07,.3);add(s,ding(1500-i*120),.38+i*.07,.05)
add(s,pop(300,1100,.14),.98,.35);add(s,sweep(1700,260,cu-mi),mi,.13);add(s,whoosh(.45),mi,.35);add(s,thud(),cu-.1,.8)
# desierto y escalada
for q in np.arange(cu+.1,tr,.24):add(s,noise(.18,300,1800)*np.sin(np.pi*T(.18)/.18),float(q),.22)
for q in np.arange(tr,S['b']-.1,.21):add(s,sweep(420,640,.09),float(q),.1);add(s,step(),float(q),.25)
# noche con lluvia
for a,b in((S['b']-.1,ve),(S['g']-.3,off+.12)):
    d=T(b-a);add(s,noise(b-a,900,7000)*.05*np.minimum(1,np.minimum(d/.1,(b-a-d)/.1)),a,.7)
add(s,whoosh(.4),S['b']-.12,.4);add(s,noise(.3,400,2400)*np.exp(-T(.3)*6),S['b']+.2,.2);add(s,ding(1568),te+.05,.12)
for q in(S['c']-.02,S['c']+.14,S['c']+.6,S['c']+.75):
    d=T(.11);add(s,noise(.11,1800,6000)*np.sin(np.pi*d/.11)*(d/.11),q,.3)
paso(S['c']+.1,S['d']-.1,.2,.2)
add(s,pop(300,900,.15),S['d'],.35);add(s,thud(),S['d']+.35,.4)
paso(S['e'],su,.1,.32);add(s,whoosh(.5),S['e']-.05,.4);add(s,thud(),su,.55)
for q in np.arange(su+.1,ve,.31):add(s,pop(500,300,.07),float(q),.22)
# discoteca
add(s,sweep(300,1500,.25),ve-.2,.12);add(s,fxs('saxo')[:int(min(2.9,di1-ve)*SR)],ve+.05,.16);add(s,pop(500,1400,.12),no+.25,.35)
# jalón del cable y desconexión
add(s,fxs('trueno'),S['g']-.25,.3)
for i,q in enumerate(np.arange(S['g']+.2,un-.1,.45)):add(s,sweep(260+30*i,420+45*i,.22),float(q),.09)
add(s,click(),un,.9);add(s,pop(1300,180,.22),un,.6);add(s,noise(.35,900,8000)*np.exp(-T(.35)*9)*np.sign(np.sin(2*np.pi*47*T(.35))),un,.3);add(s,fxs('trueno'),un+.03,.45);add(s,whoosh(.5),un+.02,.4)
# borde, apagado y caída
paso(S['h']-.05,off,.09,.2)
for i,q in enumerate((1318,1046,784)):add(s,ding(q),off+.01+i*.09,.15)
fa=off+.12;la=S['i']-.14;add(s,sweep(1500,240,la-fa),fa,.14);add(s,thud(),la,1.0);add(s,noise(.35,300,4000)*np.exp(-T(.35)*12),la,.35)
for i in range(11):add(s,click(),le(S['i'],on+.1,i/11),.22)
add(s,click(),on+.1,.7);add(s,ding(1318),on+.14,.2);add(s,ding(1976),on+.26,.2)
# mañana
for i in range(6):add(s,sweep(2400+300*(i%3),3300+200*(i%2),.09),day+.1+i*.15+(i%3)*.05,.04)
paso(day,S['j'],.35,.2);add(s,click(),S['j']+.1,.5);add(s,whoosh(.5),ch,.5);paso(ch,S['k']-.15,.085,.3)
add(s,boing(.35) if False else pop(250,900,.16),S['k']-.12,.35);add(s,ding(1175),S['l']-.02,.12);add(s,fxs('saxo')[:int(1.0*SR)]*np.linspace(1,0,int(1.0*SR)),S['l'],.22)
add(s,fxs('trueno'),tq,.32);add(s,thud(),tq+.1,.7);add(s,pop(500,1300,.1),S['m'],.2);add(s,pop(500,1500,.12),pe,.45)
# música: latina rápida, tensión, fiesta, tragedia, corte seco, latina
def rapida(f,a,d,q):  # misma pista con otro tempo
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','musica/'+f,'-af',f'atempo={q}','-ac','1','-ar','44100','-f','s16le','-'],capture_output=True).stdout,np.int16)/32768;x=x*.17/np.sqrt(np.mean(x[x!=0]**2));return x[int(a*SR):int((a+d)*SR)].copy()
add(m,fund(pista('2-latino.mp3',0,mi),.02,.02),0,.5)
p5='5-telenovela.mp3'
add(m,fund(pista(p5,.45,.45+S['e']-mi-.05),.02,.06),mi,.62)
add(m,fund(rapida('3-persecucion.mp3',2.0,ve-S['e'],1.0),.02,.03),S['e']-.03,.6)
add(m,fund(rapida('2-latino.mp3',4.0,di1-di0,1.18),.03,.03),di0,1.0)
_c=14.0;a0=di1;add(m,fund(pista(p5,_c-(un-a0),_c+(off-un)),.05,.02),a0,.72)
FL=13.96;add(m,fund(pista('2-latino.mp3',FL-(DUR-day),FL),.05,.1),day,.62)
print('cambios',dict(mi=mi,cu=cu,te=te,ve=ve,no=no,un=un,off=off,day=day,ch=ch,tq=tq,pe=pe))
# truenos de los relámpagos nuevos y tictac del péndulo
ne=wd('g','necesitas',2.3)+.55
for q,k in((S['b']+.4,.16),(ne+.05,.2),(off-.2,.18)):add(s,fxs('trueno'),q,k)
for q in np.arange(S['i'],on,.37):add(s,click(),float(q),.12)
