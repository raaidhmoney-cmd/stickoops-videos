import sys; sys.path.insert(0,'/home/claude/toonml')
import snd2; snd2.P['harpsi']=6
from snd2 import *
import norafilm as F
D=F.KT.TLD['D']; m=Mix('nora',D); m.whips(F.EDL_)
def trial(t0,t1,key=45,bpm=108,v=1,top=True):      # harpsichord and cello: a very serious court
    pr=(0,-2,-4,-5); ar=(0,7,12,15,19,15,12,7)
    for k,t,B in m.bars(t0,t1,bpm):
        r=key+pr[(k//4)%4]; q3=(3 if pr[(k//4)%4] in(0,-5) else 4)
        for q in range(2): x=ar[(k*2+q)%8]; m.n(t+q*B/2,'harpsi',r+12+(x if x!=15 else 12+q3),B*.5,74*v,.2)
        k%4==0 and (m.n(t,'cello',r-12,B*3.8,92*v,-.2),m.n(t,'contra',r-12,B*3.8,70*v)); k%4==2 and m.n(t,'timp',key-7,.3,56*v)
m.loop('m_daily-20260923-hushed-crowd-walla-short',0,2.4,.22); trial(0,2.45); m.S('foley-wood-touch',.12,.5)
m.S('notification-success-soft',2.42,.35,.2,1.2); m.S('digital-process-subtle',2.4,.15)
def think(t0,t1,k=0): [m.n(t0+q*.5,'pizz',40+k,.3,84) for q in range(int((t1-t0)/.5))]
think(2.6,4.6); m.S('m_crowd-ooh-01',4.62,.50,-.4,1.15,.75); m.S('m_crowd-ooh-01',4.68,.35,.2,.95,.6); m.sting(4.66,(45,48,52,57),'strings',.55,96); m.S('impact-deep-firm',4.66,.5)
think(5.3,6.9,1); m.S('m_cartoon-eye-blink-01',7.02,.5); m.S('m_cartoon-eye-blink-01',7.2,.5); m.tense(6.95,8.15,46,.7)
m.S('impact-heavy-hard',8.28,.9); m.S('m_impact-slam-35',8.28,.7); m.S('m_glass-clink-01',8.33,.35); m.cut(8.18,8.62); m.march(8.62,11.2,132,43,.55,.5)
m.cut(11.25,12.95); m.S('digital-process-subtle',11.3,.25); m.S('tone-ding-mid',12.55,.45,0,1.2)
# the evidence
def snore(t0,g):
    m.S('m_dragon-roar-01',t0,g*.75,0,.62,1.05,0,.25); m.S('m_old-car-horn-01',t0+.05,g*.10,0,.45,.9); m.S('m_camel-grumble-01',t0,g*.95,0,.72,1.0,.2,.2); m.S('m_chainsaw-rev-01',t0+.1,g*.32,0,.62,.9,.3,.2); m.S('bass-rumble-short',t0,g*.8); m.S('m_kettle-whistle-01',t0+1.06,g*.16,0,1.25,.40,1.5,.12); m.S('m_duct-tape-peel-01',t0+1.0,g*.12,0,.8,.4)
snore(13.05,1.0); snore(14.55,1.0); m.S('m_female-scream-01',14.6,.18,-.6,1.1,.9); m.S('m_blizzard-wind-01',13.1,.32,0,1,2.9); [m.S('m_glass-glass-tap-43',13.2+q*.41,.30,(-1)**q*.6,1.3,.35) for q in range(7)]; [m.S('props-page-turn',13.3+q*.36,.4,(-1)**q*.5,1.1) for q in range(7)]; m.S('m_body-fall-01',15.95,.6,-.4)
m.S('m_growth-8813d82a8c740e8d65030831-retry',16.1,.0); m.S('foley-wood-slide',16.52,.4,-.5); [m.S('foley-fabric-slide',16.55+q*.03,.4,-.5+.1*q) for q in range(5)]
m.S('m_crowd-cheer-43',16.95,.55,-.3,1.05,1.0); m.happy(16.72,17.62,150,48,.9,False); m.rim(17.62-.0)
m.sneaky(18.3,19.0,120,45,.6,False); think(19.05,20.7,2); m.tense(20.6,21.05,50,.6)
m.S('m_dun-dun-dun-01',22.35,.75,0,1.25,1.5); m.S('m_crowd-ooh-01',22.45,.45,-.4,1.1,.9); m.S('m_cartoon-eye-blink-01',22.95,.6); m.S('m_cartoon-eye-blink-01',23.3,.6); m.S('shimmer-short-soft',23.45,.45); m.S('m_steel-spike-scrape-01',23.4,.28,.1,1.5,.5)
for t in (24.02,24.31,24.6,24.88): m.S('m_hammer-01',t,.95,0,.8); m.S('impact-heavy-hard',t,.7)
m.S('m_cartoon-fast-exit-01',25.42,.6); m.S('m_cartoon-run-01',25.62,.7,.3,1.2); m.S('m_cartoon-slide-whistle-01',25.35,.35)
for k,t,B in m.bars(25.5,D-.3,176): m.n(t,'tuba',36+(0,7)[k%2]+(0,5)[k//4%2],.15,100); m.ch(t+B/2,'harpsi',[60+(0,5)[k//4%2],64+(0,5)[k//4%2],67+(0,5)[k//4%2]],.12,86,.2); m.n(t,'picc',84+(0,4,7,4,5,9,12,9)[k%8],.14,78,.3); m.dr(t+B/2,38,50); k%2==0 and m.dr(t,36,80)
m.S('notification-success-soft',26.55,.4,.2,1.2)
m.finish()
