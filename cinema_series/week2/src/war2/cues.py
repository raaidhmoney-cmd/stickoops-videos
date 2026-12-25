import sys; sys.path.insert(0,'/home/claude/toonml')
from snd2 import *
import re as _re, sfx as X
import kit as KT
SF=X.SR
def up_(x): x=np.asarray(x,float); return np.interp(np.arange(0,len(x)-1,SF/SR),np.arange(len(x)),x) if SF!=SR else x
src=open('/home/claude/toonml/war/cues_v1.py').read(); ns=dict(vars(X)); ns['np']=np; exec('\n'.join(l if not l.startswith((' ',)) else l for l in src[src.index('def rustle'):src.index('# --- peace')].split('\n') if 1),ns)
f=lambda n,*a,**k:up_(ns[n](*a,**k))
import war2film as F
D=KT.TLD['D']; L=KT.TLD['lines']; m=Mix('war',D); m.whips(F.EDL_); S,N=m.S,m.n
def snore(t,d=1.0,g=.34,pan=0,fr=60): m.add(f('snore',d,fr),t,g,pan)
def cloth(t,g=.8,pan=0,r=1.0): S('foley-fabric-slide',t-.02,g,pan,r); S('m_paper-fabric-crumple-36',t,.22*g,pan,1.5,.4,.3); m.add(f('flap',.34),t,.55*g,pan)
def chat(t,d,g=.10,pan=0): m.add(f('chatter',d),t,g,pan)
def yank(t,g=1,pan=0): S('whoosh-slow-hard',t-.12,.75*g,pan); S('whoosh-fast-hard',t,.6*g,pan); cloth(t+.05,g,pan)
def box(ms,t0,dt,v=70,pan=.2): [N(t0+i*dt,'music',x,dt*1.8,v,pan*(-1)**i) for i,x in enumerate(ms) if x]
m.loop('m_night-ambience-01',0,29.0,.16); m.loop('m_night-ambience-01',38.4,57.95,.14); m.loop('m_blizzard-wind-01',60.0,D,.07)
# one third of a second of peace, then war
box((84,79,76),0,.10,84); m.ch(0,'harp',(60,64,67,72),.8,70,0,.03); snore(0,.9,.30,.3); yank(.36,1.0,-.3); m.cut(.36,.86); S('m_blizzard-wind-01',.8,.22,.4,1,1.9)
m.ch(.95,'contra',(26,38),1.7,96); m.ch(.95,'trem',(50,53,57),1.7,58); [m.dr(.98+q,41,v) for q,v in ((0,118),(.20,70),(.86,112),(1.06,66),(1.2,80))]; N(2.12,'timp',38,.5,110); m.ch(2.12,'horn',(50,53,57),.6,76)
snore(1.35,1.0,.18,-.5,66); chat(1.75,.9,.10,.4); m.sneaky(2.78,6.38,100,45,.72); chat(3.0,.5,.08,.4); m.cut(6.40,7.95); S('m_cartoon-eye-blink-01',7.62,.55,.3)
# counter-attack
m.march(8.05,10.35,132,45,.72); S('foley-fabric-slide',8.7,.5,.2,.8); cloth(9.78,.8,.3); S('tone-ding-high',10.06,.30); snore(10.05,.8,.24,.5); m.cut(10.42,11.0); S('m_cartoon-eye-blink-01',10.62,.6,-.4); N(10.62,'bassoon',46,.35,96); cloth(11.05,.55,-.3,1.2)
# tango of two people who are "asleep"
for k,t,B in m.bars(11.28,14.28,138):
    c=((57,60,64),(56,59,64),(57,60,64),(53,57,62))[(k//4)%4]; k%4!=2 and m.ch(t,'accord',c,B*.42,92,.2); N(t,'pizz',c[0]-12,.2,98,-.1); m.dr(t+(B/2 if k%4==3 else 0),37,58,.2); N(t,'violin',(76,77,76,74,72,71,69,71)[k%8],B*.9,80,.1)
for q in range(5): x=11.35+q*.61; S('m_rope-release-01',x,.28,(-1)**q*.4,1.3,.4); S('foley-fabric-slide',x,.5,(-1)**q*.5,.9+.08*q)
snore(11.5,.95,.26,-.5,58); snore(12.7,.95,.26,.5,70); S('riser-1s-strong',13.35,.32); yank(14.46,1.15,.2); m.cut(14.40,16.84); S('m_cartoon-slide-whistle-01',14.55,.34,.5); S('m_body-fall-01',14.98,.95,.7); S('m_impact-crate-break-08',15.0,.45,.7); S('impact-deep-hard',15.0,.7,.6); [S('m_cartoon-boing-01',15.18+q*.12,.18,.6,1+.2*q) for q in range(2)]; S('m_grasshopper-01',15.45,.16,-.4,1,1.3); snore(15.2,.95,.26,-.5)
# the coldest feet in the county
for i,x in enumerate((52,53,55,56,58,59,61,62,64)): N(16.90+i*.185,'pizz',x,.2,84+i*4,(-1)**i*.3); N(16.90+i*.185,'xylo',x+12,.12,50+i*4,.2)
m.ch(16.9,'trem',(40,41),1.66,62); S('m_ice-crack-01',17.05,.55,.3); S('m_ice-crack-01',17.75,.6,.1,.85); S('m_blizzard-wind-01',16.95,.30,.2,1.1,1.6); m.cut(18.56,20.55)
m.sting(18.62,(52,55,58,64),'brass',.8,116); S('m_ice-crack-01',18.62,.8,0,.8); S('cinematic-slam-big',18.60,.5); S('m_glass-crack-41',18.62,.30); cloth(19.75,.75,.3); m.lounge(20.62,22.40,104,50,.85); snore(21.75,.8,.20,.5,70); m.cut(22.42,23.05); N(22.46,'bassoon',41,.3,100); N(22.68,'bassoon',44,.3,104); N(22.90,'bassoon',47,.35,110)
# gas
m.cut(23.10,25.12); S('transform-inflate',23.16,.5); m.add(f('fart'),23.18,.26); S('foley-fabric-slide',23.3,.4,0,.6); S('m_cauldron-bubbling-01',24.42,.35,.2,1.2,.7); S('m_cartoon-eye-blink-01',24.60,.55,-.4); N(24.62,'contra',34,.5,96); S('transform-deflate',24.92,.35); S('m_air-hiss-01',24.95,.20,.3,1,.6)
m.tense(25.14,26.86,37,.62); m.wah(25.16,.0); m.sting(26.93,(54,57,60,66),'mute',.35,104); yank(27.30,1.0,-.2); m.cut(27.05,27.98); S('m_body-fall-01',27.58,.55,.5,1.2); box((79,76,72,76,79,84),28.0,.16,80); m.ch(28.0,'harp',(60,64,67),1.0,60,0,.03)
# 4 A.M.
[S('time-clock',29.05,.5,0,1,1.5)]; m.cut(28.98,29.44); S('mechanical-lock-heavy',29.43,.7); S('cinematic-drum-big',29.44,.55); m.ch(29.46,'contra',(26,38),1.1,100)
m.epic(30.60,35.92,116,38,.86); m.loop('m_war-drum-01',30.6,35.9,.24); [S('m_rope-release-01',32.7+q*.55,.36+.05*q,(-1)**q*.4,1.0+.12*q,.6) for q in range(6)]; m.add(f('strainc',3.3),32.6,.30); S('riser-4s-strong',32.25,.38); S('m_horror-heartbeat-34',35.36,.6,0,1,.55)
m.cut(35.93,38.42); m.add(f('ripp')*.9,35.98,.34); S('m_paper-fabric-crumple-36',35.98,.7,0,.9,.8,.3); S('m_duct-tape-peel-01',35.98,.45,0,.9,.9); S('cinematic-slam-big',36.0,.55); S('m_body-fall-01',36.60,.95,-.7); S('m_impact-crate-break-08',36.62,.5,-.7); S('m_body-fall-01',36.76,.9,.7,.9); S('m_ceramic-plate-breaking-01',36.80,.32,.7)
S('m_grasshopper-01',37.15,.22,-.3,1,1.2); S('m_cartoon-eye-blink-01',37.58,.6); N(37.27,'pizz',52,.2,80); N(37.92,'pizz',47,.2,84); S('foley-fabric-slide',38.45,.4,0,.7)
# half a blanket each
m.sad(39.10,57,.92,'violin',.43); chat(41.05,.8,.08,.3); chat(41.15,.8,.07,-.4); S('m_water-drip-03',43.35,.35); N(43.75,'clar',64,.25,70); N(44.05,'clar',67,.4,76)
m.lounge(44.6,48.95,82,48,1.0); m.ch(44.6,'strings',(60,64,67,71),4.2,50); S('shimmer-long-soft',46.0,.25); snore(46.55,1.0,.14,-.4); snore(47.7,1.0,.14,.4,70); [S('pop-small-bubble',46.6+q*.55,.30,.2*(-1)**q,1+.1*q) for q in range(4)]
# Biscuit
m.cut(48.98,49.98); S('m_cartoon-tiptoe-01',49.0,.6,-.1,1.7,.85); S('m_cartoon-chomp-01',49.92,.8); m.add(f('growl',.5),50.02,.26); m.happy(50.02,52.05,152,50,.85,True,'clar'); 
for x in (50.25,51.05): S('foley-fabric-slide',x,.8,0,.9); S('m_rope-release-01',x,.3,0,1.4,.35)
S('foley-fabric-slide',51.6,.6,0,.6); S('whoosh-slow-hard',51.85,.6); S('m_cartoon-run-01',51.95,.5,.1,1.3,.5); S('m_cartoon-fast-exit-01',52.05,.4); m.cut(52.08,53.0); m.sting(52.34,(53,56,59,65),'mute',.4,92)
for i,x in enumerate((45,48,41,43)): N(53.12+i*.62,'pizz',x,.25,84); N(53.12+i*.62+.31,'clar',x+19,.2,52,.2)
m.ch(55.64,'trem',(45,46),1.25,60); N(55.64,'contra',33,1.2,92); m.ch(57.0,'harp',(64,67,71,74),.9,58,0,.05)
# a happy memory
for q,(x,d) in enumerate(((67,.24),(72,.36),(72,.12),(72,.42),(67,.24),(74,.36),(71,.12),(72,.55))):
    t=58.04+(0,.24,.60,.72,1.02,1.18,1.42,1.52)[q]*.92; N(t,'organ',x,d,92); m.ch(t,'organ',((48,64,67) if q not in(5,6) else (43,62,65)),d,64)
S('m_animal-bird-03',58.1,.22,.5); S('m_temple-bell-01',58.02,.26,-.3,1.6,1.8); S('shimmer-short-sparkle',59.36,.6); S('tone-ding-high',59.38,.35); m.cut(60.0,62.86)
# the closet
[S('m_footsteps-concrete-03',60.02,.35,.3,1.2,.4)]; chat(60.05,.5,.10,.4); S('m_bag-rummage-02',60.14,.55,0,1.3,.5); S('m_door-creak-01',60.45,.6); S('m_door-open-01',60.60,.8); S('props-box-open',60.62,.5); S('m_rock-crumbling-01',60.76,.55,.1,1.2,1.0)
[S(('m_sack-drop-01','m_body-fall-01')[q%2],60.98+q*.062,.55+.03*q,.1+.25*(-1)**q,1.5-.06*q,.6) for q in range(9)]; S('impact-deep-hard',61.02,.9,.2); S('cinematic-slam-big',61.32,.55,.2); S('foley-fabric-touch',61.66,.7,.2); S('m_cartoon-pop-01',61.70,.35,.2); S('m_grasshopper-01',61.85,.18,-.3,1,.8)
S('m_angelic-choir-01',62.72,.42,0,1,1.6,0,.3); m.ch(62.86,'harp',(60,64,67,72,76,79),1.2,76,0,.05); m.ch(62.9,'strings',(48,60,64,67,72),1.3,66); S('shimmer-long-sparkle',62.8,.30); [S('pop-small-bubble',63.2+q*.4,.35,.2*(-1)**q,1+.12*q) for q in range(4)]
m.ch(64.2,'strings',(48,60,64,67,72),.75,60); m.cut(64.99,67.25); S('m_cartoon-eye-blink-01',65.25,.6,.2); N(65.15,'pizz',45,.2,92); N(65.37,'pizz',40,.3,100); yk=F.YK[0]+F.HO; yank(yk+.02,1.2,-.3); S('m_cartoon-fast-exit-01',yk+.02,.6,-.4); S('move-spin',yk+.05,.6); S('m_sack-drop-01',yk+.35,.5,-.9); S('m_cartoon-eye-blink-01',yk+.62,.5); S('m_blizzard-wind-01',yk+.5,.40,0,1.1,1.6); chat(yk+.62,.9,.13,.1)
# the winner
m.happy(67.30,D-.42,144,50,.95,True,'clar'); [S('impact-light-soft',67.35+q*.19,.55,-.5+.12*q,1.6) for q in range(7)]; S('m_cartoon-eye-blink-01',68.30,.5); m.rim(D-.50)
S('m_grasshopper-01',37.95,.20,.4,1.1,1.0); m.finish()
