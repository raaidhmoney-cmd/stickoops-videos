MG,FG=.56,.62
QUIET=('mouthful','turn','bback','clk','broke'); DIPS=((8.9,11.0,.75),(16.5,17.3,.8))
def squirt(): t=T(.22); return lp(hp(noise(.22),300),2200)*np.sin(np.pi*t/.22)*(1+.6*np.sin(2*np.pi*38*t))
def munch(): return np.concatenate([hp(noise(.05),900)*np.exp(-T(.05)*50),np.zeros(int(.06*SR)),lp(noise(.08),1800)*np.exp(-T(.08)*30)])
def rustle(d=.2): t=T(d); return hp(noise(d),3500)*np.abs(np.sin(2*np.pi*13*t))*np.sin(np.pi*t/d)
# night
for q in range(6): add(fx,cricket(),.05+q*.55,.045,(-1)**q*.6)
add(mus,ep((45,57,60,64),2.4),0,.30); [add(mus,box(m,1.2),.1+i*.22,.13,.3) for i,m in enumerate((76,72,69,72))]; add(fx,pop(900),.46,.22); add(fx,slide(300,900,.10),.46,.10)
for q in range(3): add(fx,beep(1250,.09),1.08+q*.16,.10)
add(fx,slam(),1.06,.45); add(fx,rustle(.4),2.0,.25); add(fx,creak(.45,170),2.74,.12)
for i,m in enumerate((57,60,59,62,61,64)): add(mus,pluck(n(m)),2.66+i*.125,.30,(-1)**i*.3)
# she comes back
for i,(m,d) in enumerate(((69,.34),(72,.22),(71,.22),(67,.6))): add(mus,brass(n(m-12),d),3.50+i*.30,.075,.2)
add(mus,ep((41,57,60,64,67),2.2),3.46,.34); add(mus,upb(n(41),.9),3.46,.4); add(fx,lp(noise(.5),1200)*np.sin(np.pi*T(.5)/.5)**2,3.55,.16); add(fx,lp(noise(.5),1200)*np.sin(np.pi*T(.5)/.5)**2,4.25,.14); add(fx,bell(n(100),.8),4.98,.16)
# he follows
groove(5.86,7.95,132,SLY,1.05)
for q in range(4): add(fx,rustle(.18),6.0+q*.33,.22,(-1)**q*.4); add(fx,tick(),6.1+q*.33,.14)
add(mus,drone(.9,40),7.98,.7); [add(mus,brass(n(m),.35),8.04,.06) for m in (57,63,69)]; add(fx,heartb(),8.45,1.0)
# behind the blind: far too smooth
for i,(b_,ms) in enumerate(((41,(60,64,67,69)),(46,(62,65,68,72)),(39,(58,62,65,67)),(44,(60,63,67,70)))):
    x=8.88+i*.87; add(mus,ep(ms,1.2),x,.30); add(mus,upb(n(b_),.6),x,.42); add(mus,upb(n(b_+7),.3),x+.43,.32); [add(mus,brush(),x+j*.2175,.09,-.3) for j in range(4)]; add(mus,snap(),x+.435,.12)
for i,m in enumerate((72,74,77,76,74,72,70)): add(mus,brass(n(m-12),.34),9.0+i*.46,.05,.25)
for t_ in (11.34,11.62,11.90,12.14): add(fx,squirt(),t_,.36,.2)
[add(mus,brass(n(m),.85),12.40,.05) for m in (52,58,61,64,70)]; add(fx,slam(),12.38,.7); add(fx,slide(900,260,.5,.04),12.45,.12); [add(fx,rustle(.12),12.6+q*.14,.16) for q in range(4)]
# rage
add(fx,kettle(.98),13.36,.20); add(mus,drone(1.0,36),13.36,.9); t=T(.96); add(mus,lp(noise(.96),4500)*(t/.96)**2*(np.sin(2*np.pi*20*t)>0),13.38,.20)
for q in range(5): add(fx,heartb(),13.4+q*.19,.8)
add(fx,whoosh(.16,6500),14.40,.5); add(fx,slam(),14.55,1.0); add(fx,boom(1.0,100),14.55,.6); add(fx,lp(noise(.5),2600)*np.exp(-T(.5)*7),14.58,.35)
chord((52,58,61,64),14.96,.55,.05); add(mus,upb(n(28),.8),14.96,.5)
mus[int(15.98*SR):int(17.24*SR)]=0; add(fx,scratch(.30),15.95,.34); add(fx,cricket(),16.14,.05,-.4)
for t_ in (16.46,17.02,17.20): add(fx,munch(),t_,.30)
for q in range(9): add(fx,pop(700+45*q),17.32+q*.055,.12,-.5+q*.12)
add(fx,bell(n(98),.6),17.80,.12)
# heartbroken, over a burger
for i,(m,d) in enumerate(((64,.4),(65,.2),(64,.2),(60,.45),(59,.5))): add(mus,brass(n(m),d,),18.0+i*.27,.07,-.2)
add(mus,ep((45,57,60,64),1.6),17.98,.38); add(fx,creak(.24,500),18.34,.10)
add(fx,bell(n(88),.8),19.78,.22); add(fx,bell(n(84),.9),19.92,.22); [add(mus,pluck(n(m)),19.80+i*.08,.3,.3) for i,m in enumerate((60,64,67,72,76))]
add(mus,drone(.40,36),20.28,.9); add(fx,creak(.34,140),20.30,.16)
chord((60,64,67,72,76),20.66,.62,.045); add(fx,shim(1.0),20.68,.20)
mus[int(21.40*SR):int(21.96*SR)]=0; add(fx,bub(240),21.60,.40); add(fx,tick(),21.46,.2); add(fx,tick(),21.76,.2)
groove(22.0,D-.42,132,SLY,1.1); add(fx,pop(700),22.17,.24); [add(fx,tick(),22.75+q*.07,.20,q*.07) for q in range(10)]; add(mus,ep((45,57,60,64,67),.6),D-.44,.4); add(fx,bell(n(93),.4),D-.44,.2)
