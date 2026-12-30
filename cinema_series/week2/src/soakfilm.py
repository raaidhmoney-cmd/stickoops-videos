"""IT'S SOAKING: a pan is left in the sink until it raises itself"""
from act import *
WP=[(0,0),(1.6,1.88),(2.6,2.95),(3.95,4.42),(5.5,6.12),(6.4,6.95),(7.45,8.06),(9.0,9.3),(10.7,11.02),(11.85,12.32),(13.1,14.03),(13.6,14.35),(17.0,14.42),(19.6,16.9),(20.6,17.1),(22.5,19.7),(23.2,21.0),(23.6,21.42),(25.9,25.0),(29.7,28.74),(32.6,31.64)]; o_=warp(WP)
LT.update(side=-1,warm_='#fff0c0',dark='#24305a',a=.26)
SK=(720,1062)      # where the pan sits
def kit2(c,r):
    c.drawRect(skia.Rect.MakeLTRB(-500,-200,2300,1420),skia.Paint(Shader=lin((0,-200),(0,1420),['#ff9fb6','#ffc0c8','#ffd9cf'])))
    for x in range(-500,2300,120): c.drawRect(skia.Rect.MakeXYWH(x,-200,60,1100),pt('#ffffff',.10))
    for y in range(760,1100,68):
        for x in range(-500,1080,68): rr(c,x+3,y+3,62,62,8,('#ffffff','#e2f6ff','#d3efff')[(x//68*3+y//68)%3])
    c.drawLine(-500,760,1080,760,pt(LN,1,StrokeWidth=9))
    # window with real sky behind it
    rr(c,508,300,424,440,16,'#ffffff',LN,14); q=skia.Path(); q.addRoundRect(skia.Rect.MakeXYWH(540,332,360,376),8,8); c.drawPath(q,skia.Paint(BlendMode=skia.BlendMode.kClear)); S(c,q,10); L(c,720,332,720,708,12,'#ffffff',8); L(c,540,520,900,520,12,'#ffffff',8); rr(c,484,730,472,40,8,'#ffffff',LN,11)
    for sx in (-1,1): z=cub([(720+sx*30,268),(720+sx*150,300),(720+sx*250,300),(720+sx*262,268),(720+sx*272,440),(720+sx*250,560),(720+sx*276,720),(720+sx*200,640),(720+sx*150,420),(720+sx*30,268)],True); F(c,z,'#7a4fd0'); S(c,z,12); S(c,cub([(720+sx*120,300),(720+sx*200,400),(720+sx*230,520),(720+sx*240,660)]),7,'#5b35a8')
    rr(c,440,240,560,34,14,'#ffd15c',LN,11)
    # cupboards, hood, shelf
    for x in (-420,-190,40): rr(c,x,160,220,400,14,'#4fc3a1',LN,13); rr(c,x+24,186,172,348,10,'#6fdcbb',LN,8); c.drawCircle(x+184,360,13,pt(LN)); c.drawCircle(x+184,360,7,pt('#ffd15c'))
    for i,(x,cc) in enumerate(((1020,'#ff5d73'),(1090,'#ffc21f'))): rr(c,x,980-i*20,62,84+i*20,10,cc,LN,10); rr(c,x-5,966-i*20,72,24,8,'#ffffff',LN,8)
    rr(c,-500,1062,1690,46,8,'#fff4de',LN,13); c.drawRect(skia.Rect.MakeLTRB(-500,1108,1180,1420),pt('#3aa98a')); [ (rr(c,x,1130,230,270,12,'#4fc3a1',LN,11),L(c,x+76,1160,x+154,1160,12,'#ffd15c',8)) for x in range(-480,1100,256)]; L(c,1180,1066,1180,1420,12,LN)
    rr(c,560,1050,330,34,12,'#c9d3dd',LN,12); S(c,cub([(900,1056),(900,900),(810,880),(800,960)]),34); S(c,cub([(900,1056),(900,900),(810,880),(800,960)]),18,'#dfe8f0'); 
    # dining corner
    frame_(c,1330,360,300,220); c.drawCircle(1880,440,92,pt(LN)); c.drawCircle(1880,440,78,pt('#fffaf0')); L(c,1880,440,1880,384,9,LN); L(c,1880,440,1922,456,9,LN)
    rr(c,2010,620,300,800,20,'#8fd6ff',LN,15); c.drawLine(2010,900,2310,900,pt(LN,1,StrokeWidth=11)); L(c,2050,700,2050,840,16,'#ffffff',8); L(c,2050,950,2050,1150,16,'#ffffff',8)
    c.drawRect(skia.Rect.MakeLTRB(-500,1420,2300,2600),pt('#ffe9c4'))
    for j,y in enumerate(range(1420,2560,110)):
        for i,x in enumerate(range(-560,2400,150)): (i+j)%2 and c.drawRect(skia.Rect.MakeXYWH(x,y,150,110),pt('#ff9d7a'))
    c.drawRect(skia.Rect.MakeLTRB(-500,1420,2300,1500),skia.Paint(Shader=lin((0,1420),(0,1500),[('#24305a',.4),('#24305a',0)]))); c.drawLine(-500,1420,2300,1420,pt(LN,1,StrokeWidth=11)); glow(c,720,520,900,'#fff6d0',.35)
from tripfilm import frame_ as _fr
def frame_(c,x,y,w,h): _fr(c,x,y,w,h,'#bfe6ff','#ff9d2e')
def sky(c,t,day):
    """sun and moon race past while the pan waits"""
    u=day%1; n=.5+.5*math.cos(2*math.pi*(u-.5)) ; q=skia.Rect.MakeXYWH(530,320,380,400); c.save(); c.clipRect(q); nt=cl((.5-math.sin(math.pi*2*(u-.0))*1.4)); c.drawRect(q,skia.Paint(Shader=lin((0,320),(0,720),[mixc('#5cc0ff','#141a5a',nt),mixc('#d8f3ff','#5a3f9a',nt)])))
    nt>.5 and [c.drawCircle(550+(k*71)%340,340+(k*47)%250,3+k%3,pt('#ffffff',(nt-.5)*2)) for k in range(16)]
    for ph,cc,r_ in ((0,'#ffe14a',44),(.5,'#fff6d8',36)): a=(u+ph)%1*2*math.pi; x,y=720-250*math.cos(a),640-250*math.sin(a); c.drawCircle(x,y,r_+7,pt(LN)); c.drawCircle(x,y,r_,pt(cc))
    z=cub([(520,720),(560,620),(640,600),(720,650),(800,690),(860,600),(930,620),(930,730)],False); z.close(); F(c,z,mixc('#57d084','#1c5a4a',nt)); S(c,z,8); c.restore()
# ------------------------------------------------ the pan and what lives in it
def pan(c,x,y,s,rot=0,front=True,back=True):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    if back: L(c,120,-30,320,-92,34,'#3a3548',20); c.drawOval(skia.Rect.MakeXYWH(-140,-58,280,64),pt(LN)); c.drawOval(skia.Rect.MakeXYWH(-126,-50,252,48),pt('#5a4a3a'))
    if front: z=cub([(-140,-26),(-136,40),(-104,66),(-60,70),(-20,72),(20,72),(60,70),(104,66),(136,40),(140,-26),(100,10),(-100,10),(-140,-26)],True); F(c,z,'#4a4560'); S(c,z,14); S(c,quad((-104,20),(-96,44),(-70,54)),9,'#8d86ad'); [ (lambda z:(F(c,z,'#7a3f1e'),S(c,z,7)))(cub([(q*52-20,-14),(q*52-22,26+9*(q%2)),(q*52-6,44+12*(q%2)),(q*52,44),(q*52+8,40),(q*52+16,20),(q*52+18,-6)],False)) for q in (-1,0,1)]
    c.restore()
def goob(c,x,y,w,h,t,p):
    """a body of jelly: floor contact at y, width w, height h"""
    A=p.get('wob',.05); q=p.get('sq',1); w,h=w/math.sqrt(q),h*q; n=26; pts=[]
    for i in range(n+1):
        a=math.pi*i/n; r=1+A*math.sin(3*a+t*7.0)+A*.7*math.sin(5*a-t*9.3)+A*.5*math.sin(2*a+t*4.1); e=1-.30*math.sin(a)**2*(1 if h>w*.8 else .2); X=-math.cos(a); X=math.copysign(abs(X)**.72,X); pts.append((x+w/2*X*r*e,y-h*max(0,math.sin(a))**.80*r))
    z=skia.Path(); z.moveTo(*pts[0]); [z.quadTo(a[0],a[1],(a[0]+b[0])/2,(a[1]+b[1])/2) for a,b in zip(pts[1:],pts[2:])]; z.lineTo(*pts[-1]); d=w/9
    for i in range(9): x1=x+w/2-(i+1)*d; z.quadTo(x1+d/2,y+(16+9*math.sin(t*3+i*2))*w/300,x1,y)
    z.close(); c.save(); c.drawOval(skia.Rect.MakeXYWH(x-w*.54,y-14,w*1.08,40),blur(pt('#1d4a1a',.45),12))
    c.saveLayer(None,skia.Paint(Alphaf=.93)); c.drawPath(z,skia.Paint(Shader=rad((x-w*.16,y-h*.66),max(w,h)*.95,['#e9ff9a','#a7ec4e','#5fc42f','#2f8f2a'],[0,.35,.75,1]),AntiAlias=True)); c.clipPath(z,skia.ClipOp.kIntersect,True)
    if p.get('junk',1):      # swallowed cutlery
        for k,(dx,dy,ro) in enumerate(((-.24,.24,-30),(.26,.20,24),(.02,.13,80))): c.save(); c.translate(x+dx*w+6*math.sin(t*1.3+k),y-dy*h+7*math.sin(t*1.7+k*2)); c.rotate(ro+8*math.sin(t+k)); k_=w/300; c.scale(k_,k_); [L(c,0,-40,0,46,14,'#6d9a4a')]; (c.drawOval(skia.Rect.MakeXYWH(-17,-74,34,46),pt('#6d9a4a')) if k%2 else [L(c,i*11,-72,i*11,-38,7,'#6d9a4a') for i in (-1,0,1)]); c.restore()
    for k in range(11): u=(t*(.22+.05*(k%3))+k*.137)%1; bx=x+w*.36*math.sin(k*2.7)+7*math.sin(t*3+k); by=y-h*.92*u; r_=(5+k%4*4)*w/300; c.drawCircle(bx,by,r_,pt('#f4ffd0',.55)); c.drawCircle(bx-r_*.3,by-r_*.3,r_*.35,pt('#ffffff',.9))
    c.drawPath(z,skia.Paint(Color=col('#1f6a24',.55),Style=skia.Paint.kStroke_Style,StrokeWidth=w*.10,AntiAlias=True,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,w*.045))); S(c,quad((x-w*.30,y-h*.36),(x-w*.34,y-h*.70),(x-w*.12,y-h*.86)),w*.052,col('#ffffff',.85)); c.drawCircle(x-w*.29,y-h*.25,w*.028,pt('#ffffff',.85)); c.restore(); S(c,z,14); c.restore()
def gface(c,x,y,s,t,p,spk='goo'):
    e=KT.env_(t,spk); o=p.get('eye',1)*KT.blinkn(t,7); c.save(); c.translate(x,y); c.scale(s,s)
    for sx in (-1,1):
        ex=sx*50; r=skia.Rect.MakeXYWH(ex-46,-56,92,112); c.drawOval(r,pt('#8fdc45')); el=skia.Path(); el.addOval(r)
        if o>.06: c.save(); c.clipPath(el,skia.ClipOp.kIntersect,True); c.clipRect(skia.Rect.MakeXYWH(ex-50,-62*o,100,124*o)); c.drawOval(r,pt('#ffffff')); c.drawCircle(ex+p.get('px',0)*24,p.get('py',0)*26,17,pt(LN)); c.drawCircle(ex+p.get('px',0)*24-6,p.get('py',0)*26-7,6,pt('#ffffff')); c.restore()
        S(c,el,11)
        if o<.9: S(c,quad((ex-46,-58*o),(ex,-58*o-10),(ex+46,-58*o)),9)
        b=p.get('brow',0); S(c,quad((ex-34,-84-b-(sx<0)*p.get('ba',0)),(ex,-98-b),(ex+34,-84-b-(sx>0)*p.get('ba',0))),11,'#1f6a24')
    if e>.07: g=e; o_=skia.Path(); o_.moveTo(-52,82); o_.quadTo(0,70,52,82); o_.cubicTo(46,100+60*g,22,112+70*g,0,112+70*g); o_.cubicTo(-22,112+70*g,-46,100+60*g,-52,82); F(c,o_,'#1d4a1a'); c.save(); c.clipPath(o_,skia.ClipOp.kIntersect,True); c.drawOval(skia.Rect.MakeXYWH(-26,104+30*g,52,40),pt('#ff7f97')); c.restore(); S(c,o_,10)
    elif p.get('mouth')=='o': c.drawOval(skia.Rect.MakeXYWH(-16,80,32,36),pt('#1d4a1a')); c.drawOval(skia.Rect.MakeXYWH(-16,80,32,36),pt(LN,1,Style=skia.Paint.kStroke_Style,StrokeWidth=9))
    elif p.get('mouth')=='sad': S(c,quad((-40,104),(0,76),(40,104)),11)
    else: S(c,quad((-52,78),(0,122),(52,78)),11)
    for sx in (-1,1): c.drawOval(skia.Rect.MakeXYWH(sx*92-24,52,48,26),pt('#ff9d7a',.6))
    c.restore()
def garm(c,a,b,bend,w=30):
    z=quad(a,((a[0]+b[0])/2+bend,(a[1]+b[1])/2-abs(bend)*.4),b); S(c,z,w+16); S(c,z,w,'#8fdc45'); S(c,quad((a[0]-5,a[1]-5),((a[0]+b[0])/2+bend-5,(a[1]+b[1])/2-abs(bend)*.4-6),(b[0]-5,b[1]-5)),w*.22,'#dcff9a'); c.drawCircle(*b,w*.72+7,pt(LN)); c.drawCircle(*b,w*.72,pt('#a7ec4e'))
def goo(c,x,y,s,t,p):
    """the grown-up: pan for a hat"""
    w,h=300*s,430*s; q=p.get('sq',1)*(1+.02*math.sin(t*5)); e=KT.env_(t,'goo'); q+=.07*e; H=h*q; tl=p.get('tilt',0); c.save(); c.translate(x,y); c.skew(math.tan(math.radians(-tl)),0); c.translate(-x,-y); arms=p.get('arms',[]); [garm(c,(x+sx*w*.36,y-H*.42),b,bn,26*s) for sx,b,bn,f in arms if not f]
    goob(c,x,y,w,h,t,dict(p,sq=q)); 
    if p.get('tie'): c.save(); c.translate(x+4*s,y-H*.40); c.scale(s,s); F(c,hexs_([(-16,0),(16,0),(10,24),(26,104),(0,130),(-26,104),(-10,24)]),'#e3263e'); S(c,hexs_([(-16,0),(16,0),(10,24),(26,104),(0,130),(-26,104),(-10,24)]),10); c.restore()
    gface(c,x+6*s*p.get('px',0),y-H*.70,.98*s,t,p); pan(c,x+4*s,y-H*1.0+6*s,.74*s,-9+3*math.sin(t*2.3)+p.get('hat',0)); [garm(c,(x+sx*w*.36,y-H*.42),b,bn,26*s) for sx,b,bn,f in arms if f]; c.restore()
def growth(t): return key(t,[(0,0),(2.95,0),(4.35,.30),(6.95,.32),(8.0,.62),(11.0,.66),(12.3,.94),(12.33,1.0)])
def dayn(t): return key(t,[(0,1.32),(2.95,1.36),(4.35,9.30,lin_),(6.95,9.40),(8.0,27.30,lin_),(11.05,27.40),(12.35,40.28,lin_),(20.9,40.5),(40,40.6)])
def skyn(t): return key(t,[(0,1.32),(2.95,1.36),(4.35,3.30,lin_),(6.95,3.40),(8.0,5.30,lin_),(11.05,5.40),(12.35,7.28,lin_),(20.9,7.5),(40,7.6)])   # day/night light: under 2 changes a second (safe for photosensitive viewers)
def sink(c,t):
    G=growth(t); x,y=SK; w=lerp(0,1,cl(G/.3)); 
    if G>.97: return
    pan(c,x,y,1.0,-4,front=False); 
    if G<.36: c.drawOval(skia.Rect.MakeXYWH(x-118,y-50,236,44),pt(mixc('#c98a5a','#7fae3a',w))); [c.drawCircle(x-90+k*30,y-30+8*math.sin(k*2),(10+k%3*7),pt('#ffffff',.85)) for k in range(7) if w<.6]
    if .05<G: 
        k=cl(G/.34); [ (c.drawCircle(x-92+q*23,y-36-14*k*abs(math.sin(q*1.7)),(12+9*(q%3))*k+4,pt(LN)),c.drawCircle(x-92+q*23,y-36-14*k*abs(math.sin(q*1.7)),(12+9*(q%3))*k,pt(('#8fdc45','#57b83a','#c9f07a')[q%3]))) for q in range(9)] if G<.6 else None
        if G<.6:
            for q,(dx,hh) in enumerate(((-60,96),(10,130),(66,84))): h_=hh*k; L(c,x+dx,y-40,x+dx+6*math.sin(t*2+q),y-40-h_,13,'#fff0d0',10); z=cub([(x+dx-44*k,y-40-h_),(x+dx-40*k,y-90-h_),(x+dx+40*k,y-90-h_),(x+dx+46*k,y-40-h_),(x+dx,y-24-h_),(x+dx-44*k,y-40-h_)],True); F(c,z,('#ff5d73','#b06fe0','#ff9d2e')[q]); S(c,z,10); [c.drawCircle(x+dx+i*18*k,y-62-h_-abs(i)*-4,6*k,pt('#ffffff')) for i in (-1,0,1)]
    if G>=.34:
        k=cl((G-.34)/.3); goob(c,x,y+4,250+50*k,60+230*k,t,dict(wob=.045+.03*math.exp(-3*abs(t-8.0)),junk=k>.5)); op=ez(seg(t,7.70,7.86)) if t<11 else 1; op*=(0 if 7.98<t<8.10 or 9.80<t<9.92 or 10.95<t<11.05 else 1); k>.5 and gface(c,x+4,y-60-128*k,.80,t,dict(eye=op,px=pick(t,[(0,0),(8.35,-.8),(9.95,.8),(10.9,0)]),py=.1,mouth='o'))
        for q in range(3): dx=(-122,20,118)[q]; S(c,quad((x+dx,y-20),(x+dx*1.06,y+30+40*k),(x+dx*1.05,y+60+70*k+8*math.sin(t*2+q))),40); S(c,quad((x+dx,y-20),(x+dx*1.06,y+30+40*k),(x+dx*1.05,y+60+70*k+8*math.sin(t*2+q))),24,'#8fdc45')
    pan(c,x,y,1.0,-4,back=False)
    if G<.5: [c.drawCircle(x+110*math.cos(t*4+q*2.1)*(.6+.4*math.sin(t*3+q)),y-170-60*math.sin(t*5+q*1.7),7,pt(LN)) for q in range(4 if G>.1 else 2)]; [S(c,cub([(x-60+q*60,y-90),(x-80+q*60,y-130),(x-40+q*60,y-160),(x-60+q*60,y-200)]),9,col('#7fae3a',.5+.3*math.sin(t*3+q))) for q in range(3)]
def mdesk(c,t,p,phone=True):
    """Mike behind the table"""
    p=chr_(c,'mike',t,dict(p,x=1500,y=1800,sc=.92,flip=True),feet=False); 
    c.drawOval(skia.Rect.MakeXYWH(1090,1880,840,80),blur(pt('#24305a',.4),16)); L(c,1500,1500,1500,1900,46,'#ffffff',16); z=skia.Path(); z.addOval(skia.Rect.MakeXYWH(1070,1430,860,140)); F(c,z,'#ffffff'); S(c,z,15); c.drawOval(skia.Rect.MakeXYWH(1100,1444,800,96),pt('#d8f2ff'))
    if phone: h=(1392,1330); c.save(); c.translate(*h); c.rotate(-14); rr(c,-46,-90,92,168,16,'#1d1a26',LN,11); c.restore(); rr(c,1640,1400,96,90,12,'#ff5d73',LN,12); S(c,quad((1736,1420),(1784,1440),(1738,1470)),14)
    return p
def MP(t): return act(t,[(0,dict(eye=.42,px=.35,py=.55,brow=0,armL=(560,900),bendL=-1,handL='fist',armR=(620,880),mouth='flat')),(1.92,dict(py=.55)),(6.15,dict(eye=.38)),(8.3,dict(eye=.55)),(9.35,dict(px=.7,py=0,eye=.9,brow=24)),(o_(9.05),dict(px=.1,py=-.35,eye=.55,brow=22,brow_a=-16,hr=-7,sad=1)),(o_(10.35),dict(py=.5,px=.35,eye=.40,brow=0,brow_a=0,hr=-4,sad=0)),(12.4,dict(eye=.35,px=.1,py=.2,brow=4,hr=0,armR=(640,760),bendR=1)),(12.98,dict(eye=.7)),(13.75,dict(px=.75,py=0,eye=1,brow=46,hr=5)),(14.04,dict(mouth='open',hy=-14)),(o_(13.62),dict(mouth='flat',hy=0,eye=.9,brow=-6,brow_a=24,px=.8,armR=(800,840),bendR=-1,handR='point')),(o_(14.95),dict(eye=.5,brow=0,brow_a=16)),(o_(15.75),dict(eye=1,brow=50,brow_a=0))],dict(MB))
def LP_(t): return act(t,[(0,dict(eye=.55,px=.8,brow=4,armR=(700,840),handR='point',bendR=-1,armL=(330,930),bendL=1)),(1.8,dict(eye=.4,brow=0)),(4.4,dict(eye=.8,brow=-4,brow_a=24,px=.8,armL=(300,900),armR=(730,770),hr=-4)),(6.0,dict(eye=.5,mouth='lips')),(7.72,dict(eye=1,brow=46,brow_a=0,px=.75,py=.1,mouth='open',armR=(560,700),armL=(470,700),handR='open',handL='open',over=1,hr=-8,lean=-6)),(8.4,dict(py=.1)),(10.0,dict(px=.8))],dict(LB,x=250,y=1700,sc=.84,th='yellow'))
def kitchen_(c,t,a,d,f,dof=False,cam_=None):
    if cam_: KT.OV[0]=cam_
    c.save(); q=KT.OV[0] or (540,960,1,0); cam(c,*q); sky(c,t,skyn(t)); im,b,r=Lo.st('kit2_'); c.drawImageRect(b if dof else im,r,LQ); f(c); c.restore()
def nag(c,t,a,d): kitchen_(c,t,a,d,lambda c:(sink(c,t),chr_(c,'linda',t,LP_(t))))
def couch(c,t,a,d): kitchen_(c,t,a,d,lambda c:mdesk(c,t,MP(t)),dof=True)
def lapse(c,t,a,d):
    def f(c):
        u=seg(t,11.90,12.32); c.save(); c.translate(760*u,-520*math.sin(math.pi*min(1,u*1.05))); u>0 and (c.translate(*SK),c.rotate(40*u),c.translate(-SK[0],-SK[1])); sink(c,t); c.restore(); u>0 and [c.drawCircle(SK[0]+q*46,SK[1]-10+4*math.sin(q),13+q%3*5,pt('#8fdc45')) for q in range(-2,int(8*u))]
    kitchen_(c,t,a,d,f); u=skyn(t)%1; nt=cl(.5-math.sin(math.pi*2*u)*.9); c.drawPaint(skia.Paint(Color=col('#1a1a6a',.30*nt),BlendMode=skia.BlendMode.kMultiply)); c.drawPaint(pt('#12124a',.16*nt)); daycard(c,t,y=560)
def daycard(c,t,y=520,s=200):
    n=int(dayn(t)); k=1+.10*math.exp(-9*(dayn(t)%1)); c.save(); c.resetMatrix(); c.translate(540,y); c.scale(k,k); text(c,'DAY %d'%n,0,60,s,'#ffffff',LN,s*.24,sh=12); c.restore()
def dayin(c,t,t0,y=420):
    if t0<=t<t0+1.1: daycard(c,t,y,150)
def nagd(c,t,a,d,t0): nag(c,t,a,d); dayin(c,t,t0)
def paper(c,x,y,s,rot):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); z=hexs_([(-190,-130),(0,-110),(190,-130),(190,130),(0,150),(-190,130)]); F(c,z,'#fffaf0'); S(c,z,12); S(c,quad((0,-110),(4,20),(0,150)),7,'#b9b3c6'); text(c,'THE SINK',-95,-70,40,'#1d1a26'); text(c,'TIMES',95,-70,40,'#1d1a26'); [L(c,-170+q*190,-30+i*28,-24+q*190,-30+i*28,7,'#c9c3d6') for q in (0,1) for i in range(5)]; rr(c,24,-36,140,80,4,'#8fdc45',LN,6); c.restore()
def breakfast(c,t,a,d):
    def f(c):
        gp=act(t,[(12.3,dict(eye=.7,px=.6,py=.5,sq=1.0,brow=0)),(12.78,dict(px=.85,py=0,eye=1,brow=14,sq=1.08)),(13.0,dict(sq=1)),(o_(14.98),dict(px=.85,py=-.1,eye=1,brow=18,sq=1.06)),(o_(15.25),dict(sq=1))],dict(eye=.7,px=.6,py=.5,sq=1,brow=0,tie=1,hat=0)); lo=ez(seg(t,12.62,12.80))*165
        gp['arms']=[(-1,(1130,1320+lo),-60,1),(1,(1405,1310+lo),40,1)]; goo(c,1270,1660,1.08,t,gp); p=MP(t); p.update(x=1720,y=1790,sc=.88,flip=True,armL=(560,850),bendL=-1); p=chr_(c,'mike',t,p,feet=False)
        c.drawOval(skia.Rect.MakeXYWH(1040,1890,900,80),blur(pt('#24305a',.4),16)); L(c,1500,1520,1500,1920,46,'#ffffff',16); z=skia.Path(); z.addOval(skia.Rect.MakeXYWH(1020,1450,960,150)); F(c,z,'#ffffff'); S(c,z,15); c.drawOval(skia.Rect.MakeXYWH(1052,1464,896,104),pt('#d8f2ff')); paper(c,1270,1330+lo,.95-.10*lo/165,-3+6*lo/165); rr(c,1420,1430,84,80,12,'#ffc21f',LN,12)
        m=wpt(p,(604,700)); cup=wpt(p,p['armL']); c.save(); c.translate(cup[0]-6,cup[1]-20); c.rotate(-16*seg(t,12.4,12.7)*(1-seg(t,13.7,13.85))); rr(c,-44,-44,88,84,12,'#ff5d73',LN,12); c.restore()
        if (KT.TAU[0] or t)>13.1:
            for q in range(26): u=((KT.TAU[0] or t)-13.12-(q%6)*.035)/.55; 0<u<1 and c.drawCircle(m[0]-(120+q*17)*u-20,m[1]+(-90+q*9)*u+300*u*u,9-5*u,pt(('#7a4a2a','#a56a3a')[q%2]))
    kitchen_(c,t,a,d,f); dayin(c,t,12.36,360)
def plate(c,x,y,s,rot=0): c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); c.drawCircle(0,0,70,pt(LN)); c.drawCircle(0,0,58,pt('#ffffff')); c.drawCircle(0,0,38,pt('#e2eefc')); c.drawCircle(0,0,31,pt('#ffffff')); c.restore()
def wash(c,t,a,d):
    def f(c):
        n=int(2+max(0,t-14.4)*11); n=min(n,17)
        for q in range(n): c.drawOval(skia.Rect.MakeXYWH(330+(q%2)*8-90,1046-q*24-14,190,34),pt(LN)); c.drawOval(skia.Rect.MakeXYWH(330+(q%2)*8-80,1046-q*24-9,170,22),pt(('#ffffff','#d8f2ff','#ffe0ea')[q%3]))
        ar=[]; busy=t<15.85
        for q in range(3):
            w_=t*(17+q*3)+q*2.1
            if busy: ar+=[(-1,(600-q*70+60*math.cos(w_),900-q*90+60*math.sin(w_)),-60-20*q,q==0),(1,(960+q*30+50*math.cos(w_+2),930-q*110+70*math.sin(w_)),60+20*q,q==0)]
        gp=act(t,[(14.2,dict(px=-.6,eye=.8)),(15.9,dict(px=-.7,eye=1,sq=1.08)),(16.1,dict(sq=1)),(18.35,dict(sq=1.10,brow=16)),(18.6,dict(sq=1)),(18.9,dict(px=-.75,brow=10))],dict(eye=.8,px=0,py=0,sq=1,brow=0,tie=1,hat=0))
        if not busy:
            hh=ez(seg(t,18.35,18.65)); ar=[(-1,(650,1180-170*hh),-40,1),(1,(890,1180-170*hh),40,1)]
        gp['arms']=ar; goo(c,770,1700,1.42,t,gp)
        if busy: [plate(c,x_[1][0],x_[1][1]-20,.8,t*400) for x_ in ar[::2]]; [c.drawCircle(560+(q*97)%430,900+(q*61)%240-60*((t*2+q*.3)%1),8+q%4*6,pt('#ffffff',.8*(1-(t*2+q*.3)%1))) for q in range(16)]
        elif t>18.3:
            hh=ez(seg(t,18.35,18.65)); [rr(c,650+(q%2)*8,1150-170*hh-q*44,236,46,14,('#ff5d73','#4f8fe0','#ffc21f','#ffffff','#7a4fd0')[q],LN,11) for q in range(5)]
        k=ez(seg(t,15.55,15.95)); p=act(t,[(15.5,dict(eye=1,px=.7,brow=30,mouth='open')),(15.95,dict(mouth='grin')),(17.12,dict(px=-.3,eye=.5,brow=0,brow_a=14,mouth='lips',hr=-4)),(18.7,dict(px=-.3,eye=.40,py=.0,hr=6,mouth='smile'))],dict(LB,sc=.88,th='yellow',armL=(470,730),armR=(560,730),handL='open',handR='open',over=1,noblink=0)); p.update(x=lerp(-260,240,k),y=1730); k>0 and chr_(c,'linda',t,p)
        t>15.6 and [spark(c,300+(q*83)%560,560+(q*61)%430,(t*1.1+q*.37),.8) for q in range(5)]
    kitchen_(c,t,a,d,f)
def guilty_(c,t,a,d):
    def f(c):
        u=(KT.TAU[0] or t)-16.25; sip=ez(seg(u,.30,.46)); p=dict(LB,x=760,y=1720,sc=.92,th='yellow',eye=lerp(1,.5,ez(seg(u,.18,.32))),px=lerp(.75,-.85,ez(seg(u,.14,.24))),py=-.25*sip,brow=lerp(40,18,sip),mouth='lips',armR=(640,960),armL=(lerp(360,500,sip),lerp(860,800,sip)),bendL=1,handL=lambda c:(c.rotate(30*sip),L(c,0,0,0,-46,9,LN),c.drawOval(skia.Rect.MakeXYWH(-34,-122,68,82),pt(LN)),c.drawOval(skia.Rect.MakeXYWH(-26,-114,52,66),pt('#ffffff')),c.drawOval(skia.Rect.MakeXYWH(-26,-88,52,40),pt('#c2255c'))),over=1,gest=0,blush=1.3); p['hy']=-8*sip; chr_(c,'linda',t,p)
    kitchen_(c,t,a,d,f)
def moldy(c,t,a,d):
    def f(c): p=act(t,[(16.8,dict(eye=1,px=.75,brow=-8,brow_a=30,mouth='grit',armR=(800,800),handR='point',bendR=-1,vein=1.4,tint=.35)),(17.08,dict(eye=.8,px=.7,brow=10,brow_a=6))],dict(MB,x=1500,y=1800,sc=.95,flip=True,vein=None)); chr_(c,'mike',t,p)
    kitchen_(c,t,a,d,f,dof=True)
def relief(c,t,a,d):
    def f(c):
        p=act(t,[(19.7,dict(eye=1,px=.6,mouth='open',brow=40)),(20.3,dict(mouth='flat',eye=.55,brow=6,px=.6)),(20.7,dict(eye=.5,px=0))],dict(MB,x=1500,y=1800,sc=.95,flip=True)); p['smirk']=1 if p['mouth']=='smirk' else 0; chr_(c,'mike',t,p)
    kitchen_(c,t,a,d,f,dof=True)
# ------------------------------------------------ out in the rain
def porch2(c,r):
    c.drawRect(skia.Rect.MakeLTRB(-400,-300,1500,1500),skia.Paint(Shader=lin((0,-300),(0,1400),['#3a3a9a','#6a5ac8','#b98ae0'])))
    for y in range(-300,1420,74): c.drawRect(skia.Rect.MakeLTRB(360,y,1500,y+74),pt(('#4fc3c8','#46b6bc')[(y//74)%2])); c.drawLine(360,y,1500,y,pt('#2a8088',1,StrokeWidth=6))
    L(c,360,-300,360,1420,30,'#ffffff',16); rr(c,590,470,440,560,14,'#ffffff',LN,15); q=skia.Path(); q.addRoundRect(skia.Rect.MakeXYWH(626,506,368,488),8,8); c.drawPath(q,skia.Paint(BlendMode=skia.BlendMode.kClear)); S(c,q,11); rr(c,566,1016,488,44,8,'#ffffff',LN,12); [ (c.drawCircle(620+i*78,1000,34,pt(LN)),c.drawCircle(620+i*78,1000,25,pt(('#ff5d73','#ffc21f','#ff7fae')[i%3]))) for i in range(6)] if False else None
    for x,h_ in ((-330,560),(-160,420),(20,500),(200,380)): c.drawRect(skia.Rect.MakeXYWH(x,1420-h_,170,h_),pt('#4a3fa0')); [c.drawRect(skia.Rect.MakeXYWH(x+22+i*50,1450-h_+j*70,26,36),pt('#ffd98a',.8 if (i+j+x//10)%3==0 else .15)) for i in range(3) for j in range(int(h_//70)-1)]
    L(c,90,1420,90,700,20,'#2a2a5a',12); z=hexs_([(40,700),(140,700),(120,610),(60,610)]); F(c,z,'#ffe9a8'); S(c,z,12); glow(c,90,680,520,'#ffe2a0',.7)
    c.drawRect(skia.Rect.MakeLTRB(-400,1420,1500,2200),skia.Paint(Shader=lin((0,1420),(0,2100),['#8a7ad0','#4a3f98']))); c.drawLine(-400,1420,1500,1420,pt(LN,1,StrokeWidth=11)); [c.drawOval(skia.Rect.MakeXYWH(x,y,w,w*.16),pt('#c9b8ff',.40)) for x,y,w in ((-60,1640,420),(520,1760,520),(120,1880,600),(700,1560,260))]
def rain(c,t):
    for q in range(120): u=(t*(2.2+q%5*.22)+q*.618)%1; x=(q*173)%1500-150-120*u; y=-120+2150*u; c.drawLine(x,y,x-16,y+(70+q%4*16),pt('#e6e2ff',.55,StrokeWidth=4+q%2))
    for q in range(26): u=(t*2.6+q*.37)%1; x=(q*211)%1300-100; y=1480+(q*97)%520; c.drawOval(skia.Rect.MakeXYWH(x-34*u,y-7*u,68*u,14*u),pt('#ffffff',.7*(1-u),Style=skia.Paint.kStroke_Style,StrokeWidth=5))
def wet(t): return seg(t,21.2,25)
def out_(c,t,a,d):
    c.save(); q=KT.OV[0]; cam(c,*q); wr=skia.Rect.MakeXYWH(620,500,380,500); c.save(); c.clipRect(wr); c.drawRect(wr,skia.Paint(Shader=lin((0,500),(0,1000),['#ffe9b0','#ffc27a']))); rr(c,640,540,110,80,4,'#ff9fb6',LN,8); L(c,900,470,900,560,7,LN); F(c,hexs_([(850,620),(950,620),(926,550),(874,550)]),'#ff5d73')
    if t<25.1: tw=6*math.sin(t*3.2); lp=dict(LB,x=720,y=1240,sc=.52,th='yellow',eye=0 if int(t*1.6)%3 else .5,mouth='smile',px=.7,hr=tw,armR=(720,760),bendR=-1); chr_(c,'linda',t,lp,feet=False); goo(c,890,1190,.86,t,dict(eye=.6,px=-.6,tilt=tw,tie=1,sq=1+.05*abs(math.sin(t*3.2)),arms=[(-1,(790,930+10*math.sin(t*3.2)),-20,1)]))
    else:
        gp=act(t,[(25.1,dict(px=-.7,py=.4,eye=1,brow=10,mouth='sad')),(26.95,dict(px=.0,py=0)),(28.7,dict(px=-.6,py=.4))],dict(eye=1,px=-.7,py=.4,brow=10,ba=0,mouth='sad',sq=1,tie=1)); lp=act(t,[(25.1,dict(eye=.6,px=-.6)),(26.9,dict(px=-.7,eye=.45,brow=4)),(28.7,dict(eye=.36,mouth='smile',px=-.7))],dict(LB,x=920,y=1250,sc=.54,th='yellow',flip=False,armL=(400,980),armR=(640,860),handR=lambda c:(L(c,0,0,0,-40,8,LN),c.drawOval(skia.Rect.MakeXYWH(-26,-92,52,60),pt('#ffffff',.9)),c.drawOval(skia.Rect.MakeXYWH(-20,-72,40,38),pt('#c2255c'))),bendR=1)); chr_(c,'linda',t,lp,feet=False); goo(c,728,1175,.90,t,gp)
    c.drawPath(hexs_([(640,1000),(760,500),(820,500),(700,1000)]),pt('#ffffff',.25)); c.restore(); im,b,r=Lo.st('porch2_'); c.drawImageRect(im,r,LQ); c.drawPath(hexs_([(626,1060),(994,1060),(1080,1760),(420,1760)]),skia.Paint(Shader=lin((0,1060),(0,1760),[('#ffdf9a',.45),('#ffdf9a',0)]),AntiAlias=True))
    p=act(t,[(21.0,dict(eye=1,px=.6,brow=40,mouth='open')),(21.9,dict(eye=.8,mouth='worry',brow=26,brow_a=-12,px=.8)),(23.9,dict(eye=.45,px=.1,brow=8,brow_a=-10,mouth='flat')),(25.3,dict(px=.8,eye=.7)),(28.75,dict(px=.0,eye=.45,brow=0)),(29.5,dict(px=.3,py=-.8,eye=.9,brow=30))],dict(MB,x=300,y=1720,sc=.86,armL=(400,1000),armR=(640,1010),hair=0))
    p['hy']=p['hy']+8*wet(t); g=dict(skin=mixc('#f7ede8','#cfe0f7',wet(t))); p['who']=g
    if t>28.7:
        def sprout(c,t):
            k=bk(seg(t,28.85,29.35),1.6); goob(c,640,190,170*k+8,150*k+6,t,dict(wob=.07,junk=0)); k>.5 and gface(c,640,190-88*k,.42*k,t,dict(eye=ez(seg(t,29.45,29.6)),px=0,mouth='o'),spk='none')
        p['over_']=sprout
    p=chr_(c,'mike',t,p); suitcase(c,520,1740,.8,cc='#e8622a'); hx,hy_=wpt(p,(500,250)); [ (lambda u,x:c.drawCircle(x,hy_+30+500*u*u,7,pt('#cfe0ff',1-u)))((t*1.4+q*.21)%1,hx-120+q*58) for q in range(5)]; [ (lambda u:c.drawOval(skia.Rect.MakeXYWH(hx-150+q*70-20*u,hy_-10-30*u,40*u,14*u),pt('#ffffff',.8*(1-u),Style=skia.Paint.kStroke_Style,StrokeWidth=5)))((t*3+q*.3)%1) for q in range(4)]
    rain(c,t); c.restore()
def fin(c,t,a,d): out_(c,t,a,d); title(c,a-.55,'HOW LONG IS YOURS','SOAKING?',1560,104,190)
def slamd(c,t,a,d):
    c.drawPaint(pt('#4fc3c8')); [c.drawLine(0,y,1080,y,pt('#2a8088',1,StrokeWidth=8)) for y in range(0,1920,92)]; k=1-ez(seg(a,.0,.14)); rr(c,150,180,780,1700,20,'#ffffff',LN,22); c.drawRect(skia.Rect.MakeXYWH(200,230,680,1690),pt('#ffdf9a')); w=680*(1-.8*k); rr(c,200,230,w,1700,10,'#ff5d73',LN,18); [rr(c,200+w*.12,330+q*520,w*.76,420,14,'#ff7f90',LN,12) for q in range(3)]; c.drawCircle(200+w*.88,1130,34,pt(LN)); c.drawCircle(200+w*.88,1130,23,pt('#ffd15c')); rain(c,t)
def R(x,y,z,r=0,sy=900): return (x,y+(960-sy)/z,z,r)
w_=lambda f,*k,**q:(lambda c,t,a,d:f(c,t,a,d,*k,**q))
EDL_=[
(0,'n1',R(850,1040,2.3,-5,900),R(850,1035,2.45,-4,900),'s','',1500),
(0.55,'n1',R(380,1020,1.75,4,900),R(380,1010,1.85,3,900),'s','zoom',1500),
(1.10,'n1',R(540,1085,1.12,0,900),R(540,1085,1.20,0,900),'s','cut',1500),
(1.60,'co',R(1500,1130,1.35,0,860),R(1490,1130,1.45,0,860),'s','whipl',1480),
(2.15,'co',R(1500,1000,2.05,6,860),R(1495,1000,2.15,5,860),'s','cut',1480),
(2.60,'lap',R(720,860,1.75,0,960),R(720,880,2.0,0,960),'s','zoom',1500),
(3.95,'n2',R(850,1030,2.25,5,900),R(850,1025,2.4,4,900),'s','cut',1500),
(4.50,'n2',R(400,1040,1.7,-5,900),R(400,1030,1.8,-4,900),'s','zoom',1500),
(5.05,'n2',R(540,1085,1.16,0,900),R(540,1085,1.22,0,900),'s','cut',1500),
(5.48,'co',R(1500,1020,1.95,-6,860),R(1495,1020,2.05,-5,860),'s','whipl',1480),
(5.98,'co',R(1490,1150,1.28,3,860),R(1490,1145,1.34,2,860),'s','cut',1480),
(6.40,'lap',R(720,860,1.80,0,960),R(720,870,1.95,0,960),'s','zoom',1500),
(7.45,'n3',R(700,1020,1.95,-4,900),R(700,1015,2.08,-3,900),'s','cut',1500),
(8.05,'n3',R(420,1040,1.6,4,900),R(420,1030,1.72,3,900),'s','zoom',1500),
(8.98,'co',R(1500,1130,1.35,2,860),R(1495,1130,1.42,1,860),'s','whipl',1480),
(9.75,'co',R(1425,1000,2.0,-7,860),R(1425,1000,2.12,-5,860),'s','zoom',1480),
(10.70,'lap',R(720,860,1.80,0,960),R(720,900,1.4,0,960),'s','zoom',1500),
(11.85,'br',R(1500,1310,1.0,0,900),R(1490,1310,1.08,0,900),'s','cut',1560),
(13.02,'br',R(1700,1150,1.55,-3,820),R(1690,1150,1.75,1,820),'e','cut',1480),
(14.96,'br',R(1290,1270,1.75,0,860),R(1290,1265,1.95,-1,860),'s','cut',1480),
(16.25,'gu',R(790,1060,1.45,0,820),R(785,1060,1.55,0,820),'s','cut',1500),
(17.02,'wa',R(640,1090,1.0,0,900),R(600,1100,1.06,0,900),'s','whipr',1560),
(19.55,'mo',R(1500,1120,1.45,-3,840),R(1500,1115,1.62,2,840),'e','cut',1480),
(20.55,'wa',R(520,1100,1.15,0,860),R(500,1100,1.24,1,860),'s','cut',1540),
(22.50,'re',R(1500,1130,1.45,0,860),R(1490,1125,1.75,0,860),'s','cut',1480),
(23.20,'sl',None,None,'s','cut',1500),
(23.60,'ou',R(540,1130,1.0,0,900),R(540,1130,1.08,0,900),'s','cut',1560),
(24.75,'ou',R(320,1010,1.5,-1,800),R(320,1010,1.62,0,800),'s','cut',1480),
(25.90,'ou',R(800,850,1.9,1,820),R(800,850,2.08,0,820),'s','whipr',1480),
(29.70,'fin',R(400,1080,1.12,0,960),R(400,1080,1.22,0,960),'s','cut',1480)]
film('soak',EDL_,dict(n1=w_(nagd,.0),n2=w_(nagd,4.42),n3=w_(nagd,8.06),co=couch,lap=lapse,br=breakfast,gu=guilty_,mo=moldy,wa=wash,re=relief,sl=slamd,ou=out_,fin=fin),{'pan.','soaking.','hair!','blinked.','me.','Dad!','dad!','Mom','said.','dishes!','mold!','job.','okay'},shk=dict(sl=lambda t,a:imp(t,21.14,40),br=lambda t,a:imp(t,14.04,14),mo=lambda t,a:7*max(0,1-a/.5),n3=lambda t,a:2.0*(t<9)),fast=[(2.6,3.95,3),(6.4,7.45,3),(17.02,18.3,3)],capend={'pan.':1.60,'job.':22.5},wp=o_)
Lo.SETS['kit2_']=surf(kit2,2800,2750,1.25,500,200); Lo.SETS['porch2_']=surf(porch2,1900,2500,1.3,400,300)
if __name__=='__main__': KT.main()
