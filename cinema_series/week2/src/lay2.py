"""python3 lay2.py NAME D t1,t2,...   places every line of NAME/script.txt"""
import sys,json,re,wave,numpy as np
n,D,AT=sys.argv[1],float(sys.argv[2]),[float(x) for x in sys.argv[3].split(',')]; d=json.load(open(n+'/m1_words.json'))['words']; w=wave.open(n+'/m1.wav'); sr=w.getframerate(); a=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float).reshape(-1,w.getnchannels()).mean(1)/32768
L=[l.strip() for l in open(n+'/script.txt') if l.strip()]; assert len(L)==len(AT),(len(L),len(AT)); aud=np.zeros(int(sr*(D+1))); i=0; out=[]
for t0,l in zip(AT,L):
    tag,txt=re.match(r'\[(.*?)\]\s*(.*)',l).groups(); sp=tag.split(':')[0]; k=len(txt.split()); q=d[i:i+k]; i+=k; s=max(0,q[0]['s']-.05); e=q[-1]['e']+.12; x=a[int(s*sr):int(e*sr)].copy(); f=int(.012*sr); x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f); r=np.sqrt((x**2).mean()); x*=min(2.4,.085/r)*(1.2 if 'shout' in tag else 1); p=int(t0*sr); aud[p:p+len(x)]+=x
    out.append(dict(line=txt,t0=round(t0,3),t1=round(t0+len(x)/sr,3),spk=sp,words=[(z['w'],round(t0+z['s']-s,3),round(t0+z['e']-s,3)) for z in q]))
assert i==len(d),(i,len(d)); aud=aud[:int(D*sr)]; en=[float(np.sqrt(np.mean(aud[max(0,int((k/60-.02)*sr)):int((k/60+.03)*sr)+1]**2))) for k in range(int(D*60)+2)]; m=max(en); json.dump(dict(D=D,lines=out,env=[min(1,x/m*1.6) for x in en]),open(n+'/tl.json','w')); np.save(n+'/voice.npy',aud)
for o in out: print(o['t0'],o['t1'],o['spk'],o['line'])
