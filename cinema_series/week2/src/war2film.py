"""Blanket War, second cut: a dressed room, two witnesses, a wedding, a closet, and the dog who won"""
import warfilm as WF, act as AC, partfilm as PF
from warfilm import *
from sets import surf
TL=json.load(open('/home/claude/toonml/war/tl.json')); D=TL['D']; NIGHT=dict(side=1,warm_='#cfe0ff',dark='#1a1440',a=.30)
# ------------------------------------------------ the room from above, dressed
PLK=('#2f7d92','#378b9f','#2a7286','#33859a')
def zigz(c,x0,x1,y,h,n,cc,w):
    z=skia.Path(); z.moveTo(x0,y); [z.lineTo(x0+(x1-x0)*q/n,y+(h if q%2 else 0)) for q in range(1,n+1)]; S(c,z,w,cc)
def bedw2(c,r):
    for q,x in enumerate(range(-960,2080,150)):
        c.drawRect(skia.Rect.MakeXYWH(x,-420,150,3300),pt(PLK[(q*3)%4]))
        for k in range(7): x0=x+14+r.random()*122; y0=-400+r.random()*2900; l=r.uniform(160,520); S(c,quad((x0,y0),(x0+r.uniform(-9,9),y0+l/2),(x0+r.uniform(-4,4),y0+l)),4,col('#164a5a',.38))
        for y in range(-400+(q*37%5)*230,2800,1150): c.drawLine(x,y,x+150,y,pt('#0f3a48',1,StrokeWidth=7)); [c.drawCircle(x+xx,y+yy,5,pt('#0f3a48')) for xx in (24,126) for yy in (-20,20)]
        c.drawLine(x,-420,x,2880,pt('#0f3a48',1,StrokeWidth=7)); c.drawLine(x+6,-420,x+6,2880,pt('#7fc4d2',.5,StrokeWidth=4))
    # the big rug under the bed
    X0,Y0,X1,Y1=-640,640,1720,2080; c.drawRoundRect(skia.Rect.MakeLTRB(X0-6,Y0+16,X1+14,Y1+26),60,60,blur(pt('#05202a',.55),18))
    for x in range(X0+10,X1,34): S(c,quad((x,Y0),(x-4,Y0-16),(x+3,Y0-30)),9,'#ffe3b0'); S(c,quad((x,Y1),(x+4,Y1+16),(x-3,Y1+30)),9,'#ffe3b0')
    rr(c,X0,Y0,X1-X0,Y1-Y0,46,'#ffb24d',LN,14); rr(c,X0+34,Y0+34,X1-X0-68,Y1-Y0-68,34,'#ff7f6b',LN,8); rr(c,X0+92,Y0+92,X1-X0-184,Y1-Y0-184,26,'#ffd98a',LN,8); rr(c,X0+128,Y0+128,X1-X0-256,Y1-Y0-256,20,'#ffb24d')
    for y in (Y0+62,Y1-64): zigz(c,X0+60,X1-60,y-10,22,70,'#fff2d0',10)
    for x in (X0+62,X1-62):
        for y in range(Y0+110,Y1-90,56): c.drawCircle(x,y,12,pt('#fff2d0'))
    for q in range(9):
        for x in (X0+300,X1-300):
            y=Y0+240+q*130; c.save(); c.translate(x,y); c.rotate(45); rr(c,-38,-38,76,76,8,('#ff7f6b','#2f9e9a')[q%2],LN,8); rr(c,-17,-17,34,34,5,'#fff2d0'); c.restore()
    WF.stand_(c,-370,-1); WF.stand_(c,1140,1); c.drawCircle(1210,440,49,pt('#96623f'))
    # his side: pizza, a magazine, a controller, socks
    c.save(); c.translate(1370,860); c.rotate(14); c.drawRoundRect(skia.Rect.MakeXYWH(-176,-168,380,370),12,12,blur(pt('#05202a',.5),14)); rr(c,-180,-180,360,360,14,'#d9a56a',LN,14); rr(c,-150,-150,300,300,8,'#f3d3a2','#a8703f',6); c.drawCircle(0,0,134,pt(LN)); c.drawCircle(0,0,122,pt('#e0913a')); c.drawCircle(0,0,104,pt('#ffd45c'))
    [(c.drawCircle(66*math.cos(a),66*math.sin(a),21,pt(LN)),c.drawCircle(66*math.cos(a),66*math.sin(a),14,pt('#e3363a'))) for a in (.3,1.5,2.7,3.9,5.1)]
    z=skia.Path(); z.moveTo(0,0); z.lineTo(150*math.cos(-1.25),150*math.sin(-1.25)); z.lineTo(150*math.cos(-.45),150*math.sin(-.45)); z.close(); F(c,z,'#f3d3a2'); [S(c,quad((0,0),(70*math.cos(a),70*math.sin(a)),(138*math.cos(a),138*math.sin(a))),8,LN) for a in (-1.25,-.45,.35,1.15,1.95,2.75)]; c.restore()
    WF.slip_(c,1235,1230,14,'#4f8fe0','#a9d2f5')
    for x,y,ro,cc in ((1500,1190,30,'#ffffff'),(1590,1290,-40,'#ffffff')): c.save(); c.translate(x,y); c.rotate(ro); z=cub([(-24,-92),(24,-92),(26,-10),(34,22),(84,40),(84,84),(20,88),(-26,60),(-26,0),(-24,-92)],True); c.drawPath(z,blur(pt('#05202a',.5),8)); F(c,z,cc); S(c,z,11); S(c,quad((-24,-66),(0,-62),(24,-66)),8,'#e3363a'); S(c,quad((-24,-46),(0,-42),(24,-46)),8,'#4f8fe0'); c.restore()
    c.save(); c.translate(1475,1560); c.rotate(-18); z=cub([(-130,-40),(-120,-86),(-60,-80),(0,-72),(60,-80),(120,-86),(130,-40),(150,40),(130,90),(96,84),(60,30),(0,26),(-60,30),(-96,84),(-130,90),(-150,40),(-130,-40)],True); c.drawPath(z,blur(pt('#05202a',.5),12)); F(c,z,'#4a3f86'); S(c,z,13); [L(c,*q,14,'#cfc6ff') for q in ((-100,-30,-50,-30),(-75,-55,-75,-5))]; [c.drawCircle(x,y,11,pt(cc)) for x,y,cc in ((66,-46,'#ffd23f'),(90,-24,'#ff5d73'),(44,-24,'#5fd38a'),(66,-2,'#6fc7ff'))]; c.restore()
    # her side: slippers, a magazine, his forgotten bone
    WF.slip_(c,-215,770,-18,'#ff6fa5','#ffd3e2')
    c.save(); c.translate(-500,860); c.rotate(-16); c.drawRoundRect(skia.Rect.MakeXYWH(-104,-138,230,300),8,8,blur(pt('#05202a',.5),12)); rr(c,-110,-150,220,300,8,'#ff5d8f',LN,12); rr(c,-92,-132,184,60,6,'#fff2d0'); c.drawCircle(0,30,64,pt('#ffd3b8')); c.drawCircle(0,30,64,pt(LN,1,Style=skia.Paint.kStroke_Style,StrokeWidth=8)); [c.drawCircle(x,22,9,pt(LN)) for x in (-22,22)]; S(c,quad((-24,54),(0,74),(24,54)),8); c.restore()
    c.save(); c.translate(-560,1330); c.rotate(28); [(c.drawCircle(x,y,30,pt(LN))) for x in (-62,62) for y in (-17,17)]; rr(c,-62,-17,124,34,6,'#fff6e2',LN,11); [(c.drawCircle(x,y,21,pt('#fff6e2'))) for x in (-62,62) for y in (-17,17)]; c.restore()
    c.save(); c.translate(-540,1560); c.drawCircle(4,10,54,blur(pt('#05202a',.5),10)); c.drawCircle(0,0,54,pt(LN)); c.drawCircle(0,0,43,pt('#ff5d73')); S(c,quad((-40,-12),(0,10),(40,-12)),9,'#ffffff'); c.restore()
    WF.bedbody(c,r); glow(c,1338,336,720,'#ffc46a',.60); glow(c,-258,336,620,'#ffc46a',.46)
    # moonlight through four panes
    c.save(); c.translate(1120,1010); c.skew(-.35,0)
    for i in (0,1):
        for j in (0,1): c.drawRect(skia.Rect.MakeXYWH(i*250,j*330,222,300),skia.Paint(Color=col('#dff2ff',.30),AntiAlias=True,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,7)))
    c.restore(); c.drawPaint(skia.Paint(Shader=rad((540,1000),2000,[('#062430',0),('#062430',0),('#062430',.42)],[0,.55,1])))
Lo.SETS['bednw']=surf(bedw2,3000,3250,1.30,960,400)
def room_(c,t):
    im,b,r=Lo.st('bednw'); c.drawImageRect(im,r,LQ)
    fishy(c,t)
WF.room_=room_
def fishy(c,t):
    """the other witness"""
    x,y=1210,440; c.drawCircle(x+5,y+9,62,blur(pt('#05031a',.55),8)); c.drawCircle(x,y,62,pt(LN)); c.drawCircle(x,y,53,pt('#5fc6ee')); c.drawCircle(x,y,53,skia.Paint(Shader=rad((x-14,y-18),60,['#c9f3ff','#5fc6ee']),AntiAlias=True)); S(c,quad((x-30,y+34),(x-10,y+22),(x+6,y+38)),7,'#3f9e63')
    scared=36<t<44 or 14.4<t<16.6 or 18.6<t<20; w=9 if scared else 1.6; an=t*w if not scared else 2.6+.3*math.sin(t*30); fx_,fy=x+27*math.cos(an),y+27*math.sin(an); c.save(); c.translate(fx_,fy); c.rotate(math.degrees(an)+90 if not scared else 200); wg=6*math.sin(t*16)
    z=cub([(24,0),(16,-15),(-8,-14),(-18,0),(-8,14),(16,15),(24,0)],True); tl_=cub([(-14,0),(-26,-12),(-36,-16+wg),(-32,wg),(-36,16+wg),(-26,12),(-14,0)],True); F(c,tl_,'#ff9a3a'); S(c,tl_,5); F(c,z,'#ff7a2e'); S(c,z,5); [ (c.drawCircle(12,s_*8,5.5,pt('#ffffff')),c.drawCircle(13,s_*8,2.6,pt(LN))) for s_ in (-1,1)]; c.restore(); S(c,quad((x-38,y-24),(x-26,y-40),(x-6,y-46)),6,col('#ffffff',.85))
# the dog keeps a safer distance every round
def bpos(t): return (-292,1262) if t<29.1 else (-330,1690)
_bk=WF.basket
def basket(c,t):
    WF.BX,WF.BY=bpos(t); BX_,BY_=WF.BX,WF.BY
    c.drawOval(skia.Rect.MakeXYWH(BX_-235,BY_-60,480,210),blur(pt('#05031a',.7),20)); [c.drawOval(skia.Rect.MakeXYWH(BX_-a_,BY_-b_,2*a_,2*b_),pt(cc)) for a_,b_,cc in ((225,104,LN),(210,90,'#8a5a34'),(176,64,'#e3263e'),(160,52,'#ff6f7d'))]
    if t<48.9:
        e=st(t,[(0,0),(.55,.5),(2.4,.0),(3.75,.6),(6.4,.9),(8,.55),(10.1,0),(14.60,1),(17,.6),(18.7,1),(21,.3),(23.3,.9),(24.5,1),(26.2,.5),(27.0,1),(28.6,.35),(29.1,.8),(33,1),(36.02,1),(38.0,.6),(40,.7),(44.6,.3),(46.5,0)]); up=9*math.exp(-6*max(0,t-14.6))*(t>14.6)+14*math.exp(-6*max(0,t-36.02))*(t>36.02)+9*math.exp(-6*max(0,t-18.65))*(t>18.65)
        if 37.55<t<37.75: e=.03
        px=st(t,[(0,.6),(3.7,.9),(6.4,.5),(7.6,.95),(14.6,1.0),(24.4,.6),(25.3,.0),(26.9,.9),(36.02,.2),(37.25,-.75),(37.9,.95),(38.4,.7)],.10); py=st(t,[(0,-.4),(24.4,-.1),(37.2,-.2)])
        lit(c,dog,DG(eye=e,px=px,py=py,hr=4*math.sin(t*1.3)+(-7 if 24.4<t<28 else 0)+st(t,[(0,0),(37.25,-7),(37.9,7),(38.4,0)],.12),brow=16 if e>.7 else 0,tail=0,mouth='yuck' if 24.55<t<28.5 else 'flat'),t,BX_-15,BY_+118-up*3,.46,False,side=1,a=.3,feet=False)
    z=cub([(BX_-222,BY_+6),(BX_-214,BY_+128),(BX_-90,BY_+150),(BX_,BY_+150),(BX_+90,BY_+150),(BX_+214,BY_+128),(BX_+222,BY_+6),(BX_+150,BY_+74),(BX_-150,BY_+74),(BX_-222,BY_+6)],True); F(c,z,'#a8703f'); S(c,z,15); [S(c,quad((BX_-170+q*56,BY_+62),(BX_-150+q*56,BY_+92),(BX_-172+q*56,BY_+122)),8,'#6d4224') for q in range(7)]
NOWT=[0]
def zz(c,t,x,y,s,t0,dir_=1):
    """sleep: a bubble at the nose instead of letters"""
    her=x<400; tt=NOWT[0]; X_,Y_=(lx(tt)+118,1530-.86*(1365-640)) if her else (mx(tt)-112,1500-.86*(1365-640)); u=.5+.5*math.sin((t-t0)*2.6-1.3+(1.1 if her else 0)); r=(12+44*u)*s
    c.save(); c.translate(X_,Y_); sg=1 if her else -1; c.drawCircle(sg*r*.55,r*.95,r,pt('#d8f3ff',.50)); c.drawCircle(sg*r*.55,r*.95,r,pt('#ffffff',.95,Style=skia.Paint.kStroke_Style,StrokeWidth=5)); c.drawCircle(sg*r*.55,r*.95,r+4,pt(LN,.85,Style=skia.Paint.kStroke_Style,StrokeWidth=4)); c.drawCircle(sg*r*.55-r*.35,r*.6,r*.20,pt('#ffffff',.95)); c.restore()
# ------------------------------------------------ the bed scene without letters
def bedf(c,t,a,d):
    NOWT[0]=t
    cx,cy,z,rot=KT.OV[0] or (540,960,1,0); OVC[:]=[cx,cy]; c.save(); cam(c,cx,cy,z,rot); room_(c,t); X,Y=mx(t),lx(t); mr,lr=mrot(t),lrot(t); mp,lp=MP(t),LPR(t); yM=YM; kw=dict(side=1,warm_='#e6ecff',dark=SL,feet=False)
    basket(c,t)
    c.drawOval(skia.Rect.MakeXYWH(X-190,yM-820,390,360),blur(pt('#3a3580',.45),24)); c.save(); turn_(c,X,yM,mr); lit(c,mikeN,mp,t,X,yM,SC_,True,a=.28,**kw); c.restore()
    c.drawOval(skia.Rect.MakeXYWH(Y-190,YL-830,390,360),blur(pt('#3a3580',.45),24)); c.save(); turn_(c,Y,YL,lr); lit(c,lindaN,lp,t,Y,YL,SC_,False,a=.26,**kw); c.restore()
    pos=cloth(c,t)
    if 23.9<t<27.2: gas(c,t)
    f=WS.foot(t)
    if f:
        k=ez(seg(t,16.95,17.2))*(1-ez(seg(t,18.9,19.0))); c.drawCircle(f,1460,250,skia.Paint(Shader=rad((f,1460),250,[('#8fe0ff',.95*k),('#4fb4ff',.5*k),('#4fb4ff',0)],[0,.45,1]),BlendMode=skia.BlendMode.kScreen)); [flake(c,f+150*math.cos(q*1.3+t*2)*(.5+.5*math.sin(q*2+t)),1460+130*math.sin(q*1.9+t*1.7),20+q%3*8,k) for q in range(7)]
        S(c,quad((f-46,1500),(f-60,1430),(f-20,1404)),12,col(LN,.8*k)); [c.drawCircle(f-34+q*22,1400-8*math.sin(q*.9),12-q,pt(LN,.8*k)) for q in range(4)]
    arms(c,t,'L',pos,Y,YL,False,lr); arms(c,t,'M',pos,X,yM,True,mr)
    if 18.60<t<20.2:
        k=1-seg(t,19.7,20.2); [ (lambda r1,r2,an:S(c,skia.Path().moveTo(Y+r1*math.cos(an),760+r1*math.sin(an)).lineTo(Y+r2*math.cos(an),760+r2*math.sin(an)),14,col('#ffffff',k)))(330+14*math.sin(t*50+q),410+30*math.sin(t*37+q*2),q*.42) for q in range(15)]
    cd=cold(t); 1.6<t<9 and breath(c,t,X-60,YM-640,cd,-1); 16.7<t<18.6 and breath(c,t,X-60,YM-640,cd,-1); 38.4<t<45 and (breath(c,t,X-60,YM-640,cd,-1),breath(c,t+.5,Y+70,YL-640,cd,1)); t>53 and (breath(c,t,X-60,YM-640,cd,-1),breath(c,t+.5,Y+70,YL-640,cd,1))
    if t<.4: zz(c,t+3,930,560,1,0)
    if 1.3<t<5.2: zz(c,t,140,560,.9,1.3)
    if 11.5<t<14.4: zz(c,t,140,560,.9,11.5); zz(c,t+.6,930,560,.9,11.9)
    if 14.9<t<16.6: zz(c,t,140,560,.9,14.9)
    if 21.6<t<23: zz(c,t,930,560,.9,21.6)
    if 46.4<t<52.0:
        zz(c,t,120,590,.8,46.4); zz(c,t+.5,960,590,.8,46.8); [heart(c,540+60*math.sin(q*2+t*2),470-190*((t*.45+q/3)%1),1.0+.5*(q%2),math.sin(math.pi*((t*.45+q/3)%1))) for q in range(3) if t-46.5>q*.6 and t<49.6]
    if 36.0<=t<38.24: after_rip(c,t); [feather(c,540+(300+90*q)*math.cos(q*2.1)*(1-math.exp(-4*(t-36))),1000+(180+40*q)*math.sin(q*2.1)*(1-math.exp(-4*(t-36)))+160*(t-36)**2*.4,q*50+120*(t-36),cl(2.2-(t-36)),1.3+.2*(q%3)) for q in range(10)]
    dogm(c,t); c.restore()
    k=.34 if t<29 or t>38.2 else .30; c.save(); c.scale(W/1080,H/1920); lamp3(c,t,k); c.restore()
    if 29.1<t<36.0: c.save(); c.scale(W/1080,H/1920); c.drawPaint(skia.Paint(Shader=rad((540,900),1200,[('#ff3a1e',0),('#ff3a1e',.08+.14*WS.strain(t)),('#7a0a12',.26+.18*WS.strain(t))],[0,.6,1]))); c.restore()
# ------------------------------------------------ 4 A.M.: the clock on her night table
def clk4(c,t,a,d):
    c.save(); k=H/1080 if W>H else W/1240; c.translate(W/2,H*(.50 if W>H else .46)); c.scale(k,k); z=lerp(1,1.09,ez(a/d)); c.scale(z,z); on=a>.42
    c.drawRect(skia.Rect.MakeLTRB(-1400,-1300,1400,1300),skia.Paint(Shader=lin((0,-700),(0,700),['#2b3f86','#4a4fa6','#7a5fb0']))); 
    rr(c,300,-560,470,560,16,'#e9e4ff',LN,16); c.save(); c.clipRect(skia.Rect.MakeXYWH(326,-534,418,508)); c.drawRect(skia.Rect.MakeXYWH(326,-534,418,508),skia.Paint(Shader=lin((0,-534),(0,-26),['#16255e','#3f5fae']))); c.drawCircle(640,-420,60,pt('#fff6d0')); glow(c,640,-420,190,'#fff6d0',.5)
    [c.drawCircle(326+(q*83)%418+12*math.sin(t*1.6+q),-534+((q*61+t*(120+q%4*30))%508),4+q%3*2,pt('#ffffff',.95)) for q in range(46)]; c.restore(); L(c,535,-540,535,-20,18,'#e9e4ff',8); L(c,320,-280,750,-280,18,'#e9e4ff',8)
    c.drawRect(skia.Rect.MakeLTRB(-1400,268,1400,1300),skia.Paint(Shader=lin((0,268),(0,700),['#a8663f','#7a4327']))); c.drawLine(-1400,268,1400,268,pt(LN,1,StrokeWidth=14)); [S(c,quad((-1300+q*420,330+q%3*46),(-1100+q*420,322+q%3*46),(-960+q*420,334+q%3*46)),6,'#5a2f1a') for q in range(7)]
    # the lamp, and a wedding photo
    glow(c,-640,-90,620,'#ffcf7a',.75); L(c,-640,30,-640,250,26,'#d9a650',12); rr(c,-730,236,180,34,14,'#d9a650',LN,12); zl=hexs_([(-730,30),(-550,30),(-590,-190),(-690,-190)]); F(c,zl,'#ffe08a'); S(c,zl,14)
    c.save(); c.translate(640,150); c.rotate(5); rr(c,-104,-130,208,250,12,'#ffd23f',LN,13); rr(c,-80,-106,160,202,6,'#bfe9ff'); c.drawCircle(-34,-14,38,pt(LN)); c.drawCircle(-34,-14,30,pt('#fbe3d6')); z=cub([(-72,-10),(-70,-60),(-34,-66),(4,-60),(2,-10),(-10,-34),(-34,-40),(-58,-34),(-72,-10)],True); F(c,z,'#8a2f3c'); S(c,z,7); c.drawCircle(38,-18,40,pt(LN)); c.drawCircle(38,-18,32,pt('#f7ede8')); [c.drawCircle(x,-16,5,pt(LN)) for x in (-44,-24,28,48)]; S(c,quad((-44,2),(-34,10),(-24,2)),5); S(c,quad((28,0),(38,8),(48,0)),5); c.restore()
    c.save(); c.rotate(-2+2.2*math.sin(a*60)*max(0,.5-abs(a-.5))); glow(c,0,60,700,'#ff3b4e',.40); c.drawOval(skia.Rect.MakeXYWH(-430,240,860,70),blur(pt('#2a0f0a',.8),16)); rr(c,-440,-190,880,440,70,'#3a3158',LN,20); rr(c,-380,-130,760,316,36,'#12060c',LN,14); s_='4:00' if on else '3:59'
    c.saveLayer(None,skia.Paint(ImageFilter=skia.ImageFilters.Blur(20,20),Alphaf=.9)); text(c,s_,-60,132,284,'#ff3b4e',tf=TF2); c.restore(); text(c,s_,-60,132,284,'#ff6a72',tf=TF2); text(c,'AM',290,132,88,'#ff6a72',tf=TF2); [rr(c,x-50,240,100,32,12,'#3a3158',LN,12) for x in (-280,280)]; rr(c,-120,-236,240,50,20,'#c9d3dd',LN,13); c.restore(); c.restore()
# ------------------------------------------------ blankets, folded
PAL=(('#e3263e','#ffd23f'),('#2f9e9a','#fff2d0'),('#ff7fae','#ffffff'),('#4f8fe0','#cfeaff'),('#ffb24d','#e3263e'),('#8f6fe0','#ffd98a'),('#5fbf6a','#fff2d0'),('#ff7f6b','#ffe3b0'))
def fold_(c,x,y,rot,w,h,i,sh=True):
    a_,b_=PAL[i%8]; c.save(); c.translate(x,y); c.rotate(rot); sh and c.drawRoundRect(skia.Rect.MakeXYWH(-w/2+4,-h/2+12,w,h),h*.36,h*.36,blur(pt('#120a2a',.45),9)); r_=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2,-h/2,w,h),h*.36,h*.36); c.drawRRect(r_,pt(a_)); c.save(); c.clipRRect(r_,skia.ClipOp.kIntersect,True); k=(i*5+i//8)%4
    if k==0: [c.drawRect(skia.Rect.MakeXYWH(-w/2+q*w/6,-h/2,w/16,h),pt(b_,.9)) for q in range(1,6)]; [c.drawRect(skia.Rect.MakeXYWH(-w/2,-h/2+q*h/3,w,h/14),pt(b_,.7)) for q in (1,2)]
    elif k==1: [c.drawCircle(-w/2+22+q*w/7,-h*.26+(q%2)*h*.30,h*.10,pt(b_)) for q in range(8)]; [c.drawCircle(-w/2+22+q*w/7+w/14,h*.30-(q%2)*h*.02,h*.10,pt(b_)) for q in range(8)]
    elif k==2: [c.drawRect(skia.Rect.MakeXYWH(-w/2,-h/2+q*h/4+h/12,w,h/9),pt(b_)) for q in range(4)]
    else: [heart(c,-w/2+34+q*w/4.4,(-1)**q*h*.12,h/150) for q in range(5)] if a_!='#e3263e' else [c.drawCircle(-w/2+30+q*w/5,(-1)**q*h*.15,h*.12,pt(b_)) for q in range(6)]
    c.drawRect(skia.Rect.MakeXYWH(-w/2,h*.18,w,h),pt('#1a0a3a',.16)); c.restore(); c.drawRRect(r_,pt(LN,1,Style=skia.Paint.kStroke_Style,StrokeWidth=12)); S(c,quad((-w/2+8,h*.06),(-w*.1,h*.14),(w*.36,h*.05)),8); S(c,quad((-w/2+6,-h*.18),(-w*.2,-h*.10),(w*.2,-h*.16)),7); c.restore()
def plaid_(c,pth,cc=('#d3293f','#f6d9ae','#4a1a42'),sp=46,w=12):
    F(c,pth,cc[0]); c.save(); c.clipPath(pth,skia.ClipOp.kIntersect,True); b=pth.getBounds()
    for q in range(int(b.width()/sp)+2): c.drawLine(b.left()+q*sp,b.top(),b.left()+q*sp,b.bottom(),pt(cc[1+q%2],.75,StrokeWidth=w if q%2 else w*.7))
    for q in range(int(b.height()/sp)+2): c.drawLine(b.left(),b.top()+q*sp,b.right(),b.top()+q*sp,pt(cc[1+q%2],.75,StrokeWidth=w if q%2 else w*.7))
    c.restore(); S(c,pth,13)
# ------------------------------------------------ the wedding
def wed(c,r):
    c.drawRect(skia.Rect.MakeLTRB(-900,-500,2000,1500),skia.Paint(Shader=lin((0,-300),(0,1450),['#5fc8f5','#a9e6ff','#fff0d0']))); glow(c,980,60,900,'#fff6c0',.8); c.drawCircle(980,60,110,pt('#fff6c0'))
    for x,y,s in ((-420,130,1.3),(150,-60,1.0),(1500,240,1.5)): [c.drawCircle(x+a*s,y+b*s,q*s,pt('#ffffff',.95)) for a,b,q in ((0,0,62),(70,14,50),(-70,16,48),(30,-34,46),(-34,-22,40))]
    for x,y,q,cc in ((-500,1500,620,'#8fdc8a'),(500,1620,760,'#7ed07c'),(1500,1540,680,'#97e08c')): c.drawCircle(x,y+160,q,pt(cc))
    c.drawRect(skia.Rect.MakeLTRB(-900,1380,2000,2500),skia.Paint(Shader=lin((0,1380),(0,2300),['#7fd672','#4fae58']))); z=hexs_([(330,1380),(750,1380),(1150,2500),(-70,2500)]); F(c,z,'#ffffff'); S(c,z,10); [c.drawOval(skia.Rect.MakeXYWH(200+r.random()*700,1450+r.random()*800,30,16),pt(('#ff9fc4','#ffc9dc')[q%2])) for q in range(40)]
    for x in list(range(-860,120,190))+list(range(960,1990,190)):       # chairs with bows
        for y,s in ((1520,1.0),): c.save(); c.translate(x,y); c.scale(s,s); rr(c,-60,-190,120,170,40,'#ffffff',LN,11); rr(c,-70,-30,140,40,10,'#ffffff',LN,11); L(c,-54,10,-54,130,12,'#ffffff',9); L(c,54,10,54,130,12,'#ffffff',9); [ (F(c,z_,'#ff8fb8'),S(c,z_,8)) for z_ in (cub([(0,-110),(-50,-150),(-56,-74),(0,-110)],True),cub([(0,-110),(50,-150),(56,-74),(0,-110)],True))]; c.restore()
    # the arch
    pth=skia.Path(); pth.moveTo(20,1470); pth.lineTo(20,520); pth.cubicTo(20,40,1060,40,1060,520); pth.lineTo(1060,1470); S(c,pth,74,LN); S(c,pth,52,'#ffffff'); m=skia.PathMeasure(pth,False); n=46
    for q in range(n*2):
        p_,_=m.getPosTan(m.getLength()*q/(n*2-1)); x,y=p_.x()+r.uniform(-34,34),p_.y()+r.uniform(-34,34); s=r.uniform(30,50); cc=('#ff7fae','#ffffff','#ffb24d','#ff5d73','#5fbf6a')[r.randrange(5)]; c.drawCircle(x,y,s+8,pt(LN)); c.drawCircle(x,y,s,pt(cc)); 
        if cc!='#5fbf6a': S(c,cub([(x-s*.5,y),(x-s*.3,y-s*.6),(x+s*.5,y-s*.5),(x+s*.4,y+s*.1),(x+s*.2,y+s*.5),(x-s*.3,y+s*.3),(x,y)]),6,col(LN,.55))
AC.TH['bride']=dict(RG.TH_L,dress='#ffffff',dressD='#c9d2f2',shoe='#ffffff')
def crown(c,t): [ (c.drawCircle(300+q*52,330-34*math.sin(math.pi*q/8),32,pt(LN)),c.drawCircle(300+q*52,330-34*math.sin(math.pi*q/8),24,pt(('#ffffff','#ff9fc4')[q%2])),c.drawCircle(300+q*52,330-34*math.sin(math.pi*q/8),8,pt('#ffd23f'))) for q in range(9)]
def wedf(c,t,a,d):
    T=t; c.save(); cam(c,*KT.OV[0]); im,b,r=Lo.st('wed_'); c.drawImageRect(b if T>=WC else im,r,LQ); lt=dict(side=1,warm_='#fff6d0',dark='#5a4a8a',a=.18); up=bk(seg(T,WC+.10,WC+.32),1.5)
    bl=(lambda c:(c.rotate(0),fold_(c,-40,10,-8,300,150,8),fold_(c,-36,-108,-6,290,130,17)))
    p=AC.act(T,[(0,dict(eye=.62,mouth='smile',px=.6,brow=14,hr=4)),(WB-.02,dict(hr=8,eye=.5)),(WC,dict(px=.1,eye=.55,mouth='smile',hr=0,brow=8)),(WC+.42,dict(eye=.42,mouth='grin',brow=2,brow_a=20,hr=-6,px=0))],dict(AC.LB,x=235,y=1700,sc=.98,th='bride',armL=(250,960-90*up),handL='fist',bendL=-1,armR=(760,960),handR='open',over_=crown,blush=1))
    # the veil behind her
    hx,hy=235,1700-.98*(1365-420); w3=16*math.sin(T*3); z=cub([(hx-10,hy-190),(hx-250,hy-140),(hx-318,hy+120),(hx-300+w3,hy+420),(hx-330+w3,hy+600),(hx-250+w3,hy+720),(hx-170+w3,hy+660),(hx-60,hy+700),(hx+120,hy+640),(hx+240,hy+560),(hx+270,hy+200),(hx+215,hy-130),(hx-10,hy-190)],True); F(c,z,col('#ffffff',.80)); S(c,z,10,col(LN,.9))
    c.save(); c.translate(235-310,1700-.98*(1365-960+90*up)); bl(c); c.restore(); AC.chr_(c,'linda',T,p,spk='none',lt=lt)
    m=AC.act(T,[(0,dict(eye=.9,px=.55,mouth='grin' if False else 'smirk',brow=26,hr=3)),(WB+.35,dict(hr=-4,brow=34))],dict(AC.MB,x=905,y=1720,sc=.98,flip=True,armR=(760,960),handR='open',armL=(420,1010),who=dict(suit='#2f4a9e',suitD='#1f3373',shirt='#ffffff',tie='#ff7fae'),blush=1)); m['smirk']=1; m['sad']=0; AC.chr_(c,'mike',T,m,spk='none',lt=lt)
    for q in range(4): u=((T-WB)*.9+q*.25)%1; heart(c,572+26*math.sin(q*2.1+T*2),800-330*u,1.1+.4*(q%2),math.sin(math.pi*u))
    for q in range(34): u=((T*.33)+q*.0713)%1; c.save(); c.translate(-700+(q*173)%2500+60*math.sin(T*2+q),-100+1900*u); c.rotate(q*40+T*130); c.drawOval(skia.Rect.MakeXYWH(-17,-9,34,18),pt(('#ff9fc4','#ffffff','#ffc9dc')[q%3])); c.restore()
    c.restore()
    c.drawPaint(skia.Paint(Shader=rad((W/2,H/2),max(W,H)*.62,[('#fff6e0',0),('#fff6e0',0),('#fff6e0',.75)],[0,.70,1])))      # memory haze
# ------------------------------------------------ the closet
def clos(c,r):
    c.drawRect(skia.Rect.MakeLTRB(-1100,-500,2300,1560),skia.Paint(Shader=lin((0,-300),(0,1560),['#3a5fb8','#5b7fd6','#8fa6ea'])))
    for x in range(-1100,2300,150):
        for y in range(-460,1480,170): c.save(); c.translate(x+(y//170%2)*75,y); z=skia.Path(); [(z.moveTo if q==0 else z.lineTo)((20 if q%2==0 else 8)*math.cos(q*math.pi/4+.4),(20 if q%2==0 else 8)*math.sin(q*math.pi/4+.4)) for q in range(8)]; z.close(); c.drawPath(z,pt('#ffffff',.20)); c.restore()
    c.drawRect(skia.Rect.MakeLTRB(-1100,1480,2300,1560),pt('#fff2d8')); c.drawLine(-1100,1480,2300,1480,pt(LN,1,StrokeWidth=9)); c.drawRect(skia.Rect.MakeLTRB(-1100,1560,2300,2600),skia.Paint(Shader=lin((0,1560),(0,2300),['#3f98ad','#256b80']))); c.drawLine(-1100,1560,2300,1560,pt(LN,1,StrokeWidth=12)); [c.drawLine(-1100,y,2300,y,pt('#174d5e',.8,StrokeWidth=7)) for y in (1630,1716,1824,1960,2130,2340)]
    c.drawOval(skia.Rect.MakeXYWH(340,1640,1500,360),pt(LN)); c.drawOval(skia.Rect.MakeXYWH(354,1652,1472,336),pt('#ffb24d')); c.drawOval(skia.Rect.MakeXYWH(420,1680,1340,280),pt('#ff7f6b')); c.drawOval(skia.Rect.MakeXYWH(500,1710,1180,220),pt('#ffd98a'))
    rr(c,1500,470,430,620,16,'#fff2d8',LN,16); c.save(); c.clipRect(skia.Rect.MakeXYWH(1528,498,374,564)); c.drawRect(skia.Rect.MakeXYWH(1528,498,374,564),skia.Paint(Shader=lin((0,498),(0,1062),['#16255e','#3f5fae']))); c.drawCircle(1800,620,62,pt('#fff6d0')); glow(c,1800,620,240,'#fff6d0',.6); c.restore(); L(c,1715,490,1715,1070,18,'#fff2d8',9); L(c,1520,780,1910,780,18,'#fff2d8',9)
    for x,s_ in ((1480,-1),(1950,1)): z=cub([(x-50*s_,430),(x+60*s_,440),(x+80*s_,800),(x+110*s_,1290),(x+20*s_,1300),(x-40*s_,1290),(x-10*s_,900),(x-50*s_,430)],True); F(c,z,'#ff7fae'); S(c,z,13); S(c,quad((x+20*s_,480),(x+40*s_,850),(x+50*s_,1270)),7,'#c9527f')
    L(c,1400,430,2030,430,20,'#ffd23f',10)
    # the wedding portrait, and a lamp
    rr(c,-560,560,420,500,14,'#ffd23f',LN,16); rr(c,-524,596,348,428,6,'#bfe9ff',LN,8); c.save(); c.clipRect(skia.Rect.MakeXYWH(-520,600,340,420)); c.drawCircle(-420,800,78,pt(LN)); c.drawCircle(-420,800,66,pt('#fbe3d6')); z=cub([(-500,820),(-510,700),(-420,676),(-330,700),(-340,820),(-356,770),(-420,740),(-484,770),(-500,820)],True); F(c,z,'#8a2f3c'); S(c,z,10); z=cub([(-490,1030),(-480,900),(-420,880),(-360,900),(-350,1030)],False); F(c,z,'#ffffff'); S(c,z,10); c.drawCircle(-272,790,84,pt(LN)); c.drawCircle(-272,790,72,pt('#f7ede8')); z=cub([(-350,1030),(-340,900),(-272,880),(-204,900),(-196,1030)],False); F(c,z,'#2f4a9e'); S(c,z,10); [c.drawCircle(x,798,9,pt(LN)) for x in (-442,-400,-296,-250)]; S(c,quad((-444,830),(-420,848),(-398,830)),8); S(c,quad((-296,828),(-272,846),(-248,828)),8); c.restore()
    glow(c,-360,420,900,'#ffd48a',.50); glow(c,620,900,1200,'#ffe6b0',.30)
CT=dict(open=60.62,fall=60.74)
r0_=random.Random(12); MX0,MY0=1190,1800                       # where he stands, and the pile
INSIDE=[(200+q%3*340,560+q//3*112) for q in range(24)]
PILE=[]
for j,(n,y) in enumerate(((7,1835),(6,1745),(6,1655),(5,1565),(4,1480),(3,1400),(2,1330))):
    for q in range(n): PILE.append((MX0+(q-(n-1)/2)*205+r0_.uniform(-22,22)+(0 if j%2 else 14),y+r0_.uniform(-12,12),r0_.uniform(-13,13),j))
NB=len(PILE); ORD=sorted(range(NB),key=lambda i:PILE[i][3]); 
def bpile(t,i):
    x1,y1,ro,j=PILE[i]; x0,y0=INSIDE[(i*7)%24]; tr=CT['fall']+.055*j+.02*(i%5); u=cl((t-tr)/.42); e=u; x=lerp(x0,x1,ez(u)*.6+u*.4); y=lerp(y0,y1,u*u)-240*math.sin(math.pi*u)*(.6+.1*(i%4)); a_=t-tr-.42
    if a_>0: y-=26*math.exp(-9*a_)*abs(math.sin(a_*17))
    return x,y,ro*u+(1-u)*0+math.sin(math.pi*u)*(40 if i%2 else -40),u
YK=[65.78]
def pilef(c,t,front):
    yk=YK[0]; k=cl((t-yk)/.34); dx=-3000*k**1.7
    for i in ORD:
        x1,y1,ro,j=PILE[i]; fr=(i*5)%7!=0 or j<3
        if fr!=front: continue
        x,y,r_,u=bpile(t,i)
        if t<CT['fall']+.055*j+.02*(i%5): continue
        wob=5*math.sin(t*2+i)*(t>62.7 and t<yk); fold_(c,x+dx*(1+.12*(i%4)),y+wob-160*math.sin(math.pi*k)*(i%3)*.5,r_+(-30*k*(1+i%3)),286,122,i)
def inside_(c,t):
    for i,(x,y) in enumerate(INSIDE):
        if t<CT['fall']+.05*(i//3)+.02*(i%3): fold_(c,x+4*math.sin(t*50+i)*(t>CT['open']-.5 and t<CT['fall']),y+30,0,320,104,i+3,False)
def dogcape(c,t,x,y,s):
    c.save(); c.translate(x,y); c.scale(s,s); c.translate(-500,-1365); st_=t*17
    dog(c,DG(eye=.32,px=.5,py=0,brow=4,brow_a=0,step=st_,tail=20*math.sin(t*15),hr=4*math.sin(st_),mouth='flat',sq=1+.02*math.sin(st_*2)),t)
    fl=16*math.sin(t*13); z=cub([(452,1050),(400,1006),(330,1030),(250,1060),(120,1100+fl),(-40,1130+fl),(-170,1180-fl),(-150,1260-fl),(20,1270+fl),(180,1262),(300,1300),(420,1290),(520,1300),(610,1240),(600,1120),(560,1090),(452,1050)],True); plaid_(c,z,sp=52,w=14); S(c,quad((470,1090),(540,1124),(620,1080)),34,LN); S(c,quad((470,1090),(540,1124),(620,1080)),20,'#d3293f'); c.restore()
SOAK_=[None]
HO=.75
def closf(c,t,a,d):
    KT.TAU[0]=t
    try: closf_(c,t,a,d)
    finally: KT.TAU[0]=None
def closf_(c,t,a,d):
    T=t-HO*cl((t-64.1)/HO); rt=t; t=T; yk=YK[0]; c.save(); cam(c,*KT.OV[0]); im,b,r=Lo.st('clos_'); c.drawImageRect(b if T>=62.6 and T<yk-.1 else im,r,LQ); c.save(); c.clipRect(skia.Rect.MakeXYWH(1528,498,374,564)); [c.drawCircle(1528+(q*83)%374+12*math.sin(t*1.6+q),498+((q*61+t*(120+q%4*30))%564),5+q%3*2,pt('#ffffff',.95)) for q in range(36)]; c.restore()
    o=bk(seg(T,CT['open'],CT['open']+.13),1.5); bul=8*math.sin(T*70)*(CT['open']-.5<T<CT['open']); PF.wardrobe(c,T,o,o,lambda c:inside_(c,T),bul)
    if T<yk+.5: glow(c,540,1000,700,'#ffe6b0',.18*o)
    # she watches
    if T<62.6: p=AC.act(T,[(0,dict(eye=.5,px=.8,mouth='lips',brow=4,hr=0)),(60.35,dict(brow=18,eye=.62)),(61.2,dict(mouth='smile',hr=6,eye=.42))],dict(AC.LB,x=-80,y=1840,sc=.86,th='blue',armL=(300,1010),handL='fist',bendL=-1,armR=(700,1010),handR='fist',bendR=1)); AC.chr_(c,'linda',T,p,lt=NIGHT)
    pilef(c,T,False)
    # him
    blue=st(T,[(0,.85),(61.7,.7),(62.9,.0),(yk+.25,.0),(yk+.7,.55),(yk+1.1,.95)],.3); sh=1 if T<60.9 or T>yk+.45 else 0; hit=T-(CT['fall']+.20)
    K=[(0,dict(eye=.75,px=.6,mouth='worry',brow=20,brow_a=-12,armR=(820,720),handR='open',armL=(420,960))),(60.45,dict(armR=(840,700),handR='fist',eye=.85,brow=26)),(CT['open'],dict(armR=(700,800),eye=1,brow=54,mouth='open',brow_a=0)),(CT['fall']+.16,dict(armR=(790,600),armL=(300,640),handL='open',handR='open',over=1,brow=60,py=-.5)),(61.6,dict(eye=.05,mouth='flat',brow=10,armR=(620,1000),armL=(420,1000),py=0,hr=8)),(62.9,dict(eye=.02,mouth='smirk',brow=24,brow_a=-10,hr=-7)),(64.35,dict(eye=.45,px=.55,mouth='smirk',hr=-2,brow=16)),(64.72,dict(eye=1,px=.75,mouth='flat',brow=48,brow_a=0,hr=3)),(65.45,dict(mouth='worry',brow=52,brow_a=-14)),(yk,dict(eye=1,mouth='open',brow=60,armL=(300,900),armR=(700,900),handL='open',handR='open')),(yk+.62,dict(eye=.95,px=.1,mouth='worry',brow=34,brow_a=-14,armL=(596,905),armR=(420,890),over=1,bendL=1,hr=0)),(66.75,dict(px=.9,py=.55,brow=20)),(67.25,dict(px=-.2,py=.45)),(67.55,dict(px=0,py=0,eye=.6,mouth='flat',brow=2,brow_a=0))]
    sp_=seg(T,yk,yk+.55); fl=math.cos(sp_*math.pi*5)<0; q_=max(.16,abs(math.cos(sp_*math.pi*5))) if 0<sp_<1 else 1; m=AC.act(T,K,dict(AC.MB,x=MX0,y=MY0,sc=.88,flip=True,tintc='#a9ccf5')); m['tint']=blue; m['smirk']=1 if m['mouth']=='smirk' else 0; m['hx']=m['hx']+5*sh*math.sin(T*73); m['x']=MX0; m['blush']=1 if 62.9<T<64.7 else 0; m['sweat']=0
    if hit>0 and T<62: m['hy']=m['hy']+46*math.exp(-5*hit)*math.sin(hit*20)
    c.save(); 
    if q_<1: c.translate(MX0,0); c.scale(q_ if not fl else -q_,1); c.translate(-MX0,0)
    AC.chr_(c,'mike',T,m,lt=NIGHT); c.restore()
    if T>yk+.6 or T<60.7:
        breath(c,T,MX0-150,MY0-560,.8,-1)
    pilef(c,T,True)
    if 63.0<T<64.7: [glow(c,MX0-40,1080,520,'#ffd08a',.30)]; [heart(c,MX0-190+130*q+22*math.sin(T*3+q),900-190*((T*.7+q/4)%1),.8+.3*(q%2),math.sin(math.pi*((T*.7+q/4)%1))) for q in range(4)]
    # she leans in, takes everything
    if T>64.05:
        lx_=AC.key(T,[(64.05,-300),(64.45,640,eo),(yk-.10,640),(yk+.02,690,ez),(yk+.36,-1900,lambda x:x*x)]); p=AC.act(T,[(0,dict(eye=.5,px=.8,mouth='lips',brow=2,brow_a=16,hr=5,armR=(720,860),handR='open')),(64.7,dict(eye=.62,brow=-4,brow_a=24)),(yk-.16,dict(armR=(830,900),handR='fist',lean=6,eye=.8)),(yk,dict(lean=-14,mouth='grin',armR=(860,860)))],dict(AC.LB,x=lx_,y=1870,sc=.96,th='blue',armL=(330,960),handL='fist')); p['walk']=0; AC.chr_(c,'linda',T,p,lt=NIGHT)
    if T>66.55: dogcape(c,T,AC.key(T,[(66.55,-60,AC.lin_),(68.3,1950,AC.lin_)]),1868,.72)
    if T>yk: [feather(c,MX0-500+110*q+60*math.sin(T*2+q),1000+150*math.sin(q*2)+260*(T-yk),q*40+90*T,cl(1.8-(T-yk)),.8) for q in range(9)]
    c.restore(); c.save(); c.scale(W/1080,H/1920); lamp3(c,T,.16); c.restore()
Lo.SETS['wed_']=surf(wed,2900,2900,1.15,900,500); Lo.SETS['clos_']=surf(clos,3400,2900,1.15,1100,500)
# ------------------------------------------------ the cut
WA,WB,WC,WE=57.98,58.0,58.92,60.02
q4=lambda x,y,z,r=0:(x,y,z,r)
if WIDE:
    m_=lambda z,r=0,x=742: (x,752+70/z,z,r); l_=lambda z,r=0,x=330: (x,752+70/z,z,r)
    CUT=[(0,'bed',q4(480,908,1.0),q4(490,900,1.05),'s',''),(2.72,'bed',m_(1.40,-2),m_(1.58,-1),'s','cut'),(5.02,'bed',q4(500,862,1.10),q4(500,855,1.17,-1),'s','whipl'),(6.38,'bed',l_(1.42,2),l_(1.54,1),'s','cut'),(7.42,'bed',m_(1.52),m_(1.64),'s','cut'),(8.02,'bed',q4(440,935,.95),q4(470,920,1.0),'s','whipr'),(10.48,'bed',q4(380,905,1.24,2),q4(380,905,1.34),'s','cut'),(11.28,'bed',q4(430,965,.90),q4(500,915,1.02),'s','cut'),(14.40,'bed',q4(660,1030,.82),q4(700,1020,.86),'s',''),(16.86,'bed',m_(1.35,3),m_(1.52),'s','cut'),(17.66,'bed',q4(600,1420,1.15),q4(430,1420,1.32),'s','cut'),(18.56,'bed',l_(1.24,-3),l_(1.56,2),'e','cut'),(19.92,'bed',q4(500,870,1.06),q4(500,865,1.14),'s','cut'),(22.42,'bed',l_(1.50,-2),l_(1.64,0),'s','cut'),(23.14,'bed',q4(420,985,.90),q4(420,960,.96),'s','cut'),(24.46,'bed',q4(-250,1215,1.75),q4(-250,1205,1.98),'e','cut'),(25.10,'bed',m_(1.40,2),m_(1.60,-1),'s','cut'),(26.92,'bed',q4(500,965,.90),q4(490,950,.95),'s','cut'),(27.98,'bed',l_(1.42,2),l_(1.55),'s','whipl'),(29.02,'clk',None,None,'s','zoom'),(30.60,'bed',q4(500,862,1.02),q4(500,852,1.13),'s','zoom'),(32.30,'bed',q4(500,965,.92),q4(520,925,1.0),'s','cut'),(34.02,'bed',m_(1.40,4),m_(1.56,1),'s','whipr'),(34.72,'bed',l_(1.40,-4),l_(1.56,-1),'s','whipl'),(35.36,'bed',q4(540,1130,1.4),q4(540,1150,2.0,3),'x','cut'),(36.0,'bed',q4(540,1110,.68),q4(540,1110,.71),'s','flash'),(37.12,'bed',q4(-320,1640,1.85),q4(-320,1632,2.0),'s','cut'),(38.40,'bed',q4(540,945,.92),q4(540,935,.95),'s','cut'),(39.22,'bed',l_(1.38,1),l_(1.54,-1),'s','cut'),(40.95,'bed',q4(545,865,1.05),q4(545,855,1.15),'s','cut'),(44.62,'bed',q4(540,940,.95),q4(540,910,1.02),'s','cut'),(47.10,'bed',q4(545,835,1.18,-1),q4(545,830,1.30,1),'s','cut'),(48.98,'bed',q4(480,1360,.67),q4(480,1350,.70),'s','whipr'),(50.02,'bed',q4(520,1850,1.35,2),q4(520,1900,1.48,-1),'e','cut'),(51.10,'bed',q4(500,1370,.68),q4(510,1300,.74),'s','cut'),(52.32,'bed',q4(545,850,1.20),q4(545,850,1.30),'e','cut'),(52.95,'bed',q4(520,905,1.0),q4(510,895,1.06),'s','cut'),(55.62,'bed',m_(1.40),m_(1.56),'s','cut'),(56.98,'bed',l_(1.40,1),l_(1.54,0),'s','cut'),(WB,'wed',q4(565,1075,.80),q4(565,1062,.86),'s','flash'),(WC,'wed',q4(120,1040,1.02,-2),q4(100,1040,1.22,0),'e','whipl'),(WE,'clo',q4(620,1190,.78),q4(660,1190,.82),'s','flash'),(CT['open']-.04,'clo',q4(760,1250,.80,-1),q4(800,1290,.84),'s','cut'),(62.62,'clo',q4(1130,1150,1.28),q4(1130,1140,1.42),'s','cut'),(64.22+HO,'clo',q4(930,1140,1.12),q4(930,1135,1.18),'s','cut'),(YK[0]-.06+HO,'clo',q4(900,1330,.80),q4(1060,1370,.84),'s','cut'),(67.18+HO,'clo',q4(1080,1330,.87),q4(1090,1315,.92),'s','cut')]
else:
    V_=V; CUT=[(e[0],e[1],e[2],e[3],e[4],e[5]) for e in WF.EDL_ if e[1]!='fin']
    CUT=[e for e in CUT if e[0] not in (25.18,30.42,38.24,48.98,52.92)]+[(24.46,'bed',q4(-250,1230,1.7),q4(-250,1225,1.9),'e','cut'),(25.10,'bed',mc(1.42,2),mc(1.66,-1),'s','cut'),(30.60,'bed',V(545,800,1.02,0,760),V(545,800,1.16,0,760),'s','zoom'),(37.12,'bed',q4(-320,1660,1.75),q4(-320,1655,1.9),'s','cut'),(38.40,'bed',(540,960,1.0,0),(540,960,1.04,0),'s','cut'),(48.98,'bed',(540,1135,1.0,0),(540,1120,1.03,0),'s','whipr'),(50.02,'bed',q4(500,1800,1.35,2),q4(500,1860,1.5,-1),'e','cut'),(51.10,'bed',(540,1135,1.0,0),(540,1060,1.06,0),'s','cut'),(52.32,'bed',V(545,800,1.25,0,760),V(545,800,1.38,0,760),'e','cut'),(52.95,'bed',V(545,850,1.10,0,760),V(530,850,1.20,0,760),'s','cut'),(WB,'wed',q4(560,1080,.80),q4(560,1070,.85),'s','flash'),(WC,'wed',q4(130,1060,1.0,-2),q4(110,1060,1.18,0),'e','whipl'),(WE,'clo',q4(810,1130,.80),q4(820,1130,.83),'s','flash'),(CT['open']-.04,'clo',q4(880,1180,.86,-1),q4(920,1200,.90),'s','cut'),(62.62,'clo',q4(1150,1130,1.10),q4(1150,1120,1.22),'s','cut'),(64.22+HO,'clo',q4(930,1130,.96),q4(930,1125,1.0),'s','cut'),(YK[0]-.06+HO,'clo',q4(1080,1240,.86),q4(1130,1270,.90),'s','cut'),(67.18+HO,'clo',q4(1130,1290,.90),q4(1130,1285,.95),'s','cut')]
    CUT.sort(key=lambda e:e[0]); CUT=[(e[0],e[1],(lambda q:q)(e[2]),e[3],e[4],('cut' if e[5]=='fade' else e[5])) for e in CUT]
EDL_=[(*e,1330) for e in CUT]
yk=YK[0]+HO
KT.setup(TL,EDL_,dict(bed=bedf,clk=clk4,wed=wedf,clo=closf),set(),
 shk=dict(bed=lambda t,a:imp(t,.48,12)+imp(t,14.52,14)+imp(t,15.02,34)+(imp(t,18.62,26,3) if t<19.92 else 0)+(3+2*math.sin(t*9) if 23.2<t<24.4 else 0)+imp(t,27.4,12)+(1+7*seg(t,33,36) if 32.6<t<36 else 0)+(imp(t,36.0,40,4)+imp(t,36.62,26) if t<37.1 else 0)+imp(t,50.35,10)+imp(t,51.15,12),clo=lambda t,a:(5*(CT['open']-.5<t<CT['open']))+imp(t,CT['fall']+.25,36,4)+imp(t,CT['fall']+.5,26,4)+imp(t,yk,22,5)),
 fast=[(.30,.80,3),(14.40,15.1,3),(19.5,20.0,3),(26.95,27.7,3),(36.0,36.55,3),(52.0,52.3,2),(60.6,61.4,2),(yk,yk+.55,4)])
from kit import run,main
if __name__=='__main__': main()
