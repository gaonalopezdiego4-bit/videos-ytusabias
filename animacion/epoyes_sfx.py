i0=open('epnevera_sfx.py').read();exec(i0[:i0.index("nv=W(")])  # herramientas compartidas
W=lambda k,x,d:wd(k,x,d)
def grillos(d):
    t=T(d);return np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*28*t)>0)*(np.sin(2*np.pi*1.3*t)>.1)*np.minimum(1,np.minimum(t/.1,(d-t)/.1))
def notif(f=1760):
    t=T(.16);return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*1.5*t))*np.exp(-t*26)
si=W('c','sí',.9)-.05;li=W('e','listo',1)-.05;ti=W('f','y',1.6)-.05;br=W('f','brava',2.3)-.05;vi=W('i','vieja',3)-.05;yo=W('j','¡y',.8)-.05;se=W('j','"siempre',1.5)-.05;ve=W('m','la',.7)-.05;de=W('n','después',.9)-.05;yt=W('o','¿y',.6)-.05
# dormitorio: lluvia, notificaciones y la novela
d=T(S['f']);add(s,noise(S['f'],900,7000)*.05*np.minimum(1,(S['f']-d)/.1),0,.55)
for i,q in enumerate(np.arange(.05,S['f']-.2,.62)):add(s,notif((1760,2093,1568)[i%3]),float(q),.06)
paso(0,.7,.12,.4);paso(S['c'],si,.11,.35);add(s,thud(),si+.34,.5);add(s,fxs('trueno')[:int(1.4*SR)],si+.05,.2)
add(s,pop(300,900,.14),S['e'],.3);paso(S['e'],li,.12,.25);add(s,fxs('trueno')[:int(1.6*SR)],li,.32);paso(li,S['f']-.02,.085,.45);add(s,thud(),li+.1,.4)
# corre a la tienda
paso(S['f'],ti+.4,.10,.5);add(s,whoosh(.4),S['f']-.05,.4);add(s,fxs('puerta')[:int(.5*SR)],ti-.02,.25);add(s,ding(1318),ti+.02,.10)
add(s,thud(),br+.35,.4);paso(S['g'],S['g']+.6,.13,.25);add(s,pop(300,900,.12),S['i'],.35);add(s,thud(),S['i']+.35,.35)
add(s,sweep(700,260,.4),vi,.10);add(s,thud(),vi+.36,.6);paso(S['j'],yo,.10,.45);add(s,thud(),se+.4,.55)
# la calle
add(s,grillos(DUR-S['k']),S['k'],.016);paso(S['k'],S['k']+.6,.10,.45);add(s,pop(400,1200,.12),S['k']+.6,.25)
add(s,pop(300,1000,.12),S['l'],.4);add(s,thud(),S['l']+.32,.5);paso(S['l']+.7,S['m'],.12,.3)
add(s,whoosh(.3),ve-.05,.35);add(s,sweep(900,260,.28),ve+.55,.10);add(s,thud(),ve+.85,.3);paso(de,S['o'],.24,.12)
add(s,thud(),S['o']+.25,.25)
for i,f in enumerate((1046,1318,1568)):add(s,ding(f),S['o']+.3+i*.16,.06)
add(s,pop(500,1500,.12),E['p']+.12,.4);add(s,thud(),E['p']+.4,.35);add(s,ding(1318),E['p']+.42,.12)
# música: telenovela de fondo mientras ella mira, misterio en la tienda, latina para la carrera y corte seco en el remate
p5='5-telenovela.mp3'
add(m,fund(pista(p5,.45,.45+S['f']),.02,.06),0,.42)
add(m,fund(pista('3-persecucion.mp3',2,2+S['g']-S['f']),.02,.05),S['f'],.5)
add(m,fund(pista('1-misterio.mp3',.5,.5+S['j']-S['g']),.03,.05),S['g'],.5)
add(m,fund(pista('3-persecucion.mp3',5,5+S['k']-S['j']),.02,.05),S['j'],.5)
add(m,fund(pista('1-misterio.mp3',5,5+de-S['l']),.02,.05),S['l'],.45)
add(m,fund(pista(p5,3,3+E['o']-de+.05),.1,.04),de,.5)
FL=min(13.9,DUR-E['p']);add(m,fund(pista('2-latino.mp3',0,FL),.02,.12),E['p']+.05,.6)
