h=T(DUR-S['q']);add(s,(.5*np.sin(2*np.pi*120*h)+.3*np.sin(2*np.pi*240*h)+.1*noise(DUR-S['q'],200,900))*np.minimum(1,h/.4),S['q'],.05)
music(m,0,DUR-.3,[(57,60,64,69),(53,57,60,65),(60,64,67,72),(55,59,62,67)],.03,.25)
add(s,whoosh(.6,200,2500),S['p']+.75,.35);add(s,noise(.08,300,3000)*np.exp(-T(.08)*40),S['p']+.7,.5)
for k in 'qrsuv':add(s,whoosh(.4),S[k]-.3,.2)
add(s,pop(),S['q']+.7,.25);add(s,sweep(200,1200,.8),S['q']+2.2,.08)
for i in range(7):add(s,ding(1200+i*130),S['r']+3.2+i*.4,.035)
add(s,pop(),S['u']+.5,.25);add(s,ding(1500),S['u']+3.4,.08);add(s,ding(900),S['u']+5.2,.08)
t=S['v']
while t<E['v']:add(s,sweep(300,500,.16),t,.04);add(s,sweep(500,300,.16),t+.28,.04);t+=.56
for q in rng.uniform(S['w'],DUR-.3,45):add(s,pop(500,1400,.05),q,rng.uniform(.03,.1))
add(s,sweep(150,900,2.4),S['w']+.6,.07)
