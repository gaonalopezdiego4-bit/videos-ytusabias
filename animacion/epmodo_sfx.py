i0=open('epnevera_sfx.py').read();exec(i0[:i0.index("nv=W(")])  # herramientas compartidas
def motor_(d,a,b):
    t=T(d);return np.tanh(3*np.sin(2*np.pi*(a*t+(b-a)*t*t/(2*d))))*np.sin(np.pi*t/d)**.5
def chispa(d):
    t=T(d);return noise(d,1800,9000)*(rng.random(int(d*45)+1)[(t*45).astype(int)]>.45)*np.sin(np.pi*t/d)**.5
def notif(f=1760):
    t=T(.16);return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*1.5*t))*np.exp(-t*26)
S0=lambda k:S[k]-.05
TA=E['d']-.30;BU=TA+.38;TL=S0('e')-.05;TC=S0('h2')-.12;TD=E['h2']-.30;PA=S0('i')+.42;RE=S0('l')-.98;R1=RE+.22;R2=S0('l')-.10;DI=S0('o')-.55;CO=S0('p');QQ=S0('q')
# cuarto de noche: lluvia, tirón de cobija, grito
d=T(TA);add(s,noise(TA,900,7000)*.05*np.minimum(1,(TA-d)/.1),0,.55)
add(s,whoosh(.4),.02,.6);add(s,thud(),.45,.4);add(s,pop(300,900,.12),.42,.3);add(s,thud(),S0('c')+.32,.6);add(s,fxs('trueno')[:int(1.4*SR)],S0('c')+.1,.22)
add(s,pop(700,300,.06),S0('d')+.1,.45);add(s,ding(1318),S0('d')+.9,.14);add(s,sweep(160,1700,.5),TA-.5,.16)
# vuelo
add(s,thud(),BU,1.0);add(s,fxs('trueno')[:int(1.2*SR)],BU,.28);add(s,motor_(TL-BU,70,140),BU,.10);add(s,whoosh(.55),BU+.3,.5);add(s,whoosh(.6),TL-.8,.5)
for k in range(14):add(s,ding(1500+2600*rng.random()),BU+.02+.4*rng.random(),.03)
add(s,thud(),TL+.05,.7);add(s,pop(300,1100,.14),TL+.25,.3);add(s,pop(1800,2600,.05),TL+.42,.4)
# la pila se vacía
for k in range(8):add(s,pop(900-70*k,700-70*k,.06),S0('f')+1.3+.12*k,.22)
add(s,ding(660),S0('g')-.02,.12);add(s,ding(520),S0('h')+1.25,.14)
# caída
add(s,sweep(1500,140,TD-TC),TC,.14);add(s,motor_(TD-TC,150,50),TC,.10)
for q in np.arange(TC+.1,TD-.2,.3):add(s,notif(980),float(q),.10)
add(s,thud(),TD+.04,1.2);add(s,fxs('golpe')[:int(.8*SR)],TD+.03,.4);add(s,fxs('resorte')[:int(.6*SR)],TD+.12,.12)
paso(TD+.1,PA-.15,.11,.3);add(s,pop(300,1200,.12),PA+.1,.3);add(s,thud(),PA+.4,.3);add(s,sweep(500,160,.35),S0('j')+.85,.12)
# calle en puntillas
paso(S0('k'),RE,.21,.5)
for i in range(6):add(s,pop(500+60*i,900+60*i,.05),S0('k')+.25*i,.14)
# mañana
add(s,chispa(R2-RE),RE,.5);add(s,thud(),R1,.9);add(s,motor_(R2-R1,60,160),R1,.12);add(s,ding(1568),R2,.14);add(s,fxs('resorte')[:int(.6*SR)],R2+.03,.14);add(s,thud(),R2+.48,.35)
for k in range(9):add(s,step(),R2+.6+.09*k,.18)
for i,f in enumerate((1760,2349)):add(s,notif(f),DI+.02+i*.12,.45)
add(s,pop(300,900,.1),DI+.05,.3);add(s,fxs('puerta')[:int(.5*SR)],CO-.05,.3);add(s,whoosh(.45),CO+1.48,.4);add(s,ding(1046),CO+1.98,.2);add(s,ding(1568),CO+2.06,.16)
add(s,whoosh(.3),S0('r')-.1,.4);add(s,pop(400,1200,.12),S0('r')+.4,.3);add(s,thud(),S0('r')+.6,.35)
# música: misterio en el cuarto, persecución en el vuelo, latina en la fiesta y cortes en seco para los remates
def mu(f,a,t0,t1,g,q=1,x=.03,y=.05):add(m,fund(pista(f,a,a+t1-t0,q),x,y),t0,g)
mu('1-misterio.mp3',.5,0,TA,.42);mu('3-persecucion.mp3',2,BU,TL,.55);mu('2-latino.mp3',2,TL,TC,.62);mu('3-persecucion.mp3',7,TC,TD,.55)
mu('2-latino.mp3',8,PA+.1,S0('j')+.75,.5);mu('1-misterio.mp3',5,S0('k'),RE,.55,1.25);mu('5-telenovela.mp3',.45,R2,DI,.45);mu('1-misterio.mp3',9,DI,CO,.4)
mu('2-latino.mp3',1,CO,QQ,.5);mu('2-latino.mp3',5,S0('r')+.35,DUR-.03,.5,1,.02,.12)
