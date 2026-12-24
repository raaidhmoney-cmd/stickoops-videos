import sys; sys.path.insert(0,'/home/claude/toonml')
from snd2 import *
import tripfilm as F
D=F.KT.TLD['D']; m=Mix('trip',D); iv=lambda q:next(x/200 for x in range(int(D*200)) if F.o_(x/200)>=q)
m.whips(F.EDL_)
m.S('animal-bird-03',0,.16,.5); m.happy(0,1.42,120,48,.8)
m.cut(1.40,5.55); m.S('digital-power-down',1.45,.0); m.sad(1.55,55,.8,'cello',.36)           # his poor father
m.S('m_cartoon-eye-blink-01',4.70,.5); m.S('tone-ding-low',5.05,.0); m.S('crowd-ooh-01',5.0,.0)
# loading
for q,x in enumerate(F.LOAD):
    t=iv(x); m.S(('impact-light-firm','impact-medium-firm','impact-light-hard')[q%3],t,.42+.02*q,(-1)**q*.25,1+.03*q); m.S('m_bag-rummage-02',t-.05,.45,(-1)**q*.3,1.5,.25); m.n(t,'xylo',60+q,.15,96); m.n(t,'tuba',36+q%5,.2,96)
m.S('transform-stretch',7.25,.5); m.S('m_rope-release-01',7.3,.35,0,1,.7); m.S('m_kettle-whistle-01',7.35,.13,0,1.2,.6); m.rim(7.5)
# the climb
m.march(8.02,10.15,132,41); last=None
for i in range(int(8.0*60),int(17.6*60)):
    x,y,mv=F.pos(F.o_(i/60)); q=round(x/60)
    if mv and q!=last: m.S('impact-medium-soft',i/60,.50,((i%2)*2-1)*.2,1.25); m.S('m_bag-rummage-02',i/60+.03,.26,-.3,1.7,.18); i%4==0 and m.S('m_door-creak-01',i/60,.22,0,1.5)
    last=q
m.S('m_footsteps-stairs-36',9.0,.35,-.6); m.happy(10.2,11.35,116,53,.55,True,'flute')
m.cut(11.38,14.1); m.tense(11.42,13.0,40,.7); m.S('m_kettle-whistle-01',11.45,.16,0,1.1,1.6); m.S('transform-inflate',11.4,.4); m.S('m_cartoon-eye-blink-01',12.98,.5); m.n(13.2,'pizz',52,.2,90); m.n(13.9,'pizz',45,.3,100); m.n(13.9,'bassoon',45,.5,90)
m.march(14.16,15.7,112,43); m.march(15.72,17.0,92,45,1.05)
m.S('m_paper-fabric-crumple-36',14.80,.4,0,1.6,.4); [m.S('m_water-plop-01',15.0+q*.11,.40,-.4+q*.08,1.2+.1*(q%4)) for q in range(9)]; m.S('move-bounce',15.05,.35); m.S('m_cartoon-slide-whistle-01',14.95,.18)
m.S('m_pre-sneeze-intake-01',16.0,.0); m.S('m_cartoon-bonk-01',iv(18.0),.55); m.S('props-doorbell',iv(18.03),.55); m.S('m_door-open-01',iv(18.34),.6); m.ch(17.85,'harp',(60,64,67,72,76),.5,80,0,.03)
m.S('faller-1s-soft',18.2,.3); m.S('m_body-fall-01',18.58,.9); m.S('impact-heavy-hard',18.60,.65); m.S('m_sack-drop-01',18.64,.7,-.3); m.S('m_cutlery-01',18.9,.3,-.5); [m.S('m_water-plop-01',18.95+q*.14,.25,-.5) for q in range(4)]
for q,(n_,d) in enumerate(((60,.12),(64,.12),(67,.12),(72,.7))): m.n(20.02+q*.10,'trump',n_,d,84)
m.cut(20.35,21.65); m.S('m_cartoon-eye-blink-01',21.32,.5)
m.S('m_angelic-choir-01',21.68,.62,0,1,.8,0,.15); m.S('shimmer-medium-sparkle',21.72,.35); m.cut(21.7,22.4)
m.tense(22.42,24.55,38,1.0,170); m.S('riser-2s-soft',22.6,.42); m.S('m_rope-release-01',23.6,.3); m.S('m_stylized-bone-crack-01',22.55,.5,0,1.1); m.S('m_stylized-bone-crack-01',23.55,.5,0,.9)
# the arm
m.S('whoosh-slow-hard',24.55,.55); m.S('m_cartoon-run-01',24.7,.55); m.S('transform-stretch',24.6,.5,0,.8)
for k,t,B in m.bars(24.62,26.5,176): m.n(t,'bass',38+(0,7,5,10)[k%4],B*.8,110); m.dr(t,36,104); m.dr(t+B/2,38,96); m.ch(t,'horn',(50+k%4,57+k%4),B*.5,90); m.n(t+B/2,'xylo',74+(0,3,7,10)[k%4],.1,90)
m.S('pop-large-in',25.98,.5); m.S('whoosh-fast-hard',26.05,.6); m.S('m_cartoon-slide-whistle-01',26.0,.35,0,1.4); m.S('m_cartoon-splat-01',26.62,.75); m.S('move-spring',26.66,.45); m.rim(26.6)
m.cut(26.95,27.55); m.lounge(27.55,30.1,84,46,1.0); m.S('m_cartoon-eye-blink-01',29.55,.45); m.cut(30.1,31.3); m.S('m_door-open-01',30.12,.4)
m.happy(31.36,D-.35,132,48,1.0); m.S('pop-large-in',31.45,.5); m.S('m_tada-04',31.44,.0)
m.finish()
