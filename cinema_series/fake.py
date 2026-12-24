import json, loyal as Lo, diary as Di
from diary import *
from rig import BOSS,STEVE,PRIEST,DEAD,widow,mom,model
from loyal2 import drink
TL=json.load(open('/home/claude/toonml/fake/tl.json')); D=TL['D']; ENV=TL['env']; LS=TL['lines']; T0=[l['t0'] for l in LS]; T1=[l['t1'] for l in LS]
Lo.TL=TL; Lo.D=D; Lo.CH=Lo.chunks()
Lo.KEY={'faked','death','million','dollars.','still','hour.','one.','fly.','ten.','boss.','fifty','grand.','thirty.','friend','hand.','not','Burial?','cremation?','winked','Cremation.','alive!','hear','Nope.'}
def env_(t,who):
    for l in LS:
        if l['t0']<=t<=l['t1']+.05: return ENV[min(int(t*60),len(ENV)-1)] if (l['spk'] or '')==who else 0
    return 0
WT=lambda li,wi:LS[li]['words'][wi][1]
SHOT=[('hook',0),('plan',T0[1]-.08),('fly',T0[2]-.08),('boss',T0[3]-.08),('hands',T0[5]-.10),('still',T0[6]-.08),('priest',T0[7]-.10),('wink1',T0[9]-.08),('wink2',T0[10]-.08),('crem',T0[11]-.20),('alive',T0[12]-.10),('hear',T0[13]-.12),('nope',T0[14]-.14),('lid',T1[14]+.42)]
CUT=[s[1] for s in SHOT]+[D]; C=dict(SHOT); Lo.HOLD[:]=CUT
# ------------------------------------------------------------ church
def pane(c,path,cols,r,cell=54):
    c.save(); c.clipPath(path,skia.ClipOp.kIntersect,True); b=path.getBounds()
    y=b.top()
    while y<b.bottom():
        x=b.left()-r.random()*cell
        while x<b.right():
            w=r.uniform(.7,1.5)*cell; h=cell; z=skia.Path(); z.moveTo(x,y+r.uniform(-9,9)); z.lineTo(x+w,y+r.uniform(-9,9)); z.lineTo(x+w,y+h); z.lineTo(x,y+h); z.close(); F(c,z,r.choice(cols)); S(c,z,6,'#1a1230'); x+=w
        y+=cell
    c.drawRect(b,skia.Paint(Shader=skia.GradientShader.MakeRadial((b.centerX(),b.centerY()),max(b.width(),b.height())*.6,[col('#ffffff',.45),col('#ffffff',0)]))); c.restore(); S(c,path,34,'#1a1230'); S(c,path,18,'#a79bc4')
GL=('#ff5d73','#ffb52e','#ffe14a','#3cb5a0','#4f8fe0','#b05ce0','#ff8a4a')
def church(c,r):
    grad(c,-200,1300,['#2c2456','#4b3f82','#7a68b0'])
    for y in range(-180,1300,92):
        for x in range(-300+(66 if (y//92)%2 else 0),1400,132): c.drawRoundRect(skia.Rect.MakeXYWH(x+3,y+3,126,86),8,8,pt('#ffffff' if r.random()<.5 else '#140c30',r.uniform(.02,.07)))
    z=skia.Path(); z.addOval(skia.Rect.MakeXYWH(340,-40,400,400)); pane(c,z,GL,r,58)
    for k in range(8): a=k*math.pi/4; c.drawLine(540,160,540+190*math.cos(a),160+190*math.sin(a),pt('#1a1230',1,StrokeWidth=13))
    c.drawCircle(540,160,62,pt('#1a1230')); c.drawCircle(540,160,48,pt('#ffe9a0'))
    for x in (-150,60,820,1040):
        z=skia.Path(); z.moveTo(x,960); z.lineTo(x,430); z.quadTo(x+8,300,x+95,240); z.quadTo(x+182,300,x+190,430); z.lineTo(x+190,960); z.close(); pane(c,z,GL,r,56)
    for x in (-30,290,730,1050):
        c.drawRect(skia.Rect.MakeXYWH(x-34,-200,68,1500),skia.Paint(Shader=lin((x-34,0),(x+34,0),['#5a4c90','#b9add6','#5a4c90']))); [c.drawLine(q,-200,q,1300,pt('#1a1230',1,StrokeWidth=9)) for q in (x-34,x+34)]; rr(c,x-56,1180,112,130,8,'#8d7fbe',LN,10); rr(c,x-52,380,104,34,6,'#cfc4e6',LN,9)
    S(c,quad((-30,-40),(130,-200),(290,-40)),34,'#1a1230'); S(c,quad((-30,-40),(130,-200),(290,-40)),18,'#b9add6'); S(c,quad((730,-40),(890,-200),(1050,-40)),34,'#1a1230'); S(c,quad((730,-40),(890,-200),(1050,-40)),18,'#b9add6')
    tiles(c,1300,'#5b4c86','#7565a6'); z=skia.Path(); z.moveTo(330,1300); z.lineTo(750,1300); z.lineTo(1080,2120); z.lineTo(0,2120); z.close(); F(c,z,'#a81d3a'); S(c,z,11,LN); S(c,quad((362,1300),(210,1700),(70,2120)),12,'#ffc857'); S(c,quad((718,1300),(870,1700),(1010,2120)),12,'#ffc857')
    for x,cc in ((155,'#ff9d6a'),(915,'#8fb7ff')): z=skia.Path(); z.moveTo(x-90,300); z.lineTo(x+90,300); z.lineTo(x+(330 if x<500 else 60),1900); z.lineTo(x-(-20 if x<500 else 420),1900); z.close(); c.drawPath(z,skia.Paint(Shader=lin((0,300),(0,1900),[(cc,.30),(cc,0)]),BlendMode=skia.BlendMode.kScreen,AntiAlias=True))
    glow(c,540,160,760,'#ffd9f0',.55); vign(c,'#0c0620',.62)
def ceiling(c,r):
    c.drawRect(skia.Rect.MakeLTRB(-300,-200,1380,2120),skia.Paint(Shader=rad((540,820),1300,['#8d7cc4','#5a4a94','#241a4a'])))
    for k in range(12):
        a=k*math.pi/6; x,y=540+1700*math.cos(a),820+1700*math.sin(a); c.drawLine(540,820,x,y,pt('#1a1230',1,StrokeWidth=42)); c.drawLine(540,820,x,y,pt('#b9add6',1,StrokeWidth=24))
    for q in (330,640,980): c.drawCircle(540,820,q,pt('#1a1230',.8,Style=skia.Paint.kStroke_Style,StrokeWidth=20)); c.drawCircle(540,820,q,pt('#a79bc4',.9,Style=skia.Paint.kStroke_Style,StrokeWidth=9))
    c.drawCircle(540,820,150,pt('#1a1230')); c.drawCircle(540,820,132,pt('#ffc857'))
    for k in range(10): a=k*math.pi/5; x,y=540+215*math.cos(a),820+215*math.sin(a); c.drawLine(540,820,x,y,pt('#ffc857',1,StrokeWidth=16)); c.drawCircle(x,y,30,pt('#1a1230')); c.drawCircle(x,y,21,pt('#fff6c0')); glow(c,x,y,130,'#ffe2a0',.7)
    glow(c,540,820,900,'#ffe2a8',.4); vign(c,'#0c0620',.7)
for k,v in dict(church=church,ceiling=ceiling).items(): Lo.__dict__[k]=v
WOOD,WOOD2='#8a4526','#5e2b16'
def hexp(cx,y0,y1,wt,wm,wb,sh=.24): z=skia.Path(); ym=y0+(y1-y0)*sh; z.moveTo(cx-wt,y0); z.lineTo(cx+wt,y0); z.lineTo(cx+wm,ym); z.lineTo(cx+wb,y1); z.lineTo(cx-wb,y1); z.lineTo(cx-wm,ym); z.close(); return z
def flower(c,x,y,s,cc,t=0):
    c.save(); c.translate(x,y+2*math.sin(t*1.4+x)); c.scale(s,s)
    for k in range(6): a=k*math.pi/3; c.drawCircle(24*math.cos(a),24*math.sin(a),20,pt(LN)); 
    for k in range(6): a=k*math.pi/3; c.drawCircle(24*math.cos(a),24*math.sin(a),14.5,pt(cc))
    c.drawCircle(0,0,15,pt(LN)); c.drawCircle(0,0,10,pt('#ffe14a')); c.restore()
def coffin_back(c,cx=540,y0=500,y1=1650,lid=1):
    if lid:
        z=hexp(cx-318,y0+30,1180,120,176,150,.36); c.save(); c.translate(0,14); c.drawPath(z,blur(pt('#000000',.5),16)); c.restore(); F(c,z,WOOD); S(c,z,15); z=hexp(cx-318,y0+66,1146,92,140,118,.36); F(c,z,'#fff4ea'); S(c,z,9); [S(c,quad((cx-420+q*52,700),(cx-404+q*48,900),(cx-404+q*44,1130)),5,'#e6cfc4') for q in range(5)]
    c.save(); c.translate(26,24); c.drawPath(hexp(cx,y0,y1,220,318,205),blur(pt('#000000',.6),20)); c.restore()
    z=hexp(cx,y0,y1,220,318,205); F(c,z,WOOD); S(c,z,17); S(c,hexp(cx,y0+17,y1-17,208,302,194),6,'#c9743f'); z=hexp(cx,y0+44,y1-40,188,276,170); c.drawPath(z,skia.Paint(Shader=rad((cx,900),640,['#ffffff','#fbe6da','#d9b3a4']),AntiAlias=True)); c.save(); c.clipPath(z,skia.ClipOp.kIntersect,True)
    for q in range(-9,10): S(c,quad((cx+q*62-500,y0),(cx+q*62-200,y0+500),(cx+q*62+200,y0+1100)),5,'#e8cbbd'); S(c,quad((cx+q*62+500,y0),(cx+q*62+200,y0+500),(cx+q*62-200,y0+1100)),5,'#e8cbbd')
    c.restore(); S(c,z,11); rr(c,cx-190,610,380,300,70,'#ffffff','#d9b3a4',7)
def coffin_front(c,cx=540,t=0,y=1160,y1=1650,fl=True,pl=0):
    f=lambda yy:318+(205-318)*((yy-776)/(1650-776)); z=skia.Path(); z.moveTo(cx-f(y)-8,y); z.lineTo(cx+f(y)+8,y); z.lineTo(cx+f(y1)+6,y1+6); z.lineTo(cx-f(y1)-6,y1+6); z.close(); c.drawPath(z,skia.Paint(Shader=lin((cx-300,0),(cx+300,0),[WOOD2,'#a85a34',WOOD,WOOD2]),AntiAlias=True)); S(c,z,17)
    for q in (.2,.45,.7): yy=lerp(y,y1,q); S(c,quad((cx-f(yy)*.8,yy),(cx,yy+14),(cx+f(yy)*.8,yy-6)),5,WOOD2)
    if pl is not None: rr(c,cx-150,1380+pl,300,130,12,'#ffd15c','#050505',11); text(c,'MIKE',cx,1448+pl,66,'#5e2b16',tf=Di.HAND); text(c,'he was okay',cx,1494+pl,42,'#5e2b16',tf=Di.HAND)
    if fl: [flower(c,cx+x,y+dy,s,cc,t) for x,dy,s,cc in ((-268,0,1.0,'#ffffff'),(-206,-26,1.05,'#ff7ab0'),(-140,6,.9,'#ffffff'),(226,-14,1.05,'#ff7ab0'),(284,14,.95,'#ffffff'),(168,12,.85,'#c9a2ff'))]
DP=lambda **k:P(**{**dict(guy=DEAD,eye=0,smirk=0,mouth='flat',brow=0,armL=(560,905),armR=(590,905),bendL=1,bendR=1,handL='fist',handR='fist'),**k})
def corpse(c,p,t,cx=540,y=1560,sc=.80): lit(c,mike,p,t,cx+18,y,sc,True,side=-1,warm_='#ffd9a0',dark='#160a30',a=.34,feet=False)
def candles(c,t,xs=((60,1500),(1010,1500))):
    for x,y in xs:
        L(c,x,y,x,y-330,16,'#ffc857',10); rr(c,x-60,y-10,120,26,8,'#ffc857',LN,9); rr(c,x-52,y-350,104,24,8,'#ffc857',LN,9); rr(c,x-20,y-470,40,122,8,'#fff6de',LN,9); f=1+.14*math.sin(t*19+x); z=cub([(x,y-474),(x-24*f,y-498),(x-11,y-532*1),(x,y-556),(x+11,y-532),(x+24*f,y-498),(x,y-474)],True); F(c,z,'#ff9d2e'); c.drawOval(skia.Rect.MakeXYWH(x-7,y-516,14,32),pt('#fff6c0')); S(c,z,7); glow(c,x,y-510,240*f,'#ffb45c',.6)
def godrays(c,t,a=.16):
    for q in range(5):
        an=.35+q*.30+.05*math.sin(t*.6+q); z=skia.Path(); z.moveTo(540,60); z.lineTo(540+2300*math.cos(an),60+2300*math.sin(an)); z.lineTo(540+2300*math.cos(an+.11),60+2300*math.sin(an+.11)); z.close(); c.drawPath(z,skia.Paint(Shader=rad((540,60),2000,[(('#ffd9a0','#ff9adf','#9ad0ff','#ffe9a0','#c9a2ff')[q],a),('#ffffff',0)]),BlendMode=skia.BlendMode.kScreen,AntiAlias=True))
def mt(c,s,a,y=165):
    k=lerp(.6,1,bk(cl(a/.14),2.6)); c.save(); c.translate(540,y); c.rotate(-3); c.scale(k,k); text(c,s,0,50,142,'#ffffff','#b3122b',46); c.restore()
def star(c,x,y,g,s=1.2):
    s*=math.sin(cl(g)*math.pi)*1.3
    if s<.12: return
    c.save(); c.translate(x,y); c.rotate(g*90); z=skia.Path(); [(z.moveTo if q==0 else z.lineTo)((80 if q%2==0 else 15)*s*math.cos(q*math.pi/4),(80 if q%2==0 else 15)*s*math.sin(q*math.pi/4)) for q in range(8)]; z.close(); F(c,z,'#fff6b0'); S(c,z,5); c.restore()
def lids(c,k):
    """k 1 closed, 0 open: seen from behind Mike's eyelids"""
    if k<=0: return
    h=1010*k; 
    for s_ in (0,1):
        z=skia.Path(); 
        if s_==0: z.moveTo(-20,-20); z.lineTo(1100,-20); z.lineTo(1100,h-150*(1-k)-10); z.quadTo(540,h+190*(1-k)*0+130*(1-k)*-1+20,-20,h-150*(1-k)-10); z.close()
        else: z.moveTo(-20,1940); z.lineTo(1100,1940); z.lineTo(1100,1920-h+150*(1-k)+10); z.quadTo(540,1920-h+120*(1-k)-20,-20,1920-h+150*(1-k)+10); z.close()
        F(c,z,'#0a0408'); S(c,z,16,'#3a1620')
def pov_frame(c):
    o=skia.Path(); o.addRect(skia.Rect.MakeLTRB(-60,-60,1140,1980)); i_=skia.Path(); i_.moveTo(210,70); i_.lineTo(870,70); i_.lineTo(1010,520); i_.lineTo(940,1960); i_.lineTo(140,1960); i_.lineTo(70,520); i_.close(); z=skia.Op(o,i_,skia.PathOp.kDifference_PathOp); c.drawPath(z,skia.Paint(Shader=rad((540,960),1100,['#fff4ea','#f3d5c6','#b98a7c']),AntiAlias=True)); c.save(); c.clipPath(z,skia.ClipOp.kIntersect,True)
    for q in range(24): a=q*math.pi/12; S(c,quad((540+480*math.cos(a),960+800*math.sin(a)),(540+640*math.cos(a+.04),960+1000*math.sin(a+.04)),(540+900*math.cos(a),960+1300*math.sin(a))),7,'#d9b3a4')
    c.restore(); S(c,i_,24); S(c,i_,10,'#ffc857')
# ------------------------------------------------------------ film
def film5(c,t,base=None,cap=True):
    c.clear(skia.ColorBLACK); i=[s[0] for s in SHOT].index(base) if base else max(k for k in range(len(SHOT)) if t>=CUT[k]-1e-6); name=SHOT[i][0]; a=t-CUT[i]; d=CUT[i+1]-CUT[i]; capy=1262; last=False
    if name=='hook':
        pk_=ez(seg(a,.0,.01))*(1-ez(seg(a,.75,.9)))+ez(seg(a,1.5,1.62)); pk_=cl(pk_)
        def f(c):
            candles(c,t,((468,1330),)); coffin_back(c,735); p=DP(px=-.5 if a<.8 else .6); p['smirk']=pk_; p['mouth']='smirk' if pk_>.5 else 'flat'; p['eye']=.42*pk_; p['brow']=10*pk_; corpse(c,p,t,735); coffin_front(c,735,t)
            cry=math.sin(a*22); lp=LP(veil=1,eye=.30,px=.5,mouth='open',brow=8,brow_a=-16,armR=(668,650),bendR=1,handR=lambda c:(c.drawPath(cub([(-44,-60),(10,-90),(50,-60),(52,-10),(40,30),(-20,36),(-46,10),(-64,-10),(-62,-40),(-44,-60)],True),pt('#ffffff')),S(c,cub([(-44,-60),(10,-90),(50,-60),(52,-10),(40,30),(-20,36),(-46,10),(-64,-10),(-62,-40),(-44,-60)],True),8)),armL=(392,1000),blush=.6); lp['hy']=5*cry; lp['hr']=5+2*cry; lit(c,widow,lp,t,175,1620,.82,False,side=1,warm_='#ffb0d0',dark='#10062a',a=.4)
            for q in range(7): g=(a*1.7+q/7)%1; s_=-1 if q%2 else 1; x=(372 if s_>0 else 34)+s_*(110 if s_>0 else 60)*g; y=960-150*math.sin(g*2.5)+420*g*g; c.drawCircle(x,y,15,pt('#050505')); c.drawCircle(x,y,10,pt('#8fd6f5'))
        scene(c,'church',lerp(545,570,a/d),lerp(1000,1010,a/d),lerp(1.0,1.09,ez(a/d)),lerp(-1,1.2,a/d),f,t); godrays(c,t); dust(c,t,'#ffe2f0',34,.7)
        if a>1.12: k=bk(seg(a,1.12,1.28),2.2); c.save(); c.translate(540,215); c.rotate(-3); c.scale(k,k); text(c,'$1,000,000',0,50,178,'#57e07a','#050505',46,sh=10); c.restore()
    elif name=='plan':
        def f(c):
            for q,(s_,k0) in enumerate((('1. "Die"',.22),('2. Lie still. 1 HOUR.',.62),('3. $1,000,000 !!!',1.30))): hw(c,s_,580,480+q*170,(136,122,136)[q],('#1f2a6b','#b3122b','#1f8a3a')[q],seg(a,k0,k0+.42),-1)
            c.save(); c.translate(330,1480); rr(c,-190,-90,440,200,18,'#c98a5a','#1f2a6b',12); c.restore(); c.save(); c.translate(520,1455); c.rotate(-90); c.scale(-.40,.40); c.translate(-500,-1000); mike(c,P(eye=0,smirk=1),0); c.restore(); hw(c,'(me)',340,1690,92,'#1f2a6b',seg(a,.5,.8))
            if a>1.3: k=bk(seg(a,1.35,1.55),2); c.save(); c.translate(850,1610); c.scale(k,k); cashpile(c,0,60,3,1.0,3); c.restore()
        page(c,t,a,'The Plan',f,lerp(1.0,1.06,ez(a/d))*punch(a,.05),-2); capy=1030
    elif name=='fly':
        # the fly spirals in, lands on the nose on "fly", then walks
        ld=T0[2]+.95-CUT[i]; g=seg(a,.1,ld)
        if g<1: fx=lerp(1050,640,ez(g))+150*math.sin(g*17)*(1-g); fy=lerp(150,560,ez(g))+130*math.cos(g*13)*(1-g); fr=40*math.sin(g*20)
        else: w=a-ld; fx=640+16*math.sin(w*5); fy=606-14*abs(math.sin(w*6)); fr=-20+30*math.sin(w*5)
        tw=max(0,a-ld)
        def f(c):
            coffin_back(c,540,lid=0); p=DP(fly=(fx,fy,fr)); p['eye']=.95*bk(seg(tw,.10,.2)) if tw>0 else 0; p['px']=.12; p['py']=.55
            if tw>.52: p['eye']=lerp(.95,0,ez(seg(tw,.52,.62)))
            p['mouth']='flat' if tw<=0 else 'worry'; p['sweat']=1 if tw>.2 else 0; p['hx']=(3*math.sin(a*70)) if tw>.55 else 0; p['brow']=30*seg(tw,.1,.2); corpse(c,p,t,540,1560,.80); coffin_front(c,540,t)
        scene(c,'church',540,lerp(960,900,ez(a/d)),lerp(1.35,1.95,ez(seg(a,.2,1.5))),lerp(3,-3,a/d),f,t,dof=True); a<1.0 and mt(c,'MINUTE 1',a); capy=1395
    elif name=='boss':
        e=env_(t,'boss'); sn=ez(seg(a,.05,.45)); shock=t>=WT(4,3); k=1-ez(seg(a,.0,.35))*.52 if t<WT(4,3)-.02 else lerp(.48,0,ez(cl((t-WT(4,3)+.02)/.09)))
        if t>T1[4]+.10: k=ez(cl((t-T1[4]-.10)/.10))*.80
        def f(c):
            p=P(guy=BOSS,eye=.62*blink(a,[1.2]),px=lerp(.7,-.5,cl(math.sin(a*2.2)*3+.5)) if t<T0[4]-.05 else .25,py=.35,smirk=0,mouth='talk' if e>.07 else 'flat',m=e,brow=6,brow_a=-6,armL=(400,1040),bendL=1,handL='fist',armR=(690,980),handR='fist'); p['hr']=lerp(-24,-8,sn)+2*math.sin(a*3); lit(c,mike,p,t,lerp(200,470,sn),lerp(2050,1880,sn),1.42,False,side=1,warm_='#ffe2a0',dark='#1a0a30',a=.42,feet=False)
        scene(c,'ceiling',540,960,lerp(1.06,1.14,a/d),2*math.sin(a*1.4),f,t,dof=True); pov_frame(c); lids(c,k); a<1.1 and mt(c,'MINUTE 10',a); capy=1500
    elif name=='hands':
        h0=WT(5,5)-CUT[i]; g=ez(seg(a,h0-.25,h0+.15)); burn=seg(a,h0+.25,d)
        def f(c):
            coffin_back(c,540,y0=430); p=DP(); p['eye']=lerp(0,.34,ez(seg(a,h0+.05,h0+.2))); p['px']=-.85 if math.sin(a*5)>0 else -.6; p['py']=.5; p['vein']=1.5*bk(seg(a,h0+.3,h0+.45)) or None; p['brow_a']=18*burn; p['hx']=4*burn*math.sin(a*60); corpse(c,p,t,540,1490,.80); coffin_front(c,540,t,1090,pl=None)
            if burn>.2: [c.drawCircle(540+s_*(210+130*q_),lerp(720,520,q_),lerp(16,60,q_),blur(pt('#ffffff',.75*(1-q_)),5)) for s_ in (-1,1) for q_ in [((a*1.6+k_/4)%1) for k_ in range(4)]]
            lp=LP(veil=1,eye=.55,px=.75,mouth='smile' if g>.5 else 'lips',brow=14,blush=lerp(.3,1,g),armR=(690,960),bendR=1,handR='fist',armL=(392,1000)); lp['hr']=5*g; lit(c,widow,lp,t,122,1700,.78,False,side=1,warm_='#ffb0d0',dark='#10062a',a=.42)
            sp=P(guy=STEVE,eye=lerp(.62,.34,g),px=.65,smirk=ez(seg(a,h0+.2,h0+.35)),mouth='flat' if a<h0+.27 else 'smirk',brow=16*g,armR=(lerp(690,745,g),965),bendR=1,handR='fist',armL=(400,1030)); lit(c,mike,sp,t,942,1700,.78,True,side=-1,warm_='#a8c8ff',dark='#10062a',a=.42)
            hy=1700+(960-1365)*.78; xl,xr=122+190*.78,942-(lerp(690,745,g)-500)*.78
            if g>.02: S(c,quad((xl,hy),((xl+540)/2,hy+26*(1-g)),(lerp(xl,536,g),hy)),12); S(c,quad((xr,hy),((xr+540)/2,hy+26*(1-g)),(lerp(xr,544,g),hy)),12)
            if g>.9:
                hx=540; c.drawCircle(hx,hy,40,pt('#050505')); [c.drawLine(hx-30,hy-22+q*15,hx+30,hy-26+q*15,pt('#3a3a48',1,StrokeWidth=5)) for q in range(4)]; [c.drawCircle(hx+24,hy-23+q*15,6,pt('#e3263e')) for q in range(4)]; c.drawCircle(hx-26,hy-6,9,pt('#ffc857',1,Style=skia.Paint.kStroke_Style,StrokeWidth=5)); c.drawCircle(hx-33,hy-14,4,pt('#ffffff'))
                for q in range(5): w=((a*.9+q*.2)%1); heart(c,hx+60*math.sin(q*2.1+w*4),lerp(hy-40,hy-420,w),lerp(.4,1.1,w),min(1,4*(1-w)))
        scene(c,'church',540,lerp(1020,1060,a/d),lerp(1.0,1.07,ez(a/d))*punch(a),0,f,t); godrays(c,t,.12); a<1.25 and mt(c,'MINUTE 30',a); capy=1560
    elif name=='still':
        r_=a/d; 
        def f(c):
            coffin_back(c,540,lid=0); p=DP(vein=1.7+.3*math.sin(a*14),sweat=1); p['hx']=lerp(2,8,r_)*math.sin(a*75); p['hy']=lerp(1,6,r_)*math.cos(a*63); p['brow_a']=22; p['brow']=-10; p['mouth']='worry'; p['guy']={**DEAD,'skin':'#ffb3a6' if r_<.5 else '#ff8f7d'}; corpse(c,p,t,540,1560,.80); coffin_front(c,540+3*math.sin(a*75)*r_,t)
            for s_ in (-1,1):
                for k_ in range(6): q_=(a*2.4+k_/6)%1; c.drawCircle(540+s_*(205+230*q_),770-60*q_,lerp(14,62,q_),blur(pt('#ffffff',.85*(1-q_)),5))
        scene(c,'church',540,lerp(890,870,r_),lerp(1.95,2.25,r_)*punch(a,.1),2*math.sin(a*9)*r_,f,t,dof=True,sx=5*math.sin(a*80)*r_); c.drawPaint(pt('#ff2a1a',.10+.10*r_)); capy=1500
    elif name=='priest':
        e=env_(t,'priest'); fire=ez(seg(t,WT(8,2)-.05,WT(8,2)+.35))
        def f(c):
            c.drawOval(skia.Rect.MakeXYWH(300,560,480,480),skia.Paint(Shader=rad((540,800),420,[('#fff2c0',.55),('#fff2c0',0)]),BlendMode=skia.BlendMode.kScreen))
            p=P(guy=PRIEST,eye=.75*blink(a,[.7,2.6]),px=lerp(.2,-.1,fire),py=.1,smirk=0,mouth='talk' if e>.07 else 'flat',m=e,brow=8+24*fire,armR=(735,lerp(880,760,fire)),bendR=1,handR='open' if fire>.4 else 'fist',armL=(585,900),bendL=1,handL=lambda c:(rr(c,-74,-64,150,104,10,'#5b2a86','#050505',11),c.drawLine(0,-60,0,38,pt('#ffd15c',1,StrokeWidth=8)),L(c,-38,-24,-38,8,8,'#ffd15c'),L(c,-52,-14,-24,-14,8,'#ffd15c')),over=0); p['hr']=3*math.sin(a*2)+4*fire; p['hy']=-6*e; lit(c,mike,p,t,555,1580,.98,True,side=-1,warm_='#ff9d5a' if fire>.5 else '#ffe2a0',dark='#12062a',a=.44)
        scene(c,'church',545,lerp(1010,985,a/d),lerp(1.12,1.34,ez(a/d))*punch(a),lerp(-2,2.5,a/d),f,t,dof=True); godrays(c,t,.2); 
        if fire>0: c.drawPaint(skia.Paint(Shader=lin((0,1920),(0,700),[('#ff5a1a',.55*fire),('#ff9d2e',0)]),BlendMode=skia.BlendMode.kScreen)); [c.drawCircle((q*173+40*math.sin(t*2+q))%1080,1920-((a*420+q*151)%1500),3+q%4,pt('#ffb52e',.9*fire)) for q in range(22)]
    elif name=='wink1':
        k=ez(seg(a,.12,.25)); w=ez(seg(a,.55,.65))-ez(seg(a,.92,1.02))
        def f(c):
            coffin_back(c,540,lid=0); p=DP(px=-.55); p['eye']=.62*k*(1-w*.0); p['smirk']=ez(seg(a,.3,.45)); p['mouth']='smirk' if a>.38 else 'flat'; p['brow']=24*k; p['winkm']=w; corpse(c,p,t,540,1560,.80)
            if w>.3: # close the near eye
                x,y=540+18-(508-500)*.80,1560+(494-1365)*.80; c.save(); c.translate(x,y); c.drawOval(skia.Rect.MakeXYWH(-69,-82,138,164),pt('#f7ede8')); c.drawOval(skia.Rect.MakeXYWH(-69,-82,138,164),pt('#050505',1,Style=skia.Paint.kStroke_Style,StrokeWidth=5)); S(c,quad((-56,4),(0,34),(56,4)),9); c.restore()
            coffin_front(c,540,t); star(c,410,740,seg(a,.55,1.05),1.3)
        scene(c,'church',540,lerp(900,880,a/d),lerp(1.75,2.0,ez(a/d))*punch(a),-2,f,t,dof=True); warm(c,.8); capy=1395
    elif name=='wink2':
        up=1-ez(seg(a,.08,.34)); w=ez(seg(a,.52,.62))-ez(seg(a,.92,1.02))
        def f(c):
            lp=LP(veil=up,eye=.62,px=.45,mouth='smile',brow=16,blush=1,armR=(700,lerp(900,560,1-up)) if a<.5 else (690,960),bendR=1,handR='open' if a<.5 else 'fist',armL=(392,1000)); lp['twitch']=w; lp['hr']=-3+6*seg(a,.5,.7); lit(c,widow,lp,t,500,1540,.92,False,side=1,warm_='#ffd0e0',dark='#10062a',a=.36); star(c,500+(735-500)*.92,1540+(470-1365)*.92,seg(a,.52,1.02),1.3)
        scene(c,'church',520,lerp(965,955,a/d),lerp(1.36,1.52,ez(a/d))*punch(a),2,f,t,dof=True); warm(c,1); [heart(c,(90,985,170,930)[q]+16*math.sin(a*5+q),lerp(1200,300,(a*.7+q*.25)%1),lerp(.6,1.3,(a*.7+q*.25)%1),min(1,3*(1-(a*.7+q*.25)%1))) for q in range(4)]
    elif name=='crem':
        e=env_(t,'linda'); g=ez(seg(t,T0[11],T0[11]+.35)); fk=.85+.15*math.sin(t*27)*math.sin(t*11)
        def f(c):
            lp=LP(veil=0,eye=lerp(.5,.92,g),px=lerp(.4,.1,g),talk=e if e>.07 else -1,mouth='smile' if a<.35 else 'grin',brow=10,brow_a=26*g,blush=.5*(1-g),armL=(392,1000)); lp['hr']=lerp(0,8,g); lit(c,widow,lp,t,510,1540,.94,False,side=1,warm_='#ff7a2a' if g>.4 else '#ffd0e0',dark='#120216',a=.36+.16*g*fk)
        scene(c,'church',525,lerp(955,930,a/d),lerp(1.42,1.85,ez(a/d))*punch(a),lerp(-2,3,a/d),f,t,dof=True); dark(c,540,900,1050,.55*g,'#1a0208'); c.drawPaint(skia.Paint(Shader=lin((0,1920),(0,850),[('#ff4a10',.50*g*fk),('#ff9d2e',0)]),BlendMode=skia.BlendMode.kScreen)); [c.drawCircle((q*173+50*math.sin(t*2+q))%1080,1920-((a*620+q*151)%1700),3+q%5,pt('#ffc83a',.95*g)) for q in range(34)]
    elif name=='alive':
        g=bk(seg(a,.04,.20),1.8); e=env_(t,'mike'); sx,sy=shake(a,.06,26,.5)
        def f(c):
            coffin_back(c,540); p=DP(hair=1,px=0,py=0,smirk=0); p['eye']=1; p['brow']=60; p['mouth']='talk'; p['m']=max(.55,e); p['armL']=(250,640); p['armR']=(745,650); p['bendL']=1; p['bendR']=-1; p['handL']='open'; p['handR']='open'; p['over']=1; p['sq']=1+.10*math.sin(cl(a/.3)*math.pi); corpse(c,p,t,540,lerp(1560,1430,g),.86); coffin_front(c,540,t,fl=False,pl=95)
            for q in range(16):
                an=math.pi*((1.03 if q%2 else 1.74)+.23*((q*7)%16)/15); v=520+((q*37)%5)*90; x=540+math.cos(an)*(250+v*a*1.7); y=1120+math.sin(an)*v*a*2.1+1100*a*a; c.save(); c.translate(x,y); c.rotate(a*400+q*40); flower(c,0,0,.95,('#ffffff','#ff7ab0','#c9a2ff')[q%3]); c.restore()
        scene(c,'church',540,960,lerp(1.24,1.06,eo(a/.35)),0,f,t,sx=sx,sy=sy,pre=lambda c:rays(c,540,820,'#ffe9a0',.34,t,16)); godrays(c,t,.15); capy=1385
        a<.07 and c.drawPaint(pt('#ffffff',.85*(1-a/.07)))
    elif name=='hear':
        e=env_(t,'linda'); lk=seg(a,.75,1.0)
        def f(c):
            coffin_back(c,860,lid=0); p=DP(hair=.5); p['eye']=.95; p['px']=.5; p['smirk']=0; p['mouth']='open'; p['m']=.4; p['brow']=40; p['armR']=(745,760); p['handR']='open'; p['bendR']=1; corpse(c,p,t,850,1500,.74); coffin_front(c,860,t)
            lp=LP(veil=0,eye=.6*blink(a,[.62]),px=lerp(-.9,.2,lk),talk=e if e>.07 else -1,mouth='lips',brow=20,armL=(330,690),bendL=1,handL='open',armR=(640,980),over=1); lp['hr']=lerp(-9,3,ez(lk)); lit(c,widow,lp,t,360,1640,.98,False,side=1,warm_='#ffd0a0',dark='#12062a',a=.38)
        scene(c,'church',lerp(520,480,a/d),1010,lerp(1.05,1.18,ez(a/d))*punch(a),0,f,t,dof=True); godrays(c,t,.12); capy=1330
    elif name=='nope':
        s_=math.sin(cl((a-.10)/.75)*math.pi*4)*(1 if a<.85 else 0); hr=9*s_; px=.75*s_; e=max(env_(t,'boss'),0); sm=a>.8
        def f(c):
            env=lambda c:(rr(c,-54,-40,108,72,8,'#5ec46d','#050505',9),c.drawOval(skia.Rect.MakeXYWH(-18,-24,36,40),pt('#d9f7c8')),text(c,'$',0,10,38,'#1f7a38'))
            def man(g_,x,y,sc,fl): p=P(guy=g_,eye=.45 if not sm else .3,px=px,smirk=0,mouth='talk' if e>.10 else 'flat',m=e*.7,brow=8,armR=(706,870),bendR=1,handR=env,armL=(400,1030)); p['hr']=hr; lit(c,mike,p,t,x,y,sc,fl,side=-1,warm_='#ffe2a0',dark='#12062a',a=.36,feet=False)
            man(PRIEST,545,1255,.72,True); man(BOSS,205,1315,.72,False); man(STEVE,885,1315,.72,True)
            for fn,x,y,fl,ex in ((mom,265,1830,False,dict(pearls=2)),(model,825,1840,True,{})): lp=LP(eye=.5 if not sm else .34,px=px,mouth='open' if e>.10 else 'lips',brow=8,armR=(706,870),bendR=1,handR=env,armL=(392,1000),**ex); lp['hr']=hr; lit(c,fn,lp,t,x,y,.70,fl,side=-1,warm_='#ffe2a0',dark='#12062a',a=.32)
            dp=dict(hat=1,eye=.35,px=px,hr=hr,mouth='flat',tail=20*math.sin(a*14)); lit(c,dog,dp,t,530,1900,.66,False,side=-1,a=.3); c.save(); c.translate(530+176,1900-280); c.rotate(12); env(c); c.restore()
        scene(c,'church',540,1050,lerp(1.0,1.07,a/d)*punch(a,.1),0,f,t,dof=True); godrays(c,t,.14); capy=1385
    else:
        last=True; g=ez(seg(a,.12,.78)); 
        if a<.80:
            def f(c):
                lp=LP(veil=0,eye=.5,px=.15,mouth='grin',brow=14,armR=(700+0,640),bendR=1,handR='open',blush=1); lp['armR']=(716+24*math.sin(a*18),700); lp['hr']=5; lit(c,widow,lp,t,540,1980,1.36,False,side=1,warm_='#ff9d5a',dark='#12062a',a=.4,feet=False)
            scene(c,'ceiling',540,960,1.08,0,f,t,dof=True); pov_frame(c); 
        else: c.drawPaint(pt('#070308'))
        x=lerp(-1180,0,g); c.save(); c.translate(x,0); c.drawRect(skia.Rect.MakeLTRB(-60,-60,1140,1980),skia.Paint(Shader=lin((0,0),(1080,0),['#1a0c08','#3a1c10','#1a0c08']))); [c.drawLine(q,-60,q+30,1980,pt('#0c0504',1,StrokeWidth=10)) for q in range(60,1100,170)]; c.drawLine(1138,-60,1138,1980,pt('#ffc857',1,StrokeWidth=12)); c.restore()
        if a>.76:
            c.drawPaint(pt('#050204',.80*seg(a,.76,.9))); b=blink(a,[1.12]); fi=ez(seg(a,1.32,1.5))*(.8+.2*math.sin(t*31)*math.sin(t*13)); dn=ez(seg(a,1.34,1.46))
            if fi>0: c.drawPaint(skia.Paint(Shader=lin((0,1920),(0,300),[('#ff5a10',.75*fi),('#ff9d2e',0)]),BlendMode=skia.BlendMode.kScreen)); [c.drawCircle((q*173+40*math.sin(t*2+q))%1080,1920-((a*700+q*151)%1500),3+q%4,pt('#ffc83a',fi*.9)) for q in range(20)]
            for x in (430,650): c.drawOval(skia.Rect.MakeXYWH(x-92,560-108*b,184,216*b),pt('#ffffff')); b>.3 and c.drawCircle(x+3*math.sin(a*50),566+48*dn,17-4*dn,pt('#050505'))
        if a>.50:
            k=bk(cl((a-.50)/.16),1.0); c.save(); c.translate(540,1130); c.scale(k,k); text(c,'$1,000,000...',0,-40,128,'#57e07a','#050505',32,sh=9); text(c,'WOULD YOU?',0,118,146,'#ffffff','#050505',36,sh=10); c.restore()
    CAPY[0]=capy
    if cap and not last: Lo.captions(c,t)
def one5(t): s=skia.Surface(W,H); film5(s.getCanvas(),t); return s.toarray(colorType=skia.kRGB_888x_ColorType)[:,:,:3].copy()
def fast5(t): return C['fly']<=t<C['fly']+1.3 or C['alive']<=t<C['alive']+.5 or C['nope']+.1<t<C['nope']+.9 or C['lid']+.1<t<C['lid']+.8
def ren5(t):
    if not fast5(t): return one5(t)
    nx=min([v for v in CUT if v>t+1e-6]); acc=sum(one5(min(t+q/3/FPS*.6,nx-.002)).astype(np.uint16) for q in range(3)); return (acc//3).astype(np.uint8)
def run5(a,b,out):
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','15','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',out],stdin=subprocess.PIPE)
    for f in range(a,b): p.stdin.write(np.ascontiguousarray(ren5(f/FPS)).tobytes())
    p.stdin.close(); p.wait()
if __name__=='__main__':
    import cv2; ts=[]
    for x in sys.argv[1].split(','):
        if ':' in x: n,f=x.split(':'); k=[s[0] for s in SHOT].index(n); ts.append(CUT[k]+float(f)*(CUT[k+1]-CUT[k]))
        else: ts.append(float(x))
    ims=[cv2.resize(one5(t)[:,:,::-1],(540,960),interpolation=cv2.INTER_AREA) for t in ts]
    while len(ims)%5: ims.append(np.zeros_like(ims[0]))
    cv2.imwrite(sys.argv[2],np.vstack([np.hstack(ims[i:i+5]) for i in range(0,len(ims),5)]))
