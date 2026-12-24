"""StickOops acting engine: key poses with follow-through, walking, world cameras, small physics"""
import json,sys
from am3film import *
import kit as KT, rig as RG
from sets import surf
LN='#050505'; _limb=RG.limb
RG.limb=lambda c,a,h,*k,**q:(a,0) if h is None else _limb(c,a,h,*k,**q)
def pick(t,K): return [x for t0,x in K if t>=t0][-1]
def st(t,K,d=.12):
    v=K[0][1]
    for t0,x in K[1:]:
        if t<t0: break
        v=lerp(v,x,bk(cl((t-t0)/d),1.4)) if t<t0+d else x
    return v
def key(t,K):
    if t<=K[0][0]: return K[0][1]
    for a,b in zip(K,K[1:]):
        if t<b[0]: return lerp(a[1],b[1],(b[2] if len(b)>2 else ez)((t-a[0])/(b[0]-a[0])))
    return K[-1][1]
lin_=lambda x:cl(x)
def mixc(a,b,k): return '#'+''.join('%02x'%int(lerp(int(a[i:i+2],16),int(b[i:i+2],16),cl(k))) for i in (1,3,5))
def num(v): return isinstance(v,(int,float)) and not isinstance(v,bool)
def act(t,K,base):
    """K: (time, {param:value}, duration). Numbers and points glide with a small overshoot, words switch."""
    s=dict(base); s['_K']=K
    for k in K:
        t0,q=k[0],k[1]; d=k[2] if len(k)>2 else .16
        if t<t0: break
        u=(t-t0)/d; e=1 if u>=1 else (bk(u,1.3) if d<=.24 else ez(u))
        for n,v in q.items():
            o=s.get(n)
            if num(v) and num(o): s[n]=lerp(o,v,e)
            elif isinstance(v,tuple) and isinstance(o,tuple): s[n]=tuple(lerp(a,b,e) for a,b in zip(o,v))
            else: s[n]=v
    return s
MB=P(smirk=0,mouth='flat',eye=.8,px=.3,armL=(396,1010),armR=(640,1010),handL='fist',handR='fist',bendL=1,bendR=-1,x=540,y=1640,sc=.8,flip=False,rot=0,walk=0,cold=0,tint=0,alpha=1)
LB=LP(eye=.6,mouth='lips',x=540,y=1640,sc=.8,flip=False,rot=0,walk=0,alpha=1)
TH=dict(red=RG.TH_L,blue=dict(RG.TH_L,dress='#7fa8f0',dressD='#4f78c4',shoe='#7fa8f0'),green=dict(RG.TH_L,dress='#2fae8f',dressD='#1c7d66',shoe='#2fae8f'),yellow=dict(RG.TH_L,dress='#ffc21f',dressD='#d3921a',shoe='#e8622a'),pink=dict(RG.TH_L,dress='#ff7fae',dressD='#d3527f',shoe='#ff7fae'),safari=dict(RG.TH_L,dress='#c9a25a',dressD='#98753a',shoe='#7a4a2a'),night=dict(RG.TH_L,dress='#8f6fe0',dressD='#6746b8',shoe='#8f6fe0'))
def headt(c,p,x0): c.translate(500,1365); c.scale(1/math.sqrt(p['sq']),p['sq']); c.translate(-500,-1365); c.translate(500,1130); c.rotate(p['lean']); c.translate(-500,-1130); c.translate(x0+p['hx'],760+p['hy']); c.rotate(p['hr']); c.translate(-x0,-760)
def fixarms(p):
    if p.get('noL'): p['armL']=None; p['handL']='none'
    if p.get('noR'): p['armR']=None; p['handR']='none'
def mikeX(c,p,t):
    p=dict(p); fixarms(p); g=dict(p.get('who') or {}); sk=g.get('skin','#f7ede8'); g['skin']=mixc(sk,p.get('tintc','#ff8f7d'),p['tint']) if p.get('tint') else sk; p['guy']=g; mike(c,p,t)
    if p.get('over_'): c.save(); headt(c,p,500); p['over_'](c,t); c.restore()
def lindaX(c,p,t):
    p=dict(p); fixarms(p); linda(c,p,t,TH[p.get('th','red')])
    if p.get('over_'): c.save(); headt(c,p,505); p['over_'](c,t); c.restore()
def momX(c,p,t): p=dict(p); fixarms(p); mom(c,p,t)
LT=dict(side=-1,warm_='#ffe2a8',dark='#1a1440',a=.30)
def turn(c,x,y,rot,h=420): c.translate(x,y-h); c.rotate(rot); c.translate(-x,-(y-h))
def hits(K):
    """how big a jolt each new pose deserves (cached)"""
    h=HC.get(id(K))
    if h is None:
        h=[]; cur={}
        for k in K:
            q=k[1]; d=0
            for n,w in (('eye',1.1),('brow',.016),('hr',.035),('brow_a',.012),('hy',.02)):
                if n in q and num(q[n]): d+=abs(q[n]-cur.get(n,q[n]))*w; cur[n]=q[n]
            if 'mouth' in q and q['mouth']!=cur.get('mouth'): d+=.22*('mouth' in cur); cur['mouth']=q['mouth']
            for n in ('armL','armR'):
                if n in q and isinstance(q[n],tuple): o=cur.get(n,q[n]); o=o if isinstance(o,tuple) else q[n]; d+=min(.4,math.dist(o,q[n])/500); cur[n]=q[n]
            h.append((k[0],min(1.25,d) if d>.18 else 0,(k[2] if len(k)>2 else .16)))
        HC[id(K)]=h
    return h
HC={}; KEEP=[]
OPENH=dict(mike=((770,800),(300,800)),linda=((730,800),(310,800)),mom=((730,800),(310,800)))
def perf(p,t0_,who,spk):
    """what a real actor adds: wind-up, recoil, hands that talk, brows that stress a word, hair that lags"""
    t=t0_; K=p.get('_K') or []; KEEP.append(K) if K and id(K) not in HC else None; g=p.get('act',1)
    for t0,A,d in hits(K):
        if not A or d>.3: continue
        u=t-t0
        if -.10<u<0: k=math.sin(math.pi*(u+.10)/.20); p['sq']*=1-.055*A*k*g; p['hy']+=13*A*k*g                       # wind up
        elif 0<=u<.55: e=math.exp(-7.5*u)*math.cos(2*math.pi*4.6*u); p['sq']*=1+.075*A*e*g; p['hy']-=20*A*e*g; p['hr']+=3.2*A*math.exp(-6*u)*math.sin(2*math.pi*3.8*u)*g   # recoil
    ts=t; t=KT.TAU[0] if KT.TAU[0] is not None else t
    line=next((l for l in KT.TLD.get('lines',[]) if l['spk']==spk and l['t0']-.14<=t<=l['t1']+.30),None)
    if line and p.get('gest',1):
        W_=line['words']; n=len(W_); env=ez(seg(t,line['t0']-.14,line['t0']+.06))*(1-ez(seg(t,line['t1']-.02,line['t1']+.28)))
        for i,(w,s0,e0) in enumerate(W_):
            u=t-s0
            if -.05<u<.42: st_=1.0 if (w in KT.KEY or w[-1] in '!?') else .42; e=math.sin(math.pi*cl((u+.05)/.30))*math.exp(-2.2*max(0,u)); p['hy']-=17*st_*e*g; p['brow']+=15*st_*e*g; p['hr']+=(3.6 if i%2 else -3.6)*st_*e*g; p['lean']+=(1.8 if p.get('leanf',1) else 0)*st_*e*g; p['sq']*=1+.018*st_*e
        free=lambda q:isinstance(p.get(q),tuple) and p[q][1]>940 and not callable(p.get('hand'+q[-1])) and not p.get('no'+q[-1])
        Rh,Lh=OPENH[who]
        for side,T,ph in (('R',Rh,0),('L',Lh,1)):
            q='arm'+side
            if not free(q) or (side=='L' and n<4 and not line['line'].endswith('!')): continue
            bt=sum(math.sin(math.pi*cl((t-s0+.04)/.34))*math.exp(-1.4*max(0,t-s0)) for i,(w,s0,e0) in enumerate(W_) if i%2==ph or n<4) ; k=env*(.62+.38*min(1,bt)); a=p[q]; p[q]=(lerp(a[0],T[0]+(26 if side=='R' else -26)*min(1,bt),k),lerp(a[1],T[1]-66*min(1,bt),k)-26*math.sin(math.pi*k)); 
            if k>.45: p['hand'+side]='open'
            if side=='L': p['over']=1; p['bendL']=1
            else: p['bendR']=-1 if who!='mike' else -1
    if 'sway' in p and K:
        b=dict(base_=0); o=act(ts-.07,K,{'hr':0,'hx':0,'x':p['x']}); v=(p['hr']-o['hr'])*9+(p['hx']-o['hx'])*1.2; p['sway']+=max(-70,min(70,-v))
    return p
def chr_(c,who,t,p,feet=True,spk=None,lt=None):
    """draw one actor from a pose; mouth from the voice, hair and body follow the movement"""
    p=dict(p); spk=spk or who; e=KT.env_(t,spk)
    p=perf(p,t,who,spk)
    if p['walk']:
        ph=t*p['walk']; A=p.get('stride',62); h=p.get('lift',42); p['footL']=(p['footL'][0]+A*math.sin(ph),1362-h*max(0,math.cos(ph))); p['footR']=(p['footR'][0]-A*math.sin(ph),1360-h*max(0,-math.cos(ph))); p['hy']=p['hy']-12*abs(math.sin(ph)); p['hr']=p['hr']+2.5*math.sin(ph)
    if who in('linda','mom'): p['talk']=e if e>.07 else -1
    elif e>.07: p['mouth']='talk'; p['m']=e; p['smirk']=0
    fn=dict(mike=mikeX,linda=lindaX,mom=momX)[who]; L_=dict(LT); L_.update(lt or {})
    c.save(); p['rot'] and turn(c,p['x'],p['y'],p['rot'],p.get('piv',420)); lit(c,fn,p,KT.TAU[0] if KT.TAU[0] is not None else t,p['x'],p['y'],p['sc'],p['flip'],feet=feet and not p.get('nosh'),**L_); c.restore(); return p
def wpt(p,q):
    """rig point -> world"""
    x,y=q; return (p['x']+(x-500)*p['sc']*(-1 if p['flip'] else 1),p['y']+(y-1365)*p['sc'])
def noodle(c,pts,w,cc=LN):
    """smooth thick line through points"""
    z=skia.Path(); z.moveTo(*pts[0])
    for a,b in zip(pts[1:],pts[2:]): z.quadTo(a[0],a[1],(a[0]+b[0])/2,(a[1]+b[1])/2)
    z.lineTo(*pts[-1]); S(c,z,w,cc)
def world(c,im,b,r,dof=False):
    q=KT.OV[0] or (540,960,1,0); cam(c,*q[:3],q[3]); c.drawImageRect(b if dof else im,r,LQ)
def scr(c,f): c.save(); c.resetMatrix(); f(c); c.restore()
def title(c,a,l1,l2,y=430,s1=132,s2=146):
    if KT.CLEAN: return
    if a<=.08: return
    k=bk(cl((a-.08)/.18),1.1); c.save(); c.resetMatrix(); c.translate(W/2,y); c.scale(k,k); f=skia.Font(TF,1)
    for l,s,yy,cc in ((l1,s1,-60,'#ffffff'),(l2,s2,86,'#ffe14a')):
        f.setSize(s); s=s*min(1,960/f.measureText(l)); text(c,l,0,yy,s,cc,'#050505',s*.27,sh=9)
    c.restore()
def big(c,t,t0,w,x=540,y=800,s=230,dur=.7,rot=-7,c1='#ffffff',c2='#ffe14a'):
    """comic sound word"""
    if KT.CLEAN: return
    a=t-t0
    if not 0<=a<dur: return
    k=bk(cl(a/.12),2.2); o=1-seg(a,dur-.2,dur); f_=skia.Font(TF,s); L_=f_.measureText(w)*.88; s_=s*min(1,980/L_); f_.setSize(s_); c.save(); c.resetMatrix(); c.saveLayer(None,skia.Paint(Alphaf=o)); c.translate(x+9*math.sin(a*90)*(1-cl(a/.4)),y); c.rotate(rot); c.scale(k,k); xx=-f_.measureText(w)/2*.88
    for q,ch in enumerate(w): wd=f_.measureText(ch); text(c,ch,xx+wd/2,(-.1 if q%2 else .09)*s_+s_*.3,s_,c2 if q%2 else c1,LN,s_*.21,sh=s_*.05); xx+=wd*.88
    c.restore(); c.restore()
def puff(c,t,t0,x,y,s=1,cc='#ffffff',n=9,d=.7):
    u=(t-t0)/d
    if 0<=u<1: [c.drawCircle(x+s*(40+190*eo(u))*math.cos(q*2.4),y+s*(30+90*eo(u))*math.sin(q*2.4)*.6-s*50*u,s*(18+42*u)*(1-.2*(q%3)),blur(pt(cc,.75*(1-u)),6*s)) for q in range(n)]
def imp(t,q,g,k=5): return g*math.exp(-k*(t-q)) if t>=q else 0
def spark(c,x,y,a,s=1): star_(c,x,y,a%1,s)
def warp(W_):
    """story clock: real second -> the second the poses were written for"""
    return lambda t:key(t,[(a,b,lin_) for a,b in W_]) if t<=W_[-1][0] else W_[-1][1]+(t-W_[-1][0])
def film(name,EDL_,INS_,KEYS,shk={},fast=(),capend={},wp=None):
    if wp:
        def wr(f):
            def g(c,t,a,d):
                KT.TAU[0]=t
                try: f(c,wp(t),a,d)
                finally: KT.TAU[0]=None
            return g
        INS_={k:wr(f) for k,f in INS_.items()}; shk={k:(lambda f:lambda t,a:f(wp(t),a))(f) for k,f in shk.items()}
    d=json.load(open(f'/home/claude/toonml/{name}/tl.json')); KT.setup(d,EDL_,INS_,KEYS,shk=shk,fast=fast,capend=capend)
