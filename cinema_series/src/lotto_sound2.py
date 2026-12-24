import sys; sys.path.insert(0,'/home/claude/toonml')
from sfx import *
import json
TL=json.load(open('/home/claude/toonml/lotto/tl.json')); D=TL['D']; N=int(SR*D)+1
SHOT=[]
C=dict(SHOT); T0=[x['t0'] for x in TL['lines']]
def bus(): return np.zeros((N,2))
def add(b,x,t,g=1,pan=0):
    i=max(0,int(t*SR)); x=x[:max(0,N-i)]; b[i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2)*1.414; b[i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)*1.414
mus,fx=bus(),bus()
def brush(): t=T(.10); return hp(noise(.10),4500)*np.exp(-t*42)
def snap(): t=T(.09); return hp(noise(.09),1700)*np.exp(-t*70)+np.sin(2*np.pi*1500*t)*np.exp(-t*90)*.4
def kick(): t=T(.28); return np.sin(2*np.pi*(150*np.exp(-t*28)+48)*t)*np.exp(-t*13)
def upb(f,d=.42): t=T(d); return np.tanh(1.3*sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(4+3*k))/k for k in (1,2,3,4)))*np.minimum(1,t/.004)
def ep(ms,d=1.6): t=T(d); return sum(np.sin(2*np.pi*n(m)*t+1.3*np.sin(2*np.pi*n(m)*t)*np.exp(-t*4))*np.exp(-t*2.2) for m in ms)/len(ms)
def choir(ms,d):
    t=T(d); x=sum(np.sin(2*np.pi*n(m)*(1+dt)*t+5*dt*1e3+.02*np.sin(2*np.pi*5.2*t+m))*g for m in ms for dt in (-.004,0,.004) for g in (1/len(ms)/3,)); x+=.25*sum(np.sin(4*np.pi*n(m)*t) for m in ms)/len(ms); return x*np.minimum(1,np.minimum(t/.25,(d-t)/.4))

def groove(t0,t1,bpm,prog,vol=1,lead=True,dbl=False):
    B=60/bpm; k=0
    while t0+k*B<t1-.04:
        tt=t0+k*B; b=k%4; r,ch=prog[(k//4)%len(prog)]; w=(0,3,7,6)[b]
        add(mus,upb(n(r+w)),tt,.36*vol); b in (1,3) and add(mus,snap(),tt,.17*vol,.2); add(mus,brush(),tt,.07*vol,-.3); add(mus,brush(),tt+B*(.5 if dbl else .62),.06*vol,-.3)
        if dbl: add(mus,kick(),tt,.34*vol); add(mus,upb(n(r+w+12),.2),tt+B*.5,.22*vol)
        if lead:
            m=((ch[2]+12,ch[1]+12),(None,ch[2]+13),(ch[2]+12,None),(ch[0]+12,ch[1]+12))[b]
            for q,x in enumerate(m): x and add(mus,pluck(n(x)),tt+q*B*(.5 if dbl else .62),.15*vol,.25)
        k+=1
def scr(d,sp=22): t=T(d); return hp(lp(noise(d),6500),2200)*np.abs(np.sin(2*np.pi*sp*t))**2*np.minimum(1,np.minimum(t/.02,(d-t)/.03))
def bub(f=300): t=T(.12); return np.sin(2*np.pi*(f*t+1500*t*t))*np.sin(np.pi*t/.12)
def creak(d,f=200): t=T(d); x=np.sin(2*np.pi*np.cumsum(f+110*np.sin(2*np.pi*1.7*t)+40*np.sign(np.sin(2*np.pi*29*t)))/SR)*(.5+.5*np.sign(np.sin(2*np.pi*(22+16*t)*t))); return lp(x,1700)*np.sin(np.pi*t/d)


def organ(ms,d,g=1):
    t=T(d); x=sum(sum(np.sin(2*np.pi*n(m)*h*t+h)*w for h,w in ((.5,.5),(1,1),(2,.55),(3,.25),(4,.3),(6,.12))) for m in ms)/len(ms); return x*(1+.05*np.sin(2*np.pi*6*t))*np.minimum(1,np.minimum(t/.05,(d-t)/.18))*g
def gasp(): t=T(.42); return hp(lp(noise(.42),4200),700)*np.sin(np.pi*(t/.42)**.6)**2
def cricket(): t=T(.34); return np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*28*t)>0)*np.sin(np.pi*t/.34)
def shim(d=1.2): t=T(d); return sum(np.sin(2*np.pi*n(m)*t+q)*np.exp(-t*(2+q*.6)) for q,m in enumerate((88,92,95,100,104)))/4*np.minimum(1,t/.01)
def ching(): return np.concatenate([hp(noise(.03),3000)*np.exp(-T(.03)*90)*.9,bell(n(103),.9)*.8+bell(n(108),.9)*.5])
def box(m,d=.9): t=T(d); return (np.sin(2*np.pi*n(m)*t)+.35*np.sin(2*np.pi*n(m)*3.01*t)*np.exp(-t*9))*np.exp(-t*4.2)
def scratch(d=.36): t=T(d); f=np.concatenate([np.linspace(300,2600,len(t)//2),np.linspace(2600,180,len(t)-len(t)//2)]); return (np.sin(2*np.pi*np.cumsum(f)/SR)*.5+hp(noise(d),1500)*.6)*np.sin(np.pi*t/d)
def engine(d,up=1): t=T(d); f=58+70*up*(t/d)**1.6; p=2*np.pi*np.cumsum(f)/SR; return lp(np.sign(np.sin(p))*.5+np.sin(2*p)*.4+noise(d)[:len(t)]*.12,700)
def crowd(d): t=T(d); return lp(hp(noise(d),500),3800)*(.6+.4*np.sin(2*np.pi*7*t+np.sin(9*t)))*np.sin(np.pi*np.minimum(1,t/d))**.6
def chord(ms,t0,d,g=.05): [ (add(mus,brass(n(m),d),t0,g),add(mus,organ((m+12,),d),t0,g*.5)) for m in ms]
MAJ=[(48,(64,67,71)),(45,(64,67,72)),(41,(65,69,72)),(43,(65,71,74))]; SLY=[(45,(60,64,67)),(41,(60,65,68)),(38,(60,65,69)),(40,(59,64,68))]
def thud(g=1): t=T(.22); return np.sin(2*np.pi*(95*np.exp(-t*18)+45)*t)*np.exp(-t*15)*g+hp(noise(.22),2500)*np.exp(-t*90)*.25
# 1 jackpot
for q,(ms,d) in enumerate((((60,64,67,72),.26),((62,65,69,74),.22),((64,67,71,76),.9))): chord(ms,(0.02,.30,.55)[q],d,.05)
for q in range(14): add(mus,snap(),.02+q*.105,.10+.05*(q%4==0),.2); q%2==0 and add(mus,kick(),.02+q*.105,.30)
add(fx,crowd(1.9),.0,.12)
for i in range(5): add(fx,pop(520+90*i),.70+i*.07,.26,-.5+i*.25); add(fx,bell(n(84+2*i),.5),.72+i*.07,.10)
add(fx,ching(),1.02,.22); add(fx,shim(.9),1.36,.16)
for q in range(9): add(fx,bell(n(98+(q%2)*2),.22),1.92+q*.072,.10*(1-q*.07),np.sin(q))
add(fx,slide(500,1500,.30),1.90,.10); add(fx,slide(1500,420,.34),2.22,.09)
for i,m in enumerate((76,79,84,83,79)): add(mus,box(m),2.64+i*.18,.22,.2)
add(mus,ep((60,64,67),1.0),2.64,.20); add(fx,bell(n(107),.5),2.92,.10)
# 2 ten years
groove(3.56,5.40,126,MAJ,.95)
for k0,(t0_,nn,dd) in enumerate(((3.56,4,.96),(4.52,5,.86))):
    for q in range(nn): add(fx,thud(1.0),t0_+q*dd/nn*.92+.08,.62); add(fx,hp(noise(.05),1800)*np.exp(-T(.05)*60),t0_+q*dd/nn*.92+.07,.34,(-1)**q*.4)
add(mus,choir((60,64,67,71),1.2),5.38,.22); add(mus,ep((48,60,64,67,71),1.4),5.38,.30); [add(mus,box(m),5.44+i*.13,.16,.3) for i,m in enumerate((79,83,86,91))]; add(fx,pop(900),5.86,.12)
# 3 he said nothing
for i,m in enumerate((45,48,51,52)): add(mus,upb(n(m-12)),6.54+i*.30,.36); add(mus,pluck(n(m+24)),6.68+i*.30,.14,.3)
for q in range(4): add(fx,tick(),6.56+q*.22,.16)
add(fx,slide(700,500,.22,.05),7.20,.08)
# 4 the office: cool walking bass, every gift rings a till
groove(7.94,12.70,122,SLY,1.0)
for t_ in (10.36,11.64): add(fx,slam(),t_,.55); add(fx,ching(),t_+.05,.26)
for t_ in (10.10,11.34,13.32): add(fx,lp(noise(.24),2600)*np.sin(np.pi*T(.24)/.24),t_+.06,.24)
add(mus,drone(.55,45),12.74,.30); add(fx,slide(620,300,.42,.05),12.86,.10)     # dog
add(fx,thud(1.2),13.47,.8); [add(fx,creak(.06,700),13.52+q*.09,.10) for q in range(3)]; add(fx,lp(noise(.3),2600)*np.sin(np.pi*T(.3)/.3),13.78,.3); add(fx,slam(),14.09,.6); add(fx,ching(),14.12,.24)
for i,m in enumerate((69,68,67,65)): add(mus,brass(n(m-12),.16+.1*(i==3)),14.20+i*.115,.09)
add(fx,scr(.38,26),14.70,.30); add(fx,pop(1000),15.09,.22); add(fx,bell(n(96),.6),15.10,.14); add(mus,organ((40,52),.75),14.70,.10); t=T(.72); add(mus,lp(noise(.72),5000)*(t/.72)**2*(np.sin(2*np.pi*22*t)>0),14.76,.16)
# 5 he shouts it
Y=15.50
chord((60,64,67,72,76),Y+.03,.40,.055); chord((65,69,72,77),Y+.45,.26,.028); chord((67,71,74,79),Y+.72,.62,.035)
for q in range(11): add(mus,kick(),Y+q*.122,.36 if q%2==0 else 0); add(mus,snap(),Y+.06+q*.122,.13)
add(fx,slam(),Y+.02,.9); add(fx,crowd(1.35),Y+.05,.09); add(fx,boom(.8,110),Y+.02,.40)
for q in range(8): add(fx,pop(480+70*q),Y+.12+q*.05,.10,(-1)**q*.6)
B=16.90; mus[int(B*SR):int(18.2*SR)]=0; fx[int(B*SR):int(17.05*SR)]*=.0; add(fx,scratch(),B-.03,.42)
for q in range(4): add(fx,tick(),17.36+q*.30,.24,-.5 if q%2 else .5)
# 6 the date
add(fx,lp(noise(.2),2600)*np.sin(np.pi*T(.2)/.2),18.34,.3); add(mus,ep((33,45,52,56),2.4),18.36,.42); add(mus,upb(n(33),1.0),18.36,.5); add(fx,scr(.24,20),18.68,.28); add(fx,slam(),18.94,.4)
F0=19.28; add(mus,drone(.9,36),F0,.8); t=T(.86); add(fx,(hp(noise(.86),2500)*.35+np.sin(2*np.pi*np.cumsum(1200*(.16**(t/.86)))/SR)*.4)*np.sin(np.pi*t/.86),F0,.20); [add(fx,heartb(),F0+.06+q*.34,1.0) for q in range(3)]
# 7 gold
add(mus,choir((57,61,64,69),1.5),20.16,.18); add(mus,ep((57,61,64,68),1.6),20.16,.26); add(fx,shim(1.3),20.42,.30); add(fx,creak(.18,420),20.20,.10); add(fx,shim(1.0),21.08,.15)
# 8 the line that hurts
for i,(t_,ms) in enumerate(((21.58,(57,60,64,67)),(22.42,(53,60,64,69)),(23.10,(52,59,62,68)))): add(mus,ep(ms,1.7),t_,.36)
for i,m in enumerate((84,83,79,76,81,79)): add(mus,box(m,1.2),21.62+i*.24,.20,.25)
add(mus,choir((65,69,72,76),.8),22.42,.20); add(fx,crowd(.6),22.44,.05); add(fx,pop(620),22.50,.12)
mus[int(23.12*SR):int(23.80*SR)]*=.35; add(fx,slide(700,120,.62,.02),23.18,.15); add(fx,thud(1.3),23.70,.7)
# 9 the lawyer
for i,(b_,ms) in enumerate(((41,(60,64,67,69)),(46,(62,65,68,72)),(39,(58,62,65,67)))): add(mus,ep(ms,.9),23.84+i*.54,.28); [add(mus,upb(n(b_+w)),23.84+i*.54+j*.27,.38) for j,w in enumerate((0,7))]; [add(mus,brush(),23.84+i*.54+j*.135,.09) for j in range(4)]
for i,m in enumerate((72,74,76,79,76)): add(mus,brass(n(m-12),.30),23.9+i*.27,.055,.2)
add(fx,lp(hp(noise(.3),2000),7000)*np.sin(np.pi*T(.3)/.3),24.24,.14); add(fx,bell(n(100),.9),24.86,.22); add(fx,slide(380,900,.16),24.80,.08)
# 10 drive away
groove(25.46,D-.42,138,MAJ,1.05,True,True)
add(fx,engine(.95,.4),25.40,.26,-.4); add(fx,engine(1.3,1.6),26.22,.34,.3); add(fx,creak(.32,900),26.24,.12); add(fx,lp(noise(1.1),1400)*np.sin(np.pi*T(1.1)/1.1)**2,26.5,.30,.4)
for t_ in (25.87,26.07): add(fx,pop(700),t_,.24); add(fx,thud(),t_,.4)
add(fx,ching(),25.90,.18); add(mus,ep((48,60,64,67,71),.6),D-.44,.4); add(fx,bell(n(96),.4),D-.44,.2)
# ---- every cut and move
from kit import EDL as _E
import lotto
EDL=lotto.EDL_
def thud(g=1): t=T(.22); return np.sin(2*np.pi*(95*np.exp(-t*18)+45)*t)*np.exp(-t*15)*g+hp(noise(.22),2500)*np.exp(-t*90)*.25
def swsh(d=.24): t=T(d); f=np.sin(np.pi*t/d)**2; return (hp(lp(noise(d),7500),700)*f+lp(noise(d),900)*f*.8)
def riser(d): t=T(d); return (hp(noise(d),1500)*.5+np.sin(2*np.pi*np.cumsum(180*(6**(t/d)))/SR)*.35)*(t/d)**2.2
for q,e in enumerate(EDL):
    t_,nm,A_,B__,m_,tr_,_=e
    if tr_ in('whipl','whipr','up'):
        x=swsh(); u=np.linspace(-.8,.8,len(x))*(1 if tr_=='whipr' else -1); i=int((t_-.12)*SR); fx[i:i+len(x),0]+=x*np.sqrt((1-u)/2)*.52; fx[i:i+len(x),1]+=x*np.sqrt((1+u)/2)*.52
    if tr_=='zoom': add(fx,whoosh(.26,5200),t_-.14,.42); add(fx,thud(),t_,.45)
    if m_=='c' : add(fx,whoosh(.16,6500),t_-.03,.26); add(fx,thud(),t_+.09,.55)
    if tr_=='cut' and t_>0 and nm not in('dogs','dogsad','baby','fall','sign'): add(fx,thud(),t_,.30)
for t0_,t1_,g_ in ((15.72,16.15,.50),(20.52,21.24,.45)):
    i0_,i1_=int(t0_*SR),int(t1_*SR); w_=1-(1-g_)*np.minimum(1,np.minimum(np.arange(i1_-i0_),np.arange(i1_-i0_)[::-1])/(.05*SR)); mus[i0_:i1_]*=w_[:,None]; fx[i0_:i1_]*=w_[:,None]
# ---- mix: duck the music under the voice
v=np.load('/home/claude/toonml/lotto/voice.npy'); v=np.pad(v,(0,max(0,N-len(v))))[:N]
V=np.fft.rfft(v); w=np.fft.rfftfreq(N,1/SR); V*=1/(1+(75/np.maximum(w,1))**4); V*=1+.35*np.exp(-((w-3300)/1500)**2); v=np.fft.irfft(V,N); v/=np.abs(v).max(); v=np.tanh(1.5*v)/np.tanh(1.5)
e=np.convolve(np.abs(v),np.ones(4800)/4800,'same'); e=np.clip(e/.10,0,1); duck=1-.60*e
k=np.exp(-T(.3)*18)*rng.normal(0,1,int(SR*.3))*.018
for c in (0,1): fx[:,c]+=np.convolve(fx[:,c],k)[:N]*.5
import vfx; vs=vfx.treat(v,SR,'lotto')
out=mus*.74*duck[:,None]+fx*.78*(1-.50*e)[:,None]+vs*.92; out=np.tanh(out*.95); f=int(.05*SR); out[-f:]*=np.linspace(1,0,f)[:,None]; out/=np.abs(out).max()/.9
w=wave.open('/home/claude/toonml/lotto/mix.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype('<i2').tobytes()); w.close()
r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9); sp=e>.6; print('voice vs bed while speaking dB',r(v[sp]*.92)-r((mus*.74*duck[:,None]+fx*.78*(1-.50*e)[:,None])[sp].mean(1)))
