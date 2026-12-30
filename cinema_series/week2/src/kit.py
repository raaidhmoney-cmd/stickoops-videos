"""StickOops film kit: natural motion, camera and cut list, moves between shots, live captions, render"""
import cv2, loyal as Lo, diary as Di
from diary import *
from rig import BOSS,STEVE,PRIEST,DEAD,widow,mom,model
import random
def nz(t,k):
    """smooth 1-D noise"""
    i=math.floor(t); f=t-i; f=f*f*(3-2*f); h=lambda n:random.Random(n*7919+k*104729).uniform(-1,1); return h(i)*(1-f)+h(i+1)*f
def spring(a,f=3.2,z=5.5): return 1-math.exp(-z*a)*math.cos(2*math.pi*f*a) if a>0 else 0
def blinkn(t,k):
    # one blink per ~1.7 s at uneven times; shuts in 2 frames, opens in 4
    i=math.floor(t/1.7); b=(i+random.Random(i*31+k).uniform(.15,.8))*1.7; u=t-b
    return 1 if not 0<=u<.20 else (1-u/.06 if u<.06 else (u-.06)/.14)
def dart(t,k):
    i=math.floor(t/.62); j=lambda n:random.Random(n*53+k).uniform(-1,1); u=cl((t-i*.62)/.05); return j(i-1)*(1-u)+j(i)*u
_lit=Di.lit
def lit2(c,fn,p,t,x,y,sc,flip,**k):
    p=dict(p); g=p.get('guy'); who=(fn.__name__,(g or {}).get('face') or str((g or {}).get('skin'))); sd=sum(map(ord,str(who)))%97; dead=False
    ph=sd*.7; br=math.sin(2*math.pi*t*(.34 if not dead else .5)+ph); br=br if br>0 else br*.6          # in-breath fuller than the out-breath
    if 'sq' in p: p['sq']=p['sq']*(1+(.011 if not dead else .006)*br)
    still_=dead and p.get('eye',0)<.05
    am=.25 if still_ else 1
    if 'hy' in p: p['hy']+=-2.6*am*math.sin(2*math.pi*t*.34+ph-.6)+1.2*am*nz(t*1.7,sd+1)
    if 'hx' in p: p['hx']+=2.4*am*nz(t*1.1,sd+2)
    p['hr']=p.get('hr',0)+1.9*am*nz(t*.9,sd+3)
    sp=p.get('m',0) if p.get('mouth')=='talk' else max(0,p.get('talk',-1) or 0)
    if sp>.07 and 'hy' in p: p['hy']+=7*sp; p['hr']+=2.6*sp*nz(t*4,sd+4)     # the head drives the stressed syllables
    if not still_ and p.get('eye',0)>.2 and not p.get('noblink'):
        p['eye']*=blinkn(t,sd); p['px']=p.get('px',0)+.09*dart(t,sd); p['py']=p.get('py',0)+.05*dart(t+.2,sd+9)
    if 'sway' in p: p['sway']+=7*nz(t*.8,sd+5)
    for q in ('armL','armR'):
        if q in p and not dead: p[q]=(p[q][0]+3.0*nz(t*.9,sd+6),p[q][1]-3.2*math.sin(2*math.pi*t*.34+ph-.35))
    _lit(c,fn,p,t,x,y,sc,flip,**k)
lit=lit2
OV=[None]; EDL=[]; ET=[]; INS={}; SHK={}; FASTW=[]; KEY=set(); CHK=[]; CAPEND={}; TLD={}; CAPY=[]; OVER=[None]
def scene(c,setn,fn,t,dof=False,pre=None,bgz=None,cam_=None):
    """one camera for set and cast; bgz scales only the background (dolly zoom)"""
    cx,cy,z,rot=cam_ or OV[0] or (540,960,1,0); im,b,r=Lo.st(setn); c.save(); cam(c,cx,cy,z*(bgz or 1),rot,.84); c.drawImageRect(b if dof else im,r,LQ); c.restore(); pre and pre(c); c.save(); cam(c,cx,cy,z,rot); fn(c); c.restore()
def V(x,y,z,r=0,sy=680): return (x,y+(960-sy)/z,z,r)
def setup(tl,edl,ins,key,shk={},fast=(),capend={}):
    TLD.update(tl); EDL[:]=edl; ET[:]=[e[0] for e in edl]+[tl['D']]; INS.clear(); INS.update(ins); KEY.clear(); KEY.update(key); SHK.clear(); CAPEND.clear(); CAPY.clear(); OVER[0]=None; SHK.update(shk); FASTW[:]=fast; CAPEND.update(capend); Lo.TL=tl; CHK[:]=Lo.chunks()
TAU=[None]
def env_(t,who):
    t=TAU[0] if TAU[0] is not None else t
    for l in TLD['lines']:
        if l['t0']<=t<=l['t1']+.05: return TLD['env'][min(int(t*60),len(TLD['env'])-1)] if (l['spk'] or '')==who else 0
    return 0
def WT(li,wi): return TLD['lines'][li]['words'][wi][1]
def curcam(e,a,d):
    A,B=e[2],e[3]
    if A is None: return None
    m=e[4]; k=cl(a/d)
    if m=='c': k=.86*bk(cl(a/.17),1.3)+.14*cl(a/d)
    elif m=='e': k=eo(a/.32)
    elif m=='x': k=cl(a/d)**2.4
    q=[lerp(x,y,k) for x,y in zip(A,B)]; q[0]+=2.2*math.sin(a*5.1+e[0]); q[1]+=2.0*math.sin(a*6.3+2*e[0])
    s_=SHK.get(e[1],lambda t,a:0)(e[0]+a,a)
    if e[4]=='c' and a<.4: s_+=9*max(0,1-a/.35)**2
    q[0]+=.8*s_*math.sin(a*51); q[1]+=.8*s_*math.cos(a*44); return tuple(q)
def raw(t):
    i=max(k for k in range(len(EDL)) if t>=ET[k]-1e-6); e=EDL[i]; a=t-ET[i]; d=ET[i+1]-ET[i]; s=skia.Surface(W,H); c=s.getCanvas(); c.clear(skia.ColorBLACK); OV[0]=curcam(e,a,d); j=i
    while j and EDL[j-1][1]==e[1]: j-=1
    k=i
    while k+1<len(EDL) and EDL[k+1][1]==e[1]: k+=1
    INS[e[1]](c,t,t-ET[j],ET[k+1]-ET[j]); OV[0]=None; return s.toarray(colorType=skia.kRGB_888x_ColorType)[:,:,:3].copy()
TR={'whipl':(-1,0),'whipr':(1,0),'up':(0,1)}; WD=.115
def slide(f,dx,dy,bl):
    f=cv2.warpAffine(f,np.float32([[1,0,dx],[0,1,dy]]),(W,H),borderMode=cv2.BORDER_REFLECT_101); n=int(bl)|1
    return cv2.blur(f,(n,1) if dx else (1,n)) if n>3 and (dx or dy) else f
def zoomb(f,z,sp):
    ac=np.zeros_like(f,np.uint16)
    for q in range(6): m=cv2.getRotationMatrix2D((W/2,H*.40),0,z*(1+sp*q/6)); ac+=cv2.warpAffine(f,m,(W,H),borderMode=cv2.BORDER_REPLICATE)
    return (ac//6).astype(np.uint8)
def post(t):
    f=None; n=min(range(1,len(EDL)),key=lambda k:abs(ET[k]-t)); u=t-ET[n]; tr=EDL[n][5]
    e=max(k for k in range(len(EDL)) if t>=ET[k]-1e-6)
    n_=5 if EDL[e][4] in 'ce' and t-ET[e]<.17 else max([q[2] for q in FASTW if q[0]<=t<q[1]] or [1])
    if n_>1 and not SHARP: nx=ET[e+1]-.002; ac=sum(raw(min(t+q/n_/FPS*.5,nx)).astype(np.uint16) for q in range(n_)); f=(ac//n_).astype(np.uint8)
    else: f=raw(t)
    if SHARP:      # owner, 31 Dec: no blur anywhere -> clean cuts, one crisp punch-in
        if tr in ('zoom','flash') and 0<=u<.10: f=cv2.warpAffine(f,cv2.getRotationMatrix2D((W/2,H*.40),0,1+.05*(1-u/.10)),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    elif tr in TR and abs(u)<WD:
        x,y=TR[tr]; k=1-abs(u)/WD; o=k**2.2*.62; sg=-1 if u<0 else 1; f=slide(f,sg*x*o*W,sg*y*o*H,30+230*k**1.4)
    elif tr=='zoom' and abs(u)<.10:
        k=1-abs(u)/.10; f=zoomb(f,1+(.55 if u<0 else .30)*k**2,.22*k)
    elif tr=='fade' and abs(u)<.13: f=(f*(abs(u)/.13)).astype(np.uint8) if u<0 else (f*min(1,.25+u/.13)).astype(np.uint8)
    elif tr=='flash' and -.001<=u<.14:
        k=1-u/.14; f=zoomb(f,1+.35*k**2,.20*k); f=np.clip(f.astype(np.float32)+np.float32([255,236,170])*(.50*k**1.6),0,255).astype(np.uint8)
    return f
SHARP=os.environ.get('SHARP','1')=='1'
CLEAN=os.environ.get('CLEAN','1')=='1'
def cap3(c,t):
    """owner, 25 Dec: plain white captions at 70% of the height, only what is said"""
    for i,ch in enumerate(CHK):
        s0=ch[0][1]-.04 if (i or ch[0][1]>.15) else -1; nx=CHK[i+1][0][1]-.05 if i+1<len(CHK) else 1e9; end=min(nx,ch[-1][2]+.22,CAPEND.get(ch[-1][0],1e9))
        if not(s0<=t<end): continue
        w=' '.join(q[0] for q in ch); f=skia.Font(TF,86); sz=(86 if H>W else 78)*min(1,900/f.measureText(w)); k=lerp(.90,1,ez(cl((t-s0)/.07))); c.save(); c.translate(W/2,H*next((y for t0,t1,y in CAPY if t0<=ch[0][1]<t1),.70 if H>W else .875)); c.scale(k,k); text(c,w,0,sz*.35,sz,'#ffffff','#000000',sz*.17,sh=sz*.05); c.restore(); return
def cap2(c,t):
    if CLEAN: return cap3(c,t)
    for i,ch in enumerate(CHK):
        s0=ch[0][1]-.04 if i else -1; nx=CHK[i+1][0][1]-.05 if i+1<len(CHK) else 1e9; end=min(nx,ch[-1][2]+.30)
        end=min(end,CAPEND.get(ch[-1][0],1e9))
        if not(s0<=t<end): continue
        ei=max(k for k in range(len(EDL)) if max(ch[0][1],0)>=ET[k]-.10); y=EDL[ei][6]; words=[w[0].upper().rstrip(',') for w in ch]; key=[w[0] in KEY for w in ch]; sz=136 if H>W else 112
        while True:
            f=skia.Font(TF,1); szs=[sz*(1.16 if k_ else .94) for k_ in key]; ws=[(f.setSize(q),f.measureText(w))[1] for q,w in zip(szs,words)]; sp=sz*.27; tot=sum(ws)+sp*(len(ws)-1)
            if tot<=960: break
            sz-=3
        x=W/2-tot/2
        for w,ww,q,k_,(rw,s,e_) in zip(words,ws,szs,key,ch):
            b=t-(s-.04) if (i or s>.15) else 1
            if b>=0:
                k=lerp(.35,1,bk(cl(b/.13),1.9 if k_ else 1.5)); c.save(); c.translate(x+ww/2,y+(1-cl(b/.10))*34); c.rotate((-7 if k_ else 0)*(1-cl(b/.16))); c.scale(k,k)
                text(c,w,0,q*.35,q,'#ffe14a' if k_ else '#ffffff','#050505',q*.25,sh=q*.08); c.restore()
            x+=ww+sp
        return
# ------------------------------------------------ the StickOops look: one grade for every film
_x=np.arange(256)/255.; _s=lambda k:_x+k*(_x-.5)*_x*(1-_x)*4            # soft S curve
_lut=np.dstack([np.clip(v*255,0,255).astype(np.uint8) for v in (_s(.24)+.010*_x**2-.006*(1-_x)**2,_s(.22),_s(.18)+.030*(1-_x)**2*_x**.35-.008*_x**2)])
_sat=np.float32([[1.09,-.07,-.02],[-.03,1.05,-.02],[-.03,-.06,1.09]])
_rg=np.random.RandomState(5); _gr=[cv2.GaussianBlur(_rg.normal(0,1,(H,W)).astype(np.float32),(0,0),.8) for _ in range(4)]; _gr=[np.dstack([np.clip(8+g/g.std()*2.1,0,16).astype(np.uint8)]*3) for g in _gr]
_yy,_xx=np.mgrid[0:H//4,0:W//4]; _v=1-.17*np.clip((np.hypot((_xx-W/8)/(W/8),(_yy-H/9)/(H/7.2))-.72)/.75,0,1)**1.6; _v=np.dstack([cv2.resize((_v*255).astype(np.uint8),(W,H),interpolation=cv2.INTER_CUBIC)]*3)
def grade(f,t=0):
    f=cv2.transform(cv2.LUT(f,_lut),_sat); q=cv2.resize(f,(W//4,H//4),interpolation=cv2.INTER_AREA); b=cv2.GaussianBlur(cv2.subtract(q,(206,206,206,0)),(0,0),17); b=cv2.resize(b,(W,H),interpolation=cv2.INTER_LINEAR); b=cv2.transform(b,np.float32([[1.5,0,0],[0,1.25,0],[0,0,1.05]])); f=cv2.add(f,cv2.multiply(b,cv2.subtract((255,255,255,0),f),scale=1/255.))      # warm bloom from lights and eyes
    f=cv2.multiply(f,_v,scale=1/255.); g=_gr[int(t*FPS)%4]; return cv2.subtract(cv2.add(f,g),(8,8,8,0))
def frame(t):
    f=grade(post(t),t); lid=t>=ET[-2]
    if lid and not CLEAN: return f
    rgba=np.dstack([f,np.full((H,W,1),255,np.uint8)]).copy(); s=skia.Surface(W,H); c=s.getCanvas(); c.drawImage(skia.Image.fromarray(rgba,colorType=skia.kRGBA_8888_ColorType),0,0); OVER[0] and OVER[0](c,t); cap2(c,t)
    return s.toarray(colorType=skia.kRGB_888x_ColorType)[:,:,:3].copy()
def run(a,b,out):
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',out],stdin=subprocess.PIPE)
    for f in range(a,b): p.stdin.write(np.ascontiguousarray(frame(f/FPS)).tobytes())
    p.stdin.close(); assert p.wait()==0
def sheet(ts,out,cols=8 if H>W else 5,w=300 if H>W else 480):
    ims=[cv2.resize(frame(t)[:,:,::-1],(w,w*H//W),interpolation=cv2.INTER_AREA) for t in ts]
    for im,t in zip(ims,ts): cv2.putText(im,f'{t:.2f}',(6,20),0,.55,(0,0,0),4); cv2.putText(im,f'{t:.2f}',(6,20),0,.55,(255,255,255),1)
    while len(ims)%cols: ims.append(np.zeros_like(ims[0]))
    cv2.imwrite(out,np.vstack([np.hstack(ims[i:i+cols]) for i in range(0,len(ims),cols)]))
def main():
    if sys.argv[1]=='mid': lo,hi=int(sys.argv[2]),int(sys.argv[3]); sheet([ET[i]+.62*(ET[i+1]-ET[i]) for i in range(len(EDL))][lo:hi],sys.argv[4])
    else: sheet([float(x) for x in sys.argv[1].split(',')],sys.argv[2])
