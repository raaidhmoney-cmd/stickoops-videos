"""ONE TRIP: a building cut open like a doll's house, and a man who will not go back to the car"""
from act import *
FL=[1500,820,140,-540]; XL,XR=1200,1860; X0,X1=960,2420
WP=[(0,0),(1.5,1.5),(5.6,3.6),(7.3,5.5),(8.0,6.3),(10.2,10.4),(14.2,12.9),(15.7,15.15),(17.0,17.5),(17.8,18.4),(18.55,19.2),(20.3,21.5),(21.7,23.38),(22.4,24.16),(24.6,24.8),(26.6,27.15),(27.6,28.5),(29.6,30.2),(31.2,30.9),(32.8,32.4)]; o_=warp(WP)
LT.update(side=-1,warm_='#fff0c0',dark='#2a1a50',a=.26)
def plant(c,x,y,s=1):
    c.save(); c.translate(x,y); c.scale(s,s); [ (lambda z:(F(c,z,cc),S(c,z,9)))(cub([(0,-70),(q*30,-150),(q*70,-190),(q*86,-210+abs(q)*26),(q*60,-120),(q*30,-80),(0,-60)],True)) for q,cc in ((-1.3,'#2f9e57'),(1.3,'#2f9e57'),(-.6,'#3cb868'),(.7,'#3cb868'),(.05,'#57d084'))]; z=hexs_([(-52,-76),(52,-76),(40,0),(-40,0)]); F(c,z,'#e8743a'); S(c,z,11); rr(c,-60,-92,120,28,8,'#ff8d50',LN,10); c.restore()
def door_(c,x,y,cc,num,w=230,h=440):
    rr(c,x-w/2-22,y-h-22,w+44,h+22,8,'#fff6e4',LN,12); rr(c,x-w/2,y-h,w,h,6,cc,LN,11); [rr(c,x-w/2+28,y-h+yy,w-56,hh,8,None,None) if False else c.drawRoundRect(skia.Rect.MakeXYWH(x-w/2+28,y-h+yy,w-56,hh),8,8,pt('#000000',.14)) for yy,hh in ((70,150),(250,150))]; c.drawCircle(x+w/2-30,y-h*.46,14,pt(LN)); c.drawCircle(x+w/2-30,y-h*.46,8,pt('#ffd15c')); text(c,num,x,y-h+52,44,'#ffffff',LN,10)
def frame_(c,x,y,w,h,cc,cd):
    rr(c,x,y,w,h,6,'#b8834a',LN,11); rr(c,x+16,y+16,w-32,h-32,3,cc); c.save(); c.clipRect(skia.Rect.MakeXYWH(x+16,y+16,w-32,h-32)); F(c,hexs_([(x,y+h),(x+w*.4,y+h*.4),(x+w*.7,y+h*.75),(x+w*.85,y+h*.55),(x+w,y+h)]),cd); c.drawCircle(x+w*.72,y+h*.32,h*.10,pt('#ffe14a')); c.restore()
def stairs(c,x0,y0,x1,y1,cc,cd,n=11):
    dx,dy=(x1-x0)/n,(y1-y0)/n; z=skia.Path(); z.moveTo(x0,y0)
    for q in range(n): z.lineTo(x0+q*dx,y0+(q+1)*dy); z.lineTo(x0+(q+1)*dx,y0+(q+1)*dy)
    z.lineTo(x1,y1+92); z.lineTo(x0+dx*1.4,y0+20 if y0>1400 else y0+92); z.lineTo(x0,y0+20 if y0>1400 else y0+92); z.close(); c.drawPath(z,blur(pt('#2a1a50',.35),16)); F(c,z,cd); S(c,z,13)
    for q in range(n): rr(c,min(x0+q*dx,x0+(q+1)*dx)-8,y0+(q+1)*dy-8,abs(dx)+16,22,5,cc,LN,8)
def rail(c,x0,y0,x1,y1,n=6):
    for q in range(n+1): u=q/n; x,y=lerp(x0,x1,u),lerp(y0,y1,u); L(c,x,y,x,y-190,9,'#ffffff',9)
    L(c,x0,y0-190,x1,y1-190,18,'#e3263e',12)
def bldg(c,r):
    c.drawRect(skia.Rect.MakeLTRB(-700,-1500,2700,1900),skia.Paint(Shader=lin((0,-1400),(0,1500),['#3aa0ee','#8fd6ff','#fff0cf'])))
    for x,y,s in ((-300,-900,1.4),(420,-500,1.0),(-120,300,1.2),(560,700,.8),(700,-1150,1.3)): [c.drawCircle(x+s*dx,y+s*dy,s*q,pt('#ffffff',.92)) for dx,dy,q in ((-110,20,60),(-40,-20,86),(50,-10,74),(120,24,52),(0,30,70))]
    glow(c,-250,-300,900,'#fff3b0',.6)
    for x,h,cc in ((-640,620,'#b7a4e6'),(-420,820,'#9fc3f2'),(-180,560,'#f2b7c9'),(40,740,'#a9dcd0'),(300,600,'#c9b6ee')): c.drawRect(skia.Rect.MakeXYWH(x,1420-h,230,h),pt(cc,.75)); [c.drawRect(skia.Rect.MakeXYWH(x+24+i*66,1450-h+j*84,38,50),pt('#ffffff',.5)) for i in range(3) for j in range(int(h//84)-1)]
    c.drawRect(skia.Rect.MakeLTRB(-700,1440,X0,1520),pt('#d9d2e8')); c.drawRect(skia.Rect.MakeLTRB(-700,1500,2700,1900),skia.Paint(Shader=lin((0,1500),(0,1900),['#c9c1de','#8d84b0']))); [c.drawLine(x,1500,x-70,1620,pt('#8d84b0',1,StrokeWidth=6)) for x in range(-660,2700,190)]; c.drawRect(skia.Rect.MakeLTRB(-700,1620,2700,2300),pt('#5b5678')); [rr(c,x,1740,180,24,6,'#ffe9a8') for x in range(-640,2700,360)]; S(c,skia.Path().moveTo(-700,1500).lineTo(2700,1500),11)
    # tree
    L(c,700,1500,712,1180,44,'#8a5a34',22); [ (c.drawCircle(712+dx,1060+dy,q+9,pt(LN))) for dx,dy,q in ((-110,40,104),(100,30,110),(0,-70,130),(0,60,110))]; [c.drawCircle(712+dx,1060+dy,q,pt(cc)) for dx,dy,q,cc in ((-110,40,104,'#3cb868'),(100,30,110,'#2f9e57'),(0,60,110,'#34ac60'),(0,-70,130,'#57d084'))]
    # the building
    c.drawRect(skia.Rect.MakeLTRB(X0-30,-1240,X1+60,1510),blur(pt('#2a1a50',.4),24)); rr(c,X0-34,-1250,X1-X0+68,2760,14,'#e9806a',LN,18); z=hexs_([(X0-90,-1240),(X0+60,-1430),(X1-60,-1430),(X1+90,-1240)]); F(c,z,'#7a4fd0'); S(c,z,17); [c.drawLine(X0-60+q*110,-1246,X0+80+q*96,-1424,pt('#5b35a8',1,StrokeWidth=8)) for q in range(13)]
    cols=[('#8fe0c8','#6fc9ae'),('#ffd98f','#f5c062'),('#ffb3c7','#f590ac'),('#a9c8ff','#86aef5')]
    for i,(wc,wd) in enumerate(cols):
        y1=FL[i]; y0=(FL[i+1] if i<3 else -1200)+40 if i<3 else -1200; c.drawRect(skia.Rect.MakeLTRB(X0,y0,X1,y1),skia.Paint(Shader=lin((X0,y0),(X1,y1),[wc,wd]))); [c.drawRect(skia.Rect.MakeXYWH(x,y0,40,y1-y0),pt('#ffffff',.16)) for x in range(X0+20,X1,96)]; c.drawRect(skia.Rect.MakeLTRB(X0,y1-54,X1,y1),pt('#ffffff',.75)); c.drawLine(X0,y1-54,X1,y1-54,pt(LN,.9,StrokeWidth=7)); c.drawRect(skia.Rect.MakeLTRB(X0,y0,X1,y0+90),skia.Paint(Shader=lin((0,y0),(0,y0+90),[('#2a1a50',.35),('#2a1a50',0)])))
    door_(c,1085,FL[0]-0,'#4f8fe0','IN'); rr(c,1560,1010,300,190,10,'#d9a25f',LN,12); [rr(c,1578+i*68,1028+j*52,58,42,4,'#f2c07d',LN,7) for i in range(4) for j in range(3)]; plant(c,2280,1500,1.2); rr(c,1960,1290,250,210,12,'#7a4fd0',LN,12); rr(c,1960,1240,250,70,20,'#9a73ea',LN,12)
    door_(c,2090,FL[1],'#e3263e','1B'); door_(c,1060,FL[1],'#2fae8f','1A',190,420); plant(c,2320,FL[1],1); frame_(c,1880,430,130,100,'#9fd8f5','#3cb868')
    frame_(c,1560,-250,240,170,'#ffcf8f','#7a4fd0'); door_(c,2120,FL[2],'#4f8fe0','2B'); plant(c,2330,FL[2],.9); plant(c,1010,FL[2],1.2); [c.drawCircle(1700+dx,40,92,pt(LN,1,Style=skia.Paint.kStroke_Style,StrokeWidth=16)) for dx in (0,)]
    plant(c,2360,FL[3],1.1); frame_(c,1240,-1010,260,180,'#bfe6ff','#e8437a'); rr(c,1960,-1160,300,60,10,None) if False else None; plant(c,1010,FL[3],1); L(c,1700,-1200,1700,-1080,8,LN); z=hexs_([(1640,-1010),(1760,-1010),(1730,-1090),(1670,-1090)]); F(c,z,'#ffe14a'); S(c,z,11); glow(c,1700,-990,520,'#fff0b0',.55)
    for x0,x1,y in ((X0,1120,FL[1]),(1780,X1,FL[1]),(X0,1280,FL[2]),(1700,X1,FL[2]),(X0,1120,FL[3]),(1780,X1,FL[3])): rr(c,x0,y-6,x1-x0,46,5,'#b8834a',LN,12); c.drawRect(skia.Rect.MakeXYWH(x0+8,y+2,x1-x0-16,12),pt('#e8bb80'))
    c.drawRect(skia.Rect.MakeLTRB(X0,1494,X1,1512),pt('#7a5fa8'))
    stairs(c,XL,FL[2],XR,FL[3],'#ffe3b0','#c98a4f'); stairs(c,XR,FL[1],XL,FL[2],'#ffd0dc','#c05f7a'); stairs(c,XL,FL[0],XR,FL[1],'#d8f7ea','#4a9d86')
    for i in range(-660,X0-60,150): z=cub([(i,1500),(i+10,1470),(i+20,1466),(i+26,1500)],False); F(c,z,'#3cb868')
DOORX=2130
def carx(c,t,left,milk):
    """hatchback, open boot on the right"""
    x,y=60,1500; bob=2*math.sin(t*3); c.drawOval(skia.Rect.MakeXYWH(x-520,y-26,980,70),blur(pt('#1b0a38',.55),14))
    z=cub([(x-500,y-70),(x-520,y-230),(x-430,y-270),(x-330,y-285),(x-240,y-420),(x-190,y-470),(x-60,y-470),(x+120,y-470),(x+230,y-465),(x+300,y-440),(x+330,y-400),(x+340,y-240),(x+340,y-70)],False); z.close(); F(c,z,'#ff9d2e'); S(c,z,16)
    F(c,hexs_([(x-505,y-150),(x+338,y-150),(x+338,y-76),(x-500,y-76)]),'#e87f14'); z=hexs_([(x-290,y-290),(x-196,y-430),(x-40,y-430),(x-40,y-290)]); F(c,z,'#bfe9ff'); S(c,z,12); z=hexs_([(x-10,y-290),(x-10,y-430),(x+150,y-430),(x+176,y-290)]); F(c,z,'#bfe9ff'); S(c,z,12); [S(c,quad((x+q,y-310),(x+q+30,y-360),(x+q+46,y-412)),9,'#ffffff') for q in (-220,-130,30,100)]
    rr(c,x-30,y-250,60,16,6,LN); c.drawCircle(x-478,y-196,32,pt(LN)); c.drawCircle(x-478,y-196,23,pt('#fff6c0'))
    z=hexs_([(x+196,y-420),(x+338,y-420),(x+344,y-190),(x+196,y-190)]); F(c,z,'#3a2a48'); S(c,z,13); rr(c,x+196,y-206,164,40,6,'#ffb45c',LN,11)
    for q in range(left): bag(c,x+226+(q%3)*46,y-330+(q//3)*40-(q%2)*8,-6+q*5%14,.62,q)
    if milk: milk_(c,x+262,y-206,.78)
    c.save(); c.translate(x+230,y-466); c.rotate(-34+bob*.3); z=hexs_([(0,-16),(250,-22),(262,8),(0,18)]); F(c,z,'#ff9d2e'); S(c,z,14); rr(c,36,-14,150,20,5,'#bfe9ff',LN,7); c.restore()
    for wx in (x-330,x+190): c.drawCircle(wx,y-62,84,pt(LN)); c.drawCircle(wx,y-62,50,pt('#c9d3dd')); [L(c,wx,y-62,wx+44*math.cos(q),y-62+44*math.sin(q),9,'#8d99a6') for q in np.linspace(0,6.28,6)[:5]]; c.drawCircle(wx,y-62,14,pt(LN))
def milk_(c,x,y,s=1,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); rr(c,-46,-130,92,130,8,'#ffffff',LN,11); z=hexs_([(-46,-126),(46,-126),(28,-176),(-28,-176)]); F(c,z,'#dff0ff'); S(c,z,11); rr(c,-32,-200,64,30,5,'#4f8fe0',LN,10); c.drawRect(skia.Rect.MakeXYWH(-41,-86,82,44),pt('#4f8fe0')); text(c,'MILK',0,-52,34,'#ffffff'); c.restore()
BC=[('#ffffff','#dfe6f2'),('#ffe08a','#f0c04a'),('#b9f0d8','#86d6b6'),('#ffc4d6','#f293b2'),('#c9d8ff','#9ab2f0')]
def bag(c,x,y,rot,s,k,rip=0):
    """a shopping bag hanging from (x,y)"""
    a,b=BC[k%5]; c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); S(c,cub([(-34,92),(-34,40),(-16,4),(0,0),(16,4),(34,40),(34,92)]),20); S(c,cub([(-34,92),(-34,40),(-16,4),(0,0),(16,4),(34,40),(34,92)]),8,a)
    q=k%6
    if q==0: rr(c,-44,30,34,110,16,'#d98a3a',LN,10); [S(c,quad((-40,56+i*24),(-28,50+i*24),(-16,58+i*24)),6,'#fff0c0') for i in range(2)]
    if q==1: [S(c,quad((10+i*13,110),(6+i*16,50),(i*22-6,26)),15) for i in range(3)]; [S(c,quad((10+i*13,110),(6+i*16,50),(i*22-6,26)),7,'#5fc05a') for i in range(3)]
    if q==2: [ (c.drawCircle(-26+i*28,84-(i%2)*10,22,pt(LN)),c.drawCircle(-26+i*28,84-(i%2)*10,15,pt('#e3263e'))) for i in range(3)]
    if q==3: rr(c,-4,34,48,90,8,'#7a4fd0',LN,10); text(c,'CHIPS',20,84,18,'#ffe14a')
    if q==4: rr(c,-10,28,26,60,8,'#2f7d4a',LN,9); rr(c,-4,6,14,30,4,'#2f7d4a',LN,8)
    if q==5: [ (c.drawOval(skia.Rect.MakeXYWH(-46+i*32,56,36,44),pt(LN)),c.drawOval(skia.Rect.MakeXYWH(-40+i*32,62,24,32),pt('#fff0dc'))) for i in range(3)]
    z=cub([(-62,92),(-44,104),(44,104),(62,92),(66,140),(84,190),(76,236),(50,254),(-50,254),(-76,236),(-84,190),(-66,140),(-62,92)],True); F(c,z,a); c.save(); c.clipPath(z,skia.ClipOp.kIntersect,True); F(c,cub([(20,90),(40,150),(44,200),(10,260),(60,270),(100,250),(100,90)],False),b); c.restore(); S(c,z,12); [S(c,quad((-40+i*30,110),(-46+i*32,150),(-40+i*28,176)),6,b) for i in range(3)]; c.drawCircle(-4,196,24,pt('#ff5d73')); c.drawCircle(-12,190,4,pt('#ffffff')); c.drawCircle(4,190,4,pt('#ffffff')); S(c,quad((-14,202),(-4,212),(8,202)),5,'#ffffff')
    if rip: z=hexs_([(-30,230),(-10,190),(6,216),(24,184),(34,240),(20,268),(-20,266)]); F(c,z,'#5b5678'); S(c,z,8)
    c.restore()
# ------------------------------------------------ where he is
def ground(x,fl):
    a,b=[((XL,FL[0]),(XR,FL[1])),((XR,FL[1]),(XL,FL[2])),((XL,FL[2]),(XR,FL[3]))][fl]; u=(x-a[0])/(b[0]-a[0]); return lerp(a[1],b[1],cl(u))
WAY=[(0,560,1500),(6.35,560,1500),(7.5,1200,1500),(10.1,1860,820),(12.95,1860,820),(15.05,1200,140),(15.3,1200,140),(17.45,1800,-540),(17.95,1868,-540),(40,1868,-540)]
def pos(t):
    for a,b in zip(WAY,WAY[1:]):
        if t<b[0]:
            u=cl((t-a[0])/(b[0]-a[0])); mv=a[1]!=b[1]
            if mv: n=11 if a[2]!=b[2] else 6; q=u*n; f=q-int(q); s=(int(q)+ez(f))/n; return lerp(a[1],b[1],s),lerp(a[2],b[2],(int(q)+ez(cl(f*1.8)))/n)-(14*math.sin(math.pi*f) if a[2]!=b[2] else 6*abs(math.sin(math.pi*f))),True
            return a[1],a[2],False
    return WAY[-1][1],WAY[-1][2],False
MS=.5
def face(t): return -1 if 12.95<t<15.2 else 1
def reach(t): return key(t,[(0,150),(5.5,150),(6.2,172),(7.5,185),(10,250),(13,275),(15,340),(17.5,430),(30,430)])
def hands(t):
    x,y,_=pos(t); d=face(t); L_=reach(t); sy=y-287*MS/.5+24; out=[]
    for q in (0,1):
        gy=y-22; h=gy-sy-(118 if L_<190 else 118*(1-cl((L_-190)/70))); h=min(h,L_); back=math.sqrt(max(0,L_*L_-h*h)); hx=x-d*(back*(.92 if q else 1.0))+(-54 if q==0 else 54)*(1-cl(back/160)); hy=sy+h
        if back>60:
            fl=0 if t<12.9 else 1 if t<15.2 else 2; hy=min(1500,max(hy,ground(hx,fl)))-24 if 7.4<t else hy
        out.append((hx,hy))
    return out
NB=7; _S={}
def bags_sim():
    dt=1/120; n=int(18.3/dt); th=np.zeros((n,2,NB)); v=np.zeros((2,NB)); a=np.array([[(-1)**i*(i*7.5) for i in range(NB)]]*2)*math.pi/180; th[0]=a; H_=np.array([hands(i*dt) for i in range(n)]); ac=np.zeros_like(H_); ac[1:-1]=(H_[2:]-2*H_[1:-1]+H_[:-2])/dt/dt; k=np.ones(9)/9; ac=np.apply_along_axis(lambda z:np.convolve(z,k,'same'),0,ac); ac=np.clip(ac,-9000,9000); l=np.array([105+7*i for i in range(NB)])
    for i in range(1,n): f=-(2600/l)*(th[i-1]-a)-(ac[i,:,0][:,None]/l)*.55*np.cos(th[i-1])-2.6*v; v=v+f*dt; th[i]=np.clip(th[i-1]+v*dt,-1.25,1.25)
    return th
_S['th']=bags_sim()
LOAD=[3.72,3.98,4.22,4.44,4.62,4.78,4.92,5.04,5.14,5.23,5.31,5.38,5.44,5.50]
def nbag(t): return sum(t>=q for q in LOAD)
def oranges():
    rng=np.random.default_rng(4); out=[]
    for q in range(7):
        x,y=1480.,430.; vx,vy=rng.uniform(120,330),rng.uniform(-420,-120); P_=[]
        for i in range(150):
            for _ in range(4):
                vy+=2300/120; x+=vx/120; y+=vy/120; g=ground(x,1)-14 if x<1860 else (820-14 if x<2380 else 820-14); n=11; 
                if 1200<x<1860: s=(660)/n; g=FL[1]-(math.floor((1860-x)/s)+1)*680/n-14
                if y>g: y=g; vy=-abs(vy)*.52-60; vx+=rng.uniform(0,40)
            P_.append((x,y))
        out.append(P_)
    return out
OR=oranges()
# ------------------------------------------------ the actors
MK=[(0,dict(eye=.7,px=.75,brow=0,hr=2)),(o_(1.20),dict(px=-.1,hr=-3),.12),(o_(1.5),dict(eye=.40,px=-.6,brow=-2,brow_a=16,hr=-9,mouth='flat',sad=1)),(o_(2.35),dict(px=.1,py=-.7,eye=.8,brow=24,brow_a=-16,hr=6,armR=(520,880),bendR=1,mouth='worry')),(o_(3.55),dict(px=.75,py=0,hr=2,eye=.7,brow=10,brow_a=0,mouth='flat',armR=(640,1010))),(o_(4.62),dict(px=.0,hr=0,eye=.38,brow=-6,brow_a=18)),(o_(5.62),dict(px=.75,mouth='flat',eye=.5,sad=0)),(3.66,dict(mouth='flat',px=.4,py=.4)),(4.6,dict(eye=.95,brow=20,brow_a=0,mouth='grit')),(5.6,dict(eye=.75,py=-.1,px=.5,brow=-6,brow_a=24,vein=1.5,sweat=1,tint=.45,sq=.90)),(6.05,dict(sq=1.05),.3),(6.3,dict(sq=1,lean=9)),(9.6,dict(tint=.6,eye=.9)),(10.25,dict(lean=2,mouth='worry',brow=20,brow_a=-8,tint=.7)),(o_(10.35),dict(px=-.8,hr=-6)),(o_(11.4),dict(eye=1,brow=48,brow_a=0,px=-.6,hr=4,tint=.85,mouth='grit')),(o_(12.85),dict(mouth='grit',eye=.95,px=-.1,brow=30,hr=0)),(o_(13.15),dict(px=-.85,eye=.8)),(o_(13.75),dict(px=.0,eye=.45,brow=-4,brow_a=18)),(12.95,dict(lean=12)),(14.05,dict(eye=1,brow=44,brow_a=0,mouth='open',hr=12,px=-.7)),(14.75,dict(mouth='worry',eye=.7,brow=26,brow_a=-12,px=.6,hr=0)),(15.3,dict(lean=24,mouth='open',tint=.85,eye=.45,brow=30)),(17.5,dict(lean=10,eye=.35)),(17.98,dict(hx=34,hr=10),.10),(18.12,dict(hx=0,hr=0)),(18.4,dict(eye=.8,mouth='smirk',brow=20,brow_a=0,px=.6,sad=1))]
def M(t): 
    x,y,mv=pos(t); d=face(t); p=act(t,MK,dict(MB,sc=MS,vein=None,sweat=0,sad=0,noL=1,noR=1)); p.update(x=x,y=y,flip=d<0); 
    p['tintc']=mixc('#ff8f7d','#8a4fd8',seg(t,o_(10.6),o_(12.9))*(1-.6*seg(t,o_(17.8),o_(18.6)))); p['gest']=0 if t>3.6 else 1
    if p['mouth']=='smirk': p['smirk']=1
    if mv: ph=t*(11 if t<8 else 9 if t<15 else 7); p['footL']=(412+56*math.sin(ph),1362-44*max(0,math.cos(ph))); p['footR']=(582-56*math.sin(ph),1360-44*max(0,-math.cos(ph)))
    if 5.5<t<17.9: p['hx']=p['hx']+2.5*math.sin(t*70)*(1.8 if 5.6<t<6.3 or t>15 else 1)
    return p
def arm_(c,a,b,sag,w=8.5):
    m=((a[0]+b[0])/2,(a[1]+b[1])/2+sag); z=skia.Path(); z.moveTo(*a); z.quadTo(m[0],m[1],*b); S(c,z,w); c.drawCircle(b[0],b[1],11,pt(LN))
def mikebags(c,t):
    p=M(t); H_=hands(t); L_=reach(t); th=_S['th'][min(int(t*120),len(_S['th'])-1)]; nb=nbag(t); sh=[wpt(p,(566,804)),wpt(p,(432,796))]
    if t<3.6:
        chr_(c,'mike',t,dict(p,noL=0,noR=0,armL=(330,930) if t>1.7 else (396,1000),bendL=1,armR=(690,930) if t>1.7 else (640,1010))); return
    def side(q,back):
        a,b=sh[q],H_[q]
        if t<5.55: k=max([math.exp(-((t-z)/.05)**2) for z in LOAD]); b=(lerp(b[0],360 if q else 380,k*.7),lerp(b[1],1290,k*.7))
        for i in range(NB-1,-1,-1):
            if i*2+q<nb: bag(c,b[0]+(i-3)*3,b[1],math.degrees(-th[q][i]),.62,i*2+q)
        if t>7.4: S(c,quad((b[0]-18,b[1]),(b[0],b[1]-10),(b[0]+18,b[1])),13,mixc('#ff9d8c','#7a3fc0',cl((t-7.5)/5)))
        arm_(c,a,b,min(70,(L_-150)*.22)*(1 if L_<260 else .3)); 
    side(1,1) if False else side(0,1); chr_(c,'mike',t,p); side(1,0)
def fridge(c,x,y,s):
    c.save(); c.translate(x,y); c.scale(s,s); rr(c,-130,-460,260,460,26,'#dff0ff',LN,15); c.drawRect(skia.Rect.MakeXYWH(74,-440,44,424),pt('#b4d4ee')); c.drawLine(-124,-290,124,-290,pt(LN,1,StrokeWidth=11)); rr(c,-104,-400,18,80,8,'#8d99a6',LN,8); rr(c,-104,-250,18,110,8,'#8d99a6',LN,8); rr(c,-20,-240,70,56,4,'#ffe14a',LN,7); heart(c,20,-352,.8); c.restore()
def granny(c,t):
    if 9.5<t<14.6:
        x=key(t,[(9.5,1380),(10.35,1640,lin_),(12.75,1640),(13.0,1860),(14.6,1180,lin_)]); fl=0 if t<12.9 else 1; y=ground(x,fl); mv=not 10.35<t<12.75; fx=t>12.95
        p=act(t,[(9.5,dict(eye=.7,px=.6)),(o_(10.25),dict(px=.75,hr=6,brow=14)),(o_(11.5),dict(eye=.95,hr=-3,brow=30)),(o_(13.0),dict(eye=.55,hr=5,brow=4,brow_a=0)),(12.75,dict(px=.7,hr=0,eye=.7))],dict(LB,sc=.44,mouth='smile')); p.update(x=x,y=y,flip=fx,gest=0,armL=(330,520),armR=(720,520),bendL=1,bendR=-1,handL='open',handR='open',over=1,walk=16 if mv else 0,stride=50,shy=0); fridge(c,x,y-900*.44+6*abs(math.sin(t*16))*mv,.62); chr_(c,'mom',t,p)
    if t>23: chr_(c,'mom',t,act(t,[(23,dict(eye=.8,px=-.8,mouth='lips',brow=10)),(25.0,dict(eye=1,brow=40,mouth='open')),(26.6,dict(px=.7,brow=26,mouth='smile')),(o_(29.9),dict(eye=1,px=-.3,py=-.9,brow=44,hr=-9,armR=(610,690),handR='open',over=1)),(o_(31.3),dict(mouth='smile',eye=.5,hr=4))],dict(LB,x=2235,y=FL[2],sc=.44,flip=True,armL=(380,1000))))
def LN_(t):
    if t<3.7: p=act(t,[(0,dict(eye=.6,px=.7,brow=8,mouth='lips')),(o_(1.5),dict(eye=.7,px=.75,brow=20)),(o_(2.6),dict(eye=.4,brow=-4,hr=4)),(o_(3.5),dict(eye=.36,px=.7,brow=0,brow_a=10,hr=-3)),(o_(4.75),dict(eye=.9,brow=34,brow_a=0)),(o_(5.4),dict(eye=.34,px=0,brow=0,hr=5))],dict(LB,x=860-0,y=1510,sc=.48,flip=True,th='yellow')); return p
    return act(t,[(18.3,dict(eye=.8,px=-.7,mouth='smile',brow=20,armL=(330,900),handL='open')),(19.4,dict(px=-.5,py=.5)),(21.0,dict(eye=.55,px=-.8,py=.7,mouth='lips',brow=6,hr=-8,armL=(396,1000))),(21.65,dict(eye=.7,px=-.6,py=.3,brow=24,hr=4)),(22.8,dict(eye=.35,brow=0,brow_a=14,armL=(380,940),armR=(640,930))),(24.6,dict(eye=1,brow=44,brow_a=0,px=-.6,py=.7,mouth='open')),(27.22,dict(mouth='lips',armL=(300,800),hy=10,eye=1)),(27.6,dict(eye=.7,brow=30,px=-.5,py=.6,hy=0)),(o_(27.35),dict(eye=.40,px=-.3,py=.95,brow=6,brow_a=20,hr=6)),(o_(28.3),dict(px=-.7,py=.75,brow=30,hr=9)),(o_(29.6),dict(mouth='smile',eye=.36,brow=10,px=-.7,py=.5)),(o_(30.3),dict(px=-.5,py=.95,eye=.9,brow=34,mouth='lips',hr=0)),(o_(31.3),dict(eye=.4,px=-.6,py=.5,brow=0,mouth='smile'))],dict(LB,x=DOORX+18,y=FL[3]-2,sc=.48,flip=False,th='yellow'))
# ------------------------------------------------ the arm that would not make two trips
ARM=[(1990,-556),(1900,-552),(1860,-552)]+[(XL+(XR-XL)*(1-u),FL[3]+(FL[2]-FL[3])*u-10) for u in np.linspace(.05,1,14)]+[(1170,128),(1200,132)]+[(XL+(XR-XL)*u,FL[2]+(FL[1]-FL[2])*u-10) for u in np.linspace(.05,1,14)]+[(1895,806),(1860,812)]+[(XL+(XR-XL)*(1-u),FL[1]+(FL[0]-FL[1])*u-10) for u in np.linspace(.05,1,14)]+[(1150,1490),(1000,1490),(800,1490),(600,1488),(470,1460),(420,1380),(372,1300),(330,1262)]
AC=np.concatenate([[0],np.cumsum([math.dist(a,b) for a,b in zip(ARM,ARM[1:])])]); AT=AC[-1]
def armto(t): return AT*key(t,[(24.5,0),(24.75,.012,lin_),(26.25,1,lambda u:u*u*(3-2*u)),(26.45,1),(27.2,.012,lambda u:u**1.6),(40,.012)])
def apt(s): i=min(max(0,int(np.searchsorted(AC,s))-1),len(ARM)-2); u=(s-AC[i])/(AC[i+1]-AC[i]); return lerp(ARM[i][0],ARM[i+1][0],u),lerp(ARM[i][1],ARM[i+1][1],u)
def longarm(c,t):
    s=armto(t); P_=[(q,)+apt(q) for q in np.arange(0,s,34)]+[(s,)+apt(s)]; pts=[(x+9*math.sin(q*.021+t*16),y-9*abs(math.sin(q*.043-t*18))) for q,x,y in P_]
    if len(pts)>2: noodle(c,pts,10)
    x,y=apt(s); q=apt(max(0,s-40)); an=math.atan2(y-q[1],x-q[0]); back=t>26.45
    if t<27.2:
        hand(c,(x,y),an if not back else an,'open',sc=1.0)
        if back or t>26.3: milk_(c,x+(0 if back else -6),y+(16 if back else 20),.62,20*math.sin(t*30) if back else 0)
def pile(c,t):
    """the shopping on the landing, and the arms that carried it"""
    a=t-19.25; k=cl(a/.18)
    for q,(x,y,r) in enumerate(((1770,-660,60),(1840,-668,-20),(1905,-690,10),(1800,-740,-8),(1870,-760,14),(1720,-640,80),(1950,-660,-70),(1845,-820,4))): bag(c,x,lerp(y-140,y,bk(k,1.1))-14*math.sin(3.14*cl((a-.18)/.2))*(q>3),r,.62,q)
def fallen(c,t):
    a=t-19.2; p=act(t,[(19.2,dict(eye=.3,mouth='open',m=.4,brow=20)),(20.1,dict(eye=.6,px=.7,mouth='smirk',brow=14)),(21.6,dict(eye=.5,mouth='flat',px=.75)),(22.65,dict(eye=1,brow=46,mouth='flat',px=.1)),(23.4,dict(px=-.9)),(24.15,dict(eye=.5,brow=0,brow_a=22,px=-.75)),(24.5,dict(mouth='grit',vein=1.5,tint=.5)),(27.3,dict(mouth='smirk',vein=None,tint=0,eye=.5,brow=20,brow_a=8,px=.7)),(o_(28.0),dict(px=.8,eye=.6,brow=26,brow_a=0,mouth='flat')),(o_(29.5),dict(px=.0,eye=1,brow=48)),(o_(29.85),dict(mouth='smirk',eye=.42,blush=1.4,brow=30,px=.7)),(o_(31.0),dict(eye=1,px=.2,brow=50,mouth='flat'))],dict(MB,sc=MS,noL=1,noR=1,vein=None,sweat=0,tint=.3,blush=0,x=1985,y=-560,flip=False,footL=(430,1350),footR=(560,1356)))
    if p['mouth']=='smirk': p['smirk']=1
    r=lerp(0,-84,ez(cl(a/.24))); g=-560+0; p['x']=2010; p['y']=lerp(FL[3],FL[3]-6,1); c.save(); c.translate(1890,FL[3]-86*cl(a/.24)); c.rotate(r) if False else None; c.restore()
    c.save(); c.translate(1905,FL[3]-100); c.rotate(lerp(0,82,ez(cl(a/.24)))); c.scale(MS,MS); c.translate(-500,-1130); p['x'],p['y'],p['sc']=500,1365,1.0; q=dict(p); e=KT.env_(t,'mike')
    if e>.07: q['mouth']='talk'; q['m']=e; q['smirk']=0
    lit(c,mikeX,q,t,500,1365,1.0,False,feet=False,**LT); c.restore()
    # noodle arms
    pts=[(2035,-600),(2010,-560),(1960,-552),(1990,-570),(2050,-556),(2080,-552),(2040,-548),(1990,-556)]
    if t>27.2: pts=[(2035,-600),(1990,-552),(1900,-590),(1830,-552),(1760,-600),(1700,-560),(1790,-556),(1880,-640),(1960,-556),(2040,-600),(2075,-690),(2098,-770)]
    noodle(c,pts,10); noodle(c,[(2030,-590),(1980,-548),(1900,-562),(1850,-550),(1800,-556)],10)
def top(c,t):
    """the flat upstairs: door, Linda, the pile"""
    o=ez(seg(t,18.32,18.62)); x,y,w,h=DOORX,FL[3],270,450; rr(c,x-w/2-22,y-h-22,w+44,h+22,8,'#fff6e4',LN,12); c.save(); c.clipRect(skia.Rect.MakeXYWH(x-w/2,y-h,w,h)); c.drawRect(skia.Rect.MakeXYWH(x-w/2,y-h,w,h),skia.Paint(Shader=lin((0,y-h),(0,y),['#ffe9a8','#ffc46b']))); rr(c,x-90,y-400,120,90,4,'#9fd8f5',LN,8); glow(c,x,y-300,360,'#fff6d0',.6); c.restore()
    if o>0:
        p=LN_(t); chr_(c,'linda',t,p)
        if t>27.18: h_=wpt(p,p['armL']); milk_(c,h_[0]-4,h_[1]+30,.62,6*math.sin((t-27.2)*24)*math.exp(-4*(t-27.2)))
    if o<1: ww=w*(1-.86*o); rr(c,x+w/2-ww,y-h,ww,h,6,'#ff7a4a',LN,12); o<.5 and (text(c,'3B',x+w/2-ww/2,y-h+66,58,'#ffffff',LN,12),c.drawCircle(x+w/2-ww+28,y-200,14,pt(LN)))
    else: rr(c,x+w/2-6,y-h,30,h,6,'#ff7a4a',LN,12)
    rr(c,x-190,y-300,40,60,8,'#fff6e4',LN,10); c.drawCircle(x-170,y-270,11,pt('#e3263e'))
def W_(c,t):
    im,b,r=Lo.st('bldg_'); world(c,im,b,r)
def scene_(c,t,a,d,cam_=None):
    if cam_: KT.OV[0]=cam_
    c.save(); W_(c,t); carx(c,t,max(0,9-nbag(t)*9//14) if t<6 else 0,t<26.35); t<3.9 and chr_(c,'linda',t,LN_(t)); top(c,t); granny(c,t)
    if t<19.2: mikebags(c,t)
    else: pile(c,t); (longarm(c,t) if 24.5<t<27.3 else None); fallen(c,t); puff(c,t,19.32,1900,-560,1.0,'#ffffff')
    if 14.05<t<18.9: [ (c.drawCircle(*P_[min(int((t-14.05)*30),149)],20,pt(LN)),c.drawCircle(*P_[min(int((t-14.05)*30),149)],14,pt('#ff9d2e'))) for P_ in OR]
    if 5.5<t<17.8:
        x,y,_=pos(t); [c.drawCircle(x+(60+30*q)*(-1)**q,y-560*MS/.5+120-90*((t*1.6+q*.4)%1),4,pt('#8fd6f5',1-(t*1.6+q*.4)%1)) for q in range(4)]
    c.restore()
def follow(c,t,a,d,z0,z1,dy=0,dx=0): x,y,_=pos(t); scene_(c,t,a,d,(x+dx,y-250+dy,lerp(z0,z1,ez(a/d)),1.2*math.sin(t*2)))
def armcam(c,t,a,d): x,y=apt(armto(t)); scene_(c,t,a,d,(x,max(y-260,-690),1.25,5*math.sin(t*3)*seg(a,.1,.4)))
def fingers(c,t,a,d):
    im,b,r=Lo.st('bldg_'); c.save(); cam(c,1500,1050,1.5,0); c.drawImageRect(b,r,LQ); c.restore(); k=ez(seg(a,.1,d-.1)); cc=mixc('#ffb09c','#7a2fc0',k); sh=5*math.sin(a*70)*k; c.save(); c.translate(540+sh,820); sw=1+.32*k
    for q in range(5): x=-300+q*150; [S(c,quad((x+dx,60),(x+dx*1.4+10*math.sin(a*8+q),500),(x+dx*2.2,1200)),46) for dx in (-16,16)]; [S(c,quad((x+dx,60),(x+dx*1.4+10*math.sin(a*8+q),500),(x+dx*2.2,1200)),30,BC[q][0]) for dx in (-16,16)]
    pal=mixc('#f7ede8','#ffb09c',k); z=skia.Path(); z.addRoundRect(skia.Rect.MakeXYWH(-430,-470,860,470),190,190); F(c,z,pal); S(c,z,20); L(c,-120,-1200,-120,-470,60,pal,30); L(c,-120,-1200,-120,-470,60,pal)
    for q in range(4):
        x=-312+q*208; ww=104*sw; z=skia.Path(); z.addRoundRect(skia.Rect.MakeXYWH(x-ww,-250-12*k,2*ww,440+24*k),ww,ww); c.drawPath(z,skia.Paint(Shader=lin((x-ww,0),(x+ww,0),[mixc(cc,'#ffffff',.35),cc,mixc(cc,'#1a0a3a',.35)]),AntiAlias=True)); S(c,z,20); S(c,quad((x-54,-96),(x,-74),(x+54,-96)),9,'#4a1f5a'); S(c,quad((x-54,-66),(x,-44),(x+54,-66)),9,'#4a1f5a'); z=skia.Path(); z.addRoundRect(skia.Rect.MakeXYWH(x-44,92,88,84),40,40); F(c,z,mixc('#ffe6dc','#c79af0',k)); S(c,z,9)
    c.restore(); a>.5 and [S(c,skia.Path().moveTo(540+470*math.cos(q),800+470*math.sin(q)).lineTo(540+(560+30*math.sin(t*40+q*3))*math.cos(q),800+(560+30*math.sin(t*40+q*3))*math.sin(q)),16,'#ffe14a') for q in np.linspace(3.4,6.0,9)]
def boot(c,t,a,d):
    scene_(c,t,a,d,(322,1215,lerp(2.3,3.1,ez(a/d)),0)); c.save(); cam(c,*KT.OV[0]); glow(c,322,1220,260,'#fff6c0',.7); rays(c,322,1220,'#fff0b0',.25,t,14); milk_(c,322,1294,.78); spark(c,366,1150,a*1.6,.35); spark(c,280,1190,a*1.3+.5,.25); c.restore()
def fin(c,t,a,d): scene_(c,t,a,d); title(c,a,'ONE TRIP','OR TWO?',400)
def R(x,y,z,r=0,sy=900): return (x,y+(960-sy)/z,z,r)
EDL_=[
(0,'s0',R(625,1200,1.50,0,980),R(640,1195,1.62,0,960),'s','',1420),
(1.46,'s1',R(575,1130,2.5,2,860),R(578,1125,2.8,0,860),'s','cut',1450),
(3.52,'s1',R(845,1110,2.5,-2,830),R(842,1110,2.75,0,830),'s','cut',1450),
(4.72,'s1',R(585,1090,3.0,0,860),R(590,1085,3.7,0,860),'s','cut',1450),
(5.66,'s1',R(470,1260,1.75,0,980),R(500,1240,1.95,-2,980),'s','whipl',1500),
(7.32,'s1',R(570,1170,2.3,2,900),R(570,1150,2.7,-2,900),'s','cut',1500),
(8.02,'w1',None,None,'s','cut',1500),
(10.22,'s1',R(1760,560,1.75,0,900),R(1760,550,1.95,0,900),'s','cut',1480),
(11.42,'s1',R(1872,490,2.7,3,800),R(1876,486,3.2,-2,800),'e','cut',1420),
(13.02,'s1',R(1740,560,2.1,-2,860),R(1745,555,2.3,0,860),'s','cut',1450),
(14.16,'w2',None,None,'s','whipl',1500),
(15.72,'w3',None,None,'s','cut',1500),
(16.95,'s1',R(1990,-780,1.9,0,900),R(2000,-780,2.05,0,900),'s','cut',1480),
(17.80,'s1',R(2030,-770,1.6,0,900),R(2030,-770,1.7,0,900),'s','cut',1480),
(19.02,'s1',R(2085,-690,2.0,0,900),R(2095,-690,2.2,0,900),'s','cut',1420),
(20.30,'s1',R(2130,-770,2.3,-3,830),R(2130,-775,2.6,0,830),'s','cut',1420),
(21.10,'s1',R(2110,-650,2.4,0,900),R(2120,-640,3.1,0,900),'s','cut',1420),
(21.70,'boot',None,None,'s','zoom',1500),
(22.42,'s1',R(2110,-625,2.5,3,900),R(2118,-615,3.3,-2,900),'s','zoom',1420),
(24.60,'arm',None,None,'s','cut',1500),
(26.58,'s1',R(2050,-760,1.75,0,900),R(2050,-750,1.86,0,900),'s','cut',1480),
(27.50,'s1',R(2130,-785,2.4,0,800),R(2130,-790,2.8,2,800),'s','cut',1420),
(29.58,'s1',R(2110,-640,2.7,0,880),R(2115,-635,3.0,0,880),'s','cut',1420),
(30.16,'s1',R(2165,-170,2.4,-1,800),R(2170,-175,2.6,0,800),'s','whipr',1420),
(31.34,'fin',R(2010,-740,1.55,0,960),R(2010,-745,1.66,0,960),'s','cut',1420)]
w_=lambda f,*k,**q:(lambda c,t,a,d:f(c,t,a,d,*k,**q))
film('trip',EDL_,dict(s0=lambda c,t,a,d:(scene_(c,t,a,d),title(c,a+.3,"HE'D RATHER DIE",'THAN TAKE 2 TRIPS',270,118,118)),s1=scene_,w1=w_(follow,1.35,1.55),w2=w_(follow,1.30,1.45,-20),w3=w_(follow,1.55,1.95,10),fing=fingers,boot=boot,arm=armcam,fin=fin),{'two','trips.','father','died.','alive.','me.','hand,','weak,','Margaret!','purple.','back!','One','trip.','milk?','Still.','One.','Trip.','stretch?','friend!'},
 shk=dict(s1=lambda t,a:sum(imp(t,q,7,14) for q in LOAD)+(3 if 5.6<t<6.3 else 0)+imp(t,18.0,14,9)+imp(t,19.34,34)+imp(t,27.2,26,7),w1=lambda t,a:0,arm=lambda t,a:0),fast=[(24.6,26.7,9),(18.5,18.8,4)],capend={'alive.':4.75,'me.':5.66},wp=o_)
if 'TRIPSET' not in globals(): Lo.SETS['bldg_']=surf(bldg,3100,3750,1.3,700,1500)
KT.CAPY[:]=[(10.2,11.46,.775),(13.05,14.5,.775),(20.3,21.6,.765),(27.6,29.3,.775)]      # these lines covered a mouth at 70%
if __name__=='__main__': KT.main()
