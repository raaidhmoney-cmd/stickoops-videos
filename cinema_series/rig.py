"""StickOops rig: Mike (owner's drawing, rebuilt as vectors) and Linda in the same line style. Units = px of the owner's drawing."""
import skia, math
K=0xFF050505
def col(h,a=1.0):
    h=h.lstrip('#'); return skia.Color(int(h[0:2],16),int(h[2:4],16),int(h[4:6],16),int(255*a))
def lerp(a,b,t): return a+(b-a)*t
def cub(pts,close=False):
    p=skia.Path(); p.moveTo(*pts[0])
    for i in range(1,len(pts),3): p.cubicTo(*pts[i],*pts[i+1],*pts[i+2])
    if close:p.close()
    return p
def quad(*pts):
    p=skia.Path(); p.moveTo(*pts[0])
    for i in range(1,len(pts),2): p.quadTo(*pts[i],*pts[i+1])
    return p
def F(c,p,color): c.drawPath(p,skia.Paint(Color=color if isinstance(color,int) else col(color),AntiAlias=True))
def S(c,p,w=13,color=K): c.drawPath(p,skia.Paint(Color=color if isinstance(color,int) else col(color),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join))
def mix(A,B,t): return [(lerp(a[0],b[0],t),lerp(a[1],b[1],t)) for a,b in zip(A,B)]

HEAD_SMIRK=[(555,168),(400,172),(297,310),(295,460),(295,600),(330,700),(430,765),(500,800),(590,795),(645,765),(740,720),(805,650),(828,578),(808,600),(788,604),(766,601),(782,530),(785,450),(775,380),(752,250),(680,168),(555,168)]
HEAD_PLAIN=[(555,168),(400,172),(297,310),(295,460),(295,600),(330,700),(430,765),(500,800),(590,797),(650,765),(705,735),(745,690),(757,640),(762,625),(766,612),(769,600),(782,530),(785,450),(775,380),(752,250),(680,168),(555,168)]

def eye(c,cx,cy,rx,ry,o,px,py,skin,lash=False,pr=11,lidcol=None,tilt=0):
    """o: 0 closed .. 0.1 smug slit .. 1 wide"""
    s=1+0.10*max(0,o-0.6)/0.4; rx*=s; ry*=s
    r=skia.Rect.MakeLTRB(cx-rx,cy-ry,cx+rx,cy+ry); el=skia.Path(); el.addOval(r)
    F(c,el,skin)
    if lidcol:
        c.save(); c.clipRect(skia.Rect.MakeLTRB(cx-rx,cy-ry-2,cx+rx,cy+4)); F(c,el,lidcol); c.restore()
    up=ry*1.25*o; dn=ry*1.25*o
    ul,um,ur=(cx-rx-4,cy+16-up-3+tilt),(cx,cy-8-up*1.05),(cx+rx+4,cy+6-up-3-tilt)
    ll,lm,lr=(cx-rx-4,cy+22+dn),(cx,cy+8+dn*1.05),(cx+rx+4,cy+14+dn)
    w=skia.Path(); w.moveTo(*ul); w.quadTo(um[0],2*um[1]-(ul[1]+ur[1])/2,*ur); w.lineTo(*lr); w.quadTo(lm[0],2*lm[1]-(ll[1]+lr[1])/2,*ll); w.close()
    c.save(); c.clipPath(el,skia.ClipOp.kIntersect,True)
    if o>0.02:
        F(c,w,'#ffffff')
        c.save(); c.clipPath(w,skia.ClipOp.kIntersect,True)
        c.drawCircle(cx+px*rx*0.62,cy+4+py*ry*0.6,pr,skia.Paint(Color=K,AntiAlias=True)); c.restore()
    if o<0.98: S(c,w,5)
    c.restore(); S(c,el,6)
    if lash:
        for a in (-0.15,-0.5,-0.85):
            x=cx+rx*math.cos(a*1.0) ; y=cy+ry*math.sin(a)
            S(c,quad((x,y),(x+16,y-6),(x+26*math.cos(a)+8,y+34*math.sin(a)-8)),6)

def limb(c,a,h,l1,l2,bend,w=13,color=K):
    dx,dy=h[0]-a[0],h[1]-a[1]; d=max(1e-3,math.hypot(dx,dy)); m=(l1+l2)*0.999
    if d>m: h=(a[0]+dx*m/d,a[1]+dy*m/d); dx,dy=h[0]-a[0],h[1]-a[1]; d=m
    x=(l1*l1-l2*l2+d*d)/(2*d); y=math.sqrt(max(0,l1*l1-x*x))*bend
    ux,uy=dx/d,dy/d; e=(a[0]+ux*x-uy*y,a[1]+uy*x+ux*y)
    k=0.72; p=skia.Path(); p.moveTo(*a)
    p1=(lerp(a[0],e[0],k),lerp(a[1],e[1],k)); p2=(lerp(h[0],e[0],k),lerp(h[1],e[1],k))
    p.lineTo(*p1); p.quadTo(*e,*p2); p.lineTo(*h); S(c,p,w,color)
    return h,math.atan2(h[1]-e[1],h[0]-e[0])

def hand(c,h,ang,kind,color=K,sc=1.0):
    c.save(); c.translate(*h); c.rotate(math.degrees(ang)); c.scale(sc,sc)
    dot=lambda x,y,r:c.drawCircle(x,y,r,skia.Paint(Color=color if isinstance(color,int) else col(color),AntiAlias=True))
    if kind=='fist': dot(6,0,15)
    elif kind=='open':
        dot(4,0,11)
        for a,l in ((-62,30),(-22,40),(12,40),(48,34)):
            r=math.radians(a); S(c,quad((6,0),(6+l*.5*math.cos(r),l*.5*math.sin(r)),(6+l*math.cos(r),l*math.sin(r))),9,color)
    elif kind=='point': dot(6,0,14); S(c,quad((8,-3),(26,-4),(46,-3)),9,color)
    c.restore()

def body_path(o): return cub([(425,762),(380,825),(366,930),(378,1050),(382,1090),(384,1112),(396,1122),(460,1155),(560,1155),(622,1112),(634,1102),(634,1094),(630,1080),(598,995),(556,890),(568,792)])

DEF=dict(eye=.05,px=.55,py=0,brow=0,brow_a=0,smirk=1,mouth='smirk',m=1,hx=0,hy=0,hr=0,lean=0,sq=1,armL=(655,838),armR=(702,832),bendL=1,bendR=1,handL='point',handR='ok',footL=(412,1362),footR=(582,1360),soot=0,hair=0,sweat=0,blush=0,front='L')
def P(**k): d=dict(DEF); d.update(k); return d

def mike(c,p,t=0):
    soot=p['soot']; skin='#f7ede8' if soot<.5 else '#7d736e'; shirt='#e1d5ad' if soot<.5 else '#3b352c'; pants='#6189b3' if soot<.5 else '#2b3543'
    c.save(); c.translate(500,1365); c.scale(1/math.sqrt(p['sq']),p['sq']); c.translate(-500,-1365)
    legL=limb(c,(412+p['lean']*.0,1128),p['footL'],119,119,-1); legR=limb(c,(612,1118),p['footR'],123,123,-1)
    for f in (p['footL'],p['footR']): S(c,quad((f[0],f[1]),(f[0]+12,f[1]+2),(f[0]+24,f[1])),19)
    c.save(); c.translate(500,1130); c.rotate(p['lean']); c.translate(-500,-1130)
    def far():
        h,a=limb(c,(566,800),p['armR'],128,96,p['bendR'])
        if p['handR']=='ok':
            c.drawCircle(h[0]-1,h[1]-2,11,skia.Paint(Color=K,AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=7))
            for q in ((10,-34),(26,-32),(36,-14)): S(c,quad((h[0]+10,h[1]-2),(h[0]+16,h[1]-16),(h[0]+q[0],h[1]+q[1])),8)
        else: hand(c,h,a,p['handR'])
    if p['front']=='L': pass
    b=body_path(0); F(c,b,skin); c.save(); c.clipPath(b,skia.ClipOp.kIntersect,True)
    sh=skia.Path(); sh.moveTo(432,740); sh.cubicTo(446,850,420,900,376,980); sh.lineTo(360,1200); sh.lineTo(660,1200); sh.lineTo(640,980); sh.lineTo(575,760); sh.lineTo(552,770); sh.cubicTo(560,890,556,965,505,965); sh.cubicTo(445,965,438,870,446,760); sh.close()
    F(c,sh,shirt); S(c,sh,6)
    pt=skia.Path(); pt.moveTo(360,1022); pt.cubicTo(440,1052,530,1036,640,988); pt.lineTo(660,1200); pt.lineTo(350,1200); pt.close(); F(c,pt,pants); S(c,pt,8)
    # soft form shadow under the head and along the back
    c.drawPath(cub([(360,740),(420,860),(560,850),(660,740)],True),skia.Paint(Color=col('#3a1f2a',.16),AntiAlias=True,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,10)))
    c.restore(); S(c,b,14)
    far()
    if not p.get('over'):
        h,a=limb(c,(432,790),p['armL'],150,152,p['bendL']); hand(c,h,a,p['handL'])
    # head
    c.save(); c.translate(500+p['hx'],760+p['hy']); c.rotate(p['hr']); c.translate(-500,-760)
    hp=cub(mix(HEAD_PLAIN,HEAD_SMIRK,p['smirk']),True)
    g=skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((590,380),470,[col(skin),col(skin),col('#edd3cb' if soot<.5 else '#574e4a')],[0,.62,1])); c.drawPath(hp,g)
    if p['blush']:
        for x in (395,735): c.drawOval(skia.Rect.MakeXYWH(x-42,588,84,44),skia.Paint(Color=col('#ff7f8a',.38*p['blush']),AntiAlias=True,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,12)))
    S(c,hp,14)
    w=lambda i:math.sin(t*5+i*1.3)*(5+10*p['hair'])
    for i,(b0,b1,m1,tip) in enumerate((((527,216),(558,170),(560,108),(597,82)),((588,212),(608,170),(655,140),(688,90)),((637,238),(662,196),(716,178),(772,136)))):
        ww=w(i); hh=p['hair']; q=skia.Path(); q.moveTo(*b0); q.quadTo(b0[0]+4,b1[1]+12,*b1)
        kx=(m1[0]-b1[0]); e=(tip[0]+ww-hh*20*(1-i),tip[1]-60*hh)
        if i==0: q.cubicTo(572,150,550,115+0*ww,560+ww*.4,98-30*hh); q.quadTo(566+ww*.6,82-45*hh,*e)
        elif i==1: q.cubicTo(640,158,655,146,654+ww*.4,112-20*hh); q.quadTo(652+ww*.6,80-45*hh,*e)
        else: q.cubicTo(716,200,716,186,717+ww*.4,150-20*hh); q.quadTo(724+ww*.6,104-45*hh,*e)
        S(c,q,7)
    br,ba=p['brow'],p['brow_a']
    S(c,quad((460,328-br-ba),(496,270-br),(537,325-br+ba)),9); S(c,quad((668,307-br+ba),(702,278-br),(726,350-br-ba)),9)
    eye(c,508,494,82,98,p['eye'],p['px'],p['py'],skin); eye(c,683,488,84,98,p['eye'],p['px'],p['py'],skin)
    n=skia.Path(); n.moveTo(605,576); n.cubicTo(625,605,642,630,638,646); n.cubicTo(632,662,612,632,598,611); S(c,n,6)
    S(c,quad((594,599),(576,590),(572,605)),6); S(c,quad((572,605),(576,624),(594,617)),6); S(c,quad((622,590),(630,578),(637,592)),6); S(c,quad((637,592),(634,606),(624,600)),6)
    m=p['mouth']
    if m=='smirk': S(c,cub([(355,555),(410,676),(520,697),(590,697),(690,695),(790,648),(826,582)]),8); S(c,quad((363,474),(360,498),(338,520)),6)
    elif m=='flat': S(c,cub([(478,706),(520,696),(600,714),(668,698)]),8)
    elif m=='worry':
        S(c,cub([(470,728),(490,690),(515,690),(535,712),(555,735),(580,690),(605,692),(630,695),(640,725),(672,706)]),8)
    elif m=='grit':
        r=skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(462,672,692,740),30,30); pp=skia.Path(); pp.addRRect(r); F(c,pp,'#ffffff'); S(c,pp,8); S(c,quad((464,706),(577,712),(690,704)),5)
        for x in (505,548,592,636): S(c,quad((x,674),(x+2,706),(x,738)),5)
    elif m=='open':
        o=skia.Path(); o.addOval(skia.Rect.MakeXYWH(520,672,110,30+62*p['m'])); F(c,o,'#5d1620'); c.save(); c.clipPath(o,skia.ClipOp.kIntersect,True); c.drawOval(skia.Rect.MakeXYWH(535,672+18+44*p['m'],80,60),skia.Paint(Color=col('#e4646c'),AntiAlias=True)); c.restore(); S(c,o,8)
    if p['sweat']>0:
        for i,(x,y0) in enumerate(((352,330),(330,420),(640,250),(745,300))):
            f=(t*.9+i*.37)%1; y=y0+f*170; a=p['sweat']*min(1,4*f,4*(1-f)); d=skia.Path(); d.moveTo(x,y-24); d.cubicTo(x+4,y-8,x+15,y,x+15,y+9); d.cubicTo(x+15,y+27,x-15,y+27,x-15,y+9); d.cubicTo(x-15,y,x-4,y-8,x,y-24)
            F(c,d,col('#8fd6f5',a)); S(c,d,5,col('#050505',a)); c.drawCircle(x-5,y+10,4,skia.Paint(Color=col('#ffffff',a),AntiAlias=True))
    c.restore()
    if p.get('over'):
        h,a=limb(c,(432,790),p['armL'],150,152,p['bendL']); hand(c,h,a,p['handL'])
    c.restore(); c.restore()

LDEF=dict(eye=.42,px=.45,py=0,brow=0,brow_a=0,mouth='smile',hx=0,hy=0,hr=0,lean=0,sq=1,armL=(392,1000),armR=(660,960),bendL=1,bendR=-1,handL='fist',handR='open',footL=(440,1362),footR=(560,1362),blush=.6,sway=0,twitch=0)
def LP(**k): d=dict(LDEF); d.update(k); return d
def linda(c,p,t=0):
    skin='#fbe3d6'; hair='#8a2f3c'; hairD='#6b2130'; dress='#f2555a'; dressD='#c93a48'
    sw=p['sway']+math.sin(t*2.2)*4
    c.save(); c.translate(500,1365); c.scale(1/math.sqrt(p['sq']),p['sq']); c.translate(-500,-1365)
    limb(c,(455,1120),p['footL'],122,124,1); limb(c,(556,1120),p['footR'],122,124,-1)
    for f in (p['footL'],p['footR']):
        s=skia.Path(); s.moveTo(f[0]-14,f[1]-22); s.cubicTo(f[0]+6,f[1]-26,f[0]+26,f[1]-6,f[0]+46,f[1]+2); s.quadTo(f[0]+44,f[1]+12,f[0]+22,f[1]+10); s.lineTo(f[0]-2,f[1]-2); s.lineTo(f[0]-8,f[1]+12); s.lineTo(f[0]-15,f[1]+12); s.close(); F(c,s,dress); S(c,s,6)
    c.save(); c.translate(500,1130); c.rotate(p['lean']); c.translate(-500,-1130)
    def headx():
        c.translate(505+p['hx'],760+p['hy']); c.rotate(p['hr']); c.translate(-505,-760)
    # back hair
    c.save(); headx()
    hb=cub([(520,150),(330,140),(232,300),(238,500),(242,640),(300,700),(238+sw,850),(222+sw,900),(300+sw,905),(330+sw,872),(338+sw,930),(420+sw,925),(440,868),(520,900),(640,880),(690,850),(720+sw*.5,900),(800+sw*.5,880),(786+sw*.5,820),(740,700),(830,560),(818,400),(806,240),(700,150),(520,150)],True)
    F(c,hb,hair); 
    for q in ((262,520,300,700,276+sw,860),(300,560,350,740,340+sw,880),(790,520,770,680,760,840)): S(c,quad((q[0],q[1]),(q[2],q[3]),(q[4],q[5])),6,hairD)
    S(c,hb,14); c.restore()
    h,a=limb(c,(560,806),p['armR'],140,132,p['bendR']); hand(c,h,a,p['handR'])
    b=cub([(446,770),(410,830),(420,900),(424,935),(400,1010),(352,1080),(340,1128),(420,1166),(590,1168),(672,1122),(650,1060),(596,1000),(578,930),(590,890),(592,830),(566,775)],True)
    F(c,b,skin); c.save(); c.clipPath(b,skia.ClipOp.kIntersect,True)
    d=skia.Path(); d.moveTo(400,860); d.quadTo(448,820,500,868); d.quadTo(552,820,612,856); d.lineTo(700,1200); d.lineTo(300,1200); d.close(); F(c,d,dress); S(c,d,7)
    S(c,quad((446,848),(440,800),(452,760)),9,dressD); S(c,quad((556,846),(562,800),(556,760)),9,dressD)
    be=skia.Path(); be.moveTo(380,925); be.quadTo(500,955,620,922); be.lineTo(622,950); be.quadTo(500,985,380,954); be.close(); F(c,be,'#ffd15c'); S(c,be,6)
    for x0,x1 in ((452,410),(505,508),(556,612)): S(c,quad((x0,985),((x0+x1)/2,1060),(x1,1165)),5,dressD)
    for (x,y) in ((420,1060),(470,1110),(540,1050),(585,1105),(380,1110),(500,1015),(635,1110)): c.drawCircle(x,y,9,skia.Paint(Color=col('#ffe9d8'),AntiAlias=True))
    c.drawPath(cub([(380,740),(420,850),(590,850),(640,740)],True),skia.Paint(Color=col('#3a1f2a',.18),AntiAlias=True,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,10)))
    c.restore(); S(c,b,14)
    if not p.get('over'):
        h,a=limb(c,(448,806),p['armL'],140,132,p['bendL']); hand(c,h,a,p['handL'])
    c.save(); headx()
    hp=cub([(530,190),(400,190),(312,310),(312,470),(312,610),(370,720),(470,768),(530,796),(600,790),(650,756),(730,700),(772,600),(774,470),(774,310),(670,190),(530,190)],True)
    c.drawPath(hp,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((590,400),440,[col(skin),col(skin),col('#f0c3b2')],[0,.62,1])))
    for x in (392,722): c.drawOval(skia.Rect.MakeXYWH(x-44,596,88,46),skia.Paint(Color=col('#ff6f7d',.42*p['blush']),AntiAlias=True,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,12)))
    S(c,hp,14)
    lid='#c79ad6'
    eye(c,512,500,78,90,p['eye'],p['px'],p['py'],skin,False,13,lid,p['brow_a']*.3); eye(c,680,496,76,90,min(1,p['eye']*(1-p['twitch'])),p['px'],p['py'],skin,True,13,lid,-p['brow_a']*.3)
    for (x,y,dx,dy) in ((440,462,-34,-18),(449,440,-28,-32),(464,422,-18,-40)): S(c,quad((x,y),(x+dx*.6,y+dy*.4),(x+dx,y+dy)),6)
    br,ba=p['brow'],p['brow_a']
    n=skia.Path(); n.moveTo(612,574); n.cubicTo(640,606,652,628,628,632); n.quadTo(612,634,604,622); S(c,n,6)
    m=p['mouth']; red='#d22b3f'
    if m=='smile':
        l=cub([(486,672),(540,712),(620,716),(696,658),(650,742),(540,748),(486,672)],True); F(c,l,red); S(c,l,6)
    elif m=='lips':
        l=cub([(548,694),(570,668),(588,672),(598,684),(610,670),(632,668),(652,690),(630,724),(570,726),(548,694)],True); F(c,l,red); S(c,l,6); S(c,quad((552,695),(600,704),(648,691)),5)
    elif m=='grin':
        l=cub([(462,650),(530,694),(640,694),(716,640),(700,752),(500,764),(462,650)],True); F(c,l,'#ffffff'); c.save(); c.clipPath(l,skia.ClipOp.kIntersect,True); S(c,quad((478,700),(590,730),(702,694)),5)
        for x in (520,565,610,655): S(c,quad((x,660),(x,705),(x,770)),4)
        c.restore()
        S(c,l,10,red)
    elif m=='open':
        o=skia.Path(); o.addOval(skia.Rect.MakeXYWH(556,664,86,82)); F(c,o,'#5d1620'); S(c,o,11,red)
    # fringe
    hf=cub([(560,150),(400,140),(300,240),(290,420),(330,400),(400,350),(470,262),(540,322),(650,330),(720,300),(760,330),(790,400),(796,470),(812,330),(740,160),(560,150)],True)
    F(c,hf,hair)
    for q in ((350,330,430,230,540,196),(330,372,380,300,452,240),(560,206,660,220,735,280)): S(c,quad((q[0],q[1]),(q[2],q[3]),(q[4],q[5])),6,'#b14a55')
    S(c,hf,12)
    S(c,quad((452,372-ba),(505,336-br*.2),(566,368+ba)),10,hairD); S(c,quad((632,364+ba-br),(690,328-br),(738,366-ba-br)),10,hairD)
    bun=skia.Path(); bun.addOval(skia.Rect.MakeXYWH(440+sw*.3,24,210,150)); F(c,bun,hair); S(c,quad((478,110),(540,50),(616,96)),6,'#b14a55'); S(c,quad((500,140),(560,96),(600,140)),6,hairD); S(c,bun,13)
    band=skia.Path(); band.moveTo(478,160); band.quadTo(545,186,616,158); S(c,band,24); S(c,band,12,'#ffd15c')
    for i,(x,y,ex,ey) in enumerate(((470,60,418,18),(630,60,690,14))): S(c,cub([(x,y),(x+(ex-x)*.2,y-40),(x+(ex-x)*.6,y+6),(ex+sw,ey)]),7)
    c.drawCircle(300+sw*.2,640,17,skia.Paint(Color=col('#ffd15c'),AntiAlias=True)); c.drawCircle(300+sw*.2,640,17,skia.Paint(Color=K,AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=6))
    c.restore()
    if p.get('over'):
        h,a=limb(c,(448,806),p['armL'],140,132,p['bendL']); hand(c,h,a,p['handL'])
    c.restore(); c.restore()
