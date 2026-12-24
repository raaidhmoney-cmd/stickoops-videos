"""StickOops rig: Mike (owner's drawing, rebuilt as vectors) and Linda in the same line style. Units = px of the owner's drawing."""
import skia, math
K=0xFF050505
def col(h,a=1.0):
    h=h.lstrip('#'); return skia.Color(int(h[0:2],16),int(h[2:4],16),int(h[4:6],16),int(255*a))
def lerp(a,b,t): return a+(b-a)*t
def cub(pts,close=False):
    pts=list(pts)+[pts[-1]]*((1-len(pts))%3); p=skia.Path(); p.moveTo(*pts[0])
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

FLIP=[False]
def hand(c,h,ang,kind,color=K,sc=1.0):
    if callable(kind):
        c.save(); c.translate(*h); c.scale(-1 if FLIP[0] else 1,1); kind(c); c.restore(); c.drawCircle(h[0],h[1],15,skia.Paint(Color=K,AntiAlias=True)); return
    c.save(); c.translate(*h); c.rotate(math.degrees(ang)); c.scale(sc,sc)
    dot=lambda x,y,r:c.drawCircle(x,y,r,skia.Paint(Color=color if isinstance(color,int) else col(color),AntiAlias=True))
    if kind=='fist': dot(6,0,15)
    elif kind=='open':
        dot(4,0,11)
        for a,l in ((-62,30),(-22,40),(12,40),(48,34)):
            r=math.radians(a); S(c,quad((6,0),(6+l*.5*math.cos(r),l*.5*math.sin(r)),(6+l*math.cos(r),l*math.sin(r))),9,color)
    elif kind=='point': dot(6,0,14); S(c,quad((8,-3),(26,-4),(46,-3)),9,color)
    c.restore()

def watch(c,h,a):
    x,y=h[0]-40*math.cos(a),h[1]-40*math.sin(a); c.drawCircle(x,y,24,skia.Paint(Color=K,AntiAlias=True)); c.drawCircle(x,y,17,skia.Paint(Color=col('#ffc21f'),AntiAlias=True)); c.drawCircle(x,y,10,skia.Paint(Color=col('#fff6d8'),AntiAlias=True)); S(c,quad((x,y),(x+1,y-4),(x+1,y-7)),3)
def body_path(o): return cub([(425,762),(380-20*o,825),(366-40*o,930),(378-34*o,1050),(382-24*o,1090),(384-20*o,1112),(396-14*o,1122),(460,1155+14*o),(560+40*o,1155+16*o),(622+70*o,1118),(634+96*o,1108),(640+128*o,1090),(638+140*o,1060),(630+165*o,975+8*o),(566+70*o,880),(568,792)])

DEF=dict(eye=.05,px=.55,py=0,brow=0,brow_a=0,smirk=1,mouth='smirk',m=1,hx=0,hy=0,hr=0,lean=0,sq=1,armL=(655,838),armR=(702,832),bendL=1,bendR=1,handL='point',handR='ok',footL=(412,1362),footR=(582,1360),soot=0,hair=0,sweat=0,blush=0,front='L')
def P(**k): d=dict(DEF); d.update(k); return d

def mike(c,p,t=0):
    G=p.get('guy') or {}; soot=p['soot']; skin='#f7ede8' if soot<.5 else '#7d736e'; shirt='#e1d5ad' if soot<.5 else '#3b352c'; pants='#6189b3' if soot<.5 else '#2b3543'
    skin=G.get('skin',skin)
    c.save(); c.translate(500,1365); c.scale(1/math.sqrt(p['sq']),p['sq']); c.translate(-500,-1365)
    legL=limb(c,(412+p['lean']*.0,1128),p['footL'],119,119,-1); legR=limb(c,(612,1118),p['footR'],123,123,-1)
    for f in (p['footL'],p['footR']):
        if p.get('kicks'):
            z=skia.Path(); z.moveTo(f[0]-22,f[1]-34); z.lineTo(f[0]+12,f[1]-34); z.cubicTo(f[0]+20,f[1]-14,f[0]+54,f[1]-14,f[0]+56,f[1]+6); z.lineTo(f[0]-22,f[1]+6); z.close(); F(c,z,'#ff3b4e'); S(c,z,9); S(c,quad((f[0]-22,f[1]+12),(f[0]+18,f[1]+13),(f[0]+56,f[1]+12)),17); S(c,quad((f[0]-20,f[1]+11),(f[0]+18,f[1]+12),(f[0]+54,f[1]+11)),8,'#ffffff'); S(c,quad((f[0]+4,f[1]-24),(f[0]+12,f[1]-18),(f[0]+18,f[1]-22)),5,'#ffffff')
        else: S(c,quad((f[0],f[1]),(f[0]+12,f[1]+2),(f[0]+24,f[1])),19)
    c.save(); c.translate(500,1130); c.rotate(p['lean']); c.translate(-500,-1130)
    def far():
        h,a=limb(c,(566,800),p['armR'],128,96,p['bendR'])
        if not callable(p['handR']) and p['handR']=='ok':
            c.drawCircle(h[0]-1,h[1]-2,11,skia.Paint(Color=K,AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=7))
            for q in ((10,-34),(26,-32),(36,-14)): S(c,quad((h[0]+10,h[1]-2),(h[0]+16,h[1]-16),(h[0]+q[0],h[1]+q[1])),8)
        else: hand(c,h,a,p['handR'])
    if p['front']=='L': pass
    bl_=p.get('belly',G.get('belly',0)); b=body_path(bl_); F(c,b,skin); c.save(); c.clipPath(b,skia.ClipOp.kIntersect,True)
    sh=skia.Path(); sh.moveTo(432,740); sh.cubicTo(446,850,420,900,376,980); sh.lineTo(300,980); sh.lineTo(300,1200); sh.lineTo(900,1200); sh.lineTo(900,980); sh.lineTo(575,760); sh.lineTo(552,770); sh.cubicTo(560,890,556,965,505,965); sh.cubicTo(445,965,438,870,446,760); sh.close()
    F(c,sh,shirt); S(c,sh,6)
    pt=skia.Path(); pt.moveTo(300,1012); pt.lineTo(360,1022+20*bl_); pt.cubicTo(440,1052+34*bl_,530+60*bl_,1036+56*bl_,640+150*bl_,988+44*bl_); pt.lineTo(900,1200); pt.lineTo(300,1200); pt.close(); F(c,pt,pants); S(c,pt,8)
    if bl_>.35 and not G.get('suit'): S(c,quad((560+70*bl_,1012),(572+72*bl_,1022),(584+72*bl_,1010)),6)
    if G.get('suit'):
        su,sd=G['suit'],G['suitD']; z=skia.Path(); z.moveTo(300,720); z.lineTo(900,720); z.lineTo(900,1220); z.lineTo(300,1220); z.close(); F(c,z,su)
        if G.get('priest'):
            for xx in (440,520+60*bl_): S(c,quad((xx,900),(xx-6,1030),(xx-14,1170)),6,sd)
            S(c,quad((380,1010),(510,1050),(660+130*bl_,1000)),30,'#5b2a86'); S(c,quad((470,820),(490,960),(480,1160)),38); S(c,quad((470,820),(490,960),(480,1160)),24,'#ffd15c'); S(c,quad((476,1080),(500,1080),(478,1080)),5,'#8a5a1a')
            z=skia.Path(); z.addRoundRect(skia.Rect.MakeXYWH(440,770,130,54),8,8); F(c,z,'#ffffff'); S(c,z,7)
        else:
            z=skia.Path(); z.moveTo(446,752); z.lineTo(572,752); z.lineTo(530+34*bl_,968); z.close(); F(c,z,G.get('shirt','#ffffff')); S(c,z,6)
            if G.get('tie'): z=skia.Path(); z.moveTo(496,796); z.lineTo(526,796); z.lineTo(518+8*bl_,824); z.lineTo(544+24*bl_,930); z.lineTo(526+28*bl_,962); z.lineTo(504+20*bl_,930); z.lineTo(502,824); z.close(); F(c,z,G['tie']); S(c,z,6)
            for q in (((446,752),(410,800),(452,850),(530+34*bl_,970)),((572,752),(622,806),(586+20*bl_,850),(530+34*bl_,970))):
                z=skia.Path(); z.moveTo(*q[0]); [z.lineTo(*k) for k in q[1:]]; z.close(); F(c,z,sd); S(c,z,7)
            S(c,quad((530+34*bl_,970),(528+50*bl_,1070),(520+50*bl_,1200)),7); [c.drawCircle(556+56*bl_,y,8,skia.Paint(Color=K,AntiAlias=True)) for y in (1010,1070)]
            if G.get('flower'): [c.drawCircle(612+dx,872+dy,11,skia.Paint(Color=col('#ff5d73'),AntiAlias=True)) for dx,dy in ((-10,0),(10,0),(0,-10),(0,10))]; c.drawCircle(612,872,7,skia.Paint(Color=col('#ffe14a'),AntiAlias=True))
    if p.get('robe'):
        rb=skia.Path(); rb.moveTo(420,740); rb.cubicTo(470,860,500,960,512,1060); rb.lineTo(505,1200); rb.lineTo(340,1200); rb.lineTo(340,740); rb.close(); F(c,rb,'#8f1d3f'); S(c,rb,7)
        rb=skia.Path(); rb.moveTo(560,740); rb.cubicTo(560,860,540,960,512,1060); rb.lineTo(525,1200); rb.lineTo(680,1200); rb.lineTo(680,740); rb.close(); F(c,rb,'#a8254b'); S(c,rb,7)
        S(c,quad((420,760),(480,900),(510,1058)),16,'#ffd15c'); S(c,quad((562,770),(556,920),(516,1058)),16,'#ffd15c'); S(c,quad((372,1062),(500,1088),(622,1050)),30); S(c,quad((372,1062),(500,1088),(622,1050)),18,'#ffd15c')
        S(c,quad((452,790),(500,930),(552,800)),18); S(c,quad((452,790),(500,930),(552,800)),9,'#ffc21f'); c.drawCircle(500,866,24,skia.Paint(Color=K,AntiAlias=True)); c.drawCircle(500,866,17,skia.Paint(Color=col('#ffc21f'),AntiAlias=True))
    if p.get('chain') and not p.get('robe'):
        S(c,quad((452,790),(500,940),(552,800)),18); S(c,quad((452,790),(500,940),(552,800)),9,'#ffc21f'); c.drawCircle(502,870,27,skia.Paint(Color=K,AntiAlias=True)); c.drawCircle(502,870,20,skia.Paint(Color=col('#ffc21f'),AntiAlias=True))
    # soft form shadow under the head and along the back
    c.drawPath(cub([(360,740),(420,860),(560,850),(660,740)],True),skia.Paint(Color=col('#3a1f2a',.16),AntiAlias=True,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,10)))
    c.restore(); S(c,b,14)
    far()
    if not p.get('over'):
        h,a=limb(c,(432,790),p['armL'],150,152,p['bendL']); hand(c,h,a,p['handL']); p.get('watch') and watch(c,h,a)
    # head
    c.save(); c.translate(500+p['hx'],760+p['hy']); c.rotate(p['hr']); c.translate(-500,-760)
    hp=cub(mix(HEAD_PLAIN,HEAD_SMIRK,p['smirk']),True)
    g=skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((590,380),470,[col(skin),col(skin),col('#edd3cb' if soot<.5 else '#574e4a')],[0,.62,1])); c.drawPath(hp,g)
    if p['blush']:
        for x in (395,735): c.drawOval(skia.Rect.MakeXYWH(x-42,588,84,44),skia.Paint(Color=col('#ff7f8a',.38*p['blush']),AntiAlias=True,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,12)))
    S(c,hp,14)
    w=lambda i:math.sin(t*5+i*1.3)*(5+10*p['hair'])
    HS=G.get('hairs')
    if HS: HS(c,t)
    for i,(b0,b1,m1,tip) in enumerate(() if HS else (((527,216),(558,170),(560,108),(597,82)),((588,212),(608,170),(655,140),(688,90)),((637,238),(662,196),(716,178),(772,136)))):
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
    elif m=='talk' and p.get('sad'):
        o=skia.Path(); g=p['m']; o.moveTo(462,730); o.cubicTo(520,676-8*g,640,670-8*g,712,718); o.cubicTo(702,734+44*g,640,744+50*g,590,744+50*g); o.cubicTo(536,744+50*g,490,744+42*g,462,730); o.close(); F(c,o,'#5d1620'); c.save(); c.clipPath(o,skia.ClipOp.kIntersect,True); c.drawOval(skia.Rect.MakeXYWH(530,740+16*g,120,80),skia.Paint(Color=col('#e4646c'),AntiAlias=True)); S(c,cub([(462,722),(520,672-8*g),(640,666-8*g),(712,710)]),24,'#ffffff'); c.restore(); S(c,o,8)
    elif m=='talk':
        o=skia.Path(); g=p['m']; o.moveTo(440,664); o.cubicTo(520,700,640,696,720,650); o.cubicTo(700,690+74*g,640,712+84*g,585,712+84*g); o.cubicTo(520,712+84*g,460,700+60*g,440,664); o.close(); F(c,o,'#5d1620'); c.save(); c.clipPath(o,skia.ClipOp.kIntersect,True); c.drawOval(skia.Rect.MakeXYWH(520,712+40*g,130,90),skia.Paint(Color=col('#e4646c'),AntiAlias=True)); S(c,cub([(440,668),(520,704),(640,700),(720,654)]),26,'#ffffff'); c.restore(); S(c,o,8)
    elif m=='worry':
        S(c,cub([(470,728),(490,690),(515,690),(535,712),(555,735),(580,690),(605,692),(630,695),(640,725),(672,706)]),8)
    elif m=='grit':
        r=skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(462,672,692,740),30,30); pp=skia.Path(); pp.addRRect(r); F(c,pp,'#ffffff'); S(c,pp,8); S(c,quad((464,706),(577,712),(690,704)),5)
        for x in (505,548,592,636): S(c,quad((x,674),(x+2,706),(x,738)),5)
    elif m=='open':
        o=skia.Path(); o.addOval(skia.Rect.MakeXYWH(520,672,110,30+62*p['m'])); F(c,o,'#5d1620'); c.save(); c.clipPath(o,skia.ClipOp.kIntersect,True); c.drawOval(skia.Rect.MakeXYWH(535,672+18+44*p['m'],80,60),skia.Paint(Color=col('#e4646c'),AntiAlias=True)); c.restore(); S(c,o,8)
    if G.get('face'): G['face'](c,t,p)
    if p.get('fly') is not None:
        fx,fy,fr=p['fly']; c.save(); c.translate(fx,fy); c.rotate(fr); fl_=math.sin(t*150)
        for s_ in (-1,1): z=skia.Path(); z.addOval(skia.Rect.MakeXYWH(-30 if s_<0 else 2,-34-8*fl_*s_,28,34)); F(c,z,col('#dff3ff',.85)); S(c,z,4)
        for q in (-14,0,14): S(c,quad((q,6),(q-4,16),(q-8,22)),4)
        c.drawOval(skia.Rect.MakeXYWH(-22,-14,44,26),skia.Paint(Color=col('#2b2f3a'),AntiAlias=True)); c.drawCircle(22,-4,12,skia.Paint(Color=K,AntiAlias=True)); c.drawCircle(26,-8,5,skia.Paint(Color=col('#ff4b3e'),AntiAlias=True)); c.restore()
    if p.get('vein'):
        v=p['vein']*(.8+.2*math.sin(t*18)); c.save(); c.translate(420,262); c.scale(v,v)
        for a_ in range(4): c.save(); c.rotate(a_*90); S(c,quad((12,-38),(12,-12),(38,-12)),13,'#d22b3f'); c.restore()
        c.restore()
    if p.get('pot'):
        z=skia.Path(); z.moveTo(300,330); z.cubicTo(300,40,790,30,800,320); z.close(); F(c,z,'#aeb9c4'); c.save(); c.clipPath(z,skia.ClipOp.kIntersect,True)
        for yy in range(130,320,44):
            for xx in range(330,800,48): c.drawCircle(xx+(yy//44%2)*24,yy,8,skia.Paint(Color=col('#5f6b78'),AntiAlias=True))
        S(c,quad((360,250),(400,130),(520,100)),20,'#e3ebf2'); c.restore(); S(c,z,13); S(c,quad((276,330),(550,352),(824,320)),36); S(c,quad((276,330),(550,352),(824,320)),20,'#8d99a6')
    if p['sweat']>0:
        for i,(x,y0) in enumerate(((352,330),(330,420),(640,250),(745,300))):
            f=(t*.9+i*.37)%1; y=y0+f*170; a=p['sweat']*min(1,4*f,4*(1-f)); d=skia.Path(); d.moveTo(x,y-24); d.cubicTo(x+4,y-8,x+15,y,x+15,y+9); d.cubicTo(x+15,y+27,x-15,y+27,x-15,y+9); d.cubicTo(x-15,y,x-4,y-8,x,y-24)
            F(c,d,col('#8fd6f5',a)); S(c,d,5,col('#050505',a)); c.drawCircle(x-5,y+10,4,skia.Paint(Color=col('#ffffff',a),AntiAlias=True))
    c.restore()
    if p.get('over'):
        h,a=limb(c,(432,790),p['armL'],150,152,p['bendL']); hand(c,h,a,p['handL']); p.get('watch') and watch(c,h,a)
    c.restore(); c.restore()

LDEF=dict(eye=.42,px=.45,py=0,brow=0,brow_a=0,mouth='smile',hx=0,hy=0,hr=0,lean=0,sq=1,armL=(392,1000),armR=(660,960),bendL=1,bendR=-1,handL='fist',handR='open',footL=(440,1362),footR=(560,1362),blush=.6,sway=0,twitch=0)
def LP(**k): d=dict(LDEF); d.update(k); return d
TH_L=dict(skin='#fbe3d6',hair='#8a2f3c',hairD='#6b2130',hairL='#b14a55',dress='#f2555a',dressD='#c93a48',lid='#c79ad6',red='#d22b3f',shoe='#f2555a')
TH_M=dict(skin='#f6d3bd',hair='#f3bd45',hairD='#c78a1f',hairL='#ffe39a',dress='#10a487',dressD='#0a7866',lid='#f28ab2',red='#e8437a',shoe='#10a487')
TH_W=dict(TH_L,dress='#2c2440',dressD='#191228',shoe='#2c2440')
def widow(c,p,t=0): linda(c,p,t,TH_W)
TH_O=dict(skin='#f7dccb',hair='#b9b4c9',hairD='#8b84a3',hairL='#e4e0f0',dress='#7b4fc4',dressD='#5b3599',lid='#8fc4e8',red='#c2255c',shoe='#7b4fc4')
def mom(c,p,t=0): linda(c,p,t,TH_O)
def model(c,p,t=0): linda(c,p,t,TH_M)
def linda(c,p,t=0,TH=TH_L):
    skin,hair,hairD,dress,dressD=(TH[k] for k in('skin','hair','hairD','dress','dressD')); M=TH is TH_M; coat=p.get('coat')
    if coat: dress,dressD='#c8a06a','#94703f'
    sw=p['sway']+math.sin(t*2.2)*4
    c.save(); c.translate(500,1365); c.scale(1/math.sqrt(p['sq']),p['sq']); c.translate(-500,-1365)
    limb(c,(455,1120),p['footL'],122,124,1); limb(c,(556,1120),p['footR'],122,124,-1)
    for f in (p['footL'],p['footR']):
        s=skia.Path(); s.moveTo(f[0]-14,f[1]-22); s.cubicTo(f[0]+6,f[1]-26,f[0]+26,f[1]-6,f[0]+46,f[1]+2); s.quadTo(f[0]+44,f[1]+12,f[0]+22,f[1]+10); s.lineTo(f[0]-2,f[1]-2); s.lineTo(f[0]-8,f[1]+12); s.lineTo(f[0]-15,f[1]+12); s.close(); F(c,s,TH['shoe'] if not coat else '#3a2a22'); S(c,s,6)
    c.save(); c.translate(500,1130); c.rotate(p['lean']); c.translate(-500,-1130)
    def headx():
        c.translate(505+p['hx'],760+p['hy']); c.rotate(p['hr']); c.translate(-505,-760)
    # back hair
    c.save(); headx()
    hb=cub([(520,150),(330,140),(232,300),(238,500),(242,640),(300,700),(238+sw,850),(222+sw,900),(300+sw,905),(330+sw,872),(338+sw,930),(420+sw,925),(440,868),(520,900),(640,880),(690,850),(720+sw*.5,900),(800+sw*.5,880),(786+sw*.5,820),(740,700),(830,560),(818,400),(806,240),(700,150),(520,150)],True)
    if M: hb=cub([(540,120),(330,110),(214,270),(222,470),(226,600),(150,680),(170,800),(186,880),(120,930),(150,1010),(200,1060),(270,1010),(300,960),(330,1040),(420,1010),(450,900),(520,900),(640,900),(690,900),(720+sw*.5,1020),(850+sw*.5,1040),(880,960),(900,890),(830,860),(838,770),(850,690),(860,560),(840,420),(820,230),(730,120),(540,120)],True)
    F(c,hb,hair); 
    for q in ((262,520,300,700,276+sw,860),(300,560,350,740,340+sw,880),(790,520,770,680,760,840)): S(c,quad((q[0],q[1]),(q[2],q[3]),(q[4],q[5])),6,hairD)
    S(c,hb,14); c.restore()
    h,a=limb(c,(560,806),p['armR'],140,132,p['bendR']); hand(c,h,a,p['handR'])
    b=cub([(446,770),(410,830),(420,900),(424,935),(400,1010),(352,1080),(340,1128),(420,1166),(590,1168),(672,1122),(650,1060),(596,1000),(578,930),(590,890),(592,830),(566,775)],True)
    F(c,b,skin); c.save(); c.clipPath(b,skia.ClipOp.kIntersect,True)
    d=skia.Path(); d.moveTo(400,860); d.quadTo(448,820,500,868); d.quadTo(552,820,612,856); d.lineTo(700,1200); d.lineTo(300,1200); d.close(); F(c,d,dress); S(c,d,7)
    S(c,quad((446,848),(440,800),(452,760)),9,dressD); S(c,quad((556,846),(562,800),(556,760)),9,dressD)
    if M:
        S(c,quad((470,960),(500,1040),(560,1165)),6,dressD); S(c,quad((600,1000),(560,1080),(500,1165)),6,dressD)
        for i in range(16): c.drawCircle(400+(i*67)%230,900+(i*43)%240,4+(i%3)*2,skia.Paint(Color=col('#c9fff0',.35+.6*abs(math.sin(t*4+i))),AntiAlias=True))
    be=skia.Path(); be.moveTo(380,925); be.quadTo(500,955,620,922); be.lineTo(622,950); be.quadTo(500,985,380,954); be.close(); F(c,be,'#ffd15c' if not (M or coat) else (dressD if M else '#5b3a22')); S(c,be,6)
    if coat:
        S(c,quad((500,870),(504,1000),(500,1165)),7); 
        for y in (900,1010,1080): c.drawCircle(530,y,9,skia.Paint(Color=K,AntiAlias=True))
        for q in (((440,770),(470,850),(500,900),(430,880)),((580,770),(540,850),(502,900),(580,880))):
            z=skia.Path(); z.moveTo(*q[0]); z.lineTo(*q[1]); z.lineTo(*q[2]); z.lineTo(*q[3]); z.close(); F(c,z,'#dbb67f'); S(c,z,7)
    for x0,x1 in ((452,410),(505,508),(556,612)): S(c,quad((x0,985),((x0+x1)/2,1060),(x1,1165)),5,dressD)
    if not (M or coat):
      for (x,y) in ((420,1060),(470,1110),(540,1050),(585,1105),(380,1110),(500,1015),(635,1110)): c.drawCircle(x,y,9,skia.Paint(Color=col('#ffe9d8'),AntiAlias=True))
    c.drawPath(cub([(380,740),(420,850),(590,850),(640,740)],True),skia.Paint(Color=col('#3a1f2a',.18),AntiAlias=True,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,10)))
    c.restore(); S(c,b,14)
    if p.get('pearls'):
        big=p['pearls']>1
        for i in range(9):
            u=i/8; x=lerp(446,574,u); y=812+58*math.sin(u*math.pi); rr_=(13 if not big else 15)
            c.drawCircle(x,y,rr_+4,skia.Paint(Color=K,AntiAlias=True)); c.drawCircle(x,y,rr_,skia.Paint(Color=col('#fff6ea' if not big else '#9ff0ff'),AntiAlias=True)); c.drawCircle(x-4,y-4,4,skia.Paint(Color=col('#ffffff'),AntiAlias=True))
    if not p.get('over'):
        h,a=limb(c,(448,806),p['armL'],140,132,p['bendL']); hand(c,h,a,p['handL'])
    c.save(); headx()
    hp=cub([(530,190),(400,190),(312,310),(312,470),(312,610),(370,720),(470,768),(530,796),(600,790),(650,756),(730,700),(772,600),(774,470),(774,310),(670,190),(530,190)],True)
    c.drawPath(hp,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((590,400),440,[col(skin),col(skin),col('#f0c3b2')],[0,.62,1])))
    for x in (392,722): c.drawOval(skia.Rect.MakeXYWH(x-44,596,88,46),skia.Paint(Color=col('#ff6f7d',.42*p['blush']),AntiAlias=True,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,12)))
    S(c,hp,14)
    lid=TH['lid']
    eye(c,512,500,78,90,p['eye'],p['px'],p['py'],skin,False,13,lid,p['brow_a']*.3); eye(c,680,496,76,90,min(1,p['eye']*(1-p['twitch'])),p['px'],p['py'],skin,True,13,lid,-p['brow_a']*.3)
    for (x,y,dx,dy) in ((440,462,-34,-18),(449,440,-28,-32),(464,422,-18,-40)): S(c,quad((x,y),(x+dx*.6,y+dy*.4),(x+dx,y+dy)),6)
    br,ba=p['brow'],p['brow_a']
    n=skia.Path(); n.moveTo(612,574); n.cubicTo(640,606,652,628,628,632); n.quadTo(612,634,604,622); S(c,n,6)
    m=p['mouth']; red=TH['red']
    if p.get('talk') is not None and p['talk']>=0: m='talk'
    if m=='smile':
        l=cub([(486,672),(540,712),(620,716),(696,658),(650,742),(540,748),(486,672)],True); F(c,l,red); S(c,l,6)
    elif m=='lips':
        l=cub([(548,694),(570,668),(588,672),(598,684),(610,670),(632,668),(652,690),(630,724),(570,726),(548,694)],True); F(c,l,red); S(c,l,6); S(c,quad((552,695),(600,704),(648,691)),5)
    elif m=='grin':
        l=cub([(462,650),(530,694),(640,694),(716,640),(700,752),(500,764),(462,650)],True); F(c,l,'#ffffff'); c.save(); c.clipPath(l,skia.ClipOp.kIntersect,True); S(c,quad((478,700),(590,730),(702,694)),5)
        for x in (520,565,610,655): S(c,quad((x,660),(x,705),(x,770)),4)
        c.restore()
        S(c,l,10,red)
    elif m=='talk' and p.get('sad'):
        o=skia.Path(); g=p['talk']; o.moveTo(486,730); o.cubicTo(520,676-8*g,640,670-8*g,700,718); o.cubicTo(690,734+44*g,640,744+50*g,590,744+50*g); o.cubicTo(536,744+50*g,490,744+42*g,486,730); o.close(); F(c,o,'#5d1620'); c.save(); c.clipPath(o,skia.ClipOp.kIntersect,True); c.drawOval(skia.Rect.MakeXYWH(530,740+16*g,120,80),skia.Paint(Color=col('#e4646c'),AntiAlias=True)); S(c,cub([(486,722),(520,672-8*g),(640,666-8*g),(700,710)]),24,'#ffffff'); c.restore(); S(c,o,11,red)
    elif m=='talk':
        g=p['talk']; o=skia.Path(); o.moveTo(492,664); o.cubicTo(550,690,640,690,704,650); o.cubicTo(690,690+70*g,640,706+80*g,592,706+80*g); o.cubicTo(545,706+80*g,505,700+56*g,492,664); o.close(); F(c,o,'#5d1620'); c.save(); c.clipPath(o,skia.ClipOp.kIntersect,True); S(c,cub([(492,668),(550,694),(640,694),(704,654)]),22,'#ffffff'); c.drawOval(skia.Rect.MakeXYWH(545,712+36*g,100,80),skia.Paint(Color=col('#e4646c'),AntiAlias=True)); c.restore(); S(c,o,11,red)
    elif m=='open':
        o=skia.Path(); o.addOval(skia.Rect.MakeXYWH(556,664,86,82)); F(c,o,'#5d1620'); S(c,o,11,red)
    if TH is TH_O:
        for q in ((404,470,392,486,386,506),(406,520,396,530,392,546),(756,470,764,486,766,504)): S(c,quad(q[:2],q[2:4],q[4:]),5)
        for q in ((478,640,470,664,476,690),(714,630,724,652,718,676)): S(c,quad(q[:2],q[2:4],q[4:]),5)
        if not p.get('shades'):
            for x in (510,682): c.drawCircle(x,502,96,skia.Paint(Color=col('#bfe6ff',.22),AntiAlias=True)); c.drawCircle(x,502,96,skia.Paint(Color=K,AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=17)); c.drawCircle(x,502,96,skia.Paint(Color=col('#ff9d2e'),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=8))
    if p.get('shades'):
        for x in (506,684):
            r=skia.Path(); r.addRoundRect(skia.Rect.MakeXYWH(x-88,414+p.get('shy',0),176,168),54,54); F(c,r,'#15151d'); S(c,r,10); S(c,quad((x-50,446+p.get('shy',0)),(x-20,438+p.get('shy',0)),(x-4,444+p.get('shy',0))),9,'#6f7fa6')
        S(c,quad((590,470+p.get('shy',0)),(596,462+p.get('shy',0)),(602,470+p.get('shy',0))),12)
    # fringe
    hf=cub([(560,150),(400,140),(300,240),(290,420),(330,400),(400,350),(470,262),(540,322),(650,330),(720,300),(760,330),(790,400),(796,470),(812,330),(740,160),(560,150)],True)
    if M: hf=cub([(600,120),(420,100),(300,220),(284,430),(280,500),(282,560),(296,600),(312,480),(360,330),(560,268),(650,236),(700,250),(730,310),(770,380),(800,470),(806,560),(850,500),(850,120),(600,120)],True)
    F(c,hf,hair)
    for q in ((350,330,430,230,540,196),(330,372,380,300,452,240),(560,206,660,220,735,280)): S(c,quad((q[0],q[1]),(q[2],q[3]),(q[4],q[5])),6,TH['hairL'])
    S(c,hf,12)
    S(c,quad((452,372-ba),(505,336-br*.2),(566,368+ba)),10,hairD); S(c,quad((632,364+ba-br),(690,328-br),(738,366-ba-br)),10,hairD)
    if M:
        c.drawCircle(706,612,7,skia.Paint(Color=K,AntiAlias=True)); c.drawCircle(300+sw*.2,650,26,skia.Paint(Color=K,AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=15)); c.drawCircle(300+sw*.2,650,26,skia.Paint(Color=col('#ffd15c'),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=7)); c.restore(); LADY_TAIL(c,p,coat); return
    if coat:
        b2=cub([(230,268),(330,320),(700,320),(850,250),(880,214),(800,206),(750,206),(740,80),(720,20),(560,34),(400,6),(352,60),(350,206),(280,212),(200,226),(230,268)],True); F(c,b2,'#7a5a3c'); S(c,b2,13); S(c,quad((352,200),(550,240),(758,200)),34); S(c,quad((352,200),(550,240),(758,200)),22,'#3a2a22')
        c.drawCircle(300+sw*.2,640,17,skia.Paint(Color=col('#ffd15c'),AntiAlias=True)); c.restore(); LADY_TAIL(c,p,coat); return
    bun=skia.Path(); bun.addOval(skia.Rect.MakeXYWH(440+sw*.3,24,210,150)); F(c,bun,hair); S(c,quad((478,110),(540,50),(616,96)),6,TH['hairL']); S(c,quad((500,140),(560,96),(600,140)),6,hairD); S(c,bun,13)
    band=skia.Path(); band.moveTo(478,160); band.quadTo(545,186,616,158); S(c,band,24); S(c,band,12,'#ffd15c')
    for i,(x,y,ex,ey) in enumerate(((470,60,418,18),(630,60,690,14))): S(c,cub([(x,y),(x+(ex-x)*.2,y-40),(x+(ex-x)*.6,y+6),(ex+sw,ey)]),7)
    c.drawCircle(300+sw*.2,640,17,skia.Paint(Color=col('#ffd15c'),AntiAlias=True)); c.drawCircle(300+sw*.2,640,17,skia.Paint(Color=K,AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=6))
    if p.get('veil') is not None:
        v=p['veil']; yb=lerp(300,690,v); z=skia.Path(); z.moveTo(300,250); z.quadTo(540,150,780,250); z.lineTo(800,yb-20); z.quadTo(560,yb+70,276,yb-10); z.close(); c.save(); c.clipPath(z,skia.ClipOp.kIntersect,True); c.drawPaint(skia.Paint(Color=col('#120c1e',.34)))
        for q in range(-20,40): S(c,quad((q*34,100),(q*34+300,450),(q*34+600,800)),2.5,col('#120c1e',.55)); S(c,quad((q*34+600,100),(q*34+300,450),(q*34,800)),2.5,col('#120c1e',.55))
        c.restore(); S(c,quad((276,yb-10),(560,yb+70),(800,yb-20)),9,'#120c1e')
        z=cub([(330,250),(380,170),(700,170),(770,250),(770,290),(330,290),(330,250)],True); F(c,z,'#241b38'); S(c,z,12); [c.drawCircle(400+dx,226+dy,22,skia.Paint(Color=K,AntiAlias=True)) for dx,dy in ((0,0),(26,14),(-20,18))]; [c.drawCircle(400+dx,226+dy,16,skia.Paint(Color=col('#c2255c'),AntiAlias=True)) for dx,dy in ((0,0),(26,14),(-20,18))]
    c.restore()
    LADY_TAIL(c,p,coat)
def LADY_TAIL(c,p,coat):
    if p.get('over'):
        h,a=limb(c,(448,806),p['armL'],140,132,p['bendL']); hand(c,h,a,p['handL'])
    c.restore(); c.restore()

DDEF=dict(eye=.35,px=.4,py=0,brow=0,mouth='flat',step=0,tail=0,hr=0,hold=None,sq=1)
def dog(c,p,t=0):
    """faces right; units like the people, feet at y=1365, about 620 tall"""
    p={**DDEF,**p}; fur='#d79a5b'; dk='#9c6432'; w=lambda q:36*math.sin(p['step']+q); up=lambda q:26*max(0,math.cos(p['step']+q))
    c.save(); c.translate(500,1365); c.scale(1/math.sqrt(p['sq']),p['sq']); c.translate(-500,-1365)
    tw=p['tail']; S(c,cub([(330,1150),(260,1120),(220+tw,1060),(236+tw*1.4,980)]),40); S(c,cub([(330,1150),(260,1120),(220+tw,1060),(236+tw*1.4,980)]),22,dk)
    for x,q in ((372,math.pi),(560,0)): S(c,quad((x,1240),(x+w(q)*.4,1310),(x+w(q),1352-up(q))),34); S(c,quad((x,1240),(x+w(q)*.4,1310),(x+w(q),1352-up(q))),16,dk)
    b=cub([(320,1110),(330,1050),(420,1040),(480,1060),(560,1040),(630,1080),(626,1170),(622,1250),(560,1276),(470,1276),(380,1276),(318,1240),(320,1110)],True); F(c,b,fur); S(c,b,14); S(c,quad((400,1220),(470,1250),(540,1230)),7,dk)
    for x,q in ((410,0),(600,math.pi)): S(c,quad((x,1240),(x+w(q)*.4,1310),(x+w(q),1356-up(q))),36); S(c,quad((x,1240),(x+w(q)*.4,1310),(x+w(q),1356-up(q))),18,fur)
    c.save(); c.translate(560,1050); c.rotate(p['hr']); c.translate(-560,-1050)
    e1=cub([(420,800),(350,800),(310,900),(330,1010),(340,1060),(400,1060),(430,980),(450,920),(450,850),(420,800)],True); F(c,e1,dk); S(c,e1,13)
    h=cub([(540,740),(430,740),(390,840),(400,930),(410,1030),(480,1080),(570,1080),(660,1080),(760,1070),(780,1000),(790,950),(740,920),(700,900),(690,800),(640,740),(540,740)],True); F(c,h,fur); S(c,h,14)
    m=cub([(620,960),(680,930),(770,940),(784,990),(780,1050),(690,1070),(630,1060),(590,1040),(590,980),(620,960)],True); F(c,m,'#f6dfbf'); 
    eye(c,520,890,52,62,p['eye'],p['px'],p['py'],fur,False,10); eye(c,632,886,50,60,p['eye'],p['px'],p['py'],fur,False,10)
    S(c,quad((478,810-p['brow']),(516,790-p['brow']),(556,806-p['brow']*.4)),9); S(c,quad((604,802-p['brow']*.4),(640,786-p['brow']),(674,806-p['brow'])),9)
    n=skia.Path(); n.addOval(skia.Rect.MakeXYWH(728,924,68,50)); F(c,n,K); c.drawCircle(748,940,8,skia.Paint(Color=col('#ffffff'),AntiAlias=True))
    if p['mouth']=='flat': S(c,quad((640,1030),(700,1018),(756,1030)),8)
    elif p['mouth']=='yuck': S(c,cub([(636,1036),(660,1010),(680,1010),(700,1034),(720,1056),(744,1030),(760,1022)]),8); z=skia.Path(); z.addRoundRect(skia.Rect.MakeXYWH(676,1030,44,60),20,20); F(c,z,'#ff7f97'); S(c,z,8)
    if p.get('hat'):
        z=cub([(380,790),(470,840),(620,830),(720,770),(740,740),(690,740),(660,736),(650,640),(600,620),(540,640),(480,620),(430,650),(430,750),(400,750),(360,760),(380,790)],True); F(c,z,'#4a5a8a'); S(c,z,12); S(c,quad((432,744),(540,776),(658,736)),24,'#2b3658')
    c.restore()
    col_=quad((452,1068),(540,1108),(640,1072)); S(c,col_,32); S(c,col_,18,'#ff3b4e'); c.drawCircle(560,1108,16,skia.Paint(Color=K,AntiAlias=True)); c.drawCircle(560,1108,10,skia.Paint(Color=col('#ffd15c'),AntiAlias=True))
    c.restore()

def _h_boss(c,t):
    for s_ in (((300,420),(270,470),(290,600),(330,640),(350,560),(330,470),(320,400)),((770,380),(800,420),(806,500),(786,560),(772,520),(770,440),(764,390))): z=cub([s_[0],*s_[1:4],*s_[4:7]],False); z.close(); F(c,z,'#8d8a94'); S(c,z,11)
    S(c,quad((420,190),(520,120),(640,186)),22); S(c,quad((420,190),(520,120),(640,186)),9,'#8d8a94')
def _f_boss(c,t,p):
    z=cub([(470,672),(510,622),(570,640),(600,660),(640,632),(690,620),(724,664),(690,690),(640,700),(600,684),(560,706),(500,704),(470,672)],True); F(c,z,'#8d8a94'); S(c,z,10)
def _h_steve(c,t):
    z=cub([(300,420),(280,300),(330,190),(430,140),(480,40),(720,20),(790,120),(820,170),(800,230),(770,250),(770,300),(780,350),(772,400),(740,300),(690,270),(560,280),(440,290),(360,310),(345,430),(330,460),(306,460),(300,420)][:19],False); z.close(); F(c,z,'#5a3a22'); S(c,z,13); S(c,quad((420,210),(560,90),(730,120)),8,'#8a5e3a'); S(c,quad((400,260),(540,170),(720,190)),8,'#8a5e3a')
def _f_steve(c,t,p):
    for i in range(34): x=360+(i*61)%380; y=690+(i*37)%84; c.drawCircle(x,y,4,skia.Paint(Color=col('#5a3a22',.6),AntiAlias=True))
def _h_priest(c,t):
    for s_ in (((302,400),(250,440),(262,560),(318,590),(350,520),(330,460),(326,400)),((772,370),(810,410),(816,500),(786,540),(764,500),(770,430),(764,380))): z=cub([s_[0],*s_[1:4],*s_[4:7]],False); z.close(); F(c,z,'#f4f2ee'); S(c,z,11)
def _f_priest(c,t,p):
    for x in (508,683): c.drawCircle(x,494,104,skia.Paint(Color=K,AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=12)); 
    S(c,quad((596,480),(603,472),(610,480)),10)
BOSS=dict(skin='#f3cdb4',suit='#59606e',suitD='#3d434f',tie='#b3122b',belly=.8,hairs=_h_boss,face=_f_boss)
STEVE=dict(skin='#f0c7a2',suit='#2f5fa8',suitD='#1f4378',shirt='#ffffff',tie='#1b2b4a',hairs=_h_steve,face=_f_steve)
PRIEST=dict(skin='#f6d9c6',suit='#2a2433',suitD='#15101c',priest=1,hairs=_h_priest,face=_f_priest)
DEAD=dict(suit='#2b2f3e',suitD='#191c27',tie='#111319',flower=1)
