"""Owner, 28 Dec: the figures only grew bigger. Big body acting, reactions and hops; camera push-ins mostly removed."""
import math,sys
sys.path.insert(0,'/home/claude/toonml')
import act as A, kit as KT
_perf=A.perf; _cam=KT.curcam
def bump(u,d): return math.sin(math.pi*u/d) if 0<u<d else 0
def smooth(u): u=max(0,min(1,u)); return u*u*(3-2*u)
def perf(p,t0,who,spk):
    p=_perf(p,t0,who,spk)
    t=KT.TAU[0] if KT.TAU[0] is not None else t0
    ext=p.get('noL') or p.get('noR') or p.get('armL') is None
    g=.35 if ext else 1.0
    seed={'mike':0,'linda':2.1,'mom':4.0}.get(who,1)
    # never a statue: weight shifts from foot to foot
    p['lean']=p.get('lean',0)+2.4*g*math.sin(2*math.pi*.42*t+seed); p['hx']+=13*g*math.sin(2*math.pi*.42*t+seed-.5); p['hr']+=2.2*math.sin(2*math.pi*.31*t+seed)
    def free(q): a=p.get(q); return not ext and isinstance(a,tuple) and not callable(p.get('hand'+q[-1]))
    for l in KT.TLD.get('lines',[]):
        s0,s1=l['t0'],l['t1']
        if not s0-.05<=t<=s1+.9: continue
        txt=l['line'].strip(); shout=txt.endswith('!'); ask=txt.endswith('?'); u=t-s0
        env=smooth((t-s0+.05)/.18)*(1-smooth((t-s1)/.35))
        if l['spk']==spk:
            for i,(w,a,b) in enumerate(l['words']):
                k=bump(t-a+.04,.30); p['hy']-=24*k*g; p['sq']*=1+.035*k*g; p['hr']+=(5 if i%2 else -5)*k
            if shout:
                h=bump(u,.34); p['y']-=80*p['sc']*h*g; p['sq']*=1+(.09*h-.10*bump(u-.34,.22))*g
                p['brow']+=22*env; p['brow_a']=p.get('brow_a',0)+14*env; p['lean']+=5*env*g
            elif ask:
                p['hr']+=9*env; p['brow']+=24*env; p['sq']*=1+.025*env*g
            else:
                p['lean']+=4*env*g; p['brow']+=9*env
            for q,sg,ph in (('armR',1,0),('armL',-1,1.7)):
                if not free(q) or env<=0: continue
                x,y=p[q]; m=math.sin(2*math.pi*2.1*t+ph)
                if shout: x+=sg*70*env; y-=230*env+45*m*env
                elif ask: x+=sg*85*env; y-=90*env+18*m*env
                elif q=='armR': x+=38*m*env; y-=100*env+55*m*env
                else: y-=30*env+22*m*env
                p[q]=(x,y); p['hand'+q[-1]]='open' if env>.45 else p.get('hand'+q[-1])
                if q=='armL' and y<940: p['over']=1
        else:
            r=u-.22
            if 0<r<1.3:
                k=smooth(r/.14)*math.exp(-2.2*max(0,r-.14)); w=1.0 if (shout or ask) else .6
                p['lean']-=6*k*w*g; p['hr']+=(-6 if who=='mike' else 6)*k*w; p['brow']+=30*k*w; p['hy']-=20*bump(r,.3)*w*g; p['sq']*=1+.05*bump(r,.3)*w*g
                if p.get('eye',0)>.2: p['eye']=min(1,p['eye']+.30*k*w)
                if shout and free('armR'): x,y=p['armR']; p['armR']=(x+40*k,y-150*k); p['handR']='open' if k>.3 else p.get('handR')
    if p.get('eye',0)>1: p['eye']=1
    return p
def curcam(e,a,d):
    A_,B=e[2],e[3]
    if A_ is not None:
        pan=math.hypot(B[0]-A_[0],B[1]-A_[1])>90
        B2=(B[0] if pan else A_[0]+(B[0]-A_[0])*.2, B[1] if pan else A_[1]+(B[1]-A_[1])*.2, A_[2]+(B[2]-A_[2])*.2, A_[3]+(B[3]-A_[3])*.3)
        e=list(e); e[3]=B2
        if e[4]=='c': e[4]='s'
    return _cam(e,a,d)
A.perf=perf; KT.curcam=curcam
