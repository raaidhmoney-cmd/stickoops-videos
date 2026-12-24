import sys; sys.path.insert(0,'/home/claude/toonml')
from snd2 import *
import spiderfilm as F
D=F.KT.TLD['D']; m=Mix('spider',D); m.whips(F.EDL_)
def safari(t0,t1,key=45,v=1,bpm=96):       # marimba, low strings, wood flute: the wildlife programme
    for k,t,B in m.bars(t0,t1,bpm):
        [m.n(t+q*B/2,'marimba',key+12+(0,7,12,7,3,10,15,10)[(k*2+q)%8],.25,76*v,-.2) for q in (0,1)]; k%4==0 and (m.n(t,'cello',key-12+(0,-4)[k//4%2],B*3.9,80*v),m.ch(t,'strings',(key+(0,-4)[k//4%2],key+7),B*3.9,46*v)); m.dr(t,60 if k%2 else 61,50*v,.3); m.dr(t+B*.5,60,34*v,.3); k%8 in(2,5) and m.n(t,'flute',key+24+(7,3)[k%8==5],B*1.7,70*v,.25)
m.loop('m_grasshopper-01',0,2.6,.12,.4); m.S('animal-bird-03',.15,.28,-.5); m.S('m_animal-owl-01',1.5,.25,.5); safari(0,2.55); m.S('m_camera-focus-motor-01',.5,.30,0,1.3,.6); [m.S('foley-fabric-touch',.2+q*.37,.45,.1,1.3) for q in range(6)]
m.cut(2.58,3.5); m.rim(2.55); m.S('m_cartoon-tiptoe-01',2.75,.0)
safari(3.5,6.3,45,1.0,104); [m.S('m_pre-sneeze-intake-01',3.65+q*.33,.5,0,2.4,.28) for q in range(2)]; m.S('swish-medium',4.75,.5); m.S('foley-plastic-touch',4.85,.6)
m.march(6.38,8.5,126,43,.9,.7); [m.S('impact-medium-soft',7.36+q*.22,.5,.1*q,1.2) for q in range(5)]; m.S('m_door-close-01',8.62,.95,.3); m.cut(8.6,12.0)
# the fight, heard through a door
for t,n_,g in ((8.92,'impact-heavy-hard',.9),(9.30,'m_impact-crate-break-08',.8),(9.72,'m_glass-shatter-01',.8),(10.1,'m_ceramic-plate-breaking-01',.7),(10.2,'m_retro-game-hit-02',.0)): m.S(n_,t,g,.3)
m.S('m_rat-squeak-01',8.95,.45,.3,.7); m.S('m_dragon-roar-01',9.4,.45,.3,1.3,1.2); m.S('m_female-scream-01',9.9,.40,.3,.72,.75); m.S('m_chainsaw-rev-01',9.05,.22,.3,1.2,.7); m.S('m_cartoon-splat-01',10.45,.6,.3); m.S('m_cartoon-bonk-01',10.55,.0)
m.S('m_door-creak-01',11.05,.6,.3,.8); m.loop('m_grasshopper-01',10.7,13.3,.10,.4)
m.sad(12.05,55,.7,'cello',.22); m.cut(13.3,13.42)
for k,t,B in m.bars(13.42,16.0,92): m.n(t,'tuba',38+(0,0,7,5)[k%4],B*.7,104); k%2==0 and m.ch(t,'brass',(50,57,62),B*.8,84); m.dr(t,36,90); m.dr(t+B/2,38,64)         # his theme
m.S('m_door-open-01',13.4,.5,.3); [m.S('foley-plastic-touch',13.55+q*.09,.4,.3,1.6) for q in range(5)]
m.tense(17.4,20.4,38,.9); m.S('riser-2s-soft',18.5,.55); m.S('m_cartoon-eye-blink-01',17.55,.4); m.S('m_match-strike-01',19.55,.75,.1,1,.95); m.cut(20.38,20.58)
m.S('cinematic-slam-big',20.52,.9); m.S('fire-electric-whoosh-flame-36',20.55,.8,0,1,2.6); m.loop('m_gentle-fire-crackling-01',20.6,D,.55,-.2); m.loop('m_distant-bonfire-fire-crackling-01',20.6,D,.40,.3); m.S('m_mechanical-siren-02',21.0,.16,.6,1,5.0)
safari(21.0,25.0,45,.6,84); m.S('m_glass-crack-41',21.8,.35,.2); m.S('m_rock-crumbling-01',23.0,.25,-.3)
m.n(25.05,'timp',38,.5,90); m.tense(25.05,26.7,43,.6); m.S('m_cartoon-eye-blink-01',26.72,.6); m.cut(26.72,28.3); m.S('pop-small-in',27.0,.5); m.S('m_cartoon-eye-blink-01',28.45,.5); m.S('m_cartoon-eye-blink-01',28.6,.5)
m.happy(29.55,D-.3,120,48,1.0,True,'clar'); m.S('pop-large-in',29.75,.5)
m.finish()
