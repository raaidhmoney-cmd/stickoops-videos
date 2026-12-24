import sys; sys.path.insert(0,'/home/claude/toonml')
from snd2 import *
import photofilm as F
D=F.KT.TLD['D']; m=Mix('photo',D); m.whips(F.EDL_)
def sun(t0,t1,key=48,bpm=118,v=1,top=True):      # kalimba, congas, palm guitar: holiday music
    pr=((0,(0,4,7)),(0,(0,4,7)),(5,(5,9,12)),(7,(7,11,14))); me=(12,16,19,16,12,16,21,19,17,21,24,21,19,17,14,11)
    for k,t,B in m.bars(t0,t1,bpm):
        r,c=pr[(k//4)%4]; m.n(t,'bass',key-12+r+(0,0,7,0)[k%4],B*.6,92*v,-.1); [m.n(t+q*B/2,'kalimba',key+12+c[(k*2+q)%3]+(12 if q else 0),.3,(80,62)[q]*v,.25-.5*q) for q in (0,1)]; top and m.n(t,'marimba',key+12+me[k%16],.3,74*v,.1)
        for q,(d,vv) in enumerate(((63,70),(62,40),(64,64),(63,52))): m.dr(t+q*B/4,d,vv*v,.35)
        m.dr(t+B/2,70,50*v,-.4); k%2==0 and m.dr(t,36,64*v)
def click(t): m.S('m_office-camera-08',t,1.0); m.S('mechanical-shutter-heavy',t,.8); m.S('mechanical-shutter-light',t+.07,.6); m.S('foley-paper-slide',t+.12,.5); m.S('foley-card-touch',t+.24,.7)
def focus(t): m.S('digital-blip-clear',t,.30,0,1.3); m.S('digital-blip-clear',t+.11,.30,0,1.3)
def steps(t0,n,g,sp=.32): [(m.S('impact-deep-soft',t0+q*sp,g,.5),m.S('m_footsteps-sand-01',t0+q*sp,g*.7,.5,.8,.25)) for q in range(n)]
m.loop('m_grasshopper-01',0,D,.07,.5); sun(0,1.70); focus(1.35); click(1.72); m.cut(1.72,2.62); m.S('m_cartoon-splat-01',1.84,.45); m.wah(1.92,.8)
sun(2.66,5.26,48,118,.7,False); steps(2.75,4,.35); focus(4.85); click(5.30); m.cut(5.30,6.2); m.S('m_cartoon-slide-whistle-01',5.4,.35); m.S('m_cartoon-bonk-01',5.6,.0)
sun(6.25,9.2,50,118,.7,False); steps(7.0,5,.5,.4)
for k,t,B in m.bars(9.3,12.0,96): m.n(t,'contra',38,B*.8,88); m.n(t+B/2,'pizz',50+(0,1)[k%2],.2,70); m.dr(t,41,60)
m.S('m_dragon-roar-01',10.3,.30,.5,.75,.9); m.S('digital-denied',11.02,.55); m.S('digital-denied',11.32,.45); m.S('m_dun-dun-dun-01',11.15,.0)
m.cut(12.02,13.9); m.S('m_cartoon-eye-blink-01',13.4,.45,.4); steps(13.5,2,.7,.22); m.S('whoosh-slow-hard',13.88,.8); m.S('impact-deep-hard',14.26,.9); m.S('foley-plastic-slide',14.3,.6)
def runway(t0,t1,key=45,bpm=122,v=1):     # suddenly a fashion show
    for k,t,B in m.bars(t0,t1,bpm): m.dr(t,36,112*v); m.dr(t+B/2,42,70*v,.3); k%2 and m.dr(t,39,96*v); [m.n(t+q*B/2,'ebass',key-12+(0,0,3,5)[(k//2)%4]+(0,12)[q],B*.4,96*v) for q in (0,1)]; k%4==2 and m.ch(t+B/2,'brass',(key+12,key+15,key+19),.18,86*v); k%8==0 and m.ch(t,'strings',(key+12,key+15,key+19,key+24),B*6,52*v)
m.S('riser-1s-soft',14.0,.4); runway(14.55,14.98); [m.n(15.0+q*.49,'ebass',33,.2,60) for q in range(4)]; [m.dr(15.0+q*.49,42,34) for q in range(4)]; runway(17.0,18.35); focus(16.7); m.S('shimmer-medium-sparkle',16.65,.55); click(17.30); m.S('shimmer-long-sparkle',17.4,.6); m.S('m_crowd-ooh-01',17.45,.35)
m.lounge(18.45,20.1,100,48,.8); m.cut(20.15,21.4); m.S('m_cartoon-boing-01',20.2,.4); m.lounge(21.45,23.3,100,48,.7); m.S('m_dragon-roar-01',22.75,.22,.4,1.2,.6)
m.S('m_mechanical-engine-39',23.35,.65,-.2,1.2,2.2); m.S('m_car-on-gravel-01',23.4,.6,0,1.2,1.9); m.S('m_old-car-horn-01',23.75,.35,.1,1.3,.3); m.S('m_old-car-horn-01',24.08,.3,.2,1.3,.3); sun(23.45,25.2,52,140,1); m.S('m_blizzard-wind-01',24.6,.2,0,1,.7)
steps(25.0,3,.8,.18); m.tense(25.28,25.7,43,.5); runway(25.75,28.0,45,122,.75); focus(27.6); m.S('m_cartoon-slide-whistle-01',28.0,.30,.3); m.S('foley-plastic-touch',28.33,.9); m.S('m_cartoon-splat-01',28.36,.4); click(28.85); m.cut(28.3,28.85); sun(28.95,D-.3,50,126,1)
m.finish()
