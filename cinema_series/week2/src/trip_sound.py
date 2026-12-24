import sys; sys.path.insert(0,'/home/claude/toonml')
from sfx import *
import json
TL=json.load(open('/home/claude/toonml/trip/tl.json')); D=TL['D']; N=int(SR*D)+1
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

# shared fx 2
def rustle(d=.2,g=13): t=T(d); return hp(noise(d),2600)*(.45+.55*np.abs(np.sin(2*np.pi*g*t+2*np.sin(9*t))))*np.sin(np.pi*t/d)**.7
def riser(d): t=T(d); return (hp(noise(d),1500)*.5+np.sin(2*np.pi*np.cumsum(180*(6**(t/d)))/SR)*.35)*(t/d)**2.2
def whoosh_(d): return whoosh(d)
def flap(d=.34): t=T(d); return (lp(noise(d),1500)*1.6+hp(noise(d),3200)*.5)*np.exp(-t*9)*np.minimum(1,t/.02)*(1+.5*np.sin(2*np.pi*26*t))
def snore(d=1.05,f=62,hi=False):
    t=T(d); fl=np.abs(np.sin(2*np.pi*(f/2+5*np.sin(2*np.pi*.8*t))*t))**6; x=lp(noise(d),1100)*fl*2.6+np.sin(2*np.pi*f*t)*fl*.5; o=x*np.sin(np.pi*t/d)**1.4; w=T(.75); f2=np.linspace(1050,620,len(w)); return np.concatenate([o,np.zeros(int(.12*SR)),(np.sin(2*np.pi*np.cumsum(f2)/SR)*.10+hp(noise(.75),2500)*.07)*np.sin(np.pi*w/.75)])
def chatter(d): t=T(d); p=(t*11.5)%1; return hp(noise(d),2400)*np.exp(-p*26)*(.6+.4*np.sin(2*np.pi*.9*t))+np.sin(2*np.pi*1900*t)*np.exp(-p*40)*.35
def fart():
    d=1.55; t=T(d); f=np.interp(t,[0,.15,.5,.9,1.15,1.3,1.55],[70,96,82,104,140,205,260]); ph=2*np.pi*np.cumsum(f*(1+.05*np.sin(2*np.pi*13*t)))/SR; b=(np.sin(ph)>.2).astype(float)-.4; x=lp(b,900)*1.1+lp(noise(d),500)*(np.sin(ph)>.2)*.8; return x*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.12)*(1+.35*np.sin(2*np.pi*4.3*t))
def ripp():
    d=.95; t=T(d); r=np.interp(t,[0,.3,.95],[45,120,240]); p=(np.cumsum(r)/SR)%1; return (hp(noise(d),1300)*np.exp(-p*5)*1.3+hp(noise(d),3500)*.4)*np.minimum(1,t/.01)*np.minimum(1,(d-t)/.25)
def strainc(d): t=T(d); p=(np.cumsum(9+26*(t/d)**2)/SR)%1; return (lp(hp(noise(d),500),2600)*np.exp(-p*14)*1.6+np.sin(2*np.pi*np.cumsum(130+190*(t/d)**2)/SR)*np.exp(-p*10)*.35)*(t/d)**.7
def tom(f=88): t=T(.5); return np.sin(2*np.pi*(f*(1+.9*np.exp(-t*24)))*t)*np.exp(-t*7)+lp(noise(.5),900)*np.exp(-t*38)*.6
def bark(): t=T(.17); f=np.interp(t,[0,.05,.17],[330,560,260]); return np.tanh(2.2*sum(np.sin(2*np.pi*np.cumsum(f*k)/SR)/k for k in (1,2,3)))*np.sin(np.pi*t/.17)**.6*.5+lp(noise(.17),2200)*np.sin(np.pi*t/.17)*.3
def growl(d): t=T(d); return lp(np.sign(np.sin(2*np.pi*np.cumsum(78+9*np.sin(2*np.pi*3*t))/SR))*(.6+.4*np.sin(2*np.pi*27*t)),700)*np.sin(np.pi*t/d)**.5
def ice(): t=T(1.4); return sum(np.sin(2*np.pi*n(m)*t)*np.exp(-t*3.4) for m in (91,94,98,103))/4
def lull(ms,t0,dt,g=.13,pan=.25):
    for i,m in enumerate(ms): m and add(mus,box(m,1.5),t0+i*dt,g,pan*(-1)**i)
MG,FG=.56,.66
QUIET=('s1','fin','boot'); DIPS=((.2,1.5,.7),(1.7,3.4,.7),(10.5,12.8,.7),(18.5,19.2,.6),(20.1,21.0,.5),(21.6,22.6,.6),(27.7,28.9,.55),(29.1,30.2,.55))
def crinkle(d=.16): return rustle(d,31)*1.1
# morning street
groove(0.0,1.5,112,MAJ,.6); [add(fx,slide(2300+300*q,2900,.09,.05),.1+q*.35,.05,(-1)**q*.6) for q in range(4)]
mus[int(1.45*SR):int(1.75*SR)]*=.1; add(fx,creak(.3,160),1.42,.12); chord((43,50,55,58),1.72,1.5,.045)
# loading: faster and faster
from tripfilm import LOAD,pos
for q,x in enumerate(LOAD): add(fx,crinkle(),x-.05,.40,(-1)**q*.3); add(fx,thud(),x,.55+.02*q); add(mus,pluck(n(48+q)),x,.30,(-1)**q*.3); add(fx,creak(.12,150+12*q),x+.03,.05)
add(fx,strainc(.85),5.45,.42); add(fx,riser(.6),5.6,.14); add(fx,flap(.3),6.05,.5); chord((48,55,60,64,67),6.1,.4,.05)
# climbing: heavy march, tempo falls as he does
def march(t0,t1,bpm,base):
    B=60/bpm; k=0
    while t0+k*B<t1:
        x=t0+k*B; add(mus,upb(n(base+(0,7,3,7)[k%4]-12),.4),x,.44); k%2 and add(mus,snap(),x,.15,.2); add(mus,brass(n(base+(0,3,5,6,7,6,5,3)[k%8]),B*.9),x,.06); k%4==0 and add(mus,tom(80),x,.5); k+=1
march(6.35,10.2,124,52); march(12.95,15.2,104,54); march(15.3,17.5,78,56)
last=None
for i in range(int(6.35*60),int(17.9*60)):          # one real step sound for every step he takes
    x,y,m=pos(i/60); q=round(x/ (60 if m else 1e9))
    if m and q!=last: add(fx,thud(.8),i/60,.34,((i%2)*2-1)*.2); add(fx,crinkle(.14),i/60+.03,.22,-.3); i%3==0 and add(fx,creak(.16,140),i/60,.06)
    last=q
add(fx,creak(.8,120),8.8,.14); add(fx,strainc(.8),8.72,.3); add(fx,pop(260),9.2,.2)
for q in range(8): add(fx,tick(),9.6+q*.11,.16,-.5)
groove(10.4,12.0,118,MAJ,.45,lead=False); mus[int(11.98*SR):int(12.9*SR)]=0; add(fx,kettle(.8),12.0,.10); add(fx,strainc(.7),12.1,.25)
for q in range(14): add(fx,tick(),12.98+q*.11,.16,.4)
# the oranges
add(fx,ripp()[:int(.4*SR)],13.98,.5); [add(fx,bub(300+50*(q%5)),14.15+q*.085,.20,-.4+q*.04) for q in range(22)]; add(fx,slide(600,180,1.4),14.2,.07)
add(fx,snore(.9,70)[:int(.9*SR)],15.7,.10); add(fx,gasp(),16.3,.2); add(fx,gasp(),16.9,.2)
mus[int(17.5*SR):int(18.3*SR)]=0; add(fx,bell(n(83),.9),18.03,.34); add(fx,bell(n(79),1.1),18.28,.34); add(fx,creak(.3,230),18.32,.14); chord((60,64,67,72),18.5,.5,.035)
add(fx,slide(900,180,.24),19.16,.2); add(fx,slam(),19.34,1.0); add(fx,boom(.7,80),19.34,.7); [add(fx,crinkle(),19.4+q*.09,.35,-.4) for q in range(7)]; [add(fx,bub(260+q*30),19.7+q*.13,.12,-.5) for q in range(5)]
for i,(m,d) in enumerate(((60,.2),(64,.2),(67,.2),(72,.8))): add(mus,brass(n(m),d),20.95+i*.13,.06)
mus[int(21.6*SR):int(23.3*SR)]=0; add(fx,cricket(),22.75,.05,.4)
add(mus,choir((60,64,67,72),.95),23.40,.26); add(fx,shim(1.0),23.42,.26)
add(mus,drone(.7,38),24.2,.7); add(fx,strainc(.5),24.4,.3)
# the arm goes to the car
add(fx,slide(160,900,1.5,.05),24.75,.20); add(fx,whoosh(1.5,3000),24.8,.30); B=60/168
for k in range(4): add(mus,upb(n(40+(0,7,5,10)[k]),.3),24.8+k*B,.5); add(mus,tom(90),24.8+k*B,.5); add(mus,snap(),24.98+k*B,.2)
[add(fx,tick(),24.85+q*.055,.24,-.6+q*.04) for q in range(28)]
add(fx,bub(420),26.32,.40); add(fx,whoosh(.7,6000),26.5,.55); add(fx,slide(220,1500,.72),26.46,.22); add(fx,slam(),27.18,.6); add(fx,bub(200),27.24,.4); add(fx,crinkle(),27.3,.2)
mus[int(27.15*SR):int(28.8*SR)]*=.0; add(mus,ep((45,57,60,64,67),1.3),28.86,.36); [add(mus,upb(n(m),.4),28.9+i*.34,.4) for i,m in enumerate((41,48,45,44))]
add(fx,bub(230),30.3,.3); groove(30.5,D-.4,118,SLY,1.0); add(fx,pop(700),30.45,.24); add(mus,ep((45,57,60,64,67),.6),D-.4,.4); add(fx,bell(n(93),.4),D-.4,.2)
# ---- every cut and move
from kit import EDL as _E
import tripfilm as F_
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
v=np.load('/home/claude/toonml/trip/voice.npy'); v=np.pad(v,(0,max(0,N-len(v))))[:N]
V=np.fft.rfft(v); w=np.fft.rfftfreq(N,1/SR); V*=1/(1+(75/np.maximum(w,1))**4); V*=1+.35*np.exp(-((w-3300)/1500)**2); v=np.fft.irfft(V,N); v/=np.abs(v).max(); v=np.tanh(1.5*v)/np.tanh(1.5)
e=np.convolve(np.abs(v),np.ones(4800)/4800,'same'); e=np.clip(e/.10,0,1); duck=1-.60*e
k=np.exp(-T(.3)*18)*rng.normal(0,1,int(SR*.3))*.018
for c in (0,1): fx[:,c]+=np.convolve(fx[:,c],k)[:N]*.5
import vfx; vs=vfx.treat(v,SR,'trip')
out=mus*MG*duck[:,None]+fx*FG*(1-.50*e)[:,None]+vs*.92; out=np.tanh(out*.95); f=int(.05*SR); out[-f:]*=np.linspace(1,0,f)[:,None]; out/=np.abs(out).max()/.9
w=wave.open('/home/claude/toonml/trip/mix.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype('<i2').tobytes()); w.close()
r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9); sp=e>.6; print('voice vs bed while speaking dB',r(v[sp]*.92)-r((mus*MG*duck[:,None]+fx*FG*(1-.50*e)[:,None])[sp].mean(1)))
