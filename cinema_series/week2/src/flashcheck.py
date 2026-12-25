import subprocess,sys,numpy as np
def lum(p,w,h):
    b=subprocess.run(['ffmpeg','-v','error','-i',p,'-vf',f'scale={w}:{h}:flags=area','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    f=np.frombuffer(b,np.uint8).reshape(-1,h,w,3)/255.
    f=np.where(f<=.04045,f/12.92,((f+.055)/1.055)**2.4)
    return (f*[.2126,.7152,.0722]).sum(-1)
for p in sys.argv[1:]:
    w,h=(7,4) if '16x9' in p else (4,7)
    L=lum(p,w,h).reshape(-1,w*h); n,m=L.shape
    ev=np.zeros((n,m),bool); ext=L[0].copy(); d=np.zeros(m)
    for t in range(1,n):
        x=L[t]; up=(x-ext>=.1)&(np.minimum(x,ext)<.8); dn=(ext-x>=.1)&(np.minimum(x,ext)<.8)
        a=(up&(d<=0))|(dn&(d>=0)); ev[t]=a; 
        d=np.where(up,1,np.where(dn,-1,d)); 
        ext=np.where(up|dn,x,np.where(d>0,np.maximum(ext,x),np.where(d<0,np.minimum(ext,x),ext)))
    c=np.cumsum(ev,0); win=c.copy(); win[30:]=c[30:]-c[:-30]
    bad=((win/2)>3).mean(1)      # share of picture with >3 flashes in the last second
    r=[]; s=None
    for t in range(n+1):
        b=t<n and bad[t]>.25
        if b and s is None:s=t
        if not b and s is not None: r.append((round(max(0,s-30)/30,1),round(t/30,1),round(float(bad[s:t].max()),2),float(win[s:t].max()/2))); s=None
    print(p.split('/')[-1],'max area',round(float(bad.max()),2),'FAIL '+str(r) if r else 'ok')
