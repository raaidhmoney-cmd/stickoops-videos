import numpy as np, wave
SR=48000; D=14.4; N=int(SR*D); out=np.zeros((N,2)); rng=np.random.default_rng(3)
def T(d): return np.arange(int(SR*d))/SR
def add(x,t,g=1,pan=0):
    i=int(t*SR); x=x[:max(0,N-i)]; out[i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2)*1.414; out[i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)*1.414
def lp(x,f):
    X=np.fft.rfft(x); w=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X/np.sqrt(1+(w/f)**6),len(x))
def hp(x,f): return x-lp(x,f)
def env(t,a,d): return np.minimum(1,t/a)*np.exp(-np.maximum(0,t-a)/d)
def noise(d): return rng.normal(0,1,int(SR*d))
def pluck(f,d=.32):  # pizzicato string
    t=T(d); x=sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(9+5*k))/k**1.2 for k in range(1,9)); return x*np.minimum(1,t/.002)
def bass(f,d=.5): t=T(d); return np.tanh(1.6*np.sin(2*np.pi*f*t+.4*np.sin(4*np.pi*f*t)))*env(t,.006,d*.35)
def pop(f=520): t=T(.09); return np.sin(2*np.pi*(f*t+900*t*t))*np.exp(-t*45)
def whoosh(d=.3,f=1800): t=T(d); return lp(hp(noise(d),300),f)*np.sin(np.pi*t/d)**2*1.6
def boom(d=2.4,f0=95): t=T(d); f=f0*np.exp(-t*3)+30; x=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*1.9)+lp(noise(d),900)*np.exp(-t*3.6)*1.5+lp(noise(d),160)*np.exp(-t*1.4)*2.6; return np.tanh(1.5*x)
def slam(): t=T(.5); return np.tanh(2*(np.sin(2*np.pi*(120*np.exp(-t*14)+42)*t)*np.exp(-t*8)+lp(noise(.5),1500)*np.exp(-t*30)))
def beep(f=1450,d=.10): t=T(d); return (np.sin(2*np.pi*f*t)+.3*np.sin(6*np.pi*f*t))*np.minimum(1,np.minimum(t/.003,(d-t)/.01))
def tick(): t=T(.05); return hp(noise(.05),2500)*np.exp(-t*160)+np.sin(2*np.pi*2100*t)*np.exp(-t*120)
def heartb(): 
    x=np.zeros(int(SR*.42)); t=T(.16); h=np.sin(2*np.pi*(62*t-40*t*t))*np.exp(-t*20); x[:len(h)]+=h; i=int(.2*SR); x[i:i+len(h)]+=.7*h; return x
def slide(f0,f1,d,vib=0): t=T(d); f=f0*(f1/f0)**(t/d)*(1+vib*np.sin(2*np.pi*7*t)); p=2*np.pi*np.cumsum(f)/SR; return (np.sin(p)+.2*np.sin(2*p))*np.minimum(1,np.minimum(t/.02,(d-t)/.03))
def brass(f,d,bend=0):
    t=T(d); ff=f*(1-bend*(t/d)**2)*(1+.012*np.sin(2*np.pi*5.5*t)*np.minimum(1,t/.2)); p=2*np.pi*np.cumsum(ff)/SR; x=sum(np.sin(k*p)/k for k in range(1,12)); wah=.45+.55*np.abs(np.sin(np.pi*np.minimum(1,t/d*1.3))); return lp(x,1500)*wah*np.minimum(1,np.minimum(t/.03,(d-t)/.12))
def bell(f,d=1.1): t=T(d); return sum(np.sin(2*np.pi*f*r*t)*np.exp(-t*(3.5+2*i))*a for i,(r,a) in enumerate(((1,1),(2,.5),(3.01,.25),(4.2,.12))))
def drone(d,f=48): t=T(d); x=sum(np.sin(2*np.pi*f*k*(1+.002*i)*t+i)/k for k in (1,2,3) for i in range(3)); return lp(x,260)*np.minimum(1,np.minimum(t/.15,(d-t)/.1))
n=lambda m:440*2**((m-69)/12)
# 0-0.95 cheeky pizzicato
for i,m in enumerate((55,62,59,62)): add(pluck(n(m)),.0+i*.235,.34,-.2+.12*i)
for i,m in enumerate((67,71,74)): add(pluck(n(m+0)),.12+i*.235,.17,.3)
for t in (0,.22,.40,.52): add(pop(480+t*300),t,.24)
add(slide(1250,180,.34),.93,.20); add(whoosh(.16),.86,.18)            # face drops
g=T(.22); add(np.sin(2*np.pi*(170*g-260*g*g))*np.sin(np.pi*g/.22)**.5,1.40,.35)  # gulp
# 1.75 alarm hit + bomb fall + slam
add(slam(),1.75,.65); add(slide(1500,420,.36),1.80,.17); add(boom(1.1,120),2.15,.62); add(slam(),2.15,.85); add(hp(noise(.12),1200)*np.exp(-T(.12)*40),2.15,.5)
for i in range(5): add(beep(620,.09)*.7+beep(465,.09)*.4,1.80+i*.625,.10)
for a,b in ((1.75,8.56),(10.38,11.95)): add(drone(b-a),a,.22)
for tt in np.arange(2.45,8.5,.5): add(beep(),tt,.13)
for tt in np.arange(2.45,8.5,.25): add(tick(),tt,.10,.25)
for tt in np.arange(3.5,8.4,.62): add(heartb(),tt,.75)
for i,tt in enumerate(np.arange(2.7,8.5,.5)): add(bass(n(36 if i%4<2 else 37 if i%4==2 else 35)),tt,.30)
for c in (3.45,5.05,6.2,7.9,9.55,10.35,11.35): add(whoosh(.22,2600),c-.09,.24)
for i in range(10): add(tick(),3.7+i*.13,.12,-.3)              # teeth
add(bell(n(84),.5)-bell(n(85),.5)*.8,5.05,.16); add(pop(420),5.35,.4); add(slam(),5.35,.25)
for i in range(5): add(np.sin(2*np.pi*95*T(.04)),5.52+i*.13,.12)
for c in (6.48,7.14): add(slide(420,95,.30),c,.26); add(slam(),c,.28)
add(tick(),6.4,.4,-.4); add(tick(),7.08,.4,.4); add(whoosh(.24),6.82,.26)
# 8.12 idea, 8.5 perfect
add(bell(n(88)),8.12,.22); add(whoosh(.2),8.42,.26); add(pop(600),8.52,.34); add(pop(760),8.76,.4)
for i,m in enumerate((72,76,79,84)): add(bell(n(m),1.0),8.60+i*.07,.16,-.3+.2*i)
for i,m in enumerate((67,71,74,79,83)): add(pluck(n(m),.6),9.0+i*.10,.2)
for i,m in enumerate((79,83,86,91,86,91)): add(bell(n(m),.9),9.55+i*.12,.10,(-1)**i*.4)
# 10.35 trap
t=T(.5); sc=hp(noise(.42),900)*np.sin(np.pi*T(.42)/.42)*(1+np.sin(2*np.pi*(14+60*T(.42))*T(.42))); add(sc,10.38,.22)
add(slam(),10.55,.5)
for q in (.12,.22,.30,.50): add(pop(380),10.35+q,.3)
add(slam(),10.85,.5); add(brass(n(41),.42),10.85,.14)
add(beep(1450,.12),11.36,.22); add(beep(1100,.30),11.63,.24); add(heartb(),11.40,.9)
# 11.95 boom
add(boom(),11.95,1.15); add(slam(),11.95,.8); r=T(1.9); add(hp(noise(1.9),2500)*np.exp(-r*2.2),12.05,.05)
for i,q in enumerate((.18,.31,.42,.6)): add(pop(200+60*i)*1,12.4+q,.12,(-1)**i*.5)
for i,(m,d) in enumerate(((58,.26),(57,.26),(56,.26),(55,.75))): add(brass(n(m),d,.05 if i==3 else 0),12.70+i*.28,.15)
for q in (.001,.10,.22,.30,.40): add(pop(520),12.95+q+.05,.2)
# room + master
imp=np.zeros((int(SR*.35),)); k=T(.35); imp=rng.normal(0,1,len(k))*np.exp(-k*16)*.02
for ch in (0,1): out[:,ch]+=np.convolve(out[:,ch],imp)[:N]*.5
out=np.tanh(out*1.05); f=int(.12*SR); out[-f:]*=np.linspace(1,0,f)[:,None]; out/=np.abs(out).max()/.89
w=wave.open('out/a.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype('<i2').tobytes()); w.close()
