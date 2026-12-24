import sys; sys.path.insert(0,'/home/claude/toonml')
from snd2 import *
import chatfilm as F
D=F.KT.TLD['D']; m=Mix('chat',D); m.whips(F.EDL_); A,Z=F.A_,F.Z_
def lofi(t0,t1,key=45,bpm=84,v=1):       # quiet evening, bad idea
    pr=((0,(3,7,10,14)),(5,(0,3,8,12)),(8,(0,3,7,12)),(7,(2,5,11,14)))
    for k,t,B in m.bars(t0,t1,bpm): r,c=pr[(k//4)%4]; k%4==0 and m.ch(t,'rhodes',[key+12+x for x in c],B*3.6,70*v,.1,.02); k%2==0 and m.n(t,'bass',key-12+(r if r<8 else r-12),B*1.6,88*v); m.dr(t,36 if k%2==0 else 40,(74 if k%2==0 else 56)*v); m.dr(t+B*.56,42,36*v,.3); m.dr(t,42,30*v,.3)
def send(t): m.S('notification-message-out-clear',t,.75)
def ping(t,g=.7,p=1): m.S('notification-message-in-clear',t,g,0,p); m.S('phone-vibrate-hand',t+.02,.55)
def voicebip(t): m.S('digital-blip-clear',t-.02,.4,0,1.1)
lofi(0,F.TS_-.05)
for w in F._l[0]['words']: [m.S('keyboard-letter-soft',w[1]+q*.055,.55,(-1)**q*.2,1+.05*(q%3)) for q in range(max(2,min(5,len(w[0]))))]
send(F.TS_); m.S('click-tap-firm',F.TS_-.02,.6); m.S('whoosh-fast-soft',F.TS_+.02,.5)
h=F.HD; m.n(F.TS_+.55,'music',76,1.2,60); m.S('riser-1s-soft',h-.55,.45); m.S('m_dun-dun-dun-01',h+.35,.7,0,1.35,1.2); m.S('impact-deep-hard',h+.45,.6); m.S('digital-denied',F.SEEN,.35)
m.S('m_horror-heartbeat-34',F.SEEN-.1,.55,0,1.2,1.1); ping(F.V1); voicebip(A[3]); m.tense(F.V1,F.G1-.1,45,.45)
ping(F.G1,.7,1.12); ping(F.G2,.7,1.25); m.S('m_temple-bell-01',F.G2+.12,.28,.3,1.2,.9); m.sneaky(F.G1,A[4]-.15,116,45,.55,False)
m.march(A[4]-.1,F.PIN-.05,176,45,.7,.6); [m.S('click-tap-firm',A[4]+q*.085,.8,(-1)**q*.3,1+.1*(q%4)) for q in range(int((F.PIN-A[4])/.085))]
m.cut(F.PIN-.03,F.DOTS+.05); m.S('notification-success-ding-ding',F.PIN+.03,.7); m.S('m_tada-04',F.PIN+.15,.0); m.S('m_crowd-groan-01',F.PIN+.35,.35)
for a,b in F.TYP: m.tense(a,b,41,.6); [m.S('keyboard-letter-medium',a+q*.12,.35,.2,.8) for q in range(int((b-a)/.12))]
ping(F.V2,.7,.85); voicebip(A[5]); m.cut(F.V2-.02,F.PH-.05); m.S('m_horror-heartbeat-34',Z[5]-.05,.5,0,1.1,.9)
ping(F.PH,.8,.8); m.S('m_office-camera-08',F.PH+.05,.7); m.S('m_mechanical-siren-02',F.PH+.2,.22,-.3,1.15,1.6); m.tense(F.PH+.05,A[7]-.15,38,.8); m.n(F.PH+.05,'piano',38,1.4,100); m.n(F.PH+.05,'piano',39,1.4,90)
m.cut(A[7]-.12,F.DR); m.S('m_horror-creak-17',F.DR,.85,.5,1.4,.8); m.S('m_door-creak-01',F.DR+.05,.5,.5,.8); m.S('cinematic-thunder-big',F.DR+.15,.35); m.n(F.DR+.1,'choir',57,1.0,60)
[m.S('m_footsteps-heels-36',F.DR+.35,.5,.5,1.1,.45)]; m.sting(F.V4+.0,(45,48,51,57),'strings',.7,74)
r=F.RM; m.S('notification-failure-deflate',r,.85); m.S('impact-heavy-hard',r,.7); m.S('phone-vibrate-table',r+.02,.4,0,1,.4); m.wah(r+.30,.8)
a=F.ADD; ping(a,.8,1.2); m.S('notification-success-flourish',a+.03,.7); m.S('celebration-popper',a+.05,.4)
m.happy(a+.1,D-.3,138,48,.85,True,'clar'); ping(F.ST0,.6,1.1); voicebip(A[9]); m.S('m_crowd-cheer-43',Z[9]+.05,.28,0,1.1,1.0)
for q in range(4): ping(F.END+.35+q*.42,.38,1+.1*q)
m.finish()
