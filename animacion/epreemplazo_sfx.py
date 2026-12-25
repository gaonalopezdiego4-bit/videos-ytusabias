_h=open('epcargador3_sfx.py').read();exec(_h[:_h.index("mi=wd('a'")])
def rapida(f,a,d,q):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','musica/'+f,'-af',f'atempo={q}','-ac','1','-ar','44100','-f','s16le','-'],capture_output=True).stdout,np.int16)/32768;x=x*.17/np.sqrt(np.mean(x[x!=0]**2));return x[int(a*SR):int((a+d)*SR)].copy()
def paso(a,b,d,gn):
    for q in np.arange(a,b,d):add(s,step(),float(q),gn)
def plop_(q,g=.75):add(s,pop(260,1250,.13),q,g);add(s,ding(1975),q+.04,.08)
# mismos tiempos que epreemplazo.js
BX=.62;PO=wd('a','uno',1.8)-.12;TX=E['f']+.02;AG=E['g']-.12;CA=S['h']-.02;RM=wd('h','duró',.8)-.1;FI=E['h']+.06;PU=S['i']-.04;PL=E['j']+.08;SA=wd('k','salió',1.2)-.06;DR=E['k']+.08;OP=DR+.14;LU=E['m']+.04;HA=wd('n','hasta',1.4)-.06;ME=wd('o','me',1.2)-.06;MI=wd('o','mismo',3.3)-.12;FN=E['o']+.06;EN=wd('p','siempre',.9)-.05;FM=wd('p','mismo',2.1)-.1
# caja
for i in range(6):add(s,click(),.05+i*.09,.35)
add(s,thud(),BX,.9);add(s,whoosh(.5),BX,.5);add(s,sweep(300,1700,.5),BX,.1)
for i,f in enumerate((1046,1318,1568,2093)):add(s,ding(f),PO-.1+i*.05,.14)
paso(S['b'],S['b']+.7,.13,.25);add(s,thud(),S['b']+.35,.5);add(s,pop(300,900,.12),S['c']+.05,.3)
paso(S['d'],E['d'],.17,.18);add(s,whoosh(.4),S['e'],.45);add(s,ding(1568),S['e']+.05,.16)
q0=wd('e','sin',1.2)
for i in range(4):add(s,thud(),q0+i*.31,.28)
add(s,pop(500,1300,.1),S['f'],.25);add(s,sweep(900,200,.7),wd('f','dos',1.6),.12)
# pasando todo
add(s,whoosh(.35),TX,.5);add(s,thud(),TX+.18,.8)
for i in range(13):add(s,pop(500+45*i,800+60*i,.05),TX+.3+i*.15,.14)
add(s,ding(1568),S['g']+1.0,.22);add(s,ding(2093),S['g']+1.12,.2)
# al cajón
add(s,whoosh(.4),AG,.5);add(s,sweep(1500,260,(RM-CA)*.42),CA,.12);add(s,thud(),CA+(RM-CA)*.42,1.0);add(s,noise(.3,200,1600)*np.exp(-T(.3)*8),CA+(RM-CA)*.55,.4);add(s,thud(),RM-.1,.6)
for i in range(11):add(s,click(),RM+i*.055,.2)
add(s,ding(1318),wd('h','once',1.4)+.1,.22)
# fiesta, portazo, plop
add(s,sweep(300,1500,.2),FI-.1,.1);add(s,fxs('golpe')[:int(.8*SR)],PU,.5);add(s,thud(),PU,1.1);add(s,fxs('trueno')[:int(1.1*SR)],PU,.25)
add(s,sweep(400,900,.2),PL-.2,.1);plop_(PL,1.0);add(s,fxs('resorte')[:int(.6*SR)],PL+.02,.14)
add(s,pop(700,300,.08),SA,.3);paso(SA+.1,DR,.12,.2)
# cajón
add(s,noise(.35,200,1800)*np.sin(np.pi*T(.35)/.35),OP-.02,.6);add(s,fxs('puerta')[:int(.5*SR)],OP,.35);add(s,sweep(900,200,.3),OP+.1,.1);add(s,thud(),OP+.42,.9)
for i in range(4):plop_(LU+.12+i*.13,.8)
for i in range(4):add(s,ding(1760+180*i),S['n']+.25+i*.07,.1)
paso(HA,E['n'],.17,.22);add(s,sweep(600,150,.5),S['o'],.1)
_p=(MI-.15-ME)/5
for i in range(5):add(s,pop(420+110*i,800+150*i,.08),ME+.12+i*_p*.95,.5)
add(s,sweep(1600,300,.25),MI-.02,.12);add(s,thud(),MI+.24,1.0);add(s,ding(660),MI+.27,.2)
add(s,click(),EN,.9);add(s,noise(.3,1800,9000)*np.exp(-T(.3)*9),EN,.3);plop_(EN+.03,.9);add(s,ding(1318),EN+.1,.2);add(s,ding(1976),EN+.2,.18);add(s,thud(),FM,.5)
# música con la estructura de El Cargador v3: tramos largos, latina desde el primer segundo, telenovela en el drama y cortes en seco en los remates
L2='2-latino.mp3';P5='5-telenovela.mp3'
add(m,fund(pista(L2,0,S['d']-.05),.02,.02),0,.62)
add(s,fxs('saxo')[:int(1.9*SR)]*np.linspace(1,0,int(1.9*SR)),S['d'],.2)
b=wd('f','horas',2)+.3;add(m,fund(pista(P5,.45,.45+b-S['d']+.05),.02,.02),S['d']-.05,.72)
c=wd('h','once',1.4)-.1;add(m,fund(rapida('3-persecucion.mp3',2.0,CA-TX,1.0),.02,.02),TX,.55)
add(m,fund(pista(P5,3.2,3.2+c-CA),.02,.02),CA,.66)
add(m,fund(rapida(L2,4.0,PU-FI,1.18),.02,.01),FI,1.0)
add(m,fund(pista(P5,.45,.45+PL-.2-PU-.2),.03,.02),PU+.2,.7)
a0=SA;add(m,fund(pista(P5,14.0-(LU-a0),14.0),.05,.02),a0,.72)
add(m,fund(rapida(L2,2.0,S['o']-LU-.45,1.08),.02,.02),LU+.42,.85)
add(m,fund(pista(P5,.45,.45+MI-ME),.02,.03),ME,.7)
FL=13.96;add(m,fund(pista(L2,FL-(DUR-EN),FL),.02,.1),EN,.75)
