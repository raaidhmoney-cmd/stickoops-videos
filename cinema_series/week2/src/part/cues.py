import sys; sys.path.insert(0,'/home/claude/toonml')
from snd2 import *
import partfilm as F
P_=F.PT; D=F.KT.TLD['D']; m=Mix('part',D); m.whips(F.EDL_); A=[x['t0'] for x in F._l]; Z=[x['t1'] for x in F._l]
def tv(t0,t1,bpm=152,key=48,v=1,mel=True):       # the cheapest, happiest jingle on television
    pr=((0,(0,4,7)),(9,(0,4,9)),(5,(0,5,9)),(7,(2,7,11))); me=(19,19,21,19,16,None,12,14,17,17,19,17,14,None,11,7)
    for k,t,B in m.bars(t0,t1,bpm):
        r,c=pr[(k//4)%4]; m.n(t,'ebass',key-12+(r if r<8 else r-12)+(0,7)[k%2],.25,100*v,-.1); m.ch(t+B/2,'organ',[key+12+x for x in c],.12,72*v,.2); m.dr(t,36,92*v) if k%2==0 else m.dr(t,38,86*v); m.dr(t,42,44*v,.3); m.dr(t+B/2,42,54*v,.3); x=me[k%16]; mel and x is not None and (m.n(t,'brass',key+12+x,B*.8,86*v,.15),m.n(t,'glock',key+24+x,.3,46*v,.4))
        k%16==15 and [m.dr(t+q*B/4,38,60+14*q) for q in range(4)]
m.S('digital-static',0,.35,0,1,.18); tv(0,A[1]-.15,152,48,.95); m.S('sting-bright-short',.02,.25)
m.sad(A[1]-.05,57,.45,'violin',.18); m.S('shimmer-short-sparkle',A[1]+.75,.5)
m.S('riser-1s-strong',P_['in']-.85,.42); m.n(A[2]-.05,'timp',43,1.0,100); [m.dr(A[2]+q*.07,38,34+q*4) for q in range(int((P_['in']-A[2])/.07))]
i=P_['in']+.22; m.S('cinematic-slam-big',i,.95); m.S('impact-heavy-hard',i,.9); m.S('m_impact-slam-35',i,.8); m.S('celebration-popper',i+.02,.6); m.S('m_tada-04',i+.05,.55); m.S('m_crowd-ooh-01',i+.2,.30,.2,1.05,.8); m.S('money-register',P_['in']+.55,.7,.3)
tv(P_['coats']-.25,P_['home']-.35,152,50,.75,False)
for q,kk in enumerate(('coats','shoes','steve')): m.S('m_door-open-01',P_[kk]-.02,.75,0,1.25,.4); m.S('pop-large-in',P_[kk]+.05,.7); m.S('tone-ding-high',P_[kk]+.05,.4,0,1+.12*q); q<2 and m.S('m_door-close-01',P_[('shoes','steve')[q]]-.2,.75,0,1.3,.3)
m.S('m_crowd-cheer-43',P_['hi']+.1,.42,-.2,1.1,1.0); m.cut(P_['home']-.35,P_['home']+.02)
h=P_['home']; m.S('m_keys-jingling-01',h-.30,.35,.5,1.2,.4); m.S('m_door-open-01',h-.1,.8,.5); m.happy(h+.05,P_['rattle']-.05,132,48,.6,False); m.S('foley-wood-touch',h+1.0,.5,.4,.7)
r=P_['rattle']; m.cut(r-.05,r+.9); m.S('m_pre-sneeze-intake-01',r-.35,.7,0,1.3,.4); m.S('m_hiccup-01',r,.9,0,.62); m.S('m_cartoon-splat-01',r+.02,.55); [m.S('foley-wood-touch',r+q*.05,.8,0,.6+.1*(q%3)) for q in range(9)]; m.S('m_cartoon-eye-blink-01',r+.62,.5,.4)
o=P_['open2']; m.S('m_door-creak-01',o-.25,.5); m.S('m_door-open-01',o,.95); m.sting(o+.05,(48,51,54,57),'brass',.5,104); m.S('m_cartoon-eye-blink-01',o+.35,.5)
m.lounge(P_['came']-.1,P_['wait']-.2,104,48,.7)
w=P_['wait']; m.S('m_cartoon-slide-whistle-01',w-.28,.35,0,1.6); m.S('whoosh-medium-hard',w-.14,.6); m.cut(w-.16,w+.05)
tv(w+.02,P_['many']-.1,160,50,.7,False); mo=P_['more']; [m.S(s_,mo+dt,g) for s_,dt,g in (('impact-heavy-hard',0,.8),('pop-large-in',.0,.7),('pop-large-bubble',.07,.7),('m_mechanical-siren-02',.05,.0),('m_rat-squeak-01',.2,.35),('foley-wood-slide',.0,.6))]; m.S('m_mechanical-siren-02',mo+.05,.20,-.4,1.6,.55); m.S('props-shop-bell',mo+.12,.5,.4,1.2,.6)
m.cut(P_['many']-.1,P_['order']-.08); m.S('m_cartoon-eye-blink-01',P_['many']+.05,.45); m.S('m_cartoon-eye-blink-01',Z[9]-.02,.4)
tv(P_['order'],P_['law'],160,50,.85); m.S('money-register',P_['order']+.35,.6,.3); m.S('riser-1s-soft',P_['law']-.9,.45)
l=P_['law']; m.S('m_cartoon-boing-01',l,.9); m.S('impact-heavy-hard',l,.6); m.S('m_tada-06',l+.05,.45); m.S('foley-card-slide',l+.25,.6); m.cut(l-.02,P_['end'])
m.S('m_crowd-cheer-43',P_['end'],.45,0,1.0,2.0); m.S('m_crowd-laughter-22',P_['end']+.4,.30,.2,1.05,2.6); tv(P_['end'],D-.3,152,48,1.0); m.S('money-register',P_['end']+.35,.7); m.S('digital-static',D-.2,.4,0,1,.18)
m.finish()
