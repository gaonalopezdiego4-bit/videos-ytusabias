_h=open('epcargador3_sfx.py').read();exec(_h[:_h.index("mi=wd('a'")])
def rapida(f,a,d,q):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','musica/'+f,'-af',f'atempo={q}','-ac','1','-ar','44100','-f','s16le','-'],capture_output=True).stdout,np.int16)/32768;x=x*.17/np.sqrt(np.mean(x[x!=0]**2));return x[int(a*SR):int((a+d)*SR)].copy()
def paso(a,b,d,gn):
    for q in np.arange(a,b,d):add(s,step(),float(q),gn)
def plop_(q,g=.75):add(s,pop(260,1250,.13),q,g);add(s,ding(1975),q+.04,.08)
# mismos tiempos que epnavidad.js
NA=wd('a','navidad',1.8)-.08;EX=wd('a','ex.',2.9)-.06;CR=wd('d','también',1.6)-.12;SE=E['e']-.62;FL=E['e']-.18;LL=S['f']-.08;LX=wd('f','ex',1.4)-.32;TP=wd('g','todavía',.9)-.2;AL=E['g']-.76;ES=AL+.32;VU=S['h']-.12;XT=wd('h','extrañaba',.9)-.05;QE=wd('j','quién',.2)-.12;CO=wd('j','es?',1.5)-.05;NI=wd('k','ni',1.4)-.08;SA=E['k']+.02;TO=SA+.55;SO=wd('m','manda',.9)-.1;FI=S['n']-.1;AV=wd('n','hoy',1)-.1
def cascabel(q,n=4,g=.06):
    for i in range(n):
        for f in(3100,3900,4700):add(s,ding(f),q+i*.14,g)
def papel(q,g=.4):add(s,noise(.22,2500,9000)*np.exp(-T(.22)*14),q,g);add(s,pop(420,900,.08),q,.25)
# escribe a escondidas
for q in np.arange(.5,2.6,.085):add(s,click(),float(q),.2)
cascabel(.05);add(s,pop(500,1300,.1),2.0,.35);paso(S['b'],S['b']+.3,.09,.25);add(s,fxs('resorte')[:int(.5*SR)],S['b']+.02,.12);add(s,thud(),S['b']+.3,.45)
paso(S['c']+.1,E['c'],.26,.15);add(s,pop(400,1200,.14),S['d'],.45)
for q in(.35,.95,1.3):add(s,thud(),S['d']+q,.22)
paso(CR,E['d'],.18,.25);add(s,thud(),CR,.6)
# enviado y vuelo
add(s,sweep(500,2200,.35),SE,.16);add(s,ding(1568),SE+.03,.22);add(s,ding(2093),SE+.12,.2);add(s,whoosh(.6),SE+.1,.6);add(s,whoosh(.7),FL,.6)
# tienda
papel(LL+.38,.6);add(s,thud(),LL+.42,.5);add(s,sweep(900,200,.35),LL+.5,.14);add(s,thud(),LX,.9);add(s,ding(660),LX+.04,.16)
add(s,noise(.7,900,6000)*np.exp(-T(.7)*4),S['g'],.3);add(s,sweep(700,1700,.35),S['g'],.1);papel(TP+.15);paso(TP+.1,E['g'],.2,.12)
add(s,pop(320,620,.12),AL+.05,.35)
for q in np.arange(ES,ES+.24,.045):add(s,click(),float(q),.3)
add(s,whoosh(.5),ES+.26,.6)
# balcón
papel(VU+.42,.6);cascabel(VU+.45,3);paso(XT,E['h'],.17,.25);paso(S['i']-.2,S['i']+.05,.12,.25)
papel(QE,.6);add(s,thud(),QE+.1,.5);add(s,sweep(1500,260,.6),CO+.08,.16);add(s,fxs('resorte')[:int(.6*SR)],CO+.05,.12);add(s,thud(),CO+.78,.7)
paso(NI,E['k'],.19,.2);add(s,ding(1318),NI,.14)
add(s,whoosh(.55),SA+.05,.7);papel(TO,.7);add(s,thud(),TO+.02,.7);add(s,ding(1760),TO+.12,.2);add(s,ding(2217),TO+.22,.16)
for q in(.02,.62):add(s,thud(),S['l']+q,.35)
add(s,noise(.4,700,5000)*np.linspace(1,.2,int(.4*SR)),SO+.05,.4);add(s,thud(),SO+.42,.5)
paso(FI,AV,.13,.25)
for i in range(13):add(s,whoosh(.5),AV-.2+i*.09,.22)
cascabel(AV+.3,6,.05)
# pólvora lejana
for q in(VU+1.2,QE+1.0,TO+.9,AV+.6,AV+1.2):add(s,noise(.6,80,700)*np.exp(-T(.6)*7),q,.16)
# música con la estructura de El Cargador v3: latina desde el primer segundo, telenovela en el drama, cortes en seco en los remates
L2='2-latino.mp3';P5='5-telenovela.mp3'
add(m,fund(pista(L2,0,S['d']-.05),.02,.02),0,.62)
b=S['e']-.03;add(m,fund(pista(P5,.45,.45+b-S['d']+.05),.02,.02),S['d']-.05,.7)
add(m,fund(rapida(L2,4.0,LL+.5-b,1.12),.02,.01),b,.85)
add(m,fund(pista(P5,.45,.45+S['g']-.05-LX),.02,.02),LX,.66)
add(m,fund(rapida(L2,2.0,S['i']-.05-S['g'],1.04),.03,.02),S['g'],.6)
add(m,fund(pista(P5,3.2,3.2+CO-.05-S['i']),.03,.02),S['i']-.05,.62)
add(m,fund(rapida(L2,2.0,SA-NI,1.08),.02,.02),NI,.75)
add(m,fund(pista(P5,14.0-(SO-TO),14.0),.03,.02),TO,.7)
FLN=13.96;add(m,fund(pista(L2,FLN-(DUR-FI),FLN),.02,.1),FI,.75)
