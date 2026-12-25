"""Voice treatment: every line sits in the room it is spoken in. (t0,t1,kind,amount)"""
import numpy as np
W=dict(
 trip=[(0,99,'room',.07),(10.5,12.8,'hall',.22),(18.5,31,'room',.08)],
 soak=[(0,99,'room',.10)],
 spider=[(0,99,'room',.08),(8.9,10.4,'room',.05)],
 nora=[(0,99,'room',.10)],
 photo=[(0,99,'room',.03)],
 chat=[(0,99,'room',.10)],
 part=[(0,99,'room',.11)],
 war=[(0,99,'room',.08),(.9,2.75,'hall',.16),(18.9,20.2,'echo',.16),(29.2,31.95,'hall',.20),(60.1,69,'room',.06)],
 fake=[(0,99,'hall',.13),(8.75,11.0,'muffle',2700),(24.3,25.2,'echo',.34),(27.2,27.9,'hall',.40)],
 lotto=[(0,99,'room',.10),(15.7,16.8,'echo',.30),(21.6,23.2,'hall',.24)],
 am3=[(0,99,'room',.09),(8.85,13.05,'muffle',4600),(14.95,16.1,'echo',.26)],
 mil=[(0,99,'room',.10),(13.2,15.1,'hall',.26),(15.3,15.95,'echo',.30),(18.95,20.6,'echo',.24)],
 sale=[(0,99,'room',.10),(10.5,12.65,'hall',.22),(14.4,16.3,'echo',.40),(20.4,21.4,'hall',.14)],
 loyal2=[(0,99,'room',.10),(14.3,15.2,'echo',.28),(26.5,27.3,'echo',.26)],
 diary=[(0,99,'room',.09),(3.1,4.4,'hall',.26),(5.45,6.6,'hall',.22),(10.55,11.6,'hall',.26),(16.65,18.9,'hall',.24),(22.05,23.1,'hall',.42)])
def conv(x,h):
    n=len(x)+len(h); m=1<<int(np.ceil(np.log2(n))); return np.fft.irfft(np.fft.rfft(x,m)*np.fft.rfft(h,m),m)[:len(x)]
def band(x,SR,lo,hi): X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); X*=1/(1+(lo/np.maximum(f,1))**4)/(1+(f/hi)**6); return np.fft.irfft(X,len(x))
def treat(v,SR,name):
    r=np.random.default_rng(9); N=len(v); out=np.stack([v,v],1)
    def ir(d,pre,s): t=np.arange(int(SR*d))/SR; h=np.random.default_rng(s).normal(0,1,len(t))*np.exp(-t*6.9/d); h=np.concatenate([np.zeros(int(pre*SR)),h]); return h/np.sqrt((h**2).sum())
    for t0,t1,k,a in W.get(name,[]):
        i0,i1=int(t0*SR),min(N,int(t1*SR)); w=np.zeros(N); w[i0:i1]=1; q=int(.03*SR); w=np.convolve(w,np.ones(q)/q,'same') if t1<90 else np.ones(N); x=v*w
        if k in('room','hall'):
            d,p=(.28,.006) if k=='room' else (1.5,.022); y=band(x,SR,250,5200 if k=='hall' else 7000)
            for c in (0,1): out[:,c]+=a*conv(y,ir(d,p,3+c))*1.6
        if k=='echo':
            y=band(x,SR,300,4200)
            for n_,(dl,g) in enumerate(((.13,1),(.26,.62),(.39,.36),(.52,.2))): s=int(dl*SR); z=np.zeros(N); z[s:]=y[:N-s]; out[:,n_%2]+=a*g*z; out[:,1-n_%2]+=a*g*.45*z
            for c in (0,1): out[:,c]+=a*.45*conv(y,ir(1.1,.02,8+c))*1.6
        if k=='muffle':
            y=band(x,SR,120,a)*1.25
            for c in (0,1): out[:,c]=out[:,c]*(1-w)+y*1.0
            for c in (0,1): out[:,c]+=.12*conv(band(x,SR,200,1800),ir(.35,.01,12+c))*1.6
    return out
