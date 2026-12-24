"""Shorts 1 and 2 through the same kit: natural motion, close-ups, moves, live captions, grade"""
import json, kit as Kt
from kit import *
import loyal2 as L2
CUR=['']; noop=lambda *k,**q:None
_put={m:m.put for m in (L2,Lo)}
def putn(orig):
    def f(c,fn,p,t,x,y,sc,flip):
        keep=Kt._lit; box=[]
        Kt._lit=lambda c_,fn_,p_,*k,**q:box.append(p_); 
        try: lit2(c,fn,p,t,x,y,sc,flip)
        finally: Kt._lit=keep
        orig(c,fn,box[0],t,x,y,sc,flip)
    return f
def film(c,t):
    if CUR[0]=='loyal2':
        L2.frame3(c,t)
    else: Di.film4(c,t)
def orig(c,t,a,d): c.save(); OV[0] and cam(c,OV[0][0],OV[0][1],OV[0][2]*1.014,OV[0][3]); film(c,t); party(c,t); c.restore()
def party(c,t):
    if CUR[0]=='loyal2' and C2['three']<=t<C2['react']: lit2(c,dog,dict(eye=.4,px=.4,hat=1,tail=18*math.sin(t*12),hr=6*math.sin(t*9)),t,250,1800,.42,False,side=-1,a=.3)
C2=dict(L2.SHOT); C1=dict(Di.SHOT)
Z=lambda x,y,z,r=0,sy=None: (x+(540-x)*0,y+(960-(sy if sy else 760))/z,z,r)
O=(540,960,1.0,0)
def z(k): return (540,960,k,0)
E1=[(0,z(1.0),z(1.07),'s','',1205),(.68,Z(790,740,1.55,2),Z(790,740,1.72,0),'s','whipr',1330),(1.27,Z(300,760,1.55,-2),Z(300,760,1.70,0),'s','whipl',1330),(1.72,Z(600,1560,1.35,3,900),Z(610,1560,1.62,0,900),'s','up',1560),
(C2['bar'],z(1.0),z(1.06),'s','whipr',1205),(3.38,Z(150,820,1.9,0),Z(170,820,2.1,2),'c','cut',1400),(3.86,Z(860,790,1.45,0),Z(860,790,1.6,-2),'s','whipr',1400),
(C2['no'],z(1.0),z(1.08),'s','cut',1205),(4.62,z(1.08),Z(850,800,1.42,-2),'c','',1330),
(C2['call'],z(1.0),z(1.05),'s','whipl',1205),(6.0,z(1.05),Z(560,760,1.32,2),'c','',1330),(6.62,Z(560,760,1.55,-3),Z(560,760,1.7,0),'s','cut',1400),
(C2['split'],z(1.0),z(1.0),'s','zoom',990),
(C2['beach'],z(1.0),z(1.05),'s','whipr',1205),(10.06,Z(790,850,1.45,-2),Z(790,850,1.6,1),'s','cut',1400),
(C2['drown'],z(1.05),z(1.12),'s','whipl',1205),(11.66,z(1.12),Z(700,830,1.6,-4),'c','',1400),
(C2['throw'],Z(850,840,1.5,2),Z(850,840,1.6,0),'s','whipr',1400),(12.98,(540,900,1.12,0),(560,900,1.2,0),'s','cut',1400),(13.62,Z(330,820,1.7,-3),Z(330,820,1.9,3),'c','whipl',1400),
(C2['mom2'],z(1.0),Z(540,820,1.38,2),'c','flash',1330),
(C2['bed'],z(1.0),z(1.05),'s','whipl',1205),(16.30,Z(860,830,1.5,0),Z(860,830,1.72,-3),'c','cut',1400),(16.92,Z(420,820,1.45,2),Z(420,820,1.6,0),'s','whipl',1400),
(C2['roof'],(540,960,1.45,-2),(540,960,1.0,0),'e','fade',1480),(18.36,Z(480,1040,1.5,3),Z(500,1040,1.62,0),'s','cut',1480),
(C2['broke'],z(1.0),z(1.05),'s','whipr',1480),(19.9,Z(560,770,1.35,0),Z(560,770,1.55,2),'c','cut',1480),(20.34,z(1.03),z(1.07),'s','cut',1480),
(C2['street'],z(1.0),z(1.06),'s','whipr',1205),(21.66,Z(330,830,1.55,2),Z(400,830,1.7,0),'s','cut',1400),
(C2['hall'],z(1.0),(600,960,1.08,0),'s','fade',1205),(23.05,Z(640,900,1.12,0),Z(700,900,1.42,0),'c','',1400),
(C2['mike'],Z(540,800,1.2,0),Z(540,800,1.36,2),'s','flash',1330),(C2['girl'],Z(560,800,1.12,2),Z(560,800,1.28,0),'s','whipl',1330),(C2['huh'],Z(560,820,1.15,0),Z(560,820,1.5,0),'s','cut',1330),
(C2['mom'],Z(560,800,1.35,-3),z(1.05),'e','flash',1205),
(C2['three'],(540,960,1.22,0),z(1.0),'e','zoom',1205),(28.12,Z(560,850,1.45,2),Z(560,850,1.6,0),'s','cut',1400),
(C2['react'],z(1.0),z(1.0),'s','whipl',1205)]
E2=[(0,z(1.0),z(1.06),'s','',1205),(.70,Z(640,740,1.35,0),Z(640,740,1.5,2),'c','cut',1330),(1.06,Z(230,800,2.0,-3),Z(230,800,2.4,0),'s','whipl',1400),(1.46,Z(680,740,1.45,2),Z(680,740,1.65,0),'s','whipr',1400),
(C1['page1'],z(1.0),z(1.05),'s','up',960),(3.10,(560,900,1.05,0),(600,860,1.14,1),'s','',960),
(C1['cook'],z(1.0),z(1.05),'s','whipr',1205),(5.44,Z(610,720,1.4,-3),Z(610,720,1.6,0),'c','cut',1400),(6.02,Z(660,1250,1.35,3,800),Z(660,1250,1.7,-2,800),'s','cut',1480),
(C1['feed'],z(1.0),z(1.04),'s','whipl',1480),(7.14,Z(800,740,1.45,2),Z(800,740,1.55,0),'s','cut',1400),(7.50,Z(300,1090,1.6,-2),Z(300,1090,1.85,1),'c','cut',1400),
(C1['leave'],z(1.0),z(1.06),'s','whipr',1480),(8.70,Z(420,1010,1.5,2),Z(400,1010,1.72,-1),'c','cut',1480),
(C1['night'],z(1.0),z(1.05),'s','fade',1480),(10.5,Z(620,900,1.35,0),Z(620,900,1.5,-3),'c','',1480),(11.02,Z(290,820,1.7,3),Z(290,820,1.95,0),'s','cut',1400),
(C1['run'],z(1.0),z(1.04),'s','whipr',1205),(12.72,Z(840,800,1.45,-3),Z(840,800,1.6,2),'s','cut',1400),(13.36,z(1.03),z(1.0),'s','cut',1205),
(C1['last'],z(1.0),z(1.06),'s','fade',1480),(15.10,z(1.06),Z(580,790,1.38,-2),'x','',1480),
(C1['page2'],z(1.0),z(1.05),'s','zoom',960),
(C1['cry'],z(1.0),z(1.05),'s','flash',1205),(19.56,Z(590,760,1.3,2),Z(590,760,1.45,-2),'c','',1400),
(C1['turn'],z(1.0),z(1.0),'s','whipr',960),
(C1['page3'],z(1.0),z(1.04),'s','cut',960),(22.44,z(1.04),(560,900,1.12,-2),'c','',1130),
(C1['door'],z(1.0),z(1.05),'s','fade',1205),(24.36,Z(500,760,1.4,0),Z(500,760,1.55,2),'c','cut',1400),(24.92,Z(800,1300,1.35,-3,900),Z(800,1300,1.6,0,900),'c','cut',1560),
(C1['react'],z(1.0),z(1.0),'s','whipl',1205)]
KEYS=dict(loyal2=L2.KEY if hasattr(L2,'KEY') else set(Lo.KEY),diary=None)
def use(n):
    CUR[0]=n; tl=json.load(open(f'/home/claude/toonml/{n}/tl.json')); key=set(KY[n]); Lo.captions=noop
    if n=='loyal2':
        L2._cap=noop; [setattr(m,'put',putn(o)) for m,o in _put.items()]
    else: Di.lit=lit2
    setup(tl,[(t,'orig',A,B,m,tr,cy) for t,A,B,m,tr,cy in (E1 if n=='loyal2' else E2)],dict(orig=orig),key,fast=(),capend={'husband.':2.46} if n=='loyal2' else {'FITS':0}); Lo.HOLD[:]=[]
KY=dict(loyal2={'model','test','husband.','one.','bar.','married!','mom.','passed!','again,','two.','beach.','drowning.','wedding','photo.','Again!','three.','bed.','roof.','thousand','followed','opened.','Mike.','model.','sweetie.'},diary={'secret','diary.','one.','nothing.','two.','changed','food.','dog.','out.','ten.','time.','ran','life.','thirty.','last','page.','worked!','belly!','cried.','turned','fits.','Honey?','trip?'})
if __name__=='__main__': use(sys.argv[1]); sys.argv.pop(1); main()
