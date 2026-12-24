"""Husband For Sale"""
import json
from milfilm import *
TL=json.load(open('/home/claude/toonml/sale/tl.json')); D=TL['D']
def _h_mm(c,t):
    for x,y,r_ in ((330,330,74),(350,230,80),(430,160,84),(540,130,88),(650,140,84),(750,200,80),(800,300,76),(806,400,62),(310,430,62)): c.drawCircle(x,y,r_+7,pt(LN))
    for x,y,r_ in ((330,330,74),(350,230,80),(430,160,84),(540,130,88),(650,140,84),(750,200,80),(800,300,76),(806,400,62),(310,430,62)): c.drawCircle(x,y,r_-5,pt('#e9e2f2')); S(c,quad((x-r_*.4,y+r_*.1),(x,y-r_*.5),(x+r_*.4,y+r_*.1)),7,'#b8aecb')
def _f_mm(c,t,p):
    for x in (508,683): c.drawCircle(x,494,106,pt('#ff7ab0',1,Style=skia.Paint.kStroke_Style,StrokeWidth=22)); c.drawCircle(x,494,117,pt(LN,1,Style=skia.Paint.kStroke_Style,StrokeWidth=6)); c.drawCircle(x,494,95,pt(LN,1,Style=skia.Paint.kStroke_Style,StrokeWidth=6))
    for x in (400,740): c.drawOval(skia.Rect.MakeXYWH(x-44,600,88,46),pt('#ff6f7d',.5))
MMA=dict(skin='#f7ede8',suit='#c2446a',suitD='#8f1d3f',shirt='#fff0f6',tie=None,hairs=_h_mm,face=_f_mm)
def tagp(c,x,y,s,rot,txt='$1',t=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); z=hexs_([(-150,-70),(90,-70),(150,0),(90,70),(-150,70)]); c.save(); c.translate(6,9); c.drawPath(z,blur(pt('#000000',.45),7)); c.restore(); F(c,z,'#ffe14a'); S(c,z,12); c.drawCircle(98,0,15,pt(LN)); text(c,txt,-34,42,116,'#b3122b'); c.restore()
def studio(c,r):
    c.drawRect(skia.Rect.MakeLTRB(-300,-200,1380,2120),skia.Paint(Shader=rad((540,760),1300,['#ffe9b8','#ffb95a','#f0803a']))); 
    for q in range(24): an=q*math.pi/12; q%2 and c.drawPath(hexs_([(540,800),(540+2200*math.cos(an),800+2200*math.sin(an)),(540+2200*math.cos(an+.13),800+2200*math.sin(an+.13))]),pt('#ffffff',.10))
    c.drawOval(skia.Rect.MakeXYWH(60,1480,960,250),blur(pt('#7a2f10',.45),18)); c.drawOval(skia.Rect.MakeXYWH(110,1500,860,220),pt(LN)); c.drawOval(skia.Rect.MakeXYWH(124,1510,832,190),pt('#ffffff')); c.drawOval(skia.Rect.MakeXYWH(124,1500,832,180),pt('#fff3dc')); c.drawOval(skia.Rect.MakeXYWH(124,1500,832,180),pt(LN,1,Style=skia.Paint.kStroke_Style,StrokeWidth=8)); vign(c,'#4a1404',.4)
for f_ in (studio,): setattr(Lo,f_.__name__,f_)
def ph_hand(c,x,y,s=1,skin='#fbe3d6',nail='#d22b3f'):
    S(c,quad((x+420*s,y+900*s),(x+330*s,y+640*s),(x+240*s,y+470*s)),190*s); S(c,quad((x+420*s,y+900*s),(x+330*s,y+640*s),(x+240*s,y+470*s)),162*s,skin)
def phone_(c,z,draw,x=540,y=860,rot=-3,hand=True,skin='#fbe3d6'):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(z,z); c.drawRoundRect(skia.Rect.MakeXYWH(-330,-640,700,1330),80,80,blur(pt('#000000',.5),26)); hand and ph_hand(c,0,0,1,skin)
    rr(c,-345,-660,690,1320,84,'#2b2440',LN,20); q=skia.Path(); q.addRoundRect(skia.Rect.MakeXYWH(-306,-618,612,1236),54,54); c.save(); c.clipPath(q,skia.ClipOp.kIntersect,True); c.drawPaint(pt('#fffaf2')); draw(c); c.drawPath(hexs_([(-306,-618),(-80,-618),(-306,100)]),pt('#ffffff',.18)); c.restore(); rr(c,-80,-604,160,30,15,'#2b2440')
    if hand: 
        for q_ in range(4): yy=150+q_*106; S(c,quad((372,yy+20),(330,yy),(286,yy+6)),64); S(c,quad((372,yy+20),(330,yy),(286,yy+6)),42,skin)
    c.restore()
def bgblur(c,n,z=1.4,k=.3,cc='#04101c',a=0): im,b,r=Lo.st(n); c.save(); cam(c,540,900,z+a*.1,0); c.drawImageRect(b,r,LQ); c.restore(); c.drawPaint(pt(cc,k))
def hdr(c): c.drawRect(skia.Rect.MakeLTRB(-306,-618,306,-486),pt('#e3263e')); text(c,'DUMP-IT',-90,-512,72,'#ffffff'); c.drawCircle(240,-540,28,pt('#ffffff',.35))
def selfie(c,x,y,w,h,kind='sofa',t=0):
    c.save(); c.clipRect(skia.Rect.MakeXYWH(x,y,w,h)); c.drawRect(skia.Rect.MakeXYWH(x,y,w,h),skia.Paint(Shader=rad((x+w/2,y+h/2),w*.8,(['#2f8080','#143a4a'] if kind=='sofa' else ['#ffb0d8','#c2446a'])))); s=w/ (980 if kind=='sofa' else 760); c.translate(x+w/2,y+h+s*(330 if kind=='sofa' else 480)); c.scale(s,s); c.translate(-560,-1365)
    if kind=='sofa': mike(c,P(eye=.35,px=0,smirk=0,mouth='flat',brow=0),0); tagp(c,560,330,.9,-12)
    else: mike(c,P(eye=.35,px=.2,smirk=1,mouth='smirk',brow=26,chain=1,armR=(760,560),bendR=-1,handR='open',over=1),0); [c.drawRect(skia.Rect.MakeXYWH(xx-86,430,172,120),pt('#15151d')) for xx in (508,683)]; c.drawRect(skia.Rect.MakeXYWH(560,455,70,18),pt('#15151d')); [S(c,quad((xx-50,460),(xx-20,452),(xx,458)),10,'#6f7fa6') for xx in (508,683)]
    c.restore(); c.drawRect(skia.Rect.MakeXYWH(x,y,w,h),pt(LN,1,Style=skia.Paint.kStroke_Style,StrokeWidth=9))
def money(n): return '${:,}'.format(int(n))
def listing(t,price='$1',bids='0 BIDS',who=None,hot=0,sold=0):
    def f(c):
        hdr(c); selfie(c,-270,-456,540,470); text(c,'HUSBAND',-88,96,84,'#241a33'); text(c,'(used)',205,92,46,'#8d7a9a'); rr(c,-270,128,540,170,24,'#fff0c2' if not hot else '#ffe14a',LN,10); text(c,price,0,256,132 if len(price)<7 else 116,'#b3122b' if not hot else '#1f8a3a'); text(c,bids,0,356,46,'#8d7a9a')
        if who: rr(c,-270,384,540,120,24,'#ffffff',LN,9); c.drawCircle(-210,444,38,pt(LN)); c.drawCircle(-210,444,30,pt(who[1])); text(c,who[0],30,462,54,'#241a33')
        rr(c,-270,528,540,110,30,'#e3263e',LN,10); text(c,'BID NOW',0,602,62,'#ffffff')
        if sold: k=lerp(2.2,1,eo(sold)); c.save(); c.translate(0,-200); c.rotate(-16); c.scale(k,k); rr(c,-260,-96,520,190,24,'#e3263e',LN,16); text(c,'SOLD!',0,60,160,'#ffffff'); c.restore()
    return f
# ------------------------------------------------ shots
def sofaM(c,t,p,x=560,y=1600,sc=.88): sofa(c,x,1640); lit(c,mike,p,t,x,y,sc,False,side=1,warm_='#8fe0ff',dark='#04182a',a=.36)
def slap(c,t,a,d):
    def f(c):
        hit=.30; g=eo(seg(a,.08,hit)); back=eo(seg(a,hit+.08,hit+.35)); j=math.exp(-8*max(0,a-hit))*math.sin(26*max(0,a-hit)) if a>hit else 0
        ch=math.sin(a*15); p=P(eye=.42 if a<hit else .95-.3*seg(a,1.0,1.3),px=-.2 if a<hit else .1,py=.1 if a<hit else -.8,smirk=0,mouth='flat' if a<hit or a>.7 else 'open',m=.4,brow=0 if a<hit else 40,armR=(640,900+10*ch),bendR=1,handR=lambda c:(rr(c,-60,-150,120,170,14,'#ff9d2e',LN,12),text(c,'CHIPS',0,-60,34,'#ffffff')),armL=(430,980),noblink=1); p['hr']=-12*j; p['hx']=-10*j; sofaM(c,t,p); hx=560+(590-500)*.88+p['hx']; hy=1600+(330-1365)*.88
        if a>=hit: tagp(c,hx,hy,.74,-10-12*j)
        X=lerp(1250,hx+70,g)+900*back; Y=lerp(300,hy,g)-200*back
        if a<hit+.42: a<hit and tagp(c,X-70,Y,.74,-10); S(c,quad((X+520,Y-330),(X+300,Y-40),(X+60,Y+4)),62); S(c,quad((X+520,Y-330),(X+300,Y-40),(X+60,Y+4)),36,'#fbe3d6'); [(S(c,quad((X+70,Y-30+q*28),(X+20,Y-34+q*28),(X-22,Y-22+q*26)),32),S(c,quad((X+70,Y-30+q*28),(X+20,Y-34+q*28),(X-22,Y-22+q*26)),15,'#fbe3d6'),c.drawCircle(X-26,Y-22+q*26,9,pt('#d22b3f'))) for q in range(3)]
        if hit<=a<hit+.14: k=(a-hit)/.14; [c.drawLine(hx+110*math.cos(q),hy+80*math.sin(q),hx+(130+160*k)*math.cos(q),hy+(100+130*k)*math.sin(q),pt('#fff6c0',1-k,StrokeWidth=15)) for q in np.linspace(0,6.28,12)]
    scene(c,'living',f,t); tvlight(c,t,.6)
def snap_(c,t,a,d):
    def f(c):
        fl=seg(a,.22,.24); lp=LP(eye=.6 if a<.2 else .5,px=-.3,mouth='smile',brow=14,brow_a=10,blush=1,armL=(330,700),bendL=1,handL='open',armR=(770,700),bendR=1,handR=lambda c:(rr(c,-60,-120,120,180,16,'#2b2440',LN,12),c.drawCircle(26,-86,15,pt('#8fd6f5')),c.drawCircle(-26,-88,9,pt('#ffffff'))),over=1); lp['hr']=-4; lit(c,linda,lp,t,540,1660,1.0,False,side=1,warm_=WM,dark='#04182a',a=.34)
    scene(c,'living',f,t,dof=True); k=max(0,1-abs(a-.26)/.10); k>0 and c.drawPaint(pt('#ffffff',.9*k)); star_(c,830,860,seg(a,.18,.5),1.6)
def post_(c,t,a,d): bgblur(c,'living',1.4,.35,a=a); phone_(c,lerp(1.0,1.10,ez(a/d)),listing(t),y=lerp(1500,850,eo(seg(a,0,.18))))
def tagcu(c,t,a,d):
    def f(c): p=P(eye=.85,px=.1,py=-.9,smirk=0,mouth='flat' if a<.6 else 'worry',brow=34,noblink=1); lit(c,mike,p,t,520,1660,1.02,False,side=1,warm_='#8fe0ff',dark='#04182a',a=.36); k=1+.12*abs(math.sin(a*7)); tagp(c,610,600,.98*k,-10)
    scene(c,'living',f,t,dof=True)
def lab(c,s,a,x,y,rot,cc='#e3263e',size=170): k=bk(seg(a,.04,.18),2.2); c.save(); c.translate(x,y); c.rotate(rot); c.scale(k+.01,k+.01); f=skia.Font(TF,size); w=f.measureText(s); rr(c,-w/2-44,-size*.72,w+88,size*1.02,26,cc,LN,16); text(c,s,0,size*.14,size,'#ffffff'); c.restore()
def used(c,t,a,d):
    def f(c):
        s_=math.sin(a*16); p=P(eye=.35,px=.2,smirk=0,mouth='flat',belly=.75,armR=(640,1010+18*s_),bendR=1,handR='open',armL=(400,1000),brow=0); p['hr']=3*s_; lit(c,mike,p,t,540,1610,1.0,False,side=-1,warm_='#fff0c0',dark='#4a1404',a=.30); [ (c.drawOval(skia.Rect.MakeXYWH(x,y,w,h),pt(LN)),c.drawOval(skia.Rect.MakeXYWH(x+6,y+6,w-12,h-12),pt('#f7ede8'))) for x,y,w,h in ((452,1150,50,40),(600,1120,44,54))]
        for q in range(3): u=(a*1.3+q/3)%1; S(c,cub([(360-60*q,1000-200*u),(330-60*q,960-200*u),(390-60*q,920-200*u),(360-60*q,880-200*u)]),13,'#7fae3a'); 
    scene(c,'studio',f,t); lab(c,'USED',a,285,420,-9,size=150)
def loud(c,t,a,d):
    sh=6*math.sin(a*90)
    def f(c):
        p=P(eye=0,smirk=0,mouth='open',m=1.1+.4*math.sin(a*22),brow=10,hair=.5+.5*math.sin(a*30),armL=(400,1000)); p['hr']=-12; lit(c,mike,p,t,480,1610,1.0,False,side=-1,warm_='#fff0c0',dark='#4a1404',a=.30)
        for q in range(4): u=(a*1.9+q/4)%1; r_=60+380*u; c.drawArc(skia.Rect.MakeXYWH(560-r_,880-r_,2*r_,2*r_),-40,80,False,pt(LN,1-u,Style=skia.Paint.kStroke_Style,StrokeWidth=26)); c.drawArc(skia.Rect.MakeXYWH(560-r_,880-r_,2*r_,2*r_),-40,80,False,pt('#ffffff',1-u,Style=skia.Paint.kStroke_Style,StrokeWidth=13))
    scene(c,'studio',f,t); lab(c,'LOUD',a,785+sh,430,8,'#4f8fe0',150)
def battery(c,t,a,d):    # two minutes
    g=seg(a,.30,1.05)
    def f(c):
        out=a>1.05; lit(c,mike,P(eye=0 if out else .8,px=-.4,smirk=0 if out else 1,mouth='open' if out else 'smirk',m=.5,brow=24*(not out),hr=8 if not out else -6,armL=(420,980),armR=(640,980),sweat=1 if not out else 0),t,810,1500,.86,True,side=1,warm_='#ffd0e0',dark=SL,a=.34,feet=False); lit(c,linda,LP(eye=.30,px=-.6 if a<.9 else .6,py=.1,mouth='lips',brow=2,hr=-8,armL=(420,760),bendL=1,handL=lambda c:(c.drawCircle(0,-40,66,pt(LN)),c.drawCircle(0,-40,54,pt('#ffffff')),rr(c,-12,-126,24,26,5,'#c9d3dd',LN,8),c.drawLine(0,-40,40*math.sin(g*6.28*2),-40-40*math.cos(g*6.28*2),pt('#e3263e',1,StrokeWidth=9))),armR=(640,960),bendR=1,over=1),t,280,1530,.86,False,side=1,warm_='#ffd0e0',dark=SL,a=.34,feet=False); quilt(c,50,1030,1060,0,0)
    scene(c,'bedtop',f,t); lamp3(c,t,.35); lv=1-g; cc='#57e07a' if lv>.5 else '#ffe14a' if lv>.2 else '#ff3b4e'; c.save(); c.translate(540,300); k=1+(.08*math.sin(a*30) if lv<.2 else 0); c.scale(k,k); rr(c,-230,-100,460,200,30,'#ffffff',LN,18); rr(c,230,-44,40,88,10,'#ffffff',LN,16); c.drawRoundRect(skia.Rect.MakeXYWH(-206,-76,max(6,412*lv),152),16,16,pt(cc)); text(c,'%d%%'%round(100*lv),0,42,118,'#ffffff',LN,26); c.restore()
def ding(c,t,a,d):       # the phone goes mad
    bgblur(c,'living',1.4,.35,a=a); sh=9*math.sin(a*70)*min(1,a*4); phone_(c,1.02,listing(t,'$1','1... 2... 3 BIDS'),x=540+sh,rot=-3+sh*.2); N=('NEW BID!','NEW BID!','NEW BID!','NEW BID!','NEW BID!')
    for q in range(5): k=bk(seg(a,.10+q*.17,.24+q*.17),1.8); k>0 and (c.save(),c.translate(540+(-1)**q*60,360+q*170),c.rotate((-1)**q*4),c.scale(k,k),rr(c,-330,-66,660,132,36,'#ffffff',LN,13),c.drawCircle(-250,0,40,pt(BC[q])),c.drawCircle(-250,0,40,pt(LN,1,Style=skia.Paint.kStroke_Style,StrokeWidth=9)),text(c,N[q],50,26,74,'#241a33'),c.restore())
def bid(c,t,a,d,frm,to,who): 
    bgblur(c,'living',1.4,.35,a=a); g=eo(seg(a,.05,.45)); v=frm+(to-frm)*g; k=1+.05*(1-cl(a/.2)); phone_(c,lerp(1.05,1.18,ez(a/d))*k,listing(t,money(v),'%d BIDS'%(3+int(v)%97),who,hot=a>.4),y=860-60*ez(a/d)); a>.4 and [star_(c,x,y,(a*2+q*.3)%1,1) for q,(x,y) in enumerate(((180,640),(930,900),(860,520)))]
def hismom(c,t,a,d):
    def f(c):
        ty=math.sin(a*20); p=P(guy=MMA,eye=.5,px=-.1,py=.7,smirk=0,mouth='flat',brow=20,armL=(470,860),bendL=1,handL=lambda c:(rr(c,-70,-120,140,220,18,'#2b2440',LN,12),rr(c,-54,-100,108,170,8,'#bfe6ff')),armR=(610+4*ty,860+14*ty),bendR=1,handR='fist',over=1); p['hr']=6; lit(c,mike,p,t,520,1650,1.0,False,side=1,warm_='#ffe0f0',dark='#2a0a2a',a=.30); c.save(); c.translate(860,1360); c.scale(.8,.8); FK.flower(c,0,-170,1.6,'#ff7ab0'); FK.flower(c,-60,-120,1.4,'#ffe14a'); FK.flower(c,60,-120,1.4,'#c9a2ff'); rr(c,-60,-90,120,140,20,'#6ad0ff',LN,13); c.restore()
    scene(c,'parlor',f,t,dof=True)
def bidder(c,t,a,d):     # someone in the bushes wants him
    def f(c):
        g=ez(seg(a,.02,.16)); lp=LP(eye=.95,px=0,mouth='grin',brow=26,blush=1,armL=(440,560),armR=(720,560),bendL=1,bendR=-1,handL=lambda c:None,over=0); lit(c,model,lp,t,540,1720+260*(1-g),1.0,False,side=1,warm_='#ffb0d8',dark=SL,a=.32,feet=False)
        for x in (548,722): y=1720-870+260*(1-g); c.drawCircle(x,y,100,pt(LN)); c.drawCircle(x,y,84,pt('#4a4a5c')); c.drawCircle(x,y,66,skia.Paint(Shader=rad((x-20,y-20),90,['#c9f2ff','#4f8fe0','#1f2a6b']))); heart(c,x,y,1.0+.15*math.sin(a*16),1)
        rr(c,600,820+260*(1-g),70,50,10,'#4a4a5c',LN,11)
        for q in range(16): x=-60+q*80; y=1400+30*math.sin(q*2.3)+8*math.sin(a*14+q); c.drawCircle(x,y,130,pt(LN))
        for q in range(16): x=-60+q*80; y=1400+30*math.sin(q*2.3)+8*math.sin(a*14+q); c.drawCircle(x,y,116,pt(('#2f9e57','#3cb868','#248049')[q%3]))
        c.drawRect(skia.Rect.MakeLTRB(-300,1460,1400,2200),pt('#248049'))
    scene(c,'yard',f,t)
def hot(c,t,a,d):        # and look what he hides behind his back
    def f(c):
        g=bk(seg(a,.05,.25),1.6); e=env_(t,'mike'); glow(c,330,1080,190,'#6ad0ff',.9); p=P(eye=.45,px=.5,smirk=0 if e>.07 else 1,mouth='talk' if e>.07 else 'smirk',m=e,brow=26,chain=1,armR=(790,lerp(960,560,g)),bendR=-1,handR='fist',armL=(330,960),bendL=1,handL=lambda c:(c.rotate(-14),rr(c,-44,-70,88,150,14,'#2b2440',LN,11),rr(c,-33,-56,66,112,6,'#8fe0ff')),over=0); p['hr']=-6+3*math.sin(a*6); lit(c,mike,p,t,540,1640,.98,False,side=1,warm_='#8fe0ff',dark='#04182a',a=.34); tagp(c,628,640,.62,-10); star_(c,800,860,seg(a,.7,1.2),1.1)
        c.drawOval(skia.Rect.MakeXYWH(790,1000,1,1),pt(LN))
    scene(c,'living',f,t,dof=True)
def fifty(c,t,a,d):
    def f(c):
        g=ez(seg(a,.0,.35)); lp=LP(eye=lerp(.6,1,g),px=0,py=.2,mouth='open' if a>.2 else 'lips',brow=lerp(8,44,g),blush=1,armL=(470,880),bendL=1,handL=lambda c:(rr(c,-56,-100,112,190,16,'#2b2440',LN,12),glow(c,0,0,200,'#57e07a',.8)),armR=(760,lerp(960,680,g)),bendR=-1,handR='open',over=1,noblink=1); lp['hy']=-10*abs(math.sin(a*14)); lit(c,linda,lp,t,520,1660,1.0,False,side=1,warm_='#b0ffc0',dark='#04182a',a=.32); [text(c,'$',x,872+lp['hy'],100,'#1f8a3a','#ffffff',18) for x in (532,700)] if a>.42 else None
        for q in range(12): u=(a*1.1+q/12)%1; c.save(); c.translate((q*197)%1080,300+1300*u); c.rotate(q*40+300*u); rr(c,-56,-28,112,56,7,'#5ec46d',LN,8); text(c,'$',0,15,38,'#1f7a38'); c.restore()
    scene(c,'living',f,t,dof=True)
def gavel(c,t,a,d):
    bgblur(c,'living',1.4,.35,a=a); phone_(c,1.12,listing(t,'$50,000','417 BIDS',None,1,seg(a,.10,.22)),y=850); hit=.10; g=ez(seg(a,-.05,hit)); b=max(0,a-hit); c.save(); c.translate(900,1500); c.rotate(lerp(50,-34,g)+30*b+8*math.exp(-9*b)*math.sin(30*b)); L(c,0,0,0,-560,46,'#a8622f',18); rr(c,-170,-700,340,170,30,'#c57a44',LN,17); [rr(c,x,-712,44,194,14,'#ffc857',LN,13) for x in (-150,106)]; c.restore(); confetti(c,a-.10,70,12,v=1500,cy=1200) if a>.1 else None
def groom(c,t,a,d):
    def f(c):
        s_=math.sin(a*11); p=P(eye=.42,px=.4,smirk=0 if env_(t,'mike')>.07 else 1,mouth='talk' if env_(t,'mike')>.07 else 'smirk',m=env_(t,'mike'),brow=24,chain=1,armR=(700+30*s_,300),bendR=-1,handR=lambda c:(rr(c,-70,-26,140,24,8,'#ff7ab0',LN,8),[c.drawLine(-60+q*12,-4,-60+q*12,28,pt(LN,1,StrokeWidth=5)) for q in range(11)]),armL=(300,820),bendL=1,handL=lambda c:(S(c,quad((0,40),(-6,-40),(0,-110)),13,'#2f9e57'),[c.drawCircle(dx,-126+dy,24,pt(LN)) for dx,dy in ((0,0),(18,-14),(20,12),(-14,16),(-14,-12))],[c.drawCircle(dx,-126+dy,16,pt('#e3263e')) for dx,dy in ((0,0),(18,-14),(20,12),(-14,16),(-14,-12))]),over=1); p['hr']=4*s_; lit(c,mike,p,t,520,1650,1.0,False,side=1,warm_=WM,dark='#04182a',a=.32); tagp(c,600,650,.55,-10); star_(c,820,900,seg(a,.6,1.1),1)
    scene(c,'living',f,t,dof=True)
def reads(c,t,a,d):
    def f(c): e=env_(t,'linda'); lp=LP(eye=.5,px=-.1,py=.7,mouth='lips',talk=e if e>.07 else -1,brow=14+20*ez(seg(a,.6,.8)),brow_a=14*ez(seg(a,.6,.8)),blush=.6,armL=(470,860),bendL=1,handL=lambda c:rr(c,-60,-110,120,200,16,'#2b2440',LN,12),armR=(600,820),bendR=1,handR='point',over=1); lp['hr']=5; lit(c,linda,lp,t,500,1660,1.0,False,side=1,warm_=WM,dark='#04182a',a=.32)
    scene(c,'living',f,t,dof=True)
def winner(c,t,a,d):
    def scr_(c): hdr(c); text(c,'WINNER',0,-390,104,'#1f8a3a'); selfie(c,-230,-350,460,460,'glam'); text(c,'BIG MIKE',-10,212,104,'#241a33'); text(c,'@bigmike99',0,290,52,'#8d7a9a'); rr(c,-250,330,500,130,28,'#57e07a',LN,11); text(c,'PAID $50,000',0,416,64,'#ffffff',LN,14); text(c,'pick-up only',0,530,48,'#8d7a9a')
    bgblur(c,'living',1.4,.35,a=a); phone_(c,lerp(1.05,1.24,ez(a/d)),scr_)
def me(c,t,a,d):
    def f(c):
        e=env_(t,'mike'); g=ez(seg(a,.25,.5)); p=P(eye=lerp(.5,.98,g),px=.2*(1-g),smirk=1-g,mouth='talk' if e>.07 else ('smirk' if g<.5 else 'flat'),m=e*.6,brow=lerp(24,34,g),brow_a=-12*g,chain=1,noblink=1,hair=.0,armL=(400,1000),armR=(690,985)); p['hy']=8*g; lit(c,mike,p,t,520,1660,1.02,False,side=1,warm_=WM,dark='#04182a',a=.36); tagp(c,610,lerp(640,652,g),.6,lerp(-10,16,g))
    scene(c,'living',f,t,dof=True,bgz=lerp(1,1.35,ez(a/d))); dark(c,540,820,1050,.6*seg(a,.25,.8),'#04101c')
def flashb(c,t,a,d):     # it was him, every time
    k=int(a/(d/3)); u=a-k*d/3; 
    def f(c):
        ty=math.sin(u*60); q=(dict(x=560,rot=0),dict(x=420,rot=0),dict(x=640,rot=0))[k]; p=P(eye=.6,px=(-.2,.6,-.7)[k],py=.7 if k!=1 else .2,smirk=1,mouth='smirk',brow=26,sweat=1,armL=(470,880),bendL=1,handL=lambda c:(rr(c,-60,-110,120,200,16,'#2b2440',LN,12),rr(c,-46,-94,92,160,8,'#8fe0ff'),text(c,('$500','$5K','$50K')[k],0,0,36,'#1f8a3a')),armR=(560,840+14*ty),bendR=1,handR='point',over=1); sofa(c,560,1640) if k==0 else None; lit(c,mike,p,t,q['x'],1620,.98,k==2,side=1,warm_='#8fe0ff',dark='#04182a',a=.42)
        if k==1: rr(c,-300,1200,1700,900,40,'#e8a23a',LN,18); [c.drawCircle(x,1330,13,pt('#b87418')) for x in range(-100,1200,180)]
        if k==2: [S(c,quad((x,-200),(x+20,700),(x-10,2000)),150,'#a3323a') for x in (60,180)]; [S(c,quad((x,-200),(x+20,700),(x-10,2000)),124,'#e2524f') for x in (60,180)]
    scene(c,'living',f,t,dof=True,cam_=(540,980,1.25+.2*u,(-5,4,-3)[k])); glow(c,540,1100,500,'#6ad0ff',.4); c.drawPaint(pt('#6ad0ff',.10)); k0=1-cl(u/.10); k0>0 and c.drawPaint(pt('#ffffff',.6*k0)); text(c,('BID 1','BID 2','BID 3')[k],540,330,190,'#ffe14a','#050505',46,sh=10)
def norefund(c,t,a,d):
    def f(c):
        e=env_(t,'linda'); g=eo(seg(a,.02,.20)); lp=LP(eye=.5,px=.3,mouth='smile',talk=e if e>.07 else -1,brow=10,blush=.8,shades=1,shy=-230*(1-g),armL=(330,820),bendL=1,handL=lambda c:(c.scale(1.7,1.7),bill(c)),armR=(660,985),bendR=1,handR='fist',over=1); lp['hr']=-5+2*math.sin(a*4); lit(c,linda,lp,t,520,1660,1.02,False,side=1,warm_='#b0ffc0',dark='#04182a',a=.30); star_(c,700,770,seg(a,.20,.6),1.1)
    scene(c,'living',f,t,dof=True,pre=lambda c:rays(c,540,800,'#57e07a',.24,t,16))
def fin3(c,t,a,d):       # pick-up only
    def f(c):
        g=math.exp(-6*a)*abs(math.sin(13*a)); y=1740-90*g; p=P(eye=.55,px=.5 if a<1.2 else -.5,smirk=0,mouth='worry',brow=30,brow_a=-14,armL=(330,860),armR=(730,860),bendL=1,bendR=-1,handL='fist',handR='fist',over=0); z=hexs_([(130,y-470),(300,y-560),(780,y-560),(930,y-470),(780,y-420),(290,y-420)]); F(c,z,'#7a4a24'); S(c,z,15); lit(c,mike,p,t,540,y-20,.92,False,side=-1,warm_='#fff0c0',dark='#1a2a4a',a=.28,feet=False); tagp(c,622,y-20+(330-1365)*.92,.62,-10,'SOLD' if False else '$1')
        rr(c,150,y-430,780,430,6,'#d9a060',LN,17); c.drawRect(skia.Rect.MakeXYWH(160,y-240,760,46),pt('#e9c48a')); z=hexs_([(150,y-430),(40,y-330),(60,y-300),(170,y-400)]); F(c,z,'#c98a4a'); S(c,z,14); z=hexs_([(930,y-430),(1040,y-330),(1020,y-300),(910,y-400)]); F(c,z,'#c98a4a'); S(c,z,14); c.save(); c.translate(540,y-96); c.rotate(-3); rr(c,-330,-72,660,140,12,'#fffaf0',LN,11); text(c,'NO REFUNDS',0,30,92,'#b3122b'); c.restore(); text(c,'NOT FRAGILE',540,y-320,80,'#7a4a24')
        x=lerp(-200,1300,a/d*1.0); lit(c,dog,DG(eye=.6,px=.5 if a<1.1 else -.6,step=a*13,tail=14*math.sin(a*12)),t,x,1880,.46,False,side=-1,a=.28)
    scene(c,'porch',f,t)
    if a>.34: k=bk(cl((a-.34)/.16),1.0); c.save(); c.translate(540,330); c.scale(k,k); text(c,"WHAT'S YOURS",0,-20,126,'#ffffff','#050505',34,sh=9); text(c,'WORTH?',0,124,172,'#57e07a','#050505',42,sh=10); c.restore()
B1=lambda *k:(lambda c,t,a,d:bid(c,t,a,d,*k))
INS_=dict(slap=slap,snap=snap_,post=post_,tagcu=tagcu,used=used,loud=loud,battery=battery,ding=ding,b5=B1(1,5,('Mommy_71','#ff7ab0')),hismom=hismom,b500=B1(5,500,('BigM ...','#4f8fe0')),bidder=bidder,b5k=B1(500,5000,('BigM ...','#4f8fe0')),hot=hot,fifty=fifty,b50k=B1(5000,50000,('BigM ...','#4f8fe0')),gavel=gavel,groom=groom,reads=reads,winner=winner,me=me,flashb=flashb,norefund=norefund,fin3=fin3)
EDL_=[
(0,'slap',(580,930,1.20,-2),(590,900,1.36,0),'s','',1520),
(.84,'snap',V(540,850,1.25,2),V(540,850,1.36,0),'s','whipr',1480),
(1.24,'post',None,None,'s','flash',1640),
(1.96,'tagcu',V(570,740,1.30,-2),V(590,700,1.62,1),'c','cut',1480),
(3.20,'used',(540,1040,1.12,0),(540,1040,1.0,0),'e','whipl',1600),
(4.00,'loud',(540,1040,1.12,0),(540,1040,1.0,0),'e','cut',1600),
(4.78,'battery',(540,960,1.0,-3),(540,950,1.08,0),'s','cut',1620),
(6.52,'ding',None,None,'s','whipr',1640),
(7.92,'b5',None,None,'s','cut',1640),
(9.14,'hismom',V(520,830,1.20,-2),V(520,830,1.38,1),'s','whipl',1480),
(10.42,'b500',None,None,'s','cut',1640),
(11.04,'bidder',(540,980,1.0,0),(560,900,1.20,0),'s','cut',1600),
(11.54,'b5k',None,None,'s','whipr',1640),
(12.72,'hot',V(530,860,1.15,2),V(530,880,1.30,-1),'s','whipl',1500),
(14.40,'b50k',None,None,'s','whipr',1640),
(14.96,'fifty',V(540,850,1.20,0),V(540,850,1.42,-2),'c','cut',1500),
(15.52,'gavel',None,None,'s','zoom',1640),
(16.42,'groom',V(530,850,1.15,-2),V(530,850,1.32,1),'s','whipl',1500),
(18.10,'reads',V(510,860,1.25,2),V(510,860,1.38,0),'s','whipr',1480),
(19.18,'winner',None,None,'s','zoom',1640),
(20.02,'me',V(530,830,1.30,0),V(530,830,1.60,0),'s','cut',1480),
(21.38,'flashb',None,None,'s','flash',1560),
(22.12,'norefund',V(530,860,1.18,-2),V(530,860,1.38,1),'s','whipl',1500),
(23.16,'fin3',(540,1000,1.0,0),(540,990,1.05,0),'s','cut',1560)]
setup(TL,EDL_,INS_,{'sold','husband','online.','one','dollar.','Used.','Loud.','two','minutes.','bids','Five','dollars.','mother.','hundred!','thousand!','hot!','Fifty','Sold!','lucky','lady?','idiot','Big','Mike.','me.','refunds.'},
 shk=dict(loud=lambda t,a:7,slap=lambda t,a:18*max(0,1-abs(a-.32)/.2)**2,flashb=lambda t,a:3),fast=[(.05,.40,5),(4.0,4.78,2),(23.16,23.7,2)],capend={'dollar.':3.16,'minutes.':6.48,'mother.':10.38,'hot!':14.36,'Sold!':16.38,'lady?':18.0,'Mike.':20.0,'me.':21.36,'refunds.':23.12})
if __name__=='__main__': main()
