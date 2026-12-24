import sys; sys.path.insert(0,'/home/claude/toonml')
from sfx import *
import json
TL=json.load(open('/home/claude/toonml/loyal2/tl.json')); D=TL['D']; N=int(SR*D)+1
from loyal2 import SHOT
C=dict(SHOT); LNS=TL['lines']; T0=[l['t0'] for l in LNS]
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
t0=0; k=0; HALL=C['hall']
while t0+k*B<HALL-.05:
    tt=t0+k*B; bar=(k//4)%4; b=k%4; r,ch=prog[bar]; street=tt>=C['street']-.1; beach=C['beach']<=tt<C['mom2']; sleep=C['roof']<=tt<C['broke']
    if not sleep:
        add(mus,upb(n(r+walk_[bar][b])),tt,.34)
        if b in (1,3): add(mus,snap(),tt,.16,.2)
        add(mus,brush(),tt,.07,-.3); add(mus,brush(),tt+B*sw,.05,-.3)
        if beach:                                   # ukulele-ish chops at the beach
            for q in (0,.5): [add(mus,pluck(n(m+12),.22),tt+q*B+.012*w_,.10,-.2) for w_,m in enumerate(ch[1:])]
        elif not street:
            if b==0: add(mus,ep(ch),tt,.17)
            if b==2: add(mus,ep(ch,.5),tt+B*sw,.13)
        m=[(76,None),(72,74),(None,71),(69,None)][b] if bar%2==0 else [(None,77),(74,None),(72,71),(None,69)][b]
        for q,x in enumerate(m):
            if x: add(mus,pluck(n(x-(12 if street else 0))),tt+q*B*sw,.13 if not street else .2,.25)
    k+=1
# angel choir + harp for the halo
def choir(ms,d):
    t=T(d); x=sum(np.sin(2*np.pi*n(m)*(1+dt)*t+5*dt*1e3+.02*np.sin(2*np.pi*5.2*t+m))*g for m in ms for dt in (-.004,0,.004) for g in (1/len(ms)/3,)); x+=.25*sum(np.sin(4*np.pi*n(m)*t) for m in ms)/len(ms); return x*np.minimum(1,np.minimum(t/.25,(d-t)/.4))
add(mus,choir((57,60,64,69),C['broke']-C['roof']),C['roof'],.30)           # lullaby on the roof
for i,m in enumerate((76,72,69,72,76,79)): add(mus,bell(n(m),1.0),C['roof']+.05+i*.24,.11,-.4+i*.15)
# party
def pbar(t,g=1):
    for q in range(4): add(mus,kick(),t+q*.24*2,.62*g); add(mus,brush(),t+q*.48+.24,.20*g); 
    for q,m in enumerate((45,45,57,45,48,48,60,50)): add(mus,bass(n(m),.22),t+q*.24,.22*g)
    for q in (1,3): add(mus,snap(),t+q*.48,.30*g)
    for q in (0,3,6): add(mus,ep((69,72,76,81),.4),t+q*.24,.16*g)
pbar(C['mike'],.95)
q0,q1=int(C['huh']*SR),int(C['mom']*SR); mus[q0:q1]*=0                      # the beat drops out on "And..."
pbar(C['mom'],1.0); pbar(C['mom']+1.92,.8); i0=int(C['react']*SR); mus[i0:]*=.35
# ---- effects
def coin(t,g=.2): add(fx,tick(),t,g*1.6); add(fx,bell(n(96),.5),t+.05,g,.2); add(fx,bell(n(101),.7),t+.11,g,.3)
for k in ('no','call','drown','throw','roof','broke','street','hall','girl'): add(fx,whoosh(.24,2400),C[k]-.10,.26)
for k in ('bar','beach','bed'): add(fx,whoosh(.24,3400),C[k]-.10,.36); add(fx,slam(),C[k]+.02,.42); add(fx,bell(n(88),.6),C[k]+.03,.10); coin(C[k]+.36,.16)
add(fx,brush(),.86,.4); add(fx,whoosh(.15),.80,.2); coin(.95,.15); add(fx,whoosh(.2),1.26,.25); add(fx,slam(),1.52,.35)
for q in range(4): add(fx,pop(700+90*q),C['bar']+.45+q*.22,.11,.2)
add(fx,slam(),C['no']+.17,.5); add(fx,whoosh(.14),C['no']+.07,.3); add(fx,bell(n(100),1.0),C['no']+.98,.18,.3)
for q in range(2): add(fx,beep(480,.16)*.5+beep(440,.16)*.5,C['call']+.10+q*.28,.10)
for q in range(3): add(fx,pop(650+60*q),T0[4]+.1+q*.2,.10,(-1)**q*.4)
add(fx,whoosh(.2),C['split'],.4); add(fx,slam(),C['split']+.16,.35)
def sea(d): t=T(d); return lp(noise(d),1100)*(.5+.5*np.sin(2*np.pi*.45*t))*np.minimum(1,np.minimum(t/.2,(d-t)/.2))
add(fx,sea(C['mom2']-C['beach']),C['beach'],.16)
def splashs(): t=T(.32); return hp(lp(noise(.32),5200),500)*np.exp(-t*11)*np.minimum(1,t/.01)
for q in range(7): add(fx,splashs(),C['drown']+.05+q*.19,.24,(-1)**q*.5)
add(fx,slide(700,1100,.16),C['drown']+.78,.09)
add(fx,whoosh(.30,3000),C['throw']+.32,.45); add(fx,slide(500,1300,.30,.03),C['throw']+.44,.10); add(fx,slide(1300,520,.26,.03),C['throw']+.73,.10)
t=T(.35); add(fx,(np.sin(2*np.pi*330*t)+.6*np.sin(2*np.pi*905*t))*np.exp(-t*16),C['throw']+.98,.55,-.4); add(fx,slam(),C['throw']+.98,.55); add(fx,splashs(),C['throw']+1.0,.3,-.4)
add(fx,whoosh(.2),C['mom2']-.1,.35); add(fx,slam(),T0[9]+.02,.4); add(fx,bell(n(98),.9),C['mom2']+.25,.13,.3)
for q in range(5): add(fx,tick(),C['bed']+.52+q*.075,.3,.4)                 # sneakers skid in
add(fx,lp(hp(noise(.2),1800),5000)*np.sin(np.pi*T(.2)/.2),C['bed']+.88,.22,.3); add(fx,slide(300,1250,.26),C['bed']+1.0,.20); add(fx,slam(),C['bed']+1.02,.4)
def snore(d): t=T(d); return lp(np.sign(np.sin(2*np.pi*(62+8*t)*t))*(.6+.4*np.sin(2*np.pi*23*t)),420)*np.sin(np.pi*t/d)**1.5
add(fx,snore(.62),C['roof']+.10,.30,.2); add(fx,slide(900,620,.42,.02),C['roof']+.78,.06,.2); add(fx,snore(.5),C['roof']+1.22,.24,.2)
add(fx,slam(),C['broke']+.06,.45); add(fx,lp(noise(.2),3000)*np.sin(np.pi*T(.2)/.2),C['broke']+.16,.3)
t=T(.8); add(fx,lp(noise(.8),2600)*(np.sin(2*np.pi*17*t)>0)*np.exp(-t*1.2),C['broke']+.34,.16,.3); add(fx,brass(n(53),.3),C['broke']+.75,.09); add(fx,brass(n(50),.5,.06),C['broke']+1.06,.09)
x=C['street']+.05; q=0
while x<C['hall']-.1: add(fx,tick(),x,.28,.35); add(fx,pluck(n(50),.12),x+.19,.16,-.4); x+=.374
H_=C['hall']; t=T(.62); cr=np.sin(2*np.pi*np.cumsum(210+120*np.sin(2*np.pi*2.2*t)+40*np.sign(np.sin(2*np.pi*31*t)))/SR)*(.5+.5*np.sign(np.sin(2*np.pi*(24+18*t)*t))); add(fx,lp(cr,1800)*np.sin(np.pi*t/.62),H_+.28,.16,.3)
add(fx,drone(C['mike']-H_,52),H_,.22); add(fx,heartb(),H_+.45,.7); add(fx,heartb(),H_+.95,.8)
hit=lambda t,g,ms: (add(fx,slam(),t,.75*g),[add(fx,brass(n(m),.45),t,.10*g) for m in ms])
hit(C['mike']+.02,1,(57,60,64)); hit(C['girl']+.02,1,(59,62,65))
add(fx,drone(C['mom']-C['huh']+.2,49),C['huh'],.30); 
for q in range(5): add(fx,hp(noise(.05),1500)*np.exp(-T(.05)*50),C['huh']+.18+q*(.52/5),.05+.05*q)  # little roll up
hit(C['mom']+.02,1.35,(57,61,64,69)); add(fx,boom(1.0,110),C['mom'],.45)
for q in range(8): add(fx,hp(noise(.03),3000)*np.exp(-T(.03)*90),C['mom']+.25+q*.05,.22)
add(fx,bell(n(100),.9),C['three']+.18,.14); add(fx,pop(620),C['three']+.10,.3)
R_=C['react']; sc=T(.4); add(fx,hp(noise(.4),900)*np.sin(np.pi*sc/.4)*(1+np.sin(2*np.pi*(14+60*sc)*sc)),R_-.12,.24); add(fx,slam(),R_+.04,.45); add(fx,slide(900,260,.4,.03),R_+.06,.11); add(fx,pop(520),R_+.32,.35)
for q in range(6): add(fx,np.sin(2*np.pi*95*T(.04)),R_+.5+q*.12,.12)
def thud(g=1): t=T(.22); return np.sin(2*np.pi*(95*np.exp(-t*18)+45)*t)*np.exp(-t*15)*g+hp(noise(.22),2500)*np.exp(-t*90)*.25
QUIET=()
from kit import EDL as _E
import remix
remix.use('loyal2'); EDL=list(_E)
def swsh(d=.24): t=T(d); f=np.sin(np.pi*t/d)**2; return (hp(lp(noise(d),7500),700)*f+lp(noise(d),900)*f*.8)
def riser(d): t=T(d); return (hp(noise(d),1500)*.5+np.sin(2*np.pi*np.cumsum(180*(6**(t/d)))/SR)*.35)*(t/d)**2.2
for q,e in enumerate(EDL):
    t_,nm,A_,B__,m_,tr_,_=e
    if tr_ in('whipl','whipr','up'):
        x=swsh(); u=np.linspace(-.8,.8,len(x))*(1 if tr_=='whipr' else -1); i=int((t_-.12)*SR); fx[i:i+len(x),0]+=x*np.sqrt((1-u)/2)*.52; fx[i:i+len(x),1]+=x*np.sqrt((1+u)/2)*.52
    if tr_=='zoom': add(fx,whoosh(.26,5200),t_-.14,.42); add(fx,thud(),t_,.45)
    if m_=='c' : add(fx,whoosh(.16,6500),t_-.03,.26); add(fx,thud(),t_+.09,.55)
    if tr_=='cut' and t_>0 and False: add(fx,thud(),t_,.30)

# ---- mix: duck the music under the voice
v=np.load('/home/claude/toonml/loyal2/voice.npy'); v=np.pad(v,(0,max(0,N-len(v))))[:N]
V=np.fft.rfft(v); w=np.fft.rfftfreq(N,1/SR); V*=1/(1+(75/np.maximum(w,1))**4); V*=1+.35*np.exp(-((w-3300)/1500)**2); v=np.fft.irfft(V,N); v/=np.abs(v).max(); v=np.tanh(1.5*v)/np.tanh(1.5)
e=np.convolve(np.abs(v),np.ones(4800)/4800,'same'); e=np.clip(e/.10,0,1); duck=1-.62*e
k=np.exp(-T(.3)*18)*rng.normal(0,1,int(SR*.3))*.018
for c in (0,1): fx[:,c]+=np.convolve(fx[:,c],k)[:N]*.5
import vfx; vs=vfx.treat(v,SR,'loyal2')
out=mus*.52*duck[:,None]+fx*.72*(1-.45*e)[:,None]+vs*.92; out=np.tanh(out*.95); f=int(.05*SR); out[-f:]*=np.linspace(1,0,f)[:,None]; out/=np.abs(out).max()/.9
w=wave.open('/home/claude/toonml/loyal2/mix3.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype('<i2').tobytes()); w.close()
r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9); sp=e>.6; print('voice vs bed while speaking dB',r(v[sp]*.92)-r((mus*.52*duck[:,None]+fx*.72*(1-.45*e)[:,None])[sp].mean(1)))
