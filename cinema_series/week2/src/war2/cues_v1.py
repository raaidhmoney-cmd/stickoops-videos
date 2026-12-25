import sys; sys.path.insert(0,'/home/claude/toonml')
from sfx import *
import json
TL=json.load(open('/home/claude/toonml/war/tl.json')); D=TL['D']; N=int(SR*D)+1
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
MG,FG=.50,.74
QUIET=('bed','clk','fin'); DIPS=((6.45,7.30,.6),(20.7,21.6,.7),(25.65,26.7,.6),(28.0,28.8,.7),(39.2,40.8,.6),(41.95,43.1,.6),(53.1,55.1,.6),(55.75,56.6,.55),(57.05,57.95,.5))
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
# --- peace, for a third of a second
[add(fx,cricket(),.02+q*1.55,.026,(-1)**q*.6) for q in range(6)]; add(mus,ep((48,55,64,67),2.2),0,.24); lull((79,76),.02,.16)
add(fx,snore(1.05,58),-.0,.40,.4); add(fx,pop(1200),.12,.10,-.4)
add(fx,whoosh(.26,5200),.30,.55); add(fx,flap(),.42,.95,-.2); add(fx,rustle(.5),.36,.35,-.3); mus[int(.40*SR):int(.95*SR)]*=.15
add(fx,cricket(),1.9,.04,.5); add(fx,snore(1.0,66),1.35,.22,-.5)
groove(2.72,6.36,96,SLY,.55,lead=False); add(fx,bub(230),2.98,.34); add(fx,chatter(1.0),1.75,.10,.3); add(fx,chatter(.7),3.42-.35,.06,.3); add(fx,chatter(.7),6.35,.08,.3)
add(fx,slide(420,760,.14),5.28,.12); [add(fx,tick(),7.62+q*.13,.10,.3) for q in range(2)]
# --- the counter-attack and the tug of war (both "asleep")
for i,m in enumerate((57,60,59,62,61,64)): add(mus,pluck(n(m)),8.05+i*.12,.26,.3)
add(fx,rustle(.9),8.3,.26,.3); add(fx,creak(.8,150),8.8,.07); add(fx,flap(.4),9.72,.60,.2); add(fx,bell(n(96),.7),10.04,.13)
add(fx,snore(.95,64),10.0,.25,.5); add(fx,slide(300,900,.10),10.60,.14); add(fx,flap(.2),11.02,.34,-.3)
B_=60/138
for q in range(8): add(mus,upb(n((41,48,43,50)[q%4]),.4),11.30+q*B_*.93*.5*2*.5*2,.34) if q<7 else None
for q in range(5):
    x=11.35+q*.61; add(fx,rustle(.42,9),x,.34,(-1)**q*.5); add(fx,creak(.34,190+30*q),x+.05,.09); add(mus,pluck(n((67,72,68,73,74)[q])),x,.24,(-1)**q*.4)
add(fx,snore(1.0,58),11.45,.34,-.5); add(fx,snore(1.0,70),12.65,.34,.5); add(mus,riser(1.0),13.4,.10)
add(fx,whoosh(.2,6000),14.42,.6); add(fx,flap(.4),14.52,1.0,-.2); add(fx,slide(900,230,.42,.04),14.58,.20,.6)
add(fx,boom(.7,90),15.00,.75,.5); add(fx,slam(),15.00,.75,.6); add(fx,lp(noise(.5),900)*np.exp(-T(.5)*8),15.02,.4,.6); [add(fx,bell(n(100+q*2),.4),15.18+q*.09,.05,.6) for q in range(4)]
mus[int(14.45*SR):int(16.86*SR)]=0; add(fx,snore(1.0,58),15.12,.36,-.5); add(fx,thud(.9),15.34,.6,.8); add(fx,creak(.5,160),15.95,.10,.6); add(fx,rustle(.4),16.1,.22,.4)
# --- the coldest feet in the county
for i,m in enumerate((52,53,55,56,58,59,61,62)): add(mus,pluck(n(m)),16.90+i*.205,.28,(-1)**i*.3)
add(mus,drone(1.7,40),16.88,.45); add(fx,ice(),17.0,.20,.3); add(fx,ice(),17.7,.24); [add(fx,rustle(.16),17.25+q*.2,.16,.4-q*.12) for q in range(7)]
mus[int(18.56*SR):int(18.62*SR)]=0; add(fx,ice(),18.60,.5); add(fx,slam(),18.62,.55); [add(mus,brass(n(m),1.0),18.62,.05) for m in (52,58,61,66,72)]; add(fx,scr(.35,40),18.64,.10); add(fx,flap(.4),19.70,.7,.3)
add(fx,snore(1.0,70),21.70,.32,.5); add(fx,cricket(),20.45,.04,-.5)
groove(22.42,23.14,110,SLY,.6,lead=False); add(fx,shim(.6),22.60,.14)
# --- gas
mus[int(23.12*SR):int(26.92*SR)]=0; add(fx,fart(),23.18,.80); add(fx,lp(noise(1.3),700)*np.linspace(0,1,int(SR*1.3)),23.2,.12); add(fx,rustle(1.2,6),23.2,.18); add(fx,bub(180),24.66,.34)
add(fx,hp(lp(noise(.8),3800),900)*np.exp(-T(.8)*3.4),24.92,.26,.3); add(fx,bell(n(103),.8),24.98,.10,-.4)
for x in (25.27,25.47): add(fx,hp(lp(noise(.13),5200),1500)*np.sin(np.pi*T(.13)/.13),x,.24,.2)
add(mus,drone(1.6,37),25.3,.35); [add(mus,brass(n(m),.6),26.92,.045) for m in (54,60,63,69)]; add(fx,gasp(),26.92,.30,.4)
add(fx,whoosh(.2,6000),27.02,.55); add(fx,flap(.4),27.30,.95,-.2); add(fx,thud(.6),27.60,.45,.5)
lull((79,76,72,76,79),28.0,.19,.15); add(mus,ep((48,55,64,67),1.0),28.0,.26)
# --- 4 A.M.
add(fx,cricket(),29.12,.03); [add(fx,tick(),29.06+q*.19,.16) for q in range(3)]; add(fx,slam(),29.44,.4); [add(fx,beep(1250,.08),29.50+q*.14,.06) for q in range(3)]
for q in range(int(5.5/.36)):
    x=30.44+q*.36
    if x<35.95: add(mus,tom((88,66)[q%2]),x,.55+.03*q,(-1)**q*.3); q%4==3 and add(mus,tom(120),x+.18,.4,.3)
for i,(m,x) in enumerate(((45,30.44),(48,31.9),(50,32.6),(52,33.35),(53,34.05),(56,34.75),(57,35.35))): add(mus,brass(n(m),.62),x,.10); add(mus,brass(n(m+7),.62),x,.06)
add(fx,strainc(3.4),32.6,.34); add(fx,riser(1.5),34.5,.20); add(fx,heartb(),35.36,.8); add(fx,heartb(),35.70,.9)
mus[int(35.94*SR):int(38.2*SR)]=0; add(fx,ripp(),35.97,.95); add(fx,boom(1.2,100),36.02,.65); add(fx,slam(),36.62,.8,-.7); add(fx,boom(.6,90),36.62,.5,-.7); add(fx,slam(),36.78,.75,.7); add(fx,boom(.6,95),36.78,.45,.7)
add(fx,cricket(),37.35,.05,-.4); add(fx,lp(noise(1.4),900)*np.sin(np.pi*T(1.4)/1.4)**2,36.9,.05); add(fx,bell(n(105),.3),37.95,.07,.7)
# --- half a blanket each
for i,(m,d) in enumerate(((64,.5),(63,.5),(62,.5),(61,1.0))): add(mus,brass(n(m-5),d),38.32+i*.0+i*.24,.05,-.2) if i<3 else None
add(mus,ep((45,52,60,64),2.6),39.2,.26); add(fx,chatter(.9),40.95,.09,.3); add(fx,chatter(.9),41.05,.07,-.4); add(fx,cricket(),41.3,.035,.5)
add(fx,bub(240),43.12,.28,.3); add(fx,tick(),43.3,.12)
# --- cuddle
for k,(r_,ch) in enumerate(((48,(64,67,71)),(45,(64,67,72)),(41,(65,69,72)),(43,(65,71,74)))): x=44.6+k*1.08; add(mus,ep((r_,)+ch,1.7),x,.30); lull((ch[2]+12,ch[1]+12,ch[0]+12,ch[1]+12),x,.27,.13)
add(fx,rustle(1.0,5),44.9,.18); add(fx,shim(1.2),46.2,.12); add(fx,snore(1.0,58),46.5,.17,-.4); add(fx,snore(1.0,70),47.6,.17,.4)
# --- Biscuit
mus[int(48.98*SR):int(49.05*SR)]=0; [add(fx,tick(),49.0+q*.075,.26,-.1) for q in range(5)]; add(fx,bub(300),49.12,.34); add(fx,hp(noise(.09),1200)*np.exp(-T(.09)*40),49.90,.4)
add(fx,growl(.55),49.95,.30); add(fx,growl(.45),50.75,.32); groove(49.95,52.0,150,MAJ,.75)
for x in (50.25,51.05): add(fx,flap(.3),x,.7); add(fx,creak(.22,220),x,.10)
add(fx,rustle(1.2,10),51.6,.45); add(fx,whoosh(.4,4200),52.1,.45); [add(fx,tick(),52.2+q*.06,.22*(1-q*.09),.0) for q in range(9)]; add(fx,bark(),52.62,.40,-.2); add(fx,bark(),52.84,.34,-.2)
mus[int(52.05*SR):int(53.0*SR)]=0; add(fx,gasp(),52.30,.26)
add(fx,chatter(.6),52.9,.07,.4); [add(mus,upb(n(m),.5),53.1+i*.62,.24) for i,m in enumerate((45,48,41,43))]; add(mus,drone(.9,38),55.6,.4)
add(mus,drone(1.1,36),56.98,.6); [add(mus,brass(n(m),.55),58.00,.055) for m in (52,58,61,64,70)]; add(fx,slam(),58.0,.35); add(fx,cricket(),58.7,.045,.5)
groove(58.55,D-.36,120,SLY,.9); add(fx,pop(700),58.14,.26); add(mus,ep((45,57,60,64,67),.6),D-.40,.4); add(fx,bell(n(93),.4),D-.40,.2)
# ---- every cut and move
from kit import EDL as _E
import warfilm as F_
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
v=np.load('/home/claude/toonml/war/voice.npy'); v=np.pad(v,(0,max(0,N-len(v))))[:N]
V=np.fft.rfft(v); w=np.fft.rfftfreq(N,1/SR); V*=1/(1+(75/np.maximum(w,1))**4); V*=1+.35*np.exp(-((w-3300)/1500)**2); v=np.fft.irfft(V,N); v/=np.abs(v).max(); v=np.tanh(1.5*v)/np.tanh(1.5)
e=np.convolve(np.abs(v),np.ones(4800)/4800,'same'); e=np.clip(e/.10,0,1); duck=1-.60*e
k=np.exp(-T(.3)*18)*rng.normal(0,1,int(SR*.3))*.018
for c in (0,1): fx[:,c]+=np.convolve(fx[:,c],k)[:N]*.5
import vfx; vs=vfx.treat(v,SR,'war')
out=mus*MG*duck[:,None]+fx*FG*(1-.50*e)[:,None]+vs*.92; out=np.tanh(out*.95); f=int(.05*SR); out[-f:]*=np.linspace(1,0,f)[:,None]; out/=np.abs(out).max()/.9
w=wave.open('/home/claude/toonml/war/mix.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype('<i2').tobytes()); w.close()
r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9); sp=e>.6; print('voice vs bed while speaking dB',r(v[sp]*.92)-r((mus*MG*duck[:,None]+fx*FG*(1-.50*e)[:,None])[sp].mean(1)))
