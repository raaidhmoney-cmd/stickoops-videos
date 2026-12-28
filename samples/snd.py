import numpy as np,wave
R=48000; a=np.zeros(R*10); rng=np.random.default_rng(3)
def add(t,x): i=int(t*R); n=min(len(x),len(a)-i); a[i:i+n]+=x[:n]
def tone(f0,f1,d,v,h=(1,.3,.1),vib=0,vf=6,att=.02,rel=.08):
    t=np.arange(int(d*R))/R; f=np.linspace(f0,f1,len(t))*(1+vib*np.sin(2*np.pi*vf*t)); ph=2*np.pi*np.cumsum(f)/R
    x=sum(k*np.sin((i+1)*ph) for i,k in enumerate(h)); e=np.minimum(1,t/att)*np.minimum(1,(d-t)/rel); return v*x*e/sum(h)
for i,f in enumerate((523,659,784,659,880,784)): add(.05+i*.19,tone(f,f,.17,.22))
add(1.2,tone(392,523,.9,.25,vib=.02)); 
for i,f in enumerate((659,784,988)): add(2.3+i*.15,tone(f,f,.13,.2))
add(3.05,tone(1300,260,.55,.28,(1,.1)))
n=rng.standard_normal(int(.25*R)); n=np.convolve(n,np.ones(24)/24,'same')*np.exp(-np.arange(len(n))/R*14); add(3.6,n*1.6); add(3.6,tone(160,60,.2,.4))
add(3.55,tone(900,940,.35,.2,(1,.5,.3)))
add(4.0,tone(2200,2200,.7,.035,(1,),rel=.3))
add(5.0,tone(300,292,.35,.2)); 
for t,f in ((5.8,330),(6.25,311),(6.7,294)): add(t,tone(f,f*.97,.42,.2,vib=.015))
add(6.85,tone(1400,700,.18,.14,(1,)))
# wail and sobs
def wail(t,d,f0,f1,v): add(t,tone(f0,f1,d,v,(1,.7,.45,.25,.1),vib=.055,vf=7,att=.05,rel=.15))
wail(7.45,.8,430,560,.34); wail(8.3,.55,520,400,.3); wail(8.95,.95,470,330,.3)
for t in (8.2,8.86): n=rng.standard_normal(int(.09*R)); n=n-np.convolve(n,np.ones(8)/8,'same'); add(t,n*.09*np.hanning(len(n)))
a*=0.9/np.abs(a).max()
w=wave.open('s.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((a*32767).astype(np.int16).tobytes()); w.close()
