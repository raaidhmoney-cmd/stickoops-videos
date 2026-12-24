"""Fake Death, second edit: coverage, inserts, cuts on words, whip/zoom moves, word-by-word captions"""
import cv2
from fake import *
import fake as FK
_scene=FK.scene; _page=FK.page; OV=[None]
TOP=[False]
def scene2(c,setn,cx,cy,z,rot,fn,t,**k):
    if TOP[0] and setn=='church': setn='floortop'; k['dof']=False
    if OV[0]: cx,cy,z,rot=OV[0]; k['sx']=k['sy']=0
    _scene(c,setn,cx,cy,z,rot,fn,t,**k)
def page2(c,t,a,day,fn,z=1,rot=-2,tint=None):
    c.save(); OV[0] and cam(c,*OV[0]); _page(c,t,a,day,fn,1,rot,tint); c.restore()
FK.scene=scene2; FK.page=page2
# ------------------------------------------------ natural motion: breath, weight, eye darts, uneven blinks, speech nods
import random
def nz(t,k):
    """smooth 1-D noise"""
    i=math.floor(t); f=t-i; f=f*f*(3-2*f); h=lambda n:random.Random(n*7919+k*104729).uniform(-1,1); return h(i)*(1-f)+h(i+1)*f
def spring(a,f=3.2,z=5.5): return 1-math.exp(-z*a)*math.cos(2*math.pi*f*a) if a>0 else 0
def blinkn(t,k):
    # one blink per ~1.7 s at uneven times; shuts in 2 frames, opens in 4
    i=math.floor(t/1.7); b=(i+random.Random(i*31+k).uniform(.15,.8))*1.7; u=t-b
    return 1 if not 0<=u<.20 else (1-u/.06 if u<.06 else (u-.06)/.14)
def dart(t,k):
    i=math.floor(t/.62); j=lambda n:random.Random(n*53+k).uniform(-1,1); u=cl((t-i*.62)/.05); return j(i-1)*(1-u)+j(i)*u
_lit=FK.lit
def lit2(c,fn,p,t,x,y,sc,flip,**k):
    p=dict(p); g=p.get('guy'); who=(fn.__name__,(g or {}).get('face') or str((g or {}).get('skin'))); sd=sum(map(ord,str(who)))%97; dead=fn is mike and g and g.get('skin') in (DEAD.get('skin'),'#ffb3a6','#ff8f7d')
    ph=sd*.7; br=math.sin(2*math.pi*t*(.34 if not dead else .5)+ph); br=br if br>0 else br*.6          # in-breath fuller than the out-breath
    if 'sq' in p: p['sq']=p['sq']*(1+(.011 if not dead else .006)*br)
    still_=dead and p.get('eye',0)<.05
    am=.25 if still_ else 1
    if 'hy' in p: p['hy']+=-2.6*am*math.sin(2*math.pi*t*.34+ph-.6)+1.2*am*nz(t*1.7,sd+1)
    if 'hx' in p: p['hx']+=2.4*am*nz(t*1.1,sd+2)
    p['hr']=p.get('hr',0)+1.9*am*nz(t*.9,sd+3)
    sp=p.get('m',0) if p.get('mouth')=='talk' else max(0,p.get('talk',-1) or 0)
    if sp>.07 and 'hy' in p: p['hy']+=7*sp; p['hr']+=2.6*sp*nz(t*4,sd+4)     # the head drives the stressed syllables
    if not still_ and p.get('eye',0)>.2 and not p.get('noblink'):
        p['eye']*=blinkn(t,sd); p['px']=p.get('px',0)+.09*dart(t,sd); p['py']=p.get('py',0)+.05*dart(t+.2,sd+9)
    if 'sway' in p: p['sway']+=7*nz(t*.8,sd+5)
    for q in ('armL','armR'):
        if q in p and not dead: p[q]=(p[q][0]+3.0*nz(t*.9,sd+6),p[q][1]-3.2*math.sin(2*math.pi*t*.34+ph-.35))
    _lit(c,fn,p,t,x,y,sc,flip,**k)
FK.lit=lit2; lit=lit2
# ------------------------------------------------ a coffin that LIES on a bier
def floortop(c,r):
    """church floor straight from above: red runner, tiles, coloured window light"""
    grad(c,-200,2120,['#5b4c86','#4b3f76','#3d3266'])
    for y in range(-240,2200,180):
        for x in range(-360,1500,180): c.drawRect(skia.Rect.MakeXYWH(x+4,y+4,172,172),pt('#ffffff' if ((x+y)//180)%2 else '#140c30',.09 if ((x+y)//180)%2 else .16)); c.drawRect(skia.Rect.MakeXYWH(x,y,180,180),pt('#1a1230',.55,Style=skia.Paint.kStroke_Style,StrokeWidth=5))
    c.drawRect(skia.Rect.MakeLTRB(60,-300,1020,2300),pt('#a81d3a')); [c.drawLine(x,-300,x,2300,pt(LN if q%2==0 else '#ffc857',1,StrokeWidth=10)) for q,x in enumerate((60,92,1020,988))]
    for q in range(40): x,y=r.uniform(100,980),r.uniform(-200,2100); c.drawLine(x,y,x+r.uniform(-8,8),y+r.uniform(30,80),pt('#7d1029',.35,StrokeWidth=5))
    for q in range(26): x,y=r.uniform(-150,1230),r.uniform(-150,700); z=skia.Path(); w=r.uniform(60,130); z.moveTo(x,y); z.lineTo(x+w,y+r.uniform(-16,16)); z.lineTo(x+w*.9,y+w); z.lineTo(x-w*.1,y+w*.9); z.close(); c.drawPath(z,skia.Paint(Color=col(r.choice(GL),.20),BlendMode=skia.BlendMode.kScreen,AntiAlias=True,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,7)))
    glow(c,540,500,900,'#ffe2c0',.35); vign(c,'#0c0620',.65)
Lo.floortop=floortop; FK.floortop=floortop
_cb,_cf=FK.coffin_back,FK.coffin_front
def cb2(c,cx=540,y0=500,y1=1650,lid=1):
    # the velvet bier under it, seen from above, then the coffin box
    c.drawRoundRect(skia.Rect.MakeLTRB(cx-440,430,cx+440,1760),40,40,blur(pt('#000000',.55),30)); rr(c,cx-420,400,840,1330,34,'#5b2a86',LN,14); rr(c,cx-392,428,784,1274,24,'#6d36a0','#ffc857',9)
    for q in range(9): S(c,quad((cx-392,480+q*140),(cx-340,500+q*140),(cx-300,470+q*150)),6,'#4a1f70'); S(c,quad((cx+392,480+q*140),(cx+340,500+q*140),(cx+300,470+q*150)),6,'#4a1f70')
    for x,y in ((cx-352,470),(cx+352,470)): glow(c,x,y,190,'#ffb45c',.55); c.drawCircle(x,y,46,pt(LN)); c.drawCircle(x,y,36,pt('#ffc857')); c.drawCircle(x,y,22,pt('#fff6de')); c.drawCircle(x,y,9,pt('#ff9d2e'))
    _cb(c,cx,y0,y1,0)
def cf2(c,cx=540,t=0,y=1160,y1=1650,fl=True,pl=0):
    # white lily on the folded hands and flowers laid along the body
    c.save(); c.translate(cx+34,1212); c.rotate(24); S(c,quad((0,-10),(10,110),(-6,230)),16); S(c,quad((0,-10),(10,110),(-6,230)),7,'#3f9a4c'); S(c,quad((4,90),(60,60),(84,96)),18); S(c,quad((4,90),(60,60),(84,96)),8,'#3f9a4c')
    for q in (-56,-28,0,28,56): c.save(); c.rotate(q); z=cub([(0,8),(-34,-40),(-22,-88),(0,-118),(22,-88),(34,-40),(0,8)],True); F(c,z,'#ffffff'); S(c,z,8); c.restore()
    c.drawCircle(0,-14,15,pt('#ffc857')); c.restore()
    [flower(c,cx+x,y_,s_,cc,t) for x,y_,s_,cc in ((-236,1010,.95,'#ff7ab0'),(-226,1078,.8,'#ffffff'),(238,1016,.95,'#c9a2ff'),(226,1086,.8,'#ff7ab0'),(-176,1500,1.0,'#ffffff'),(-146,1566,.9,'#c9a2ff'),(172,1500,1.0,'#ff7ab0'),(140,1570,.9,'#ffffff'))]
FK.coffin_back=cb2; FK.coffin_front=cf2
_corpse=FK.corpse
def corpse2(c,p,t,cx=540,y=1560,sc=.80):
    sw=p['sweat']; p=dict(p,sweat=0); _corpse(c,p,t,cx,y,sc)
    # he is on his back: sweat runs off sideways to the pillow, not down the face
    if sw:
        for q,(x,yy,dr) in enumerate(((330,735,-1),(612,730,1),(300,880,-1),(662,905,1),(318,980,-1))):
            g=(t*.55+q*.31)%1; g_=g**2.4; X=cx+(x-500)+dr*50*g_; Y=yy-6*g_; al=min(1,5*g,5*(1-g)); c.save(); c.translate(X,Y); c.rotate(-90*dr); z=cub([(0,-24),(4,-8),(15,0),(15,9),(15,27),(-15,27),(-15,9),(-15,0),(-4,-8),(0,-24)],True); c.drawPath(z,pt('#8fd6f5',al)); S(c,z,6) if al>.6 else None; c.restore()
FK.corpse=corpse2
SX,RY=540,1190   # coffin centre and near rim in the side view
def hexs(pts): z=skia.Path(); z.moveTo(*pts[0]); [z.lineTo(*q) for q in pts[1:]]; z.close(); return z
def bier_back(c,t,cx=SX,ry=RY):
    c.drawOval(skia.Rect.MakeXYWH(cx-560,ry+330,1120,120),blur(pt('#0c0620',.65),22))
    far=[(cx-478,ry-62),(cx-296,ry-128),(cx+470,ry-92)]; near=[(cx+470,ry-22),(cx-296,ry),(cx-478,ry-28)]
    z=hexs(far+near); F(c,z,WOOD2); S(c,z,18); i_=hexs([(cx-456,ry-58),(cx-290,ry-114),(cx+450,ry-82),(cx+450,ry-20),(cx-290,ry-6),(cx-456,ry-30)]); c.drawPath(i_,skia.Paint(Shader=lin((0,ry-120),(0,ry),['#fff8f0','#e6c9bb']),AntiAlias=True)); c.save(); c.clipPath(i_,skia.ClipOp.kIntersect,True); [S(c,quad((cx-440+q*62,ry-130),(cx-426+q*62,ry-60),(cx-436+q*62,ry)),5,'#d9b3a4') for q in range(15)]; c.restore(); S(c,i_,9)
def pillow(c,cx=SX,ry=RY):
    c.save(); c.translate(cx-325,ry-138); c.rotate(15); c.scale(1.12,1.12); z=cub([(-150,40),(-176,-30),(-160,-86),(-96,-80),(-20,-98),(70,-96),(140,-74),(168,-40),(166,20),(140,60),(60,76),(-90,78),(-150,40)],True); F(c,z,'#ffffff'); S(c,z,13); S(c,quad((-120,-40),(-60,-20),(-20,-50)),6,'#d9c4d0'); S(c,quad((60,40),(100,20),(130,30)),6,'#d9c4d0'); c.restore()
def bier_front(c,t,cx=SX,ry=RY,pl=True,fl=True):
    a_=[(cx-486,ry-30),(cx-296,ry+4),(cx+478,ry-24)]; b_=[(cx+462,ry+168),(cx-290,ry+206),(cx-466,ry+160)]
    z=hexs(a_+b_); c.drawPath(z,skia.Paint(Shader=lin((0,ry-20),(0,ry+210),['#b5673d','#8a4526','#5e2b16']),AntiAlias=True)); hd=hexs([a_[0],a_[1],b_[1],b_[2]]); F(c,hd,'#6d331b'); S(c,hd,12); S(c,z,18); S(c,skia.Path().moveTo(cx-476,ry-6).lineTo(cx-296,ry+28).lineTo(cx+472,ry),8,'#e09a62')
    for yy in (70,125): S(c,quad((cx-270,ry+yy),(cx+80,ry+yy-4),(cx+452,ry+yy-22)),5,'#5e2b16')
    for x in (cx-176,cx+352): c.drawRoundRect(skia.Rect.MakeXYWH(x-62,ry+88,124,24),12,12,pt(LN)); c.drawRoundRect(skia.Rect.MakeXYWH(x-54,ry+95,108,11),6,6,pt('#ffd15c')); [(c.drawCircle(x+s_*52,ry+84,17,pt(LN)),c.drawCircle(x+s_*52,ry+84,10,pt('#ffc857'))) for s_ in (-1,1)]
    if pl: rr(c,cx-50,ry+34,270,122,12,'#ffd15c','#050505',11); text(c,'MIKE',cx+85,ry+98,64,'#5e2b16',tf=Di.HAND); text(c,'he was okay',cx+85,ry+141,40,'#5e2b16',tf=Di.HAND)
    # velvet table: the coffin rests on it
    z=skia.Path(); z.moveTo(cx-500,ry+158); z.lineTo(cx-292,ry+202); z.lineTo(cx+496,ry+164); z.lineTo(cx+478,ry+390); z.lineTo(cx-486,ry+390); z.close(); c.drawPath(z,skia.Paint(Shader=lin((0,ry+160),(0,ry+390),['#7d3fb5','#5b2a86','#3a1760']),AntiAlias=True)); [S(c,quad((cx-440+q*98,ry+190),(cx-452+q*98,ry+290),(cx-436+q*98,ry+384)),7,'#3a1760') for q in range(10)]; S(c,z,15); S(c,skia.Path().moveTo(cx-478,ry+372).lineTo(cx+470,ry+372),16,'#ffc857'); [c.drawLine(cx-470+q*24,ry+374,cx-470+q*24,ry+394,pt('#ffc857',1,StrokeWidth=7)) for q in range(40)]
    if fl: [flower(c,cx+x,ry+dy,s_,cc,t) for x,dy,s_,cc in ((250,-26,1.0,'#ffffff'),(312,-44,1.1,'#ff7ab0'),(378,-30,1.0,'#c9a2ff'),(438,-34,.9,'#ffffff'),(-452,-18,.85,'#ff7ab0'))]
def lying(c,p,t,cx=SX,ry=RY,rot=-71,dx=0,dy=0,up=0):
    """Mike on his back, head on the pillow (left); up 0..1 sits him up"""
    sc=.66; r_=lerp(rot,0,up); x=lerp(cx+392,cx-40,up); y=lerp(ry+6,ry+262,up); sw=p['sweat']; p=dict(p,sweat=0); c.save(); c.translate(x+dx,y+dy); c.rotate(r_); lit(c,mike,p,t,0,0,sc,True,side=-1,warm_='#ffd9a0',dark='#160a30',a=.30,feet=False); c.restore()
def lily(c,cx=SX,ry=RY):
    c.save(); c.translate(cx+142,ry-96); c.rotate(-62); S(c,quad((0,0),(8,80),(0,150)),14); S(c,quad((0,0),(8,80),(0,150)),6,'#3f9a4c')
    for q in (-50,-25,0,25,50): c.save(); c.rotate(q); z=cub([(0,6),(-24,-28),(-16,-62),(0,-84),(16,-62),(24,-28),(0,6)],True); F(c,z,'#ffffff'); S(c,z,7); c.restore()
    c.restore()
WL='#ffb0d0'
def side(c,t,a,d,kind):
    fl=True
    def f(c):
        candles(c,t,((40,1330),(1050,1330)))
        p=DP(armL=(560,985),armR=(596,985)); dx=dy=0; up=0
        if kind=='hook':
            cr=math.sin(a*21)*(.45+.55*max(0,math.sin(a*5.2+.8))); lp=LP(veil=1,eye=.30,px=-.5,py=.4,mouth='open',brow=8,brow_a=-16,armR=(668,650),bendR=1,handR=HK,armL=(392,1000),blush=.6); lp['hy']=5*cr; lp['hr']=-6+2*cr; lit(c,widow,lp,t,770,1520,.84,True,side=1,warm_=WL,dark='#10062a',a=.4)
            for q in range(7): g=(a*1.7+q/7)%1; s_=-1 if q%2 else 1; x=770+s_*(110+90*g); y=850-130*math.sin(g*2.5)+400*g*g; c.drawCircle(x,y,14,pt(LN)); c.drawCircle(x,y,9,pt('#8fd6f5'))
        if kind=='fly': g=cl(a/d); p['fly']=(lerp(1100,700,ez(g))+130*math.sin(g*15)*(1-g*.6),lerp(200,520,g)+110*math.cos(g*12),40*math.sin(g*20))
        if kind=='boss':
            s_=eo(seg(a,.0,.42)); st_=abs(math.sin(a*15))*(1-s_)*26; b=P(guy=BOSS,eye=.5,px=.75,py=.55,smirk=0,mouth='flat',brow=-4,brow_a=-10,armL=(400,1040),handL='fist',armR=(690,900),bendR=1,handR='fist'); b['hr']=lerp(9,-18,ez(seg(a,.12,.5)))-5*math.exp(-6*max(0,a-.42))*math.sin(14*max(0,a-.42)); b['lean']=0; lit(c,mike,b,t,lerp(1240,760,s_),1600-st_,1.08,True,side=-1,warm_='#ffe2a0',dark='#1a0a30',a=.44,feet=False)
            p['eye']=.45*ez(seg(a,.32,.42))*(1-ez(seg(a,.64,.70))); p['px']=-.6; p['py']=0; p['mouth']='worry' if a>.3 else 'flat'; dx=3*math.sin(a*70) if a>.3 else 0
        if kind=='hands':
            T_=t; h0=WT(5,5); g=ez(seg(T_,h0-.12,h0+.30)); g3=spring(T_-h0-.30,2.6,7) if T_>h0+.30 else 0
            lp=LP(veil=1,eye=.55,px=lerp(-.35,.8,ez(seg(T_,12.0,12.12))),py=.2,mouth='smile' if g>.6 else 'lips',brow=14,blush=lerp(.3,1,g),armR=(lerp(640,752,g),lerp(985,782,g)-30*math.sin(math.pi*g)),bendR=1,handR='fist',armL=(392,1000)); lp['hr']=5*g+2*g3; lit(c,widow,lp,t,505,1510,.82,False,side=1,warm_=WL,dark='#10062a',a=.42)
            look=ez(seg(T_,12.55,12.65)); sp=P(guy=STEVE,eye=lerp(.66,.36,g),px=lerp(.1,.75,look),py=lerp(.55,.1,look),smirk=ez(seg(T_,h0+.2,h0+.4)),mouth='flat' if T_<h0+.3 else 'smirk',brow=4+14*g,armR=(lerp(640,754,g),lerp(985,782,g)-24*math.sin(math.pi*g)),bendR=1,handR='fist',armL=(400,1030)); sp['hr']=-4*look+3*g3; lit(c,mike,sp,t,925,1510,.82,True,side=-1,warm_='#a8c8ff',dark='#10062a',a=.42,feet=False)
            hy=1032; g2=ez(seg(T_,h0+.24,h0+.34))
            p['eye']=.40*ez(seg(T_,h0+.38,h0+.5)); p['px']=.2; p['py']=.6
        if kind=='shake': k_=cl(a/d); p.update(vein=1.8,mouth='worry',brow=-10,brow_a=22,guy={**DEAD,'skin':'#ff8f7d'}); dx,dy=7*math.sin(a*85),4*math.cos(a*77)
        if kind=='alive':
            up=-.05*math.sin(math.pi*cl(a/.07)) if a<.07 else ez(seg(a,.07,.25))+(.16*math.exp(-7*(a-.25))*math.sin(15*(a-.25)) if a>.25 else 0); e=env_(t,'mike'); p['noblink']=1; lag=26*math.sin(math.pi*seg(a,.07,.30))-9*math.exp(-6*max(0,a-.30))*math.sin(16*max(0,a-.30)); p.update(hair=1,px=0,py=0,smirk=0,eye=1,brow=60,mouth='talk',m=max(.55,e),armL=(250,640),armR=(745,650),bendL=1,bendR=-1,handL='open',handR='open',over=1,sq=1+.09*math.sin(cl((a-.05)/.3)*math.pi)-.05*math.exp(-6*max(0,a-.35))*math.sin(16*max(0,a-.35)),hr=lag); p['armL']=(250,lerp(980,640,ez(seg(a,.10,.32)))+14*math.sin(a*19)); p['armR']=(745,lerp(980,650,ez(seg(a,.13,.35)))+14*math.sin(a*19+1.2))
        if kind=='hear': up=1; w_=math.sin(a*13); p.update(hair=.5,eye=.95,px=.5,smirk=0,mouth='open',m=.45,brow=40,armR=(745+20*w_,690),handR='open',bendR=1,armL=(260-20*w_,700),handL='open',over=1,hr=5*math.sin(a*13-.7)); p['noblink']=1
        cx=SX+(240 if kind=='hear' else 0); ox=dx*.5 if kind=='shake' else 0
        bier_back(c,t,cx+ox); pillow(c,cx+ox); lying(c,p,t,cx+ox,dx=dx,dy=dy,up=up); up<.1 and kind!='fly' and lily(c,cx+ox); up<.1 and kind=='fly' and lily(c,cx)
        bier_front(c,t,cx+ox,pl=not(kind=='hear' and t>26.2 or kind=='hands' and t>12.31))
        if kind=='shake':
            for q in range(8): g=(a*2.2+q/8)%1; c.drawCircle(cx-300+(q%3-1)*90,980-240*g,lerp(16,60,g),blur(pt('#ffffff',.8*(1-g)),5))
        if kind=='hands' and g2>.02:
            if g2>.5:
                hx=715; glow(c,hx,hy,190,'#ffd0e4',.75); c.drawCircle(hx,hy,42,pt(LN)); [c.drawLine(hx-32,hy-23+q*15,hx+30,hy-27+q*15,pt('#4a4a5c',1,StrokeWidth=5)) for q in range(4)]; [c.drawCircle(hx+25,hy-24+q*15,6.5,pt('#e3263e')) for q in range(4)]; c.drawCircle(hx-26,hy-6,9,pt('#ffc857',1,Style=skia.Paint.kStroke_Style,StrokeWidth=5)); c.drawCircle(hx-33,hy-14,4,pt('#ffffff'))
                for q in range(5): w=((a*.9+q*.2)%1); heart(c,hx+34*math.sin(q*2.1+w*4),lerp(hy-50,hy-520,w),lerp(.35,.75,w),min(1,4*(1-w)))
        if kind=='alive':
            for q in range(16): an=math.pi*((1.03 if q%2 else 1.74)+.23*((q*7)%16)/15); v=520+((q*37)%5)*90; x=540+math.cos(an)*(250+v*a*1.7); y=1120+math.sin(an)*v*a*2.1+1100*a*a; c.save(); c.translate(x,y); c.rotate(a*400+q*40); flower(c,0,0,.95,('#ffffff','#ff7ab0','#c9a2ff')[q%3]); c.restore()
        if kind=='hear':
            e=env_(t,'linda'); lk=seg(a,.75,1.0); lp=LP(veil=0,eye=.6*blink(a,[.62]),px=lerp(-.9,.2,lk),talk=e if e>.07 else -1,mouth='lips',brow=20,armL=(330,690),bendL=1,handL='open',armR=(640,980),over=1); lp['hr']=lerp(-9,3,ez(lk)); lit(c,widow,lp,t,290,1760,1.04,False,side=1,warm_='#ffd0a0',dark='#12062a',a=.38)
    FK.scene(c,'church',540,1000,1.0,0,f,t,pre=(lambda c:rays(c,500,840,'#ffe9a0',.34,t,16)) if kind=='alive' else None); godrays(c,t,.13)
    if kind=='hook' and t>1.12: k=bk(seg(t,1.12,1.28),.8); c.save(); c.translate(540,215); c.rotate(-3); c.scale(k,k); text(c,'$1,000,000',0,50,178,'#57e07a','#050505',46,sh=10); c.restore()
    if kind=='fly': mt(c,'MINUTE 1',a)
    if kind=='hands' and t<12.4: mt(c,'MINUTE 30',t-11.24)
def HK(c): z=cub([(-44,-60),(10,-90),(50,-60),(52,-10),(40,30),(-20,36),(-46,10),(-64,-10),(-62,-40),(-44,-60)],True); F(c,z,'#ffffff'); S(c,z,8)
# ------------------------------------------------ inserts
def clock(c,t,a,d,m0,m1,cx=540,cy=760,fill=False):
    """church wall clock, the minute hand races from m0 to m1"""
    im,b,r=Lo.st('church'); z=1.25+.1*a; c.save(); cam(c,540,900,z,0); c.drawImageRect(b,r,LQ); c.restore(); c.drawPaint(pt('#120a26',.45))
    g=ez(seg(a,.05,d*.80)); m=lerp(m0,m1,g)+ (0 if g<1 else .5*math.sin((a-d*.8)*60)*math.exp(-(a-d*.8)*16)); k=lerp(1.10,1,eo(a/.16)); c.save(); c.translate(cx,cy); c.scale(k,k)
    c.drawCircle(14,26,470,blur(pt('#000000',.6),26)); c.drawCircle(0,0,466,pt('#050505')); c.drawCircle(0,0,452,skia.Paint(Shader=lin((-400,-400),(400,400),['#ffe9a0','#d9922e','#7a4312']),AntiAlias=True)); c.drawCircle(0,0,392,pt('#050505')); c.drawCircle(0,0,380,skia.Paint(Shader=rad((-80,-110),620,['#fffdf4','#fbeed2','#d9bf95']),AntiAlias=True))
    if fill or m1>0:
        z_=skia.Path(); z_.moveTo(0,0); z_.arcTo(skia.Rect.MakeLTRB(-372,-372,372,372),-90,min(359.9,m*6),False); z_.close(); c.drawPath(z_,pt('#e3263e',.30 if not fill else .42))
    for q in range(60):
        an=q*math.pi/30; r0=300 if q%5==0 else 338; c.drawLine(r0*math.sin(an),-r0*math.cos(an),360*math.sin(an),-360*math.cos(an),pt('#050505',1,StrokeWidth=20 if q%5==0 else 8))
    for q in range(12): an=q*math.pi/6; text(c,str((q*5) or 60),238*math.sin(an),-238*math.cos(an)+26,74,'#2a1a3a')
    n=5 if 0<g<1 and m1-m0>5 else 1
    for q in range(n):
        an=(m-(n-1-q)*(m1-m0)*.012)*math.pi/30; al=(q+1)/n; c.save(); c.rotate(math.degrees(an)); z_=skia.Path(); z_.moveTo(-17,70); z_.lineTo(-13,-250); z_.lineTo(-40,-250); z_.lineTo(0,-338); z_.lineTo(40,-250); z_.lineTo(13,-250); z_.lineTo(17,70); z_.close(); c.drawPath(z_,pt('#b3122b',al)); al==1 and S(c,z_,9); c.restore()
    c.drawCircle(0,0,40,pt('#050505')); c.drawCircle(0,0,26,pt('#ffc857')); z_=skia.Path(); z_.addArc(skia.Rect.MakeLTRB(-422,-422,422,422),200,60); S(c,z_,16,'#fff6d8'); c.restore()
def bigfly(c,t,a,d):
    """the fly came dressed for the funeral"""
    im,b,r=Lo.st('floortop'); c.save(); cam(c,560+260*a,820,2.3+.5*a,6); c.drawImageRect(b,r,LQ); c.restore(); c.saveLayer(None,skia.Paint(ImageFilter=skia.ImageFilters.Blur(13,13))); c.save(); cam(c,420,1010,1.5+.8*a,-4); cb2(c,540); corpse2(c,DP(),t,540,1560,.80); cf2(c,540,t); c.restore(); c.restore(); c.drawPaint(pt('#120a26',.22))
    k=lerp(.72,1.12,ez(a/d)); c.save(); c.translate(560+22*math.sin(t*21),760+18*math.cos(t*27)); c.rotate(-8+4*math.sin(t*15)); c.scale(k,k)
    for s_ in (-1,1):
        for q in range(3): c.save(); c.translate(s_*120,-90); c.rotate(s_*(-38+22*math.sin(t*190+q*2.1))); c.drawOval(skia.Rect.MakeXYWH(-20 if s_>0 else -400,-95,420,180),pt('#dff1ff',.26)); c.drawOval(skia.Rect.MakeXYWH(-20 if s_>0 else -400,-95,420,180),pt('#1a1230',.55,Style=skia.Paint.kStroke_Style,StrokeWidth=7)); c.restore()
    for s_ in (-1,1):
        for q in range(3): S(c,quad((s_*120,150+q*40),(s_*(300+q*20),150+q*70),(s_*(250+q*30),330+q*46+10*math.sin(t*30+q)),),17)
    c.drawOval(skia.Rect.MakeXYWH(-205,-120,410,500),pt('#050505')); c.drawOval(skia.Rect.MakeXYWH(-186,-102,372,464),skia.Paint(Shader=rad((-60,20),420,['#6d6a92','#3a3656','#17142a']),AntiAlias=True)); [S(c,quad((-168,y),(0,y+40),(168,y)),9,'#17142a') for y in (170,240,305)]
    c.drawOval(skia.Rect.MakeXYWH(-190,-250,380,320),pt('#050505')); c.drawOval(skia.Rect.MakeXYWH(-172,-232,344,284),pt('#4b4768'))
    for s_ in (-1,1):
        c.drawOval(skia.Rect.MakeXYWH(s_*118-104,-262,208,240),pt('#050505')); rr_=skia.Rect.MakeXYWH(s_*118-90,-248,180,212); z=skia.Path(); z.addOval(rr_); c.drawPath(z,skia.Paint(Shader=rad((s_*118-30,-190),190,['#ff8a7a','#e3263e','#7d0f22']),AntiAlias=True)); c.save(); c.clipPath(z,skia.ClipOp.kIntersect,True); [c.drawLine(s_*118-120+q*26,-260,s_*118-60+q*26,-20,pt('#4a0714',.5,StrokeWidth=4)) for q in range(9)]; [c.drawLine(s_*118-100,-250+q*26,s_*118+100,-262+q*26,pt('#4a0714',.5,StrokeWidth=4)) for q in range(10)]; c.restore(); c.drawOval(skia.Rect.MakeXYWH(s_*118-58,-226,44,56),pt('#ffffff',.85))
    S(c,quad((-62,10),(0,48),(62,10)),12); 
    # hand rubbing + bow tie + top hat
    rb=16*math.sin(t*40); S(c,quad((-130,110),(-60,190),(6,120+rb)),18); S(c,quad((130,110),(60,190),(-6,120-rb)),18)
    z=skia.Path(); z.moveTo(0,84); z.lineTo(-84,44); z.lineTo(-84,124); z.lineTo(0,84); z.lineTo(84,44); z.lineTo(84,124); z.close(); F(c,z,'#7b2b4a'); S(c,z,10); c.drawCircle(0,84,19,pt('#050505'))
    c.save(); c.rotate(7); rr(c,-104,-440,208,186,10,'#241c3a',LN,12); c.drawRect(skia.Rect.MakeXYWH(-98,-312,196,38),pt('#b3122b')); rr(c,-170,-276,340,34,16,'#241c3a',LN,12); c.restore(); c.restore()
def react(c,t,a,d,kind):
    fk=.8+.2*math.sin(t*33)*math.sin(t*13); fire=kind=='fire'
    def f(c):
        cb2(c,540); p=DP(); 
        if kind=='sweat': p.update(eye=.10+.06*math.sin(a*40),px=.5,mouth='grit',sweat=1.4,brow=26,hx=3*math.sin(a*80))
        if kind=='nod': n_=math.sin(cl(a/.5)*math.pi*2); p.update(eye=0,smirk=1,mouth='smirk',hy=13*n_,hr=2*n_,brow=14)
        if kind=='pop': g=bk(seg(a,.06,.16),2.4); p.update(eye=.98*g,px=.0,py=.1,mouth='open' if a>.12 else 'flat',m=.35,brow=52*g,sweat=1 if a>.2 else 0,hx=2*math.sin(a*70)); 
        if kind=='pop' and a>.42: p['px']=-.8*ez(seg(a,.42,.50))
        if kind=='smirk': p.update(eye=.46,px=-.2 if a<.45 else .6,smirk=1,mouth='smirk',brow=14)
        if kind=='glare': g=bk(seg(a,.04,.16),1.8); p.update(eye=.42*g,px=-.75 if math.sin(a*16)>0 else -.5,py=.2,mouth='worry',brow=0,brow_a=22,vein=1.8*g,hx=4*math.sin(a*70))
        if kind=='smug': p.update(eye=.30*(1-ez(seg(a,.12,.3))),smirk=1,mouth='smirk',brow=16,px=-.5)
        if kind=='fire': g=bk(seg(a,.09,.15),2.6); p.update(eye=1*g,px=0,py=.05,smirk=1-g,mouth='smirk' if a<.09 else 'worry',brow=60*g,hx=5*math.sin(a*90)*g)
        corpse2(c,p,t,540,1560,.80); cf2(c,540,t)
    FK.scene(c,'church',540,900,2,0,f,t,dof=True)
    if fire: c.drawPaint(skia.Paint(Shader=lin((0,1920),(0,300),[('#ff4a10',.75*fk),('#ff9d2e',.10)]),BlendMode=skia.BlendMode.kScreen)); [c.drawCircle((q*173+50*math.sin(t*2+q))%1080,1920-((a*1500+q*151)%1800),4+q%5,pt('#ffc83a',.95)) for q in range(26)]
def lighter(c,t,a,d):
    on=ez(seg(a,.10,.14)); fk=.9+.1*math.sin(t*61)*math.sin(t*23); im,b,r=Lo.st('church'); c.save(); cam(c,560,900,1.8+.25*a,3); c.drawImageRect(b,r,LQ); c.restore(); c.drawPaint(pt('#1a0208',.62)); on and glow(c,540,560,900*fk,'#ff8a2e',.75*on)
    k=lerp(1.42,1.62,ez(a/d)); c.save(); c.translate(555,1060); c.scale(k,k); c.rotate(-5); c.drawRect(skia.Rect.MakeXYWH(-110,-110,240,420),blur(pt('#000000',.6),20))
    S(c,quad((160,1100),(250,560),(120,250)),64); S(c,quad((160,1100),(250,560),(120,250)),34,'#fbe3d6')
    lidr=-118*eo(seg(a,0,.08)); c.save(); c.translate(-118,-128); c.rotate(lidr); rr(c,0,-120,236,122,16,'#d9b25a',LN,13); c.drawRect(skia.Rect.MakeXYWH(16,-104,26,92),pt('#fff2c0',.7)); c.restore()
    rr(c,-74,-196,148,74,8,'#8d99a6',LN,11); [c.drawCircle(-44+q*44,-160,9,pt('#050505')) for q in range(3)]; c.drawCircle(92,-160,27,pt('#050505')); c.drawCircle(92,-160,17,pt('#b9c4d0'))
    rr(c,-118,-128,236,360,18,'#d9b25a',LN,13); c.drawRect(skia.Rect.MakeXYWH(-98,-108,30,318),pt('#fff2c0',.65)); text(c,'♥ ME',14,-58,50,'#5e2b16',tf=Di.HAND)
    for q in range(4): y=8+q*62; S(c,quad((190,y+40),(60,y-22),(-92+q*10,y+12)),50); S(c,quad((190,y+40),(60,y-22),(-92+q*10,y+12)),29,'#fbe3d6'); c.drawOval(skia.Rect.MakeXYWH(-112+q*10,y-7,38,34),pt('#050505')); c.drawOval(skia.Rect.MakeXYWH(-107+q*10,y-2,28,24),pt('#d22b3f'))
    if on>0:
        h=330*on*fk; w=78*on; sw=26*math.sin(t*19)
        for hh,ww,cc in ((1,1,'#ff5a1a'),(.76,.72,'#ffb52e'),(.46,.42,'#fff6c0')): z=cub([(0,-190),(-ww*w*1.3,-190-h*hh*.25),(-ww*w,-190-h*hh*.55),(sw*hh,-190-h*hh),(ww*w,-190-h*hh*.55),(ww*w*1.3,-190-h*hh*.25),(0,-190)],True); F(c,z,cc); hh==1 and S(c,z,10)
    if .07<a<.16: [c.drawLine(92,-160,92+130*math.cos(q*.9),-190+130*math.sin(q*.9),pt('#fff6c0',1,StrokeWidth=8)) for q in range(7)]
    c.restore()
INS=dict(ck0=lambda c,t,a,d:clock(c,t,a,d,0,60,fill=True),ck1=lambda c,t,a,d:clock(c,t,a,d,1,10),ck2=lambda c,t,a,d:clock(c,t,a,d,10,30),mac=bigfly,**{k:(lambda c,t,a,d,k=k:side(c,t,a,d,k[1:])) for k in ('Shook','Sfly','Sboss','Shands','Sshake','Salive','Shear')},smirk=lambda c,t,a,d:react(c,t,a,d,'smirk'),glare=lambda c,t,a,d:react(c,t,a,d,'glare'),sweat=lambda c,t,a,d:react(c,t,a,d,'sweat'),nod=lambda c,t,a,d:react(c,t,a,d,'nod'),pop=lambda c,t,a,d:react(c,t,a,d,'pop'),smug=lambda c,t,a,d:react(c,t,a,d,'smug'),fire=lambda c,t,a,d:react(c,t,a,d,'fire'),zip=lighter)
# ------------------------------------------------ the cut list
def V(x,y,z,r=0,sy=680): return (x,y+(960-sy)/z,z,r)      # put world point (x,y) at screen height sy
E=lambda *v:v; ME=(493,863)
#  time, picture, camera from, camera to, move (s=slow drift, c=crash in 0.14 s, l=late crash at given second), transition in, caption y
MF=(300,1035)   # Mike's face in the side view
EDL=[
(0,'smirk',V(493,863,1.62,-9),V(493,863,1.85,-5),'s','',1440),
(.79,'Shook',(540,1010,1.0,0),(540,1010,1.03,.5),'s','cut',1500),
(1.30,'Shook',(540,1010,1.03,.5),(500,1000,1.22,-1),'c','',1500),
(2.35,'plan',(540,960,1.0,0),(540,960,1.05,0),'s','up',1130),
(3.24,'plan',(540,960,1.02,0),(575,860,1.17,1),'c','',1130),
(4.02,'ck0',None,None,'s','zoom',1440),
(4.74,'Sfly',(540,1010,1.0,0),(470,1010,1.28,-1),'s','zoom',1500),
(5.36,'mac',None,None,'s','whipl',1440),
(5.73,'fly',V(470,900,2.4,8,660),V(470,900,2.8,3,660),'s','cut',1440),
(6.24,'fly',V(493,863,2.0,-7),V(493,863,1.7,-4),'s','',1440),
(6.70,'ck1',None,None,'s','whipr',1440),
(7.02,'boss',(540,960,1.06,-1),(540,960,1.13,2),'s','',1440),
(7.93,'Sboss',(540,1010,1.0,-1),(500,990,1.10,1),'s','cut',1500),
(8.76,'boss',(540,960,1.12,0),(540,960,1.16,-2),'s','cut',1440),
(9.53,'boss',(540,960,1.16,0),(545,800,1.42,-3),'c','',1440),
(10.34,'sweat',V(493,863,2.5,7),V(493,863,2.7,3),'s','cut',1440),
(10.74,'ck2',None,None,'s','whipl',1440),
(11.24,'Shands',(540,1010,1.0,0),(540,1010,1.04,0),'s','zoom',1500),
(12.31,'Shands',V(900,800,1.55,3),V(900,800,1.72,-1),'s','whipr',1440),
(13.13,'Shands',V(712,1000,1.55,-2,900),V(714,1010,1.95,2,860),'s','whipl',1500),
(13.84,'glare',V(493,863,1.7,-6),V(493,863,2.2,-10),'c','cut',1440),
(14.55,'still',V(493,863,1.30,-8,740),V(493,863,1.35,-8,740),'s','cut',1440),
(14.92,'still',V(493,863,1.75,7),V(493,863,1.80,7),'s','cut',1440),
(15.09,'still',V(493,863,2.2,-6),V(493,863,2.25,-6),'s','cut',1440),
(15.29,'still',V(493,863,2.9,5,700),V(493,863,3.1,0,700),'s','cut',1440),
(15.74,'Sshake',(540,1010,1.0,0),(520,1010,1.05,0),'s','cut',1500),
(16.13,'priest',(545,1010,1.0,-1),(545,1000,1.06,1),'s','fade',1360),
(16.92,'priest',V(500,737,1.35,1),V(500,737,1.42,0),'c','',1360),
(17.52,'priest',V(480,737,1.75,-2),V(480,737,1.85,0),'c','',1360),
(18.14,'nod',V(493,863,1.6,8),V(493,863,1.75,5),'s','cut',1440),
(18.70,'priest',V(480,737,1.35,2),V(480,737,2.05,-3),'x','cut',1360),
(19.44,'pop',V(493,863,1.9,-6),V(493,863,2.5,-2),'c','cut',1440),
(20.12,'wink1',V(493,863,1.5,-9),V(493,863,1.75,-5),'s','cut',1440),
(20.92,'wink2',V(560,735,1.25,2),V(560,735,1.32,0),'s','whipr',1360),
(21.50,'wink2',V(560,735,1.40,0),V(560,735,1.52,2),'s','',1360),
(21.96,'wink2',V(640,735,1.52,0),V(655,735,2.35,5),'c','',1360),
(22.44,'smug',V(493,863,1.4,7),V(493,863,1.52,4),'s','whipl',1440),
(22.87,'crem',(525,955,1.30,0),(525,955,1.36,0),'s','cut',1360),
(23.10,'crem',(525,955,1.36,0),V(545,745,1.95,5,700),'c','',1360),
(23.62,'zip',None,None,'s','cut',1580),
(23.94,'fire',V(493,863,1.8,-5),V(493,863,2.6,-9),'c','cut',1440),
(24.23,'Salive',(520,980,1.25,0),(530,1000,1.04,0),'e','flash',1500),
(25.03,'nope',(540,1050,1.0,0),(540,1040,1.03,0),'s','cut',1385),
(25.41,'Shear',(500,1020,1.0,-2),(490,1010,1.06,0),'s','whipl',1500),
(26.22,'Shear',(760,960,1.62,3),(760,950,1.75,-2),'s','whipr',1500),
(26.76,'Shear',V(360,840,1.40,0,720),V(360,840,1.50,2,720),'s','whipl',1500),
(27.10,'nope',(540,1050,1.12,0),(540,1050,1.0,0),'e','cut',1385),
(27.74,'nope',V(560,1610,1.9,-3,760),V(560,1610,2.15,2,760),'s','whipr',1440),
(28.16,'lid',None,None,'s','cut',1440)]
ET=[e[0] for e in EDL]+[D]
def curcam(e,a,d):
    A,B=e[2],e[3]
    if A is None: return None
    m=e[4]; k=cl(a/d)
    if m=='c': k=.86*bk(cl(a/.17),1.3)+.14*cl(a/d)
    elif m=='e': k=eo(a/.32)
    elif m=='x': k=cl(a/d)**2.4
    q=[lerp(x,y,k) for x,y in zip(A,B)]; q[0]+=2.2*math.sin(a*5.1+e[0]); q[1]+=2.0*math.sin(a*6.3+2*e[0])
    n=e[1]; s_=0
    if n=='still': s_=3+7*cl((e[0]+a-14.55)/1.2)
    if n in('Salive','fire') : s_=26*max(0,1-a/.45)**2 if n=='Salive' else 7
    if e[4]=='c' and a<.4: s_+=9*max(0,1-a/.35)**2
    q[0]+=s_*math.sin(a*97); q[1]+=s_*math.cos(a*83); return tuple(q)
def raw(t):
    i=max(k for k in range(len(EDL)) if t>=ET[k]-1e-6); e=EDL[i]; a=t-ET[i]; d=ET[i+1]-ET[i]; s=skia.Surface(W,H); c=s.getCanvas(); c.clear(skia.ColorBLACK); OV[0]=curcam(e,a,d)
    TOP[0]=e[1] in('fly','still','wink1','smirk','glare','sweat','nod','pop','smug','fire')
    if e[1] in INS: INS[e[1]](c,t,a,d)
    else: FK.film5(c,t,e[1],False)
    OV[0]=None; return s.toarray(colorType=skia.kRGB_888x_ColorType)[:,:,:3].copy()
TR={'whipl':(-1,0),'whipr':(1,0),'up':(0,1)}; WD=.115
def slide(f,dx,dy,bl):
    f=cv2.warpAffine(f,np.float32([[1,0,dx],[0,1,dy]]),(W,H),borderMode=cv2.BORDER_REPLICATE); n=int(bl)|1
    return cv2.blur(f,(n,1) if dx else (1,n)) if n>3 and (dx or dy) else f
def zoomb(f,z,sp):
    ac=np.zeros_like(f,np.uint16)
    for q in range(6): m=cv2.getRotationMatrix2D((W/2,H*.40),0,z*(1+sp*q/6)); ac+=cv2.warpAffine(f,m,(W,H),borderMode=cv2.BORDER_REPLICATE)
    return (ac//6).astype(np.uint8)
def post(t):
    f=None; n=min(range(1,len(EDL)),key=lambda k:abs(ET[k]-t)); u=t-ET[n]; tr=EDL[n][5]
    e=max(k for k in range(len(EDL)) if t>=ET[k]-1e-6); fast=(EDL[e][4] in 'ce' and t-ET[e]<(.42 if EDL[e][1]=='Salive' else .16)) or (EDL[e][1]=='Sboss' and t-ET[e]<.45) or (EDL[e][1]=='Shands' and 13.05<t<13.55) or EDL[e][1] in('mac',) or (EDL[e][1]=='lid' and .1<t-ET[e]<.8)
    if fast: nx=ET[e+1]-.002; n_=7 if EDL[e][1]=='Salive' and t-ET[e]<.34 or EDL[e][1]=='Sboss' and t-ET[e]<.2 else 4; ac=sum(raw(min(t+q/n_/FPS*.5,nx)).astype(np.uint16) for q in range(n_)); f=(ac//n_).astype(np.uint8)
    else: f=raw(t)
    if tr in TR and abs(u)<WD:
        x,y=TR[tr]; k=1-abs(u)/WD; o=k**2.2*.62; sg=-1 if u<0 else 1; f=slide(f,sg*x*o*W,sg*y*o*H,30+230*k**1.4)
    elif tr=='zoom' and abs(u)<.10:
        k=1-abs(u)/.10; f=zoomb(f,1+(.55 if u<0 else .30)*k**2,.22*k)
    elif tr=='fade' and abs(u)<.13: f=(f*(abs(u)/.13)).astype(np.uint8) if u<0 else (f*min(1,.25+u/.13)).astype(np.uint8)
    elif tr=='flash' and -.001<=u<.14:
        k=1-u/.14; f=zoomb(f,1+.35*k**2,.20*k); f=np.clip(f.astype(np.float32)+np.float32([255,236,170])*(.50*k**1.6),0,255).astype(np.uint8)
    return f
# ------------------------------------------------ captions: every word lands when it is said
CHK=Lo.CH; TINY={'a','the','his','for','at','did','i','or','him',"wife's"}
def cap2(c,t):
    for i,ch in enumerate(CHK):
        s0=ch[0][1]-.04 if i else -1; nx=CHK[i+1][0][1]-.05 if i+1<len(CHK) else 1e9; end=min(nx,ch[-1][2]+.30)
        if ch[0][0]=='fifty': end=10.33
        if ch[-1][0]=='alive!': end=25.02
        if ch[-1][0]=='back.': end=22.60
        if not(s0<=t<end): continue
        ei=max(k for k in range(len(EDL)) if max(ch[0][1],0)>=ET[k]-.10); y=EDL[ei][6]; words=[w[0].upper().rstrip(',') for w in ch]; key=[w[0] in Lo.KEY for w in ch]; sz=136
        while True:
            f=skia.Font(TF,1); szs=[sz*(1.16 if k_ else .94) for k_ in key]; ws=[(f.setSize(q),f.measureText(w))[1] for q,w in zip(szs,words)]; sp=sz*.27; tot=sum(ws)+sp*(len(ws)-1)
            if tot<=960: break
            sz-=3
        x=540-tot/2
        for w,ww,q,k_,(rw,s,e_) in zip(words,ws,szs,key,ch):
            b=t-(s-.04) if (i or s>.15) else 1
            if b>=0:
                k=lerp(.35,1,bk(cl(b/.13),1.9 if k_ else 1.5)); c.save(); c.translate(x+ww/2,y+(1-cl(b/.10))*34); c.rotate((-7 if k_ else 0)*(1-cl(b/.16))); c.scale(k,k)
                text(c,w,0,q*.35,q,'#ffe14a' if k_ else '#ffffff','#050505',q*.25,sh=q*.08); c.restore()
            x+=ww+sp
        return
from kit import grade as GR
def frame(t):
    f=GR(post(t),t); lid=t>=ET[-2]
    if lid: return f
    rgba=np.dstack([f,np.full((H,W,1),255,np.uint8)]).copy(); s=skia.Surface(W,H); c=s.getCanvas(); c.drawImage(skia.Image.fromarray(rgba,colorType=skia.kRGBA_8888_ColorType),0,0); cap2(c,t)
    return s.toarray(colorType=skia.kRGB_888x_ColorType)[:,:,:3].copy()
def run(a,b,out):
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','15','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',out],stdin=subprocess.PIPE)
    for f in range(a,b): p.stdin.write(np.ascontiguousarray(frame(f/FPS)).tobytes())
    p.stdin.close(); assert p.wait()==0
def sheet(ts,out,cols=8,w=300):
    ims=[cv2.resize(frame(t)[:,:,::-1],(w,w*16//9),interpolation=cv2.INTER_AREA) for t in ts]
    for im,t in zip(ims,ts): cv2.putText(im,f'{t:.2f}',(6,20),0,.55,(0,0,0),4); cv2.putText(im,f'{t:.2f}',(6,20),0,.55,(255,255,255),1)
    while len(ims)%cols: ims.append(np.zeros_like(ims[0]))
    cv2.imwrite(out,np.vstack([np.hstack(ims[i:i+cols]) for i in range(0,len(ims),cols)]))
if __name__=='__main__':
    if sys.argv[1]=='mid': sel=range(len(EDL)); lo,hi=int(sys.argv[2]),int(sys.argv[3]); sheet([ET[i]+.62*(ET[i+1]-ET[i]) for i in sel][lo:hi],sys.argv[4])
    else: sheet([float(x) for x in sys.argv[1].split(',')],sys.argv[2])
