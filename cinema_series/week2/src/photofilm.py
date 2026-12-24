"""ONE MORE PHOTO: the whole film is what the phone sees"""
from act import *
LT.update(side=1,warm_='#ffd28a',dark='#5a1a5a',a=.34)
def savanna(c,r):
    c.drawRect(skia.Rect.MakeLTRB(-700,-400,1800,1420),skia.Paint(Shader=lin((0,-400),(0,1300),['#ff7a59','#ff9f5a','#ffc96b','#ffe9a8']))); c.drawCircle(860,900,170,pt('#fff6c8')); glow(c,860,900,900,'#fff0b0',.9)
    for x,y,s in ((-200,120,1.3),(620,-120,1.0),(1250,260,1.2)): [c.drawOval(skia.Rect.MakeXYWH(x+dx*s-120*s,y+dy*s-22*s,240*s,44*s),pt('#ffe9d2',.75)) for dx,dy in ((0,0),(120,18),(-90,22))]
    F(c,cub([(-700,1010),(-400,860),(-200,900),(100,980),(400,1040),(700,900),(1000,960),(1300,1010),(1600,900),(1800,960),(1800,1300),(-700,1300),(-700,1010)],True),'#e07a5a'); F(c,cub([(-700,1100),(-300,1010),(0,1060),(300,1100),(700,1130),(1000,1040),(1300,1080),(1600,1110),(1700,1080),(1800,1090),(1800,1400),(-700,1400),(-700,1100)],True),'#c95f52')
    def tree(x,y,s,cc='#5a2a4a'): c.save(); c.translate(x,y); c.scale(s,s); S(c,cub([(0,0),(-10,-160),(20,-240),(-50,-330)]),30,cc); S(c,cub([(6,-190),(40,-260),(80,-290),(120,-330)]),20,cc); [c.drawOval(skia.Rect.MakeXYWH(a,b,w,h),pt(cc)) for a,b,w,h in ((-230,-400,330,90),(-60,-440,340,100),(60,-380,220,70))]; c.restore()
    tree(-380,1150,1.1); tree(1350,1170,1.4); tree(250,1110,.5)
    for x,s in ((1040,.55),(1130,.45)): c.save(); c.translate(x,1120); c.scale(s,s); z='#7a3a52'; S(c,cub([(0,0),(0,-120),(10,-200),(30,-300)]),26,z); S(c,quad((30,-300),(60,-310),(84,-290)),30,z); c.drawOval(skia.Rect.MakeXYWH(-120,-170,150,70),pt(z)); [L(c,q,-120,q,0,13,z) for q in (-100,-70,-16,10)]; c.restore()
    c.drawRect(skia.Rect.MakeLTRB(-700,1300,1800,2600),skia.Paint(Shader=lin((0,1300),(0,2300),['#e8a83e','#c9822e','#a8602a']))); c.drawLine(-700,1300,1800,1300,pt('#7a3a22',.8,StrokeWidth=7))
    for q in range(150): x,y=r.uniform(-700,1800),r.uniform(1310,2500); h=20+(y-1300)*.06; [S(c,quad((x+k*7,y),(x+k*10,y-h*.6),(x+k*17,y-h)),4+(y-1300)*.004,('#f6cf6a','#8a5a22')[q%2]) for k in (-1,0,1)]
def jeep(c,x,y,s,t,who=True):
    c.save(); c.translate(x,y+4*math.sin(t*30)); c.scale(s,s); c.drawOval(skia.Rect.MakeXYWH(-330,-30,680,60),blur(pt('#3a1a1a',.5),10)); z=hexs_([(-300,-220),(-280,-90),(300,-90),(310,-210),(120,-230),(100,-250),(-300,-250)]); F(c,z,'#4f9a4a'); S(c,z,15); rr(c,-306,-130,620,44,10,'#3a7a3a',LN,12); [L(c,q,-250,q,-470,14,'#2a2a2a',6) for q in (-280,90)]; rr(c,-310,-500,430,40,14,'#fff0c8',LN,13); [ (c.drawCircle(q,-60,74,pt(LN)),c.drawCircle(q,-60,38,pt('#c9d3dd'))) for q in (-190,200)]; c.restore()
def mane(c,t,sw=0):
    for lay,(R_,n,cc) in enumerate(((330,26,'#8a3a1a'),(285,24,'#b8531f'),(236,22,'#d9772a'))):
        z=skia.Path()
        for q in range(n+1):
            a=q/n*2*math.pi; k=1+.10*math.sin(a*5+t*3+lay)+.04*math.sin(t*5+q); o=(560+(R_*k)*math.cos(a)+sw*(1-lay*.25)*(.5+.5*math.sin(a)),470+(R_*1.10*k)*math.sin(a)); b=q-.5; ab=b/n*2*math.pi; i=(560+R_*.84*math.cos(ab),470+R_*.92*math.sin(ab)); (z.moveTo(*o) if q==0 else z.quadTo(i[0],i[1],o[0],o[1]))
        z.close(); F(c,z,cc); S(c,z,14)
def lionR(c,p,t):
    m=p.get('mane',1); fur=p.get('fur','#f2b04a'); dk='#c9822e'; c.save(); c.translate(500,1365); c.scale(1/math.sqrt(p['sq']),p['sq']); c.translate(-500,-1365)
    S(c,cub([(420,1120),(250,1140),(190,1010),(250+20*math.sin(t*3),900)]),30); S(c,cub([(420,1120),(250,1140),(190,1010),(250+20*math.sin(t*3),900)]),16,fur); c.drawCircle(250+20*math.sin(t*3),890,36,pt(LN)); c.drawCircle(250+20*math.sin(t*3),890,26,pt('#8a3a1a'))
    for x in (440,600): S(c,quad((x,1120),(x-6,1240),(x,1340)),62); S(c,quad((x,1120),(x-6,1240),(x,1340)),38,fur); c.drawOval(skia.Rect.MakeXYWH(x-44,1318,110,52),pt(LN)); c.drawOval(skia.Rect.MakeXYWH(x-34,1328,90,32),pt('#ffd98f'))
    b=cub([(430,760),(370,860),(360,1000),(380,1130),(420,1190),(620,1190),(660,1130),(690,1000),(670,860),(610,760)],False); b.close(); F(c,b,fur); c.save(); c.clipPath(b,skia.ClipOp.kIntersect,True); c.drawOval(skia.Rect.MakeXYWH(430,850,190,330),pt('#ffe2a0')); c.restore(); S(c,b,15)
    def arm(a,h,bn,hd):
        z=quad(a,((a[0]+h[0])/2+bn*60,(a[1]+h[1])/2+40),h); S(c,z,58); S(c,z,36,fur); c.save(); c.translate(*h); c.drawCircle(0,0,42,pt(LN)); c.drawCircle(0,0,31,pt('#ffd98f')); [S(c,quad((-14+q*14,8),(-14+q*14,18),(-13+q*14,24)),6) for q in range(3)]; callable(hd) and hd(c); c.restore()
    arm((630,850),p['armR'],1,p.get('handR')); 
    c.save(); c.translate(540+p['hx'],760+p['hy']); c.rotate(p['hr']); c.translate(-540,-760); m and mane(c,t,p.get('wind',0))
    for sx in (-1,1): c.drawCircle(560+sx*190,250,62,pt(LN)); c.drawCircle(560+sx*190,250,48,pt(fur)); c.drawCircle(560+sx*190,254,27,pt('#8a3a1a'))
    h=cub([(560,190),(420,190),(330,300),(330,450),(330,600),(400,700),(560,720),(720,700),(790,600),(790,450),(790,300),(700,190),(560,190)],True); c.drawPath(h,skia.Paint(Shader=rad((600,380),420,[fur,fur,dk],[0,.6,1]),AntiAlias=True)); S(c,h,15)
    if not m: z=cub([(480,196),(500,120),(560,80),(600,130),(640,90),(660,150),(640,196)],False); F(c,z,p.get('bowc','#ff5d8f')); S(c,z,11)
    mz=cub([(560,500),(460,490),(410,560),(440,640),(480,690),(640,690),(680,640),(710,560),(660,490),(560,500)],True); F(c,mz,'#ffe9c0'); S(c,mz,11); e_=p['eye']
    for x in (470,652): eye(c,x,410,58,66,e_,p['px'],p['py'],fur,not m,15,('#c9822e' if m else '#b58cff'),(-1 if x<560 else 1)*p.get('brow_a',0)*.3)
    for x,s_ in ((470,1),(652,-1)): S(c,quad((x-52,316-p['brow']-s_*-p.get('brow_a',0)*.5),(x,296-p['brow']),(x+52,316-p['brow']-s_*p.get('brow_a',0)*.5)),13 if m else 9,'#7a3318')
    n=cub([(520,496),(560,470),(570,470),(610,496),(600,530),(575,546),(565,548),(550,546),(530,530),(520,496)],True); F(c,n,'#5a2a2a'); S(c,n,9); L(c,565,548,565,580,8,LN)
    g=p.get('talk',-1)
    if g>.07: o=skia.Path(); o.moveTo(478,590); o.quadTo(565,612,652,590); o.cubicTo(646,640+60*g,610,662+70*g,565,664+70*g); o.cubicTo(520,662+70*g,484,640+60*g,478,590); F(c,o,'#5d1620'); c.save(); c.clipPath(o,skia.ClipOp.kIntersect,True); c.drawOval(skia.Rect.MakeXYWH(515,630+34*g,100,70),pt('#e4646c')); [F(c,hexs_([(x-13,592),(x+13,592),(x,632)]),'#ffffff') for x in (510,620)]; c.restore(); S(c,o,10 if m else 13,LN if m else '#e8437a')
    elif m: S(c,cub([(476,588),(510,626),(550,620),(565,582),(580,620),(620,626),(664,580)]),10)
    else: z=cub([(500,600),(540,580),(565,592),(590,580),(630,600),(600,640),(530,640),(500,600)],True); F(c,z,'#e8437a'); S(c,z,8)
    [ (c.drawCircle(x+dx,y,5,pt('#8a3a1a')),S(c,quad((x+dx,y),(x+dx+s_*70,y-10),(x+dx+s_*110,y+q*12)),4,'#ffffff')) for x,s_ in ((470,-1),(655,1)) for q,(dx,y) in enumerate(((0,560),(6,584)))]
    c.restore(); arm((430,850),p['armL'],-1,p.get('handL'))
    if m: z=hexs_([(540,800),(456,764),(460,846)]); F(c,z,'#e3263e'); S(c,z,10); z=hexs_([(540,800),(624,764),(620,846)]); F(c,z,'#e3263e'); S(c,z,10); c.drawCircle(540,802,19,pt(LN)); c.drawCircle(540,802,11,pt('#ffc21f'))
    else: [ (c.drawCircle(450+q*23,790+22*math.sin(q/8*math.pi),14,pt(LN)),c.drawCircle(450+q*23,790+22*math.sin(q/8*math.pi),9,pt('#ffffff'))) for q in range(9)]
    c.restore()
LIB=dict(eye=.6,px=0,py=0,brow=0,brow_a=0,hr=0,hx=0,hy=0,sq=1,armL=(400,1080),armR=(680,1080),mane=1,x=540,y=1640,sc=.8,flip=False,lean=0,noblink=0,gest=0,over=0)
def cat(c,t,p,spk='lion',feet=True):
    p=dict(p); K=p.get('_K') or []; e=KT.env_(t,spk); p['talk']=e if e>.07 else -1
    for t0,A,d in hits(K):
        u=t-t0
        if A and 0<=u<.55: q=math.exp(-7*u)*math.cos(27*u); p['sq']*=1+.06*A*q; p['hy']-=16*A*q
    p['hy']-=12*max(0,e); p['hr']+=3*e*math.sin(t*6); fn=lambda c,p,t:lionR(c,p,t); fn.__name__='lionR'; lit(c,fn,p,t,p['x'],p['y'],p['sc'],p['flip'],feet=feet,**LT)
# ------------------------------------------------ what the lens sees
CL=dict(a=1.72,b=5.30,c=17.30)
def LP_(T): return act(T,[(0,dict(eye=.8,px=.0,mouth='grin',brow=20,armR=(720,560),handR='open',hr=-6)),(1.30,dict(armR=(640,820),bendR=-1,armL=(330,900),mouth='smile',eye=.55,hr=8)),(2.55,dict(eye=.9,brow=-6,brow_a=26,hr=0,mouth='lips',armL=(330,900))),(4.4,dict(eye=.55,brow=0,brow_a=0,mouth='smile',hr=-8,armR=(700,560),armL=(330,880))),(6.2,dict(eye=.95,brow=-6,brow_a=26,mouth='lips',hr=0,armR=(640,960))),(9.35,dict(eye=1,brow=-8,brow_a=30)),(10.35,dict(eye=.6,brow=6,brow_a=0,mouth='smile',hr=8,armR=(690,560))),(12.15,dict(eye=.95,brow=-2,brow_a=24,mouth='lips',px=-.1)),(13.3,dict(eye=.6,brow=10,brow_a=0,mouth='smile',hr=-7,armR=(720,560))),(14.6,dict(eye=1,brow=44,mouth='open',px=.1,hr=0,armR=(640,960))),(15.4,dict(eye=.7,brow=16,mouth='smile')),(16.6,dict(eye=.42,px=.35,hr=11,mouth='smile',brow=6,armR=(612,690),armL=(330,900),blush=1.3)),(17.7,dict(eye=1,mouth='grin',brow=30,hr=0,px=.1))],dict(LB,x=520,y=1680,sc=.84,th='safari',bendR=-1,bendL=1,noblink=0))
def hat_(c,t): z=cub([(200,330),(300,250),(800,240),(900,310),(860,360),(700,330),(560,330),(420,330),(260,370),(200,330)],True); F(c,z,'#e8c98a'); S(c,z,13); z=cub([(330,270),(340,90),(760,80),(770,262),(640,290),(460,292),(330,270)],True); F(c,z,'#f2dba6'); S(c,z,13); S(c,quad((334,250),(550,286),(766,244)),26,'#a8602a')
def field(c,T,lin=True,wind=26):
    im,b,r=Lo.st('savanna_'); c.drawImageRect(im,r,LQ)
    # the lion is closer in every shot
    if T<2.6: s_,x,y=.16,1010,1330
    elif T<9.3: s_,x,y=.34,930,1400
    else: s_,x,y=.80,860,1610
    T<14.3 and jeep(c,-150,1420,.62,0)
    lp=act(T,[(0,dict(eye=.8,px=-.7)),(2.7,dict(eye=.5,brow=0,hr=4)),(9.4,dict(eye=.5,px=-.75,brow=4,hr=-6)),(12.2,dict(px=0,eye=.8,brow=20)),(12.9,dict(px=-.6,eye=.5,armL=(420,900))),(14.0,dict(px=0,eye=.45,hr=0,brow=0,armL=(300,700)))],dict(LIB,x=x,y=y,sc=s_,flip=False,wind=wind)); T<14.6 and cat(c,T,lp,'none')
    if lin: p=LP_(T); p['sway']=wind+20*math.sin(T*5); chr_(c,'linda',T,dict(p,over_=None))
    for q in range(18): u=(T*.25+q*.13)%1; c.drawCircle(-300+1900*u,1100+(q*83)%600+30*math.sin(T*2+q),4+q%3*2,pt('#fff0b0',.7*math.sin(math.pi*u)))
def shake(T,k=1): return (13*k*nz_(T*1.3,1)+5*k*nz_(T*4.1,2),13*k*nz_(T*1.1,3)+5*k*nz_(T*3.7,4),1.6*k*nz_(T*.9,5))
from kit import nz as nz_
def hold(c,T,k=1):
    q=KT.OV[0] or (540,960,1,0); dx,dy,dr=shake(T,k); cam(c,q[0]+dx,q[1]+dy,q[2],q[3]+dr)
def ui(c,T,mode=0,thumb=None):
    """the camera app"""
    c.save(); c.resetMatrix(); g=pt('#ffffff',.28,StrokeWidth=3); [c.drawLine(x,190,x,1560,g) for x in (360,720)]; [c.drawLine(0,y,1080,y,g) for y in (647,1104)]
    c.drawRect(skia.Rect.MakeXYWH(0,0,1080,150),pt('#0a0a12',.62)); c.drawRect(skia.Rect.MakeXYWH(0,1600,1080,320),pt('#0a0a12',.62)); bt=max(1,int(9-T*.28)); rr(c,920,58,96,46,10,None) if False else c.drawRoundRect(skia.Rect.MakeXYWH(920,58,96,46),10,10,pt('#ffffff',1,Style=skia.Paint.kStroke_Style,StrokeWidth=5)); c.drawRect(skia.Rect.MakeXYWH(927,65,82*bt/100+6,32),pt('#ff3b4e')); c.drawRect(skia.Rect.MakeXYWH(1018,72,8,18),pt('#ffffff')); text(c,'%d%%'%bt,850,98,40,'#ffffff'); F(c,hexs_([(76,50),(50,90),(72,90),(62,120),(98,78),(76,78),(88,50)]),'#ffe14a')
    text(c,'PHOTO',540,1660,36,'#ffe14a'); text(c,'VIDEO',330,1660,34,'#ffffff'); text(c,'PORTRAIT',760,1660,34,'#ffffff')
    pr=max([math.exp(-((T-q)/.07)**2) for q in CL.values()]); c.drawCircle(540,1790,86,pt('#ffffff',1,Style=skia.Paint.kStroke_Style,StrokeWidth=9)); c.drawCircle(540,1790,70*(1-.18*pr),pt('#ffffff')); c.drawCircle(860,1790,52,pt('#ffffff',.25)); [S(c,skia.Path().addArc(skia.Rect.MakeXYWH(834,1764,52,52),a,130),7,'#ffffff') for a in (20,200)]; rr(c,170,1738,104,104,14,'#c9822e',None) if False else c.drawRoundRect(skia.Rect.MakeXYWH(170,1738,104,104),14,14,pt('#ffb45c')); c.restore()
def focus(c,x,y,w,lab='',cc='#ffe14a',a=1):
    c.save(); c.resetMatrix(); k=pt(cc,a,Style=skia.Paint.kStroke_Style,StrokeWidth=6); r_=w/2; l=w*.26
    for sx in (-1,1):
        for sy in (-1,1): c.drawLine(x+sx*r_,y+sy*r_,x+sx*(r_-l),y+sy*r_,k); c.drawLine(x+sx*r_,y+sy*r_,x+sx*r_,y+sy*(r_-l),k)
    lab and text(c,lab,x,y-r_-22,38,cc,LN,8); c.restore()
def thumb_(c,T,x=880,y=700,k=1):
    c.save(); c.resetMatrix(); c.translate(x+8*math.sin(T*3),y); c.rotate(-34); z=cub([(-190,900),(-230,300),(-220,60),(-190,-160),(-130,-330),(130,-330),(190,-160),(220,60),(230,300),(190,900)],False); c.drawPath(z,blur(pt('#3a1a1a',.5),30)); c.drawPath(z,skia.Paint(Shader=lin((-220,0),(220,0),['#ffe9df','#f7d5c6','#d9a08a']),AntiAlias=True)); S(c,z,20); n=cub([(-104,-60),(-120,-180),(-80,-270),(0,-276),(80,-270),(120,-180),(104,-60),(60,-20),(-60,-20),(-104,-60)],True); F(c,n,'#fff2ec'); S(c,n,12); [S(c,quad((-120,150+q*44),(0,176+q*44),(120,150+q*44)),9,'#c98a78') for q in range(3)]; c.restore()
def view(c,t,a,d):
    T=t; c.save(); hold(c,T); field(c,T); m=c.getTotalMatrix(); c.restore(); pt_=lambda x,y:(m.getScaleX()*x+m.getSkewX()*y+m.getTranslateX(),m.getSkewY()*x+m.getScaleY()*y+m.getTranslateY()); z=m.getScaleX(); f=pt_(LP_(T)['x']+18,955); ui(c,T)
    if T<9.4: focus(c,f[0],f[1],620*z*.84)
    elif T<11.0: focus(c,f[0],f[1],620*z*.84)
    elif T<14.2: g=pt_(905,905); k=ez(seg(T,11.0,11.2)); focus(c,lerp(f[0],g[0],k),lerp(f[1],g[1],k),lerp(420,520,k)*z,'2 FACES' if k>.5 else '',mixc('#ffe14a','#ff3b4e',k)); focus(c,f[0],f[1],520*z,'')
    0<=T-13.62<.7 and None
    if T>13.9:                  # a paw comes for the phone
        k=ez(seg(T,13.92,14.28)); c.save(); c.resetMatrix(); c.translate(540,lerp(2700,1000,k)); c.scale(1.0+1.2*k,1.0+1.2*k); z_=cub([(-260,900),(-280,200),(-300,0),(-280,-180),(-160,-300),(160,-300),(280,-180),(300,0),(280,200),(260,900)],False); F(c,z_,'#f2b04a'); S(c,z_,20); c.drawOval(skia.Rect.MakeXYWH(-120,-40,240,190),pt('#7a3318')); [c.drawOval(skia.Rect.MakeXYWH(x-50,y-60,100,120),pt('#7a3318')) for x,y in ((-180,-110),(-64,-190),(64,-190),(180,-110))]; c.restore()
def snap_(c,t,a,d,tc,bad):
    """the picture he actually took"""
    T=t; im,b,r=Lo.st('savanna_'); c.save(); c.translate(-200,-200); c.scale(1.5,1.5); c.drawImageRect(b,skia.Rect.MakeXYWH(-600,-300,2500,3000),LQ); c.restore(); c.drawPaint(pt('#1a0a1a',.45)); k=bk(cl(a/.16),1.3); c.save(); c.translate(540,870); c.rotate(lerp(12,-4,k)); c.scale(.86*k,.86*k); c.drawRect(skia.Rect.MakeXYWH(-500,-720,1010,1500),blur(pt('#000000',.6),24)); rr(c,-500,-730,1000,1490,14,'#ffffff',LN,14); c.save(); c.clipRect(skia.Rect.MakeXYWH(-456,-686,912,1200)); c.translate(-540,-900)
    if bad=='thumb': c.save(); cam(c,540,1150,1.0,3); c.restore(); c.save(); c.translate(0,-100); field(c,tc); c.restore(); c.save(); c.translate(560,760); c.rotate(-30); c.scale(1.9,1.9); z=cub([(-190,900),(-230,300),(-220,60),(-190,-160),(-130,-330),(130,-330),(190,-160),(220,60),(230,300),(190,900)],False); F(c,z,'#f7d5c6'); S(c,z,16); n=cub([(-104,-60),(-120,-180),(-80,-270),(0,-276),(80,-270),(120,-180),(104,-60),(60,-20),(-60,-20),(-104,-60)],True); F(c,n,'#fff2ec'); S(c,n,11); [S(c,quad((-120,150+q*44),(0,176+q*44),(120,150+q*44)),8,'#c98a78') for q in range(3)]; c.restore()
    if bad=='head': c.save(); c.translate(-140,-1290); c.scale(1.28,1.28); field(c,tc); c.restore()
    if bad=='good':
        im,b,r=Lo.st('savanna_'); c.save(); c.translate(-90,-470); c.scale(1.18,1.18); c.drawImageRect(b,r,LQ); rays(c,860,900,'#fff6d0',.35,1.0,18); p=LP_(17.2); p.update(eye=.42,hr=11,px=.35); p['sway']=70; chr_(c,'linda',17.2,p); c.restore(); glow(c,560,700,900,'#ffd98f',.5); [spark(c,240+(q*167)%640,360+(q*211)%800,.2+q*.13,.7) for q in range(7)]; text(c,'GORGEOUS',540,1380,138,'#ff4f8f','#ffffff',26)
    c.restore(); c.restore(); cap={'thumb':('IMG_001',),'head':('IMG_002',),'good':('IMG_003',)}[bad][0]; c.save(); c.translate(540,870); c.rotate(-4); c.scale(.86,.86); text(c,cap,0,640,90,'#3a3a4a',tf=HAND_); c.restore()
    if a<.12: c.drawPaint(pt('#ffffff',1-a/.12))
def lionpov(c,t,a,d):
    T=t; c.save(); hold(c,T,.25); im,b,r=Lo.st('savanna_'); c.drawImageRect(b,r,LQ); rays(c,860,900,'#fff6d0',.22,T,18); p=LP_(T); p['sway']=60+20*math.sin(T*4); chr_(c,'linda',T,p); c.restore(); ui(c,T); q=KT.OV[0]; focus(c,540,720,560,'PERFECT','#8fdc45')
    for x,s_ in ((-20,1),(1100,-1)): c.save(); c.resetMatrix(); c.translate(x,1360); c.scale(s_,1); z=cub([(-120,-160),(40,-170),(110,-110),(116,0),(110,110),(40,170),(-120,160)],False); F(c,z,'#f2b04a'); S(c,z,16); [S(c,quad((40,y),(80,y+4),(112,y+2)),10) for y in (-56,56)]; c.restore()
def selfie(c,t,a,d):
    T=t; c.save(); hold(c,T,.5); im,b,r=Lo.st('savanna_'); c.drawImageRect(b,r,LQ)
    m=act(T,[(18.4,dict(eye=1,brow=50,mouth='open',px=0)),(20.0,dict(armL=(250,600),armR=(780,600),handL='open',handR='open',over=1)),(21.5,dict(mouth='worry',sad=1))],dict(MB,x=560,y=1500,sc=.47,bendL=1,sad=0)); m['y']-=30*abs(math.sin(T*9)); chr_(c,'mike',T,m)
    lp=act(T,[(18.4,dict(eye=.55,px=0,brow=6)),(19.9,dict(px=-.3,eye=.4,hr=6)),(21.6,dict(px=.7,eye=.5,hr=-4,brow=20))],dict(LIB,x=905,y=2010,sc=.84,wind=-20)); cat(c,T,lp,'none',False); p=act(T,[(18.4,dict(eye=.9,mouth='grin',px=0,brow=20)),(20.0,dict(hr=8,eye=.6,px=.6)),(21.4,dict(px=-.2,eye=.5,brow=0,brow_a=16,hr=-4)),(23.0,dict(mouth='smile'))],dict(LB,x=215,y=2010,sc=.84,th='safari',armR=(640,1010))); p['sway']=40; chr_(c,'linda',T,p,feet=False); c.restore(); ui(c,T)
def drive(c,t,a,d):
    T=t; c.save(); hold(c,T,1.2); im,b,r=Lo.st('savanna_'); c.drawImageRect(im,r,LQ); u=seg(T,23.45,25.2); x=lerp(330,900,u); y=lerp(1700,1330,ez(u)); s_=lerp(1.15,.22,ez(u)**.7); jeep(c,x,y,s_,T); c.save(); c.translate(x,y); c.scale(s_,s_); c.translate(-x,-y); p=dict(LB,x=x-40,y=y-130,sc=.40,th='safari',eye=.6,mouth='smile',armR=(760,520),handR='open',bendR=-1,gest=0); p['sway']=-80; c.save(); c.clipRect(skia.Rect.MakeXYWH(x-600,y-900,1200,655)); chr_(c,'linda',T,p,feet=False,spk='none'); cat(c,T,dict(LIB,x=x-200,y=y-130,sc=.42,wind=-60),'none',False); c.restore(); c.restore()
    [c.drawCircle(x-120*s_-(30+60*q)*s_-40*q*u,y-20*s_-10*q*s_,(30+16*q)*s_+8*q*u,blur(pt('#ffe0a8',.7*(1-q/11)),8)) for q in range(10)]; c.restore(); ui(c,T)
def ladies(c,t,a,d):
    T=t; c.save(); hold(c,T,1.8); im,b,r=Lo.st('savanna_'); c.drawImageRect(b,r,LQ)
    for q,(x,y,s_,cc,fc) in enumerate(((150,1700,.80,'#7fe0ff','#f0b860'),(930,1700,.80,'#8fdc45','#e8a83e'),(540,1830,1.0,'#ff5d8f','#f6c069'))):
        lp=act(T,[(25.2,dict(eye=.7,px=0,hr=(8,-8,0)[q])),(25.9,dict(eye=.5,brow=10)),(27.4,dict(eye=1,brow=26,hr=(-8,8,4)[q])),(28.4,dict(eye=.55,hr=(10,-10,-6)[q],armL=(330,620)))],dict(LIB,x=x,y=y,sc=s_,mane=0,bowc=cc,fur=fc,flip=q==1)); cat(c,T,lp,'lioness' if q==2 else 'none')
    c.restore(); ui(c,T); T>28.0 and thumb_(c,T,lerp(1500,760,ez(seg(T,28.0,28.35))),1180)
def fin(c,t,a,d): ladies(c,t,a,d); title(c,a-.5,'WHO TAKES','YOUR PHOTOS?',300,140,140)
def R(x,y,z,r=0,sy=900): return (x,y+(960-sy)/z,z,r)
# ---- the film
Lo.SETS['savanna_']=surf(savanna,2500,3000,1.1,600,300)
sn=lambda tc,bad:(lambda c,t,a,d:snap_(c,t,a,d,tc,bad))
EDL_=[
(0,'v',R(520,1150,1.12,0,960),R(520,1100,1.30,0,940),'s','',1470),
(1.76,'s1',None,None,'s','flash',1500),
(2.62,'v',R(520,1080,1.30,2,900),R(520,1060,1.42,-1,900),'s','cut',1470),
(4.42,'v',R(540,1150,1.10,0,960),R(530,1120,1.20,0,950),'s','cut',1470),
(5.34,'s2',None,None,'s','flash',1500),
(6.22,'v',R(520,1080,1.30,-2,900),R(520,1060,1.42,1,900),'s','cut',1470),
(9.25,'v',R(520,1020,1.55,3,880),R(520,1010,1.62,0,880),'e','cut',1470),
(10.30,'v',R(640,1120,1.05,0,960),R(700,1100,1.22,0,950),'s','cut',1470),
(12.05,'v',R(520,1040,1.45,-2,880),R(520,1030,1.55,0,880),'s','cut',1470),
(13.15,'v',R(620,1150,1.02,0,960),R(620,1150,1.05,0,960),'s','cut',1470),
(14.52,'p',R(520,1150,1.10,0,960),R(520,1090,1.38,0,930),'s','flash',1300),
(17.34,'s3',None,None,'s','flash',1500),
(18.40,'se',R(560,1220,1.0,-7,960),R(560,1210,1.06,-3,960),'s','flash',1500),
(20.18,'se',R(570,1080,1.75,4,860),R(570,1070,1.95,0,860),'s','zoom',1480),
(21.45,'se',R(500,1230,1.10,-4,960),R(480,1220,1.18,-1,960),'s','cut',1500),
(23.40,'dr',R(560,1260,1.0,2,960),R(680,1230,1.10,-2,960),'s','cut',1500),
(25.25,'la',R(540,1270,1.02,-1,960),R(540,1250,1.10,1,960),'s','whipl',1480),
(28.55,'fin',R(540,1130,1.0,1,960),R(540,1130,1.04,0,960),'s','cut',1480)]
film('photo',EDL_,dict(v=view,s1=sn(1.72,'thumb'),s2=sn(5.30,'head'),s3=sn(17.3,'good'),p=lionpov,se=selfie,dr=drive,la=ladies,fin=fin),{'picture!','thumb!','head?','better.','Again!','lion.','wait!','gorgeous.','real','man!','people!','interested!','feet!'},shk=dict(v=lambda t,a:18*(13.95<t<14.5)))
if __name__=='__main__': KT.main()
