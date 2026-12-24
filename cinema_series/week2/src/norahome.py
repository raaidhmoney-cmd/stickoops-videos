"""SMART SPEAKER: she knows what you both searched for"""
from act import *
LT.update(side=1,warm_='#fff0c0',dark='#1c2a5a',a=.26); NX_,NY_=770,1232
def loft(c,r):
    c.drawRect(skia.Rect.MakeLTRB(-700,-300,2100,1420),skia.Paint(Shader=lin((0,-300),(0,1420),['#ff8a5c','#ffab73','#ffd09a'])))
    for x in range(-700,2100,220): c.drawRect(skia.Rect.MakeXYWH(x,-300,6,1720),pt('#d9663a',.45))
    for x,y,rr_,cc in ((-330,240,150,'#ffe14a'),(-140,330,90,'#ffffff')): c.drawCircle(x,y,rr_,pt(cc,.35))
    # shelves, plants, big window
    rr(c,980,250,560,620,20,'#ffffff',LN,15); c.drawRect(skia.Rect.MakeXYWH(1014,284,492,552),skia.Paint(Shader=lin((0,284),(0,836),['#6fd0ff','#d8f6ff']))); [ (c.drawCircle(1100+dx,470+dy,q,pt('#ffffff',.95))) for dx,dy,q in ((0,0,40),(50,-16,52),(110,4,38))]; [F(c,hexs_([(x,836),(x,836-h),(x+90,836-h),(x+90,836)]),cc) for x,h,cc in ((1014,190,'#8fb7f0'),(1110,270,'#7aa2e6'),(1210,160,'#9fc4f5'),(1310,320,'#7aa2e6'),(1416,210,'#8fb7f0'))]; L(c,1260,284,1260,836,12,'#ffffff',8); L(c,1014,560,1506,560,12,'#ffffff',8)
    rr(c,300,300,540,44,10,'#7a4a34',LN,12); rr(c,300,560,540,44,10,'#7a4a34',LN,12)
    for i,(x,h,cc) in enumerate(((330,120,'#3cb5a0'),(380,150,'#ff5d73'),(432,104,'#ffe14a'),(480,140,'#4f8fe0'))): rr(c,x,300-h,44,h,5,cc,LN,10)
    from tripfilm import plant; plant(c,730,300,.9); c.drawCircle(400,500,58,pt(LN)); c.drawCircle(400,500,46,pt('#4fc3c8')); rr(c,470,460,150,100,12,'#ffffff',LN,11); heart(c,545,512,.8); rr(c,680,430,100,130,16,'#e8437a',LN,11)
    # the height chart somebody has been keeping
    rr(c,-190,560,70,860,8,'#ffe9a8',LN,11); [c.drawLine(-190,1420-q*43,-190+(46 if q%5==0 else 26),1420-q*43,pt(LN,1,StrokeWidth=6)) for q in range(1,20)]
    c.drawRect(skia.Rect.MakeLTRB(-700,1360,2100,1420),pt('#ffffff')); c.drawLine(-700,1360,2100,1360,pt(LN,1,StrokeWidth=9)); c.drawRect(skia.Rect.MakeLTRB(-700,1420,2100,2500),skia.Paint(Shader=lin((0,1420),(0,2200),['#4fb8b0','#2f8f92']))); c.drawLine(-700,1420,2100,1420,pt(LN,1,StrokeWidth=11))
    for y in range(1420,2500,130):
        for x in range(-760,2100,260): z=hexs_([(x+130*((y//130)%2),y+65),(x+130+130*((y//130)%2),y),(x+260+130*((y//130)%2),y+65),(x+130+130*((y//130)%2),y+130)]); S(c,z,5,col('#1f6f74',.55))
    rr(c,1620,380,330,1040,12,'#7a4fd0',LN,16); rr(c,1656,420,258,420,10,'#9a73ea',LN,10); rr(c,1656,880,258,480,10,'#9a73ea',LN,10); c.drawCircle(1664,900,17,pt(LN)); c.drawCircle(1664,900,10,pt('#ffe14a')); glow(c,1260,560,1100,'#fff6d0',.42)
def island(c):
    c.drawOval(skia.Rect.MakeXYWH(150,1700,1010,110),blur(pt('#0e2a3a',.5),18)); rr(c,200,1290,910,450,16,'#ffffff',LN,16); [rr(c,236+q*290,1330,260,370,10,'#dff3ff',LN,9) for q in range(3)]; rr(c,150,1236,1010,64,20,'#3a4a8a',LN,16); c.drawRoundRect(skia.Rect.MakeXYWH(172,1246,966,14),7,7,pt('#ffffff',.4))
    z=cub([(300,1236),(300,1180),(420,1180),(460,1180),(500,1180),(500,1236)],False); F(c,z,'#ffc21f'); S(c,z,12); [ (c.drawCircle(350+q*48,1168-(q%2)*12,30,pt(LN)),c.drawCircle(350+q*48,1168-(q%2)*12,21,pt(('#ff5d73','#8fdc45','#ff9d2e')[q]))) for q in range(3)]
def nora(c,x,y,s,t,mood=0):
    """the speaker: a soft pastel can with a ring of light for a face"""
    e=KT.env_(t,'nora'); T=KT.TAU[0] or t; cc=mixc('#4fe0ff','#ff3b4e',mood); c.save(); c.translate(x,y); c.scale(s,s*(1+.05*e)); c.drawOval(skia.Rect.MakeXYWH(-110,-16,220,40),blur(pt('#0e1a3a',.5),10)); glow(c,0,-150,330*(1+.35*e),cc,.40+.4*e)
    z=cub([(-86,-10),(-92,-120),(-88,-230),(-78,-250),(-40,-268),(40,-268),(78,-250),(88,-230),(92,-120),(86,-10),(50,6),(-50,6),(-86,-10)],True); c.drawPath(z,skia.Paint(Shader=lin((-90,0),(90,0),['#ffffff','#f3ecff','#b9a9e0']),AntiAlias=True)); c.save(); c.clipPath(z,skia.ClipOp.kIntersect,True); [c.drawCircle(-80+i*18+(j%2)*9,-20-j*16,3.6,pt('#8d7bb8',.7)) for i in range(11) for j in range(6)]; c.restore(); S(c,z,13)
    c.drawOval(skia.Rect.MakeXYWH(-64,-276,128,30),pt(LN)); c.drawOval(skia.Rect.MakeXYWH(-54,-270,108,18),pt(cc))
    c.drawCircle(0,-168,60,pt('#1a1636')); c.drawCircle(0,-168,60,pt(LN,1,Style=skia.Paint.kStroke_Style,StrokeWidth=10))
    for q in range(16): a=q/16*2*math.pi+T*1.6; k=.35+.65*max(0,math.sin(a*2-T*9*(e>.05)))*min(1,.3+e); c.drawCircle(46*math.cos(a),-168+46*math.sin(a),6+3*e*k,pt(cc,k))
    if e>.05: z=skia.Path(); z.moveTo(-28,-168); [z.lineTo(-28+q*4,-168+22*e*math.sin(q*1.3+T*38)*math.sin(math.pi*q/14)) for q in range(1,15)]; S(c,z,7,cc)
    else: w=KT.blinkn(T,5); c.drawRoundRect(skia.Rect.MakeXYWH(-20,-172-9*w,40,8+18*w),9,9,pt(cc))
    c.restore()
def mood(t): return st(t,[(0,0),(4.75,.35),(6.95,1),(12.2,.2),(17.6,.9),(20.5,.25),(26.0,1)],.5)
MK=[(0,dict(eye=.75,px=.75,py=.3,brow=10,brow_a=8,hr=6,mouth='flat')),(1.95,dict(px=.8,eye=.85,brow=20)),(3.55,dict(eye=.35,mouth='smirk',brow=24,hr=-8,px=.3)),(4.65,dict(eye=.55,px=.7,mouth='smirk',hr=2)),(5.75,dict(eye=.75,brow=14)),(6.55,dict(mouth='flat',eye=.9,brow=30)),(7.6,dict(eye=1,brow=44,mouth='worry',brow_a=-8)),(9.0,dict(px=.7,sweat=1.2,sad=1,brow=52)),(10.35,dict(px=.8,hr=-4)),(11.75,dict(px=-.3,py=-.6,eye=1,brow=56,mouth='flat')),(12.15,dict(px=.85,py=0)),(13.2,dict(mouth='worry',eye=.9)),(14.9,dict(eye=1,brow=56)),(16.5,dict(eye=1,px=.5,brow=50)),(17.45,dict(px=.6,brow=30,mouth='worry')),(18.85,dict(eye=1,brow=54,px=0,mouth='flat')),(19.35,dict(px=.8,eye=.45,brow=0,brow_a=16)),(19.95,dict(px=.35,py=.5,eye=.5,hr=6))]
def Mk(t):
    p=act(t,MK,dict(MB,sc=.84,x=330,y=1720,sweat=0,vein=None)); k=ez(seg(t,10.05,10.45)); p['x']=lerp(330,40,k); p['y']=lerp(1720,1700,k); p['walk']=13 if 10.05<t<10.45 else 0
    if t<3.4: p.update(armL=(640,1000),handL='fist')
    if p['mouth']=='smirk': p['smirk']=1
    return p
def Lk(t):
    p=act(t,[(12.0,dict(eye=.9,px=-.7,brow=20,mouth='grin')),(13.2,dict(eye=.6,mouth='smile')),(13.75,dict(px=-.5,eye=.9,brow=24)),(14.95,dict(eye=1,brow=46,mouth='lips',px=-.2)),(15.15,dict(px=-.7,brow=-2,brow_a=14)),(17.4,dict(eye=.7)),(18.85,dict(eye=1,brow=50,brow_a=0,px=0)),(19.35,dict(px=-.8,eye=.42,brow=0,brow_a=20)),(19.95,dict(px=-.45,py=.5,hr=-6))],dict(LB,sc=.84,x=1340,y=1720,th='green',flip=True))
    k=ez(seg(t,12.0,12.35)); p['x']=lerp(1760,1210,k); p['walk']=14 if t<12.35 else 0; u=seg(t,12.75,13.05)
    def tape(c): L(c,0,0,0,0,1,LN); rr(c,-34,-40,68,68,16,'#ffc21f',LN,11); c.drawCircle(0,-6,13,pt(LN)); l=170*(1-ez(u)); l>4 and rr(c,-34-l,-34,l,16,3,'#fff6a0',LN,7)
    p.update(armL=(320,850),bendL=1,handL=tape,over=1); return p
def room4(c,t,a,d,dof=False):
    c.save(); q=KT.OV[0]; cam(c,*q); im,b,r=Lo.st('loft_'); c.drawImageRect(b if dof else im,r,LQ)
    if t>11.1:       # the pencil mark that was already there
        k=bk(seg(t,11.10,11.24),1.6); y=732; c.save(); c.translate(-155,y); c.scale(k,k); L(c,-40,0,330,0,11,'#e3263e',9); rr(c,-250,-62,200,116,14,'#e3263e',LN,13); text(c,"5' 9\"",-150,20,78,'#ffffff',LN,14); c.restore()
    if t>12.0: chr_(c,'linda',t,Lk(t))
    chr_(c,'mike',t,Mk(t)); island(c); nora(c,NX_,NY_,1.0,t,mood(t))
    if t<3.4: p=Mk(t); a_=wpt(p,(432,796)); h=(560,1228); S(c,quad(a_,(430,1240),h),11); c.drawCircle(*h,14,pt(LN))
    c.restore(); m=mood(t)*(1 if 6.9<t<12 else .4); m>.05 and c.drawPaint(skia.Paint(Shader=rad((540,900),1250,[('#3a0a2a',0),('#3a0a2a',.25*m),('#1a0420',.78*m)],[0,.5,1])))
def door4(c,t,a,d):       # two parcels
    c.drawPaint(skia.Paint(Shader=lin((0,0),(0,1920),['#5a3fae','#8f6fe0']))); [c.drawRect(skia.Rect.MakeXYWH(x,0,60,1920),pt('#ffffff',.06)) for x in range(0,1080,120)]; c.drawRect(skia.Rect.MakeXYWH(0,1560,1080,360),pt('#e8a05a')); c.drawLine(0,1560,1080,1560,pt(LN,1,StrokeWidth=14)); rr(c,90,1500,900,150,40,'#3cb5a0',LN,16); text(c,'WELCOME',540,1602,86,'#ffffff')
    for q,(x,nm,cc,ro) in enumerate(((330,'HIS','#4f8fe0',-7),(750,'HERS','#ff5d8f',7))):
        k=bk(seg(a,.05+q*.42,.20+q*.42),1.3); 
        if k<=0: continue
        c.save(); c.translate(x,1540-(1-min(1,k))*500); c.rotate(ro); c.scale(1.15,1.15); z=cub([(-34,-900),(-60,-930),(60,-930),(34,-900),(30,-700),(28,-560),(28,-430),(120,-400),(130,-330),(120,-180),(110,-80),(30,-10),(0,4),(-30,-10),(-110,-80),(-120,-180),(-130,-330),(-120,-400),(-28,-430),(-28,-560),(-30,-700),(-34,-900)],True); F(c,z,'#d9a25f'); S(c,z,17); [S(c,quad((-30-(y>-430)*84,y),(0,y+14),(30+(y>-430)*84,y)),13,'#b8834a') for y in (-820,-640,-300,-160)]; rr(c,-84,-300,168,110,10,'#ffffff',LN,11); text(c,nm,0,-222,70,cc); z=hexs_([(0,-452),(-80,-510),(-74,-410)]); F(c,z,cc); S(c,z,10); z=hexs_([(0,-452),(80,-510),(74,-410)]); F(c,z,cc); S(c,z,10); c.drawCircle(0,-452,20,pt(LN)); c.drawCircle(0,-452,12,pt(cc)); c.restore()
# ------------------------------------------------ the garden, that night
def garden(c,r):
    c.drawRect(skia.Rect.MakeLTRB(-400,-300,1500,1400),skia.Paint(Shader=lin((0,-300),(0,1400),['#1f2f9a','#4a4fd0','#a06fe0','#ff9fc0']))); [c.drawCircle((q*173)%1900-400,(q*97)%800-280,2+q%3*1.6,pt('#ffffff',.9)) for q in range(80)]; c.drawCircle(800,190,120,pt('#fff6d8')); c.drawCircle(766,160,22,pt('#f0e0b0')); c.drawCircle(836,226,30,pt('#f0e0b0')); glow(c,800,190,560,'#fff6d8',.55)
    F(c,cub([(-400,1100),(-200,960),(0,1000),(200,1060),(500,1120),(800,960),(1000,1000),(1300,1040),(1500,980),(1500,1400),(-400,1400),(-400,1100)],True),'#3a8f9a')
    for q in range(13): x=-400+q*150; rr(c,x,960+20*(q%2),120,480,10,'#f2f0ff',LN,12); z=hexs_([(x,966+20*(q%2)),(x+60,910+20*(q%2)),(x+120,966+20*(q%2))]); F(c,z,'#f2f0ff'); S(c,z,12)
    rr(c,-420,1060,1940,44,6,'#dcd8f8',LN,11); rr(c,-420,1260,1940,44,6,'#dcd8f8',LN,11)
    S(c,cub([(-420,820),(0,1000),(300,960),(540,820),(800,1000),(1100,980),(1500,800)]),9); 
    c.drawRect(skia.Rect.MakeLTRB(-400,1400,1500,2500),skia.Paint(Shader=lin((0,1400),(0,2100),['#3fae7a','#237a5c']))); c.drawLine(-400,1400,1500,1400,pt(LN,1,StrokeWidth=11)); [S(c,quad((x,y),(x+8,y-26),(x+20,y-34)),7,'#57d08c') for x,y in [((q*139)%1900-400,1450+(q*71)%600) for q in range(60)]]
    for x,cc in ((-60,'#ff5d73'),(40,'#ffe14a'),(1010,'#ff9fd0'),(1110,'#ff9d2e')): L(c,x,1500,x,1420,8,'#237a5c',6); [ (c.drawCircle(x+20*math.cos(a),1410+20*math.sin(a),16,pt(LN)),c.drawCircle(x+20*math.cos(a),1410+20*math.sin(a),11,pt(cc))) for a in np.linspace(0,6.28,6)[:-1]]; c.drawCircle(x,1410,10,pt('#ffffff'))
def bulbs(c,t):
    for q in range(17):
        u=q/16; x=-420+1920*u; y=820+180*abs(math.sin(u*math.pi*2.2)); cc=('#ffe14a','#ff7fae','#7fe0ff','#8fdc45')[q%4]; k=.7+.3*math.sin(t*4+q*2); glow(c,x,y+24,90,cc,.8*k); c.drawCircle(x,y+24,17,pt(LN)); c.drawCircle(x,y+24,11,pt(cc))
def shov(c,ang):
    c.rotate(ang); L(c,0,-230,0,250,20,'#c98a5a',12); rr(c,-42,-260,84,32,12,'#e3263e',LN,11); z=cub([(-58,240),(58,240),(66,330),(50,400),(20,430),(0,446),(-20,430),(-50,400),(-66,330),(-58,240)],True); F(c,z,'#c9d3dd'); S(c,z,13); S(c,quad((0,262),(4,330),(0,400)),7,'#8d99a6')
def dig(t,ph): u=((t-20.4)*1.05+ph)%1; return u
def garden_(c,t,a,d):
    c.save(); cam(c,*KT.OV[0]); im,b,r=Lo.st('garden_'); c.drawImageRect(im,r,LQ); bulbs(c,t); fill=ez(seg(t,22.6,24.7)); HX,HY=540,1640
    # the hole
    c.drawOval(skia.Rect.MakeXYWH(HX-250,HY-70,500,150),pt(LN)); c.drawOval(skia.Rect.MakeXYWH(HX-236,HY-58,472,128),pt('#3a2030')); c.save(); q=skia.Path(); q.addOval(skia.Rect.MakeXYWH(HX-236,HY-58,472,128)); q.addRect(skia.Rect.MakeXYWH(HX-236,HY-600,472,600)); c.clipPath(q); fill<.98 and nora(c,HX,HY+96,.92,t,mood(t)); 
    if fill>0: z=cub([(HX-250,HY+110),(HX-200,HY+90-190*fill),(HX-90,HY+80-230*fill),(HX,HY+80-240*fill),(HX+90,HY+80-230*fill),(HX+200,HY+90-190*fill),(HX+250,HY+110)],False); z.close(); F(c,z,'#7a4a34'); S(c,z,11)
    c.restore(); S(c,cub([(HX-250,HY+5),(HX-240,HY+70),(HX-120,HY+84),(HX,HY+84),(HX+120,HY+84),(HX+240,HY+70),(HX+250,HY+5)]),14)
    if fill>.6: z=cub([(HX-262,HY+30),(HX-200,HY-70),(HX-110,HY-120*fill),(HX,HY-130*fill),(HX+110,HY-120*fill),(HX+200,HY-70),(HX+262,HY+30),(HX+140,HY+90),(HX-140,HY+90),(HX-262,HY+30)],True); F(c,z,'#8f5a3c'); S(c,z,14); [c.drawCircle(HX-190+q*42,HY+10+14*math.sin(q*2),9,pt('#6d4028')) for q in range(10)]
    if t>25.7: g=.5+.5*KT.env_(t,'nora'); glow(c,HX,HY-30,360,'#ff3b4e',.9*ez(seg(t,25.75,26.0))*g); [c.drawCircle(HX+46*math.cos(q),HY-34+20*math.sin(q),6,pt('#ff9fa8',g)) for q in np.linspace(0,6.28,13)]
    busy=t<24.75; walk_=0
    for who,x,fl,th in (('mike',170,False,None),('linda',910,True,'green')):
        u=dig(t,0 if who=='mike' else .5); down=math.sin(u*2*math.pi)
        if who=='mike': p=act(t,[(20.4,dict(eye=.6,px=.7,py=.5,brow=8,mouth='smirk')),(22.35,dict(px=.8,py=0,eye=.8)),(23.0,dict(py=.5,px=.6)),(24.75,dict(px=.8,py=0,eye=.5,mouth='smirk',blush=1.2,hr=6)),(25.75,dict(eye=.9,px=.5,py=.5,brow=30,mouth='flat',hr=0)),(26.1,dict(eye=1,brow=56,mouth='open',blush=0)),(27.5,dict(px=0,py=0,mouth='flat',eye=1))],dict(MB,x=x,y=1690,sc=.78,flip=fl))
        else: p=act(t,[(20.4,dict(eye=.6,px=.7,py=.5,mouth='smile')),(21.2,dict(eye=.4,brow=0,brow_a=14,px=.6,py=.6)),(23.0,dict(eye=.7,brow_a=0)),(24.75,dict(px=.8,py=0,eye=.45,mouth='smile',blush=1.4,hr=6)),(25.75,dict(eye=.9,px=.5,py=.5,brow=24,mouth='lips',hr=0)),(26.1,dict(eye=1,brow=54,mouth='open')),(27.5,dict(px=0,py=0,mouth='lips'))],dict(LB,x=x,y=1690,sc=.78,flip=fl,th=th))
        if p['mouth']=='smirk': p['smirk']=1
        if busy: p['lean']+=10+9*down; p['hy']+=10*down; p.update(armL=(600,900+30*down),armR=(700,830+40*down),bendL=-1,bendR=1,over=1,gest=0)
        else: p.update(armL=(420,1000),armR=(690,960) if t<26 else (560,720),handR='open',gest=0)
        p=chr_(c,who,t,p); 
        if busy: h=wpt(p,(690,880+36*down)); s_=1 if not fl else -1; c.save(); c.translate(*h); c.scale(.74*s_,.74); shov(c,lerp(-38,-6,.5+.5*down)); c.restore()
        else: c.save(); c.translate(x-(190 if who=='mike' else -190),1560); c.scale(.74,.74); shov(c,-9 if who=='mike' else 9); c.restore()
    T=KT.TAU[0] or t
    for k in range(46):          # earth in the air
        t0=20.45+k*.092; u=(T-t0)/.62
        if 0<u<1 and T<24.85: s_=1 if k%2 else -1; toward=T>22.6; x0=HX+s_*(300 if toward else 120); vx=-s_*(330 if toward else -260); x=x0+vx*u*(.7+.3*math.sin(k)); y=HY-40-(560+60*math.sin(k*3))*u+760*u*u; c.save(); c.translate(x,y); c.rotate(k*50+300*u); rr(c,-13,-11,26,22,7,'#8f5a3c',LN,7); c.restore()
    for q in range(12): x=(q*163+40*math.sin(T*.8+q))%1500-200; y=1000+(q*97)%600+30*math.sin(T*1.1+q*2); k=.5+.5*math.sin(T*2.2+q*1.7); glow(c,x,y,46,'#e9ff9a',.9*k); c.drawCircle(x,y,5,pt('#ffffe0',k))
    if 24.9<t<26.0: k=seg(t,24.9,25.9); heart(c,540,1130-120*k,2.2*bk(cl(k*4),1.6),1-seg(k,.7,1))
    c.restore()
def fin(c,t,a,d): garden_(c,t,a,d); title(c,a-.1,'WHAT DOES YOURS','KNOW ABOUT YOU?',330,120,130)
def R(x,y,z,r=0,sy=900): return (x,y+(960-sy)/z,z,r)
EDL_=[
(0,'r',R(560,1090,1.12,-2,900),R(570,1090,1.25,0,900),'s','',1500),
(2.02,'r',R(770,1110,2.3,2,860),R(770,1105,2.55,0,860),'s','cut',1500),
(3.62,'r',R(360,1010,1.6,0,820),R(360,1005,1.72,0,820),'s','cut',1480),
(4.78,'r',R(360,1000,1.72,0,820),R(370,995,2.05,2,820),'s','',1480),
(7.0,'r',R(770,1105,2.5,-4,860),R(770,1100,3.0,0,860),'s','cut',1500),
(9.05,'r',R(355,985,2.0,3,800),R(355,980,2.4,-2,800),'s','cut',1480),
(10.12,'r',R(60,1100,1.22,0,900),R(40,1090,1.36,0,900),'s','cut',1600),
(12.0,'r',R(620,1090,.98,0,900),R(660,1090,1.04,0,900),'s','cut',1560),
(13.35,'r',R(770,1100,2.2,0,860),R(770,1100,2.4,0,860),'s','cut',1500),
(14.98,'r',R(1200,1000,1.6,-2,820),R(1200,1000,1.72,0,820),'s','cut',1480),
(16.38,'r',R(80,990,1.7,2,820),R(80,990,1.85,0,820),'s','whipl',1480),
(17.45,'dr',None,None,'s','cut',1720),
(19.05,'r',R(620,1080,1.0,0,900),R(640,1080,1.10,0,900),'s','cut',1560),
(20.42,'g',R(540,1230,.98,0,900),R(540,1240,1.05,0,900),'s','zoom',1560),
(21.75,'g',R(890,1130,1.6,0,820),R(885,1130,1.72,0,820),'s','cut',1500),
(23.0,'g',R(540,1260,1.05,0,900),R(540,1300,1.18,0,900),'s','cut',1560),
(25.6,'g',R(540,1430,1.5,0,900),R(540,1440,1.75,0,900),'s','',1500),
(27.75,'fin',R(540,1190,1.0,0,900),R(540,1190,1.06,0,900),'s','cut',1500)]
