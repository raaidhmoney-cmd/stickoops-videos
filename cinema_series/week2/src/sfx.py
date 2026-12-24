import numpy as np, wave
SR=48000; rng=np.random.default_rng(3)
def T(d): return np.arange(int(SR*d))/SR
def _old(x,t,g=1,pan=0):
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
