"""Sound, second generation: real sampled instruments (MuseScore General, MIT) and public-domain recordings (CC0)"""
import numpy as np, json, wave, math, sys
import tinysoundfont as TS
SR=48000; _k=np.load('/home/claude/sf/kit.npz'); rng=np.random.default_rng(3)
P=dict(pizz=45,strings=48,trem=44,cello=42,contra=43,violin=40,bassoon=70,clar=71,flute=73,picc=72,oboe=68,tuba=58,tromb=57,trump=56,mute=59,horn=60,brass=61,xylo=13,glock=9,music=10,celes=8,vibes=11,marimba=12,harp=46,piano=0,uke=24,guitar=25,nylon=24,bass=32,ebass=33,accord=21,choir=52,ooh=53,organ=19,timp=47,whistle=78,kalimba=108,sax=66,banjo=105,rhodes=4,sitar=104,lead=80,pad=89)
class Mix:
    def __init__(s,name,D):
        s.name,s.D=name,D; s.N=int(SR*D)+1; s.fx=np.zeros((s.N,2)); s.notes=[]; s.cuts=[]; s.dips=[]; s.mg,s.fg=1.75,1.6
    def add(s,x,t,g=1,pan=0,b=None):
        b=s.fx if b is None else b; i=int(t*SR)
        if i<0: x=x[-i:]; i=0
        x=x[:max(0,s.N-i)]; b[i:i+len(x),0]+=x*g*math.sqrt((1-pan)/2)*1.414; b[i:i+len(x),1]+=x*g*math.sqrt((1+pan)/2)*1.414
    def S(s,n,t,g=.6,pan=0,rate=1.0,d=None,off=0,fade=.03):
        """play a recording: rate changes speed and pitch, d cuts it"""
        x=_k[n if n in _k.files else 'm_'+n].astype(np.float64)[int(off*SR):]
        if rate!=1: x=np.interp(np.arange(0,len(x)-1,rate),np.arange(len(x)),x)
        if d: x=x[:int(d*SR)].copy(); f=min(len(x),int(max(fade,.004)*SR)); x[-f:]*=np.linspace(1,0,f)
        s.add(x,t,g,pan)
    def loop(s,n,t0,t1,g=.3,pan=0,rate=1.0):
        x=_k[n if n in _k.files else 'm_'+n].astype(np.float64)
        if rate!=1: x=np.interp(np.arange(0,len(x)-1,rate),np.arange(len(x)),x)
        L=int((t1-t0)*SR); f=min(len(x)//4,SR//2); y=np.zeros(L+len(x)); i=0; w=np.ones(len(x)); w[:f]=np.linspace(0,1,f)**.5; w[-f:]=np.linspace(1,0,f)**.5
        while i<L: y[i:i+len(x)]+=x*w; i+=len(x)-f
        y=y[:L]; q=min(L//3,int(.12*SR)); y[:q]*=np.linspace(0,1,q); y[-q:]*=np.linspace(1,0,q); s.add(y,t0,g,pan)
    def n(s,t,inst,m,d=.3,v=90,pan=0): s.notes.append((t,inst,m,d,int(max(1,min(127,v))),pan))
    def dr(s,t,k,v=90,pan=0): s.notes.append((t,'drum',k,.2,int(max(1,min(127,v))),pan))
    def ch(s,t,inst,ms,d=.5,v=80,pan=0,roll=0): [s.n(t+i*roll,inst,m,d,v,pan) for i,m in enumerate(ms)]
    def cut(s,t0,t1): s.cuts.append((t0,t1))      # music stops dead
    # ---- small arrangements
    def bars(s,t0,t1,bpm):
        B=60/bpm; k=0
        while t0+k*B<t1-.03: yield k,t0+k*B,B; k+=1
    def sneaky(s,t0,t1,bpm=112,key=45,v=1,mel=True):
        """tiptoe: pizzicato bass, bassoon, xylophone"""
        ln=(0,3,7,3,-2,1,5,1,-4,0,3,8,-5,-1,2,7); me=(12,None,15,14,12,None,10,None,8,None,12,11,7,8,11,None)
        for k,t,B in s.bars(t0,t1,bpm):
            r=key+ln[k%16]; s.n(t,'pizz',r,.25,96*v,-.2); s.n(t,'contra',r-12,.2,70*v,-.1); s.dr(t+B/2,42,34*v,.3); k%2 and (s.n(t,'pizz',key+12+(3,7)[k%4//2],.2,66*v,.2),s.dr(t,37,44*v,.15))
            if mel and me[k%16] is not None: s.n(t+(B/2 if k%4==3 else 0),'bassoon',key+me[k%16],B*.8,86*v,.25); s.n(t+(B/2 if k%4==3 else 0),'xylo',key+12+me[k%16],.2,52*v,.35)
    def happy(s,t0,t1,bpm=126,key=48,v=1,mel=True,inst='clar'):
        """sunny: ukulele chops, tuba bass, clarinet tune, shaker"""
        pr=((0,(0,4,7)),(5,(5,9,12)),(7,(7,11,14)),(0,(0,4,7))); me=(16,None,19,16,21,19,17,None,19,17,14,17,16,12,None,14)
        for k,t,B in s.bars(t0,t1,bpm):
            r,c=pr[(k//4)%4]; s.n(t,'tuba' if k%2==0 else 'pizz',key-12+r+(0,7)[k%4//2],.28,(92 if k%2==0 else 60)*v,-.15); k%2 and (s.ch(t,'uke',[key+12+x for x in c],.18,82*v,.2,.008),s.dr(t,39,50*v)); k%2==0 and s.ch(t+B/2,'uke',[key+12+x for x in c],.12,58*v,.2,.008); s.dr(t,70,40*v,.4); s.dr(t+B/2,70,56*v,.4); k%4==0 and s.dr(t,36,62*v)
            m=me[k%16]; mel and m is not None and (s.n(t,inst,key+12+m,B*.85,88*v,.1),k%4==2 and s.n(t+B/2,inst,key+12+m+2,B*.4,74*v,.1),s.n(t,'glock',key+24+m,.3,38*v,.4))
    def march(s,t0,t1,bpm=112,key=43,v=1,heavy=1):
        """man versus groceries"""
        ln=(0,0,3,0,5,3,2,-2)
        for k,t,B in s.bars(t0,t1,bpm):
            r=key+ln[(k//2)%8]; s.n(t,'tuba',r-12,.3,104*v,-.1); s.n(t,'tromb',r,B*.7,84*v,.15); s.dr(t,36,96*v*heavy); s.dr(t+B/2,38,54*v,.1); s.dr(t+B*.75,38,40*v,.1); k%2 and s.dr(t,38,86*v); s.ch(t+B/2,'horn',[r+12,r+15,r+19],B*.3,64*v,.3); k%8==7 and [s.dr(t+q*B/4,38,60+14*q) for q in range(4)]; k%4==0 and s.n(t,'timp',r-12+12,.4,80*v)
    def tense(s,t0,t1,key=40,v=1,pulse=0):
        s.ch(t0,'trem',(key,key+1,key+12),t1-t0,72*v); s.n(t0,'contra',key-12,t1-t0,84*v)
        if pulse:
            for k,t,B in s.bars(t0,t1,pulse): s.n(t,'timp',key,.3,70*v+k*2)
    def sad(s,t0,key=57,v=1,inst='violin',sp=.42):
        for i,(m,d) in enumerate(((7,1.4),(8,.7),(7,.7),(3,1.4),(2,1.0),(0,2.4))): s.n(t0+sum((1.4,.7,.7,1.4,1.0)[:i])*sp,inst,key+m,d*sp*1.05,92*v,-.1)
        s.ch(t0,'strings',(key-12,key-5,key+3),2.8*sp,54*v); s.ch(t0+2.8*sp,'strings',(key-16,key-4,key),4.8*sp,54*v)
    def lounge(s,t0,t1,bpm=92,key=48,v=1):
        pr=((0,(4,7,11,14)),(9,(4,7,12,16)),(2,(5,9,12,16)),(7,(5,11,14,17)))
        for k,t,B in s.bars(t0,t1,bpm):
            r,c=pr[(k//4)%4]; s.n(t,'bass',key-12+r+(0,7,12,7)[k%4],B*.9,86*v,-.1); k%4==0 and s.ch(t,'rhodes',[key+x for x in c],B*3,58*v,.1); s.dr(t,51,40*v,.3); k%2 and (s.dr(t,42,40*v),s.dr(t+B*.66,51,30*v,.3)); s.dr(t,36 if k%4==0 else 42,34*v)
            if k%4 in(0,1,3): s.n(t+(B*.66 if k%4==1 else 0),'sax',key+12+c[(k//2)%4]+(0 if k%8<4 else 2),B*.9,72*v,.2)
    def epic(s,t0,t1,bpm=100,key=38,v=1):
        ln=(0,0,-4,3)
        for k,t,B in s.bars(t0,t1,bpm):
            r=key+ln[(k//4)%4]; s.dr(t,36,110*v); s.dr(t,41,100*v,-.2); k%4==3 and (s.dr(t+B/2,41,90*v),s.dr(t+B*.75,43,96*v)); k%4==0 and (s.ch(t,'brass',(r+12,r+19,r+24),B*3.6,96*v),s.ch(t,'choir',(r+24,r+27,r+31),B*4,84*v),s.dr(t,49,70*v)); [s.n(t+q*B/4,'strings',r+24+(0,3,7,3)[q],B/4,78*v,.2) for q in range(4)]; s.n(t,'timp',r,.4,100*v)
    def sting(s,t,ms=(48,51,54,60),inst='brass',d=.9,v=112): s.ch(t,inst,ms,d,v); s.ch(t,'strings',[m+12 for m in ms],d,v*.7); s.dr(t,49,70); s.n(t,'timp',ms[0]-12,.6,110)
    def wah(s,t,g=1): [s.n(t+q*.30,'mute',m,(.26,.26,.26,1.1)[q],100*g) for q,m in enumerate((58,57,56,55))]
    def rim(s,t): s.dr(t,38,90); s.dr(t+.14,45,96); s.dr(t+.36,49,96); s.dr(t+.36,36,96)
    def music(s):
        out=np.zeros((s.N,2))
        for inst in sorted({(x[1],round(x[5]*5)/5) for x in s.notes}):
            y=TS.Synth(samplerate=SR); f=y.sfload('/home/claude/sf/mg.sf2'); drum=inst[0]=='drum'
            if drum: y.program_select(9,f,128,0)
            else: y.program_select(0,f,0,P[inst[0]])
            c=9 if drum else 0; ev=[]
            for t,i,m,d,v,p in s.notes:
                if (i,round(p*5)/5)==inst and t<s.D: ev+=[(max(0,t),1,m,v),(max(0,t)+d,0,m,0)]
            ev.sort(key=lambda e:(e[0],e[1])); cur=0; buf=[]
            for t,on,m,v in ev:
                i=min(s.N,int(t*SR))
                while i-cur>0: q=min(i-cur,48000); buf.append(np.frombuffer(bytes(y.generate(q)),np.float32).reshape(-1,2)); cur+=q
                (y.noteon(c,int(m),v) if on else y.noteoff(c,int(m)))
            while s.N-cur>0: q=min(s.N-cur,48000); buf.append(np.frombuffer(bytes(y.generate(q)),np.float32).reshape(-1,2)); cur+=q
            a=np.concatenate(buf)[:s.N].astype(np.float64); out+=a*[math.sqrt((1-inst[1])/2)*1.414,math.sqrt((1+inst[1])/2)*1.414]
        for a,b in s.cuts:
            i,j=int(a*SR),min(s.N,int(b*SR)); f=int(.025*SR); w=np.zeros(max(0,j-i)); w[:f]=np.linspace(1,0,f)[:len(w)]; out[i:j]*=w[:,None]
        return out
    def whips(s,EDL):
        for i,e in enumerate(EDL):
            t,tr=e[0],e[5]
            if tr in('whipl','whipr','up'): s.S(('whoosh-fast-medium','swish-medium','whoosh-fast-soft')[i%3],t-.13,.42,.3 if tr=='whipr' else -.3)
            elif tr=='zoom': s.S('whoosh-fast-hard',t-.15,.40); s.S('impact-medium-soft',t,.35)
            elif tr=='flash': s.S('impact-deep-firm',t,.6)
    def finish(s):
        nm=s.name; m=s.music(); m/=max(1e-6,np.abs(m).max()); v=np.load(f'/home/claude/toonml/{nm}/voice.npy'); v=np.pad(v,(0,max(0,s.N-len(v))))[:s.N]
        V=np.fft.rfft(v); w=np.fft.rfftfreq(s.N,1/SR); V*=1/(1+(80/np.maximum(w,1))**4); NV=__import__('os').path.exists(f'/home/claude/toonml/{nm}/newvo'); V*=1+(.18 if NV else .45)*np.exp(-((w-3200)/1500)**2)+(.12 if NV else .25)*np.exp(-((w-7500)/2500)**2); v=np.fft.irfft(V,s.N); v/=np.abs(v).max(); v=v if NV else np.tanh(1.7*v)/np.tanh(1.7)
        e=np.convolve(np.abs(v),np.ones(4800)/4800,'same'); e=np.clip(e/.10,0,1); import vfx; vs=vfx.treat(v,SR,nm)
        # one small room for the effects
        k=rng.normal(0,1,(int(SR*.35),2))*np.exp(-np.arange(int(SR*.35))/SR*17)[:,None]*.010
        for c in (0,1): s.fx[:,c]+=np.fft.irfft(np.fft.rfft(s.fx[:,c],2*s.N)*np.fft.rfft(k[:,c],2*s.N),2*s.N)[:s.N]*.6
        out=m*.52*s.mg*(1-.62*e)[:,None]+s.fx*.95*s.fg*(1-.45*e)[:,None]+vs*.95; out=np.tanh(out*.9); f=int(.06*SR); out[-f:]*=np.linspace(1,0,f)[:,None]; out/=np.abs(out).max()/.92
        q=wave.open(f'/home/claude/toonml/{nm}/mix.wav','wb'); q.setnchannels(2); q.setsampwidth(2); q.setframerate(SR); q.writeframes((out*32767).astype('<i2').tobytes()); q.close()
        r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9); sp=e>.6; print('voice over the rest %.1f dB'%(r(v[sp]*.95)-r((m*.52*s.mg*(1-.62*e)[:,None]+s.fx*.95*s.fg*(1-.45*e)[:,None])[sp].mean(1))),'| music rms %.1f fx rms %.1f'%(r(m*.52),r(s.fx*.95)))
