import sys; sys.path.insert(0,'/home/claude/toonml')
from sfx import *
import json
TL=json.load(open('/home/claude/toonml/sale/tl.json')); D=TL['D']; N=int(SR*D)+1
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
def kettle(d): t=T(d); f=900+1700*(t/d)**1.4; return (np.sin(2*np.pi*np.cumsum(f)/SR)+.3*lp(noise(d),7000))*(t/d)**1.5*np.minimum(1,(d-t)/.02)

MG,FG=.66,.72
QUIET=(); DIPS=()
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
# ---- every cut and move
from kit import EDL as _E
import salefilm as F_
EDL=F_.EDL_
def thud(g=1): t=T(.22); return np.sin(2*np.pi*(95*np.exp(-t*18)+45)*t)*np.exp(-t*15)*g+hp(noise(.22),2500)*np.exp(-t*90)*.25
def swsh(d=.24): t=T(d); f=np.sin(np.pi*t/d)**2; return (hp(lp(noise(d),7500),700)*f+lp(noise(d),900)*f*.8)
def riser(d): t=T(d); return (hp(noise(d),1500)*.5+np.sin(2*np.pi*np.cumsum(180*(6**(t/d)))/SR)*.35)*(t/d)**2.2
for q,e in enumerate(EDL):
    t_,nm,A_,B__,m_,tr_,_=e
    if tr_ in('whipl','whipr','up'):
        x=swsh(); u=np.linspace(-.8,.8,len(x))*(1 if tr_=='whipr' else -1); i=int((t_-.12)*SR); fx[i:i+len(x),0]+=x*np.sqrt((1-u)/2)*.52; fx[i:i+len(x),1]+=x*np.sqrt((1+u)/2)*.52
    if tr_=='zoom': add(fx,whoosh(.26,5200),t_-.14,.42); add(fx,thud(),t_,.45)
    if m_=='c' : add(fx,whoosh(.16,6500),t_-.03,.26); add(fx,thud(),t_+.09,.55)
    if tr_=='cut' and t_>0 and nm not in QUIET: add(fx,thud(),t_,.30)
for t0_,t1_,g_ in DIPS:
    i0_,i1_=int(t0_*SR),int(t1_*SR); w_=1-(1-g_)*np.minimum(1,np.minimum(np.arange(i1_-i0_),np.arange(i1_-i0_)[::-1])/(.05*SR)); mus[i0_:i1_]*=w_[:,None]; fx[i0_:i1_]*=w_[:,None]
# ---- mix: duck the music under the voice
v=np.load('/home/claude/toonml/sale/voice.npy'); v=np.pad(v,(0,max(0,N-len(v))))[:N]
V=np.fft.rfft(v); w=np.fft.rfftfreq(N,1/SR); V*=1/(1+(75/np.maximum(w,1))**4); V*=1+.35*np.exp(-((w-3300)/1500)**2); v=np.fft.irfft(V,N); v/=np.abs(v).max(); v=np.tanh(1.5*v)/np.tanh(1.5)
e=np.convolve(np.abs(v),np.ones(4800)/4800,'same'); e=np.clip(e/.10,0,1); duck=1-.60*e
k=np.exp(-T(.3)*18)*rng.normal(0,1,int(SR*.3))*.018
for c in (0,1): fx[:,c]+=np.convolve(fx[:,c],k)[:N]*.5
import vfx; vs=vfx.treat(v,SR,'sale')
out=mus*MG*duck[:,None]+fx*FG*(1-.50*e)[:,None]+vs*.92; out=np.tanh(out*.95); f=int(.05*SR); out[-f:]*=np.linspace(1,0,f)[:,None]; out/=np.abs(out).max()/.9
w=wave.open('/home/claude/toonml/sale/mix.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype('<i2').tobytes()); w.close()
r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9); sp=e>.6; print('voice vs bed while speaking dB',r(v[sp]*.92)-r((mus*MG*duck[:,None]+fx*FG*(1-.50*e)[:,None])[sp].mean(1)))
