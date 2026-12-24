import sys; sys.path.insert(0,'/home/claude/toonml')
from snd2 import *
import soakfilm as F
D=F.KT.TLD['D']; m=Mix('soak',D); m.whips(F.EDL_)
def lapse(t0,t1,k):
    m.S('time-clock-fast',t0,.75,.3,1.35,t1-t0); m.S('riser-1s-soft',t0+.05,.40); m.S('whoosh-medium-medium',t0,.35)
    for q,(a,t,B) in enumerate(m.bars(t0,t1-.05,480)): m.n(t,'pizz',52+k+(0,3,7,10,12,15,19,22)[q%8],.1,92,(-1)**q*.4); q%2==0 and m.n(t,'glock',76+k+(0,3,7,10)[q//2%4],.1,60)
    m.S('m_cauldron-bubbling-01',t0,.55,0,1.1,t1-t0); m.S('tone-ding-mid',t1-.02,.45)
m.sneaky(0,1.5,108,45,.75); m.S('m_water-drip-03',.3,.35,.4); m.S('m_water-drip-03',1.2,.3,.4); m.S('m_cartoon-eye-blink-01',2.42,.35)
lapse(2.6,3.93,0); m.sneaky(3.98,5.45,112,46,.8); m.S('m_water-bubble-36',3.98,.30,.3,1,1.4)
lapse(6.4,7.42,2); m.S('m_mud-squelch-01',6.9,.5); m.S('m_mud-squelch-01',7.15,.55,0,.8)
m.S('m_cartoon-eye-blink-01',7.12,.75); m.S('m_cartoon-eye-blink-01',7.44,.75); m.tense(7.46,8.95,41,.9); m.n(7.5,'music',87,.6,80); m.n(8.1,'music',86,.6,80); m.n(8.7,'music',81,.8,80)
m.sad(9.0,57,.75,'violin',.25); m.cut(10.55,10.68); lapse(10.7,11.75,4); m.S('m_mud-squelch-01',11.45,.7,0,1.2); m.S('m_cartoon-boing-01',11.5,.5)
m.happy(11.88,13.05,124,48,.8); m.S('props-page-turn',12.2,.6,-.3); m.cut(13.05,17.0); m.S('m_cartoon-splat-01',13.12,.65); m.S('props-splash',13.12,.35,0,1.4,.5); m.S('m_paper-fabric-crumple-36',13.2,.3,-.4,1.5,.4)
m.S('m_cartoon-eye-blink-01',15.0,.4); m.S('m_dun-dun-dun-01',16.18,.60,0,1.35,.95); m.S('m_glass-clink-01',16.7,.0); m.S('m_water-plop-01',16.72,.35)
# the dishes
m.happy(17.05,19.5,168,50,1.05,True,'flute'); m.loop('m_faucet-01',17.02,18.35,.35,.2)
for q in range(15): m.S(('m_glass-clink-01','m_glass-glass-tap-43','m_ceramic-dishes-handling-01')[q%3],17.1+q*.084,.42,(-1)**q*.4,1+.04*(q%4),.16)
m.S('m_ceramic-dishes-handling-01',17.1,.5,-.4,1.2,1.2); m.S('shimmer-short-sparkle',18.2,.5); m.S('notification-success-sparkle',18.3,.3)
m.cut(19.5,20.6); m.rim(19.52); m.tense(19.6,20.5,45,.6)
m.S('foley-fabric-slide',21.45,.5,.3); m.S('sting-bright-short',21.55,.35); m.happy(20.6,22.45,132,48,.6)
m.S('m_cartoon-eye-blink-01',22.66,.5); m.S('m_door-creak-01',23.1,.4); m.S('m_impact-slam-35',23.33,1.0); m.S('impact-heavy-hard',23.33,.85); m.S('boom-hit-medium',23.33,.4)
m.loop('m_ambience-rain-03',23.25,D,.62); m.S('cinematic-thunder-big',24.0,.45,.3); m.sad(23.75,55,1.0,'violin',.24); [m.S('m_water-drip-03',24.8+q*.27,.35,(-1)**q*.4,1+.1*(q%3)) for q in range(6)]
m.lounge(25.95,29.6,96,48,.75)
m.S('m_water-bubble-36',29.75,.5,0,1.3,.6); m.S('pop-large-bubble',29.85,.75); m.S('m_cartoon-pop-01',30.42,.7); m.S('m_cartoon-eye-blink-01',30.55,.7)
m.sneaky(30.9,D-.3,124,45,1.0); m.S('pop-medium-in',30.9,.4)
m.finish()
