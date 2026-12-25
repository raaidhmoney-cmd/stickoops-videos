"""THE PEOPLE vs LINDA: the smart speaker takes the stand"""
from act import *
from speaker import nora
LT.update(side=-1,warm_='#fff0c0',dark='#1c1a4a',a=.26); NX_,NY_=1010,1150
def _wig(c,t):
    z=cub([(300,470),(230,520),(226,640),(262,720),(330,730),(352,640),(340,540),(350,420),(400,340),(540,320),(690,320),(750,400),(770,520),(760,620),(780,720),(850,720),(880,620),(866,500),(860,300),(780,130),(560,110),(350,110),(262,280),(300,470)],True); F(c,z,'#f4f1ff'); S(c,z,14)
    for x,y in ((262,520),(262,600),(290,670),(818,500),(828,590),(812,670),(330,300),(400,210),(500,168),(600,164),(700,200),(780,290)): c.drawCircle(x,y,34,pt('#f4f1ff')); c.drawCircle(x,y,34,pt(LN,1,Style=skia.Paint.kStroke_Style,StrokeWidth=9)); S(c,quad((x-12,y),(x,y-14),(x+13,y)),7,'#b9b3d6')
def _jface(c,t,p):
    z=cub([(470,664),(500,618),(570,640),(606,656),(640,640),(700,618),(730,660),(690,690),(640,696),(606,676),(570,700),(510,694),(470,664)],True); F(c,z,'#f4f1ff'); S(c,z,10)
def _slick(c,t):
    z=cub([(300,430),(270,300),(320,170),(440,130),(560,100),(720,110),(800,210),(810,260),(790,320),(776,380),(740,270),(620,240),(520,250),(400,260),(350,320),(336,440),(326,460),(306,460),(300,430)],True); F(c,z,'#2b2140'); S(c,z,13); [S(c,quad((370+q*70,260-q*8),(440+q*70,170-q*4),(560+q*50,150)),7,'#5a4a86') for q in range(3)]
JUDGE=dict(skin='#f3cdb4',suit='#2a2148',suitD='#1a1430',shirt='#ffffff',tie=None,belly=.75,hairs=_wig,face=_jface); LAW=dict(skin='#eab98f',suit='#3f63d8',suitD='#2a449e',shirt='#ffffff',tie='#ffc21f',hairs=_slick)
def court(c,r):
    c.drawRect(skia.Rect.MakeLTRB(-2060,-300,2900,1420),skia.Paint(Shader=lin((0,-300),(0,1420),['#1f9aa0','#33b8b2','#6fd4c4'])))
    for x in range(-2060,2900,320): rr(c,x+16,120,288,1000,14,'#2aa7a6',LN,9) if False else (c.drawRoundRect(skia.Rect.MakeXYWH(x+20,120,280,1010),12,12,pt('#ffffff',.10)),c.drawRoundRect(skia.Rect.MakeXYWH(x+20,120,280,1010),12,12,pt('#0f6a70',.6,Style=skia.Paint.kStroke_Style,StrokeWidth=6)))
    for x in (-1900,-780,60,1080,1820,2700): rr(c,x-46,-300,92,1720,6,'#fff6e4',LN,14); [c.drawLine(x+q,-300,x+q,1420,pt('#d8cbb0',1,StrokeWidth=7)) for q in (-20,0,20)]; rr(c,x-76,60,152,50,8,'#ffe2a0',LN,12); rr(c,x-70,1360,140,60,8,'#ffe2a0',LN,12)
    # seal and flags
    c.drawCircle(560,300,170,pt(LN)); c.drawCircle(560,300,154,pt('#ffc21f')); c.drawCircle(560,300,124,pt('#fff6d8')); L(c,560,220,560,380,12,LN); L(c,486,240,634,240,12,LN); [ (S(c,skia.Path().moveTo(x,240).lineTo(x-34,316).lineTo(x+34,316).close(),8),F(c,cub([(x-40,316),(x-30,350),(x+30,350),(x+40,316)],True),'#ff9d2e'),S(c,cub([(x-40,316),(x-30,350),(x+30,350),(x+40,316)],True),8)) for x in (490,630)]
    # judge's bench
    rr(c,170,820,780,600,14,'#a8542f',LN,18); [rr(c,206+q*246,890,216,460,10,'#c46a3c',LN,11) for q in range(3)]; rr(c,130,770,860,66,14,'#d9824a',LN,16); rr(c,430,850,260,70,10,'#ffe2a0',LN,11); text(c,'JUDGE',560,906,56,'#5a2a1a')
    c.drawRect(skia.Rect.MakeLTRB(-2060,1360,2900,1420),pt('#fff6e4')); c.drawLine(-2060,1360,2900,1360,pt(LN,1,StrokeWidth=9))
    c.drawRect(skia.Rect.MakeLTRB(-2060,1420,2900,2600),skia.Paint(Shader=lin((0,1420),(0,2300),['#e2587c','#b83a62']))); c.drawLine(-2060,1420,2900,1420,pt(LN,1,StrokeWidth=11)); [[c.drawCircle(x+(y//110%2)*75,y,9,pt('#ffc7d6',.6)) for x in range(-2130,2900,150)] for y in range(1500,2600,110)]
    glow(c,560,500,1100,'#fff6d0',.40)
def stand4(c):         # witness stand
    c.drawOval(skia.Rect.MakeXYWH(840,1660,340,70),blur(pt('#3a0a2a',.5),14)); rr(c,850,1180,320,510,14,'#c46a3c',LN,16); rr(c,884,1230,252,410,10,'#d9824a',LN,10); rr(c,820,1150,380,48,12,'#e89a5c',LN,14); z=cub([(900,1150),(880,1120),(930,1104),(1010,1106),(1090,1104),(1140,1120),(1120,1150)],False); z.close(); F(c,z,'#e3263e'); S(c,z,12); [c.drawCircle(x,1146,12,pt('#ffc21f')) for x in (898,1122)]; S(c,cub([(1160,1150),(1190,1040),(1160,980),(1110,980)]),14); S(c,cub([(1160,1150),(1190,1040),(1160,980),(1110,980)]),5,'#c9d3dd'); c.drawCircle(1104,982,20,pt(LN))
def table4(c,x,w=420,cc='#d9824a'): c.drawOval(skia.Rect.MakeXYWH(x-w/2-20,1880,w+40,60),blur(pt('#3a0a2a',.5),14)); rr(c,x-w/2+20,1520,w-40,390,10,'#a8542f',LN,15); rr(c,x-w/2+50,1560,w-100,300,8,'#c46a3c',LN,9); rr(c,x-w/2,1480,w,56,12,cc,LN,15)
SN=(13.0,16.0)
def loud(T): return ez(seg(T,SN[0]+.12,SN[0]+.5))*(1-ez(seg(T,SN[1]-.25,SN[1]-.02)))*(.72+.28*math.sin((T-SN[0])*2*math.pi/1.5))
JUR=[(-640,1330,'mom',{}),(-420,1330,'mike',dict(who=dict(skin='#c98a5a'))),(-200,1330,'linda',dict(th='green')),(-700,1500,'mike',dict(who=dict(skin='#ffd8c0'))),(-480,1500,'linda',dict(th='pink')),(-260,1500,'mike',dict(who=dict(skin='#8a5a3c'))),(-40,1500,'linda',dict(th='blue'))]
def jury(c,t):
    T=t; w=loud(T); rr(c,-860,1120,1000,120,10,'#a8542f',LN,14)
    for row in (0,1):
        for q,(x,y,who,ex) in enumerate(JUR):
            if (y>1400)!=bool(row): continue
            K=[(0,dict(eye=.7,px=.75)),(4.72,dict(eye=1,brow=46,mouth='open',hr=-5 if q%2 else 5)),(5.6,dict(eye=.75,brow=14,mouth='lips' if who!='mike' else 'flat',hr=0)),(13.1,dict(eye=.35,brow=-8,brow_a=20,mouth='open')),(15.85,dict(eye=1,brow=40,brow_a=0,mouth='lips' if who!='mike' else 'flat',px=.7)),(16.25+.05*q,dict(px=.95,eye=.6,brow=-4,brow_a=22)),(17.7,dict(mouth='smile' if who!='mike' else 'smirk',px=.7))]
            p=act(T,K,dict(LB if who!='mike' else MB,x=x,y=y+150,sc=.56,**ex)); up=60*ez(seg(T,16.62,16.8)); p['y']-=up+(16*abs(math.sin(T*15+q)) if 16.8<T<17.6 else 0)
            if w>.03: p.update(armL=(300,560),armR=(780,560),handL='open',handR='open',bendL=1,bendR=-1,over=1,gest=0); p['hr']-=9*w; p['lean']-=9*w; p['hx']+=7*w*math.sin(T*70+q)
            elif 16.62<T<17.7: p.update(armR=(780,560),handR='point',bendR=-1,gest=0)
            chr_(c,who,T,p,feet=False,spk='mom')
        rr(c,-880,1310+row*190,1040,60,12,'#d9824a',LN,14); rr(c,-860,1370+row*190,1000,150 if row==0 else 420,8,'#a8542f',LN,14)
    [rr(c,-820+q*192,1600,164,320,8,'#c46a3c',LN,9) for q in range(5)]
def judge(c,t):
    T=t; w=loud(T); p=act(T,[(0,dict(eye=.4,px=.6,brow=0)),(4.8,dict(eye=.7,brow=16)),(8.35,dict(px=-.7,eye=.8,brow=30)),(11.0,dict(px=.7,eye=.5,brow=0)),(13.1,dict(eye=1,brow=50,mouth='open')),(15.9,dict(eye=.9,mouth='flat',brow=30)),(17.9,dict(eye=.5,brow=0)),(21.3,dict(eye=1,brow=54,mouth='flat',px=.6)),(22.5,dict(sweat=1.6,px=0)),(22.95,dict(px=-.8)),(23.3,dict(px=.8)),(23.65,dict(px=0,mouth='worry')),(24.0,dict(eye=1,brow=40))],dict(MB,x=560,y=1190,sc=.74,who=JUDGE,sweat=0,armL=(330,985),handL='fist'))
    p['hx']+=8*w*math.sin(T*64); bang=0
    if T>23.95: u=T-24.0; bang=1; k=abs(math.sin(u*11))*(1-seg(T,25.2,25.5)); p.update(armR=(800,560+230*(1-k)),bendR=-1,over=0,gest=0,handR=lambda c:(c.rotate(40-70*k),L(c,0,20,0,-90,14,'#c98a5a',10),rr(c,-56,-140,112,60,12,'#a8542f',LN,11)))
    if T>25.42: k=ez(seg(T,25.42,25.62)); p['y']+=560*k
    if w>.03:      # the wig leaves
        q=dict(JUDGE); q['hairs']=lambda c,t:None; p['who']=q
    c.save(); c.clipRect(skia.Rect.MakeLTRB(-1100,-300,2100,800))
    if 22.6<T<25.5: k=ez(seg(T,23.72,24.0)); c.save(); c.translate(950,660+520*k+6*math.sin(T*50)*(0<k<1)); c.rotate(7); c.save(); c.scale(1,-1); shovel(c,0,1.05); c.restore(); rr(c,-104,-60,208,86,8,'#ffffff',LN,11); text(c,'JUDGE',0,2,56,'#e3263e'); c.restore()
    chr_(c,'mike',T,p,feet=False,spk='judge')
    if w>.03: h=wpt(p,(570,330)); c.save(); c.translate(h[0]+40*w+20*math.sin(T*9),h[1]-150*w); c.rotate(20*math.sin(T*7)); c.scale(.74,.74); c.translate(-570,-420); _wig(c,T); c.restore()
    c.restore()
def runner(c,T):
    if 25.62<T<26.7: k=seg(T,25.62,26.6); q=act(T,[(0,{})],dict(MB,x=lerp(-60,2050,k),y=1990-14*abs(math.sin(T*20)),sc=.86,who=JUDGE,walk=26,stride=90,eye=1,brow=50,mouth='open',lean=14,armR=(760,640),handR=lambda c:shovel(c,24),bendR=-1,armL=(330,800),gest=0)); chr_(c,'mike',T,q,spk='nobody')
def shovel(c,ang,s=.8):
    c.save(); c.scale(s,s); c.rotate(ang); L(c,0,-230,0,250,20,'#c98a5a',12); rr(c,-42,-260,84,32,12,'#e3263e',LN,11); z=cub([(-58,240),(58,240),(66,330),(50,400),(20,430),(0,446),(-20,430),(-50,400),(-66,330),(-58,240)],True); F(c,z,'#c9d3dd'); S(c,z,13); S(c,quad((0,262),(4,330),(0,400)),7,'#8d99a6'); c.restore()
def lawyer(c,t):
    T=t; p=act(T,[(0,dict(eye=.8,px=.7,brow=10,armR=(780,760),handR='point',bendR=-1)),(2.3,dict(armR=(640,960),handR='fist',eye=.6,mouth='smirk')),(4.8,dict(px=-.7,eye=.55,brow=16)),(8.4,dict(px=-.8,eye=.9,brow=30,mouth='flat')),(13.1,dict(eye=.3,mouth='grit',brow=10)),(16.0,dict(eye=1,brow=46,mouth='flat',px=-.2)),(17.0,dict(px=-.8)),(18.3,dict(px=-.2,brow=10,brow_a=-14,mouth='worry')),(18.85,dict(brow=30,brow_a=16,px=.75,armR=(790,690),handR='point',eye=1)),(20.9,dict(mouth='flat')),(22.6,dict(px=-.5,py=-.8,eye=1,brow=56,brow_a=0,armR=(640,980),handR='open')),(24.1,dict(eye=1))],dict(MB,x=640,y=1840,sc=.80,who=LAW)); p['smirk']=1 if p['mouth']=='smirk' else 0; w=loud(T)
    if w>.03: p.update(armL=(300,560),armR=(760,560),handL='open',handR='open',over=1,bendL=1,bendR=-1,gest=0); p['lean']-=10*w; p['hx']+=7*w*math.sin(T*66)
    chr_(c,'mike',T,p,spk='lawyer')
def brace(c,t):
    rr(c,398,742,250,84,30,'#fffaf0',LN,13); [L(c,430+q*60,760,430+q*60,808,6,'#cfc4ae') for q in range(4)]; z=cub([(300,300),(420,350),(640,330),(790,250),(780,200),(640,270),(430,290),(310,240),(300,300)],True); F(c,z,'#fffaf0'); S(c,z,11); c.save(); c.translate(400,300); c.rotate(-20); rr(c,-40,-14,80,28,6,'#ffc9a0',LN,8); c.restore()
def victim(c,t):
    T=t; p=act(T,[(0,dict(eye=.7,px=-.7,sad=1,brow=30,brow_a=-14)),(6.7,dict(eye=1,brow=44)),(7.1,dict(armR=(760,740),handR='point',bendR=-1)),(8.4,dict(eye=.9,armR=(560,900))),(11.6,dict(px=-.5,eye=1,brow=54,brow_a=0,mouth='flat')),(13.0,dict(px=0)),(13.6,dict(eye=.4,blush=1.6,mouth='worry',brow=20,brow_a=-16)),(16.0,dict(eye=1,px=-.8,brow=50)),(17.62,dict(brow=20,brow_a=20,hr=6)),(18.3,dict(eye=.4,brow_a=-14,mouth='worry')),(22.6,dict(eye=1,brow=50,brow_a=0,mouth='open'))],dict(MB,x=1520,y=1840,sc=.80,flip=True,over_=brace,blush=0,armR=(560,900),handR='fist',bendR=1)); chr_(c,'mike',T,p); table4(c,1530,420,'#4f8fe0'); q=wpt(p,(500,1010))
def accused(c,t):
    T=t; p=act(T,[(0,dict(eye=.5,px=.6,mouth='lips',brow=4)),(2.6,dict(eye=.8,brow=30)),(5.4,dict(px=.2,eye=.5,brow=10)),(6.6,dict(eye=.9,px=-.4,brow=30)),(8.25,dict(eye=1,brow=-6,brow_a=26,px=.75,armR=(780,640),handR='point',bendR=-1,hr=-5)),(11.1,dict(armR=(640,960),handR='fist',eye=.5,brow_a=10,brow=0)),(12.0,dict(mouth='smile',eye=.42)),(15.9,dict(px=0,eye=.45,mouth='smile')),(17.7,dict(eye=.36,px=.7,mouth='smile',armR=(700,700),handR='open',bendR=1)),(18.8,dict(armR=(640,960))),(21.3,dict(eye=1,brow=46)),(24.2,dict(mouth='grin',eye=.8))],dict(LB,x=150,y=1840,sc=.80,th='yellow',armL=(330,1000)))
    k=ez(seg(T,8.2,8.38))*(1-ez(seg(T,11.1,11.4))); p['y']-=30*k; chr_(c,'linda',T,p); table4(c,150)
    if 8.38<T<9: [S(c,quad((40+q*56,1470),(30+q*60,1430-30*seg(T,8.4,8.6)),(20+q*66,1400-40*seg(T,8.4,8.6))),9,col('#ffffff',1-seg(T,8.5,8.9))) for q in range(5)]
def room5(c,t,a,d,dof=False):
    T=t; c.save(); cam(c,*KT.OV[0]); im,b,r=Lo.st('court_'); c.drawImageRect(b if dof else im,r,LQ); judge(c,T); w=loud(T)
    jury(c,T); stand4(c); m=.15+.75*seg(T,21.0,21.4)*(1-seg(T,24,24.4))+.4*(5.2<T<8.2); nora(c,NX_,NY_-34,.94*(1+.10*w*math.sin(T*50)),T,m)
    if w>.03:
        for q in range(5): u=(T*1.7+q/5)%1; c.drawCircle(NX_,NY_-190,90+950*u,pt('#ffffff',.75*(1-u)*w,Style=skia.Paint.kStroke_Style,StrokeWidth=16*(1-u)+4))
        for q in range(16): u=(T*.9+q*.19)%1; x=NX_-200-1300*u+60*math.sin(q); y=900+(q*127)%700-240*math.sin(u*3.1); c.save(); c.translate(x,y); c.rotate(q*40+500*u); rr(c,-34,-44,68,88,4,'#ffffff',LN,8); [L(c,-20,-22+k*18,20,-22+k*18,4,'#b9b3c6') for k in range(3)]; c.restore()
    T<26.55 and victim(c,T); accused(c,T); T<26.5 and lawyer(c,T); runner(c,T); c.restore()
    if w>.03: big(c,T,13.35,'KHRRRR',540,1500,250,2.5,-6,'#ffffff','#ffe14a')
    big(c,T,24.02,'BANG!',700,250,210,.6,8); big(c,T,24.30,'BANG!',380,1330,210,.5,-8)
def fin(c,t,a,d): room5(c,t,a,d); title(c,a-.05,'WHAT DOES YOURS','KNOW ABOUT YOU?',330,120,130)
def R(x,y,z,r=0,sy=900): return (x,y+(960-sy)/z,z,r)
EDL_=[
(0,'r0',R(620,1060,.80,0,1090),R(680,1070,.88,0,1080),'s','',1620),
(1.14,'r',R(650,1130,1.55,-2,820),R(690,1110,1.75,0,820),'s','zoom',1500),
(2.45,'r',R(1010,1010,2.1,0,860),R(1010,1005,2.45,0,860),'s','zoom',1500),
(4.68,'r',R(-370,1180,1.25,-4,860),R(-370,1180,1.38,2,860),'e','whipl',1480),
(5.25,'r',R(1010,1010,2.3,0,860),R(1010,1000,2.75,2,860),'s','whipr',1500),
(6.95,'r',R(1500,1150,1.65,2,840),R(1500,1140,1.85,0,840),'s','whipr',1480),
(8.25,'r',R(170,1120,1.75,-5,840),R(170,1110,1.95,-2,840),'e','whipl',1480),
(9.85,'r',R(560,560,1.75,0,860),R(560,550,1.9,0,860),'s','cut',1480),
(10.55,'r',R(170,1130,1.65,0,840),R(170,1130,1.72,0,840),'s','cut',1480),
(11.35,'r',R(1010,1010,2.3,0,860),R(1010,1000,2.9,0,860),'s','zoom',1500),
(13.0,'r',R(560,1080,.80,0,940),R(560,1080,.86,1.5,940),'s','zoom',1620),
(14.55,'r',R(-370,1180,1.15,3,880),R(-370,1180,1.2,-3,880),'s','whipl',1500),
(15.35,'r',R(560,500,1.45,-2,900),R(560,500,1.55,2,900),'s','whipr',1500),
(16.0,'r',R(1500,1150,1.75,0,840),R(1500,1150,1.9,0,840),'s','cut',1480),
(16.55,'r',R(-370,1180,1.18,-3,860),R(-370,1160,1.32,0,860),'e','whipl',1500),
(17.62,'r',R(1500,1130,1.85,4,830),R(1500,1130,2.0,0,830),'e','whipr',1480),
(18.25,'r',R(170,1130,1.8,0,840),R(170,1130,1.9,0,840),'s','cut',1480),
(18.85,'r',R(700,1090,1.70,-2,830),R(690,1080,1.95,0,830),'s','whipr',1480),
(20.75,'r',R(1010,1010,2.3,0,860),R(1010,995,3.0,0,860),'s','zoom',1500),
(22.6,'r',R(560,530,1.9,0,850),R(560,520,2.2,0,850),'s','cut',1480),
(23.35,'r',R(740,560,1.55,4,880),R(745,560,1.65,2,880),'s','cut',1480),
(23.95,'r',R(590,560,1.7,-3,860),R(590,560,1.75,2,860),'e','cut',1500),
(25.42,'r',R(760,1080,.82,0,920),R(860,1080,.90,0,920),'s','cut',1580)]
def room0(c,t,a,d): room5(c,t,a,d); title(c,a+.3,'THE WITNESS IS','A SMART SPEAKER',250,112,122)
film('nora',EDL_,dict(r0=room0,r=room5,fin=fin),{'crime?','deserves','it?','Objection!','truck!','snoring.','Not','guilty!','Hey!','shovel?','Honor.','dismissed!'},shk=dict(r=lambda t,a:26*loud(t)*.6+imp(t,24.02,26)+imp(t,24.31,20)+imp(t,24.6,16)+imp(t,8.3,12)),capend={'snoring.':13.0},wp=None)
Lo.SETS['court_']=surf(court,4960,2900,1.2,2060,300)
KT.CAPY[:]=[(0,1.12,.765)]      # the opening covered the lawyer's mouth
if __name__=='__main__': KT.main()
