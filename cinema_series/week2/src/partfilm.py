"""THE BIG WARDROBE: a television offer you cannot refuse"""
from act import *
from norafilm import LAW,_slick
LT.update(side=-1,warm_='#fff0c0',dark='#3a1a6a',a=.24)
def _pomp(c,t):
    z=cub([(300,440),(270,300),(300,150),(420,60),(560,-20),(800,0),(840,130),(850,200),(810,250),(770,260),(790,300),(780,380),(774,420),(750,300),(700,270),(560,280),(440,290),(370,330),(350,430),(336,470),(306,470),(300,440)],True); F(c,z,'#ffd23f'); S(c,z,14); [S(c,cub([(360+q*60,230-q*14),(430+q*60,110-q*20),(560+q*40,70),(700+q*30,110)]),8,'#d99a1a') for q in range(3)]
def _hostf(c,t,p): S(c,quad((520,662),(560,640),(606,656)),13); S(c,quad((606,656),(650,640),(700,658)),13)
def _fire(c,t): z=cub([(250,330),(330,60),(560,20),(780,60),(860,330),(760,300),(560,290),(360,300),(250,330)],True); F(c,z,'#e3263e'); S(c,z,14); z=cub([(200,340),(330,280),(780,280),(910,340),(860,380),(260,380),(200,340)],True); F(c,z,'#c41f35'); S(c,z,13); rr(c,500,110,120,120,14,'#ffd23f',LN,11)
def _cook(c,t): [ (c.drawCircle(x,y,q+9,pt(LN))) for x,y,q in ((400,90,100),(560,40,120),(720,90,100))]; [c.drawCircle(x,y,q,pt('#ffffff')) for x,y,q in ((400,90,100),(560,40,120),(720,90,100))]; rr(c,350,130,430,150,14,'#ffffff',LN,13); c.drawRect(skia.Rect.MakeXYWH(360,110,410,60),pt('#ffffff'))
HOST=dict(skin='#ffc99a',suit='#ff6a3d',suitD='#c94420',shirt='#ffffff',tie='#7a4fd0',hairs=_pomp,face=_hostf); FIREMAN=dict(skin='#e8b48a',hairs=_fire); COOK=dict(skin='#ffdcc0',hairs=_cook); ST=dict(RG.STEVE); ST={k:v for k,v in ST.items() if k not in('suit','suitD','tie','shirt')}
def studio7(c,r):
    c.drawRect(skia.Rect.MakeLTRB(-600,-300,1700,2400),pt('#ff5d9e')); q0=(540,760)
    for q in range(24): a=q/24*2*math.pi; z=skia.Path(); z.moveTo(*q0); z.lineTo(q0[0]+3000*math.cos(a),q0[1]+3000*math.sin(a)); z.lineTo(q0[0]+3000*math.cos(a+math.pi/24),q0[1]+3000*math.sin(a+math.pi/24)); z.close(); F(c,z,'#ff86b8')
    glow(c,540,760,900,'#fff0b0',.6); c.drawRect(skia.Rect.MakeLTRB(-600,1500,1700,2400),skia.Paint(Shader=lin((0,1500),(0,2200),['#7a4fd0','#4f2fa0']))); c.drawLine(-600,1500,1700,1500,pt(LN,1,StrokeWidth=12)); c.drawOval(skia.Rect.MakeXYWH(40,1560,1000,230),pt(LN)); c.drawOval(skia.Rect.MakeXYWH(54,1570,972,206),pt('#ffd23f')); c.drawOval(skia.Rect.MakeXYWH(90,1584,900,176),pt('#ffe88a'))
    for x in range(-560,1700,130): c.drawCircle(x,1530,19,pt(LN)); c.drawCircle(x,1530,12,pt('#fff6c0'))
def home7(c,r):
    c.drawRect(skia.Rect.MakeLTRB(-600,-300,1900,1500),skia.Paint(Shader=lin((0,-300),(0,1500),['#33b5c9','#6fd3d6','#b5ecdf'])))
    for x in range(-600,1900,170):
        for y in range(-260,1400,190): c.save(); c.translate(x+(y//190%2)*85,y); [c.drawOval(skia.Rect.MakeXYWH(-9,-34,18,30),pt('#ffffff',.22)) if False else None]; c.rotate(0); [ (c.save(),c.rotate(q*72),c.drawOval(skia.Rect.MakeXYWH(-9,-34,18,28),pt('#ffffff',.22)),c.restore()) for q in range(5)]; c.restore()
    c.drawRect(skia.Rect.MakeLTRB(-600,1430,1900,1500),pt('#ffffff')); c.drawLine(-600,1430,1900,1430,pt(LN,1,StrokeWidth=9)); c.drawRect(skia.Rect.MakeLTRB(-600,1500,1900,2500),skia.Paint(Shader=lin((0,1500),(0,2300),['#ffb870','#e88a44']))); c.drawLine(-600,1500,1900,1500,pt(LN,1,StrokeWidth=11)); [c.drawLine(-600,y,1900,y,pt('#c46a2a',.7,StrokeWidth=6)) for y in range(1500,2500,100)]
    from props2 import door_,frame_,plant; door_(c,1480,1500,'#e3263e','',300,640); frame_(c,-330,560,260,200,'#ffe0ea','#7a4fd0'); plant(c,-240,1500,1.6); rr(c,1130,640,170,210,10,'#fff6e4',LN,12); heart(c,1215,752,1.5); glow(c,540,700,1000,'#fff6d0',.35)
WX,WY,WWW,WH_=540,1600,800,1240
def wardrobe(c,T,ol,or_,inside,jig=0,dr=0,lid=0,drw=None):
    """ol/or_: how far each door is open; inside draws what is in there"""
    c.save(); c.translate(WX+jig,WY); x0,y0=-WWW/2,-WH_; c.drawOval(skia.Rect.MakeXYWH(x0-40,-30,WWW+80,80),blur(pt('#2a0a3a',.55),16)); rr(c,x0-20,y0,WWW+40,WH_,18,'#b8653a',LN,18); rr(c,x0+16,y0+90,WWW-32,WH_-330,6,'#5a2a4a',LN,12); c.save(); c.clipRect(skia.Rect.MakeXYWH(x0+22,y0+96,WWW-44,WH_-342)); c.drawRect(skia.Rect.MakeXYWH(x0+22,y0+96,WWW-44,WH_-342),skia.Paint(Shader=rad((0,-760),620,['#8f4f7a','#4a2142']))); L(c,x0,y0+170,-x0,y0+170,16,'#ffd23f',9); c.save(); c.translate(-WX,-WY); inside and inside(c); c.restore(); c.restore()
    w=WWW/2-16
    for s_,o in ((-1,ol),(1,or_)):
        ww=w*(1-.80*o); xx=x0+16 if s_<0 else -x0-16-ww; sk=.10*o*s_; c.save(); c.translate(xx if s_<0 else xx+ww,y0+90); c.skew(0,-sk if s_<0 else -sk); c.translate(0 if s_<0 else -ww,0); rr(c,0,0,ww,WH_-330,8,mixc('#ff9a4a','#d9702a',o*.6),LN,14); rr(c,ww*.14,50,ww*.72,(WH_-330)*.38,10,'#ffb870',LN,9); rr(c,ww*.14,(WH_-330)*.50,ww*.72,(WH_-330)*.42,10,'#ffb870',LN,9); hx=ww*.90 if s_<0 else ww*.10; c.drawCircle(hx,(WH_-330)*.47,17,pt(LN)); c.drawCircle(hx,(WH_-330)*.47,10,pt('#ffe14a')); c.restore()
    for s_ in (0,1):
        d_=dr if s_ else 0; bx=x0+16+s_*(WWW/2-8); 
        if s_ and d_>0: c.save(); c.clipRect(skia.Rect.MakeXYWH(bx-60,-226-560*d_,WWW/2+100,560*d_+40)); drw and drw(c,bx+WWW/4-8,-200); c.restore()
        rr(c,bx,-226+46*d_,WWW/2-24,160,10,'#ff9a4a',LN,14); L(c,bx+130,-146+46*d_,bx+WWW/2-154,-146+46*d_,18,'#ffe14a',9)
    c.save(); c.translate(x0-40,y0); c.rotate(-62*lid); c.translate(-x0+40,0); z=hexs_([(x0-50,10),(-x0+50,10),(-x0+10,-70),(x0-10,-70)]); F(c,z,'#ff9a4a'); S(c,z,16); c.restore(); [rr(c,q-40,-34,80,52,10,'#8a3f1f',LN,12) for q in (x0+50,-x0-50)]; c.restore()
def coats(c,T): [ (S(c,cub([(300+q*96,470),(300+q*96,500),(296+q*96,520)]),9),(lambda z:(F(c,z,cc),S(c,z,12)))(cub([(300+q*96,520),(250+q*96,560),(236+q*96,700),(240+q*96,960+10*math.sin(T*5+q)),(300+q*96,990),(360+q*96,960+10*math.sin(T*5+q)),(364+q*96,700),(350+q*96,560),(300+q*96,520)],True))) for q,cc in enumerate(('#e3263e','#4f8fe0','#ffd23f','#3cb5a0','#8f6fe0','#ff7fae'))]
def coats_swing(c,T): c.save(); c.translate(540,470); c.skew(.11*math.sin(T*8),0); c.translate(-540,-470); coats(c,T); c.restore()
def shoes(c,T):
    for j in range(3):
        rr(c,150,760+j*170,780,26,4,'#ffd98f',LN,9)
        for i in range(5): c.save(); c.translate(230+i*150,758+j*170-46*max(0,math.sin(T*11-i*.9-j*1.7))); c.rotate(9*math.sin(T*11-i*.9-j*1.7)); c.scale(.62,.62); z=cub([(-90,0),(-96,-60),(-60,-100),(-30,-96),(20,-60),(60,-40),(110,-30),(116,0),(110,8),(-80,8),(-90,0)],True); F(c,z,('#ff5d73','#1d1a26','#4f8fe0','#ffffff','#8fdc45')[(i+j)%5]); S(c,z,13); c.restore()
def steve_(c,T,p,spk='steve'):
    """no suit today"""
    q=act(T,p,dict(MB,x=540,y=1500,sc=.76,who=ST)); q['smirk']=1 if q['mouth']=='smirk' else 0; chr_(c,'mike',T,q,feet=False,spk=spk)
def host_(c,T,p,spk='host',**k): q=act(T,p,dict(MB,who=HOST,**k)); q['smirk']=1 if q['mouth']=='smirk' else 0; chr_(c,'mike',T,q,spk=spk)
def mic(c): c.rotate(-20); rr(c,-13,-20,26,92,10,'#2a2a3a',LN,9); c.drawCircle(0,-46,36,pt(LN)); c.drawCircle(0,-46,27,pt('#c9d3dd')); [c.drawLine(-24,-46+q*10,24,-46+q*10,pt('#8d99a6',1,StrokeWidth=4)) for q in (-1,0,1)]
def burst(*a,**k): return
def burst0(c,x,y,r,s1,s2,cc='#ffe14a',rot=0,k=1):
    c.save(); c.resetMatrix(); c.translate(x,y); c.rotate(rot); c.scale(k,k); z=skia.Path(); [(z.moveTo if q==0 else z.lineTo)(r*(1.0 if q%2 else .80)*math.cos(q*math.pi/14),r*(1.0 if q%2 else .80)*math.sin(q*math.pi/14)) for q in range(28)]; z.close(); c.drawPath(z,blur(pt('#2a0a3a',.5),12)); F(c,z,cc); S(c,z,15); f=skia.Font(TF,1)
    for l,yy,sz in ((s1,-r*.10,r*.34),(s2,r*.30,r*.40)): f.setSize(sz); sz=sz*min(1,r*1.45/max(1,f.measureText(l))); text(c,l,0,yy,sz,'#e3263e' if cc!='#e3263e' else '#ffffff',LN,0)
    c.restore()
def tv(c,T,strip=False):
    """old television: ticker, scan lines, rounded glass"""
    c.save(); c.resetMatrix()
    if strip:
        c.drawRect(skia.Rect.MakeXYWH(0,1660,1080,150),pt('#1f2fa8')); c.drawRect(skia.Rect.MakeXYWH(0,1660,1080,12),pt('#ffe14a')); c.drawRect(skia.Rect.MakeXYWH(0,1798,1080,12),pt('#ffe14a')); text(c,"CALL NOW! HE'S AT WORK!",540,1762,74,'#ffffff' if int(T*3)%2 else '#ffe14a',LN,14)
    ln=pt('#000000',.10,StrokeWidth=3); [c.drawLine(0,y,1080,y,ln) for y in range(0,1920,8)]; yb=(T*260)%2300-200; c.drawRect(skia.Rect.MakeXYWH(0,yb,1080,120),pt('#ffffff',.045)); c.drawPaint(skia.Paint(Shader=rad((540,960),1180,[('#0a0014',0),('#0a0014',0),('#0a0014',.55)],[0,.72,1]))); q=skia.Path(); q.addRect(skia.Rect.MakeWH(1080,1920)); q.addRoundRect(skia.Rect.MakeXYWH(14,14,1052,1892),90,90); q.setFillType(skia.PathFillType.kEvenOdd); c.drawPath(q,pt('#0a0610')); c.restore()
def confetti7(c,T,t0,n=70):
    u=T-t0
    if 0<u<2.6: [ (c.save(),c.translate(540+(620*math.cos(q*2.4)*(1-math.exp(-3*u)))*(.4+.6*((q*37)%10)/10),700-420*(1-math.exp(-3*u))*(.3+.7*((q*53)%10)/10)+520*u*u*.5),c.rotate(q*40+400*u),rr(c,-14,-9,28,18,3,('#ffe14a','#7fe0ff','#8fdc45','#ffffff','#7a4fd0')[q%5],LN,5),c.restore()) for q in range(n)]
def s_host(c,t,a,d):
    T=t; c.save(); cam(c,*KT.OV[0]); im,b,r=Lo.st('studio7_'); c.drawImageRect(im,r,LQ); host_(c,T,[(0,dict(eye=.9,px=.0,brow=30,mouth='smirk',armR=(780,700),handR='point',bendR=-1,hr=-6)),(.9,dict(hr=6,armR=(790,620))),(1.8,dict(mouth='smirk',eye=.55,hr=8,brow=10))],x=520,y=1690,sc=.98,armL=(520,820),handL=mic,over=1); c.restore(); tv(c,T); T<1.5 and burst(c,205,1010,190,'LONELY','WIFE?','#ffe14a',-10+4*math.sin(T*6),bk(seg(T,-.3,-.1),1.4))
def s_wife(c,t,a,d):
    T=t; c.save(); cam(c,*KT.OV[0]); im,b,r=Lo.st('home7_'); c.drawImageRect(b,r,LQ); chr_(c,'linda',T,act(T,[(1.9,dict(eye=.9,px=0,mouth='grin',brow=20,hr=0)),(2.3,dict(hr=7)),(2.75,dict(hr=-7,brow=36)),(3.1,dict(eye=1,mouth='grin',hr=0)),(3.3,dict(eye=.45,brow=0,brow_a=20))],dict(LB,x=540,y=1720,sc=1.0,th='pink',armL=(330,820),armR=(720,820),handL='open',handR='open'))); c.restore(); tv(c,T); T>2.7 and spark(c,690,760,(T-2.7)*2.2,1.1) if T<3.2 else None
OPEN=lambda T,a_,b_:bk(seg(T,a_,a_+.14),1.3)*(1-ez(seg(T,b_,b_+.08)))
def s_product(c,t,a,d):
    T=t; c.save(); cam(c,*KT.OV[0]); im,b,r=Lo.st('studio7_'); c.drawImageRect(im,r,LQ); o=OPEN(T,PT['coats'],PT['shoes']-.22)+OPEN(T,PT['shoes'],PT['steve']-.22)+OPEN(T,PT['steve'],99); ins=coats_swing if T<PT['shoes']-.1 else shoes if T<PT['steve']-.1 else (lambda c:steve_(c,T,[(0,dict(eye=1,brow=40,mouth='smirk',px=0,armL=(400,900),armR=(700,900)))]+[(PT['hi']-.05,dict(armR=(780,600),handR='open',bendR=-1,eye=.7,brow=24)),(PT['hi']+.5,dict(eye=.4,hr=6))]))
    drop=0 if T>PT['in']+.25 else (1-bk(seg(T,PT['in'],PT['in']+.25),1.0))*-1500; c.save(); c.translate(0,drop); wardrobe(c,T,o,o,(lambda c:ins(c,T)) if T<PT['steve']-.1 else ins); c.restore(); confetti7(c,T,PT['in']+.22)
    hk=bk(seg(T,PT['coats']-.62,PT['coats']-.40),1.3)*(1-seg(T,PT['steve']-.25,PT['steve']-.10))
    if hk>0: host_(c,T,[(0,dict(eye=1,brow=44,px=.5,mouth='open',armR=(790,620),handR='point',bendR=-1,hr=8)),(PT['coats']+.45,dict(mouth='smirk',eye=.6,hr=-8,px=.1)),(PT['shoes'],dict(mouth='open',eye=1,brow=52,armR=(790,760),hr=9)),(PT['shoes']+.55,dict(mouth='grin',eye=.5,hr=-7))],x=lerp(-500,(170 if T<PT['coats']-.10 else 330 if T<PT['shoes']-.12 else 270),hk),y=(1760 if T<PT['coats']-.10 else 1660 if T<PT['shoes']-.12 else 1950)+26*abs(math.sin(T*7)),sc=(.66 if T<PT['coats']-.10 else .46 if T<PT['shoes']-.12 else .54),armL=(520,820),handL=mic,over=1)
    c.restore(); tv(c,T); T>PT['in']+.5 and T<PT['coats'] and burst(c,860,420,190,'ONLY','$19.99!',rot=12+4*math.sin(T*5),k=bk(seg(T,PT['in']+.5,PT['in']+.68),1.6))
    for kk,w_ in (('coats','COATS!'),('shoes','SHOES!'),('steve','STEVE!')): big(c,T,PT[kk]+.05,w_,540,330,200,.75,-6)
def s_love(c,t,a,d):
    T=t; c.save(); cam(c,*KT.OV[0]); im,b,r=Lo.st('home7_'); c.drawImageRect(b,r,LQ); u=a
    q=act(u,[(0,dict(eye=1,mouth='open',brow=52,px=.5,hr=0)),(.28,dict(mouth='grin',eye=.55,brow=16,hr=9)),(.6,dict(hr=-8,eye=.4))],dict(LB,x=540,y=1720-60*abs(math.sin(u*8))*math.exp(-2*u),sc=1.0,th='pink',armL=(400,700),armR=(690,700),handL='open',handR='open')); chr_(c,'linda',T,q,spk='none'); c.restore()
    [spark(c,x,y,(u*1.8+k)%1,1.0) for k,(x,y) in enumerate(((180,640),(900,520),(860,1050)))]
def HM(T): return act(T,[(0,dict(eye=.55,px=.6,mouth='smirk',brow=12)),(PT['home']+1.0,dict(eye=.7,mouth='flat',px=.7)),(PT['rattle'],dict(eye=.95,brow=36,px=.85,hr=5)),(PT['open2']-.25,dict(armR=(800,820),handR='open',bendR=-1)),(PT['open2']+.10,dict(eye=1,brow=56,mouth='open',armR=(640,980),handR='fist')),(PT['who']-.05,dict(armR=(790,760),handR='point',brow=-4,brow_a=26)),(PT['came']+.1,dict(px=-.2,eye=.6,brow=10,brow_a=0,mouth='flat')),(PT['came']+1.3,dict(px=.7,eye=.45)),(PT['wait']+.1,dict(px=-.8,eye=1,brow=50)),(PT['more']+.05,dict(px=.8,mouth='open',eye=1,brow=58)),(PT['many']-.05,dict(armL=(300,620),armR=(770,620),handL='open',handR='open',over=1,brow_a=10)),(PT['order'],dict(px=-.7,mouth='worry',armL=(400,1000),armR=(640,1000),brow=30,brow_a=-14)),(PT['law']+.05,dict(px=.5,py=-.8,eye=1,brow=54,mouth='open'))],dict(MB,sc=.78,y=1780))
def s_home(c,t,a,d):
    T=t; c.save(); cam(c,*KT.OV[0]); im,b,r=Lo.st('home7_'); c.drawImageRect(im,r,LQ)
    # front door swings
    o=ez(seg(T,PT['home']-.25,PT['home']-.02)); x0,y0,w,h=1330,860,300,640
    if o>0: c.drawRect(skia.Rect.MakeXYWH(x0,y0,w,h),pt('#fff0b0')); rr(c,x0+w*(1-.18),y0,w*.18,h,4,'#a81a2c',LN,12)
    jig=10*math.sin(T*60)*(PT['rattle']<T<PT['open2']-.15); ol=OPEN(T,PT['open2'],99); more=bk(seg(T,PT['more'],PT['more']+.15),1.3); lid=bk(seg(T,PT['law']-.08,PT['law']+.08),1.4)
    def ins(c):
        steve_(c,T,[(0,dict(eye=1,brow=44,px=.3,mouth='flat')),(PT['open2']+.1,dict(px=.8)),(PT['who']+.4,dict(mouth='smirk',eye=.6,armR=(770,640),handR='open',bendR=-1)),(PT['more'],dict(px=-.5,eye=.8))]) if True else None
        if more>0:
            for x,g,q in ((280,FIREMAN,0),(800,COOK,1)): p=act(T,[(0,dict(eye=.9,brow=30,px=0,mouth='smirk')),(PT['many'],dict(px=.6))],dict(MB,x=lerp(x+(-400 if q==0 else 400),x,more),y=1560,sc=.62,who=g)); p['smirk']=1; chr_(c,'mike',T,p,feet=False,spk='none')
    if lid>0: c.save(); c.clipRect(skia.Rect.MakeXYWH(-600,-900,2500,1262)); lp=act(T,[(0,dict(eye=.7,mouth='smirk',px=.2,brow=20,armL=(330,820),armR=(780,600),handR=lambda c:(rr(c,-46,-90,92,60,6,'#ffffff',LN,9),text(c,'LAW',0,-48,36,'#1f2fa8'))))],dict(MB,x=560,y=lerp(1400,690,lid),sc=.80,who=LAW,bendR=-1)); lp['smirk']=1 if lp['mouth']=='smirk' else 0; chr_(c,'mike',T,lp,feet=False,spk='lawyer'); c.restore()
    dg=lambda c,x,y:(c.save(),c.translate(x,y),c.scale(.42,.42),c.translate(-560,-1000),dog(c,DG(eye=.9,px=0,hat=1,brow=20),T),c.restore())
    wardrobe(c,T,ol,ol,ins,jig,dr=more,lid=lid,drw=dg)
    lx_=key(T,[(0,1010),(PT['home']-.35,300),(PT['home']+.1,150,ez)]) if False else 150
    p=act(T,[(0,dict(eye=1,brow=50,px=.8,mouth='open')),(PT['home']+.55,dict(mouth='grin',eye=.8,brow=20)),(PT['rattle'],dict(eye=1,brow=46,px=.3)),(PT['open2']+.1,dict(mouth='lips',px=.75)),(PT['came']-.1,dict(eye=.7,brow=26,px=.8,armR=(740,780),handR='open',bendR=-1)),(PT['came']+1.4,dict(mouth='grin')),(PT['more']+.1,dict(eye=.9,brow=40,mouth='grin')),(PT['order'],dict(eye=.5,mouth='smile',brow=6))],dict(LB,x=60,y=1790,sc=.78,th='pink',armL=(330,880))); chr_(c,'linda',T,p)
    m=HM(T); mx_=key(T,[(0,1700),(PT['home']-.1,1700),(PT['home']+.35,1210),(PT['rattle']+.3,1210),(PT['open2']-.2,1080),(PT['open2']+.05,1080),(PT['open2']+.22,1190,eo),(99,1190)]); m.update(x=mx_,flip=True); m['walk']=13 if PT['home']-.1<T<PT['home']+.35 else 0; case=T<PT['open2']-.3
    if m['mouth']=='smirk': m['smirk']=1
    if T>PT['home']-.1: chr_(c,'mike',T,m); case and suitcase(c,mx_+90,1790,.5,cc='#8a5a3a')
    # the salesman slides in
    k=bk(seg(T,PT['wait']-.12,PT['wait']+.10),1.2)
    if k>0: host_(c,T,[(PT['wait']-.2,dict(eye=.95,brow=34,px=0,mouth='smirk',armR=(790,640),handR='point',bendR=-1)),(PT['wait']+1.2,dict(hr=-7,px=.6)),(PT['order']-.05,dict(px=0,hr=6,armR=(790,600))),(PT['law'],dict(armR=(560,640),px=.3,py=-.6))],x=lerp(-600,130,k),y=1990,sc=.82,armL=(520,820),handL=mic,over=1)
    c.restore(); tv(c,T); 
    if PT['rattle']<T<PT['open2']-.1: big(c,T,PT['rattle']+.02,'ACHOO!',600,520,200,.7,-6)
    T>PT['order']+.3 and burst(c,850,330,200,'FREE','LAWYER!','#8fdc45',12+4*math.sin(T*6),bk(seg(T,PT['order']+.3,PT['order']+.5),1.6)) if T<PT['law'] else None
def fin(c,t,a,d):
    T=t; c.save(); cam(c,*KT.OV[0]); im,b,r=Lo.st('studio7_'); c.drawImageRect(im,r,LQ)
    def ins(c): p=act(T,[(0,dict(eye=.5,px=0,mouth='worry',brow=26,brow_a=-16,sad=1))],dict(MB,x=540,y=1500,sc=.80)); chr_(c,'mike',T,p,feet=False)
    wardrobe(c,T,1,1,ins); p=act(T,[(0,dict(eye=.5,mouth='smile',px=.3,brow=8))],dict(LB,x=120,y=1800,sc=.70,th='pink')); chr_(c,'linda',T,p); q=act(T,[(0,dict(eye=.6,mouth='smirk',px=.4))],dict(MB,x=960,y=1800,sc=.70,who=ST,flip=True)); q['smirk']=1; chr_(c,'mike',T,q,spk='none'); c.restore(); tv(c,T)
    a>.25 and burst(c,540,290,235,'ONLY HALF','HIS STUFF!',rot=-6+3*math.sin(T*5),k=bk(seg(a,.10,.28),1.5)); title(c,a-.75,'HOW MANY ARE','HIDING IN YOURS?',1420,118,118)
def R(x,y,z,r=0,sy=900): return (x,y+(960-sy)/z,z,r)
_t=json.load(open('/home/claude/toonml/part/tl.json')); _l=_t['lines']; _w=lambda i,k:_l[i]['words'][k][1]
PT={'in':_w(2,2)-.12,'coats':_w(3,1),'shoes':_w(3,3),'steve':_w(3,5),'hi':_l[4]['t0'],'home':_l[5]['t0']-.1,'open2':_l[6]['t0']-.55,'who':_l[6]['t0'],'came':_l[7]['t0'],'wait':_l[8]['t0'],'more':_w(8,3),'many':_l[9]['t0'],'order':_l[10]['t0'],'law':_l[11]['t0']-.2}; PT['rattle']=PT['open2']-.95; PT['end']=_l[11]['t1']+.55
P_=PT
EDL_=[
(0,'h',R(540,990,1.14,-2,860),R(550,985,1.24,0,860),'s','',1500),
(_l[1]['t0']-.12,'w',R(540,1030,1.18,3,870),R(540,1020,1.28,0,870),'e','cut',1500),
(_l[2]['t0']-.12,'h',R(560,930,1.42,-3,830),R(560,925,1.5,0,830),'s','cut',1500),
(P_['in']-.05,'p',R(540,1040,.94,0,940),R(540,1010,1.05,0,930),'s','cut',1500),
(P_['in']+.62,'lv',R(540,980,1.22,-4,860),R(540,960,1.32,-2,860),'s','zoom',1500),
(P_['coats']-.62,'p',R(470,1120,1.08,5,940),R(470,1100,1.14,4,940),'s','cut',1500),
(P_['coats']-.10,'p',R(520,800,1.62,-6,900),R(540,790,1.70,-5,900),'s','zoom',1500),
(P_['shoes']-.12,'p',R(520,960,1.34,7,900),R(500,950,1.44,5,900),'s','cut',1500),
(P_['steve']-.12,'p',R(540,960,1.12,0,900),R(540,940,1.22,0,900),'s','cut',1500),
(P_['steve']+.42,'p',R(540,800,2.05,-5,860),R(540,790,2.16,-4,860),'s','zoom',1500),
(P_['hi']-.06,'p',R(540,880,1.50,4,880),R(540,870,1.58,3,880),'s','cut',1500),
(P_['hi']+.40,'lv',R(560,900,1.55,5,860),R(560,890,1.66,4,860),'s','cut',1500),
(P_['home']-.22,'ho',R(1080,1180,1.05,0,930),R(1040,1180,1.14,0,930),'s','flash',1500),
(P_['rattle']-.05,'ho',R(560,1000,1.25,0,900),R(560,1000,1.38,0,900),'s','zoom',1500),
(P_['open2']-.10,'ho',R(720,1080,1.18,0,900),R(720,1060,1.26,0,900),'s','cut',1500),
(P_['who']-.10,'ho',R(1130,1130,1.62,3,860),R(1130,1120,1.75,0,860),'e','cut',1500),
(P_['came']-.12,'ho',R(180,1130,1.60,-3,860),R(200,1120,1.74,0,860),'s','cut',1500),
(P_['wait']-.14,'ho',R(420,1160,1.05,0,920),R(400,1140,1.16,0,910),'s','cut',1500),
(P_['more']-.05,'ho',R(590,1040,1.12,0,900),R(590,1030,1.22,0,900),'s','zoom',1500),
(P_['many']-.10,'ho',R(1120,1130,1.62,-3,860),R(1120,1130,1.72,0,860),'s','cut',1500),
(P_['order']-.12,'ho',R(200,1210,1.35,2,850),R(200,1200,1.50,0,850),'s','cut',1500),
(P_['law']-.05,'ho',R(560,560,1.05,0,900),R(560,500,1.2,0,900),'s','up',1500),
(P_['end'],'fin',R(540,960,.92,0,960),R(540,960,.98,0,960),'s','flash',1500)]
film('part',EDL_,dict(h=s_host,w=s_wife,p=s_product,ho=s_home,fin=fin,lv=s_love),{'husband','work?','day!','Big','Wardrobe!','coats!','shoes!','Steve!','Hi!','home!','that?','wardrobe.','wait!','more!','many','free','lawyer!','me!'},shk=dict(p=lambda t,a:imp(t,PT['in']+.22,34),ho=lambda t,a:imp(t,PT['rattle']+.02,18)+imp(t,PT['open2'],14)+imp(t,PT['more'],24)+imp(t,PT['law'],22)))
Lo.SETS['studio7_']=surf(studio7,2300,2700,1.1,600,300); Lo.SETS['home7_']=surf(home7,2500,2800,1.15,600,300)
def _glass(c,t):
    q=skia.Path(); q.addRect(skia.Rect.MakeWH(1080,1920)); q.addRoundRect(skia.Rect.MakeXYWH(14,14,1052,1892),90,90); q.setFillType(skia.PathFillType.kEvenOdd); c.drawPath(q,pt('#0a0610'))
KT.OVER[0]=_glass      # 25 Dec frame check: the glass edge vanished for 1-4 frames in every zoom
if __name__=='__main__': KT.main()
