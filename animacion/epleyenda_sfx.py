# "La otra Rosalba": música de suspenso hecha aquí (sin pistas de terceros) y efectos
i0=open('epnevera_sfx.py').read();exec(i0[:i0.index("nv=W(")])
A1=W('a','tocan',2.5)-.02;B0=S['b']-.12;D0=S['d']-.1;E0=S['e']-.16;F1=S['f']-.08;G0=E['f']+.12;H0=S['h']+.45;I0=S['i']-.1;J0=S['j']-.12;J1=E['j']+.40;K0=E['k']+.05;L0=S['l']+.40;M0=E['l']-.25;SO=W('k','ya',.8)-.1
rg=np.random.default_rng(13)
def env(d,a,b):
    t=T(d);return np.clip(t/a,0,1)*np.clip((d-t)/b,0,1)
def cuerda(d,f,a=1.5,b=1.0,vib=4.6,brillo=9):   # sección de cuerdas: varias voces desafinadas
    t=T(d);y=np.zeros(len(t))
    for j in range(5):
        fa=f*(1+.0035*(j-2))*(1+.0022*np.sin(2*np.pi*(vib+.25*j)*t+j));ph=2*np.pi*np.cumsum(fa)/SR
        for h in range(1,9):
            if f*h<9000:y+=np.sin(h*ph+j*h)/h*np.exp(-h/brillo)
    return y/np.abs(y).max()*env(d,a,b)
def bajo(d,f):
    t=T(d);y=np.sin(2*np.pi*f*t)+.6*np.sin(2*np.pi*f*1.008*t)+.35*np.sin(2*np.pi*f*2.003*t+.6*np.sin(2*np.pi*.23*t))+.18*np.sin(2*np.pi*f*3.01*t);return y/2*(.75+.25*np.sin(2*np.pi*.17*t))*env(d,1.2,.6)
def lat():      # latido
    o=np.zeros(int(.5*SR))
    for a,gn in((0,1),(.19,.65)):
        t=T(.28);q=np.sin(2*np.pi*(46+34*np.exp(-t*26))*t)*np.exp(-t*15)*gn+.25*np.sin(2*np.pi*140*t)*np.exp(-t*40)*gn;i=int(a*SR);o[i:i+len(q)]+=q
    return o
def caja(f):    # nota de cajita de música, un poco desafinada
    t=T(1.8);return sum(np.sin(2*np.pi*f*q*(1+.003*np.sin(2*np.pi*3*t))*t)*np.exp(-t*k)*a for q,k,a in((1,2.6,1),(2.76,5,.35),(5.4,9,.15)))*np.minimum(1,t/.003)
def sub(d=2.2,f=62):
    t=T(d);return np.sin(2*np.pi*(f*np.exp(-t*1.1)+26)*t)*np.exp(-t*1.7)
def sube(d,a,b):   # cuerdas que suben hasta el susto
    t=T(d);y=np.zeros(len(t))
    for j in range(7):
        fa=a*(b/a)**((t/d)**1.6)*(1+.012*(j-3));ph=2*np.pi*np.cumsum(fa)/SR;y+=sum(np.sin(h*ph)/h for h in(1,2,3,4))
    return y/np.abs(y).max()*(t/d)**2*(.8+.2*np.sin(2*np.pi*13*t))
def viento(d):
    t=T(d);y=noise(d,260,620)*(.55+.45*np.sin(2*np.pi*.21*t+1))+.6*noise(d,700,1000)*np.clip(np.sin(2*np.pi*.13*t),0,1);return y*env(d,.4,.4)
def lluvia(d,a,b):return noise(d,a,b)*env(d,.06,.08)
def toc(f=112):
    t=T(.3);return np.sin(2*np.pi*(f+60*np.exp(-t*50))*t)*np.exp(-t*19)+.5*noise(.3,300,2200)*np.exp(-t*65)
def chirr(d):   # bisagra
    t=T(d);f=310+130*np.sin(2*np.pi*.7*t)+60*np.sin(2*np.pi*3.1*t);p=2*np.pi*np.cumsum(f)/SR;return (np.sign(np.sin(p))*.4+np.sin(2.7*p)*.5)*(.5+.5*np.sign(np.sin(2*np.pi*(19+9*np.sin(2*np.pi*.9*t))*t)))*env(d,.05,.25)
tt=fxs('trueno');gp=fxs('golpe')
# --- música: bajo continuo y semitonos que rozan; se corta para la votación y antes del susto
add(m,bajo(J0,49.0),0,.17);add(m,cuerda(E0+.4,196.0,2.2,.5),0,.045);add(m,cuerda(E0-B0+.4,207.65,.5,.5),B0,.05)
add(m,cuerda(G0-E0+.3,146.83,.4,.4),E0,.06);add(m,cuerda(G0-E0+.3,155.56,.9,.4),E0,.055);add(m,cuerda(G0-F1+.2,622.25,.8,.3,6),F1,.032)
for i,f in enumerate((659.3,622.3,659.3,493.9,622.3,466.2)):add(m,caja(f),E0+.25+.62*i,.10)
add(m,cuerda(J0-G0+.1,98.0,1,.2),G0,.07);add(m,cuerda(J0-H0+.1,103.83,1.2,.2),H0,.065);add(m,sube(J0-I0,180,420),I0,.10)
q=J0
while q<J1-.2:add(m,lat(),q,.62);q+=.86
add(m,cuerda(SO-J0,1244.5,1.5,.1,6.5,5),J0,.018);add(m,cuerda(SO-J1+.02,233.1,.4,.05),J1,.05);add(m,cuerda(SO-J1+.02,246.9,.4,.05),J1,.05)
q=J1-.05;p=.72
while q<SO-.1:add(m,lat(),q,.45);q+=p;p*=.92
add(m,sub(),SO,.34)
D1=DUR-K0;add(m,bajo(D1,46.2),K0,.17);add(m,cuerda(M0-K0+.1,184.99,.3,.08),K0,.06);add(m,cuerda(M0-K0+.1,196.0,.5,.08),K0,.06);add(m,sube(M0-K0,240,930),K0,.13)
for f in(233.1,246.9,349.2,370.0,739.9,784.0):add(m,cuerda(1.5,f,.012,1.2,7,14),M0,.075)
add(m,sub(1.8,80),M0,.6)
for i,f in enumerate((659.3,622.3,466.2)):add(m,caja(f),S['m']+.05+.55*i,.12)
add(m,cuerda(DUR-S['m'],311.1,.6,.05),S['m'],.05);add(m,sube(DUR-E['m'],300,1500),E['m'],.16)
# --- ambiente y efectos
add(s,viento(DUR),0,.10);add(s,lluvia(B0,400,5200),0,.045);add(s,lluvia(D0-B0,600,8000),B0,.10);add(s,lluvia(E0-D0,200,1400),D0,.05);add(s,lluvia(J1-G0,250,2600),G0,.045)
add(s,tt[:int(2.6*SR)],.02,.40)
for k in(0,.34,.68):add(s,toc(),A1+k-.01,1.0);add(s,thud(),A1+k,.35)
add(s,tt[:int(1.8*SR)],B0+.10,.5)
for i in range(1,4):add(s,thud(),E0+.05+.42*i,.45)
for i in range(1,6):add(s,thud(),F1+.05+.55*i,.35+.11*i)
add(s,noise(.5,900,3800)*np.hanning(int(.5*SR)),H0+.05,.10);add(s,sub(1.6),I0,.5)
add(s,gp[:int(.7*SR)],S['j']+.55,.30);add(s,gp[:int(.7*SR)],S['j']+.80,.30)
add(s,chirr(1.15),J1+.05,.09);add(s,noise(.35,500,3000)*np.hanning(int(.35*SR)),SO-.05,.28);add(s,toc(70),SO+.02,.6)
for i in range(3):add(s,thud(),M0+.02+.26*(i+1),.8)
add(s,step(),L0+.38,.5);add(s,step(),L0+.62,.5)
g0=np.interp(np.arange(N)/SR,[0,J0,J0+.1,SO,SO+.6,K0,DUR],[1.75,1.75,1.4,1.1,.9,1.25,1.5]);m*=g0;s*=.85
