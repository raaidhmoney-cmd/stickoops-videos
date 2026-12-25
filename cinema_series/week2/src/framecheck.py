import subprocess,sys,numpy as np
W,H=108,192
def fr(p,w=W,h=H):
    b=subprocess.run(['ffmpeg','-v','error','-i',p,'-vf',f'scale={w}:{h}:flags=area','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    return np.frombuffer(b,np.uint8).reshape(-1,h,w,3).astype(np.int16)
def runs(m):
    o=[];s=None
    for i,x in enumerate(list(m)+[False]):
        if x and s is None:s=i
        if not x and s is not None:o.append((s,i-1));s=None
    return o
for p in sys.argv[1:]:
    wide='16x9' in p
    f=fr(p,192,108) if wide else fr(p)
    n=len(f); d1=np.abs(f[1:]-f[:-1]).mean((1,2,3)); d2=np.abs(f[2:]-f[:-2]).mean((1,2,3))
    lum=f.mean((1,2,3))
    glitch=[i+1 for i in range(n-2) if d1[i]>9 and d1[i+1]>9 and d2[i]<0.45*min(d1[i],d1[i+1])]
    cuts=[i+1 for i in range(1,n-2) if d1[i]>18 and d1[i]>2.2*max(d1[i-1],d1[i+1])]
    short=[(a,b-a) for a,b in zip([0]+cuts,cuts+[n]) if b-a<10]
    froz=[(a/30,(b-a+1)/30) for a,b in runs(d1<0.05) if b-a+1>=12]
    print(p.split('/')[-1],'frames',n,'cuts',len(cuts),'| 1-frame glitches',[round(g/30,2) for g in glitch],'| shots <10 fr',[(round(a/30,2),l) for a,l in short],'| frozen >=0.4s',[(round(a,2),round(l,2)) for a,l in froz],'| dark<25',[(round(a/30,2),b-a+1) for a,b in runs(lum<25)],'| white>245',[(round(a/30,2),b-a+1) for a,b in runs(lum>245)],'| lum mean %.0f first %.0f'%(lum.mean(),lum[0]))
