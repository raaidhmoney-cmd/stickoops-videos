import json,wave,numpy as np
d=json.load(open('m1_words.json')); w=wave.open('m1.wav'); sr=w.getframerate(); ch=w.getnchannels(); a=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float).reshape(-1,ch).mean(1)/32768
L=[l.split('] ')[-1].strip() for l in open('script.txt') if l.strip()]; ws=d['words']; i=0; out=[]; T=0.06
gap=[.20,.24,.62,.10,.50,.26,.42,.10,.36,.20,.40,.50,.42,.46,2.25]
# tighten pauses inside a line to 0.17 s
def tight(q):
    parts=[]; cur=[q[0]]
    for a_,b_ in zip(q,q[1:]):
        if b_['s']-a_['e']>.24: parts.append(cur); cur=[b_]
        else: cur.append(b_)
    return parts+[cur]
aud=np.zeros(sr*45); momphone=np.zeros(sr*45)
for li,(l,g) in enumerate(zip(L,gap)):
    n=len(l.split()); q=ws[i:i+n]; i+=n; xs=[]; W=[]; off=0; f=int(.012*sr); keep=.42 if l.startswith('Burial') else .28 if 'fly' in l else .16
    for pi,pq in enumerate(tight(q)):
        s=max(0,pq[0]['s']-.05); e=pq[-1]['e']+.09; y=a[int(s*sr):int(e*sr)].copy(); y[:f]*=np.linspace(0,1,f); y[-f:]*=np.linspace(1,0,f)
        if pi: xs.append(np.zeros(int((keep-.14+.05)*sr))); off+=keep-.09
        W+=[(z['w'],round(T+off+z['s']-s,3),round(T+off+z['e']-s,3)) for z in pq]; xs.append(y); off+=e-s
    x=np.concatenate(xs); dur=len(x)/sr
    r=np.sqrt((x**2).mean()); x*=min(1.6,.085/r)
    if False:
        X=np.fft.rfft(x); w_=np.fft.rfftfreq(len(x),1/sr); X*=1/(1+(330/np.maximum(w_,1))**6)/(1+(w_/3600)**8); x=np.tanh(np.fft.irfft(X,len(x))*6)/6*1.7
    p=int(T*sr); aud[p:p+len(x)]+=x; out.append(dict(line=l,t0=round(T,3),t1=round(T+dur,3),spk=q[0].get('spk'),words=W)); T+=dur+g
import glob
p0=int(out[-1]['t0']*sr)
for k_,(g_,o_) in enumerate(((.8,.012),(.9,.03),(.8,0),(.8,.02),(.7,.035)),1):
    w2=wave.open(f'n{k_}.wav'); y=np.frombuffer(w2.readframes(w2.getnframes()),'<i2').astype(float).reshape(-1,w2.getnchannels()).mean(1)/32768; q0=np.argmax(np.abs(y)>.02); y=y[max(0,q0-600):]; y=y/np.sqrt((y**2).mean())*.075*g_; p1=p0+int(o_*sr); aud[p1:p1+len(y)]+=y
D=round(T,2); aud=aud[:int(D*sr)]; en=[float(np.sqrt(np.mean(aud[max(0,int((k/60-.02)*sr)):int((k/60+.03)*sr)+1]**2))) for k in range(int(D*60)+2)]; m=max(en)
json.dump(dict(D=D,lines=out,env=[min(1,x/m*1.5) for x in en]),open('tl.json','w')); np.save('voice.npy',aud); print(sr,D); [print(k,o['t0'],o['t1'],o['spk'],o['line']) for k,o in enumerate(out)]
