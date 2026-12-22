
TS=11.72;TB=E['c']-.72
def thud(g=1):
    t=T(.4);return g*(np.sin(2*np.pi*(70+90*np.exp(-t*30))*t)*np.exp(-t*11)+.5*noise(.4,200,2500)*np.exp(-t*45))
def step(f=1):
    t=T(.09);return noise(.09,300*f,2200*f)*np.exp(-t*60)+.5*np.sin(2*np.pi*150*f*t)*np.exp(-t*50)
def clang():
    t=T(1.1);return sum(np.sin(2*np.pi*f*t)*np.exp(-t*(3+i*1.5))/(i+1.3) for i,f in enumerate([212,331,547,803,1290]))+.6*noise(1.1,800,6000)*np.exp(-t*35)
music(m,.05,3.6,[(60,64,67,72),(57,60,64,69)],.04,.2)
music(m,3.7,S['b'],[(57,60,64,69),(56,59,64,68)],.03,.27)
music(m,S['c'],TS,[(57,60,64,69),(53,57,60,65),(55,59,62,67),(52,56,59,64)],.05,.145)
music(m,12.95,TB,[(57,60,64,69),(53,57,60,65)],.03,.27);music(m,TB,DUR,[(60,64,67,72)],.05,.16)
for q in(.02,.18):add(s,ding(1650),q,.16)
add(s,whoosh(.4),.9,.3);add(s,sweep(400,1100,.35),.95,.07);add(s,pop(),1.74,.3);add(s,ding(1300),1.76,.08)
add(s,whoosh(.25),2.34,.35);add(s,clang(),2.55,.42);add(s,thud(),2.55,.45);add(s,whoosh(.5),3.3,.3)
h=T(1.4);add(s,np.sin(2*np.pi*4300*h)*(np.sin(2*np.pi*14*h)>0)*(np.sin(2*np.pi*1.7*h)>-.2)*np.minimum(1,np.minimum(h/.3,(1.4-h)/.3)),3.8,.02)
add(s,whoosh(.9,150,1800),4.2,.4);add(s,whoosh(.35),5.75,.25)
d=S['b']-4.6;h=T(d);add(s,(.5*np.sin(2*np.pi*120*h)+.3*np.sin(2*np.pi*240*h)+.25*np.sin(2*np.pi*(620+40*np.sin(2*np.pi*5*h))*h)*.4)*np.minimum(1,np.minimum(h/.8,(d-h)/.1)),4.6,.07)
for i in range(9):add(s,step(.9),5.0+i*.154,.22)
add(s,pop(900,300,.1),6.42,.25);add(s,sweep(300,900,.3),7.12,.05);add(s,thud(),S['b'],.35);add(s,clang(),S['b']+.5,.08)
add(s,thud(),S['c']-.02,.75);add(s,noise(.3,300,4000)*np.exp(-T(.3)*14),S['c']-.02,.4);add(s,whoosh(.5),S['c']+.05,.4)
t=S['c']+.3;i=0
while t<TS:add(s,step(1.25),t,.2);(i%2==0) and t>9.1 and add(s,step(.7),t+.06,.16);t+=.115;i+=1
for q in(9.35,10.1,10.95):add(s,whoosh(.3,300,3500),q,.22)
h=T(.8);add(s,np.sin(2*np.pi*(170*h+38*np.sin(2*np.pi*13*h)*np.exp(-h*4)))*np.exp(-h*4.5),TS,.42)
add(s,whoosh(.5),TS+.28,.5);add(s,thud(),TS+.78,.6);add(s,clang(),TS+.8,.14)
h=T(1.1);add(s,np.sign(np.sin(2*np.pi*np.cumsum(np.where(np.sin(2*np.pi*2.6*h)>0,880,660))/SR))*np.minimum(1,np.minimum(h/.25,(1.1-h)/.25)),TS+.3,.035)
add(s,clang(),12.95,.3);add(s,whoosh(.4),14.0,.15)
for i in range(7):add(s,step(1),13.8+i*.235,.17)
add(s,pop(),TB,.4);add(s,ding(1300),TB+.02,.16);add(s,ding(1950),TB+.12,.13);add(s,sweep(400,1500,.4),TB,.07)
