import json,wave,numpy as np
d=json.load(open('m1_words.json'))['words']; w=wave.open('m1.wav'); sr=w.getframerate(); a=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float).reshape(-1,w.getnchannels()).mean(1)/32768
AT=[.95,3.7,6.5,18.95,20.75,25.7,28.05,29.3,39.3,42.0,43.7,53.2,55.8,57.1]; N=[5,6,2,4,2,4,2,6,4,3,1,6,2,3]; SP=[None,'mike','linda','linda','mike','mike','linda',None,'linda','mike','linda','linda','mike','linda']; D=60.0
L=[l.split('] ')[-1].strip() for l in open('script.txt') if l.strip()]; aud=np.zeros(int(sr*(D+1))); i=0; out=[]
for t0,n,sp,l in zip(AT,N,SP,L):
    q=d[i:i+n]; i+=n; s=max(0,q[0]['s']-.05); e=q[-1]['e']+.10; x=a[int(s*sr):int(e*sr)].copy(); f=int(.012*sr); x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f); r=np.sqrt((x**2).mean()); x*=min(1.8,.085/r)*(1.25 if 'freezing' in l else .85 if 'Honey' in l else 1); p=int(t0*sr); aud[p:p+len(x)]+=x; out.append(dict(line=l,t0=round(t0,3),t1=round(t0+len(x)/sr,3),spk=sp,words=[(z['w'],round(t0+z['s']-s,3),round(t0+z['e']-s,3)) for z in q]))
aud=aud[:int(D*sr)]; en=[float(np.sqrt(np.mean(aud[max(0,int((k/60-.02)*sr)):int((k/60+.03)*sr)+1]**2))) for k in range(int(D*60)+2)]; m=max(en); json.dump(dict(D=D,lines=out,env=[min(1,x/m*1.6) for x in en]),open('tl.json','w')); np.save('voice.npy',aud); [print(o['t0'],o['t1'],o['line']) for o in out]
