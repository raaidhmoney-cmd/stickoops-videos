import sys; sys.path.insert(0,'/home/claude/toonml')
from sfx import *
import json
TL=json.load(open('/home/claude/toonml/mil/tl.json')); D=TL['D']; N=int(SR*D)+1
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
# ---- every cut and move
from kit import EDL as _E
import milfilm as F_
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
v=np.load('/home/claude/toonml/mil/voice.npy'); v=np.pad(v,(0,max(0,N-len(v))))[:N]
V=np.fft.rfft(v); w=np.fft.rfftfreq(N,1/SR); V*=1/(1+(75/np.maximum(w,1))**4); V*=1+.35*np.exp(-((w-3300)/1500)**2); v=np.fft.irfft(V,N); v/=np.abs(v).max(); v=np.tanh(1.5*v)/np.tanh(1.5)
e=np.convolve(np.abs(v),np.ones(4800)/4800,'same'); e=np.clip(e/.10,0,1); duck=1-.60*e
k=np.exp(-T(.3)*18)*rng.normal(0,1,int(SR*.3))*.018
for c in (0,1): fx[:,c]+=np.convolve(fx[:,c],k)[:N]*.5
import vfx; vs=vfx.treat(v,SR,'mil')
out=mus*MG*duck[:,None]+fx*FG*(1-.50*e)[:,None]+vs*.92; out=np.tanh(out*.95); f=int(.05*SR); out[-f:]*=np.linspace(1,0,f)[:,None]; out/=np.abs(out).max()/.9
w=wave.open('/home/claude/toonml/mil/mix.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype('<i2').tobytes()); w.close()
r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9); sp=e>.6; print('voice vs bed while speaking dB',r(v[sp]*.92)-r((mus*MG*duck[:,None]+fx*FG*(1-.50*e)[:,None])[sp].mean(1)))
