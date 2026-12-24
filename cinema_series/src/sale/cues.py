MG,FG=.66,.72
QUIET=('me','reads','slap'); DIPS=((12.78,13.2,.5),(10.5,12.5,.75),(20.4,21.3,.5))
def kb(): t=T(.03); return hp(noise(.03),1800)*np.exp(-t*110)
def note(m): return bell(n(m),.35)
def hum(d,f=2.0): t=T(d); return lp(np.sign(np.sin(2*np.pi*150*t)),900)*(np.sin(2*np.pi*f*t)>0)
def camera(): return np.concatenate([hp(noise(.03),2200)*np.exp(-T(.03)*70),np.zeros(int(.05*SR)),hp(noise(.05),1600)*np.exp(-T(.05)*50)])
def snore(d=.7): t=T(d); return lp(np.sign(np.sin(2*np.pi*52*t))*.6+noise(d)*.5,480)*np.sin(np.pi*t/d)
# listed
groove(0,3.18,124,MAJ,1.05)
add(fx,whoosh(.2,5000),.12,.35); add(fx,thud(1.4),.30,.95); add(fx,hp(noise(.08),1400)*np.exp(-T(.08)*40),.30,.6); add(fx,slide(900,400,.2,.05),.34,.12)
add(fx,camera(),1.09,.55); add(fx,pop(800),1.44,.2); add(fx,ching(),2.42,.26)
# the product tour: elevator music
for i in range(6):
    x=3.22+i*.52; ms=((60,64,69),(62,65,69))[i%2]; add(mus,ep(ms,.7),x,.24); add(mus,upb(n((41,43)[i%2]),.4),x,.38); add(mus,brush(),x+.26,.10); add(mus,box((76,79,81,79,77,74)[i],.6),x+.13,.12,.3)
add(fx,slam(),3.26,.4); add(fx,scr(.4,9),3.36,.13); add(fx,slam(),4.06,.5); add(fx,snore(.62),4.12,.95); add(fx,boom(.6,70),4.12,.3)
for q in range(11): add(fx,tick(),4.92+q*.09,.20,(-1)**q*.4)
add(fx,slide(700,90,.55),5.22,.16); add(fx,hum(.18,30),5.84,.14); add(fx,snore(.5),5.96,.4)
# bids
for q in range(5): add(fx,note(84+q*2),6.64+q*.17,.24,(-1)**q*.4); add(fx,hum(.09,40),6.64+q*.17,.20)
t=T(1.2); add(mus,lp(noise(1.2),4500)*(t/1.2)**2*(np.sin(2*np.pi*18*t)>0),6.66,.13)
def roll(t0,d,g=.16): [add(fx,tick(),t0+d*(q/22)**1.4,g,(-1)**q*.3) for q in range(22)]
roll(7.96,.40); add(fx,ching(),8.38,.20); add(mus,ep((48,60,64),1.0),7.94,.26); mus[int(9.10*SR):int(9.16*SR)]=0
for i,m in enumerate((67,69,67,64)): add(mus,box(m+12,.8),9.20+i*.26,.18,.2)
add(mus,ep((41,57,60,65),1.2),9.16,.26); [add(fx,kb(),9.24+q*.13,.4) for q in range(8)]
groove(10.44,12.70,138,MAJ,1.15,True,True); roll(10.46,.42); add(fx,ching(),10.88,.24); add(fx,slide(500,1200,.16),11.10,.10); roll(11.58,.42); add(fx,ching(),12.0,.28)
for i,(m,d) in enumerate(((60,.2),(63,.2),(65,.2),(67,.7))): add(mus,brass(n(m),d),12.84+i*.24,.055,.2)
add(mus,ep((41,57,60,64),1.5),12.76,.28); add(fx,bell(n(100),.8),13.50,.18); [add(fx,kb(),14.05+q*.07,.34,-.6) for q in range(4)]
roll(14.42,.45,.22); t=T(.95); add(mus,(lp(noise(.95),5000)*.6+np.sin(2*np.pi*np.cumsum(260*(4**(t/.95)))/SR)*.35)*(t/.95)**2,14.52,.26); add(fx,ching(),14.90,.3); add(fx,crowd(.6),15.0,.12)
add(fx,slam(),15.62,1.0); add(fx,boom(.8,110),15.62,.45); chord((60,64,67,72,76),15.64,.66,.05); add(fx,crowd(.8),15.64,.14); add(fx,ching(),15.72,.26)
# getting ready for her
for i,(b_,ms) in enumerate(((41,(60,64,67,69)),(46,(62,65,68,72)),(39,(58,62,65,67)))): add(mus,ep(ms,.8),16.46+i*.54,.28); [add(mus,upb(n(b_+w)),16.46+i*.54+j*.27,.38) for j,w in enumerate((0,7))]; [add(mus,brush(),16.46+i*.54+j*.135,.09) for j in range(4)]
add(fx,bell(n(98),.7),17.10,.14); add(mus,drone(1.0,42),18.14,.4); add(mus,pluck(n(57)),18.2,.3); add(mus,pluck(n(56)),18.75,.3); add(fx,slam(),19.20,.5); [add(mus,brass(n(m),.7),19.22,.045) for m in (53,57,60,63)]
mus[int(20.0*SR):int(21.34*SR)]=0; add(fx,cricket(),20.08,.055); add(fx,tick(),20.40,.18); add(fx,slide(500,240,.4),21.0,.05)
for q in range(3): add(fx,camera(),21.40+q*.247,.4); add(fx,note(88+q*3),21.44+q*.247,.24); add(mus,upb(n(33+q*2),.22),21.40+q*.247,.5)
groove(22.14,D-.42,138,MAJ,1.15,True,True); add(fx,ching(),22.34,.24); add(fx,bell(n(103),.6),22.40,.14); add(fx,thud(1.5),23.18,.9); add(fx,thud(1.0),23.42,.5)
add(fx,pop(700),23.52,.24); [add(fx,pop(320+30*(q%2)),23.6+q*.24,.06,-.6+q*.2) for q in range(7)]; add(mus,ep((48,60,64,67,71),.6),D-.44,.4); add(fx,bell(n(96),.4),D-.44,.2)
