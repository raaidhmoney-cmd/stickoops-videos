import sys; sys.path.insert(0,'/home/claude/toonml')
from sfx import *
import json
TL=json.load(open('/home/claude/toonml/diary/tl.json')); D=TL['D']; N=int(SR*D)+1
from diary import SHOT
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
MIN=[(45,(60,64,67)),(45,(60,64,67)),(41,(60,65,68)),(40,(59,64,68))]
# music box at the start, sneaking groove, chase, tender, silence, horror, box again
def box(t,g=1,slow=1):
    for i,m in enumerate((76,72,75,71,72,69,71,68)): add(mus,bell(n(m+12),1.4),t+i*.27*slow,.13*g,(-1)**i*.3)
box(0,1); add(mus,drone(C['page1'],45),0,.16)
groove(C['page1'],C['leave'],112,MIN,.95)
for i,m in enumerate((45,52,45,52,45,52)): add(mus,brass(n(m-0),.17),C['leave']+.06+i*.235,.17)       # tuba walk for the dog
for i,m in enumerate((69,68,69,64,60)): add(mus,pluck(n(m)),C['leave']+.18+i*.235,.17,.3)
add(mus,drone(C['run']-C['night'],43),C['night'],.42); 
for i in range(9): add(mus,sum(pluck(n(m),.14) for m in (57,58,64)),C['night']+.1+i*.22,.05+.012*i)
groove(C['run'],C['last'],164,[(45,(60,64,67)),(48,(60,63,67)),(50,(62,65,69)),(52,(59,64,68))],1.0,True,True)
add(mus,drone(C['page2']-C['last'],45),C['last'],.40); add(mus,choir((57,58),C['page2']-C['last']-.1),C['last']+.1,.12)
P2=C['page2']
for i,m in enumerate((60,64,67,72,76,79,84,88,91)): add(mus,bell(n(m),1.4),P2+.02+i*.055,.13,-.5+i*.12)
for ch,t_ in (((60,64,67,72),P2),((65,69,72,77),P2+1.14),((67,71,74,79),C['cry']),): add(mus,ep(ch,1.5),t_,.26); add(mus,choir(ch,1.35),t_,.20); add(mus,upb(n(ch[0]-12),.9),t_,.30)
for i,m in enumerate((76,79,77,76,74,72)): add(mus,pluck(n(m),.6),P2+.30+i*.27,.16,.2)
for i,m in enumerate((79,83,86)): add(mus,bell(n(m),1.2),C['cry']+.1+i*.18,.12)
add(mus,slide(n(67),n(48),.55,.02),C['turn']-.02,.12); add(mus,drone(C['page3']-C['turn']-.45,40),C['turn']+.35,.30)
add(mus,drone(C['door']-C['page3'],37),C['page3'],.60); add(mus,choir((61,62,68),C['door']-C['page3']),C['page3'],.24)
box(C['door']+.05,1.0,1.15); add(mus,drone(D-C['door'],41),C['door'],.34)
# ---------- effects
def scr(d,sp=22): t=T(d); return hp(lp(noise(d),6500),2200)*np.abs(np.sin(2*np.pi*sp*t))**2*np.minimum(1,np.minimum(t/.02,(d-t)/.03))
def bub(f=300): t=T(.12); return np.sin(2*np.pi*(f*t+1500*t*t))*np.sin(np.pi*t/.12)
def creak(d,f=200): t=T(d); x=np.sin(2*np.pi*np.cumsum(f+110*np.sin(2*np.pi*1.7*t)+40*np.sign(np.sin(2*np.pi*29*t)))/SR)*(.5+.5*np.sign(np.sin(2*np.pi*(22+16*t)*t))); return lp(x,1700)*np.sin(np.pi*t/d)
for q in range(4): add(fx,tick(),.12+q*.5,.20,-.5)
add(fx,creak(.6,160),.25,.10,-.5); add(fx,bell(n(91),1.2),.10,.10,.2); add(fx,slam(),1.44,.35); add(fx,slide(420,900,.18),1.42,.12)
for k in ('page1','page2'): add(fx,whoosh(.22,5000),C[k]-.08,.34)
add(fx,scr(.42),C['page1']+.74,.30); add(fx,scr(.40),C['page1']+1.16,.32); add(fx,scr(.35,30),C['page1']+1.7-.25,.20)
add(fx,whoosh(.22),C['cook']-.1,.3); add(fx,slam(),C['cook']+.03,.42)
for q in range(13): add(fx,bub(220+37*(q*7%9)),C['cook']+.1+q*.155,.20,(-1)**q*.35)
add(fx,brass(n(44),.6)+brass(n(50),.6),C['cook']+1.0,.11); 
F_=C['feed']; add(fx,whoosh(.2),F_-.1,.26); t=T(.4); add(fx,hp(lp(noise(.4),3800),900)*np.sin(np.pi*t/.4),F_+.36,.22); add(fx,bell(n(93),.3),F_+.74,.14)
for q in range(3): add(fx,hp(noise(.05),1200)*np.sin(np.pi*T(.05)/.05),F_+.80+q*.09,.20,-.4)
def whine(d=.38): t=T(d); f=720+260*np.sin(np.pi*t/d); return lp(np.sin(2*np.pi*np.cumsum(f)/SR)+.4*np.sin(4*np.pi*np.cumsum(f)/SR),3000)*np.sin(np.pi*t/d)
add(fx,whine(),F_+1.02,.18,-.4)
L_=C['leave']; add(fx,whoosh(.2),L_-.1,.26); 
for q in range(8): add(fx,tick(),L_+.05+q*.17,.20,-.2)
t=T(1.3); add(fx,lp(noise(1.3),700)*(.6+.4*np.sin(2*np.pi*13*t)),L_+.05,.08); add(fx,slam(),L_+1.28,.35,.3)
N_=C['night']; add(fx,slam(),N_+.02,.45); t=T(.5); add(fx,hp(noise(.5),1800)*np.abs(np.sin(2*np.pi*34*t))*np.minimum(1,t/.05),N_+.55,.20); add(fx,pop(900),N_+1.05,.4)
for q in range(4): add(fx,heartb(),N_+.1+q*.5,.75)
for q in range(14): add(fx,tick(),N_+.3+q*.12,.09,.3)
R_=C['run']; add(fx,slam(),R_+.02,.5); add(fx,whoosh(.25,3500),R_-.1,.4)
q=0
while R_+q*.185<C['last']-.05: add(fx,lp(noise(.06),1200)*np.exp(-T(.06)*60),R_+q*.185,.6,.2); add(fx,tick(),R_+.09+q*.185,.16,-.4); q+=1
A=C['last']; add(fx,whoosh(.25,1500),A-.1,.3); add(fx,slam(),A+.02,.4)
for q in range(4): add(fx,heartb(),A+.15+q*.58,.95)
t=T(2.2); add(fx,hp(lp(noise(2.2),5200),2400)*(np.sin(2*np.pi*9*t)>.55),A+.2,.05)
add(fx,scr(.45),P2+.05,.26); add(fx,scr(.38),P2+.62,.24); add(fx,scr(.6),P2+1.0,.26)
for q in range(4): add(fx,pop(640+80*q),P2+1.0+q*.12,.16,(-1)**q*.4)
def sob(): t=T(.26); f=430-120*t/.26; return lp(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)),900)*np.sin(np.pi*t/.26)*(1+.5*np.sin(2*np.pi*21*t))
for q in range(3): add(fx,sob(),C['cry']+.05+q*.30,.075)
U=C['turn']; t=T(.7); add(fx,hp(lp(noise(.7),6000),700)*np.sin(np.pi*t/.7)**1.5*(1+.6*np.sin(2*np.pi*17*t)),U+.72,.34); add(fx,scr(.35),U+.10,.18)
G=C['page3']; add(fx,boom(1.6,100),G,.75); add(fx,slam(),G,.8); [add(fx,brass(n(m),1.0),G,.12) for m in (49,50,56,62)]; t=T(1.0); add(fx,sum(np.sin(2*np.pi*f*(1+.01*t)*t) for f in (1244,1318,1397))*np.exp(-t*2.2)*np.minimum(1,t/.004),G,.10)
O=C['door']; add(fx,creak(.75,150),O-.05,.24,-.2); t=T(.42); add(fx,lp(noise(.42),900)*(.5+.5*np.sign(np.sin(2*np.pi*26*t)))*np.minimum(1,t/.05),O+.72,.34,.4); add(fx,slam(),O+1.10,.75,.3); add(fx,boom(.7,80),O+1.10,.25)
Z=C['react']; add(fx,heartb(),Z+.02,1.1); add(fx,heartb(),Z+.50,1.1); add(fx,pop(520),Z+.24,.35); t=T(.62); f=500+1500*(t/.62)**1.5; add(fx,hp(noise(.62),1500)*(.5+.5*np.sign(np.sin(2*np.pi*np.cumsum(60+90*t/.62)/SR)))*np.minimum(1,t/.02)*.8,Z+.62,.34,.3); add(fx,slam(),Z+1.24,.6)
def thud(g=1): t=T(.22); return np.sin(2*np.pi*(95*np.exp(-t*18)+45)*t)*np.exp(-t*15)*g+hp(noise(.22),2500)*np.exp(-t*90)*.25
QUIET=()
from kit import EDL as _E
import remix
remix.use('diary'); EDL=list(_E)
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
v=np.load('/home/claude/toonml/diary/voice.npy'); v=np.pad(v,(0,max(0,N-len(v))))[:N]
V=np.fft.rfft(v); w=np.fft.rfftfreq(N,1/SR); V*=1/(1+(75/np.maximum(w,1))**4); V*=1+.35*np.exp(-((w-3300)/1500)**2); v=np.fft.irfft(V,N); v/=np.abs(v).max(); v=np.tanh(1.5*v)/np.tanh(1.5)
e=np.convolve(np.abs(v),np.ones(4800)/4800,'same'); e=np.clip(e/.10,0,1); duck=1-.60*e
k=np.exp(-T(.3)*18)*rng.normal(0,1,int(SR*.3))*.018
for c in (0,1): fx[:,c]+=np.convolve(fx[:,c],k)[:N]*.5
import vfx; vs=vfx.treat(v,SR,'diary')
out=mus*.60*duck[:,None]+fx*.74*(1-.45*e)[:,None]+vs*.92; out=np.tanh(out*.95); f=int(.05*SR); out[-f:]*=np.linspace(1,0,f)[:,None]; out/=np.abs(out).max()/.9
w=wave.open('/home/claude/toonml/diary/mix3.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype('<i2').tobytes()); w.close()
r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9); sp=e>.6; print('voice vs bed while speaking dB',r(v[sp]*.92)-r((mus*.60*duck[:,None]+fx*.74*(1-.45*e)[:,None])[sp].mean(1)))
