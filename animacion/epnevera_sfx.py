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
nv=W('a','hab',.9)-.05;ol=E['e']-.42;no=E['i']+.02;qn=W('l','quiero',.5)-.05;gu=W('n','guard',2)-.25;qu=E['n']+.05;hu=S['q']+.0
def zumbido(d):
    t=T(d);return (np.sin(2*np.pi*60*t)+.5*np.sin(2*np.pi*120*t)+.2*noise(d,100,500))*np.minimum(1,np.minimum(t/.1,(d-t)/.1))
def grillos(d):
    t=T(d);return np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*28*t)>0)*(np.sin(2*np.pi*1.3*t)>.1)*np.minimum(1,np.minimum(t/.1,(d-t)/.1))
def hervor(d):
    x=noise(d,200,900)*.5
    for i in range(int(d*16)):
        b=pop(260+40*(i%5),420+50*(i%4),.05);j=int((i/16+.013*(i%3))*SR);y=b[:max(0,len(x)-j)];x[j:j+len(y)]+=y*.7
    return x
def vidrio():
    t=T(.25);return (np.sin(2*np.pi*2300*t)+.5*np.sin(2*np.pi*3700*t))*np.exp(-t*22)
def bip2():
    t=T(.12);return np.sin(2*np.pi*2900*t)*np.minimum(1,np.minimum(t/.004,(.12-t)/.01))
def llaves():
    t=T(.4);return sum(np.sin(2*np.pi*f*t)*np.exp(-((t-o)%.13)*40) for f,o in((5200,0),(6400,.03),(4700,.07)))*np.exp(-t*4)
# cocina: nevera abierta, plato, pantuflas
add(s,zumbido(ol),0,.05);add(s,pop(300,140,.12),0,.3);add(s,vidrio(),.25,.14);add(s,thud(),nv+.28,.35)
paso(S['c'],S['c']+1.1,.22,.35);add(s,vidrio(),S['c']+.9,.12);add(s,thud(),S['e']+.33,.5);add(s,vidrio(),S['e']+.35,.16)
# Doña Olla suelta la cuchara, corre y pega el vaso
add(s,hervor(S['f']-ol+1.4),ol,.10);add(s,vidrio(),ol+.3,.10);paso(ol+.3,ol+.75,.075,.45);add(s,vidrio(),ol+.8,.30);add(s,click(),ol+.8,.5)
# ya no quiero / las llaves / que no
add(s,thud(),S['g']+.32,.4);add(s,pop(300,140,.14),S['g']+.3,.35)
for q in(.1,.6,1.1):add(s,llaves(),S['h']+q,.05)
paso(S['h']+.35,S['i'],.12,.4);add(s,fxs('puerta')[:int(.8*SR)],S['i']+.35,.34)
add(s,hervor(S['j']-no),no-.02,.2);paso(no,S['j'],.07,.5)
# la calle
add(s,grillos(gu-S['j']),S['j'],.018);add(s,whoosh(.35),S['j']-.1,.4);paso(S['j'],S['k'],.14,.4);add(s,thud(),S['k']+.32,.5);add(s,llaves(),S['k']+.3,.05)
for q in(S['k']+.02,qn,qn+.15,qn+.35):add(s,click(),float(q),.7)
add(s,thud(),qn+.1,.5);add(s,sweep(300,160,.6),S['m'],.07)
# el recuerdo
add(s,sweep(500,1500,.35),gu-.2,.10)
for i,f in enumerate((1046,1318,1568,2093)):add(s,ding(f),gu+.15+i*.28,.10)
add(s,grillos(DUR-qu),qu,.022);add(s,thud(),S['n']+.05,.2)
# humo
add(s,hervor(E['q']-S['p']),S['p'],.05);add(s,fxs('fuego')[:int(1.6*SR)],E['q']-.35,.18)
for i in range(3):add(s,bip2(),E['q']+.42+i*.24,.10)
add(s,ding(1318),E['q']+.3,.12)
# música muy bajita: solo la vecina, el recuerdo y el cierre
add(m,fund(pista('1-misterio.mp3',.5,.5+S['g']-ol),.05,.05),ol,.45)
add(m,fund(pista('1-misterio.mp3',5,5+S['j']-no+.1),.02,.03),no,.5)
add(m,fund(pista('5-telenovela.mp3',3,3+S['o']-gu),.15,.15),gu,.45)
add(m,fund(pista('1-misterio.mp3',.5,.5+DUR-E['q']+.3),.05,.1),E['q']-.3,.6)
