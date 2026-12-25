"""python3 warpatch.py TAG plan|k   frames of Blanket War where the camera shakes; k=0/1 renders every second range"""
import sys,json
import war2film as f; K=f.KT; tag=sys.argv[1]; N=int(json.load(open('war/tl.json'))['D']*30)
def sh(t):
    m=0
    for u in (0,.5/30):
        x=t+u; i=max(k for k in range(len(K.EDL)) if x>=K.ET[k]-1e-6); e=K.EDL[i]; a=x-K.ET[i]; s=K.SHK.get(e[1],lambda t,a:0)(e[0]+a,a)
        if e[4]=='c' and a<.4: s+=9*max(0,1-a/.35)**2
        if e[2] is not None: m=max(m,abs(s))
    return m
F=[i for i in range(N) if sh(i/30)>.35]; R=[]
for i in F:
    if R and i-R[-1][1]<6: R[-1][1]=i+1
    else: R.append([i,i+1])
R=[(max(0,a-1),min(N,b+1)) for a,b in R]
if sys.argv[2]=='plan': print(tag,N,'ranges',len(R),'frames',sum(b-a for a,b in R),[(round(a/30,2),b-a) for a,b in R]); json.dump(R,open(f'war/seg/{tag}_r.json','w'))
else:
    for i,(a,b) in enumerate(R):
        if i%2==int(sys.argv[2]): f.run(a,b,f'war/seg/{tag}p{i}.mp4')
