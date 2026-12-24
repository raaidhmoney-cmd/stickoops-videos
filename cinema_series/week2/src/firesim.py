import ctypes as ct,numpy as np,cv2,time
f32=np.ctypeslib.ndpointer(np.float32,flags='C'); L=ct.CDLL('/home/claude/toonml/spider/libfire.so'); L.f_step.argtypes=[f32]+[ct.c_float]*5; L.f_get.argtypes=[f32,f32]
CW,CH=320,330; CS=4; X0,Y0=-100,120           # world box of the fire
def main():
    L.f_init(CW,CH); rng=np.random.default_rng(2); nf=380; T=np.zeros((nf,CH,CW),np.uint8); S=np.zeros_like(T); t0=time.time(); a=np.zeros((CH,CW),np.float32); b=a.copy()
    src=[]                       # (x,y,halfwidth,strength) in world units: roof edges, windows, door, chimney side
    for x in range(200,900,50): src.append((x,760-abs(x-540)*-.62+0,34,1.0))
    src+=[(350,1010,56,1.2),(730,1010,56,1.2),(540,1240,60,1.0),(350,1230,46,.8),(740,1230,46,.8)]
    for f in range(-70,nf):
        for s in range(3):
            t=f/30+s/90; em=np.zeros((CH,CW),np.float32)
            for k,(x,y,w,g) in enumerate(src):
                fl=.55+.45*np.sin(t*(5+k%4)+k*1.7)*np.sin(t*2.3+k); cx=int((x-X0)/CS); cy=int((y-Y0)/CS); r=int(w/CS); em[cy-3:cy+3,max(1,cx-r):cx+r]+=1.7*g*max(.15,fl)*(.6+.4*rng.random())
            if f>-70: L.f_step(em,1/90.*1.0,980.,9.,.80,60*np.sin(t*.7)+30)
        if f>=0: L.f_get(a,b); T[f]=np.clip(a*160,0,255); S[f]=np.clip(b*190,0,255)
    np.savez('/home/claude/toonml/spider/fire.npz',T=T,S=S); print('s',time.time()-t0,T.max(),S.max(),[float(T[i].mean()) for i in (0,100,200,379)])
    im=[cv2.applyColorMap(T[i],cv2.COLORMAP_HOT) for i in (0,60,61,62,150,300)]; im2=[cv2.applyColorMap(S[i],cv2.COLORMAP_BONE) for i in (0,60,61,62,150,300)]; cv2.imwrite('/home/claude/toonml/spider/f.png',np.vstack([np.hstack(im),np.hstack(im2)]))
if __name__=='__main__': main()
