import json, loyal as Lo
from loyal import *
from rig import dog
HAND=skia.Typeface.MakeFromFile('/home/claude/toonml/diary/hand.ttf')
TL=json.load(open('/home/claude/toonml/diary/tl.json')); D=TL['D']; ENV=TL['env']; LS=TL['lines']; T0=[l['t0'] for l in LS]; T1=[l['t1'] for l in LS]
Lo.TL=TL; Lo.D=D; Lo.CH=Lo.chunks()
Lo.KEY={'secret','diary.','one.','two.','ten.','nothing.','food.','dog.','out.','time.','ran','life.','thirty.','last','worked!','belly!','cried.','page.','fits.','trip?','Honey?'}
def env_(t,who):
    for l in LS:
        if l['t0']<=t<=l['t1']: return ENV[min(int(t*60),len(ENV)-1)] if (l['spk'] or '')==who else 0
    return 0
SHOT=[('find',0),('page1',T0[1]-.08),('cook',T0[3]-.08),('feed',T0[5]-.08),('leave',T0[6]-.08),('night',T0[7]-.08),('run',T0[9]-.08),('last',T0[10]-.08),('page2',T0[11]-.08),('cry',T0[12]-.08),('turn',T0[13]-.08),('page3',T0[14]-.10),('door',T0[15]-.24),('react',T1[15]+.08)]
CUT=[s[1] for s in SHOT]+[D]; C=dict(SHOT); Lo.HOLD[:]=CUT
# ------------------------------------------------------------ light on the cast
def lit(c,fn,p,t,x,y,sc,flip,side=-1,warm_='#ffe2a8',dark='#1a1440',a=.34,wall=0,feet=True):
    """side: -1 light from the left, 1 from the right. Shades the figure itself, so it sits in the room."""
    if wall:
        c.saveLayer(None,skia.Paint(ColorFilter=skia.ColorFilters.Blend(col('#120a22'),skia.BlendMode.kSrcIn),ImageFilter=skia.ImageFilters.Blur(16,16),Alphaf=wall)); put(c,fn,p,t,x-side*88,y-34,sc*1.05,flip); c.restore()
    if feet: shadow(c,x-side*26,y+5,185*sc/.76)
    c.saveLayer(None,None); put(c,fn,p,t,x,y,sc,flip); w=330*sc
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(x+side*w,y-1000*sc),(x-side*w,y-300*sc)],[col(warm_,a*.75),col(warm_,0),col(dark,0),col(dark,a*1.5)],[0,.36,.55,1]),BlendMode=skia.BlendMode.kSrcATop)); c.restore()
def dust(c,t,cc='#fff2c8',n=26,a=.5):
    for q in range(n): x=(q*211+30*math.sin(t*.7+q))%1080; y=(q*157-t*26*(1+q%3))%1920; c.drawCircle(x,y,1.5+q%3*1.3,pt(cc,a*(.4+.6*abs(math.sin(t*1.3+q)))))
def dark(c,cx,cy,r,a=.8,cc='#080a24'): c.drawPaint(skia.Paint(Shader=rad((cx,cy),r,[(cc,0),(cc,a*.45),(cc,a)],[0,.55,1])))
def suitcase(c,x,y,s,tag='',cc='#b5432f',rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); S(c,quad((-46,-300),(-46,-356),(0,-356)),30); S(c,quad((46,-300),(46,-356),(0,-356)),30); S(c,quad((-46,-300),(-46,-356),(0,-356)),14,'#ffd15c'); S(c,quad((46,-300),(46,-356),(0,-356)),14,'#ffd15c')
    for q in (-110,110): c.drawCircle(q,4,20,pt('#050505')); c.drawCircle(q,4,9,pt('#8d99a6'))
    rr(c,-170,-306,340,304,34,cc,'#050505',14)
    for q in (-104,104): rr(c,q-19,-306,38,304,2,'#7d2a1d','#050505',7); rr(c,q-24,-190,48,40,8,'#ffd15c','#050505',7)
    c.drawRoundRect(skia.Rect.MakeXYWH(-150,-288,300,266),24,24,pt('#ffffff',.18,Style=skia.Paint.kStroke_Style,StrokeWidth=5))
    if tag: c.save(); c.translate(0,-120); c.rotate(-6); rr(c,-72,-40,144,74,10,'#fff6de','#050505',8); f=skia.Font(HAND,58); text(c,tag,0,17,58,'#b3122b',tf=HAND); c.restore()
    c.restore()
def book(c,k=1,open_=0):
    """closed diary, drawn upright at a hand"""
    c.save(); c.scale(k,k); c.rotate(-6); rr(c,-104,-150,208,250,14,'#ffffff','#050505',11); rr(c,-112,-158,208,250,14,'#e8437a','#050505',11); c.drawRect(skia.Rect.MakeXYWH(-112,-150,26,234),pt('#a8205a')); heart(c,8,-86,.74); text(c,"LINDA'S",8,-8,40,'#ffffff',tf=HAND); text(c,'DIARY',8,34,44,'#ffffff',tf=HAND); text(c,'KEEP OUT!',8,72,27,'#ffe14a',tf=HAND); c.restore()
# ------------------------------------------------------------ places
def kitchen(c,r):
    grad(c,-200,1300,['#2e7f6e','#62b390','#b8e0b0'])
    for y in range(560,1010,74):
        for x in range(-300,1400,74): rr(c,x+3,y+3,68,68,6,'#f4fff4' if (x//74+y//74)%2 else '#d5f0dd'); 
    for x in (-60,700): 
        rr(c,x,130,440,330,12,'#e88a4a',LN,12)
        for q in (0,1): rr(c,x+18+q*208,150,196,290,8,'#f5a262',LN,8); c.drawCircle(x+190+q*52,310,12,pt('#ffd15c')); c.drawCircle(x+190+q*52,310,12,pt(LN,1,Style=skia.Paint.kStroke_Style,StrokeWidth=5))
    z=skia.Path(); z.moveTo(420,130); z.lineTo(660,130); z.lineTo(720,470); z.lineTo(360,470); z.close(); F(c,z,'#aeb9c4'); S(c,z,12,LN); rr(c,340,455,400,46,8,'#8d99a6',LN,10)
    for i,cc in enumerate(('#e2524f','#ffd15c','#3cb5a0','#4f8fe0')): L(c,810+i*70,560,810+i*70,650+(i%2)*30,12,'#c98a5a',7); c.drawCircle(810+i*70,690+(i%2)*30,26,pt(LN)); c.drawCircle(810+i*70,690+(i%2)*30,19,pt(cc))
    L(c,780,556,1050,556,12,'#aeb9c4',8); rr(c,-300,990,1700,52,8,'#fff4de',LN,11); c.drawRect(skia.Rect.MakeLTRB(-300,1040,1380,1300),pt('#d9743a'))
    for x in range(-260,1400,250): rr(c,x,1066,214,212,10,'#f08c4e',LN,8); L(c,x+80,1100,x+134,1100,12,'#ffd15c',7)
    for x,cc in ((60,'#ff6b6b'),(130,'#ffd15c'),(200,'#7fb2ff')): rr(c,x-30,910,60,80,10,cc,LN,8); rr(c,x-34,896,68,22,8,'#ffffff',LN,7)
    tiles(c,1300,'#f7f0dc','#7fbfa8'); glow(c,540,520,900,'#ffe2a0',.45); vign(c,'#06241e',.55)
def porch(c,r):
    grad(c,-200,1300,['#56b8f2','#a9e0ff','#fff1cf'])
    for x,y,s in ((150,180,1),(820,110,.8)):
        for d in ((0,0,60),(62,14,48),(-60,16,44),(20,-30,40)): c.drawCircle(x+d[0]*s,y+d[1]*s,d[2]*s,pt('#ffffff'))
    c.drawRect(skia.Rect.MakeLTRB(340,-200,1380,1300),pt('#fff0cf')); [c.drawLine(340,y,1380,y,pt('#e0c796',1,StrokeWidth=6)) for y in range(-180,1300,64)]; L(c,340,-200,340,1300,16,'#ffffff',10)
    rr(c,560,420,360,880,8,'#ffffff',LN,12); rr(c,592,452,296,848,6,'#2b1a3a',LN,9); c.drawRect(skia.Rect.MakeXYWH(598,458,284,842),skia.Paint(Shader=lin((598,458),(598,1300),['#ffcf70','#d9743a'])))
    z=skia.Path(); z.moveTo(888,452); z.lineTo(1010,400); z.lineTo(1010,1370); z.lineTo(888,1300); z.close(); F(c,z,'#c23b4a'); S(c,z,12,LN); c.drawCircle(986,900,15,pt('#ffd15c')); c.drawCircle(986,900,15,pt(LN,1,Style=skia.Paint.kStroke_Style,StrokeWidth=7))
    rr(c,500,330,480,60,8,'#e2524f',LN,11); L(c,1130,520,1130,570,8,LN); rr(c,1090,570,80,120,14,'#ffe9a0',LN,9)
    for x in (-150,60,240):
        for d in ((0,0,90),(80,30,70),(-80,30,72)): c.drawCircle(x+d[0],1230+d[1],d[2]+7,pt(LN)); 
        for d in ((0,0,90),(80,30,70),(-80,30,72)): c.drawCircle(x+d[0],1230+d[1],d[2],pt('#3cae62'))
        for q in range(7): c.drawCircle(x-90+q*30,1190+(q*37)%70,10,pt(('#ff7ab0','#ffe14a','#ffffff')[q%3]))
    c.drawRect(skia.Rect.MakeLTRB(-300,1300,1380,2120),skia.Paint(Shader=lin((0,1300),(0,2120),['#7fce6b','#4fa552']))); c.drawLine(-300,1300,1380,1300,pt(LN,1,StrokeWidth=8))
    z=skia.Path(); z.moveTo(560,1300); z.lineTo(920,1300); z.lineTo(1120,2120); z.lineTo(-100,2120); z.close(); F(c,z,'#e6d3b0'); S(c,z,9,LN); [c.drawLine(560-(y-1300)*.80,y,920+(y-1300)*.244,y,pt('#b79a68',1,StrokeWidth=6)) for y in (1380,1490,1640,1840)]
    for q in range(90): x=r.uniform(-300,1380); y=r.uniform(1320,2100); S(c,quad((x,y),(x+4,y-14),(x+10,y-22)),5,'#3d8f45')
    glow(c,150,60,900,'#fff6c0',.4); vign(c,'#103018',.35)
def night_(c,r):
    grad(c,-200,1300,['#131a4a','#24307a','#3c4a9c'])
    for x in range(-300,1400,96): c.drawRect(skia.Rect.MakeXYWH(x,-200,48,1500),pt('#ffffff',.035))
    rr(c,650,240,330,420,14,'#c9d4ff',LN,12); c.save(); c.clipRect(skia.Rect.MakeXYWH(674,264,282,372)); c.drawRect(skia.Rect.MakeXYWH(674,264,282,372),skia.Paint(Shader=lin((674,264),(674,636),['#0b1038','#4a3b9c']))); c.drawCircle(850,370,56,pt('#fff6d8')); [c.drawCircle(674+r.random()*282,264+r.random()*300,r.uniform(1.5,3.5),pt('#ffffff')) for _ in range(26)]; c.restore(); L(c,815,264,815,636,12,'#c9d4ff',8); L(c,674,450,956,450,12,'#c9d4ff',8)
    c.drawRect(skia.Rect.MakeLTRB(-300,1060,1380,1300),pt('#1b2360')); L(c,-300,1060,1380,1060,14,'#6a78d0',9)
    z=skia.Path(); z.moveTo(674,640); z.lineTo(956,640); z.lineTo(700,1900); z.lineTo(60,1900); z.close()
    tiles(c,1300,'#232a5c','#2d3672'); c.drawPath(z,skia.Paint(Shader=lin((800,640),(400,1900),[('#bcd0ff',.34),('#bcd0ff',.02)]),AntiAlias=True)); vign(c,'#04061c',.7)
def parkl(kind):
    W2=3400; s=skia.Surface(W2,2320); c=s.getCanvas(); c.translate(0,200); r=random.Random(5)
    if kind=='pfar':
        for x in range(-200,W2,520): z=skia.Path(); z.moveTo(x-200,1140); z.quadTo(x+130,820-(x%3)*50,x+520,1140); z.close(); F(c,z,'#8fd0a0' if (x//520)%2 else '#a6dcae')
    if kind=='pmid':
        for x in range(60,W2,430):
            L(c,x,900,x,1290,44,'#9c6432',14); cc=('#3cae62','#57c06a','#2f9e57')[(x//430)%3]
            for d in ((0,-40,150),(110,40,108),(-110,40,112),(0,90,120)): c.drawCircle(x+d[0],820+d[1],d[2]+7,pt(LN))
            for d in ((0,-40,150),(110,40,108),(-110,40,112),(0,90,120)): c.drawCircle(x+d[0],820+d[1],d[2],pt(cc))
            for d in ((-40,-90,40),(70,10,30),(-90,30,28)): c.drawCircle(x+d[0],820+d[1],d[2],pt('#ffffff',.16))
        for x in range(280,W2,860): rr(c,x,1150,260,34,8,'#c47a44',LN,9); rr(c,x,1080,260,34,8,'#c47a44',LN,9); [L(c,x+q,1184,x+q,1290,14,'#5a5570',8) for q in (40,220)]
        c.drawRect(skia.Rect.MakeXYWH(0,1290,W2,900),pt('#6cc263')); c.drawLine(0,1290,W2,1290,pt(LN,1,StrokeWidth=9)); c.drawRect(skia.Rect.MakeXYWH(0,1400,W2,260),pt('#eccf9a')); c.drawLine(0,1400,W2,1400,pt(LN,1,StrokeWidth=8)); c.drawLine(0,1660,W2,1660,pt(LN,1,StrokeWidth=8))
        for _ in range(260): x=r.uniform(0,W2); y=r.choice((r.uniform(1310,1390),r.uniform(1690,2000))); S(c,quad((x,y),(x+4,y-14),(x+10,y-22)),5,'#3d8f45')
        for _ in range(120): c.drawCircle(r.uniform(0,W2),r.uniform(1420,1650),r.uniform(3,7),pt('#c9a56a'))
    return s.makeImageSnapshot()
for k,v in dict(kitchen=kitchen,porch=porch,night_=night_).items(): Lo.__dict__[k]=v
def pk(k):
    if k not in Lo.SETS: Lo.SETS[k]=parkl(k)
    return Lo.SETS[k]
# ------------------------------------------------------------ diary page
def hw(c,s,cx,y,size,cc,k,rot=0):
    """handwriting that writes itself, k 0..1"""
    f=skia.Font(HAND,size); w=f.measureText(s); c.save(); c.translate(cx,y); c.rotate(rot); c.clipRect(skia.Rect.MakeLTRB(-w/2-20,-size*1.1,-w/2-10+(w+30)*k,size*.5)); text(c,s,0,0,size,cc,tf=HAND); c.restore()
    return cx-w/2+w*k,y-size*.25
def page(c,t,a,day,fn,z=1,rot=-2,tint=None):
    c.save(); c.drawPaint(pt('#3a1a2c')); c.translate(540+5*math.sin(t*1.7),960+6*math.sin(t*2.1)); c.rotate(rot+.6*math.sin(t*1.3)); c.scale(z,z); c.translate(-540,-960)
    c.drawRect(skia.Rect.MakeXYWH(-120,-120,1330,2170),blur(pt('#000000',.6),30)); rr(c,-90,-60,1230,2060,30,'#e8437a','#050505',14)
    for i in range(5): rr(c,-40+i*4,-10+i*3,1130-i*2,1950,20,'#e9dcc0' if i%2 else '#fff8e6','#a98f68',3)
    c.drawRect(skia.Rect.MakeXYWH(-20,4,1100,1930),skia.Paint(Shader=lin((-20,0),(1080,0),['#d9c7a0','#fffaea','#fff6de','#f0e2c0'],[0,.16,.7,1])))
    for y in range(330,1900,94): c.drawLine(40,y,1070,y,pt('#8fb7e0',.55,StrokeWidth=4))
    c.drawLine(150,10,150,1930,pt('#ff7a8a',.7,StrokeWidth=5)); [c.drawCircle(70,y,24,pt('#3a1a2c')) for y in (260,960,1660)]
    text(c,day,560,220,150,'#b3122b',tf=HAND); day and S(c,cub([(360,262),(480,244),(640,282),(770,254)]),8,'#b3122b'); fn(c); c.restore()
    c.drawPaint(skia.Paint(Shader=rad((620,760),1250,[('#ffdf98',.14),('#1a0a14',0),('#1a0a14',.62)],[0,.45,1])))
def pen(c,x,y): c.save(); c.translate(x,y); c.rotate(28); L(c,0,0,0,-46,14,'#ffd9a0',9); L(c,0,-46,0,-330,36,'#7a35c9',12); L(c,0,-330,0,-360,36,'#ffd15c',12); c.restore()
def doodle(c,x,y,s,p,t=0): c.save(); c.translate(x,y); c.scale(s,s); c.translate(-500,-1365); mike(c,p,t); c.restore()
def titlecard(c,s,a,y=190):
    k=lerp(.6,1,bk(cl(a/.14),2.6)); c.save(); c.translate(540,y); c.rotate(-3); c.scale(k,k); text(c,s,0,50,158,'#ffffff','#7a1fa8',48); c.restore()
STR=lambda i,f: None
# ------------------------------------------------------------ film
def film4(c,t):
    c.clear(skia.ColorBLACK); i=max(k for k in range(len(SHOT)) if t>=CUT[k]-1e-6); name=SHOT[i][0]; a=t-CUT[i]; d=CUT[i+1]-CUT[i]; ob=c; capy=1205; last=False
    if name=='find':
        fl=.92+.08*math.sin(t*23)*math.sin(t*7); jump=bk(seg(a,1.42,1.6),2)
        def f(c):
            gl=ez(seg(a,1.05,1.35)); lx=lerp(178,196,a/d)          # Linda in the dark doorway, only eyes and grin glow
            c.save(); rr(c,40,470,330,840,8,'#0a0c22',LN,14); c.saveLayer(None,skia.Paint(ColorFilter=skia.ColorFilters.Blend(col('#1b2350'),skia.BlendMode.kSrcIn))); put(c,linda,LP(armR=(640,980)),t,lx,1400,.62,False); c.restore()
            for q,ry in ((512,500),(680,496)): c.drawOval(skia.Rect.MakeXYWH(lx+(q-500)*.62-34,1400+(ry-1365)*.62-34*(1 if math.sin(t*2.2)>-.96 else .1),68,68*(1 if math.sin(t*2.2)>-.96 else .1)),pt('#fff6d0')); c.drawCircle(lx+(q-500)*.62+13,1400+(ry-1365)*.62,9,pt('#050505'))
            c.restore()
            mp=P(belly=1,eye=lerp(.5,1,max(gl*.7,jump)),px=.15,py=.35,smirk=1-gl,mouth='smirk' if gl<.5 else 'open',m=.6*jump,brow=30*gl+20*jump,hair=.7*jump,armL=(668,905),handL='fist',armR=(735,845),bendR=1,handR=lambda c:book(c,1.12)); mp['sq']=1+.05*math.sin(cl((a-1.42)/.3)*math.pi); mp['hy']=2*math.sin(a*6)
            lit(c,mike,mp,t,745,1520,.88,True,side=-1,warm_='#ff9ad0',a=.42,wall=.5)
            bx,by=745-(735-500)*.88,1520+(845-1365)*.88; glow(c,bx,by-60,430*fl,'#ff7ac0',.55); glow(c,bx,by-60,200*fl,'#ffe9f4',.35)
            rr(c,-40,1580,300,340,10,'#7c3f26',LN,12); rr(c,-20,1606,260,90,8,'#a65f38',LN,8); c.drawCircle(110,1650,14,pt('#ffd15c'))
        scene(c,'home',560,lerp(1000,1020,a/d),lerp(1.0,1.13,ez(a/d)),lerp(-1.5,1,a/d),f,t); dark(c,560,1050,1000,.86); dust(c,t,'#ffc8e6')
    elif name=='page1':
        def f(c):
            k=seg(a,.72,1.55); x,y=hw(c,'He suspects',560,520,170,'#1f2a6b',cl(k*2)); hw(c,'NOTHING.',560,720,210,'#b3122b',cl(k*2-1)); doodle(c,430,1800,.60,P(belly=1,eye=.05,mouth='smirk'),t); hw(c,'my dummy',810,1420,92,'#1f2a6b',seg(a,1.2,1.7),-8); a>1.6 and S(c,cub([(780,1460),(770,1510),(730,1540),(660,1550)]),8,'#1f2a6b')
            if k<1 or a<.72: pen(c,lerp(230,900,cl(k*2)) if k<.5 else lerp(230,900,k*2-1),500 if k<.5 else 700)
        page(c,t,a,'Day 1',f,lerp(1.0,1.07,ez(a/d))*punch(a,.04),-2); capy=935
    elif name=='cook':
        def f(c):
            st_=a*7; lp=LP(eye=.55+.35*ez(seg(a,1.0,1.2)),px=.15,py=.35*(1-ez(seg(a,1.0,1.2))),mouth='grin' if a>.95 else 'smile',brow_a=26,brow=6,armR=(690+44*math.cos(st_),900+14*math.sin(st_)),bendR=1,handR=lambda c:(L(c,0,-70,0,190,16,'#c98a5a',9)),armL=(392,1000)); lp['hr']=4*math.sin(a*3)
            suitcase(c,1010,1420,.52,'S'); lit(c,linda,lp,t,440,1500,.82,False,side=1,warm_='#a8ff8a',dark='#0a1a3a',a=.5,wall=.45)
            c.save(); c.translate(660,1440); rr(c,-250,70,500,60,10,'#3a3a44','#050505',12); [c.drawPath(cub([(x-22,70),(x-26,30),(x-4,30),(x,-2+8*math.sin(t*19+x)),(x+4,30),(x+26,30),(x+22,70)],True),pt('#5ad1ff')) for x in range(-150,170,60)]
            z=cub([(-220,-150),(-216,0),(-180,56),(-120,60),(-40,62),(40,62),(120,60),(180,56),(216,0),(220,-150)],True); F(c,z,'#4a4f63'); c.drawPath(quad((-180,-110),(-176,0),(-140,30)),pt('#8d96b4',1,Style=skia.Paint.kStroke_Style,StrokeWidth=16,StrokeCap=skia.Paint.kRound_Cap)); S(c,z,14); e=skia.Path(); e.addOval(skia.Rect.MakeXYWH(-228,-196,456,92)); F(c,e,'#6ee05a'); 
            for q in range(6): g=(t*1.2+q*.17)%1; c.drawCircle(-150+q*60,-150,20*math.sin(g*math.pi),pt('#c9ff9a')); c.drawCircle(-150+q*60,-150,20*math.sin(g*math.pi),pt('#2f7d2a',1,Style=skia.Paint.kStroke_Style,StrokeWidth=5))
            S(c,e,14); c.restore()
            for q in range(10): g=(t*.5+q*.1)%1; c.drawCircle(560+(q*53)%240+40*math.sin(g*6+q),lerp(1250,640,g),lerp(26,96,g),blur(pt('#8dff6a',.32*(1-g)),10))
        scene(c,'kitchen',560,lerp(985,1005,a/d),lerp(1.02,1.18,ez(a/d))*punch(a),lerp(2,-2,a/d),f,t,dof=True); glow(c,650,1250,800,'#7dff5a',.32); dark(c,560,900,1250,.62,'#04140c'); titlecard(c,'DAY 2',a)
    elif name=='feed':
        k=ez(seg(a,.35,.75)); sn=ez(seg(a,.75,.95))
        def f(c):
            mp=P(belly=1,eye=.6,px=lerp(-.7,.5,cl(math.sin(a*6)*2)),smirk=0,mouth='flat' if a<.9 else 'smirk',brow=12,armR=(lerp(690,735,k),lerp(900,1000,k)),bendR=1,handR='fist',armL=(400,1000),handL='fist',sweat=.6); mp['smirk']=1 if a>=.9 else 0
            lit(c,mike,mp,t,800,1500,.80,True,side=-1,a=.36,wall=.4)
            px,py=lerp(610,470,k),lerp(1175,1420,k); 
            c.save(); c.translate(px,py); c.drawOval(skia.Rect.MakeXYWH(-128,-26,256,64),pt('#050505')); c.drawOval(skia.Rect.MakeXYWH(-118,-22,236,52),pt('#ffffff')); [c.drawCircle(x,y-20,r_,pt(cc)) for x,y,r_,cc in ((-52,0,32,'#050505'),(0,-10,40,'#050505'),(52,0,32,'#050505'),(-52,0,25,'#57c06a'),(0,-10,33,'#6ee05a'),(52,0,25,'#3cae62'),(16,-20,13,'#e2524f'))]
            for q in (-30,20): c.drawPath(quad((q,-70),(q-16+10*math.sin(t*4+q),-110),(q,-150)),blur(pt('#8dff6a',.8,Style=skia.Paint.kStroke_Style,StrokeWidth=9,StrokeCap=skia.Paint.kRound_Cap),4))
            c.restore()
            dp=dict(eye=lerp(.6,.95,sn),px=.6,py=.5*(1-sn),brow=26*sn,mouth='flat' if sn<.5 else 'yuck',tail=30*math.sin(a*20)*(1-sn),hr=8*(1-sn)-10*sn); lit(c,dog,dp,t,235,1520,.72,False,side=1,a=.3)
        scene(c,'kitchen',540,1155,lerp(1.05,1.14,a/d)*punch(a),0,f,t); warm(c,.7); capy=1440
    elif name=='leave':
        def f(c):
            ph=a*11; x=lerp(560,330,a/d); 
            mp=P(belly=1,eye=.95,px=.5,smirk=0,mouth='open',m=.5,brow=36,armR=(735,820),bendR=1,handR='open',armL=(400,1040),handL='fist'); lit(c,mike,mp,t,800,1390,.60,True,side=-1,a=.25)
            dp=dict(hat=1,step=ph,eye=.3,px=.6,brow=-6,tail=8*math.sin(ph),mouth='flat'); lit(c,dog,dp,t,x,1610-6*abs(math.sin(ph)),.86,True,side=-1,a=.24)
            c.save(); suitcase(c,x+215,1600-10*abs(math.sin(ph)),.55,'','#4f8fe0',5*math.sin(ph)); c.restore(); S(c,quad((x+150,1330),(x+190,1370),(x+214,1404)),14)
        scene(c,'porch',lerp(570,500,a/d),1250,lerp(1.04,1.10,a/d)*punch(a),0,f,t); capy=1500; dust(c,t,'#ffffff',14,.5)
    elif name=='night':
        tp=ez(seg(a,.55,1.05)); 
        def f(c):
            suitcase(c,70,1400,.86,'M')
            z=cub([(330,1330),(330,820),(360,700),(700,700),(1060,700),(1090,820),(1090,1330),(900,1350),(500,1350),(330,1330)],True); F(c,z,'#5a3f8c'); S(c,z,14,LN); rr(c,430,960,560,190,60,'#dfe6ff',LN,12)
            mp=P(belly=.95,pot=1,eye=.98,px=-.85*(1 if a>.35 else math.sin(a*14)),py=.05,smirk=0,mouth='grit',sweat=1,armL=(560,880),handL='fist',armR=(700,880),bendR=1,handR='fist'); mp['hx']=2.5*math.sin(a*50); lit(c,mike,mp,t,735,1590,.84,False,side=1,warm_='#bcd0ff',dark='#05082a',a=.55,feet=False)
            q=cub([(300,1400),(420,1290),(600,1330),(740,1310),(900,1290),(1080,1300),(1140,1400),(1160,1600),(1160,1760),(1120,1820),(760,1850),(420,1850),(290,1820),(260,1760),(260,1600),(300,1400)],True); F(c,q,'#3f5fc4'); S(c,q,14,LN); S(c,quad((300,1420),(720,1350),(1130,1420)),46,LN); S(c,quad((300,1420),(720,1350),(1130,1420)),30,'#dfe6ff')
            lp=LP(eye=.95,px=.7,py=.15,mouth='grin',brow_a=26,armR=(716,760),bendR=1,handR='fist',armL=(400,960)); lp['lean']=14; lp['hr']=8+3*math.sin(a*4); lit(c,linda,lp,t,150,1560,.84,False,side=1,warm_='#9fc0ff',dark='#04061c',a=.42)
            # measuring tape over Mike
            x0,y0=405,1085; x1=lerp(430,1010,tp); c.save(); L(c,x0,y0,x1,1085+24*math.sin(tp*3),34,'#ffe14a',12)
            for u in range(int(x0)+14,int(x1),22): c.drawLine(u,1072,u,1072+(20 if (u//22)%3 else 30),pt('#050505',1,StrokeWidth=4))
            rr(c,x0-46,y0-42,84,84,20,'#e2524f','#050505',11); c.restore()
        scene(c,'night_',lerp(590,560,a/d),lerp(1120,1090,a/d),lerp(1.02,1.16,ez(a/d))*punch(a),lerp(3,-1,a/d),f,t,dof=True); dark(c,520,900,1150,.7,'#03051a'); titlecard(c,'DAY 10',a,170); capy=1470
    elif name=='run':
        c.drawPaint(skia.Paint(Shader=lin((0,0),(0,1300),['#ff9d6a','#ffd59a','#fff3cf']))); c.drawCircle(780,480,120,pt('#fff6c0')); glow(c,780,480,640,'#fff2a0',.8); X=a*900; z=lerp(1.0,1.08,a/d); c.save(); c.translate(540,960); c.scale(z,z); c.translate(-540,-960); c.drawImage(pk('pfar'),-200-X*.12,-200); c.drawImage(pk('pmid'),-240-X,-200)
        b=lerp(.95,.0,ez(seg(a,.25,2.0))); ph=t*17; f1,f2,bo=walk(ph,96); mp=P(belly=b,eye=.95,px=-.7,smirk=0,mouth='open' if math.sin(a*9)>0 else 'grit',m=.9,brow=40,hair=.9,sweat=1,footL=f1,footR=f2,armL=(560+110*math.sin(ph),900),armR=(620-110*math.sin(ph),900),bendL=1,bendR=1,handL='open',handR='open',kicks=1); mp['lean']=15; mp['sq']=1+.03*math.sin(ph*2)
        lit(c,mike,mp,t,622+18*math.sin(a*3),1545-1.6*bo,.78,False,side=1,a=.3)
        for q in range(6): g=(a*2.4+q/6)%1; c.drawCircle(500-240*g,1550-30*g-(q%3)*14,lerp(12,46,g),blur(pt('#e8cf9f',.75*(1-g)),4))
        f1,f2,bo=walk(ph*.9+1,80); lp=LP(eye=.9,px=.6,mouth='grin',brow_a=20,footL=f1,footR=f2,armR=(730,850),bendR=1,handR=lambda c:(rr(c,-56,-34,112,40,18,'#ffffff',LN,9),[c.drawCircle(x,-38,17,pt(cc)) for x,cc in ((-30,'#57c06a'),(0,'#6ee05a'),(30,'#3cae62'))],c.drawCircle(8,-52,9,pt('#e2524f'))),armL=(400,900)); lp['lean']=10; lp['sway']=-46+10*math.sin(ph); lit(c,linda,lp,t,165,1545-1.4*bo,.70,False,side=1,a=.3)
        for q in range(9): y=(q*223)%1500+120; x=1080-((t*2600+q*337)%1500); L(c,x,y,x+190,y,6,'#ffffff')
        c.restore(); titlecard(c,'DAY %d'%int(lerp(11,29,cl(a/d*1.05))),a if a<.2 else .2)
    elif name=='last':
        sh_=2.4*math.sin(a*47)
        def f(c):
            mp=P(eye=.9,px=.0,py=.6,smirk=0,mouth='worry',brow=34,brow_a=-12,sweat=.9,hair=.3,armL=(560,935),handL='fist',armR=(735,905),bendR=1,handR=None,over=0); mp['hx']=sh_; mp['handR']='fist'; lit(c,mike,mp,t,620,1510,.92,True,side=-1,warm_='#ffc070',dark='#0a0820',a=.6,wall=.6)
            # open diary in his hands
            c.save(); c.translate(455+sh_,1190+math.sin(a*39)*2); c.rotate(-7)
            for s_ in (-1,1): z=skia.Path(); z.moveTo(0,-6); z.quadTo(s_*90,-54,s_*196,-22); z.lineTo(s_*196,158); z.quadTo(s_*90,120,0,166); z.close(); F(c,z,'#e8437a'); S(c,z,12); z=skia.Path(); z.moveTo(0,-14); z.quadTo(s_*86,-60,s_*182,-32); z.lineTo(s_*182,138); z.quadTo(s_*86,104,0,148); z.close(); F(c,z,'#fff8e6'); S(c,z,9); [c.drawLine(s_*26,y+8,s_*160,y-10,pt('#8fb7e0',1,StrokeWidth=5)) for y in (10,42,74,106)]
            c.restore()
            c.save(); c.translate(130,1560); c.drawOval(skia.Rect.MakeXYWH(-80,-14,160,44),pt('#050505')); c.drawOval(skia.Rect.MakeXYWH(-70,-10,140,32),pt('#ffc857')); rr(c,-28,-170,56,170,10,'#fff6de','#050505',11); fl=1+.12*math.sin(t*21); z=cub([(0,-176),(-30*fl,-206),(-14,-250*fl),(0,-276*fl),(14,-250*fl),(30*fl,-206),(0,-176)],True); F(c,z,'#ff9d2e'); c.drawOval(skia.Rect.MakeXYWH(-9,-226,18,40),pt('#fff6c0')); S(c,z,8); c.restore(); glow(c,130,1340,700*fl,'#ffb45c',.75)
        scene(c,'home',560,lerp(985,1010,a/d),lerp(1.02,1.30,ez(a/d))*punch(a),lerp(-3,1,a/d),f,t,dof=True); dark(c,420,1100,1000,.88,'#06051a'); dust(c,t,'#ffd9a0'); titlecard(c,'DAY 30',a) if a<1.0 else None; capy=1470
    elif name=='page2':
        def f(c):
            hw(c,'IT WORKED!',560,470,200,'#1f8a3a',seg(a,.05,.5),-2); hw(c,'He finally',560,680,150,'#1f2a6b',seg(a,.62,1.0)); hw(c,'lost the belly!',560,830,160,'#1f2a6b',seg(a,1.0,1.7))
            doodle(c,310,1760,.50,P(belly=1,eye=.05),t); doodle(c,830,1760,.50,P(belly=0,eye=.05,brow=12),t); k=seg(a,1.0,1.35); k>0 and S(c,quad((500,1540),(570,1500),(500+150*k,1540)),14,'#b3122b'); k>.9 and (L(c,650,1540,606,1506,14,'#b3122b'),L(c,650,1540,606,1572,14,'#b3122b')); hw(c,'before',310,1860,76,'#1f2a6b',seg(a,.8,1.1)); hw(c,'after',830,1860,76,'#1f8a3a',seg(a,1.3,1.6))
            for q,(x,y) in enumerate(((190,1200),(930,1190),(560,1330),(980,1480))): k2=bk(seg(a,1.0+q*.12,1.2+q*.12),2); k2>0 and heart(c,x,y,.9*k2)
        page(c,t,a,'Day 30',f,lerp(1.12,1.02,ez(a/d))*punch(a),1.5); capy=1010; warm(c,1)
    elif name=='cry':
        def f(c):
            mp=P(eye=.62,px=0,py=-.35,smirk=0,mouth='talk',m=.55+.25*math.sin(a*14),brow=40,brow_a=22,blush=1,armL=(600,900),handL='fist',armR=(640,900),bendR=1,handR=lambda c:book(c,.9),over=1); mp['hr']=-7+3*math.sin(a*9); mp['sq']=1+.025*math.sin(a*18); lit(c,mike,mp,t,560,1500,.92,True,side=-1,warm_='#ffd9a0',a=.3,wall=.3)
            for s_,x0,y0 in ((-1,425,850),(1,745,850)):
                for q in range(9):
                    g=(a*2.2+q/9)%1; x=x0+s_*(250+34*(q%3))*g; y=y0-(150+40*(q%2))*math.sin(g*2.4)+400*g*g; r_=14+5*(q%3); c.drawCircle(x,y,r_+5,pt('#050505')); c.drawCircle(x,y,r_,pt('#8fd6f5')); c.drawCircle(x-r_*.3,y-r_*.3,r_*.28,pt('#ffffff'))
        scene(c,'home',555,990,lerp(1.26,1.40,ez(a/d))*punch(a,.1),lerp(2,-2,a/d),f,t,dof=True,pre=lambda c:rays(c,540,760,'#ffe9a0',.22,t)); warm(c,1.6)
        for q in range(6): g=(a*.9+q*.17)%1; heart(c,(90,985,190,900,70,1010)[q]+18*math.sin(g*7+q),lerp(1200,300,g),lerp(.7,1.5,g),min(1,3*(1-g)))
    elif name=='turn':
        k=ez(seg(a,.70,1.45))
        def f(c):
            hw(c,'IT WORKED!',560,470,200,'#1f8a3a',1,-2); hw(c,'He finally',560,680,150,'#1f2a6b',1); hw(c,'lost the belly!',560,830,160,'#1f2a6b',1); doodle(c,310,1760,.50,P(belly=1,eye=.05),t); doodle(c,830,1760,.50,P(belly=0,eye=.05,brow=12),t); hw(c,'turn over...',740,1880,120,'#b3122b',seg(a,.10,.5),-3)
        page(c,t,a,'Day 30',f,1.0+.02*a,1.5); capy=1010
        if k>0:   # the page folds over from the right
            x=lerp(1200,-420,k); c.save(); c.clipRect(skia.Rect.MakeLTRB(x,-10,1300,1930)); c.drawPaint(pt('#fff3da')); [c.drawLine(x,y,1100,y,pt('#8fb7e0',.45,StrokeWidth=4)) for y in range(330,1900,94)]; c.restore()
            z=skia.Path(); w_=300*math.sin(k*math.pi); z.moveTo(x,-20); z.quadTo(x-w_*1.1,900,x-w_*.2,1950); z.lineTo(x+60,1950); z.lineTo(x+60,-20); z.close(); c.drawPath(z.makeOffset(-26,20) if hasattr(z,'makeOffset') else z,blur(pt('#000000',.45),24)); c.drawPath(z,skia.Paint(Shader=lin((x-w_,0),(x+60,0),['#d8c49a','#fff8e6','#cdb88a']),AntiAlias=True)); S(c,z,7,'#8a7550')
            hx=x-w_*.55; S(c,quad((hx,1330),(hx+160,1560),(hx+420,1980)),40); c.drawCircle(hx,1330,40,pt('#050505')); L(c,hx-10,1330,hx-66,1290,24,'#050505')
        dark(c,540,900,1200,.30+.4*seg(a,.4,1.5),'#0a0418')
    elif name=='page3':
        z=lerp(1.02,1.22,ez(a/d))
        def f(c):
            hw(c,'Now...',560,480,170,'#1f2a6b',seg(a,.04,.22)); hw(c,'he FITS.',560,730,250,'#b3122b',seg(a,.24,.58),-2)
            suitcase(c,560,1810,2.0,'',"#c9b48a"); c.save(); c.translate(560,1640); c.scale(.40,.40); c.rotate(0); c.translate(-560,-640); mike(c,P(eye=.95,px=0,smirk=0,mouth='worry',brow=30),0) if False else None; c.restore()
            c.save(); c.clipRect(skia.Rect.MakeXYWH(250,1230,620,560)); c.translate(560,1590); c.rotate(-24); c.scale(.62,.62); c.translate(-540,-480); hp=cub(HEAD_PLAIN,True); F(c,hp,'#fff8e6'); S(c,hp,16,'#1f2a6b'); [c.drawLine(x-34,y-34,x+34,y+34,pt('#1f2a6b',1,StrokeWidth=15)) or c.drawLine(x-34,y+34,x+34,y-34,pt('#1f2a6b',1,StrokeWidth=15)) for x,y in ((505,460),(680,455))]; S(c,quad((500,700),(590,660),(690,700)),15,'#1f2a6b'); c.restore()
        page(c,t,a,'',f,z*punch(a,.16),lerp(-3,2,a/d)); alarm_soft(c,t,.55); dark(c,540,900,1150,.62,'#2a0008'); capy=1010
        a<.07 and c.drawPaint(pt('#ffffff',.9*(1-a/.07)))
    elif name=='door':
        e=env_(t,'linda'); o=ez(seg(a,.0,.3)); fl_=.75+.25*(math.sin(t*31)>.2)
        def f(c):
            rr(c,170,420,740,900,10,'#1a1026',LN,14); c.drawRect(skia.Rect.MakeXYWH(190,440,700,870),skia.Paint(Shader=lin((190,440),(190,1310),['#5a1f3f','#e0563f'])))
            z=skia.Path(); z.moveTo(190,1320); z.lineTo(890,1320); z.lineTo(1200,2100); z.lineTo(-120,2100); z.close(); c.drawPath(z,skia.Paint(Shader=lin((0,1320),(0,2050),[('#ff7a4a',.55),('#ff7a4a',0)]),AntiAlias=True))
            sx=lerp(1300,770,bk(seg(a,.75,1.1),1.2)); lp=LP(eye=.95*blink(a,[.30,1.55]),px=.1,talk=e if e>.06 else -1,mouth='grin',brow=20,brow_a=18*ez(seg(a,1.2,1.4)),blush=.8,armL=(392,1000),armR=(716,900) if a>.9 else (640,980),bendR=1,handR='fist'); lp['hr']=lerp(0,11,ez(seg(a,.35,1.0))); lp['sway']=8*math.sin(a*4); lit(c,linda,lp,t,400,1500,.86,False,side=1,warm_='#ff9a6a',dark='#14061e',a=.55)
            suitcase(c,sx,1590,1.30,'MIKE','#b5432f',4*math.sin(cl((a-1.08)/.25)*math.pi))
        scene(c,'home',555,lerp(1000,1015,a/d),lerp(1.02,1.24,ez(a/d))*punch(a),lerp(-2,2,a/d),f,t,dof=True); dark(c,540,960,1100,.80,'#0c0212')
        if .20<a<.32: c.drawPaint(pt('#ffffff',.18))
    else:
        last=True
        def f(c):
            mp=P(eye=1,px=0,py=0,smirk=0,mouth='grit' if a>.35 else 'flat',brow=46,hair=1,sweat=1,armL=(330,900),handL='open',bendL=1,armR=(690,900),bendR=1,handR='open'); mp['hx']=4*math.sin(a*58); lit(c,mike,mp,t,540,1500,.92,True,side=-1,warm_='#ff8a5a',dark='#0a0418',a=.6,wall=.5)
        scene(c,'home',540,985,lerp(1.30,1.62,ez(a/d))*punch(a,.12),lerp(2,-3,a/d),f,t,dof=True); dark(c,540,850,1000,.75,'#0c0212')
        # shadow of her hand and the suitcase falls over him
        g=ez(seg(a,.1,.9)); c.drawPaint(skia.Paint(Shader=lin((1080,0),(lerp(1080,300,g),0),[('#050208',.75),('#050208',0)])))
        k=bk(cl((a-.22)/.16),2.4); 
        if a>.22: c.save(); c.translate(540,1215); c.scale(k,k); text(c,'WOULD YOU',0,-22,128,'#ffffff','#050505',32,sh=9); text(c,'GO?',0,140,180,'#ffe14a','#050505',42,sh=10); c.restore()
    CAPY[0]=capy
    if not last: Lo.captions(c,t)
def rays(c,cx,cy,cc,al,t,n=12):
    for q in range(n):
        an=q*2*math.pi/n+t*.35; z=skia.Path(); z.moveTo(cx,cy); z.lineTo(cx+2200*math.cos(an),cy+2200*math.sin(an)); z.lineTo(cx+2200*math.cos(an+math.pi/n),cy+2200*math.sin(an+math.pi/n)); z.close(); c.drawPath(z,skia.Paint(Color=col(cc,al),BlendMode=skia.BlendMode.kScreen,AntiAlias=True))
def one(t): s=skia.Surface(W,H); film4(s.getCanvas(),t); return s.toarray(colorType=skia.kRGB_888x_ColorType)[:,:,:3].copy()
def fast(t): return C['run']<=t<C['last'] or C['turn']+.65<t<C['turn']+1.5 or C['door']+.7<t<C['door']+1.15
def ren(t):
    if not fast(t): return one(t)
    nx=min([v for v in CUT if v>t+1e-6]); acc=sum(one(min(t+q/3/FPS*.6,nx-.002)).astype(np.uint16) for q in range(3)); return (acc//3).astype(np.uint8)
def run4(a,b,out):
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','15','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',out],stdin=subprocess.PIPE)
    for f in range(a,b): p.stdin.write(np.ascontiguousarray(ren(f/FPS)).tobytes())
    p.stdin.close(); p.wait()
if __name__=='__main__':
    import cv2; ts=[]
    for x in sys.argv[1].split(','):
        if ':' in x: n,f=x.split(':'); k=[s[0] for s in SHOT].index(n); ts.append(CUT[k]+float(f)*(CUT[k+1]-CUT[k]))
        else: ts.append(float(x))
    ims=[cv2.resize(one(t)[:,:,::-1],(540,960),interpolation=cv2.INTER_AREA) for t in ts]
    while len(ims)%5: ims.append(np.zeros_like(ims[0]))
    cv2.imwrite(sys.argv[2],np.vstack([np.hstack(ims[i:i+5]) for i in range(0,len(ims),5)]))
