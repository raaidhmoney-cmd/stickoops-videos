"""choreography of the blanket: who holds it, where, when. Runs once, saves every frame"""
import sys,os,math,numpy as np; WIDE=bool(os.environ.get('WIDE')); sys.path.insert(0,'/home/claude/toonml/war'); import clothpy as C
SIMF='/home/claude/toonml/war/sim%s.npy'%('_w' if WIDE else ''); FPS=30; D=60.0; X0,Y0=25.5,1058.; NX,NY=C.NX,C.NY
cl=lambda x:0. if x<0 else 1. if x>1 else x
ez=lambda x:(lambda x:x*x*(3-2*x))(cl(x)); eo=lambda x:1-(1-cl(x))**3
def key(t,K):
    if t<=K[0][0]: return K[0][1]
    for (a,va,_),(b,vb,e) in zip(K,K[1:]):
        if t<b: return va+(vb-va)*e((t-a)/(b-a))
    return K[-1][1]
lin=lambda x:cl(x)
# where the bodies are (feet x), shared with the drawing
def tug(t): return 150*math.sin(2*math.pi*.82*(t-11.3))*ez((t-11.2)/.5)*(1-ez((t-14.1)/.2)) if t<14.4 else 0
def strain(t): return ez((t-32.6)/.8) if t<36 else 0
def LX(t): return key(t,[(0,268,ez),(.3,268,ez),(.55,250,eo),(1.2,268,ez),(18.62,268,ez),(18.80,215,eo),(19.6,250,ez),(22.6,270,ez),(23.1,335,ez),(25.2,335,ez),(26.0,300,ez),(31.4,300,ez),(36.0,270,ez),(36.35,-420,eo),(38.0,-420,ez),(38.9,268,ez),(44.4,268,ez),(45.6,322,ez),(53.0,322,ez),(53.1,286,ez)])+.32*tug(t)-10*strain(t)*(1+.3*math.sin(t*53))
def MX(t): return key(t,[(0,816,ez),(14.40,770,ez),(14.62,900,eo),(14.95,1420,lin),(15.9,1420,ez),(16.6,816,ez),(26.95,816,ez),(27.25,840,ez),(27.6,925,eo),(28.9,925,ez),(29.2,816,lin),(31.4,790,ez),(36.0,820,ez),(36.35,1520,eo),(38.2,1520,ez),(39.1,816,ez),(44.6,816,ez),(45.8,772,ez),(53.0,772,ez),(53.1,806,ez)])+.32*tug(t)+10*strain(t)*(1+.3*math.sin(t*47+1))
def foot(t): return key(t,[(16.9,720,ez),(17.2,690,ez),(18.55,372,ez),(18.62,330,eo),(19.0,640,eo)]) if 16.9<t<19.0 else None
def dome(t):
    if 23.15<t<25.25: h=330*ez((t-23.15)/1.2)*(1-ez((t-24.9)/.35)); return (565,1400,400,360,h*(1+.05*math.sin(t*75)))
    return (0,0,1,1,0)
A=lambda a,b,c,d:[j*NX+i for j in range(c,d) for i in range(a,b)]
# (t0,t1,nodes,[(t,x,y,z)...],gather)  path of the middle of the grip; first point None = wherever the cloth is
T=lambda t:tug(t)
GR=[
 (.30,7.55,A(25,30,0,3),[(.30,None),(.36,None),(.62,170,1110,150),(.85,205,1120,95)],.8),
 (.34,1.15,A(25,30,22,25),[(.34,None),(.68,150,1540,140),(.95,170,1560,80)],.9),
 (7.95,10.65,A(45,50,0,3),[(7.95,None),(8.15,None),(8.75,'+90',1100,110),(9.05,'+90',1100,110),(9.85,1000,1090,130),(10.3,1010,1080,80)],.9),
 (8.6,10.5,A(45,50,24,27),[(8.6,None),(9.9,1000,1560,90),(10.3,1010,1570,70)],.9),
 (10.85,14.45,A(33,38,0,3),[(10.85,None),(11.2,775,1105,110),(99,775,1105,110)],.8),
 (10.70,18.62,A(11,16,0,3),[(10.70,None),(11.1,325,1105,110),(14.35,300,1105,110),(14.62,120,1125,170),(14.95,170,1125,95),(99,170,1125,95)],.8),
 (14.42,15.3,A(16,22,22,26),[(14.42,None),(14.75,170,1540,140),(15.0,190,1550,80)],.9),
 (19.25,22.9,A(44,49,0,3),[(19.25,None),(19.35,None),(19.85,985,1090,170),(20.15,1000,1085,85)],.9),
 (19.30,20.6,A(44,49,24,27),[(19.30,None),(19.95,985,1560,150),(20.3,1000,1560,80)],.9),
 (22.5,25.2,A(9,14,0,3),[(22.5,None),(23.0,330,1085,95),(99,330,1085,95)],.9),
 (26.95,27.62,A(31,36,0,4),[(26.95,None),(27.05,None),(27.34,560,1010,330),(27.58,330,1100,200)],1.),
 (26.98,27.70,A(44,49,14,18),[(26.98,None),(27.36,700,1250,360),(27.66,430,1350,160)],1.),
 (28.0,29.15,A(24,29,0,3),[(28.0,None),(28.3,300,1100,90),(99,300,1100,90)],.9),
 (31.0,36.0,A(11,16,0,3),[(31.0,None),(31.3,325,1110,110),(32.6,322,1110,110),(33.6,286,1105,120),(36.0,262,1100,130)],.75),
 (31.0,36.0,A(33,38,0,3),[(31.0,None),(31.3,768,1110,110),(32.6,772,1110,110),(33.6,810,1105,120),(36.0,836,1100,130)],.75),
 (36.0,36.55,A(11,16,0,3),[(36.0,None),(36.30,-60,1060,260),(36.55,-90,1080,150)],1.) if not WIDE else (36.0,38.2,A(11,16,0,3),[(36.0,None),(36.28,-120,1020,260),(36.55,-400,1110,-60),(99,-400,1110,-60)],1.),
 (36.0,36.55,A(33,38,0,3),[(36.0,None),(36.30,1140,1060,260),(36.55,1170,1080,150)],1.) if not WIDE else (36.0,38.2,A(33,38,0,3),[(36.0,None),(36.28,1200,1020,260),(36.55,1480,1110,-60),(99,1480,1110,-60)],1.),
 (38.35,41.2,A(11,16,0,3),[(38.35,None),(39.0,240,1110,120),(99,240,1110,90)],.9),
 (38.35,40.5,A(9,14,22,25),[(38.35,None),(39.05,240,1500,120),(99,240,1510,80)],.9),
 (38.55,41.2,A(33,38,0,3),[(38.55,None),(39.2,840,1110,120),(99,840,1110,90)],.9),
 (38.55,40.5,A(35,40,22,25),[(38.55,None),(39.25,840,1500,120),(99,840,1510,80)],.9),
 (44.6,48.9,A(14,19,0,3),[(44.6,None),(45.8,440,1110,120),(99,440,1112,92)],.9),
 (44.8,48.9,A(30,35,0,3),[(44.8,None),(46.0,640,1105,140),(99,640,1108,112)],.9),
 (44.8,47.0,A(14,19,22,25),[(44.8,None),(46.0,430,1520,120),(99,430,1520,85)],.9),
 (44.8,47.0,A(30,35,22,25),[(44.8,None),(46.1,650,1520,140),(99,650,1520,100)],.9),
 (49.9,53.0,A(13,17,39,42),[(49.9,None),(50.25,500,1830,140),(50.6,505,1900,120),(50.9,505,1890,110),(51.35,510,2050,110),(51.6,510,2045,100),(52.1,515,2300,100),(52.6,520,2640,80),(53.0,520,2900,60)],.6),
 (49.9,53.0,A(30,34,39,42),[(49.9,None),(50.25,560,1830,150),(50.6,555,1900,130),(50.9,555,1890,120),(51.35,550,2050,120),(51.6,550,2045,110),(52.1,545,2300,110),(52.6,540,2640,90),(53.0,540,2900,60)],.6),
]
RIP=36.0; CUTJ=np.int32([24+int(round(1.7*math.sin(j*.55)+.5*math.sin(j*1.3+1))) for j in range(NY)])
def bumps(t):
    B=[]
    for x,on in ((LX(t),1),(MX(t),1)):
        if -100<x<1150: B+=[[x,1255,108,190,76],[x,1440,84,130,48]]
    f=foot(t)
    if f: B+=[[f,1470,46,62,66]]+[[lerp_(f,MX(t),q/5),1450,40,46,40] for q in range(1,5)]
    return np.float32(B or [[0,0,1,1,0]])
lerp_=lambda a,b,k:a+(b-a)*k
def run():
    C.init(X0,Y0); SUB=14; st={}; out=np.zeros((int(D*FPS)+2,NX*NY,3),np.float32); hand={}
    e0=np.zeros(5,np.float32)
    for _ in range(420): C._l.cl_step(1/420.,5,bumps(0).ravel(),len(bumps(0)),np.int32([0]),np.float32([[0,0,0]]),0,.05,.99,e0,0.)
    flat=C.get(); ripped=False
    for f in range(len(out)):
        out[f]=C.get(); 
        for s in range(SUB):
            t=(f+s/SUB)/FPS
            if f==int(29.15*FPS)+2 and s==0: C._l.cl_set(np.ascontiguousarray(flat))
            if f==int(27.98*FPS) and s==0: q=flat.copy(); q[:,0]-=262; q[:,2]+=50+14*np.sin(q[:,0]*.021+q[:,1]*.013)+12*np.sin(q[:,1]*.03); C._l.cl_set(np.ascontiguousarray(q,np.float32))
            if f==int(38.2*FPS) and s==0:       # off camera: each of them settles under one half
                q=flat.reshape(NY,NX,3).copy(); L_=np.arange(NX)[None,:]<CUTJ[:,None]
                for m,an,cx,ox in ((L_,.05,268,-26),(~L_,-.07,800,30)): x=q[...,0]-cx; y=q[...,1]-1300; q[...,0]=np.where(m,cx+ox+x*math.cos(an)-y*math.sin(an),q[...,0]); q[...,1]=np.where(m,1300+x*math.sin(an)+y*math.cos(an),q[...,1])
                q[...,2]+=70; C._l.cl_set(np.ascontiguousarray(q.reshape(-1,3),np.float32))
            if not ripped and t>=RIP: C._l.cl_cut(CUTJ); ripped=True
            idx=[];pp=[]; P=None
            for g,(t0,t1,nd,path,ga) in enumerate(GR):
                if not t0<=t<t1: continue
                if P is None: P=C.get()
                if g not in st: st[g]=(P[nd].copy(),P[nd].mean(0))
                q0,m0=st[g]; pts=[(p[0],*(m0 if p[1] is None else ((m0[0]+float(p[1]) if isinstance(p[1],str) else p[1]),p[2],p[3]))) for p in path]; pos=np.array(pts[-1][1:],float)
                if t<=pts[0][0]: pos=np.array(pts[0][1:],float)
                else:
                    for a,b in zip(pts,pts[1:]):
                        if a[0]<=t<b[0]: k=ez((t-a[0])/(b[0]-a[0])) if b[0]<90 else 0; pos=np.array(a[1:],float)*(1-k)+np.array(b[1:],float)*k; break
                if g in (4,5) and t>11.2: pos[0]+=tug(t)
                if g in (13,14) and t>32.8: pos[0]+=7*math.sin(t*61+g)*strain(t); pos[1]+=5*math.sin(t*49)
                rest=np.array([((i%NX)*C.SP,(i//NX)*C.SP,0) for i in nd]); rest-=rest.mean(0); k=ez((t-t0)/.25); off=(q0-m0)*(1-k)+rest*ga*k
                for n_,o in zip(nd,off): idx.append(n_); pp.append(pos+o)
            b=bumps(t); C._l.cl_step(1/420.,6 if t<32.6 or t>36.5 else 9,b.ravel(),len(b),np.int32(idx or [0]),np.float32(pp or [(0,0,0)]),len(idx),.06,.994,np.float32(dome(t)),0.)
    np.save(SIMF,out); print('nan',np.isnan(out).sum(),out.shape)
if __name__=='__main__':
    import time,cv2; t0=time.time(); run(); print('sec',round(time.time()-t0)); o=np.load(SIMF); ims=[]
    for t in (.2,.5,.7,1.5,3,5,7.5,8.7,9.4,10.6,11.5,12.1,14.3,14.7,15.5,17,18.3,19.9,21,22,23.8,24.3,25.8,27.3,28.2,28.7,31.5,35.5,36.15,36.5,38,39.5,41,46.5,48.5,50.6,51.5,52.3):
        im,m=C.draw(o[int(t*30)],(.8,0,108,0,.8,192),CUTJ if t>=RIP else None); bg=np.full((1920,1080,3),(214,206,228),np.uint8); cv2.rectangle(bg,(int(40*.8+108),int(220*.8+192)),(int(1040*.8+108),int(1980*.8+192)),(240,240,252),-1)
        for x in (LX(t),MX(t)): cv2.ellipse(bg,(int(x*.8+108),int(1255*.8+192)),(86,150),0,0,360,(120,120,150),4)
        a=im[...,3:]/255.; q=(im[...,:3]+bg*(1-a)).astype(np.uint8); q=cv2.resize(q,(216,384),interpolation=cv2.INTER_AREA); cv2.putText(q,str(t),(5,20),0,.6,(0,0,0),2); ims.append(q)
    cv2.imwrite('/home/claude/toonml/war/t.png',np.vstack([np.hstack(ims[i:i+10]) for i in range(0,len(ims)//10*10,10)])[:,:,::-1])
