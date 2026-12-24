"""Blanket War: one bed, one minute, a real cloth"""
import json,sys
from am3film import *
import kit as KT, rig as RG, warsim as WS
sys.path.insert(0,'/home/claude/toonml/war'); import clothpy as CP
TL=json.load(open('/home/claude/toonml/war/tl.json')); D=TL['D']; SIM=np.load(WS.SIMF,mmap_mode='r'); WIDE=W>H
LN='#050505'; NX,NY=CP.NX,CP.NY; SC_=.86; YM,YL=1500,1530
_limb=RG.limb; RG.limb=lambda c,a,h,*k,**q:(a,0) if h is None else _limb(c,a,h,*k,**q)
def st(t,K,d=.12):
    """held poses with a quick eased change (anticipation lives in the keys)"""
    v=K[0][1]
    for t0,x in K[1:]:
        if t<t0: break
        v=lerp(v,x,bk(cl((t-t0)/d),1.4)) if t<t0+d else x
    return v
def pick(t,K): return [x for t0,x in K if t>=t0][-1]
def mixc(a,b,k): return '#'+''.join('%02x'%int(lerp(int(a[i:i+2],16),int(b[i:i+2],16),cl(k))) for i in (1,3,5))
key=WS.key; lx,mx=WS.LX,WS.MX
# ------------------------------------------------ the cast in night clothes
TH_N=dict(RG.TH_L,dress='#7fa8f0',dressD='#4f78c4',shoe='#7fa8f0')
def headt(c,p,x0): c.translate(500,1365); c.scale(1/math.sqrt(p['sq']),p['sq']); c.translate(-500,-1365); c.translate(500,1130); c.rotate(p['lean']); c.translate(-500,-1130); c.translate(x0+p['hx'],760+p['hy']); c.rotate(p['hr']); c.translate(-x0,-760)
def paint_(c,xs):
    for x,sg in xs: [ (S(c,quad((x-44,612+q*34),(x,622+q*34+3*sg),(x+44,610+q*34)),21,LN),S(c,quad((x-42,612+q*34),(x,622+q*34+3*sg),(x+42,610+q*34)),12,'#2f9e57')) for q in (0,1)]
def fixarms(p):
    if p.get('noL'): p['armL']=None; p['handL']='none'
    if p.get('noR'): p['armR']=None; p['handR']='none'
def mikeN(c,p,t):
    p=dict(p); fixarms(p); k=p.get('cold',0); g=p.get('gas',0); p['guy']=dict(skin=mixc(mixc('#f7ede8','#b9d5f2',k*.8),'#c5e08a',g)); 
    for f in ('footL','footR'):
        if p.get('ice'): c.drawCircle(p[f][0]+14,p[f][1],54,blur(pt('#6fd0ff',.8*p['ice']),14))
    mike(c,p,t); c.save(); headt(c,p,500)
    if p.get('war'): paint_(c,((400,1),(742,-1)))
    if k>.35:        # frost on the brows and nose
        for q,(x,y) in enumerate(((462,322),(500,276),(534,318),(672,304),(704,282),(724,342),(612,650),(636,654))): c.drawCircle(x,y,9*k,pt('#ffffff',.95))
    c.restore()
def lindaN(c,p,t):
    p=dict(p); fixarms(p); linda(c,p,t,TH_N); c.save(); headt(c,p,505)
    if p.get('war'):
        paint_(c,((400,1),(716,-1))); z=quad((292,330),(520,262),(800,322)); S(c,z,60); S(c,z,42,'#e3263e'); z=cub([(300,316),(230,300),(170,330),(120,300+14*math.sin(t*7)),(150,350),(200,376),(290,356)],False); F(c,z,'#e3263e'); S(c,z,11); z=cub([(300,340),(240,370),(210,430),(160,440+12*math.sin(t*7+1)),(210,470),(260,440),(310,366)],False); F(c,z,'#b3122b'); S(c,z,11)
    c.restore()
# ------------------------------------------------ the bed from above
def bedn(c,r):
    floor_(c,-420,1500); bedbody(c,r); vign(c,'#04041c',.45)
def floor_(c,X0,X1):
    for y in range(-240,2700,120): c.drawRect(skia.Rect.MakeLTRB(X0,y,X1,y+120),pt(('#3a2c6a','#423277','#36285f')[(y//120)%3])); c.drawLine(X0,y,X1,y,pt('#1b1238',1,StrokeWidth=7)); [c.drawLine(x+(y//120)%3*190,y,x+(y//120)%3*190,y+120,pt('#1b1238',1,StrokeWidth=6)) for x in range(X0,X1,430)]
    c.drawOval(skia.Rect.MakeLTRB(-260,1500,1340,2560),pt(LN)); [c.drawOval(skia.Rect.MakeLTRB(-260+k,1500+k*.8,1340-k,2560-k*.8),pt(cc)) for k,cc in ((16,'#c9598f'),(70,'#ffd9a0'),(96,'#c9598f'),(190,'#a84378'),(204,'#c9598f'))]
def bedbody(c,r):
    c.drawRoundRect(skia.Rect.MakeLTRB(-20,170,1130,2030),50,50,blur(pt('#05031a',.7),34)); rr(c,4,96,1072,170,46,'#7d4f34',LN,17); [rr(c,40+q*170,126,150,96,26,'#96623f','#5a341f',7) for q in range(6)]
    q=skia.Rect.MakeLTRB(34,214,1046,1986); c.drawRoundRect(q,44,44,skia.Paint(Shader=lin((0,214),(0,1986),['#f4f3fd','#dcdbf3','#c7c6e8']),AntiAlias=True)); c.drawRoundRect(q,44,44,pt(LN,1,Style=skia.Paint.kStroke_Style,StrokeWidth=17))
    for k in range(26):      # a slept-in sheet
        x,y=90+r.random()*900,700+r.random()*1200; a_=r.uniform(-.9,.9)+(1.57 if k%3 else 0); l=r.uniform(70,210); x2,y2=x+l*math.cos(a_),y+l*math.sin(a_); c.save(); c.clipRect(skia.Rect.MakeLTRB(48,230,1032,1970)); S(c,quad((x,y),((x+x2)/2+26,(y+y2)/2-20),(x2,y2)),20,col('#8f8dc6',.26)); S(c,quad((x+6,y-12),((x+x2)/2+32,(y+y2)/2-32),(x2+6,y2-12)),10,col('#ffffff',.8)); c.restore()
    for x in (66,556):
        z=cub([(x,330),(x+20,246),(x+110,262),(x+200,256),(x+300,244),(x+420,250),(x+424,340),(x+406,480),(x+424,560),(x+404,646),(x+300,632),(x+200,626),(x+100,642),(x+14,642),(x+12,540),(x,330)],True); c.drawPath(z,blur(pt('#5f5aa0',.55),16)); c.drawPath(z,skia.Paint(Shader=rad((x+190,410),330,['#ffffff','#f3f1ff','#c9c6ea'],[0,.55,1]),AntiAlias=True)); S(c,z,14)
        for a_,b_ in (((x+30,300),(x+96,340)),((x+392,300),(x+330,342)),((x+30,600),(x+100,560)),((x+392,602),(x+330,560))): S(c,quad(a_,((a_[0]+b_[0])/2,(a_[1]+b_[1])/2-10),b_),7,'#a5a1d2')
def stand_(c,x,side):
    c.drawRoundRect(skia.Rect.MakeXYWH(x-24,250,350,330),26,26,blur(pt('#05031a',.6),24)); rr(c,x,220,310,310,22,'#7d4f34',LN,15); rr(c,x+22,242,266,266,14,'#96623f','#5a341f',7)
    lx_=x+112 if side<0 else x+198; [c.drawCircle(lx_,336,q,pt(cc)) for q,cc in ((104,LN),(90,'#ffd98a'),(60,'#fff0c4'),(24,'#ffffff'))]; [L(c,lx_+62*math.cos(q),336+62*math.sin(q),lx_+88*math.cos(q),336+88*math.sin(q),5,'#d9a650') for q in np.linspace(0,6.28,17)]
    if side<0: rr(c,x+190,400,96,110,10,'#e8437a',LN,10); rr(c,x+204,414,68,82,6,'#ff7fae'); heart(c,x+238,452,.55)
    else: c.drawCircle(x+70,440,46,pt(LN)); c.drawCircle(x+70,440,35,pt('#bfe6ff')); c.drawCircle(x+60,430,12,pt('#ffffff')); c.save(); c.translate(x+190,474); c.rotate(-14); rr(c,-32,-26,104,56,12,'#1d1a26',LN,8); c.restore()
def slip_(c,x,y,r,cc,cd):
    for q in (0,1): c.save(); c.translate(x+q*92,y+q*26); c.rotate(r+q*16); c.drawOval(skia.Rect.MakeXYWH(-40,-84,84,176),blur(pt('#05031a',.6),10)); z=cub([(0,-88),(44,-84),(46,-10),(34,40),(30,92),(-30,92),(-34,40),(-46,-10),(-44,-84),(0,-88)],True); F(c,z,cd); S(c,z,13); z=cub([(0,-90),(50,-86),(50,-20),(38,6),(10,-8),(-10,-8),(-38,6),(-50,-20),(-50,-86),(0,-90)],True); F(c,z,cc); S(c,z,12); c.drawCircle(0,-46,14,pt('#ffffff',.85)); c.restore()
def bednw(c,r):
    for q,x in enumerate(range(-960,2080,150)):
        cc=('#6a4468','#754c70','#613e62','#704769')[(q*3)%4]; c.drawRect(skia.Rect.MakeXYWH(x,60,150,2300),pt(cc))
        for k in range(7): x0=x+14+r.random()*122; y0=60+r.random()*2100; l=r.uniform(160,520); S(c,quad((x0,y0),(x0+r.uniform(-9,9),y0+l/2),(x0+r.uniform(-4,4),y0+l)),4,col('#3b2142',.45))
        for y in range(60+(q*37%5)*230,2400,1150): c.drawLine(x,y,x+150,y,pt('#2a1533',1,StrokeWidth=7)); [c.drawCircle(x+xx,y+yy,5,pt('#2a1533')) for xx in (24,126) for yy in (-20,20)]
        c.drawLine(x,60,x,2400,pt('#2a1533',1,StrokeWidth=7)); c.drawLine(x+6,60,x+6,2400,pt('#9a6c92',.5,StrokeWidth=4))
    c.drawOval(skia.Rect.MakeLTRB(-430,1500,1510,2560),pt(LN)); [c.drawOval(skia.Rect.MakeLTRB(-430+k,1500+k*.7,1510-k,2560-k*.7),pt(cc)) for k,cc in ((16,'#c9598f'),(80,'#ffd9a0'),(108,'#c9598f'),(210,'#a84378'),(226,'#c9598f'))]
    stand_(c,-370,-1); stand_(c,1140,1); slip_(c,-250,1010,-18,'#ff8fb8','#ffd3e2'); slip_(c,1270,1560,20,'#5aa0e0','#a9d2f5'); bedbody(c,r); glow(c,1338,336,620,'#ffb45c',.50); glow(c,-258,336,420,'#ffb45c',.26)
    c.drawPaint(skia.Paint(Shader=rad((540,1000),1900,[('#04041c',0),('#04041c',0),('#04041c',.62)],[0,.5,1])))
if WIDE: from sets import surf; Lo.SETS['bednw']=surf(bednw,3000,2300,1.35,960,-60)
BX,BY=-330,1690
def basket(c,t):
    c.drawOval(skia.Rect.MakeXYWH(BX-235,BY-60,480,210),blur(pt('#05031a',.7),20)); [c.drawOval(skia.Rect.MakeXYWH(BX-a_,BY-b_,2*a_,2*b_),pt(cc)) for a_,b_,cc in ((225,104,LN),(210,90,'#8a5a34'),(176,64,'#e3263e'),(160,52,'#ff6f7d'))]
    if t<48.9:
        e=st(t,[(0,0),(1.0,.3),(3,0),(14.60,1),(17,.6),(18.7,1),(21,.4),(23.3,.9),(24.9,1),(29,.8),(36.02,1),(40,.6)]); up=9*math.exp(-6*max(0,t-14.6))*(t>14.6)+14*math.exp(-6*max(0,t-36.02))*(t>36.02)
        lit(c,dog,DG(eye=e,px=.8,py=-.6,hr=4*math.sin(t*1.3),brow=14 if e>.7 else 0,tail=0,mouth='yuck' if 24.9<t<28.5 else 'flat'),t,BX-15,BY+118-up*3,.46,False,side=1,a=.3,feet=False)
    z=cub([(BX-222,BY+6),(BX-214,BY+128),(BX-90,BY+150),(BX,BY+150),(BX+90,BY+150),(BX+214,BY+128),(BX+222,BY+6),(BX+150,BY+74),(BX-150,BY+74),(BX-222,BY+6)],True); F(c,z,'#a8703f'); S(c,z,15); [S(c,quad((BX-170+q*56,BY+62),(BX-150+q*56,BY+92),(BX-172+q*56,BY+122)),8,'#6d4224') for q in range(7)]
Lo.bedn=bedn
_im=[None]
def Cw(p): cx,cy=OVC; k=1+p[2]*.00042; return (cx+(p[0]-cx)*k,cy+(p[1]-cy)*k)
OVC=[540,960]
def P3(t): i=min(int(t*FPS),len(SIM)-2); u=t*FPS-i; return SIM[i]*(1-u)+SIM[i+1]*u
def cloth(c,t,sh=1):
    pos=P3(t); m=c.getTotalMatrix(); M=(m.getScaleX(),m.getSkewX(),m.getTranslateX(),m.getSkewY(),m.getScaleY(),m.getTranslateY()); im,mask=CP.draw(pos,M,WS.CUTJ if t>=WS.RIP else None,W,H); z=math.hypot(M[0],M[3]); c.save(); c.resetMatrix()
    q=cv2.resize(mask,(W//4,H//4),interpolation=cv2.INTER_AREA); q=cv2.GaussianBlur(cv2.dilate(q,np.ones((3,3))),(0,0),5.0*z); a=np.zeros((H//4,W//4,4),np.uint8); a[...,3]=(q*.55).astype(np.uint8); a[...,2]=a[...,3]//9
    c.drawImageRect(skia.Image.fromarray(a.copy(),colorType=skia.kRGBA_8888_ColorType,copy=True),skia.Rect.MakeXYWH(-14*z,20*z,W,H),LQ); c.restore()
    if t>=WS.RIP:            # loose threads on the torn edge
        for j in range(1,NY-1):
            for s_ in (0,1):
                k=j*NX+WS.CUTJ[j]-1+s_; p,q_=pos[k],pos[k-1 if s_==0 else k+1]; dx,dy=p[0]-q_[0],p[1]-q_[1]; l=math.hypot(dx,dy)+1e-3; L_=20+16*abs(math.sin(j*2.3+s_)); w_=8*math.sin(t*5+j); a_=Cw(p); S(c,quad(a_,(a_[0]+dx/l*L_*.6+w_*.4,a_[1]+dy/l*L_*.6-6),(a_[0]+dx/l*L_,a_[1]+dy/l*L_+w_+9*math.sin(j*4))),5,('#d3293f','#f6d9ae','#4a1a42')[j%3])
    c.save(); c.resetMatrix(); c.drawImage(skia.Image.fromarray(im,colorType=skia.kRGBA_8888_ColorType,copy=True,),0,0) ; c.restore(); return pos
# ------------------------------------------------ who holds what (grip number, person, arm)
HOLD=[(0,'L',0),(1,'L',1),(2,'M',0),(3,'M',1),(4,'M',0),(5,'L',0),(6,'L',1),(7,'M',0),(8,'M',1),(9,'L',0),(10,'L',1),(11,'L',0),(12,'L',0),(13,'L',0),(14,'M',0),(15,'L',0),(16,'M',0),(17,'L',0),(18,'L',1),(19,'M',0),(20,'M',1),(21,'L',0),(22,'M',0)]
SHO={('M',0):(432,790,150,152,1),('M',1):(566,800,128,110,1),('L',0):(448,806,140,140,1),('L',1):(560,806,140,140,-1)}
def held(t,who): return {arm:g for g,w,arm in HOLD if w==who and WS.GR[g][0]-.14<=t<min(WS.GR[g][1],99)+.12}
def arms(c,t,who,pos,x,y,flip,rot,yoff=0):
    for arm,g in held(t,who).items():
        t0,t1=WS.GR[g][0],WS.GR[g][1]; q=Cw(pos[WS.GR[g][2]].mean(0)); k=ez(seg(t,t0-.14,t0))*(1-ez(seg(t,t1,t1+.12))); r0=(x+(-20 if arm else 20),1190); h=(lerp(r0[0],q[0],k),lerp(r0[1],q[1],k)); a=SHO[(who,arm)]; an=-math.radians(rot); px,py=x,y-420; dx,dy=h[0]-px,h[1]-py; h=(px+dx*math.cos(an)-dy*math.sin(an),py+dx*math.sin(an)+dy*math.cos(an))
        lh=(500+(h[0]-x)/(-SC_ if flip else SC_),1365+(h[1]-y)/SC_); c.save(); turn_(c,x,y,rot); c.translate(x,y); c.scale(-SC_ if flip else SC_,SC_); c.translate(-500,-1365); hh,aa=_limb(c,a[:2],lh,a[2],a[3],a[4]); hand(c,hh,aa,'fist',sc=1.15); c.restore()
def turn_(c,x,y,rot): c.translate(x,y-420); c.rotate(rot); c.translate(-x,-(y-420))
# ------------------------------------------------ acting
def EM(t): return KT.env_(t,'mike')
def EL(t): return KT.env_(t,'linda')
def cold(t): return st(t,[(0,0),(.9,.35),(2.0,.8),(9.4,.3),(10.4,0),(14.9,.5),(16.6,.9),(20.2,.2),(21.5,0),(27.6,.4),(29.1,0),(38.3,.5),(46,0),(52.6,.6),(53.6,1)],.6)
def MP(t):
    e=EM(t); ex=(.45<t<9.35) or (14.4<t<20.0) or (27.35<t<29.1) or (35.95<t<38.2) or t>52.1; war=29.1<t<38.24; sh=cold(t) if ex else cold(t)*.4
    p=P(noblink=0,smirk=0,eye=st(t,[(0,0),(.42,.0),(1.75,.32),(2.15,.0),(2.45,.55),(2.95,1),(3.5,.8),(6.4,.62),(7.95,.8),(10.35,.5),(10.75,0),(14.44,1),(16.0,.95),(16.95,.55),(18.62,.8),(19.9,.7),(20.35,0),(21.9,0),(22.95,.35),(23.7,.75),(24.5,1),(25.2,.95),(25.55,.6),(26.0,1),(26.7,.35),(26.95,1),(27.8,.9),(29,.6),(31.2,.75),(34.1,.5),(36,1),(38.2,.7),(40.9,.75),(44.0,.9),(45.9,.0),(50.6,0),(51.5,.5),(52.35,1),(55.0,.9),(55.55,1),(57.9,.62)]),
      px=st(t,[(0,0),(2.45,-.1),(2.95,.1),(3.45,.75),(6.9,.6),(7.5,.12),(8.1,.7),(14.44,.8),(16.9,.75),(19.9,.2),(23.0,.5),(24.4,.75),(25.2,.35),(26.9,.7),(27.9,.75),(31,.85),(36,0),(38.2,.75),(40.9,.1),(41.7,.75),(43.4,.75),(51.5,0),(52.35,.2),(53.1,.75),(57.0,.75),(57.75,.08)]),
      py=st(t,[(0,0),(2.95,.75),(3.45,0),(7.5,0),(16.9,0),(23.0,.7),(25.2,.5),(26.0,0),(39,.6),(40.5,.0),(52.35,.85),(53.1,0)]),
      brow=st(t,[(0,0),(1.75,14),(2.95,46),(3.5,30),(7.45,6),(8,20),(10.75,0),(14.44,56),(16.9,2),(18.62,20),(20.35,4),(23.0,16),(24.4,44),(25.55,20),(26,52),(26.95,58),(28,34),(29.1,-4),(36,60),(38.2,34),(41.7,46),(44,54),(45.9,6),(51.5,20),(52.35,56),(55.5,58),(57.8,10)]),
      brow_a=st(t,[(0,0),(1.75,-10),(3.5,-8),(7.45,0),(16.9,22),(18.62,0),(24.4,-10),(26.95,-10),(29.1,26),(36,0),(38.2,-14),(45.9,0),(55.5,0)]))
    m=pick(t,[(0,'open'),(.42,'flat'),(1.0,'worry'),(2.95,'open'),(3.4,'worry'),(6.4,'flat'),(8.0,'grit'),(9.9,'smirk'),(11.2,'open'),(14.44,'open'),(16.1,'grit'),(16.95,'smirk'),(18.62,'smirk'),(20.2,'flat'),(21.6,'open'),(23.0,'flat'),(24.4,'open'),(25.2,'flat'),(25.5,'worry'),(26.95,'open'),(27.9,'worry'),(29.1,'grit'),(36,'open'),(38.2,'worry'),(44.0,'open'),(44.35,'smirk'),(45.9,'smirk'),(47.0,'open'),(50.7,'flat'),(52.35,'open'),(53.0,'worry'),(56.7,'open'),(57.75,'flat')])
    p['mouth']=m; p['smirk']=1 if m=='smirk' else 0; sn=.5+.5*math.sin(t*2.6)
    p['m']={True:.25+.35*sn}.get(m=='open' and p['eye']<.1,.7)
    if e>.07: p['mouth']='talk'; p['smirk']=0; p['m']=e*(.55 if t<7 else 1)
    p['sad']=3<t<7 or 25<t<27 or 41.5<t<44 or 55<t<57
    p['hr']=st(t,[(0,-7),(1.75,-2),(2.95,6),(3.5,3),(7.45,0),(8,2),(10.75,-9),(14.44,3),(16.95,3),(18.62,4),(20.35,-9),(23,2),(24.4,-4),(25.55,5),(26.95,-10),(28,7),(29.1,3),(36,0),(38.2,5),(40.9,0),(41.7,8),(45.9,10),(52.35,6),(53.2,9),(55.5,-4),(57.8,0)],.22)
    p['hy']=-14*max(0,math.sin(2*math.pi*(t-2.95)*1.6))*(2.95<t<3.26)-26*math.exp(-6*max(0,t-14.44))*(t>14.44)-22*math.exp(-6*max(0,t-26.95))*(t>26.95)+7*math.sin(t*22)*(25.25<t<25.7)
    p['hx']=5.5*sh*math.sin(t*73)+(4*math.sin(t*61)*WS.strain(t))
    p['cold']=cold(t); p['gas']=st(t,[(0,0),(25.0,.85),(27.6,.3),(29,0)],.8); p['war']=war; p['pot']=war; p['sweat']=1.2 if (25.9<t<27.6 or 31<t<36 or 43.1<t<44) else 0; p['vein']=1.4 if 33<t<36 else None
    p['blush']=st(t,[(0,0),(42,.5),(44.1,1),(52,0)],.4); p['hair']=st(t,[(0,.15),(14.44,1),(16.8,.5),(20.3,.2),(26.95,1),(29,.3),(38.2,.5),(46,.2)],.2)
    if ex: s_=6*sh*math.sin(t*67); kn=ez(seg(t,1.3,2.0))*(1-ez(seg(t,16.95,17.2))) if t<20 else 1; p.update(over=1,armL=(596+s_,905),bendL=1,handL='open',armR=(420-s_,890),bendR=1,handR='open',footL=(lerp(412,430,kn),lerp(1362,1286,kn)+s_*.5),footR=(lerp(582,596,kn),lerp(1360,1292,kn)-s_*.5))
    else: p.update(armL=(430,1000),armR=(560,990))
    if 14.5<t<16.6 or 36.1<t<38.2: p.update(over=1,armL=(250,640),armR=(770,620),handL='open',handR='open',bendL=1,bendR=-1,footL=(330,1300),footR=(690,1290))
    if 2.95<t<3.4: p.update(armL=(420,900),armR=(700,900),handL=p['handR'],bendR=-1)
    f=WS.foot(t)
    if f: p.update(footL=(500+(MX_(t)-f)/SC_,1400-60*seg(t,16.9,17.2)),ice=1)
    p['blush']=cl(p['blush']); p['hair']=max(0,p['hair'])
    h=held(t,'M'); p['noL']=0 in h; p['noR']=1 in h
    if t<14.4 or t>19.9:
        if not ex: p['noR']=p['noR'] or 0
    return p
def MX_(t): return mx(t)
def LPR(t):
    e=EL(t); ex=(9.6<t<11.25) or (19.95<t<22.4 and False) or (36<t<38.2) or t>52.1
    p=LP(eye=st(t,[(0,0),(.12,.5),(.32,.38),(1.0,0),(4.9,0),(5.25,.34),(5.9,0),(7.62,.0),(8.75,0),(9.95,0),(10.62,.75),(10.95,.45),(11.3,0),(14.38,.5),(14.8,0),(16.2,0),(18.62,1),(20.0,.75),(20.3,.34),(22.4,.36),(23.0,0),(23.2,.12),(24.4,0),(25.2,0),(26.9,.45),(27.55,0),(27.75,.4),(28.75,0),(29.1,.4),(34.8,.3),(36,1),(38.2,.45),(39.0,.5),(41.6,.4),(42.9,.55),(43.3,.34),(44.5,.4),(46.2,0),(50.7,0),(51.55,.6),(52.35,1),(53.0,.42),(55.1,.4),(56.5,.5),(57.0,.42),(57.9,0)]),
      px=st(t,[(0,.6),(5.25,.8),(10.62,.2),(10.95,.7),(18.62,0),(20.0,.8),(22.4,.75),(22.75,0),(26.9,.7),(27.75,.7),(29.1,.85),(36,0),(38.2,0),(40.4,.6),(41.6,.7),(43.3,-.5),(43.7,.7),(51.55,0),(52.35,.2),(53.0,.6),(55.2,-.3),(56.5,.75),(57.0,.7)]),
      py=st(t,[(0,0),(38.2,.6),(40.6,0),(52.35,.8),(53,0)]),
      brow=st(t,[(0,4),(.12,18),(1,2),(5.25,20),(5.9,2),(10.62,24),(11.3,0),(14.38,-4),(14.8,8),(18.62,58),(20.0,10),(20.3,-6),(22.4,20),(23.2,30),(24.4,10),(26.9,0),(27.75,24),(29.1,-6),(36,58),(38.2,24),(42.9,30),(43.3,4),(46.2,8),(51.55,20),(52.35,52),(53,16),(56.5,30)]),
      brow_a=st(t,[(0,0),(.12,16),(1,0),(10.62,20),(11.3,0),(14.38,24),(14.8,0),(20.3,28),(22.4,20),(23.2,-10),(24.4,0),(26.9,22),(27.75,10),(29.1,28),(36,0),(38.2,-18),(41.6,0),(43.3,16),(46.2,0),(53,0),(57,14)]))
    p['mouth']=pick(t,[(0,'lips'),(.12,'smile'),(5.9,'smile'),(7.6,'smile'),(9.3,'lips'),(11.3,'lips'),(14.38,'grin'),(14.8,'smile'),(18.3,'lips'),(18.62,'open'),(20.2,'lips'),(22.55,'smile'),(23.0,'lips'),(24.4,'smile'),(26.9,'grin'),(28.8,'smile'),(29.1,'lips'),(33.4,'grin'),(36,'open'),(38.2,'lips'),(44.3,'smile'),(51.5,'lips'),(52.35,'open'),(53,'lips'),(55.1,'lips'),(56.6,'smile')])
    p['talk']=e*(1.25 if 18.9<t<20.2 else 1) if e>.07 else -1
    p['sad']=39<t<41.2 or 18.6<t<20.25
    p['hr']=st(t,[(0,6),(.12,0),(1,8),(5.25,2),(5.9,8),(7.6,8),(10.62,0),(11.3,9),(14.38,-4),(14.8,9),(18.62,-3),(20.3,4),(22.75,0),(24.4,7),(26.9,0),(28.8,8),(29.1,-3),(36,0),(38.2,-6),(41.6,3),(43.3,-5),(44.4,6),(46.2,7),(52.35,0),(53.2,4),(57,6),(57.9,9)],.22)
    sq=st(t,[(0,1),(18.62,1.05),(19.05,1),(23.2,.985),(24.3,1)],.08); p['sq']=sq; p['hy']=-52*ez(seg(t,18.62,18.76))*(1-ez(seg(t,20.0,20.35)))-40*math.exp(-5*max(0,t-18.62))*(t>18.62)-16*(EL(t) if 18.9<t<20.2 else 0)+4*math.sin(t*26)*(23.15<t<24.35)-10*math.exp(-6*max(0,t-10.62))*(t>10.62)
    p['hx']=(7*math.sin(t*81)*(1-seg(t,19.6,20.2)) if 18.62<t<20.2 else 0)+4*math.sin(t*57+1)*WS.strain(t)+3*cold(t)*math.sin(t*69)*(t>38.2)
    p['blush']=st(t,[(0,.6),(23.1,1.3),(26,.6),(42.9,1.1),(52,.6)],.4); p['war']=29.1<t<38.24; p['noblink']=t<.4 or 18.6<t<20.2
    if ex: s_=4*math.sin(t*63)*(t>52); p.update(over=1,armL=(590+s_,930),armR=(430-s_,930),bendL=1,bendR=1,handL='open',handR='open')
    else: p.update(armL=(440,1000),armR=(570,1000),bendR=1)
    if 36.1<t<38.2: p.update(armL=(250,640),armR=(760,620),bendL=1,bendR=-1,footL=(360,1300),footR=(680,1290))
    p['blush']=cl(p['blush'],0,1.4)
    h=held(t,'L'); p['noL']=0 in h; p['noR']=1 in h; return p
def mrot(t): x=mx(t); return (cl((x-930)/420)*46 if x>930 and (14<t<17 or 35.9<t<39) else 0)+.030*WS.tug(t)+(4 if 27.3<t<29 else 0)
def lrot(t): x=lx(t); return (-cl((250-x)/500)*46 if t>35.9 and x<250 else 0)+.030*WS.tug(t)
def zz(c,t,x,y,s,t0,dir_=1):
    for q in range(3):
        u=((t-t0)*.45+q/3)%1
        if t-t0>q*.7 and u<.92: c.save(); c.translate(x+dir_*80*u,y-250*u); c.rotate(-10+22*u); text(c,'Z',0,0,(40+74*u)*s,'#ffffff',LN,13*s); c.restore()
def flake(c,x,y,r,a): c.save(); c.translate(x,y); c.rotate(r*40); [ (c.rotate(60),S(c,skia.Path().moveTo(0,0).lineTo(0,-r),6,col('#ffffff',a)),S(c,quad((-r*.3,-r*.9),(0,-r*.55),(r*.3,-r*.9)),5,col('#ffffff',a))) for _ in range(6)]; c.restore()
def breath(c,t,x,y,k,d_):
    u=(t*.9)%1; k>.3 and [c.drawCircle(x+d_*(20+90*u+q*22),y-70*u-q*12,(14+34*u)*(1-.15*q),blur(pt('#ffffff',.55*(1-u)*k),9)) for q in range(3)]
def gas(c,t):
    for q in range(16):
        u=(t-24.35-q*.10)/1.9
        if not 0<u<1: continue
        x0=560+(q*83)%300; x=lerp(x0,800+90*math.sin(q*2.1),u)+34*math.sin(u*7+q); y=lerp(1075,560,u**.8); r=26+72*u; a=.34*math.sin(math.pi*u)**.7
        c.drawCircle(x,y,r,blur(pt('#9bd13c',a),11)); c.drawCircle(x-r*.25,y-r*.28,r*.45,blur(pt('#e2f59a',a*.8),7))
    for q in range(4):
        u=(t-24.7-q*.16)/1.7
        if 0<u<1: y=1040-430*u; S(c,cub([(660+q*76,y+130),(620+q*76,y+90),(700+q*76,y+60),(660+q*76,y+20)]),11,col('#5f9a1e',.75*math.sin(math.pi*u)))
def feather(c,x,y,r,a,s=1): c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); z=cub([(0,-46),(26,-30),(24,20),(0,44),(-24,20),(-26,-30),(0,-46)],True); F(c,z,col('#ffffff',a)); S(c,z,6,col(LN,a)); S(c,quad((0,-34),(4,0),(0,62)),5,col('#9a97c8',a)); c.restore()
def after_rip(c,t):
    a=t-36.0
    for q in range(22):
        an=q*2.4; v=520+260*math.sin(q*1.7); k=1-math.exp(-3.2*a); x=540+v*math.cos(an)*k+26*math.sin(a*3+q); y=1120+v*.8*math.sin(an)*k+120*a*a*.22*(1+q%3*.3)-60*k
        if q%2: feather(c,x,y,q*40+80*math.sin(a*2.4+q),cl(3.0-a),.75+.1*(q%3))
        else: S(c,quad((x,y),(x+14*math.sin(q+a*4),y+16),(x+4,y+34)),7,('#d3293f','#f6d9ae','#4a1a42')[q%3])
def room_(c,t):
    im,b,r=Lo.st('bednw' if WIDE else 'bedn'); c.drawImageRect(im,r,LQ)
def dogm(c,t):
    if not 48.9<t<53.1: return
    g=(P3(t)[WS.GR[25][2]+WS.GR[26][2]].mean(0)); up=bk(seg(t,49.0,49.35),1.2); s_=.82; jerk=sum(math.exp(-9*max(0,t-q))*(t>q) for q in (50.35,51.15))
    if t<49.9: gx,gy=530,lerp(2300,1880,up)
    else: gx,gy=g[0],g[1]+14
    c.save(); lit(c,dog,DG(eye=pick(t,[(0,.9),(49.9,.5),(51.0,.35)]),px=pick(t,[(0,.0),(49.4,.5)]),py=pick(t,[(0,-.5),(49.4,-.3)]),brow=14 if t<49.9 else -6,tail=26*math.sin(t*15),hr=(3*math.sin(t*6) if t<49.9 else 8*math.sin(t*19)*(t<52)-10*jerk),mouth='flat'),t,gx-190*s_,gy+365*s_+30,s_,False,side=1,a=.3); c.restore()
def bedf(c,t,a,d):
    cx,cy,z,rot=OV_=KT.OV[0] or (540,960,1,0); OVC[:]=[cx,cy]; c.save(); cam(c,cx,cy,z,rot); room_(c,t); X,Y=mx(t),lx(t); mr,lr=mrot(t),lrot(t); mp,lp=MP(t),LPR(t); yM=YM+(-34 if False else 0); kw=dict(side=1,warm_='#cfe0ff',dark=SL,feet=False)
    def M_():
        c.drawOval(skia.Rect.MakeXYWH(X-190,yM-820,390,360),blur(pt('#3a3580',.45),24)); c.save(); turn_(c,X,yM,mr); lit(c,mikeN,mp,t,X,yM,SC_,True,a=.34,**kw); c.restore()
    def L_():
        c.drawOval(skia.Rect.MakeXYWH(Y-190,YL-830,390,360),blur(pt('#3a3580',.45),24)); c.save(); turn_(c,Y,YL,lr); lit(c,lindaN,lp,t,Y,YL,SC_,False,a=.32,**kw); c.restore()
    WIDE and basket(c,t); M_(); L_(); pos=cloth(c,t)
    if 23.9<t<27.2: gas(c,t)
    f=WS.foot(t)
    if f:
        k=ez(seg(t,16.95,17.2))*(1-ez(seg(t,18.9,19.0))); c.drawCircle(f,1460,250,skia.Paint(Shader=rad((f,1460),250,[('#8fe0ff',.95*k),('#4fb4ff',.5*k),('#4fb4ff',0)],[0,.45,1]),BlendMode=skia.BlendMode.kScreen)); [flake(c,f+150*math.cos(q*1.3+t*2)*(.5+.5*math.sin(q*2+t)),1460+130*math.sin(q*1.9+t*1.7),20+q%3*8,k) for q in range(7)]
        S(c,quad((f-46,1500),(f-60,1430),(f-20,1404)),12,col(LN,.8*k)); [c.drawCircle(f-34+q*22,1400-8*math.sin(q*.9),12-q,pt(LN,.8*k)) for q in range(4)]
    arms(c,t,'L',pos,Y,YL,False,lr); arms(c,t,'M',pos,X,yM,True,mr)
    if 15.30<t<16.35 and not WIDE:        # a hand finds the edge of the mattress
        k=bk(seg(t,15.30,15.42),1.5)*(1-seg(t,16.2,16.35)); hx_=lerp(1230,1004,k); hh,aa=_limb(c,(1240,1290),(hx_,1150),190,190,-1,13); hand(c,hh,aa,'open',sc=1.5)
    if 18.60<t<20.2:         # the shock
        k=1-seg(t,19.7,20.2); [ (lambda r1,r2,an:S(c,skia.Path().moveTo(Y+r1*math.cos(an),760+r1*math.sin(an)).lineTo(Y+r2*math.cos(an),760+r2*math.sin(an)),14,col('#c9f0ff',k)))(290+14*math.sin(t*50+q),360+30*math.sin(t*37+q*2),q*.42) for q in range(15)]
    cd=cold(t); 1.6<t<9 and breath(c,t,X-60,YM-640,cd,-1); 16.7<t<18.6 and breath(c,t,X-60,YM-640,cd,-1); 38.4<t<45 and (breath(c,t,X-60,YM-640,cd,-1),breath(c,t+.5,Y+70,YL-640,cd,1)); t>53 and (breath(c,t,X-60,YM-640,cd,-1),breath(c,t+.5,Y+70,YL-640,cd,1))
    if t<.4: zz(c,t+3,930,560,1,0)
    if t<.1 or 1.3<t<5.2: zz(c,t,140,560,.9,1.3 if t>1 else -4,-1)
    if 11.5<t<14.4: zz(c,t,140,560,1,11.5,-1); zz(c,t+.6,930,560,1,11.9)
    if 14.9<t<16.6: zz(c,t,140,560,1,14.9,-1)
    if 21.6<t<23: zz(c,t,930,560,1,21.6)
    if 28.75<t<29.1: zz(c,t+3,140,560,1,28.75,-1)
    if 46.4<t<49.4:
        zz(c,t,120,590,.9,46.4,-1); zz(c,t+.5,960,590,.9,46.8); [heart(c,540+60*math.sin(q*2+t*2),430-190*((t*.45+q/3)%1),1.0+.5*(q%2),math.sin(math.pi*((t*.45+q/3)%1))) for q in range(3) if t-46.5>q*.6]
    if 36.0<=t<38.24: after_rip(c,t)
    dogm(c,t); c.restore()
    k=.46 if t<29 or t>38.2 else .40; c.save(); c.scale(W/1080,H/1920); lamp3(c,t,k); c.restore()
    if 29.1<t<36.0: c.save(); c.scale(W/1080,H/1920); c.drawPaint(skia.Paint(Shader=rad((540,900),1200,[('#ff3a1e',0),('#ff3a1e',.10+.16*WS.strain(t)),('#7a0a12',.32+.18*WS.strain(t))],[0,.6,1]))); c.restore()
    if 36.0<=t<37.0:         # RIIIP
        a_=t-36.0; k=bk(cl(a_/.12),2.2); o=1-seg(t,36.75,37.0); c.saveLayer(None,skia.Paint(Alphaf=o)); c.save(); c.translate(W/2+9*math.sin(a_*90)*(1-cl(a_/.5)),880 if not WIDE else 500); c.rotate(-7); c.scale(k,k); w='RIIIIIP!'; f_=skia.Font(TF,250); x=-f_.measureText(w)/2*.86
        for q,ch in enumerate(w): wd=f_.measureText(ch); text(c,ch,x+wd/2,(-26 if q%2 else 22)+60,250,'#ffe14a' if q%2 else '#ffffff',LN,54,sh=14); x+=wd*.86
        c.restore(); c.restore()
def clk4(c,t,a,d):
    im,b,r=Lo.st('night_'); c.save(); cam(c,540,900 if not WIDE else 700,1.4,0); c.drawImageRect(b,r,LQ); c.restore(); c.drawPaint(pt('#04041c',.35)); z=lerp(1,1.10,ez(a/d)); on=a>.42; c.save(); c.translate(W/2,800 if not WIDE else 430); WIDE and c.scale(.86,.86); c.rotate(-2+2*math.sin(a*60)*max(0,.5-abs(a-.5))); c.scale(z,z); glow(c,0,0,820,'#ff3b4e',.45); c.drawOval(skia.Rect.MakeXYWH(-430,230,860,90),blur(pt('#04041c',.8),18)); rr(c,-450,-230,900,470,70,'#2b2440',LN,20); rr(c,-390,-170,780,340,36,'#12060c',LN,14); s_='4:00' if on else '3:59'
    c.saveLayer(None,skia.Paint(ImageFilter=skia.ImageFilters.Blur(22,22),Alphaf=.9)); text(c,s_,-60,108,300,'#ff3b4e',tf=TF2); c.restore(); text(c,s_,-60,108,300,'#ff6a72',tf=TF2); text(c,'AM',300,108,92,'#ff6a72',tf=TF2); [rr(c,x-50,236,100,50,14,'#2b2440',LN,14) for x in (-280,280)]; rr(c,-120,-276,240,50,20,'#c9d3dd',LN,13); c.restore()
def fin(c,t,a,d):
    bedf(c,t,a,d); k=bk(cl((a-.10)/.18),1.1)
    if a>.10 and WIDE: c.save(); c.translate(W/2,120); c.scale(k,k); f_=skia.Font(TF,126); w1_,w2_=f_.measureText('WHO STEALS'),f_.measureText('THE BLANKET?'); g_=44; x_=-(w1_+g_+w2_)/2; text(c,'WHO STEALS',x_+w1_/2,46,126,'#ffffff','#050505',34,sh=9); text(c,'THE BLANKET?',x_+w1_+g_+w2_/2,46,126,'#ffe14a','#050505',34,sh=9); c.restore(); return
    if a>.10: c.save(); c.translate(540,430); c.scale(k,k); text(c,'WHO STEALS',0,-60,132,'#ffffff','#050505',36,sh=9); text(c,'THE BLANKET?',0,86,146,'#ffe14a','#050505',38,sh=10); c.restore()
WD_=(540,960,1.0,0)
def mc(z,r=0,x=790,y=800,sy=740): return V(x,y,z,r,sy)
def lc(z,r=0,x=290,y=800,sy=740): return V(x,y,z,r,sy)
EDL_=[
(0,'bed',(540,960,1.0,0),(545,965,1.05,0),'s','',1330),
(2.72,'bed',mc(1.42,-2),mc(1.62,-1),'s','cut',1420),
(5.02,'bed',V(520,840,1.10,0,760),V(500,840,1.20,-1,760),'s','whipl',1400),
(6.38,'bed',lc(1.50,2),lc(1.60,1),'s','cut',1420),
(7.42,'bed',mc(1.60,0),mc(1.72,0),'s','cut',1420),
(8.02,'bed',(550,960,1.0,0),(550,965,1.05,0),'s','whipr',1330),
(10.48,'bed',lc(1.45,2,310,850),lc(1.55,0,310,850),'s','cut',1420),
(11.28,'bed',(540,975,1.0,0),(545,950,1.12,0),'s','cut',1330),
(14.40,'bed',(560,960,1.02,0),(580,955,1.06,0),'s','',1330),
(16.86,'bed',mc(1.40,3),mc(1.62,0),'s','cut',1420),
(17.66,'bed',V(600,1440,1.35,0,960),V(420,1440,1.55,0,960),'s','cut',1420),
(18.56,'bed',lc(1.30,-3),lc(1.72,2,300,820),'e','cut',1470),
(19.92,'bed',V(545,840,1.08,0,760),V(545,840,1.20,0,760),'s','cut',1400),
(22.42,'bed',lc(1.62,-2,330),lc(1.78,0,390),'s','cut',1420),
(23.14,'bed',(560,980,1.0,0),(570,985,1.08,0),'s','cut',1330),
(25.18,'bed',mc(1.42,2),mc(1.66,-1),'s','cut',1420),
(26.92,'bed',(560,965,1.0,0),(540,960,1.05,0),'s','cut',1330),
(27.98,'bed',lc(1.45,2,300),lc(1.60,0,300),'s','whipl',1420),
(29.02,'clk',None,None,'s','zoom',1420),
(30.42,'bed',V(545,800,1.02,0,760),V(545,800,1.16,0,760),'s','zoom',1400),
(32.30,'bed',(545,985,1.0,0),(545,1010,1.12,0),'s','cut',1330),
(34.02,'bed',mc(1.55,4),mc(1.72,1),'s','whipr',1420),
(34.72,'bed',lc(1.55,-4,280),lc(1.72,-1,280),'s','whipl',1420),
(35.36,'bed',V(540,1130,1.7,0,900),V(540,1150,2.3,3,900),'x','cut',1420),
(36.0,'bed',(540,960,1.0,0),(540,965,1.04,0),'s','flash',1330),
(38.24,'bed',(540,960,1.0,0),(540,960,1.04,0),'s','fade',1330),
(39.22,'bed',lc(1.40,1),lc(1.58,-1),'s','cut',1420),
(40.95,'bed',V(545,840,1.05,0,760),V(545,840,1.20,0,760),'s','cut',1400),
(44.62,'bed',(540,965,1.02,0),(540,965,1.10,0),'s','cut',1330),
(47.10,'bed',V(540,800,1.25,-1,760),V(540,790,1.42,1,760),'s','cut',1400),
(48.98,'bed',(540,1135,1.0,0),(540,1120,1.03,0),'s','whipr',1330),
(52.92,'bed',V(545,850,1.10,0,760),V(530,850,1.20,0,760),'s','cut',1420),
(55.62,'bed',mc(1.50,0,740),mc(1.72,0,745),'s','cut',1420),
(56.98,'bed',lc(1.50,1,330),lc(1.66,0,330),'s','cut',1420),
(58.02,'fin',V(560,860,1.02,0,900),V(580,850,1.09,0,900),'s','cut',1420)]
if WIDE:
    _m=lambda z,r=0,x=860: (x,780+80/z,z,r); _l=lambda z,r=0,x=215: (x,790+80/z,z,r); _q=lambda x,y,z,r=0:(x,y,z,r)
    CAMS=[(_q(540,935,1.0),_q(545,945,1.05)),(_m(1.45,-2),_m(1.62,-1)),(_q(530,860,1.12),_q(520,860,1.22,-1)),(_l(1.45,2),_l(1.56,1)),(_m(1.55),_m(1.68)),(_q(550,975,.95),_q(555,960,1.0)),(_q(330,905,1.22,2),_q(330,905,1.32)),(_q(540,1035,.86),_q(540,985,.97)),(_q(730,1070,.78),_q(750,1060,.81)),(_m(1.35,3),_m(1.55)),(_q(600,1420,1.10),_q(430,1420,1.25)),(_l(1.22,-3),_l(1.55,2)),(_q(545,870,1.08),_q(545,870,1.18)),(_l(1.52,-2,280),_l(1.66,0,330)),(_q(565,1045,.86),_q(565,1015,.93)),(_m(1.40,2),_m(1.60,-1)),(_q(600,1010,.90),_q(590,995,.94)),(_l(1.42,2),_l(1.55)),(None,None),(_q(545,850,1.02),_q(545,850,1.15)),(_q(545,1005,.90),_q(545,965,1.0)),(_m(1.45,4),_m(1.60,1)),(_l(1.45,-4),_l(1.60,-1)),(_q(540,1130,1.3),_q(540,1150,1.9,3)),(_q(540,1110,.68),_q(540,1110,.70)),(_q(540,975,.92),_q(540,965,.96)),(_l(1.40,1),_l(1.55,-1)),(_q(545,870,1.05),_q(545,870,1.18)),(_q(540,965,.95),_q(540,935,1.02)),(_q(545,825,1.22,-1),_q(545,815,1.36,1)),(_q(540,1352,.66),_q(540,1345,.68)),(_q(545,930,1.0),_q(535,915,1.08)),(_m(1.45),_m(1.62)),(_l(1.42,1,260),_l(1.56,0,260)),(_q(540,805,.92),_q(550,800,.98))]
    assert len(CAMS)==len(EDL_); EDL_=[(e[0],e[1],a_,b_,e[4],e[5],985) for e,(a_,b_) in zip(EDL_,CAMS)]
def imp(t,q,g,k=5): return g*math.exp(-k*(t-q)) if t>=q else 0
KT.setup(TL,EDL_,dict(bed=bedf,clk=clk4,fin=fin),{'war.','stealing','asleep.','freezing!','smell?','night.','serious.',"grandmother's.",'cuddle?','Fine.','another','when?','wedding.','Honey?'},
 shk=dict(bed=lambda t,a:imp(t,.48,12)+imp(t,14.52,14)+imp(t,15.02,34)+(imp(t,18.62,26,3) if t<19.92 else 0)+(3+2*math.sin(t*9) if 23.2<t<24.6 else 0)+imp(t,27.4,12)+(1+7*seg(t,33,36) if 32.6<t<36 else 0)+imp(t,36.0,40,4)+imp(t,36.62,26)+imp(t,50.35,10)+imp(t,51.15,12)),
 fast=[(.30,.80,3),(14.40,15.1,3),(19.5,20.0,3),(26.95,27.7,3),(36.0,36.55,3),(52.0,52.8,2)],capend={'war.':2.70,'asleep.':7.40,'blanket?':6.36,'freezing!':20.4,'smell?':26.9,'night.':29.0,'serious.':32.2,'Fine.':44.6,'closet.':55.6,'when?':56.95,'wedding.':58.0,"grandmother's.":40.93})
KT.CAPEND.pop('asleep.',None)
from kit import run,main
if __name__=='__main__': main()
