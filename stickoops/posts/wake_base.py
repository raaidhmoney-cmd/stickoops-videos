import sys,math
ARGV2=sys.argv[:]
exec(open('/home/claude/joke/joke.py').read().split("if __name__=='__main__':")[0])
J='/home/claude/wake/'
TB,TC,BOOM,TD,TL,TO,TE,DUR=2.2,4.2,5.15,6.9,7.15,8.65,9.15,10.9
rnd=np.random.default_rng(11)
HEAD=(WX+4,WY-128)
# ---------- broken wall, painted into the brick plate
PLATE=BG
def plate_with(crater,man_):
    s=skia.Surface(PLATE.width(),PLATE.height()); c=s.getCanvas(); c.drawImage(PLATE,0,0); c.scale(2,2)
    r=np.random.default_rng(5)
    def chunk(x,y,a,w=20,h=11):
        c.save(); c.translate(x,y); c.rotate(a); q=skia.Rect.MakeLTRB(-w/2,-h/2,w/2,h/2)
        c.drawRect(q.makeOffset(3,4),P((20,10,8),150)); c.drawRect(q,P((int(r.uniform(105,165)),int(r.uniform(52,78)),42))); c.drawRect(q,S((45,22,16),2)); c.restore()
    if crater:
        cx,cy=580,1495
        pts=[(cx+math.cos(a)*r.uniform(46,72),cy+math.sin(a)*r.uniform(32,52)) for a in np.linspace(0,2*math.pi,17)[:-1]]
        p=skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; p.close()
        c.drawPath(p,S((168,120,96),12)); c.drawPath(p,P((24,14,12)))
        for q in pts[::2]:
            dx,dy=q[0]-cx,q[1]-cy; c.drawLine(q[0],q[1],q[0]+dx*.9+r.uniform(-9,9),q[1]+dy*.7,S((22,12,10),3))
        for i in range(16): chunk(cx+r.uniform(-95,95),cy+r.uniform(50,72) if i<9 else cy+r.uniform(-65,60),r.uniform(0,180),16,9)
    if man_:
        def body(col,extra):
            pt=S(col,1); pt.setStrokeCap(skia.Paint.kRound_Cap); pt.setStrokeJoin(skia.Paint.kRound_Join)
            def L(a,b,w): pt.setStrokeWidth(w+extra); c.drawLine(*a,*b,pt)
            c.drawCircle(588,1150,52+extra/2,P(col))
            L((588,1215),(588,1285),92); L((565,1215),(505,1180),40); L((505,1180),(488,1135),36)
            L((612,1215),(672,1195),40); L((672,1195),(690,1240),36)
            L((570,1290),(522,1345),46); L((522,1345),(520,1405),42); L((606,1290),(656,1335),46); L((656,1335),(690,1380),42)
        body((178,132,108),18); body((44,20,14),8); body((12,8,10),0)
        for i in range(46):
            x,y=(588+r.uniform(-130,130),1410+r.uniform(-4,14)) if i<20 else (588+r.uniform(-125,125),r.uniform(1090,1400))
            if i<20 or not (505<x<672 and 1100<y<1390): chunk(x,y,r.uniform(0,180),r.uniform(10,22),r.uniform(7,12))
    return s.makeImageSnapshot()
PL={0:PLATE,1:plate_with(True,False),2:plate_with(True,True)}
# ---------- husband / wife
def hus(t,nocap=False):
    soot=1 if t>=BOOM else 0
    breathe=math.sin(t*3.6)
    if t<TB: kw=dict(eye=.02,brow=8,mouth='smile' if breathe<0 else 'open',hr=7+3*breathe+jolt(t,.05,4)+jolt(t,1.05,4))
    elif t<TC: kw=dict(eye=.02,brow=12 if t<2.75 else 22,mouth='flat' if t<3.0 else 'smile',hr=jolt(t,2.72,14)+jolt(t,3.42,-14)+6*sm((t-3.7)/.4))
    elif t<TL: kw=dict(eye=.02,brow=10,mouth='open' if breathe>0 else 'smile',hr=6+3*breathe+jolt(t,BOOM,12))
    elif t<TO: kw=dict(eye=.02,brow=12,mouth='smile',hr=6+2*breathe)
    else: kw=dict(eye=.98,brow=-30 if t<TO+.15 else 30,mouth='grit' if t<TO+.28 else 'open',hr=jolt(t,TO,18),px=-.8,sweat=1)
    return man(PJ,None if nocap else lambda c: scap(c,24*math.sin(t*3)+ (jolt(t,BOOM,60))),(110,66,36),soot=soot,**kw)
def wife(t):
    if t<TE: kw=dict(eye=blink(t,2.3,.55),brow=12,mouth='talk' if (t>TL and t<TL+1.2 and int(t*11)%2) else 'smile',hr=12*sm((t-TD-.1)/.25),py=.2)
    else: kw=dict(eye=blink(t,9.9,.5) if t<10.35 else .55,brow=0,mouth='flat',hr=-4*sm((t-TE)/.2),py=0)
    def f(cv):
        p=dict(eye=.5,py=0,brow=0,brow_a=0,mouth='smile',blush=.6,hr=0,lean=0); p.update(kw)
        Lo.put(cv,lambda v_,pp,tt: rig.linda(v_,pp,tt,TH=dict(rig.TH_L,lid=rig.TH_L.get('skin','#f5d5c0'))),Lo.LP(**p),t,345,1318,.43,False)
    return f
# ---------- hand props (her arm reaches in from the window edge)
def arm(c,a,b):
    p=skia.Path(); p.moveTo(*a); p.quadTo((a[0]+b[0])/2,max(a[1],b[1])+26,*b)
    for col,wd in ((INK,27),((190,70,62),18)):
        pt=S(col,wd); pt.setStrokeCap(skia.Paint.kRound_Cap); c.drawPath(p,pt)
def fist(c,x,y,r=15): c.drawCircle(x,y,r,P((246,214,190))); c.drawCircle(x,y,r,S(INK,5))
def bell(c,t):
    ang=34*math.sin(t*26); hx,hy=WX-100,WY-150
    arm(c,(WX-156,WY-50),(hx,hy))
    c.save(); c.translate(hx,hy); c.rotate(ang)
    p=skia.Path(); p.moveTo(-9,10); p.cubicTo(-10,34,-34,52,-38,76); p.lineTo(38,76); p.cubicTo(34,52,10,34,9,10); p.close()
    c.drawCircle(-math.sin(t*26)*12,84,10,P((60,40,20))); c.drawPath(p,P((226,170,52))); c.drawPath(p,S(INK,6)); c.drawLine(-20,56,-14,40,S((255,232,160),6))
    c.drawRect(skia.Rect.MakeLTRB(-6,-20,6,12),P((110,66,34))); c.drawRect(skia.Rect.MakeLTRB(-6,-20,6,12),S(INK,4))
    c.restore(); fist(c,hx,hy-2)
def rings(c,t,x,y):
    for k in range(3):
        u=(t*2.6+k/3)%1; a=int(255*(1-u))
        for sd in (1,-1):
            r=34+u*62
            p=skia.Path(); p.addArc(skia.Rect.MakeLTRB(x-r,y-r,x+r,y+r),(-38 if sd>0 else 142),76)
            c.drawPath(p,S(INK,10,a)); c.drawPath(p,S((255,232,110),5,a))
def cymbals(c,t):
    def gap():
        for hit in (2.72,3.42):
            if hit-.3<=t<hit: return lerp(122,66,((t-hit+.3)/.3)**3)
            if hit<=t<hit+.35: return lerp(66,122,sm((t-hit)/.35))
        return 122
    g=gap()
    for sd in (-1,1):
        x,y=HEAD[0]+sd*g,HEAD[1]+6
        arm(c,(x+sd*80,WY-20),(x+sd*22,y+6))
        r=skia.Rect.MakeLTRB(x-15,y-56,x+15,y+56); c.drawOval(r,P((232,178,58))); c.drawOval(r,S(INK,6))
        c.drawOval(skia.Rect.MakeLTRB(x-6,y-22,x+6,y+22),P((255,222,120))); fist(c,x+sd*20,y+4)
    for hit in (2.72,3.42):
        spark(c,t,hit,HEAD[0],HEAD[1]-66,52); spark(c,t,hit,HEAD[0],HEAD[1]+66,44)
def cannon(c,t):
    rec=28*math.exp(-(t-BOOM)*6) if t>=BOOM else 0
    mx,my=430,1490   # muzzle side
    bx,by=662,1672
    ux,uy=(mx-bx),(my-by); L=math.hypot(ux,uy); ux/=L; uy/=L
    c.drawOval(skia.Rect.MakeLTRB(bx-130,1735,bx+110,1775),P((10,8,12),110))
    c.save(); c.translate(bx-ux*rec,by-uy*rec); c.rotate(math.degrees(math.atan2(uy,ux)))
    p=skia.Path(); p.moveTo(-70,-56); p.lineTo(210,-40); p.lineTo(210,40); p.lineTo(-70,56); p.quadTo(-112,0,-70,-56); p.close()
    c.drawPath(p,P((62,66,80))); c.drawPath(p,S(INK,9)); c.drawLine(-50,-30,190,-22,S((136,146,168),10))
    r=skia.Rect.MakeLTRB(200,-50,232,50); c.drawRoundRect(r,8,8,P((78,82,98))); c.drawRoundRect(r,8,8,S(INK,8))
    for x in (0,110): c.drawLine(x,-52+x*.06,x,52-x*.06,S(INK,11))
    c.drawCircle(-108,0,16,P((62,66,80))); c.drawCircle(-108,0,16,S(INK,7)); c.restore()
    wx,wy=bx+4,by+40
    c.drawCircle(wx,wy,68,P((116,72,40))); c.drawCircle(wx,wy,68,S(INK,11)); c.drawCircle(wx,wy,46,P((70,44,28)))
    for k in range(8):
        a=k*math.pi/4; c.drawLine(wx,wy,wx+math.cos(a)*50,wy+math.sin(a)*50,S((150,98,54),11))
    c.drawCircle(wx,wy,16,P((62,66,80))); c.drawCircle(wx,wy,16,S(INK,7))
    if t<BOOM:                                   # burning fuse
        u=cl((t-TC)/(BOOM-TC)); fx0,fy0=bx-40,by-58
        tip=(fx0+70*(1-u),fy0-80*(1-u))
        p=skia.Path(); p.moveTo(fx0,fy0); p.quadTo(fx0+50*(1-u),fy0-26*(1-u),*tip); c.drawPath(p,S(INK,11)); c.drawPath(p,S((214,190,140),5))
        for k in range(9):
            a=k*.7+t*23; rr=14+14*((k*37+int(t*30))%3)/2
            c.drawLine(tip[0],tip[1],tip[0]+math.cos(a)*rr,tip[1]+math.sin(a)*rr,S((255,206,70),5))
        c.drawCircle(*tip,9,P((255,250,210)))
    return (bx+ux*240,by+uy*240)
def puff(c,x,y,r,a):
    c.drawCircle(x,y,r,P((196,188,182),a)); c.drawCircle(x-r*.28,y-r*.3,r*.55,P((232,226,218),a))
def blast(c,t,muz):
    d=t-BOOM
    if d<0: return
    if d<.1:
        for col,R in (((255,140,30),190),((255,212,60),125),((255,250,220),68)):
            R*=1-d*3.5; p=skia.Path()
            for k in range(24):
                a=k*math.pi/12+.1; q=R*(1 if k%2==0 else .5); pt=(muz[0]+math.cos(a)*q,muz[1]+math.sin(a)*q)
                p.moveTo(*pt) if k==0 else p.lineTo(*pt)
            p.close(); c.drawPath(p,P(col,245))
    r=np.random.default_rng(3)
    for i in range(34):
        ang=r.uniform(0,6.28); sp=r.uniform(60,300); x0,y0=(muz if i%3==0 else (WX+30,WY-70))
        g=1-math.exp(-d*5); life=r.uniform(.6,1.15)
        a=int(245*cl((life-d)/.45))
        if a>0: puff(c,x0+math.cos(ang)*sp*g*.75,y0+math.sin(ang)*sp*g*.6-d*50,r.uniform(28,62)*(.5+g*.7),a)
    for i in range(14):
        vx,vy=r.uniform(-260,330),r.uniform(-520,-90)
        x,y=580+vx*d,1490+vy*d+900*d*d
        if y<1760:
            c.save(); c.translate(x,y); c.rotate(d*r.uniform(-600,600)); q=skia.Rect.MakeLTRB(-11,-6,11,6)
            c.drawRect(q,P((140,66,46))); c.drawRect(q,S(INK,3)); c.restore()
def wisps(c,t):
    if t<BOOM+.5 or t>TE: return
    for k in range(3):
        u=(t*.9+k/3)%1; x=HEAD[0]-34+k*34+10*math.sin(t*5+k); y=HEAD[1]-92-u*66
        puff(c,x,y,7+u*13,int(170*math.sin(math.pi*u)))
def phone(c,t):
    k=back((t-TL-.05)/.25)
    if k<=0 or t>=TE+2: return
    x,y=WX+2,lerp(WY+60,WY-34,min(1,k))
    arm(c,(WX-120,WY-2),(x-14,y+26))
    c.save(); c.translate(x,y); c.scale(.74,.74); c.rotate(-8)
    r=skia.Rect.MakeLTRB(-31,-52,31,52); c.drawRoundRect(r,11,11,P((28,30,44))); c.drawRoundRect(r,11,11,S(INK,6))
    c.drawRoundRect(r.makeInset(6,9),6,6,P((226,236,255)))
    s=1+.14*math.sin(t*10)
    c.scale(s,s); h=skia.Path(); h.moveTo(0,20); h.cubicTo(-34,-6,-16,-32,0,-12); h.cubicTo(16,-32,34,-6,0,20); h.close(); c.drawPath(h,P((236,54,92))); c.drawPath(h,S(INK,4))
    c.restore(); fist(c,x-15,y+27,13)
def cap_fall(c,t):
    d=t-TE-.06
    if d<0: return
    u=cl(d/1.15)
    c.save(); c.translate(WX+95+34*math.sin(d*6)*(1-u*.5),lerp(WY-190,WY+330,u*u*.55+u*.45)); c.rotate(28*math.sin(d*7)*(1-u)+10); c.scale(.17,.17); c.translate(-577,-190); scap(c,0); c.restore()
def dust(c,t):
    d=t-TE-.02
    if not 0<=d<1.1: return
    r=np.random.default_rng(9)
    for i in range(20):
        a=r.uniform(0,6.28); sp=r.uniform(50,170); g=1-math.exp(-d*5)
        al=int(150*cl((1.0-d)/.5))
        if al>0: puff(c,588+math.cos(a)*(60+sp*g*.6),1270+math.sin(a)*(90+sp*g*.6),r.uniform(16,36)*(.5+g*.6),al)
def shot(t): return 'A' if t<TB else 'C' if t<TC else 'F' if t<TD else 'G' if t<TE else 'H'
def stage2(c,t):
    c.drawImageRect(BG,skia.Rect.MakeWH(1080,1920),CUB)
    s=shot(t)
    if s=='A':
        inside(c,W0,[(hus(t),0,1,.62)]); bell(c,t); rings(c,t,WX-100,WY-112); zz(c,WX+62,WY-180,t,.9)
    elif s=='C':
        inside(c,W0,[(hus(t),0,1,.62)]); cymbals(c,t)
        if t>3.55: zz(c,WX+62,WY-180,t,.9)
    elif s=='F':
        inside(c,W0,[(hus(t),0,1,.62)])
        wisps(c,t)
        muz=cannon(c,t); blast(c,t,muz)
        if t>BOOM+.85: zz(c,WX+66,WY-185,t,1.0)
    elif s=='G':
        r=back((t-TD-.05)/.28)
        inside(c,W0,[(hus(t),53,1,.40)])
        if r>0: inside(c,W0,[(wife(t),-38,r,.40)])
        wisps(c,t); phone(c,t)
        if t<TO: zz(c,WX+76,WY-178,t,.8)
    else:
        d=t-TE
        if d<.16:                                  # he shoots sideways through the wall
            u=d/.16; s_=.40
            c.saveLayer(None,skia.Paint(ColorFilter=skia.ColorFilters.Blend(skia.Color(236,180,140),skia.BlendMode.kModulate)))
            c.translate(lerp(0,250,u*u),0); c.translate(WX+53,WY); c.scale(s_,s_); c.translate(-345,-1318); hus(t,True)(c); c.restore()
            for k in range(4):
                y=WY-128+k*34; x1=WX+10+u*250; c.drawLine(x1-70-(k%2)*30,y,x1-6,y,S((255,255,255),4,150))
        inside(c,W0,[(wife(t),-20,1,.48)])
        dust(c,t); cap_fall(c,t)
def camh(t):
    s=shot(t)
    if s=='A': u=sm(t/TB); cx,cy,h=WX-8,WY-92,lerp(700,640,u)
    elif s=='C': u=sm((t-TB)/(TC-TB)); cx,cy,h=WX,WY-104,lerp(780,700,u)
    elif s=='F':
        u=sm((t-BOOM-.75)/.7); cx,cy,h=lerp(455,WX+6,u),lerp(1450,WY-100,u),lerp(1180,700,u)
    elif s=='G':
        u=sm((t-TD)/(TO-TD)); k=sm((t-TO)/.14); cx,cy,h=WX+4,WY-90,lerp(lerp(700,640,u),590,k)
    else: u=sm((t-TE)/.5); cx,cy,h=lerp(WX+60,468,u),lerp(WY-90,WY-75,u),lerp(660,900,u)
    for hit,amp in ((2.72,12),(3.42,12),(BOOM,34),(TE+.1,22)):
        d=t-hit
        if 0<=d<.5: cx+=amp*math.exp(-d*9)*math.sin(d*70); cy+=amp*.8*math.exp(-d*9)*math.cos(d*61)
    w=h*9/16; cx=min(1080-w/2,max(w/2,cx)); cy=min(1920-h/2,max(h/2,cy))
    return cx-w/2,cy-h/2,1920/h
CAPS=[(TL,TE,'I CHECKED YOUR PHONE.')]
_full=full
def full(t):
    global BG
    BG=PL[0 if t<BOOM else 1 if t<TE+.08 else 2]
    return _full(t)
if __name__=='__main__':
    if ARGV2[1]=='stills':
        ims=[cv2.resize(full(float(t)),(360,640),interpolation=cv2.INTER_AREA) for t in ARGV2[2:]]
        while len(ims)%4: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite(J+'st.png',np.vstack([np.hstack(ims[i:i+4]) for i in range(0,len(ims),4)]))
    else:
        a,b=int(ARGV2[2]),int(ARGV2[3])
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','60','-i','-','-c:v','libx264','-crf','17','-pix_fmt','yuv420p',J+f'p{a:04d}.mp4'],stdin=subprocess.PIPE)
        for i in range(a,min(b,int(DUR*60))): p.stdin.write(full(i/60).tobytes())
        p.stdin.close(); p.wait()
