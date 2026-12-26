i0=open('epnevera_sfx.py').read();exec(i0[:i0.index("nv=W(")])  # herramientas compartidas
def motor_(d,a,b):
    t=T(d);return np.tanh(3*np.sin(2*np.pi*(a*t+(b-a)*t*t/(2*d))))*np.sin(np.pi*t/d)**.5
def chispa(d):
    t=T(d);return noise(d,1800,9000)*(rng.random(int(d*45)+1)[(t*45).astype(int)]>.45)*np.sin(np.pi*t/d)**.5
def notif(f=1760):
    t=T(.16);return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*1.5*t))*np.exp(-t*26)
S0=lambda k:S[k]-.05
w0=lambda k,x,d:wd(k,x,d)-.05
A2=w0('a','mensaje',1.4);B2=w0('b','hablar',1.1);D0=S0('d')-.12;E2=w0('e','con',1.3);F2=w0('f','huya',1.4);R0=E['f']+.05;G2=S0('g')+.12;H2=w0('h','otro',1.5);L2=w0('l','¡y',1.3);LU=E['l']+.12;O2=w0('o','tenemos',1.5);P0=E['o']+.16;P2=w0('p','y',2.2)
def viento(d,q=.5):
    t=T(d);x=noise(d,180,900)*(.55+.45*np.sin(2*np.pi*q*t))+.35*noise(d,900,1700)*np.maximum(0,np.sin(2*np.pi*q*.7*t+1))**3;return x*np.minimum(1,np.minimum(t/.15,(d-t)/.15))
def rechina(d=.6):
    t=T(d);f=310+130*np.sin(2*np.pi*1.1*t)+50*np.sin(2*np.pi*7*t);p=2*np.pi*np.cumsum(f)/SR;return np.tanh(2.5*np.sin(p))*(.5+.5*np.sign(np.sin(2*np.pi*34*t)))*np.sin(np.pi*t/d)**.6
def aullido(d=1.3):
    t=T(d);f=380+260*np.sin(np.pi*np.minimum(1,t/d*1.2))+9*np.sin(2*np.pi*5.5*t);p=2*np.pi*np.cumsum(f)/SR;return (np.sin(p)+.35*np.sin(2*p)+.12*np.sin(3*p))*np.sin(np.pi*t/d)**.8
def latido():
    x=np.zeros(int(.42*SR));a=thud();n=int(.2*SR);x[:n]+=a[:n];x[int(.17*SR):int(.17*SR)+n]+=.7*a[:n];return x
trueno=fxs('trueno')
# calle: viento, perro y mensaje
add(s,viento(D0),0,.16);add(s,aullido(),.25,.07);paso(.05,A2,.35,.35)
for i,f in enumerate((1760,1318)):add(s,notif(f),A2-.05+i*.13,.5)
add(s,thud(),A2+.33,.35);add(s,trueno[:int(1.6*SR)],B2,.42);add(s,fxs('resorte')[:int(.6*SR)],B2+.05,.14);paso(S0('c'),D0,.12,.6)
# tienda: derrape, latas y silencio de todos
add(s,whoosh(.45),D0,.6);add(s,sweep(900,300,.4),D0+.05,.1);add(s,fxs('golpe')[:int(.8*SR)],D0+.38,.45)
for i in range(9):add(s,ding(700+900*rng.random()),D0+.45+.11*i,.10);add(s,thud(),D0+.5+.11*i,.14)
add(s,sweep(700,90,.3),D0+.42,.14);add(s,thud(),E2+.62,.9);add(s,pop(300,1200,.1),F2+.02,.3);paso(F2+.12,R0,.09,.6)
# cuarto a oscuras
add(s,rechina(.62),R0,.14);add(s,viento(S0('k')-R0,.3),R0,.10);add(s,rechina(.4),G2,.07);add(s,trueno[:int(1.8*SR)],G2+.35,.40)
for q in(S0('g')+.75,S0('h')+.02,S0('h')+.6):add(s,latido(),q,.6)
add(s,thud(),S0('h')+.15,.5);add(s,whoosh(.25),H2,.4);add(s,ding(1568),H2+.12,.14);add(s,chispa(.9),S0('i'),.5);add(s,thud(),S0('i')+.36,.7)
add(s,whoosh(.4),S0('j')-.05,.55);add(s,thud(),S0('j')+.28,.4);add(s,sweep(500,160,.35),S0('j')+.2,.10);add(s,fxs('asombro')[:int(.9*SR)],S0('k'),.28)
for i in range(3):add(s,ding(880),S0('l')+.05+.16*i,.14)
for q in(L2+.05,L2+.7):add(s,latido(),q,.55)
# la lámpara
add(s,pop(1800,2600,.05),LU,.6);add(s,pop(400,1200,.12),LU+.14,.3);add(s,fxs('resorte')[:int(.5*SR)],LU+.5,.10)
add(s,ding(523),S0('n')+1.0,.14);add(s,ding(440),S0('n')+1.14,.14);add(s,whoosh(.35),S0('o')+.15,.35)
for q in np.arange(S0('o')+.42,P0-.3,.42):add(s,step(),float(q),.4)
add(s,noise(.15,2000,7000)*np.linspace(1,.2,int(.15*SR)),O2,.18);add(s,rechina(.35),P0-.36,.12);add(s,thud(),P0-.03,1.1)
# la calle otra vez
add(s,viento(DUR-P0),P0,.12)
for k in range(7):add(s,pop(1500+100*(k%3),1300,.03),P0+.35+.13*k,.16)
for i,f in enumerate((1760,1318)):add(s,notif(f),P2-.55+i*.13,.5)
add(s,fxs('fuego')[:int(1.3*SR)],P2-.4,.35)
# música: latina desde el primer segundo, se corta con el mensaje; misterio, telenovela en las confesiones y corte en seco en la lámpara
def mu(f,a,t0,t1,g,q=1,x=.03,y=.05):add(m,fund(pista(f,a,a+t1-t0,q),x,y),t0,g)
mu('2-latino.mp3',.05,0,A2+.02,.6,1,.01,.02);mu('1-misterio.mp3',.5,A2+.3,S0('c'),.62);mu('3-persecucion.mp3',2,S0('c'),D0+.02,.6);mu('2-latino.mp3',2,D0,D0+.44,.6,1,.01,.02)
mu('1-misterio.mp3',5,S0('d')+.9,F2,.45);mu('3-persecucion.mp3',7,F2,R0+.05,.55);mu('1-misterio.mp3',9,R0+.1,S0('h'),.62);mu('5-telenovela.mp3',.45,S0('h'),LU,.55,1,.03,.02)
mu('2-latino.mp3',8,S0('m')-.02,S0('n'),.34,1,.05,.02);mu('1-misterio.mp3',2,S0('o'),P0-.03,.6);mu('2-latino.mp3',1,P0+.05,DUR-.03,.6,1,.02,.12)
