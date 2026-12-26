"""SHE SAID 5 MINUTES: a silent escalation"""
from act import *
from lotto import sofa
T2,T3,T4,T5,T6,T7,T8=2.4,4.6,6.8,9.0,11.0,12.7,14.1
LT.update(side=-1,warm_='#fff0c0',dark='#24205a',a=.24)
BONE='#f4f0e2'
def room(c,r):
    c.drawRect(skia.Rect.MakeLTRB(-500,-200,1600,1520),skia.Paint(Shader=lin((0,-200),(0,1520),['#55c9c0','#8fe0cf','#c9f2df'])))
    for x in range(-480,1600,130): c.drawRect(skia.Rect.MakeXYWH(x,-200,56,1720),pt('#ffffff',.14))
    c.drawRect(skia.Rect.MakeLTRB(-500,1520,1600,2600),pt('#f0a65a'))
    for y in range(1600,2600,110): c.drawLine(-500,y,1600,y,pt('#c9782e',.7,StrokeWidth=7))
    c.drawLine(-500,1520,1600,1520,pt(LN,1,StrokeWidth=12))
def web(c,x,y,s,sx):
    c.save(); c.translate(x,y); c.scale(s*sx,s)
    ends=[(330,10),(290,130),(190,240),(60,310)]
    for e in ends: L(c,0,0,*e,5,'#ffffff')
    for k in (.35,.6,.85):
        for a,b in zip(ends,ends[1:]): S(c,quad((a[0]*k,a[1]*k),((a[0]+b[0])*k*.43,(a[1]+b[1])*k*.43),(b[0]*k,b[1]*k)),5,'#ffffff')
    c.restore()
def window(c,T,mode):
    x,y,w,h=90,300,330,430; rr(c,x-24,y-24,w+48,h+48,16,'#ffffff',LN,14)
    q=skia.Rect.MakeXYWH(x,y,w,h); top,bot=dict(day=('#5cc0ff','#d8f3ff'),night=('#141a5a','#5a3f9a'),eve=('#ff8f5a','#ffd9a0'),snow=('#8aa6c8','#dfe9f5'))[mode]
    c.drawRect(q,skia.Paint(Shader=lin((0,y),(0,y+h),[top,bot]))); c.save(); c.clipRect(q)
    if mode=='night': c.drawCircle(x+240,y+100,46,pt('#fff6c8')); [c.drawCircle(x+(k*97)%w,y+(k*53)%260,4,pt('#ffffff',.9)) for k in range(14)]
    else: c.drawCircle(x+240,y+100,44,pt('#ffe14a' if mode!='snow' else '#f4f6ff'))
    if mode=='snow': [c.drawCircle(x+(k*79+18*math.sin(T*2+k))%w,y+(k*131+T*130)%h,7+k%3*2,pt('#ffffff')) for k in range(34)]; c.drawRect(skia.Rect.MakeXYWH(x,y+h-60,w,60),pt('#ffffff'))
    c.restore(); S(c,skia.Path().addRect(q),10); L(c,x+w/2,y,x+w/2,y+h,12,'#ffffff'); L(c,x,y+h/2,x+w,y+h/2,12,'#ffffff')
def clockw(c,T,hours):
    x,y=590,430; c.drawCircle(x,y,104,pt(LN)); c.drawCircle(x,y,90,pt('#fffaf0'))
    for k in range(12): a=k*math.pi/6; L(c,x+70*math.sin(a),y-70*math.cos(a),x+80*math.sin(a),y-80*math.cos(a),7,LN)
    for a,r_,w in ((hours*2*math.pi/12,42,13),(hours*2*math.pi,68,8)): L(c,x,y,x+r_*math.sin(a),y-r_*math.cos(a),w,LN)
def door(c,o,inside=None):
    x0,y0,w,h=760,690,290,830; rr(c,x0-24,y0-24,w+48,h+26,10,'#ffffff',LN,14); c.drawRect(skia.Rect.MakeXYWH(x0,y0,w,h),pt('#ffd9ec'))
    if o>0: glow(c,x0+w/2,y0+330,520*o,'#ff8fd0',.8*o)
    if inside: inside(c)
    ww=w*(1-.86*o); rr(c,x0,y0,ww,h,4,'#e8677f',LN,13)
    if o<.6: rr(c,x0+40,y0+70,w-80,210,12,'#c94a66',LN,8); c.drawCircle(x0+ww-34,y0+450,17,pt('#ffd15c')); text(c,'BATH',x0+ww/2,y0+200,56,'#ffffff',LN,10)
def sofa_(c,x=400,y=1640): c.save(); c.translate(x,y); c.scale(.74,.74); sofa(c,0,0); c.restore()
def beard(L_,col_='#6a4a35'):
    def f(c,t):
        w=150+min(90,L_*.14); y=690; sw=8*math.sin(t*2.2)
        z=cub([(500-w,y-40),(500-w-26,y+L_*.45),(500-w*.6+sw,y+L_*.8),(500+sw,y+L_),(500+w*.6+sw,y+L_*.8),(500+w+26,y+L_*.45),(500+w,y-40),(560,y+22),(440,y+22),(500-w,y-40)],True)
        F(c,z,col_); S(c,z,13)
        for k in (-2,-1,0,1,2): S(c,quad((500+k*44,y+50),(500+k*60+sw,y+L_*.5),(500+k*30+sw,y+L_*.82)),7,'#4a3024')
    return f
def MK(t,**k):
    base=dict(MB,x=400,y=1610,sc=.72,gest=0,sweat=0,smirk=0,armL=(370,1040),armR=(640,1040),**{})
    base.update(k.pop('at',{})); return act(t,[(-1,k)],base)
def mike_(c,T,p): chr_(c,'mike',T,p,feet=False)
def linda_(c,T,x,y,sc,**k):
    p=act(T,[(-1,k)],dict(LB,x=x,y=y,sc=sc,th='red')); chr_(c,'linda',T,p)
def boxes(c,n):
    for k in range(n):
        x=(60,690,110,650,40,700,90)[k]; y=1800-(k//2)*66-(k%2)*8
        rr(c,x,y,250,62,8,'#e8c088',LN,10); rr(c,x+62,y+9,126,44,10,'#e3263e',LN,6); text(c,'PIZZA',x+125,y+44,36,'#ffffff',LN,7)
def zs(c,T):
    for k in range(3):
        u=(T*.7+k/3)%1; c.save(); c.globalAlpha if False else None; text(c,'Z',520+130*u,900-260*u,50+60*u,'#ffffff',LN,14); c.restore()
def base(c,T,mode,hours,o=0,inside=None):
    im,b,r=Lo.st('wroom_'); c.drawImageRect(im,r,LQ); window(c,T,mode); clockw(c,T,hours); door(c,o,inside)
def world_(c,f): c.save(); cam(c,*(KT.OV[0] or (540,960,1,0))); f(c); c.restore()
def s1(c,t,a,d):
    def f(c):
        o=1-ez(seg(a,1.85,2.1)); k=1-ez(seg(a,1.45,1.95))
        base(c,t,'day',5.0,o,inl(t,k,eye=.6,px=-.5,mouth='smile',armR=(660,600),bendR=-1,handR='open',armL=(400,900),hr=-6) if o>.02 else None)
        tap=14*abs(math.sin(t*9))
        mike_(c,t,MK(t,at=dict(x=330,y=1700,sc=.76),eye=.8,px=.9,brow=14,mouth='smirk',smirk=1,armL=(520,900-tap),armR=(560,930),bendL=1))
    world_(c,f)
def s2(c,t,a,d):
    def f(c):
        base(c,t,'day',5.08+a*.02); sofa_(c)
        y=math.sin(math.pi*seg(a,.9,1.9))
        mike_(c,t,MK(t,eye=.55-.4*y,px=.9,brow=-4,mouth='open' if y>.25 else 'flat',m=y,hr=-8*y,armR=(640,1040-260*y)))
    world_(c,f)
def s3(c,t,a,d):
    def f(c):
        base(c,t,'night',6.0+a*.05); sofa_(c); br=math.sin(t*3.2)
        mike_(c,t,MK(t,eye=0,noblink=1,hr=17,mouth='open',m=.35+.25*br,hy=26+6*br,brow=-8)); zs(c,t); c.drawPaint(pt('#141a5a',.16))
    world_(c,f)
def s4(c,t,a,d):
    def f(c):
        base(c,t,'eve',9.0+a*3); web(c,-10,0,1.0,1); sofa_(c)
        mike_(c,t,MK(t,eye=.42,px=.9,brow=-12,mouth='flat',sad=1,over_=beard(lerp(120,330,ez(cl(a/.7))))))
        boxes(c,3)
    world_(c,f)
def s5(c,t,a,d):
    def f(c):
        base(c,t,'snow',2.0+a*5); web(c,-10,0,1.3,1); web(c,1090,0,1.1,-1); web(c,40,1140,.8,1); sofa_(c)
        mike_(c,t,MK(t,eye=.3,px=.6,brow=-16,mouth='flat',sad=1,hr=6,over_=beard(lerp(460,680,ez(cl(a/1.0))),'#b9b4c0')))
        boxes(c,7); x=690; y=360+240*ez(cl(a/.8))+10*math.sin(t*5); L(c,x,0,x,y,4,'#ffffff'); c.drawCircle(x,y+30,34,pt(LN)); [S(c,quad((x+sx*20,y+30+q),(x+sx*58,y+4+q),(x+sx*72,y+42+q)),9) for sx in (-1,1) for q in (-12,4,20)]; [c.drawCircle(x+sx*11,y+26,9,pt('#ffffff')) for sx in (-1,1)]
    world_(c,f)
def bone(c,pts,w=20):
    z=skia.Path(); z.moveTo(*pts[0]); [z.lineTo(*p) for p in pts[1:]]; S(c,z,w+18); S(c,z,w,BONE)
    for p in pts: c.drawCircle(*p,w*.75+7,pt(LN)); c.drawCircle(*p,w*.75,pt(BONE))
def skel(c,t,turn_=0.,jaw=0.,x=400,y=1610,sc=.72):
    c.save(); c.translate(x,y); c.scale(sc,sc); c.translate(-500,-1365)
    bone(c,[(430,1120),(360,1220),(370,1350)],24); bone(c,[(570,1120),(640,1220),(630,1350)],24)
    z=cub([(400,1080),(600,1080),(640,1170),(530,1180),(500,1140),(470,1180),(360,1170),(400,1080)],True); F(c,z,'#6189b3'); S(c,z,13)
    bone(c,[(500,800),(500,1080)],22)
    for k,w in enumerate((130,142,122,96)):
        yy=850+k*58; S(c,quad((500-w,yy+34),(500,yy-34),(500+w,yy+34)),34); S(c,quad((500-w,yy+34),(500,yy-34),(500+w,yy+34)),18,BONE)
    bone(c,[(385,860),(290,980),(350,1110)]); bone(c,[(615,860),(712,975),(664,1108)])
    c.save(); c.translate(500,780); c.rotate(turn_); c.translate(-500,-780)
    if jaw>10: rr(c,430,690,140,jaw+50,30,'#2a1c32',LN,10)
    j=skia.Path(); j.addRoundRect(skia.Rect.MakeXYWH(410,716+jaw,180,84),34,34); F(c,j,BONE); S(c,j,14); [L(c,436+k*32,722+jaw,436+k*32,754+jaw,8,LN) for k in range(5)]
    
    z=cub([(300,540),(290,320),(710,320),(700,540),(696,640),(610,650),(590,716),(500,730),(410,716),(390,650),(304,640),(300,540)],True); F(c,z,BONE); S(c,z,16)
    for sx in (-1,1):
        c.drawCircle(500+sx*88,540,66,pt(LN)); c.drawCircle(500+sx*88+18*turn_/14,540,17,pt('#ffffff'))
    F(c,hexs_([(500,606),(474,652),(526,652)]),LN); [L(c,438+k*31,690,438+k*31,722,8,LN) for k in range(5)]
    z=cub([(330,470),(250,350),(330,300),(420,330)],False); S(c,z,8,'#8a8a90'); S(c,quad((520,330),(600,250),(650,370)),8,'#8a8a90')
    c.restore(); c.restore()
def year_room(c,t,o,inside=None):
    base(c,t,'day',5.08,o,inside); web(c,-10,0,1.3,1); web(c,1090,0,1.1,-1); web(c,40,1140,.8,1); sofa_(c)
def inl(t,k,**q):
    return lambda c: (c.save(),c.clipRect(skia.Rect.MakeXYWH(760,690,290,830)),linda_(c,t,lerp(1040,902,k),1525,.52,**q),c.restore())
def s6(c,t,a,d):
    def f(c):
        o=ez(seg(a,.25,.6)); k=ez(seg(a,.4,.9))
        year_room(c,t,o,inl(t,k,eye=.7,mouth='grin',brow=16,armR=(720,560),bendR=-1,handR='open',armL=(330,900),hr=-7))
        skel(c,t,0,0); boxes(c,7)
    world_(c,f)
def s7(c,t,a,d):
    def f(c):
        k=1-ez(seg(a,.75,1.05)); o=1-ez(seg(a,1.0,1.2))
        year_room(c,t,o,inl(t,k,eye=1,mouth='open',brow=40,px=.2,armR=(640,780),bendR=-1,handR='open',armL=(400,780),handL='open'))
        skel(c,t,6*ez(seg(a,.2,.5)),0); boxes(c,7)
    world_(c,f)
def s8(c,t,a,d):
    def f(c):
        year_room(c,t,0); skel(c,t,14*math.sin(min(a,.45)/.45*math.pi*.5)-14*ez(seg(a,.45,.8)),86*bk(seg(a,.25,.55),1.6)); boxes(c,7)
    world_(c,f)
Lo.SETS['wroom_']=surf(room,1900,2600,1.15,400,200)
def Z(a,b,cx=540,cy=960,tr='cut'): return (cx,cy,a,0),(cx,cy,b,0),'s',tr
EDL_=[(0,'s1',*Z(1.0,1.04,558,1000),1344),(T2,'s2',*Z(1.02,1.10,520,1010,'zoom'),1344),(T3,'s3',*Z(1.14,1.06,500,1000),1344),(T4,'s4',*Z(1.03,1.10,520,1000),1344),(T5,'s5',*Z(1.10,1.03,540,990),1344),(T6,'s6',*Z(1.0,1.06,540,990,'zoom'),1344),(T7,'s7',*Z(1.10,1.14,600,1010),1344),(T8,'s8',*Z(1.14,1.24,500,1040),1344)]
film('wait',EDL_,dict(s1=s1,s2=s2,s3=s3,s4=s4,s5=s5,s6=s6,s7=s7,s8=s8),set(),shk=dict(s7=lambda t,a:imp(t,T7+1.18,26),s8=lambda t,a:imp(t,T8+.55,14)))
CAP=[('She said 5 minutes.',0,2.35),('5 minutes...',2.45,4.55),('1 hour...',4.65,6.75),('1 week...',6.85,8.95),('1 year...',9.05,10.95),('“Ready!”',11.3,12.65),('“Wrong shoes.”',12.85,14.05),('How long do YOU wait?',14.3,15.6)]
KT.CHK[:]=[[c_] for c_ in CAP]
if __name__=='__main__': KT.main()
