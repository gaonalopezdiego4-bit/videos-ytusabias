i0=open('epnevera_sfx.py').read();exec(i0[:i0.index("nv=W(")])
def viento(d,q=.5):
    t=T(d);x=noise(d,180,900)*(.55+.45*np.sin(2*np.pi*q*t));return x*np.minimum(1,np.minimum(t/.15,(d-t)/.15))
def agua(d):
    t=T(d);return noise(d,1200,7000)*(.7+.3*np.sin(2*np.pi*1.7*t))*np.minimum(1,np.minimum(t/.12,(d-t)/.12))
def rechina(d=.6):
    t=T(d);f=310+130*np.sin(2*np.pi*1.1*t)+50*np.sin(2*np.pi*7*t);p=2*np.pi*np.cumsum(f)/SR;return np.tanh(2.5*np.sin(p))*(.5+.5*np.sign(np.sin(2*np.pi*34*t)))*np.sin(np.pi*t/d)**.6
def latido():
    x=np.zeros(int(.42*SR));a=thud();n=int(.2*SR);x[:n]+=a[:n];x[int(.17*SR):int(.17*SR)+n]+=.7*a[:n];return x
def friega(a,b,g=.16):
    for q in np.arange(a,b,.24):add(s,noise(.13,1800,5200)*np.hanning(int(.13*SR)),float(q),g)
def llanto():
    d=.42;t=T(d);f=520-190*t/d+26*np.sin(2*np.pi*11*t);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*t/d)**.7
trueno=fxs('trueno');w0=lambda k,x,d:wd(k,x,d)-.04
A2=w0('a','jaló',1.4);B1=S['b']-.06;C1=S['c']-.08;C2=C1+.75;C3=w0('c','lavar',1.6);D1=S['d']-.08;D2=w0('d','y',1.3);E1=S['e']-.32;E2=w0('e','lavando',.9);F0=E['e']+.04;F2=F0+.95;G1=S['f']-.08;G2=S['g']-.06;H1=E['g']+.06;H2=w0('h','renunci',1);I1=S['i']-.5;J1=S['j']-.25;K1=E['j']+.08;K2=w0('k','vine',1.3);L1=S['l']-.04;M1=S['m']-.06;N1=S['n']-.04;O1=E['n']+.08;O2=S['o']-.02
# cuarto: trueno, cobija que se arrastra, latidos
add(s,trueno[:int(2*SR)],0,.45);add(s,viento(C1),0,.13);add(s,noise(1.6,500,2600)*np.hanning(int(1.6*SR)),.2,.16);add(s,rechina(.6),A2-.05,.10);add(s,whoosh(.4),A2+.1,.5)
for q in(B1+.05,B1+.62,B1+1.2):add(s,latido(),q,.55)
add(s,thud(),C1+.02,.4);add(s,ding(2100),C1+.05,.12)
# la mamá lo echa
add(s,fxs('golpe')[:int(.6*SR)],C2,.4);add(s,whoosh(.5),C2+.05,.6);add(s,thud(),C2+.44,.8);add(s,whoosh(.3),C3,.5);add(s,fxs('golpe')[:int(.5*SR)],C3+.40,.6);add(s,fxs('resorte')[:int(.5*SR)],C3+.42,.14)
# cámara y visión nocturna
add(s,pop(900,1500,.05),D1+.2,.4);add(s,pop(1500,900,.05),D1+.5,.4);add(s,noise(.25,900,8000),D2,.25);add(s,np.sin(2*np.pi*50*T(E1-D2)),D2,.05)
for i in range(3):add(s,pop(1900,1900,.06),D2+.1+.55*i,.12)
add(s,sweep(60,170,.8),D2+.35,.35);add(s,rechina(.7),D2+.4,.12)
# cocina
add(s,trueno[:int(1.6*SR)],E1+.26,.5);add(s,agua(F0-E1),E1,.10);add(s,pop(1800,2600,.05),E2,.6);add(s,fxs('asombro')[:int(.8*SR)],E2+.08,.25);friega(E2,F2,.2);paso(F0,F0+.42,.09,.5);add(s,sweep(700,1100,.18),F0+.42,.12);add(s,thud(),F0+.85,.7);add(s,ding(1568),F0+.62,.2)
paso(F2,F2+.5,.13,.4)
for i in range(7):add(s,ding(1200+500*rng.random()),F2+.05+.12*i,.12)
# sala
friega(G1,G2,.22);add(s,sweep(300,220,.5),G2+.5,.05)
for i in range(3):add(s,llanto(),H1+.1+.42*i,.16)
add(s,whoosh(.35),H1+.42,.45)
# la puerta de la mamá
add(s,agua(I1-H2),H2,.16);paso(H2,H2+.5,.2,.5)
for q in(.6,.78,.96):add(s,thud(),H2+q,.6)
# otra vez a las tres
for i in range(4):add(s,pop(2200,1500,.03),I1+.08+.42*i,.3)
add(s,rechina(.6),J1,.09);add(s,noise(1.2,500,2600)*np.hanning(int(1.2*SR)),J1+.1,.16);add(s,whoosh(.5),K1,.8);add(s,sweep(50,130,1.1),K1+.1,.4)
for q in(K1+.35,K1+.85):add(s,latido(),q,.6)
add(s,trueno[:int(2*SR)],K2,.62);add(s,fxs('golpe')[:int(.8*SR)],K2,.35);add(s,fxs('resorte')[:int(.4*SR)],L1,.18)
# hermanos y foto
add(s,ding(1047),M1+.1,.2);add(s,ding(1319),M1+.22,.2);add(s,pop(300,900,.12),N1,.3);add(s,ding(2100),O1+.05,.25);add(s,ding(1568),O1+.2,.2);friega(O1+.3,DUR-.2,.18);add(s,agua(DUR-O1),O1,.07);paso(O2+.9,O2+1.35,.14,.4)
for i in range(6):add(s,ding(1200+500*rng.random()),O2+1+.1*i,.10)
# música: misterio, latina para los descaros, telenovela en la renuncia, silencio antes de "Vine yo"
def mu(f,a,t0,t1,g,q=1,x=.03,y=.05):add(m,fund(pista(f,a,a+t1-t0,q),x,y),t0,g)
mu('1-misterio.mp3',.5,0,C2,.62,1,.01,.02);mu('2-latino.mp3',.05,C2,D1,.6,1,.01,.02);mu('3-persecucion.mp3',2,D1,E2-.03,.58,1,.03,.02);mu('2-latino.mp3',2,E2+.12,H1,.55,1,.02,.02);mu('5-telenovela.mp3',.45,H1,I1,.6,1,.02,.05);mu('1-misterio.mp3',9,I1,K2-.12,.62,1,.03,.02);mu('5-telenovela.mp3',.45,K2+.1,M1,.55,1,.02,.02);mu('2-latino.mp3',8,M1,O1,.55,1,.02,.05);mu('2-latino.mp3',1,O1+.05,DUR-.03,.6,1,.02,.12)
