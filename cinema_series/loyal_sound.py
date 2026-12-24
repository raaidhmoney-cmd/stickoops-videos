import sys; sys.path.insert(0,'/home/claude/toonml')
from sfx import *
import json
TL=json.load(open('/home/claude/toonml/loyal/tl.json')); D=TL['D']; N=int(SR*D)+1
def bus(): return np.zeros((N,2))
def add(b,x,t,g=1,pan=0):
    i=max(0,int(t*SR)); x=x[:max(0,N-i)]; b[i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2)*1.414; b[i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)*1.414
mus,fx=bus(),bus()
def brush(): t=T(.10); return hp(noise(.10),4500)*np.exp(-t*42)
def snap(): t=T(.09); return hp(noise(.09),1700)*np.exp(-t*70)+np.sin(2*np.pi*1500*t)*np.exp(-t*90)*.4
def kick(): t=T(.28); return np.sin(2*np.pi*(150*np.exp(-t*28)+48)*t)*np.exp(-t*13)
def upb(f,d=.42): t=T(d); return np.tanh(1.3*sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(4+3*k))/k for k in (1,2,3,4)))*np.minimum(1,t/.004)
def ep(ms,d=1.6): t=T(d); return sum(np.sin(2*np.pi*n(m)*t+1.3*np.sin(2*np.pi*n(m)*t)*np.exp(-t*4))*np.exp(-t*2.2) for m in ms)/len(ms)
B=60/116; sw=.62
# sneaky lounge groove, Am: 0 - 16.0 s ; tiptoe version in the street ; party from 20 s
prog=[(45,(60,64,67,71)),(50,(60,65,69,72)),(43,(59,62,65,69)),(48,(59,64,67,71))]
walk_=[(0,3,7,9),(0,4,7,5),(0,4,7,10),(0,4,7,-1)]
t0=0; k=0
while t0+k*B<18.45:
    tt=t0+k*B; bar=(k//4)%4; b=k%4; r,ch=prog[bar]; street=tt>=16.0
    halo=11.86<=tt<14.6
    if not halo:
        add(mus,upb(n(r+walk_[bar][b])),tt,.34)
        if b in (1,3): add(mus,snap(),tt,.16,.2)
        add(mus,brush(),tt,.07,-.3); add(mus,brush(),tt+B*sw,.05,-.3)
        if not street:
            if b==0: add(mus,ep(ch),tt,.17)
            if b==2: add(mus,ep(ch,.5),tt+B*sw,.13)
        m=[(76,None),(72,74),(None,71),(69,None)][b] if bar%2==0 else [(None,77),(74,None),(72,71),(None,69)][b]
        for q,x in enumerate(m):
            if x: add(mus,pluck(n(x-(12 if street else 0))),tt+q*B*sw,.13 if not street else .2,.25)
    k+=1
# angel choir + harp for the halo
def choir(ms,d):
    t=T(d); x=sum(np.sin(2*np.pi*n(m)*(1+dt)*t+5*dt*1e3+.02*np.sin(2*np.pi*5.2*t+m))*g for m in ms for dt in (-.004,0,.004) for g in (1/len(ms)/3,)); x+=.25*sum(np.sin(4*np.pi*n(m)*t) for m in ms)/len(ms); return x*np.minimum(1,np.minimum(t/.25,(d-t)/.4))
add(mus,choir((60,64,67,72,76),2.95),11.80,.42)
for i,m in enumerate((60,64,67,72,76,79,84,88)): add(mus,bell(n(m),1.5),11.86+i*.07,.10,-.5+i*.14)
# party
def pbar(t,g=1):
    for q in range(4): add(mus,kick(),t+q*.24*2,.62*g); add(mus,brush(),t+q*.48+.24,.20*g); 
    for q,m in enumerate((45,45,57,45,48,48,60,50)): add(mus,bass(n(m),.22),t+q*.24,.22*g)
    for q in (1,3): add(mus,snap(),t+q*.48,.30*g)
    for q in (0,3,6): add(mus,ep((69,72,76,81),.4),t+q*.24,.16*g)
pbar(19.98,.95); pbar(21.90,.8)
i0=int(22.56*SR); mus[i0:]*=np.linspace(.35,.35,N-i0)[:,None]           # muffled behind the door
# ---- effects
for c in (2.55,3.88,5.88,14.66,16.08,18.5): add(fx,whoosh(.24,2400),c-.10,.28)
for i,c in enumerate((8.58,9.28,9.98,10.72)): add(fx,whoosh(.2,3400),c-.06,.38,(-1)**i*.5); add(fx,slam(),c+.12,.30); add(fx,pop(500),c+.02,.25)
def kaching(): return np.concatenate([tick()*.8,np.zeros(1200)])[:1]*0+0
def coin(t,g=.2):
    add(fx,tick(),t,g*1.6); add(fx,bell(n(96),.5),t+.05,g,.2); add(fx,bell(n(101),.7),t+.11,g,.3)
add(fx,brush(),.86,.4); add(fx,whoosh(.15),.80,.2); coin(.98,.15)
add(fx,whoosh(.2),1.30,.25); add(fx,slam(),1.60,.35)                  # photo lands
for q in range(3): add(fx,pop(700+90*q),2.95+q*.2,.12,.2)              # hearts
add(fx,slide(420,700,.28,.02),3.02,.10)
add(fx,slam(),4.05,.55); add(fx,whoosh(.14),3.95,.3); add(fx,bell(n(100),1.0),4.86,.20,.3)
for q in range(4): add(fx,pop(560),6.05+q*.45,.13)                    # happy hops
coin(7.25,.13)
for c in (8.85,9.55,10.25,10.99): coin(c,.13)
t=T(.10); add(fx,np.sin(2*np.pi*1400*t)*np.exp(-t*30),14.72,.12)
for q in range(4): add(fx,pop(650+60*q),14.95+q*.25,.10,(-1)**q*.4)
for q in range(14):                                                 # heels vs sneaky steps
    x=16.14+q*.187*2; 
    if x<18.4: add(fx,tick(),x,.28,.35); add(fx,pluck(n(50),.12),x+.19,.16,-.4)
t=T(.62); cr=np.sin(2*np.pi*np.cumsum(210+120*np.sin(2*np.pi*2.2*t)+40*np.sign(np.sin(2*np.pi*31*t)))/SR)*(.5+.5*np.sign(np.sin(2*np.pi*(24+18*t)*t))); add(fx,lp(cr,1800)*np.sin(np.pi*t/.62),18.78,.16,.3)   # creak
add(fx,drone(1.4,52),18.55,.22); add(fx,heartb(),19.0,.7); add(fx,heartb(),19.5,.8)
add(fx,slam(),19.98,.8); add(fx,brass(n(57),.5)+brass(n(60),.5)+brass(n(64),.5),19.98,.12)
add(fx,whoosh(.2),21.40,.3); 
for q in range(6): add(fx,hp(noise(.03),3000)*np.exp(-T(.03)*90),21.62+q*.045,.3)
coin(21.86,.22)
sc=T(.4); add(fx,hp(noise(.4),900)*np.sin(np.pi*sc/.4)*(1+np.sin(2*np.pi*(14+60*sc)*sc)),22.42,.26)     # record scratch
add(fx,slam(),22.60,.5); add(fx,slide(900,260,.5,.03),22.62,.12)
for q in range(6): add(fx,np.sin(2*np.pi*95*T(.04)),23.12+q*.12,.12)
add(fx,pop(520),23.03,.35)
# ---- mix: duck the music under the voice
v=np.load('/home/claude/toonml/loyal/voice.npy'); v=np.pad(v,(0,max(0,N-len(v))))[:N]
V=np.fft.rfft(v); w=np.fft.rfftfreq(N,1/SR); V*=1/(1+(75/np.maximum(w,1))**4); V*=1+.35*np.exp(-((w-3300)/1500)**2); v=np.fft.irfft(V,N); v/=np.abs(v).max(); v=np.tanh(1.5*v)/np.tanh(1.5)
e=np.convolve(np.abs(v),np.ones(4800)/4800,'same'); e=np.clip(e/.10,0,1); duck=1-.52*e
k=np.exp(-T(.3)*18)*rng.normal(0,1,int(SR*.3))*.018
for c in (0,1): fx[:,c]+=np.convolve(fx[:,c],k)[:N]*.5
out=mus*.62*duck[:,None]+fx*.80*(1-.25*e)[:,None]+v[:,None]*.92; out=np.tanh(out*.95); f=int(.05*SR); out[-f:]*=np.linspace(1,0,f)[:,None]; out/=np.abs(out).max()/.9
w=wave.open('/home/claude/toonml/loyal/mix.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype('<i2').tobytes()); w.close()
r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9); sp=e>.6; print('voice vs bed while speaking dB',r(v[sp]*.92)-r((mus*.62*duck[:,None]+fx*.8*(1-.25*e)[:,None])[sp].mean(1)))
