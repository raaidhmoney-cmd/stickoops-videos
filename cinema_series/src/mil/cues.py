MG,FG=.74,.80
QUIET=('tw0','tw1','andmike','soul','gulp'); DIPS=((15.3,15.9,.7),(19.0,20.4,.75))
def paper(): t=T(.07); return hp(noise(.07),2600)*np.exp(-t*34)
def slurp(d=.4): t=T(d); return lp(hp(noise(d),700),2600)*np.sin(np.pi*t/d)*(1+.5*np.sin(2*np.pi*30*t))
def bigbell(m,d=2): return bell(n(m),d)+.5*bell(n(m+7),d)
# a deal in a bar: noir bass
groove(0,2.34,112,SLY,1.1)
for q in range(5): add(fx,paper(),.10+q*.09,.26)
for q in range(8): add(fx,paper(),.70+q*.062,.24,(-1)**q*.3)
add(fx,lp(noise(.2),2600)*np.sin(np.pi*T(.2)/.2),1.18,.3)
for t_ in (1.58,1.78): add(fx,boom(1.0,80),t_,.55); add(fx,hp(noise(.12),2000)*np.exp(-T(.12)*24),t_,.35)
[add(mus,organ((m,),.7),1.56,.10) for m in (45,51,57,63)]; add(fx,bub(230),2.50,.36); add(mus,drone(.4,38),2.36,.6)
# life with her
groove(2.80,4.72,128,MAJ,.95); add(fx,slide(420,300,.2,.05),2.95,.09); add(fx,creak(.3,150),3.1,.12)
for q in range(2): t=T(.42); add(fx,lp(np.sign(np.sin(2*np.pi*46*t))*.5+noise(.42)*.5,420)*np.sin(np.pi*t/.42),3.82+q*.46,.42)
# first date
for i,(b_,ms) in enumerate(((48,(64,67,72)),(43,(62,67,71)))): add(mus,upb(n(b_)),4.78+i*.48,.4); [add(mus,pluck(n(m)),4.90+i*.48+j*.09,.2,.3) for j,m in enumerate(ms)]
for q in range(9): add(fx,slide(700+90*(q%3),520+70*(q%2),.07),4.84+q*.095,.11,.4)
mus[int(5.70*SR):int(6.80*SR)]=0; add(fx,slurp(.18),5.72,.4); add(fx,thud(1.2),5.74,.6); add(fx,cricket(),6.05,.05); add(fx,cricket(),6.42,.05); add(fx,bell(n(74),.8),6.62,.10)
# second date: disco
B=60/124
for q in range(int(2.1/(B/2))):
    x=6.86+q*B/2; 
    if q%2==0: add(mus,kick(),x,.55)
    else: add(mus,brush(),x,.16,.2)
    add(mus,upb(n(33+(0,12,0,12,3,15,5,17)[q%8]),.2),x,.40)
    if q%4==2: add(mus,snap(),x,.24)
for i,ms in enumerate(((57,60,64,67),(55,60,62,65))): add(mus,ep(ms,1.0),6.86+i*4*B/2*2,.24); chord((69+(i*-2),72,76),7.10+i*1.0,.12,.05)
add(fx,bell(n(103),.9),8.20,.24); add(fx,slide(400,900,.2),7.9,.08)
# third date
mus[int(8.94*SR):int(9.02*SR)]=0; add(fx,creak(.18,500),9.08,.16); add(fx,shim(1.2),9.18,.32); add(mus,choir((60,64,67,72),1.0),9.02,.24); add(fx,slam(),8.98,.3)
for i,(ms,d) in enumerate((((60,64,67,72),.20),((60,64,67,72),.10),((60,64,67,72),.10),((60,65,69,72),.60))): add(mus,organ(ms,d+.08),(9.97,10.18,10.29,10.40)[i],.34); [add(mus,brass(n(m),d),(9.97,10.18,10.29,10.40)[i],.045) for m in ms]
for q in range(3): add(fx,bigbell(76-(q%2)*5,1.6),9.98+q*.34,.14,(-1)**q*.4)
for q in range(4): add(fx,lp(np.sin(2*np.pi*np.cumsum(620-180*T(.3)/.3)/SR),2500)*np.sin(np.pi*T(.3)/.3),10.98+q*.24,.11); add(fx,bub(420),11.05+q*.24,.14)
add(mus,ep((45,57,60,64),1.0),10.96,.30)
groove(11.96,13.16,140,MAJ,1.15,True,True); add(fx,crowd(1.1),11.96,.10); [add(fx,pop(500+80*q),12.0+q*.07,.10) for q in range(6)]; add(fx,scratch(.22),13.12,.22)
for i,m in enumerate((60,62,64,65,67)): add(mus,pluck(n(m)),13.30+i*.31,.24,.2)
add(fx,bell(n(100),.7),13.98,.12); t=T(.66); add(mus,lp(noise(.66),4500)*(t/.66)**2*(np.sin(2*np.pi*21*t)>0),14.62,.16)
[add(mus,brass(n(m),.62),15.32,.05) for m in (50,56,59,62,65)]; add(fx,slam(),15.30,1.0); add(fx,boom(.9,100),15.30,.5); [add(fx,thud(1.0),15.5+q*.11,.5,(-1)**q*.4) for q in range(4)]
for i,(m,d) in enumerate(((60,.26),(63,.22),(65,.5))): add(mus,brass(n(m),d),16.26+i*.24,.06,.2)
add(mus,drone(.8,36),16.86,.9); [add(fx,heartb(),16.9+q*.38,.9) for q in range(2)]; add(fx,tick(),17.40,.2)
add(mus,ep((53,57,60,64),1.2),17.72,.26); [add(mus,box(m,1.0),17.76+i*.2,.15,.3) for i,m in enumerate((72,76,79))]; add(mus,drone(.6,40),18.36,.5); add(fx,creak(.3,120),18.44,.12)
for q in range(4): add(fx,beep(880,.07),18.98+q*.19,.09); add(fx,heartb(),19.0+q*.19,.5)
chord((60,64,67,72,76),19.76,.70,.05); add(fx,crowd(.7),19.76,.12); add(fx,slam(),19.74,.7); [add(mus,box(m,.8),19.80+i*.10,.18,.3) for i,m in enumerate((84,88,91,96))]
add(mus,choir((64,68,71,76),.95),20.52,.34); add(fx,slide(300,1300,.7,.03),20.62,.12); add(fx,shim(1.0),20.7,.12)
add(fx,slide(900,180,.24),21.40,.16); add(fx,slam(),21.66,1.0); add(fx,thud(1.1),21.80,.5)
for i,(m,d) in enumerate(((67,.14),(66,.14),(65,.14),(64,.5))): add(mus,brass(n(m-12),d),21.86+i*.15,.08)
add(fx,pop(700),21.70,.2); add(mus,ep((48,60,64,67),.4),D-.34,.35)
