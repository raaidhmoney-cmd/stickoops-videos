import sys; sys.path.insert(0,'/home/claude/toonml')
from sfx import *
import json
TL=json.load(open('/home/claude/toonml/fake/tl.json')); D=TL['D']; N=int(SR*D)+1
from fake import SHOT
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

MIN=[(45,(60,64,67)),(45,(60,64,67)),(41,(60,65,68)),(40,(59,64,68))]
def organ(ms,d,g=1):
    t=T(d); x=sum(sum(np.sin(2*np.pi*n(m)*h*t+h)*w for h,w in ((.5,.5),(1,1),(2,.55),(3,.25),(4,.3),(6,.12))) for m in ms)/len(ms); return x*(1+.05*np.sin(2*np.pi*6*t))*np.minimum(1,np.minimum(t/.05,(d-t)/.18))*g
def fly(d,ap=.3): t=T(d); f=205+26*np.sin(2*np.pi*3.1*t)+14*np.sin(2*np.pi*11*t); p=2*np.pi*np.cumsum(f)/SR; return lp(np.sign(np.sin(p))*.5+np.sin(2*p)*.5,2600)*np.minimum(1,np.minimum(t/ap,(d-t)/.05))
def crackle(d): t=T(d); x=lp(noise(d),500)*.6; k=(rng.random(len(t))>.9993).astype(float); return x+hp(np.convolve(k,np.exp(-T(.012)*400))[:len(t)]*3*rng.normal(1,.3,len(t)),1500)
def kettle(d): t=T(d); f=900+1700*(t/d)**1.4; return (np.sin(2*np.pi*np.cumsum(f)/SR)+.3*lp(noise(d),7000))*(t/d)**1.5*np.minimum(1,(d-t)/.02)
def gasp(): t=T(.42); return hp(lp(noise(.42),4200),700)*np.sin(np.pi*(t/.42)**.6)**2
# organ funeral
for i,ch in enumerate(((45,57,60,64),(41,53,57,60),(40,52,56,59))): add(mus,organ(ch,.92),i*.80,.20)
P_=C['plan']; groove(P_,C['fly'],112,MIN,.95)
# the long hour: sneaky, thin, with a clock
k=0; tt=C['fly']; seqb=(33,33,36,35)
while tt<C['still']-.05:
    boss=C['boss']<=tt<C['hands']; hand=tt>=C['hands']
    if not hand: add(mus,upb(n(seqb[(k//4)%4]+12)),tt,.30 if k%4 in (0,3) else 0); k%4==2 and add(mus,pluck(n((69,68,65,64)[(k//4)%4])),tt,.15,.3)
    add(fx,tick(),tt,.17,-.5 if k%2 else .5); k+=1; tt+=.30
H=C['hands']
for i,(b,ch) in enumerate(((46,(62,65,69,72)),(41,(60,63,67,70)),(46,(62,65,69,74)))): add(mus,ep(ch,1.4),H+i*1.02,.24); add(mus,upb(n(b),.8),H+i*1.02,.28)
for i,m in enumerate((77,74,72,74,77,79,77)): add(mus,brass(n(m-12),.40),H+.30+i*.38,.045,.2)
S_=C['still']; add(mus,drone(C['priest']-S_,38),S_,.55)
R_=C['priest']
for i,(ch,dd) in enumerate((((45,57,60,64),1.25),((43,55,59,62),1.05),((40,52,56,64),1.35))): add(mus,organ(ch,dd+.15),R_+sum((1.25,1.05,1.35)[:i]),.21)
W1,W2,CR=C['wink1'],C['wink2'],C['crem']
groove(W1,CR,112,[(48,(64,67,71)),(41,(65,69,72))],.95)
for t0_ in (W1+.55,W2+.52): add(fx,bell(n(100),1.0),t0_,.22); add(fx,bell(n(105),1.0),t0_+.06,.15)
add(mus,drone(C['alive']-CR,34),CR+.1,.75); add(mus,choir((56,57,62),C['alive']-CR-.1),CR+.2,.22)
A=C['alive']
for m in (48,60,64,67,72,76): add(mus,organ((m,),.95),A+.03,.07); add(mus,brass(n(m),.85),A+.03,.055)
q0=int((C['hear']-.02)*SR); q1=int((C['nope']-.02)*SR); mus[q0:q1]=0
N_=C['nope']; add(mus,upb(n(33),.7),T0[14],.55); add(mus,ep((57,60,64,66),1.2),T0[14],.26); 
for i,m in enumerate((69,68,67,66)): add(mus,pluck(n(m)),T0[14]+.46+i*.13,.2,.2)
# ---------- effects
cry=lambda: lp(np.sin(2*np.pi*np.cumsum(620-180*T(.34)/.34+30*np.sin(2*np.pi*8*T(.34)))/SR),2500)*np.sin(np.pi*T(.34)/.34)
for q in range(4): add(fx,cry(),.12+q*.46,.055,-.5)
add(fx,pop(760),.80,.10,.3); add(fx,bell(n(96),.5),1.13,.18); add(fx,bell(n(101),.8),1.19,.2); add(fx,slam(),1.13,.3)
add(fx,whoosh(.22,5000),P_-.08,.34); add(fx,scr(.38),P_+.24,.24); add(fx,scr(.40),P_+.64,.26); add(fx,scr(.42),P_+1.30,.26); add(fx,bell(n(98),.6),P_+1.42,.16)
F_=C['fly']; ld=T0[2]+.95-F_; add(fx,slam(),F_+.02,.35)
z=fly(ld-.02); u=np.linspace(0,1,len(z)); p=np.sin(u*17); i0=int((F_+.05)*SR); fx[i0:i0+len(z),0]+=z*(.05+.10*u)*(1-.7*p)*.9; fx[i0:i0+len(z),1]+=z*(.05+.10*u)*(1+.7*p)*.9
add(fx,pop(1100),F_+ld,.28); 
for q in range(3): add(fx,fly(.10,.01),F_+ld+.24+q*.17,.10)
add(fx,slide(300,900,.12),F_+ld+.10,.14); add(fx,kettle(.40),F_+ld+.5,.05)
B_=C['boss']; add(fx,whoosh(.2),B_-.1,.26); add(fx,slam(),B_+.02,.35); add(fx,creak(.5,120),B_+.2,.10); add(fx,drone(C['hands']-B_,50),B_,.16)
g5=[w for w in TL['lines'][4]['words']][3][1]; add(fx,slam(),g5-.02,.6); add(fx,slide(260,1300,.16),g5-.02,.20); add(fx,pop(420),TL['lines'][4]['t1']+.12,.4)
for q in range(4): add(fx,heartb(),B_+.5+q*.78,.6)
add(fx,whoosh(.2),H-.1,.26); add(fx,slam(),H+.02,.35); hh=TL['lines'][5]['words'][5][1]; add(fx,slide(420,640,.3,.03),hh-.2,.10); add(fx,pop(500),hh+.1,.35); add(fx,kettle(C['still']-hh-.25),hh+.25,.05)
for q in range(4): add(fx,pop(640+70*q),hh+.2+q*.2,.10,(-1)**q*.4)
add(fx,slam(),S_+.02,.5); add(fx,kettle(C['priest']-S_-.12),S_+.05,.13); t=T(C['priest']-S_-.1); add(fx,lp(np.sign(np.sin(2*np.pi*31*t))*noise(len(t)/SR)[:len(t)],420)*(t/t[-1]),S_+.05,.5)
for q in range(5): add(fx,heartb(),S_+.05+q*.30,1.0)
add(fx,bell(n(52),2.6),R_+.05,.24); f3=TL['lines'][8]['words'][2][1]; add(fx,lp(noise(.7),1500)*np.sin(np.pi*T(.7)/.7)**2,f3-.05,.45); add(fx,crackle(W1-f3),f3,.30)
add(fx,whoosh(.18),W1-.09,.25); add(fx,slide(500,900,.14),W1+.30,.08); add(fx,whoosh(.18),W2-.09,.25); add(fx,lp(hp(noise(.24),2000),7000)*np.sin(np.pi*T(.24)/.24),W2+.10,.20)
add(fx,np.concatenate([hp(noise(.4),900)*np.sin(np.pi*T(.4)/.4)*(1+np.sin(2*np.pi*(14+60*T(.4))*T(.4)))]),CR-.06,.22); add(fx,boom(1.3,85),T0[11],.55); add(fx,lp(noise(.9),2200)*np.sin(np.pi*T(.9)/.9)**1.5,T0[11],.40); add(fx,crackle(A-T0[11]),T0[11],.45)
add(fx,slam(),A+.05,.9); add(fx,boom(.9,110),A+.04,.45); add(fx,gasp(),A+.16,.28,-.5); add(fx,gasp(),A+.20,.24,.5)
for q in range(7): add(fx,pop(420+60*q),A+.25+q*.06,.10,(-1)**q*.5)
E_=C['hear']; add(fx,hp(noise(.35),900)*np.sin(np.pi*T(.35)/.35)*(1+np.sin(2*np.pi*(14+60*T(.35))*T(.35))),E_-.10,.24)
def cricket(): t=T(.34); return np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*28*t)>0)*np.sin(np.pi*t/.34)
for q in range(4): add(fx,cricket(),E_+.12+q*.52,.055,(-1)**q*.6)
add(fx,whoosh(.18),N_-.08,.2)
L_=C['lid']; t=T(.62); add(fx,lp(noise(.62),700)*(.6+.4*np.sin(2*np.pi*19*t))*np.minimum(1,t/.05),L_+.10,.55); add(fx,slam(),L_+.76,1.0); add(fx,boom(.8,70),L_+.76,.35); add(fx,heartb(),L_+.92,1.0)
t=T(.55); add(fx,hp(noise(.55),1800)*np.minimum(1,t/.02)*np.exp(-t*5)*1.4,L_+1.24,.34,.3); add(fx,crackle(D-L_-1.4),L_+1.38,.55); add(fx,lp(noise(.5),1500)*np.sin(np.pi*T(.5)/.5)**2,L_+1.32,.35)
# ---- edit track: every cut and camera move has a sound
from fakecut import EDL
def thud(g=1): t=T(.22); return np.sin(2*np.pi*(95*np.exp(-t*18)+45)*t)*np.exp(-t*15)*g+hp(noise(.22),2500)*np.exp(-t*90)*.25
def swsh(d=.24): t=T(d); f=np.sin(np.pi*t/d)**2; return (hp(lp(noise(d),7500),700)*f+lp(noise(d),900)*f*.8)
def riser(d): t=T(d); return (hp(noise(d),1500)*.5+np.sin(2*np.pi*np.cumsum(180*(6**(t/d)))/SR)*.35)*(t/d)**2.2
for q,e in enumerate(EDL):
    t_,nm,A_,B__,m_,tr_,_=e
    if tr_ in('whipl','whipr','up'):
        x=swsh(); u=np.linspace(-.8,.8,len(x))*(1 if tr_=='whipr' else -1); i=int((t_-.12)*SR); fx[i:i+len(x),0]+=x*np.sqrt((1-u)/2)*.52; fx[i:i+len(x),1]+=x*np.sqrt((1+u)/2)*.52
    if tr_=='zoom': add(fx,whoosh(.26,5200),t_-.14,.42); add(fx,thud(),t_,.45)
    if m_=='c' and not 17<t_<18: add(fx,whoosh(.16,6500),t_-.03,.26); add(fx,thud(),t_+.09,.55)
    if tr_=='cut' and t_>0 and nm not in('lid','smug','crem','nope','nod'): add(fx,thud(),t_,.30)
for t_,d_,n0 in ((4.05,.52,20),(6.72,.24,9),(10.76,.36,14)):
    for q in range(n0): add(fx,tick(),t_+d_*(q/n0)**.8,.34,(-1)**q*.4)
    add(fx,bell(n(76),1.2),t_+d_,.24)
z=fly(.40,.08); add(fx,z,5.35,.30); [add(fx,pop(900+90*q),5.42+q*.06,.07) for q in range(4)]
for q,t_ in enumerate((14.55,14.92,15.09,15.29)): add(fx,slam(),t_,.42+.12*q); add(fx,brass(n(45+q*3),.22),t_,.10)
add(fx,slide(500,1500,.13),19.50,.22); add(fx,slam(),19.46,.5); add(fx,heartb(),19.75,.9)
add(fx,riser(.62),22.50,.34)
add(fx,hp(noise(.03),3000)*np.exp(-T(.03)*150),23.64,.7); add(fx,bell(n(103),.4),23.65,.20); add(fx,hp(noise(.09),2500)*np.exp(-T(.09)*40),23.72,.55); add(fx,lp(noise(.5),1700)*np.sin(np.pi*T(.5)/.5)**.7,23.75,.55)
add(fx,slide(300,1700,.10),24.03,.25); add(fx,slam(),27.74,.40)
# ---- mix: duck the music under the voice
v=np.load('/home/claude/toonml/fake/voice.npy'); v=np.pad(v,(0,max(0,N-len(v))))[:N]
V=np.fft.rfft(v); w=np.fft.rfftfreq(N,1/SR); V*=1/(1+(75/np.maximum(w,1))**4); V*=1+.35*np.exp(-((w-3300)/1500)**2); v=np.fft.irfft(V,N); v/=np.abs(v).max(); v=np.tanh(1.5*v)/np.tanh(1.5)
e=np.convolve(np.abs(v),np.ones(4800)/4800,'same'); e=np.clip(e/.10,0,1); duck=1-.60*e
k=np.exp(-T(.3)*18)*rng.normal(0,1,int(SR*.3))*.018
for c in (0,1): fx[:,c]+=np.convolve(fx[:,c],k)[:N]*.5
import vfx; vs=vfx.treat(v,SR,'fake')
out=mus*.44*duck[:,None]+fx*.54*(1-.50*e)[:,None]+vs*.92; out=np.tanh(out*.95); f=int(.05*SR); out[-f:]*=np.linspace(1,0,f)[:,None]; out/=np.abs(out).max()/.9
w=wave.open('/home/claude/toonml/fake/mix2.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype('<i2').tobytes()); w.close()
r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9); sp=e>.6; print('voice vs bed while speaking dB',r(v[sp]*.92)-r((mus*.44*duck[:,None]+fx*.54*(1-.50*e)[:,None])[sp].mean(1)))
