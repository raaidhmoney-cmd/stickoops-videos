"""THE SPIDER: negotiations fail"""
from act import *
import firesim as FS
_z=np.load('/home/claude/toonml/spider/fire.npz'); FT,FSm=_z['T'],_z['S']
WP=[(0,-1),(2.58,-.02),(2.62,0),(3.48,.9),(3.52,1.16),(6.35,1.3),(7.32,2.85),(8.5,4.05),(8.7,4.30),(10.6,6.4),(11.0,7.02),(11.6,7.55),(12.0,7.95),(13.3,9.6),(13.35,11.6),(13.6,11.8),(16.1,13.2),(17.4,14.6),(18.6,15.2),(20.4,15.95),(20.6,16.52),(27.1,23.1),(28.2,24.6),(31.6,28.0)]; o_=warp(WP)
LT.update(side=-1,warm_='#fff0c0',dark='#2a1a50',a=.26); T1=16.55
DX,DG,DHH=1210,1420,560          # bathroom door
def room3(c,r):
    c.drawRect(skia.Rect.MakeLTRB(-500,-300,2000,1420),skia.Paint(Shader=lin((0,-300),(0,1420),['#18b3b8','#3cc9c4','#83e2cf'])))
    for x in range(-500,2000,150):
        for y in range(-260,1300,170): c.save(); c.translate(x+(y//170%2)*75,y); c.rotate(45); rr(c,-20,-20,40,40,8,None) if False else c.drawRoundRect(skia.Rect.MakeXYWH(-17,-17,34,34),8,8,pt('#ffffff',.16)); c.restore()
    c.drawRect(skia.Rect.MakeLTRB(-500,1340,2000,1420),pt('#ffffff')); c.drawLine(-500,1340,2000,1340,pt(LN,1,StrokeWidth=9)); c.drawRect(skia.Rect.MakeLTRB(-500,1420,2000,2400),skia.Paint(Shader=lin((0,1420),(0,2200),['#ffb45c','#e8843a']))); c.drawLine(-500,1420,2000,1420,pt(LN,1,StrokeWidth=11))
    for y in range(1420,2400,96): c.drawLine(-500,y,2000,y,pt('#b85f22',.8,StrokeWidth=6)); [c.drawLine(x+(y//96%3)*140,y,x+(y//96%3)*140,y+96,pt('#b85f22',.8,StrokeWidth=5)) for x in range(-500,2000,420)]
    c.drawOval(skia.Rect.MakeXYWH(330,1640,900,240),pt(LN)); [c.drawOval(skia.Rect.MakeXYWH(330+k,1640+k*.27,900-2*k,240-k*.54),pt(cc)) for k,cc in ((12,'#e8437a'),(60,'#ffd98f'),(90,'#e8437a'),(210,'#ff9fc0'))]
    # window
    rr(c,560,430,380,460,16,'#ffffff',LN,14); c.drawRect(skia.Rect.MakeXYWH(590,460,320,400),skia.Paint(Shader=lin((0,460),(0,860),['#ffb36b','#ff7f9f']))); c.drawCircle(820,640,60,pt('#fff0a0')); F(c,hexs_([(590,860),(680,740),(760,800),(850,720),(910,790),(910,860)]),'#8f4fb0'); L(c,750,460,750,860,11,'#ffffff',8); L(c,590,650,910,650,11,'#ffffff',8); S(c,quad((590,460),(750,460),(910,460)),9)
    for sx in (-1,1): z=cub([(750+sx*20,400),(750+sx*150,440),(750+sx*230,430),(750+sx*250,400),(750+sx*262,600),(750+sx*240,800),(750+sx*262,980),(750+sx*200,900),(750+sx*170,560),(750+sx*20,400)],True); F(c,z,'#ffd21f'); S(c,z,12)
    rr(c,470,376,560,32,14,'#ffffff',LN,11)
    # wall by the bed: photo
    frame3(c,90,470); rr(c,1470,900,300,520,16,'#e8437a',LN,14); [ (rr(c,1494,924+q*160,252,140,10,'#ff6f9c',LN,9),c.drawCircle(1620,994+q*160,12,pt('#ffe14a'))) for q in range(3)]; c.drawOval(skia.Rect.MakeXYWH(1560,740,120,150),pt(LN)); c.drawOval(skia.Rect.MakeXYWH(1572,752,96,126),pt('#7a4fd0')); [S(c,quad((1620,750),(1620+q*40,650),(1620+q*70,640)),9,'#2f9e57') for q in (-1,0,1)]; [c.drawCircle(1620+q*70,630,26,pt(cc)) for q,cc in ((-1,'#ff5d73'),(0,'#ffe14a'),(1,'#ff9d2e'))]
    glow(c,750,650,900,'#ffe2a0',.40)
def frame3(c,x,y): rr(c,x,y,230,280,10,'#ffc21f',LN,12); rr(c,x+22,y+22,186,236,4,'#fff6e4',LN,6); heart(c,x+115,y+130,1.7)
def bed3(c):
    """a bed from the side, Linda stands on it"""
    c.drawOval(skia.Rect.MakeXYWH(-160,1660,900,90),blur(pt('#2a1a50',.4),16)); rr(c,-190,1090,60,620,20,'#b06a3a',LN,14); rr(c,-170,1500,830,130,18,'#b06a3a',LN,14); rr(c,630,1380,54,330,18,'#b06a3a',LN,14); rr(c,-140,1370,780,160,40,'#ffffff',LN,14)
    z=cub([(150,1356),(300,1376),(420,1340),(500,1360),(600,1372),(650,1380),(662,1440),(668,1520),(660,1570),(640,1590),(610,1560),(570,1586),(420,1566),(300,1590),(170,1566),(130,1500),(120,1420),(150,1356)],True); F(c,z,'#8f6fe0'); S(c,z,14); [S(c,quad((210+q*120,1400),(196+q*120,1470),(220+q*120,1550)),7,'#6746b8') for q in range(4)]; rr(c,-120,1290,210,110,46,'#ffe0ea',LN,13)
def spidey(c,x,y,s,t,p):
    """small, round and very polite"""
    c.save(); c.translate(x,y+4*math.sin(t*3)*p.get('bob',1)); c.scale(s,s); w=p.get('walk',0)
    for sx in (-1,1):
        for q in range(4):
            if p.get('hold') and sx==p.get('hs',-1) and q==0: continue
            a=(-.75+q*.42); k=math.sin(t*22+q*1.6+(sx>0)*3)*9*w; kx,ky=sx*(74+16*q%40),-58+q*26; fx,fy=sx*(104+10*math.cos(a)*3-abs(1.5-q)*6),62+k-(q==0)*6; S(c,quad((sx*40,-6+q*8),(kx+sx*18,ky-22),(fx,fy)),13); 
    b=skia.Rect.MakeXYWH(-62,-60,124,116)
    for q in range(26): a=q/26*2*math.pi; S(c,skia.Path().moveTo(54*math.cos(a),-2+50*math.sin(a)).lineTo(72*math.cos(a+.12),-2+68*math.sin(a+.12)),7)
    c.drawOval(b,skia.Paint(Shader=rad((-16,-24),86,['#a47be8','#6a3fb8','#43247f']),AntiAlias=True)); z=skia.Path(); z.addOval(b); S(c,z,9)
    bl=KT.blinkn(t,3)
    for ex,ey,r in ((-22,-14,25),(24,-14,25),(-46,-34,10),(46,-34,10)):
        c.drawCircle(ex,ey,r+4,pt(LN)); c.save(); c.clipRect(skia.Rect.MakeXYWH(ex-30,ey-r*bl,60,2*r*bl+.1)); c.drawCircle(ex,ey,r,pt('#ffffff')); c.restore(); r>12 and bl>.4 and (c.drawCircle(ex+p.get('px',0)*9,ey+p.get('py',0)*9,12,pt(LN)),c.drawCircle(ex+p.get('px',0)*9-4,ey+p.get('py',0)*9-5,4.5,pt('#ffffff')))
    e=KT.env_(t,'spidey'); 
    if e>.07: c.drawOval(skia.Rect.MakeXYWH(-15,16,30,10+24*e),pt('#3a0f20')); c.drawOval(skia.Rect.MakeXYWH(-15,16,30,10+24*e),pt(LN,1,Style=skia.Paint.kStroke_Style,StrokeWidth=5))
    else: S(c,quad((-16,20),(0,32),(16,20)),7)
    [ (F(c,hexs_([(sx*10-5,24),(sx*10+5,24),(sx*10,37)]),'#ffffff')) for sx in (-1,1)]
    for sx in (-1,1): z=hexs_([(0,48),(sx*32,34),(sx*32,64)]); F(c,z,'#ff5d73'); S(c,z,7)
    c.drawCircle(0,49,8,pt('#ffc21f')); c.drawCircle(0,49,8,pt(LN,1,Style=skia.Paint.kStroke_Style,StrokeWidth=5)); c.restore()
def slipper(c,x,y,rot,s=1): c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); z=cub([(-90,20),(-100,-10),(-60,-20),(0,-14),(50,-20),(96,-24),(100,14),(96,26),(-80,30),(-90,20)],True); F(c,z,'#ffd3b0'); S(c,z,12); z=cub([(-6,-14),(0,-62),(60,-64),(92,-30),(100,-10),(100,10),(92,16),(30,18),(-6,10),(-6,-14)],True); F(c,z,'#4f8fe0'); S(c,z,12); c.drawCircle(46,-28,10,pt('#ffffff')); c.restore()
def door3(c,t,o,light=.0,shake=0):
    """bathroom door; o: how far it is open"""
    x0,y0,w,h=DX-150,DG-DHH,300,DHH; rr(c,x0-26,y0-26,w+52,h+26,8,'#ffffff',LN,13); c.save(); c.clipRect(skia.Rect.MakeXYWH(x0,y0,w,h)); c.drawRect(skia.Rect.MakeXYWH(x0,y0,w,h),pt('#dff6ff'))
    for i in range(6):
        for j in range(11): rr(c,x0+i*54-10,y0+j*54,48,48,5,'#bfe9ff' if (i+j)%2 else '#f4fcff')
    rr(c,x0+150,y0+380,220,240,40,'#ffffff',LN,11); return x0,y0,w,h
def doorleaf(c,x0,y0,w,h,o,sh=0):
    c.restore(); ww=w*(1-.84*o); c.save(); c.translate(sh,0); rr(c,x0+w-ww if False else x0,y0,ww,h,6,'#ff8f5a',LN,13)
    if o<.7: [rr(c,x0+ww*.13,y0+40+q*250,ww*.74,220,10,'#ffa878',LN,9) for q in (0,1)]; c.drawCircle(x0+ww*.86,y0+300,17,pt(LN)); c.drawCircle(x0+ww*.86,y0+300,10,pt('#ffe14a')); text(c,'WC',x0+ww*.5,y0+130,58*(1-o),'#ffffff',LN,13)
    c.restore()
def open_(t): return key(t,[(0,.0),(2.95,0),(3.25,1),(4.05,1),(4.22,0),(7.02,0),(7.55,1),(8.5,1),(8.75,0),(11.62,0),(11.8,1),(14.7,1),(14.85,0),(40,0)])
def fight(t): return 1 if 4.45<t<6.35 else 0
def ML(t):
    p=act(t,[(0,dict(eye=.55,px=.7)),(1.3,dict(brow=6)),(o_(3.6),dict(px=.2,py=-.5,eye=.5,hr=-6,brow=14)),(o_(4.2),dict(hr=6,px=-.2)),(o_(4.7),dict(eye=.4,px=.75,py=0,brow=-2,brow_a=16,hr=0)),(o_(6.05),dict(px=-.05,hr=-7,eye=.42)),(o_(6.75),dict(mouth='smirk',px=.7,hr=3)),(4.1,dict(mouth='flat'))],dict(MB,sc=.80,armR=(730,850),bendR=1,handR=lambda c:slipper(c,30,-46,-64,.8),over=1,armL=(400,1000)))
    x=key(t,[(0,-60,lin_),(1.15,700,lin_),(2.85,700),(3.75,1180,lin_),(9,1180)]); y=key(t,[(0,1760),(2.85,1760),(3.75,1500),(9,1500)]); p.update(x=x,y=y); mv=t<1.15 or 2.85<t<3.75; p['walk']=11 if mv else 0; p['smirk']=1 if p['mouth']=='smirk' else 0; p['sc']=lerp(.80,.70,seg(t,2.85,3.75)); return p
def scar(c,t):       # what is left of him
    for (x,y,r) in ((410,420,18),(700,640,-20),(430,650,8)): c.save(); c.translate(x,y); c.rotate(r); c.drawRoundRect(skia.Rect.MakeXYWH(-46,-18,92,36),14,14,pt(LN)); c.drawRoundRect(skia.Rect.MakeXYWH(-39,-11,78,22),9,9,pt('#ffc9a0')); [c.drawCircle(q,0,3.5,pt('#c98a5a')) for q in (-8,0,8)]; c.restore()
    for q in range(3): S(c,quad((560+q*22,220),(546+q*22,260),(566+q*22,300)),7,'#d22b3f')
    c.save(); c.translate(720,330); [S(c,quad((0,0),(40*math.cos(a),40*math.sin(a)),(78*math.cos(a+.25),78*math.sin(a+.25))),4,'#ffffff') for a in np.linspace(0,6.28,8)[:-1]]; [S(c,quad(*[(r*math.cos(a),r*math.sin(a)) for a in np.linspace(q,q+.9,3)]),3.5,'#ffffff') for r in (26,48,70) for q in np.linspace(0,6.28,8)[:-1]]; c.restore()
def MO(t):
    p=act(t,[(7.0,dict(eye=1,px=0,brow=52,mouth='flat',hair=1)),(8.05,dict(px=-.05,sad=1,eye=.9)),(9.85,dict(px=-.7,mouth='worry',brow=30,brow_a=-10,eye=.8)),(10.9,dict(px=-.2,brow=44,brow_a=0,eye=.95)),(11.95,dict(px=-.1,py=0,eye=1,brow=54,hr=-6)),(12.35,dict(px=-.65,hr=4)),(13.6,dict(px=-.6,eye=.8,brow=24,mouth='flat')),(14.9,dict(eye=.55,px=-.5,brow=6)),(15.55,dict(px=0.0,eye=.36,brow=-4,brow_a=18))],dict(MB,sc=.80,over_=scar,over=1,armL=(396,1000),armR=(640,1000),bendR=1,cold=0,hx=0))
    k=ez(seg(t,7.35,7.85)); p.update(x=lerp(1190,960,k),y=lerp(1490,1760,k),sc=lerp(.68,.80,k),flip=True,walk=9 if 7.35<t<7.85 else 0); 
    if t<9: p['hx']=p['hx']+5*math.sin(t*75)
    return p
def note(c,s,big=False):
    c.save(); c.rotate(-6); c.scale(s,s); rr(c,-70,-150,150,170,6,'#fffaf0',LN,10); text(c,'WE KEEP',5,-112,27,'#6a3fb8',tf=HAND_); text(c,'BATHROOM',5,-82,27,'#6a3fb8',tf=HAND_); text(c,'YOU KEEP',5,-44,27,'#1d1a26',tf=HAND_); text(c,'KITCHEN',5,-14,27,'#1d1a26',tf=HAND_); c.restore()
def LI(t):
    p=act(t,[(0,dict(eye=1,px=.75,py=.35,brow=52,mouth='open',armL=(330,640),armR=(700,650),handL='open',handR='open',hr=-6)),(.12,dict(sq=1.06)),(.9,dict(px=.3,armL=(420,900),armR=(560,880),sq=1)),(1.3,dict(px=.6,eye=.9,brow=40)),(3.3,dict(px=.9,py=0)),(4.3,dict(brow=26,mouth='lips',eye=.8)),(4.50,dict(eye=1,brow=54,mouth='open',hr=6,sq=.96)),(5.05,dict(armL=(470,700),armR=(560,690),sq=1.03)),(5.6,dict(hr=-6)),(6.5,dict(mouth='lips',brow=30,hr=0)),(7.6,dict(eye=1,brow=40,armL=(420,900),armR=(580,900))),(8.6,dict(brow=20,eye=.8,mouth='lips',px=.8)),(9.75,dict(eye=.55,brow=6,hr=-4,py=.3)),(11.1,dict(px=.85,brow=44,eye=1,py=0,hr=0)),(12.9,dict(eye=.45,brow=0,brow_a=14)),(13.7,dict(eye=.65,brow=8)),(15.0,dict(eye=.5,brow_a=22)),(15.6,dict(px=0,eye=.32,brow=-4))],dict(LB,sc=.70,x=330,y=1400,th='green',over=1,noblink=0)); 
    if t<.9: p['hx']=p['hx']+5*math.sin(t*80); p['y']-=26*abs(math.sin(t*9))
    if fight(t): p['y']-=14*abs(math.sin(t*14))
    return p
def tag3(c,T,t0,t1,big_,small,cc='#ffc21f',yy=0):
    """the programme's caption: who we are looking at"""
    if KT.CLEAN: return
    k=ez(seg(T,t0,t0+.28))*(1-ez(seg(T,t1-.2,t1)))
    if k<=0: return
    c.save(); c.resetMatrix(); c.translate(-900*(1-k),yy); f_=skia.Font(TF,74); w=max(f_.measureText(big_)+90,skia.Font(HAND_,66).measureText(small)+90,470); c.drawRect(skia.Rect.MakeXYWH(56,1090,w,190),pt('#10261a',.82)); c.drawRect(skia.Rect.MakeXYWH(56,1090,16,190),pt(cc)); c.drawString(big_,96,1176,f_,pt('#ffffff')); f2=skia.Font(HAND_,66); c.drawString(small,96,1250,f2,pt(cc)); c.restore()
def bug(c):
    if KT.CLEAN or (KT.TAU[0] or 9)<1.6: return
    c.save(); c.resetMatrix(); c.translate(880,150); [c.drawCircle(x,y,q,pt('#ffffff',.85)) for x,y,q in ((0,10,20),(-24,-14,9),(-8,-26,10),(10,-26,10),(26,-13,9))]; text(c,'WILD HUSBANDS',0,66,30,'#ffffff','#10261a',7); c.restore()
def leaves(c,T,k=1):
    c.save(); c.resetMatrix(); c.saveLayer(None,skia.Paint(ImageFilter=skia.ImageFilters.Blur(13,13)))
    for x,y,s_,q in ((-40,1960,1.0,-24),(90,2010,.8,8),(1120,1960,1.1,26),(980,2030,.8,-6),(1130,60,.9,150),(-30,40,.8,210)):
        c.save(); c.translate(x,y); c.rotate(q+3*math.sin(T*1.1+x)); c.scale(s_,s_); z=cub([(0,0),(-150,-200),(-120,-520),(0,-760),(120,-520),(150,-200),(0,0)],True); F(c,z,'#1d6b45'); S(c,quad((0,0),(10,-380),(0,-740)),14,'#2f9e57'); c.restore()
    c.restore(); c.restore()
def dangle(c,T):
    y=lerp(765,980,ez(seg(T,-.2,2.2)))+12*math.sin(T*5); x=1035+16*math.sin(T*2.2); L(c,x,-400,x,y-90,7,'#ffffff'); spidey(c,x,y,.92,T,dict(px=-.7,bob=.5))
def intro(c,t,a,d):
    intro_(c,t,a,d); (KT.TAU[0] or 0)<1.55 and title(c,a+.3,'SHHH...',"DON'T TELL HIM",270,110,140)
def intro_(c,t,a,d):
    T=KT.TAU[0]; c.save(); cam(c,*KT.OV[0]); im,b,r=Lo.st('room3_'); c.drawImageRect(b,r,LQ); p=act(T,[(0,dict(eye=.35,px=-.3,py=.3,brow=0,mouth='flat')),(.75,dict(hr=6,mouth='open')),(1.25,dict(mouth='flat',hr=0,eye=.30)),(1.65,dict(px=.5,eye=.4)),(2.35,dict(eye=.9,px=.8,brow=30,hr=4))],dict(MB,x=700,y=1800,sc=.92,gest=0)); s_=math.sin(T*17); p.update(over=1,armL=(520+16*s_,1010+8*s_),bendL=1,armR=(650,1010)); p['hy']+=2*s_; c.restore(); c.save(); cam(c,*KT.OV[0]); chr_(c,'mike',t,p); c.restore(); leaves(c,T); tag3(c,T,.35,2.45,'THE HUSBAND','lives on the couch'); bug(c)
    c.save(); cam(c,*KT.OV[0]); dangle(c,T); c.restore()
    if T<1.0:      # through the binoculars
        q=skia.Path(); q.addRect(skia.Rect.MakeWH(W,H)); k=2.0+2.4*ez(seg(T,.30,.70)); [q.addCircle(540+x*k,900,330*k) for x in (-190,190)]; q.setFillType(skia.PathFillType.kEvenOdd); c.save(); o=skia.Path(); o.addCircle(540-190*k,900,330*k); o2=skia.Path(); o2.addCircle(540+190*k,900,330*k); u=skia.Op(o,o2,skia.PathOp.kUnion_PathOp); c.clipPath(u,skia.ClipOp.kDifference,True); c.drawPaint(pt('#0f3a28')); c.restore()
def bedroom_(c,t,a,d,dof=False):
    c.save(); q=KT.OV[0]; cam(c,*q); im,b,r=Lo.st('room3_'); c.drawImageRect(b if dof else im,r,LQ); o=open_(t); B=door3(c,t,o)
    if o>.03:
        x0,y0,w,h=B
        if t<4.3:      # a shadow much bigger than the animal
            k=ez(seg(t,3.35,3.95)); c.save(); c.saveLayer(None,skia.Paint(Alphaf=.55*k,ColorFilter=skia.ColorFilters.Blend(col('#2a1a50'),skia.BlendMode.kSrcIn),ImageFilter=skia.ImageFilters.Blur(5,5))); spidey(c,x0+150,y0+lerp(420,250,k),1.75,t,dict(bob=2)); c.restore(); c.restore()
        if 3.3<t<4.3: chr_(c,'mike',t,ML(t))
    sh=9*math.sin(t*90)*fight(t); doorleaf(c,*B,o,sh)
    if fight(t) or 6.35<t<7: c.drawRect(skia.Rect.MakeXYWH(DX-150,DG-10,300,14),pt('#fff6a0' if int(t*14)%2 else '#ff9d2e',1 if fight(t) else 0))
    if .0<t<1.2 or 1.2<=t<3: spidey(c,1060-60*ez(seg(t,2.0,2.9))+60,1700-250*ez(seg(t,2.0,2.9)),.30,t,dict(px=-.6,walk=1 if 2<t<2.9 else 0)) if t<2.95 else None
    bed3(c); chr_(c,'linda',t,LI(t),feet=False)
    if t<3.3 and (KT.TAU[0] or 9)>3.48: chr_(c,'mike',t,ML(t))
    if t>11.75 and t<16.6:        # he comes to the door himself, in the slipper
        k=bk(seg(t,11.80,12.02),1.4)*(1-seg(t,14.6,14.8)); y0=DG-6; c.save(); c.clipRect(skia.Rect.MakeXYWH(DX-260,DG-400,420,470)); X=DX-20-70*k; c.save(); c.translate(X,y0-40); spidey(c,0,0,.62,t,dict(px=-.7,py=-.2,bob=.6,walk=.6*(k<1))); c.restore(); slipper(c,X-42,y0+16,-3+3*math.sin(t*4),.42); [c.drawLine(X+q,y0-4,X+q,y0+22,pt(LN,1,StrokeWidth=7)) for q in (26,44)]; c.restore()
    if t>7.30: p=MO(t); t_=KT.TAU[0] or t; p['x']-=230*(13.34<t_<16.1); chr_(c,'mike',t,p)
    if 7.02<t<8.2: puff(c,t,7.05,DX,DG-40,1.6,'#ffffff',12,1.0)
    c.restore()
    T=KT.TAU[0] or t; bug(c); tag3(c,T,13.65,16.0,'THE SPIDER','new man of the house','#b58cff',110); leaves(c,T) if 13.4<T<16.1 or 3.5<T<6.1 else None
    big(c,t,4.50,'SLAP!',700,520,210,.5,-8); big(c,t,4.98,'SLAP!',700,1290,230,.45,-6); big(c,t,5.40,'CRASH!',560,1290,220,.5,-5,'#ff7f90'); big(c,t,5.88,'AAAH!',520,820,260,.6,7,'#ffffff','#7fe0ff')
# ------------------------------------------------ the street, later
def street3(c,r):
    c.drawRect(skia.Rect.MakeLTRB(-500,-300,1700,1400),skia.Paint(Shader=lin((0,-300),(0,1400),['#2b2a86','#5a3fae','#c25fa0','#ff9d6a']))); [c.drawCircle((q*197)%2200-500,(q*83)%700-280,2+q%3*1.5,pt('#ffffff',.8)) for q in range(60)]
    for x,h_,w_,cc in ((-460,420,360,'#5a47a8'),(-60,330,240,'#6a55b8'),(960,360,300,'#6a55b8'),(1270,450,380,'#5a47a8')): c.drawRect(skia.Rect.MakeXYWH(x,1400-h_,w_,h_),pt(cc)); F(c,hexs_([(x-30,1400-h_),(x+w_+30,1400-h_),(x+w_*.5,1400-h_-150)]),'#43338a'); [c.drawRect(skia.Rect.MakeXYWH(x+50+i*w_*.4,1400-h_+80,56,80),pt('#ffd98a',.85)) for i in (0,1)]
    c.drawRect(skia.Rect.MakeLTRB(-500,1392,1700,1500),pt('#3f9a6a')); c.drawLine(-500,1392,1700,1392,pt(LN,1,StrokeWidth=9)); c.drawRect(skia.Rect.MakeLTRB(-500,1500,1700,1690),pt('#b9a9d8')); [c.drawLine(x,1500,x-50,1690,pt('#8d7bb8',1,StrokeWidth=6)) for x in range(-460,1750,230)]; rr(c,-600,1680,2400,56,8,'#e0d6f0',LN,11); c.drawRect(skia.Rect.MakeLTRB(-500,1736,1700,2400),skia.Paint(Shader=lin((0,1736),(0,2200),['#5b5290','#3f3870']))); [rr(c,x,1960,190,26,8,'#ffe9a8') for x in range(-460,1700,380)]
def house(c,t):
    fl=.85+.15*math.sin(t*23)*math.sin(t*13); c.drawRect(skia.Rect.MakeLTRB(240,960,840,1420),pt('#b0524a')); [c.drawLine(240,y,840,y,pt('#8a3a3a',1,StrokeWidth=5)) for y in range(990,1420,46)]; S(c,skia.Path().addRect(skia.Rect.MakeLTRB(240,960,840,1420)),15)
    z=hexs_([(180,972),(540,740),(900,972)]); F(c,z,'#5a2a4a'); S(c,z,17); rr(c,690,700,80,160,6,'#8a3a3a',LN,13)
    for x,y,w,h in ((290,1030,130,150),(660,1030,130,150),(290,1240,130,130),(660,1240,130,130)): rr(c,x,y,w,h,6,mixc('#ff7a1a','#ffe14a',fl),LN,13); glow(c,x+w/2,y+h/2,220,'#ffb45c',.7*fl); L(c,x+w/2,y,x+w/2,y+h,9,LN); L(c,x,y+h/2,x+w,y+h/2,9,LN)
    rr(c,470,1200,140,220,8,mixc('#ff9d2e','#fff0a0',fl),LN,14); c.save(); c.translate(610,1420); c.skew(0,-.16); rr(c,0,-220,110,220,6,'#7a2f3a',LN,12); c.restore()
_yx=np.mgrid[0:FS.CH*4,0:FS.CW*4]
def fire_(c,t):
    f=min(max(0,(t-T1)*30),len(FT)-2); i=int(f); u=f-i; T=cv2.addWeighted(FT[i],1-u,FT[i+1],u,0); Sm=cv2.addWeighted(FSm[i],1-u,FSm[i+1],u,0); hh,ww=FS.CH*3,FS.CW*3; T=cv2.GaussianBlur(cv2.resize(T,(ww,hh),interpolation=cv2.INTER_CUBIC),(0,0),1.6).astype(np.float32); Sm=cv2.GaussianBlur(cv2.resize(Sm,(ww,hh),interpolation=cv2.INTER_CUBIC),(0,0),2.4).astype(np.float32)
    ss=lambda a,b,x:(lambda q:q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1)); out=np.zeros((hh,ww,4),np.float32)
    sa=.80*ss(16,40,Sm)+.12*ss(50,80,Sm); sc=np.float32([70,50,110])*(1-ss(50,95,Sm)[...,None])+np.float32([150,120,190])*ss(50,95,Sm)[...,None]; ink=ss(13,19,Sm)*(1-ss(19,27,Sm))*.35; al=np.clip(sa+ink,0,1)[...,None]; rgb=sc
    for th,cc in ((22,(196,30,40)),(34,(255,98,24)),(54,(255,176,30)),(84,(255,236,110)),(122,(255,252,226))): k=ss(th-3,th+3,T)[...,None]; rgb=rgb*(1-k)+np.float32(cc)*k; al=al+(1-al)*k
    e=ss(17,20,T)*(1-ss(20,24,T)); rgb=rgb*(1-e[...,None]*.85)+np.float32([60,6,30])*e[...,None]*.85; al=np.maximum(al,e[...,None]*.9)
    out[...,:3]=rgb*al; out[...,3]=al[...,0]*255; im=skia.Image.fromarray(np.ascontiguousarray(out.clip(0,255).astype(np.uint8)),colorType=skia.kRGBA_8888_ColorType,copy=True); r=skia.Rect.MakeXYWH(FS.X0,FS.Y0,FS.CW*4,FS.CH*4)
    c.drawImageRect(im,r,LQ); c.drawImageRect(im,r,LQ,skia.Paint(BlendMode=skia.BlendMode.kScreen,ImageFilter=skia.ImageFilters.Blur(26,26),Alphaf=.55)); fl=.8+.2*math.sin(t*21)*math.sin(t*9); glow(c,540,900,1250,'#ff8a2a',.55*fl)
    for q in range(34): u=(t*(.30+.12*(q%4))+q*.137)%1; x=540+(q*131%700-350)*(1-.2*u)+60*math.sin(t*2+q); y=1000-1150*u; c.drawCircle(x,y,(5+q%3*2)*(1-u*.6),pt('#ffd24a',1-u))
def blanketc(c,p,cc,cd):
    x,y,s=p['x'],p['y'],p['sc']; q=lambda a,b:(x+(a-500)*s*(-1 if p['flip'] else 1),y+(b-1365)*s)
    for sx in (0,1):
        if sx==0: z=cub([q(470,770),q(400,800),q(330,900),q(300,1040),q(280,1130),q(280,1190),q(300,1210),q(380,1220),q(440,1200),q(470,1160),q(500,1040),q(480,900),q(470,770)],True)
        else: z=cub([q(540,770),q(620,800),q(690,900),q(716,1040),q(730,1130),q(730,1190),q(710,1210),q(630,1220),q(570,1200),q(530,1160),q(500,1040),q(530,900),q(540,770)],True)
        F(c,z,cc); S(c,z,13); S(c,quad(q(420 if sx==0 else 610,880),q(380 if sx==0 else 650,1000),q(370 if sx==0 else 660,1160)),6,cd)
def smud(c,t): [c.drawOval(skia.Rect.MakeXYWH(x,y,w,h),blur(pt('#2a2030',.65),9)) for x,y,w,h in ((330,540,110,70),(690,560,90,60),(520,190,130,60),(560,730,120,40))]
def seat(who,t):
    if who=='mike': return act(t,[(16.5,dict(eye=.55,px=.0,brow=0)),(18.6,dict(px=.0)),(20.0,dict(px=-.55,hr=-5,eye=.55)),(20.8,dict(mouth='smirk',px=.1,hr=0,brow=10)),(24.55,dict(mouth='flat',brow=16)),(24.95,dict(px=.85,eye=1,brow=52,hr=9)),(26.0,dict(px=.8,eye=.7,brow=26)),(26.35,dict(armR=(800,870),handR=lambda c:mallow(c),mouth='smirk'))],dict(MB,x=575,y=1700+237*.70-10,sc=.70,over_=smud,footL=(400,1300),footR=(610,1300),armL=(430,985),armR=(560,985),hair=.5,noblink=0))
    return act(t,[(16.5,dict(eye=.5,px=.0,mouth='lips')),(19.0,dict(px=.7,hr=5,eye=.6)),(20.4,dict(px=.4,hr=0)),(21.7,dict(px=0,mouth='smile',eye=.45)),(24.55,dict(mouth='lips')),(25.15,dict(px=.9,eye=1,brow=50,hr=6)),(26.1,dict(eye=.6,brow=20)),(26.5,dict(mouth='smile'))],dict(LB,x=265,y=1700+237*.70-10,sc=.70,th='green',over_=smud,footL=(410,1300),footR=(590,1300),armL=(440,985),armR=(560,985),bendR=1))
def mallow(c): L(c,0,0,0,-150,9,'#8a5a34',7); rr(c,-30,-196,60,56,16,'#ffffff',LN,10); rr(c,-30,-196,60,18,8,'#e8b070')
def kerb(c,t,a,d):
    c.save(); q=KT.OV[0]; cam(c,*q); im,b,r=Lo.st('street3_'); c.drawImageRect(im,r,LQ); house(c,t); fire_(c,t); fl=.8+.2*math.sin(t*21)*math.sin(t*9); c.drawRect(skia.Rect.MakeLTRB(-500,1392,1700,2100),skia.Paint(Shader=rad((540,1400),900,[('#ff9d4a',.55*fl),('#ff9d4a',0)]),BlendMode=skia.BlendMode.kScreen)); L_=dict(side=1,warm_='#ffb45c',dark='#1a1050',a=.44)
    for w_,cc,cd in (('linda','#ff7fae','#c94f80'),('mike','#5aa0e0','#3a6fae')):
        p=seat(w_,t); c.drawOval(skia.Rect.MakeXYWH(p['x']-170,1720,350,56),blur(pt('#140a30',.7),14)); p=dict(p); n=chr_(c,w_,t,p,feet=False,lt=L_); blanketc(c,p,cc,cd)
        if w_=='mike' and t>26.35: h=wpt(p,p['armR']); c.save(); c.translate(*h); c.scale(.8,.8); mallow(c); c.restore(); S(c,quad(wpt(p,(640,900)),((h[0]+wpt(p,(640,900))[0])/2,h[1]+30),h),9); c.drawCircle(*h,12,pt(LN))
    slipper(c,868,1668,4,.92); sp=act(t,[(16,dict(px=0,py=-.4)),(23.2,dict(px=-.75,py=-.1)),(24.7,dict(px=-.8)),(27.2,dict(px=0,py=0))],dict(px=0,py=-.4,hold=1,hs=-1)); spidey(c,866,1604,.72,t,sp)
    k=ez(seg(t,23.0,23.4)); ax,ay=lerp(800,770,k),lerp(1560,1500,k); S(c,quad((838,1590),(800,1604),(ax,ay+10)),9); c.save(); c.translate(ax,ay+14); c.rotate(lerp(20,-14,k)); c.scale(.72,.72); mallow(c); c.restore(); c.save(); c.translate(985,1688); rr(c,-40,-62,84,62,10,'#e8622a',LN,9); rr(c,-14,-80,30,20,8,None) if False else S(c,quad((-14,-62),(2,-86),(18,-62)),8); [L(c,x,-60,x,-2,7,'#8a3a1a') for x in (-22,26)]; c.restore()
    c.restore(); T=KT.TAU[0] or t; T<28.5 and bug(c); tag3(c,T,20.95,22.5,'NATURAL HABITAT','on fire','#ff9d2e',-840); c.drawPaint(skia.Paint(Color=col('#ff8a2a',.05+.05*fl),BlendMode=skia.BlendMode.kScreen))
def fin(c,t,a,d): kerb(c,t,a,d); title(c,a-.0,'WOULD YOU','BURN IT DOWN?',330,150,150)
def R(x,y,z,r=0,sy=900): return (x,y+(960-sy)/z,z,r)
EDL_=[
(0,'in',R(700,1190,1.05,0,900),R(700,1170,1.18,0,900),'s','',1560),
(1.30,'in',R(780,1000,2.15,-5,900),R(785,995,2.3,-4,900),'s','zoom',1560),
(1.95,'in',R(760,1150,1.55,4,900),R(760,1140,1.65,3,900),'s','cut',1560),
(2.6,'b',R(400,1030,1.30,-3,860),R(420,1040,1.42,-1,860),'s','whipl',1500),
(3.5,'b',R(700,1130,1.25,0,850),R(705,1125,1.34,0,850),'s','whipr',1540),
(4.35,'b',R(760,1040,2.05,-5,850),R(765,1035,2.18,-4,850),'s','zoom',1500),
(5.15,'b',R(450,720,1.95,4,800),R(450,715,2.08,3,800),'s','cut',1500),
(5.75,'b',R(800,1120,2.2,-7,840),R(805,1115,2.4,-5,840),'s','zoom',1500),
(6.35,'b',R(705,1080,1.75,2,830),R(705,1080,1.9,0,830),'s','',1480),
(7.34,'b',R(960,1140,1.15,0,900),R(1130,1120,1.42,0,900),'s','cut',1560),
(8.72,'b',R(1190,1130,1.45,1,900),R(1180,1130,1.55,-1,900),'s','cut',1560),
(9.35,'b',R(330,860,1.65,-3,820),R(330,860,1.78,3,820),'s','whipl',1540),
(9.95,'b',R(720,1120,1.02,0,900),R(740,1120,1.08,0,900),'s','cut',1560),
(10.95,'b',R(1130,1120,1.35,0,900),R(1060,1130,1.5,0,900),'s','cut',1560),
(11.98,'b',R(950,1130,1.72,0,800),R(945,1130,1.92,0,800),'s','cut',1480),
(13.35,'b',R(1160,1380,2.7,0,880),R(1155,1390,3.7,0,880),'s','cut',1560),
(16.1,'b',R(330,870,1.75,0,820),R(330,870,1.9,0,820),'s','cut',1480),
(17.5,'b',R(640,1080,1.08,0,900),R(640,1050,1.36,0,900),'s','cut',1580),
(20.58,'k',(540,1010,.93,0),(540,1030,.98,0),'s','flash',1660),
(22.5,'k',R(420,1310,1.62,0,860),R(425,1310,1.75,0,860),'s','cut',1500),
(25.05,'k',R(430,1310,1.75,0,860),R(870,1420,2.05,0,860),'s','',1500),
(26.75,'k',R(850,1500,2.6,0,860),R(840,1505,2.85,0,860),'s','',1480),
(28.3,'k',R(540,1360,1.55,0,880),R(550,1360,1.65,0,880),'s','cut',1500),
(29.55,'fin',R(560,1200,1.02,0,1000),R(560,1190,1.08,0,1000),'s','cut',1500)]
film('spider',EDL_,{'in':intro,'b':bedroom_,'k':kerb,'fin':fin},{'husband.','Spider!','slipper.','got','this.','not','man','house.','do?','calm,','sensible','it.','Marshmallow?'},shk=dict(b=lambda t,a:(8 if fight(t) else 0)+imp(t,4.22,16)+imp(t,4.5,16,8)+imp(t,4.98,18,8)+imp(t,5.4,26,7),k=lambda t,a:imp(t,16.52,30,4)),fast=[(8.45,8.75,3)],wp=o_)
Lo.SETS['room3_']=surf(room3,2500,2700,1.25,500,300); Lo.SETS['street3_']=surf(street3,2200,2700,1.25,500,300)
if __name__=='__main__': KT.main()
