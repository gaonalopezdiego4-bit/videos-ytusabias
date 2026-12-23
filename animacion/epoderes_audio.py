# Sonido de "Los poderes del barrio" (sin voces): python3 epoderes_audio.py -> epoderes.mix.wav
src=open('epavion_audio.py').read();exec(src[:src.index('SW,TA,BU')].replace('DUR=12.6','DUR=42.4'))
SEG,TA,BU,TB=6.3,1.4,1.82,5.0;PW=BU+.42;AR=TB-.85;FI=SEG*6
def chispa(d):
    t=T(d);return noise(d,1800,9000)*(rng.random(int(d*45)+1)[(t*45).astype(int)]>.45)*np.sin(np.pi*t/d)**.5
def coro(ns,d):
    t=T(d);return sum(np.sin(2*np.pi*hz(n)*t*q+n) for n in ns for q in(.997,1,1.004))/len(ns)/3*np.sin(np.pi*t/d)**.7
def fuego(d):
    t=T(d);return noise(d,80,1200)*(.7+.3*np.sin(2*np.pi*7*t))*np.sin(np.pi*t/d)**.5
def poder(i,o):
    p=o+PW
    if i==0:
        add(s,chispa(1.9),p,.30);[add(s,thud(),p+q,.8) for q in(.45,1.0)];[add(s,ding(900+200*k),p+.5+.12*k,.14) for k in range(6)]
    if i==1:
        add(s,coro((57,64,69,73,76),2.0),p,.45);[add(s,ding(1200+130*k),p+.1*k,.10) for k in range(12)];[add(s,click(),p+.6+.16*k,.45) for k in range(8)]
    if i==2:
        add(s,fuego(2.1),p,.75);[add(s,thud(),p+q,1.0) for q in(.35,.70,1.05,1.40)];add(s,sweep(90,420,.5),p,.35)
    if i==3:
        add(s,sweep(260,1500,.5),p,.25);[add(s,sweep(1500-90*k,500,.16),p+.4+.2*k,.22) for k in range(7)];[add(s,pop(420+90*(k%4),900,.09),p+.5+.13*k,.28) for k in range(11)]
    if i==4:
        [add(s,ding(1500+170*k),p+.045*k,.12) for k in range(11)];[add(s,click(),p+.5+.17*k,.6) for k in range(8)];[add(s,thud(),p+.6+.34*k,.45) for k in range(4)]
    if i==5:
        [add(s,ding(700+(k*37)%260),p+.055*k,.10) for k in range(22)];[add(s,thud(),p+q,.95) for q in(.1,.6)];add(s,motor(1.7,60,95),p,.28);add(s,whoosh(.4,400,5000),p+.55,.8)
MU=['1-misterio.mp3','2-latino.mp3','3-persecucion.mp3','2-latino.mp3','2-latino.mp3','3-persecucion.mp3']
for i in range(6):
    o=i*SEG;add(s,pop(300,1000,.14),o+.12,.6);add(s,noise(TA,900,7000)*.025,o)
    add(s,sweep(160,1700,.7),o+TA-.72,.22);add(s,whoosh(.8,300,5000),o+TA-.75,.5);add(s,thud(),o+TA,.9);add(s,whoosh(.42,150,1400),o+TA,.7)
    add(s,thud(),o+BU,1.2);add(s,fx('trueno',1.2),o+BU,.4)
    for _ in range(20):add(s,ding(1500+2600*rng.random()),o+BU+.02+.5*rng.random(),.045)
    add(s,motor(TB-BU,70,140),o+BU,.22);add(s,whoosh(.55,300,4200),o+PW-.1,.55);add(s,thud(),o+PW+.06,.8);poder(i,o)
    for k in range(18):add(s,click(),o+AR+.03*k,.22)
    add(s,whoosh(.6,300,4500),o+AR,.6);add(s,sweep(1700,300,.28),o+TB-.32,.25);add(s,thud(),o+TB,.9);add(s,fx('resorte',.6),o+TB+.05,.22);add(s,pop(300,900,.14),o+TB+.1,.5)
    add(m,pista(MU[i],[0,4,2,8,11,7][i],TA,.65),o);add(m,pista('3-persecucion.mp3',2+(i%3)*2,TB-BU,.7),o+BU);add(m,pista('2-latino.mp3',4+i,SEG-TB,.9),o+TB)
# remates propios
add(s,chispa(.7),TB+.5,.4);add(s,pop(700,200,.3),SEG+TB+.15,.5);add(s,sweep(700,130,.5),2*SEG+TB+.1,.35)
for k in range(6):add(s,pop(500+80*(k%3),1100,.08),3*SEG+TB+.15+.16*k,.3)
for k in range(3):add(s,thud(),4*SEG+TB+.2+.22*k,.7)
add(s,acorde((60,64,67,72),1.2),5*SEG+TB+.1,.45)
# final: los siete
add(s,thud(),FI,1);add(s,thud(),FI+.3,1.3);add(s,fx('trueno',1.6),FI+.3,.5);add(s,motor(4.2,60,120),FI+.3,.18)
for k in range(7):add(s,whoosh(.4,300,4500),FI+.35+.11*k,.35);add(s,ding(880*2**([0,2,4,7,9,12,14][k]/12)),FI+.75+.11*k,.16)
add(s,acorde((57,64,69,73,76),2.4),FI+1.5,.6);add(s,thud(),FI+1.7,1.0);add(m,pista('3-persecucion.mp3',2,1.2,.7),FI+.3);add(m,pista('2-latino.mp3',4,3.1,1.1,'atempo=1.1'),FI+1.5)
x=np.tanh((s*.8+m)*1.2)*.88;f=int(.12*SR);x[-f:]*=np.linspace(1,0,f);w=wave.open('epoderes.mix.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype(np.int16).tobytes());w.close();print(DUR,len(x)/SR,np.abs(x).max())
