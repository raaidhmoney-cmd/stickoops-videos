import sys; sys.path.insert(0,'/home/claude/toonml')
from sfx import *
import json
TL=json.load(open('/home/claude/toonml/am3/tl.json')); D=TL['D']; N=int(SR*D)+1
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
# ---- every cut and move
from kit import EDL as _E
import am3film as F_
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
v=np.load('/home/claude/toonml/am3/voice.npy'); v=np.pad(v,(0,max(0,N-len(v))))[:N]
V=np.fft.rfft(v); w=np.fft.rfftfreq(N,1/SR); V*=1/(1+(75/np.maximum(w,1))**4); V*=1+.35*np.exp(-((w-3300)/1500)**2); v=np.fft.irfft(V,N); v/=np.abs(v).max(); v=np.tanh(1.5*v)/np.tanh(1.5)
e=np.convolve(np.abs(v),np.ones(4800)/4800,'same'); e=np.clip(e/.10,0,1); duck=1-.60*e
k=np.exp(-T(.3)*18)*rng.normal(0,1,int(SR*.3))*.018
for c in (0,1): fx[:,c]+=np.convolve(fx[:,c],k)[:N]*.5
import vfx; vs=vfx.treat(v,SR,'am3')
out=mus*MG*duck[:,None]+fx*FG*(1-.50*e)[:,None]+vs*.92; out=np.tanh(out*.95); f=int(.05*SR); out[-f:]*=np.linspace(1,0,f)[:,None]; out/=np.abs(out).max()/.9
w=wave.open('/home/claude/toonml/am3/mix.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype('<i2').tobytes()); w.close()
r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9); sp=e>.6; print('voice vs bed while speaking dB',r(v[sp]*.92)-r((mus*MG*duck[:,None]+fx*FG*(1-.50*e)[:,None])[sp].mean(1)))
