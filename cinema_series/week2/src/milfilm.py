"""Mother-in-Law"""
import json
from am3film import *
import am3film as Y3, fake as FK
TL=json.load(open('/home/claude/toonml/mil/tl.json')); D=TL['D']
def _h_vin(c,t):
    z=cub([(316,410),(268,300),(300,160),(430,110),(560,20),(800,40),(816,190),(820,260),(800,330),(780,390),(770,330),(740,280),(690,270),(600,262),(480,250),(390,290),(352,390),(346,430),(330,440),(316,410)][:19],False); z.close(); F(c,z,'#f1eee6'); S(c,z,13)
    for q in ((360,240,500,110,720,110),(390,280,520,180,760,190)): S(c,quad(q[:2],q[2:4],q[4:]),9,'#b9b3c4')
def _f_vin(c,t,p):
    z=cub([(500,664),(540,636),(590,648),(604,658),(620,648),(670,636),(708,660),(680,676),(640,676),(604,668),(570,676),(530,678),(500,664)],True); F(c,z,'#f1eee6'); S(c,z,8); z=cub([(560,760),(570,740),(640,740),(650,760),(640,800),(620,822),(604,822),(588,822),(570,800),(560,760)],True); F(c,z,'#f1eee6'); S(c,z,8)
VIN=dict(skin='#d9a074',suit='#f3efe2',suitD='#d6cdb4',shirt='#ff7ab0',tie=None,hairs=_h_vin,face=_f_vin,flower=1)
SUIT=dict(suit='#2b2f3e',suitD='#191c27',tie='#b3122b',flower=1)
def pV(t,**k):
    e=env_(t,'boss'); q=dict(guy=VIN,eye=.5,px=.4,smirk=0 if e>.07 else 1,mouth='talk' if e>.07 else 'smirk',m=e,brow=10,armL=(400,1010),armR=(690,985),bendR=1,handR='fist',chain=0); return P(**{**q,**k})
def pO(t,**k):
    e=env_(t,'mom'); q=dict(eye=.5,px=.3,mouth='lips',talk=e if e>.07 else -1,brow=8,brow_a=10,pearls=2,armL=(400,1000),armR=(660,985),bendR=1,handR='fist',blush=.4); return LP(**{**q,**k})
def bill(c,k=1): [ (c.save(),c.rotate(-10+q*7),rr(c,-70+q*5,-46-q*7,140,70,8,'#5ec46d',LN,9),c.drawOval(skia.Rect.MakeXYWH(-22+q*5,-32-q*7,44,42),pt('#d9f7c8')),text(c,'$',q*5,4-q*7,40,'#1f7a38'),c.restore()) for q in range(5)]
def grandroom(c,r): living(c,r)
def club(c,r):
    grad(c,-200,1300,['#2a0f4a','#5b1f7a','#a82c7a']); [c.drawCircle(r.uniform(-250,1330),r.uniform(-150,1200),r.uniform(20,60),pt(r.choice(('#ff7ab0','#ffe14a','#6ad0ff','#b05ce0')),r.uniform(.12,.4))) for q in range(46)]
    c.drawLine(540,-200,540,120,pt(LN,1,StrokeWidth=12)); c.save(); c.translate(540,250); c.drawCircle(0,0,150,pt(LN)); c.save(); q=skia.Path(); q.addCircle(0,0,138); c.clipPath(q,skia.ClipOp.kIntersect,True); [c.drawRect(skia.Rect.MakeXYWH(-150+i*34,-150+j*34,30,30),pt(r.choice(('#ffffff','#c9e6ff','#ffb0e0','#fff0a0','#9a8ac9')))) for i in range(9) for j in range(9)]; c.restore(); c.restore(); glow(c,540,250,620,'#ffd0ff',.6)
    for y in range(6):
        for x in range(9): y0=1300+y*y*22+y*30; y1=1300+(y+1)**2*22+(y+1)*30; k0,k1=1+y*.35,1+(y+1)*.35; z=hexs_([(540+(x-4.5)*190*k0,y0),(540+(x-3.5)*190*k0,y0),(540+(x-3.5)*190*k1,y1),(540+(x-4.5)*190*k1,y1)]); F(c,z,('#ff7ab0','#ffe14a','#6ad0ff','#b05ce0')[(x+y*3)%4]); S(c,z,9)
    vign(c,'#12041c',.5)
for f_ in (club,): setattr(Lo,f_.__name__,f_)
def lamp_(c,a=.5): glow(c,540,260,1100,'#ffb45c',a)
def deal(c,t,a,d):       # under the table
    def f(c):
        lit(c,mike,pV(t,px=.55,eye=.32,brow=2,armR=(706,985)),t,250,1700,.92,False,side=1,warm_='#ffb45c',dark='#0a0420',a=.46); g=ez(seg(a,.0,.34)); p=P(eye=.55,px=-.1,py=0,smirk=1,mouth='smirk',brow=14,armR=(lerp(700,800,g),lerp(980,800,g)),bendR=-1,handR=lambda c:(c.scale(1.6,1.6),bill(c)),over=0); p['hr']=-5*g; lit(c,mike,p,t,800,1720,.96,True,side=-1,warm_='#ffb45c',dark='#0a0420',a=.42)
    scene(c,'bar',f,t,dof=True); lamp_(c,.4); dark(c,540,900,1050,.7,'#07031a')
def count(c,t,a,d):
    def f(c):
        w=math.sin(a*34); p=pV(t,px=-.1,py=.6,eye=.55,smirk=1,mouth='smirk',brow=20+6*w,armL=(480,880),bendL=1,armR=(640+14*w,870),bendR=1,handR=lambda c:(c.scale(1.7,1.7),bill(c)),over=1); lit(c,mike,p,t,520,1640,1.0,False,side=1,warm_='#ffb45c',dark='#0a0420',a=.44)
        for q in range(4): u=(a*2.6+q/4)%1; c.save(); c.translate(690+70*u,1150-190*math.sin(u*3.1)); c.rotate(-60+160*u); rr(c,-60,-30,120,60,8,'#5ec46d',LN,8); text(c,'$',0,15,38,'#1f7a38'); c.restore()
    scene(c,'bar',f,t,dof=True); lamp_(c,.4); dark(c,540,860,1050,.6,'#07031a')
def photo_(c,t,a,d):    # the target
    im,b,r=Lo.st('bar'); c.save(); cam(c,540,900,1.4+.1*a,0); c.drawImageRect(b,r,LQ); c.restore(); c.drawPaint(pt('#07031a',.6)); fl=max(0,1-abs(a-.42)/.10)+.7*max(0,1-abs(a-.60)/.05); z=lerp(1.25,1.42,ez(a/d)); k=eo(seg(a,0,.16)); c.save(); c.translate(540+4*math.sin(a*40)*(fl>0),lerp(1900,790,k)); c.rotate(lerp(20,-5,k)); c.scale(z,z); c.drawRect(skia.Rect.MakeXYWH(-250,-300,520,640),blur(pt('#000000',.6),16)); rr(c,-260,-320,520,640,10,'#fffdf6',LN,14); c.save(); c.clipRect(skia.Rect.MakeLTRB(-220,-280,220,190)); c.drawPaint(skia.Paint(Shader=rad((0,-20),380,['#ff5a3a','#8a1022','#24040c']))); [heart(c,0,0,.01,0)]
    for s_ in (-1,1): z_=cub([(s_*96,-150),(s_*120,-250),(s_*190,-240),(s_*176,-290),(s_*230,-190),(s_*170,-130),(s_*110,-120)],False); z_.close(); F(c,z_,'#2a0a10'); S(c,z_,9)
    c.save(); c.translate(0,440); c.scale(.62,.62); c.translate(-540,-1365); mom(c,pO(t,eye=.8,px=0,mouth='grin',brow=-6,brow_a=34,armL=(300,780),armR=(780,780),handL='open',handR='open',bendL=1,bendR=-1,over=1),t); c.restore(); c.restore(); S(c,skia.Path().addRect(skia.Rect.MakeLTRB(-220,-280,220,190)),11); text(c,'MOM',0,284,96,'#b3122b',tf=HAND_); c.restore(); fl>0 and c.drawPaint(pt('#dfe8ff',.75*min(1,fl)))
def gulp(c,t,a,d):
    def f(c): g=ez(seg(a,.05,.2)); p=pV(t,px=-.1,py=.5,eye=lerp(.5,1,g),smirk=1-g,mouth='worry',brow=lerp(10,50,g),sweat=g,armR=(690,900),noblink=1); lit(c,mike,p,t,520,1640,1.02,False,side=1,warm_='#ffb45c',dark='#0a0420',a=.44)
    scene(c,'bar',f,t,dof=True); lamp_(c,.4)
def stool(c,t,a,d):      # the footrest is Mike
    def f(c):
        rr(c,470,980,520,560,90,'#e8a23a',LN,17); rr(c,440,1240,130,330,56,'#f4b750',LN,16); w=math.sin(a*8)
        lit(c,mom,pO(t,eye=.42,px=-.6,mouth='smile',brow=6,armR=(740,820+10*w),bendR=-1,handR=lambda c:(rr(c,-22,-96,44,112,10,'#2b2440',LN,10),c.drawCircle(0,-72,9,pt('#ff3b4e'))),armL=(420,900),footL=(140,1130),footR=(190,1190),over=1),t,740,1500,.80,False,side=-1,warm_='#8fe0ff',dark='#04182a',a=.34,feet=False); rr(c,900,1240,130,330,56,'#f4b750',LN,16)
        c.save(); c.translate(230,1600); c.rotate(-84); p=P(eye=.7,px=0,py=-.5,smirk=0,mouth='worry',brow=30,brow_a=-16,armL=(330,760),armR=(760,800),bendL=1,bendR=-1,footL=(300,1250),footR=(700,1260)); c.restore()
        # on hands and knees
        S(c,quad((250,1360),(236,1480),(230,1640)),22); S(c,quad((480,1370),(500,1500),(470,1640)),22); S(c,quad((280,1370),(290,1500),(300,1640)),22); S(c,quad((450,1370),(440,1500),(410,1640)),22); z=cub([(190,1330),(230,1260),(420,1250),(500,1290),(540,1330),(530,1400),(480,1410),(400,1420),(300,1420),(220,1410),(180,1390),(178,1360),(190,1330)],True); F(c,z,'#e1d5ad'); S(c,z,15); z=cub([(400,1254),(470,1262),(520,1290),(540,1340),(540,1380),(520,1406),(480,1412),(440,1416),(410,1418),(400,1420),(384,1360),(390,1300),(400,1254)],True); F(c,z,'#6189b3'); S(c,z,11)
        c.save(); c.translate(168,1500+4*math.sin(a*9)); c.scale(.62,.62); c.translate(-500,-760); q=P(eye=.6,px=.3,py=.1,smirk=0,mouth='worry',brow=30,brow_a=-16,armL=(470,840),armR=(520,840)); 
        c.save(); c.clipRect(skia.Rect.MakeLTRB(200,-50,900,790)); mike(c,q,t); c.restore(); c.restore()
        S(c,quad((560,1240),(500,1190),(420,1240)),20); S(c,quad((560,1280),(470,1220),(330,1250)),20)
    scene(c,'living',f,t); tvlight(c,t,.7)
def three(c,t,a,d):      # overhead: guess who is in the middle
    def f(c):
        sn=math.sin(t*2.6); lit(c,linda,LP(eye=0,mouth='lips',brow=6,hr=-10,armL=(420,980),armR=(640,980)),t,190,1540,.74,False,side=1,warm_='#bcd0ff',dark=SL,a=.34,feet=False); lit(c,mike,P(eye=1,px=-.2,smirk=0,mouth='worry',brow=44,hr=8,armL=(420,980),armR=(640,980),noblink=1),t,900,1530,.74,True,side=1,warm_='#bcd0ff',dark=SL,a=.36,feet=False)
        lit(c,mom,pO(t,eye=0,mouth='open',brow=0,brow_a=0,hr=4*sn,armL=(250,760),armR=(800,760),handL='open',handR='open',bendL=1,bendR=-1,over=1),t,540,1500,.92,False,side=1,warm_='#bcd0ff',dark=SL,a=.32,feet=False); quilt(c,40,1040,1080,0,-30)
        for q in range(4): u=(t*.6+q/4)%1; c.save(); c.translate(600+110*u,470-330*u); c.rotate(-10+20*u); u<.92 and text(c,'Z',0,0,80+110*u,'#ffffff',LN,18); c.restore()
    scene(c,'bedtop',f,t); lamp3(c,t)
def table(c,y=1330):
    c.drawOval(skia.Rect.MakeXYWH(190,y+440,700,90),blur(pt('#1b0a18',.6),16)); z=cub([(170,y),(150,y+160),(210,y+360),(230,y+470),(420,y+500),(660,y+500),(850,y+470),(870,y+360),(930,y+160),(910,y)],False); z.close(); F(c,z,'#ffffff'); S(c,z,15); [S(c,quad((x,y+40),(x+(x-540)*.1,y+250),(x+(x-540)*.06,y+470)),6,'#d6cfe0') for x in (260,380,540,700,820)]; c.drawOval(skia.Rect.MakeXYWH(150,y-64,780,130),pt(LN)); c.drawOval(skia.Rect.MakeXYWH(164,y-54,752,108),pt('#fffaf0'))
    L(c,540,y-10,540,y-140,20,'#ffd15c',10); glow(c,540,y-190,200,'#ffb45c',.8); c.drawOval(skia.Rect.MakeXYWH(526,y-200,28,60),pt('#ff9d2e'))
def spag(c,x,y,s=1): c.save(); c.translate(x,y); c.scale(s,s); c.drawOval(skia.Rect.MakeXYWH(-110,-20,220,52),pt(LN)); c.drawOval(skia.Rect.MakeXYWH(-98,-14,196,38),pt('#e6f4ff')); [S(c,cub([(-70+q*24,0),(-100+q*30,-70),(60-q*26,-80),(70-q*22,-4)]),13,LN) for q in range(6)]; [S(c,cub([(-70+q*24,0),(-100+q*30,-70),(60-q*26,-80),(70-q*22,-4)]),6,'#ffd98a') for q in range(6)]; c.drawCircle(-14,-62,24,pt(LN)); c.drawCircle(-14,-62,16,pt('#a3323a')); c.drawCircle(28,-54,22,pt(LN)); c.drawCircle(28,-54,14,pt('#a3323a')); c.restore()
def date1(c,t,a,d):
    def f(c):
        w=math.sin(a*19); lit(c,mike,pV(t,eye=.9,px=.6,smirk=0,mouth='worry',brow=34,sweat=1,hr=-6),t,230,1660,.84,False,side=1,warm_='#ffd28a',dark='#2a0a1a',a=.36); lit(c,mom,pO(t,eye=.8,px=-.6,mouth='talk',talk=.5+.5*abs(w),brow=-2,brow_a=28,armL=(330,700+40*w),bendL=1,handL='point',over=1,hr=5*w),t,830,1660,.84,False,side=-1,warm_='#ffd28a',dark='#2a0a1a',a=.32); table(c); spag(c,370,1320); spag(c,720,1320)
        for q in range(3): u=(a*1.6+q/3)%1; c.save(); c.translate(690-330*u,700+(q%3)*120-40*math.sin(u*3)); text(c,('BLAH','NO!','BLAH','WRONG','BLAH')[q],0,0,48+26*u,'#ffffff',LN,16); c.restore()
    scene(c,'cafe',f,t,dof=True)
def survived(c,t,a,d):
    def f(c):
        p=pV(t,eye=.95 if math.sin(a*31)>-.4 else .55,px=.0,smirk=0,mouth='flat',brow=20,hr=-7,noblink=1); lit(c,mike,p,t,520,1660,1.02,False,side=1,warm_='#ffd28a',dark='#2a0a1a',a=.36)
        z=cub([(330,650),(300,560),(400,500),(550,490),(720,490),(800,560),(780,640),(740,700),(700,650),(660,690),(620,640),(570,690),(520,640),(470,690),(430,640),(380,690),(330,650)][:16],False); z.close(); F(c,z,'#ffd98a'); S(c,z,12); [S(c,cub([(350+q*52,600),(330+q*52,540),(420+q*46,520),(400+q*50,600)]),7,'#b8863a') for q in range(8)]; c.drawCircle(560,500,46,pt(LN)); c.drawCircle(560,500,36,pt('#a3323a')); [ (S(c,cub([(x,650),(x-10,700),(x+12,740),(x,790+8*math.sin(a*6+x))]),17,LN),S(c,cub([(x,650),(x-10,700),(x+12,740),(x,790+8*math.sin(a*6+x))]),9,'#ffd98a')) for x in (350,742)]
        c.save(); c.translate(720,1090); c.rotate(20); L(c,0,0,0,-150,12,'#c9d3dd',9); [L(c,x,-150,x,-210,7,'#c9d3dd',7) for x in (-18,0,18)]; c.restore()
    scene(c,'cafe',f,t,dof=True)
def date2_(c,t,a,d):     # they can dance
    def f(c):
        w=math.sin(a*7.5); dp=ez(seg(a,.35,.6)); c.save(); c.translate(0,-12*abs(w)); 
        c.save(); c.translate(640,1600); c.rotate(17*dp); lit(c,mom,pO(t,eye=.4,px=-.5,mouth='smile',brow=16,brow_a=0,blush=1,armL=(300,720),bendL=1,handL='open',armR=(740,640),bendR=-1,handR='open',footL=(440,1362),footR=(640,1300),over=1),t,0,0,.80,False,side=-1,warm_='#ffd0ff',dark='#12041c',a=.36,feet=False); c.restore()
        p=pV(t,eye=.45,px=.6,smirk=1,mouth='smirk',brow=20,hr=10*dp+4*w,armR=(790,860),bendR=-1,handR='open',armL=(280,640),bendL=1,handL='open',over=0); p['lean']=9*dp; lit(c,mike,p,t,275,1650,.86,False,side=1,warm_='#ffd0ff',dark='#12041c',a=.36); rx,ry=330+(600-500)*.92+18,1640+(700-1365)*.92; c.restore()
        c.save(); c.translate(-80+20*dp,40); S(c,quad((lerp(430,470,dp),1010),(530,1000),(600,1030)),12,'#2f9e57'); [c.drawCircle(608+dx,1024+dy,17,pt(LN)) for dx,dy in ((0,0),(12,-14),(18,6),(-2,16),(-8,-12))]; [c.drawCircle(608+dx,1024+dy,11,pt('#e3263e')) for dx,dy in ((0,0),(12,-14),(18,6),(-2,16),(-8,-12))]; c.restore()
    scene(c,'club',f,t); [c.drawPath(hexs_([(540,250),(540+1900*math.cos(an),250+1900*math.sin(an)),(540+1900*math.cos(an+.14),250+1900*math.sin(an+.14))]),skia.Paint(Color=col(cc,.20),BlendMode=skia.BlendMode.kScreen,AntiAlias=True)) for an,cc in ((.4+.5*math.sin(t*1.3),'#ffe14a'),(1.2+.5*math.sin(t*1.7),'#6ad0ff'),(2.1+.5*math.sin(t*1.1),'#ff7ab0'))]
def smiled(c,t,a,d):
    def f(c): g=ez(seg(a,.12,.3)); p=pV(t,eye=lerp(.6,.4,g),px=.5,smirk=g,mouth='smirk' if g>.4 else 'flat',brow=lerp(6,22,g),blush=g); p['hr']=-5*g; lit(c,mike,p,t,500,1660,1.02,False,side=1,warm_='#ffd0ff',dark='#12041c',a=.36); star_(c,770,960,seg(a,.32,.8),1.1)
    scene(c,'club',f,t,dof=True); [heart(c,(110,960,60,1010)[q]+20*math.sin(a*5+q),lerp(1500,200,(a*.7+q*.25)%1),lerp(.7,1.6,(a*.7+q*.25)%1),min(1,3*(1-(a*.7+q*.25)%1))) for q in range(4)]
def box_(c,t,a,d):       # the ring
    im,b,r=Lo.st('club'); c.save(); cam(c,540,900,1.4,0); c.drawImageRect(b,r,LQ); c.restore(); c.drawPaint(pt('#12041c',.35)); op=eo(seg(a,.14,.34)); z=lerp(1.25,1.45,ez(a/d)); c.save(); c.translate(540,900); c.scale(z,z); glow(c,0,-60,620,'#ffe9a0',.8*op); S(c,quad((330,760),(260,360),(110,130)),96); S(c,quad((330,760),(260,360),(110,130)),70,'#d9a074'); [ (S(c,quad((120,40+q*44),(40,28+q*44),(-60,44+q*42)),44),S(c,quad((120,40+q*44),(40,28+q*44),(-60,44+q*42)),25,'#d9a074')) for q in range(3)]
    rr(c,-190,-20,380,170,26,'#7d0f3a',LN,16); rr(c,-150,-46,300,60,20,'#fff6de',LN,12); 
    if op>.3: rays(c,0,-150,'#fff6c0',.30*op,t,14); c.drawOval(skia.Rect.MakeXYWH(-64,-160,128,128),pt(LN,1,Style=skia.Paint.kStroke_Style,StrokeWidth=34)); c.drawOval(skia.Rect.MakeXYWH(-64,-160,128,128),pt('#ffc21f',1,Style=skia.Paint.kStroke_Style,StrokeWidth=19)); zz=hexs_([(-46,-160),(46,-160),(72,-198),(0,-270),(-72,-198)]); F(c,zz,'#c9f2ff'); S(c,zz,11); S(c,quad((-40,-196),(0,-186),(40,-196)),6,'#6fb8d8')
    c.save(); c.translate(0,-30); c.scale(1,lerp(1,-1.0,op)) if False else c.scale(1,1); h_=lerp(0,250,op); rr(c,-190,-30-h_-lerp(0,60,op),380,max(40,lerp(120,150,op)),26,'#a3123f',LN,16); c.restore(); c.restore(); op>.6 and [star_(c,x,y,(a*2+q*.3)%1,1.0) for q,(x,y) in enumerate(((300,560),(800,600),(700,380)))]
def veil_(c,x,y,sc,t):   # bride's veil behind the bun
    z=cub([(x-60*sc,y-1290*sc),(x-330*sc,y-1180*sc),(x-420*sc,y-700*sc),(x-400*sc,y-330*sc),(x-250*sc,y-300*sc),(x+200*sc,y-300*sc),(x+400*sc,y-330*sc),(x+430*sc,y-700*sc),(x+350*sc,y-1180*sc),(x+60*sc,y-1290*sc)],False); z.close(); c.drawPath(z,pt('#ffffff',.62)); S(c,z,9,'#c9c4dc'); [S(c,quad((x+q*sc,y-1200*sc),(x+q*1.5*sc,y-800*sc),(x+q*1.7*sc,y-320*sc)),5,'#d9d4ea') for q in (-200,-100,0,100,200)]
def wed(c,t,a,d):
    def f(c):
        lit(c,mike,P(guy=PRIEST,eye=.5,px=0,smirk=0,mouth='flat',armL=(585,900),armR=(640,900),handL='fist'),t,540,1380,.62,True,side=-1,warm_='#ffe2a0',dark='#12062a',a=.34); veil_(c,725,1660,.84,t); lit(c,mom,pO(t,eye=.5,px=-.7,mouth='grin',brow=14,brow_a=0,blush=1,armL=(470,900),armR=(560,900),bendL=1,bendR=-1,handL=lambda c:bouq(c),over=1,hr=-4),t,720,1660,.84,False,side=-1,warm_='#ffe2a0',dark='#12062a',a=.32); lit(c,mike,pV(t,eye=.45,px=.75,smirk=1,mouth='smirk',brow=16,blush=1,hr=5,armR=(700,920)),t,340,1660,.88,False,side=1,warm_='#ffe2a0',dark='#12062a',a=.34); star_(c,470,960,seg(a,.1,.6),1)
        lit(c,dog,DG(eye=.6,px=.3,hat=1,tail=16*math.sin(t*11)),t,120,1800,.40,False,side=-1,a=.3); bow_(c,146,1800-256*.40)
        for q in range(26): u=(t*.33+q*.137)%1; x=(q*211)%1080+30*math.sin(t*2+q); y=200+1600*u; c.save(); c.translate(x,y); c.rotate(t*140+q*50); c.drawOval(skia.Rect.MakeXYWH(-17,-10,34,20),pt(LN)); c.drawOval(skia.Rect.MakeXYWH(-12,-6,24,12),pt(('#ff9adf','#ffffff','#ff7ab0')[q%3])); c.restore()
    scene(c,'church',f,t); godrays_(c,t)
def bow_(c,x,y): z=hexs_([(x,y),(x-30,y-16),(x-30,y+16),(x,y),(x+30,y-16),(x+30,y+16)]); F(c,z,'#4f8fe0'); S(c,z,6)
def godrays_(c,t): FK.godrays(c,t,.16)
def bouq(c): [FK.flower(c,x,y,.95,cc) for x,y,cc in ((-34,-30,'#ff7ab0'),(30,-36,'#ffffff'),(0,-66,'#ffe14a'),(-2,-8,'#c9a2ff'),(46,2,'#ff7ab0'),(-46,6,'#ffffff'))]
def cry(c,t,a,d):        # fountains
    def f(c):
        s_=math.sin(a*24); p=P(guy=SUIT,eye=0,smirk=0,mouth='talk',m=.7+.3*s_,brow=36,brow_a=-20,armL=(440,900),armR=(600,900),bendL=1,bendR=1,over=1); p['hy']=6*s_; lit(c,mike,p,t,520,1660,1.02,False,side=-1,warm_='#ffe2a0',dark='#12062a',a=.34)
        for s__,x0 in ((-1,430),(1,640)):
            for q in range(9): u=(a*1.5+q/9)%1; x=x0+s__*300*u; y=790-150*math.sin(min(1,u*1.3)*math.pi)+430*u*u; r_=17-5*u; c.drawCircle(x,y,r_+6,pt(LN)); c.drawCircle(x,y,r_,pt('#8fd6f5')); c.drawCircle(x-4,y-5,r_*.3,pt('#ffffff'))
    scene(c,'church',f,t,dof=True)
def bye(c,t,a,d):        # what he is really crying about
    def f(c):
        g=a*8; p=P(guy=SUIT,eye=.5,px=.1,smirk=0,mouth='talk',m=.8,brow=40,armL=(300,620+22*math.sin(g)),bendL=1,handL=lambda c:(c.translate(0,-150),c.rotate(-6),L(c,0,170,0,40,18,'#a87a48',9),rr(c,-190,-110,380,220,14,'#fffaf0',LN,14),text(c,'BYE',0,-18,92,'#e3263e'),text(c,'FOREVER',0,66,70,'#1f8a3a')),armR=(760,640-22*math.sin(g)),bendR=-1,handR='open',over=1,footL=(412-40*math.sin(g),1362-30*max(0,math.sin(g))),footR=(582+40*math.sin(g),1360-30*max(0,-math.sin(g)))); p['hr']=7*math.sin(g); lit(c,mike,p,t,570,1640-34*abs(math.sin(g)),.94,False,side=-1,warm_='#ffe2a0',dark='#12062a',a=.30)
    scene(c,'church',f,t,pre=lambda c:rays(c,560,860,'#ffe14a',.26,t,16)); confetti(c,a+.1,60,6,v=1300,cy=1300)
def ask(c,t,a,d):
    def f(c): e=env_(t,'mike'); p=P(guy=SUIT,eye=.85,px=.4,smirk=0 if e>.07 else 1,mouth='talk' if e>.07 else 'smirk',m=e,brow=34,armL=(440,880),armR=(600,880),bendL=1,bendR=1,over=1); p['hr']=6+3*math.sin(a*3); lit(c,mike,p,t,490,1660,1.02,False,side=-1,warm_='#ffe2a0',dark='#12062a',a=.32); star_(c,820,760,seg(a,.75,1.2),1)
    scene(c,'church',f,t,dof=True)
def look2(c,t,a,d):
    def f(c):
        g=ez(seg(a,.10,.28)); veil_(c,770,1690,.96,t); lit(c,mom,pO(t,eye=.55,px=lerp(.1,-.8,g),mouth='smile',brow=12,brow_a=10*g,blush=1),t,765,1690,.96,False,side=-1,warm_='#ffe2a0',dark='#12062a',a=.32); lit(c,mike,pV(t,eye=.45,px=lerp(0,.85,g),smirk=1,mouth='smirk',brow=lerp(6,24,g)),t,290,1690,.98,False,side=1,warm_='#ffe2a0',dark='#12062a',a=.34)
    scene(c,'church',f,t,dof=True)
def bags(c):
    [suitcase(c,x,y,s,cc=cc) for x,y,s,cc in ((150,1720,1.05,'#7b4fc4'),(170,1390,.8,'#e8437a'),(960,1740,1.1,'#2f7d4a'),(930,1390,.75,'#e8a23a'))]
def here(c,t,a,d):       # smash cut: his living room, his chair
    def f(c):
        rr(c,250,960,640,600,100,'#e8a23a',LN,17); lit(c,mike,pV(t,eye=.5,px=.2,brow=16,armL=(300,700),bendL=1,handL='open',armR=(690,900),robe=1,chain=1,guy={**VIN,'suit':None},over=1),t,410,1610,.86,False,side=1,warm_=WM,dark='#04182a',a=.34,feet=False); g=bk(seg(a,.0,.16),2); lit(c,mom,pO(t,eye=.8,px=0,mouth='grin',brow=20,brow_a=0,blush=1,armL=(400,900),armR=(770,lerp(900,640,g)),bendR=-1,handR='open',over=1,sq=1+.05*math.sin(cl(a/.3)*3.14)),t,710,1610,.86,False,side=-1,warm_=WM,dark='#04182a',a=.32,feet=False); rr(c,200,1290,130,300,56,'#f4b750',LN,16); rr(c,810,1290,130,300,56,'#f4b750',LN,16); rr(c,230,1500,680,130,30,'#d08c28',LN,15); bags(c)
    scene(c,'living',f,t); confetti(c,a+.3,40,9,v=1200,cy=1200)
def son(c,t,a,d):        # in Mike's robe
    def f(c): p=pV(t,eye=.5,px=.2,brow=20,robe=1,chain=1,armL=(280,720),bendL=1,handL='open',armR=(770,720),bendR=-1,handR='open',over=1,guy={**VIN,'suit':None}); p['hr']=-5+2*math.sin(a*4); lit(c,mike,p,t,510,1660,1.02,False,side=1,warm_=WM,dark='#04182a',a=.34); star_(c,720,1010,seg(a,.55,1.0),.9)
    scene(c,'living',f,t,dof=True)
def twitch(c,t,a,d,k=0):
    def f(c):
        tw=math.sin(a*37)>.2; p=P(guy=SUIT,eye=.9 if not tw else .62,px=(.0 if k==0 else lerp(-.7,.7,ez(seg(a,.1,.45)))),smirk=0,mouth='flat',brow=20+(12 if tw else 0),noblink=1,armL=(400,1000),armR=(690,985)); p['hx']=2.5*math.sin(a*66); p['hr']=0 if k==0 else lerp(-6,6,ez(seg(a,.1,.45))); lit(c,mike,p,t,520,1660,1.02,False,side=1,warm_=WM,dark='#04182a',a=.36)
    scene(c,'living',f,t,dof=True)
def belly(c,x,y,sc,k,t): c.save(); c.translate(x+(520-500)*sc,y+(1050-1365)*sc); c.scale(sc*k,sc*k); q=skia.Rect.MakeXYWH(-128,-118,268,236); c.drawOval(q,pt(LN)); c.drawOval(skia.Rect.MakeXYWH(-114,-104,240,208),skia.Paint(Shader=rad((-30,-40),220,['#a47ae6','#7b4fc4','#5b3599']),AntiAlias=True)); S(c,quad((20,14),(28,22),(36,14)),6,'#5b3599'); c.restore()
def andmike(c,t,a,d):
    def f(c): g=ez(seg(a,.05,.4)); lit(c,mom,pO(t,eye=.6,px=.4,mouth='smile',brow=18,brow_a=0,blush=1,armL=(440,1000),armR=(620,1000),bendL=1,bendR=-1,over=0,hr=5*g),t,480,1680,1.02,False,side=-1,warm_=WM,dark='#04182a',a=.32); belly(c,480,1680,1.02,lerp(.55,.72,g),t); S(c,quad((610,1240),(600,1300),(530,1330)),19)
    scene(c,'living',f,t,dof=True)
def scan(c,t,a,d):       # ultrasound, with a moustache
    c.drawPaint(pt('#0a0c14')); z=lerp(1.0,1.14,ez(a/d)); c.save(); c.translate(540,820); c.scale(z,z); c.rotate(-3); rr(c,-460,-520,920,1000,20,'#1a1d28',LN,16); q=hexs_([(-90,-440),(90,-440),(410,280),(0,400),(-410,280)]); c.drawPath(q,skia.Paint(Shader=rad((0,-60),620,['#c9d6e6','#6d7a90','#1a2030']),AntiAlias=True)); c.save(); c.clipPath(q,skia.ClipOp.kIntersect,True); r=random.Random(int(t*12)); [c.drawCircle(r.uniform(-420,420),r.uniform(-440,400),r.uniform(2,7),pt('#ffffff',r.uniform(.05,.35))) for _ in range(150)]
    b=6*math.sin(a*9); c.drawOval(skia.Rect.MakeXYWH(-250,-190+b,500,470),pt('#0a0c14',.85)); c.save(); c.translate(0,b); c.drawOval(skia.Rect.MakeXYWH(-130,-150,280,270),pt('#e9eef6')); c.drawOval(skia.Rect.MakeXYWH(-60,80,220,170),pt('#d3dbe8')); [c.drawOval(skia.Rect.MakeXYWH(x,-60,64,74),pt('#0a0c14')) for x in (-70,28)]; [c.drawCircle(x+38,-22,13,pt('#ffffff')) for x in (-70,28)]; [c.drawCircle(x+32,-24,52,pt('#ffb52e',1,Style=skia.Paint.kStroke_Style,StrokeWidth=11)) for x in (-70,28)]; m=cub([(-70,70),(-40,36),(0,50),(12,58),(24,50),(66,36),(96,70),(60,82),(30,78),(12,70),(-6,78),(-36,84),(-70,70)],True); F(c,m,'#f1eee6'); S(c,m,7); S(c,quad((-20,96),(12,112),(44,96)),7,'#0a0c14'); S(c,quad((130,140),(200,80),(180+14*math.sin(a*14),20)),34,'#d3dbe8'); c.restore(); c.restore(); S(c,q,9,'#8fa2bd'); text(c,'BABY',-300,-420,74,'#8fe0a0'); text(c,'+1',320,-420,90,'#8fe0a0'); c.restore()
def bro(c,t,a,d):
    def f(c):
        g=bk(seg(a,.0,.18),2); lit(c,mike,pV(t,eye=.6,px=.3,brow=24,smirk=1,mouth='smirk',robe=1,chain=1,guy={**VIN,'suit':None},armL=(290,650),bendL=1,handL='open',armR=(690,900),over=1),t,230,1640,.84,False,side=1,warm_=WM,dark='#04182a',a=.34); lit(c,mom,pO(t,eye=.95,px=.2,mouth='grin',brow=28,brow_a=0,blush=1,armL=(260,660),armR=(780,660),bendL=1,bendR=-1,handL='open',handR='open',over=1,sq=1+.05*math.sin(cl(a/.3)*3.14)),t,620,1680,1.0,False,side=-1,warm_=WM,dark='#04182a',a=.30); belly(c,620,1680,1.0,.95*g+.01,t)
    scene(c,'living',f,t,pre=lambda c:rays(c,600,900,'#ff9adf',.32,t,16)); confetti(c,a,80,11,v=1500,cy=1300)
def soul(c,t,a,d):       # his soul resigns
    def f(c):
        g=seg(a,.12,1.0); p=P(guy={**SUIT,'skin':'#dfe3ea'},eye=.9,px=0,py=-.6*g,smirk=0,mouth='open',m=.5,brow=34,noblink=1,armL=(400,1010),armR=(690,1000)); lit(c,mike,p,t,520,1800,.80,False,side=1,warm_=WM,dark='#04182a',a=.36)
        u=eo(g); c.saveLayer(None,skia.Paint(Alphaf=.72*min(1,g*5))); c.save(); c.translate(560+40*math.sin(a*6),lerp(1040,560,u)); c.scale(lerp(.1,.44,u),lerp(.1,.44,u)); c.translate(-500,-760); c.save(); c.clipRect(skia.Rect.MakeLTRB(0,-50,1000,1130)); mike(c,P(guy=dict(skin='#e6f4ff'),eye=0,smirk=0,mouth='worry',armL=(300,760),armR=(760,740),bendL=1,bendR=-1,handL='open',handR='open',over=1),t); c.restore(); z=cub([(340,1120),(380,1260),(470,1300),(500+40*math.sin(a*8),1520),(540,1300),(640,1240),(660,1120)],False); z.close(); F(c,z,'#e6f4ff'); c.restore(); c.restore()
        c.save(); c.translate(560+40*math.sin(a*6),lerp(900,330,u)); S(c,skia.Path().addOval(skia.Rect.MakeXYWH(-80*u,-20*u,160*u,42*u)),20*u+1); S(c,skia.Path().addOval(skia.Rect.MakeXYWH(-80*u,-20*u,160*u,42*u)),10*u+1,'#ffe14a'); c.restore()
    scene(c,'living',f,t,dof=True); dark(c,540,860,1000,.6,'#0a0820')
def fin2(c,t,a,d):
    def f(c):
        g=ez(seg(a,.02,.30))**1.6; lit(c,mike,pV(t,eye=.45,px=.5,brow=16,smirk=1,mouth='smirk',robe=1,chain=1,guy={**VIN,'suit':None}),t,190,1560,.74,False,side=1,warm_=WM,dark='#04182a',a=.34); lit(c,mom,pO(t,eye=.5,px=.4,mouth='smile',brow=14,brow_a=0,blush=1),t,520,1560,.74,False,side=-1,warm_=WM,dark='#04182a',a=.32); belly(c,520,1560,.74,.8,t); lit(c,linda,LP(eye=.75,px=-.3,py=.5,mouth='lips',brow=30,armL=(420,900),armR=(600,900),bendL=1,bendR=-1,handL=lambda c:(c.translate(80,40),c.scale(1.2,1.2),F(c,hexs_([(-90,-60),(-40,-80),(40,-80),(90,-60),(80,0),(50,-10),(50,90),(-50,90),(-50,-10),(-80,0)]),'#6ad0ff'),S(c,hexs_([(-90,-60),(-40,-80),(40,-80),(90,-60),(80,0),(50,-10),(50,90),(-50,90),(-50,-10),(-80,0)]),10),text(c,'BIG',0,10,44,'#ffffff',LN,9),text(c,'BRO',0,58,44,'#ffffff',LN,9)),over=1),t,870,1560,.74,False,side=-1,warm_=WM,dark='#04182a',a=.32)
        c.save(); c.translate(lerp(540,975,g),lerp(1700,1800,g)+30*math.exp(-8*max(0,a-.3))*abs(math.sin(16*max(0,a-.3)))); c.rotate(-86*g); lit(c,mike,P(guy=SUIT,eye=0 if g>.5 else .9,smirk=0,mouth='open',m=.4,brow=20,armL=(300,900),armR=(760,900),bendL=1,bendR=-1,handL='open',handR='open'),t,0,0,.68,True,side=1,warm_=WM,dark='#04182a',a=.34,feet=False); c.restore()
    scene(c,'living',f,t)
    if a>.30: k=bk(cl((a-.30)/.16),1.0); c.save(); c.translate(540,400); c.scale(k,k); text(c,'HOW MUCH',0,-20,140,'#57e07a','#050505',36,sh=9); text(c,'WOULD YOU PAY?',0,110,112,'#ffffff','#050505',32,sh=10); c.restore()
INS_=dict(deal=deal,count=count,photo=photo_,gulp=gulp,stool=stool,three=three,date1=date1,survived=survived,date2=date2_,smiled=smiled,box=box_,wed=wed,cry=cry,bye=bye,ask=ask,look2=look2,here=here,son=son,tw0=lambda c,t,a,d:twitch(c,t,a,d,0),tw1=lambda c,t,a,d:twitch(c,t,a,d,1),andmike=andmike,scan=scan,bro=bro,soul=soul,fin2=fin2)
EDL_=[
(0,'deal',(560,1010,1.05,-2),(560,1000,1.20,0),'s','',1500),
(.68,'count',V(520,860,1.25,2),V(520,860,1.42,-1),'s','cut',1480),
(1.18,'photo',None,None,'s','whipl',1560),
(2.36,'gulp',V(520,840,1.45,0),V(520,840,1.75,2),'c','cut',1480),
(2.78,'stool',(540,1080,1.0,0),(520,1090,1.08,-1),'s','whipr',1700),
(3.80,'three',(540,900,1.0,4),(540,860,1.16,1),'s','cut',1480),
(4.74,'date1',(540,1040,1.0,0),(540,1030,1.08,1),'s','whipl',1620),
(5.72,'survived',V(540,800,1.25,-3),V(540,800,1.45,0),'c','cut',1500),
(6.84,'date2',(540,1040,1.0,2),(540,1040,1.08,-2),'s','whipr',1620),
(7.88,'smiled',V(510,840,1.30,0),V(510,840,1.52,-2),'s','cut',1500),
(8.96,'box',None,None,'s','whipl',1500),
(9.96,'wed',(540,1020,1.25,0),(540,1040,1.0,0),'e','flash',1700),
(10.96,'cry',V(520,850,1.25,2),V(520,850,1.40,-1),'s','cut',1500),
(11.94,'bye',(560,1000,1.25,0),(540,1000,1.0,0),'e','zoom',1620),
(13.18,'ask',V(510,850,1.25,-2),V(510,850,1.45,1),'s','whipl',1480),
(14.96,'look2',V(530,900,1.10,0),V(530,900,1.22,0),'s','cut',1480),
(15.30,'here',(540,1080,1.22,0),(540,1080,1.0,0),'e','impactz',1640),
(16.20,'son',V(510,840,1.25,2),V(510,840,1.42,0),'s','cut',1480),
(16.86,'tw0',V(520,840,1.5,0),V(520,840,1.95,-2),'c','cut',1480),
(17.70,'andmike',V(500,900,1.15,0),V(500,960,1.28,0),'s','whipr',1560),
(18.36,'tw1',V(520,840,1.45,0),V(520,840,1.6,0),'s','cut',1480),
(18.96,'scan',None,None,'s','zoom',1500),
(19.74,'bro',(560,1040,1.25,0),(540,1040,1.0,0),'e','flash',1620),
(20.50,'soul',(540,960,1.12,0),(540,900,1.16,0),'s','fade',1500),
(21.38,'fin2',(540,1010,1.0,0),(540,1000,1.05,0),'s','cut',1560)]
EDL_=[tuple('flash' if x=='impactz' else x for x in e) for e in EDL_]
setup(TL,EDL_,INS_,{'paid','marry','mother-in-law.','out','house.','First','survived.','Second','smiled.','Third','wedding.','cried.','Happy','tears.','live?','Here!','son.','Mike?','big','brother!'},
 shk=dict(here=lambda t,a:22*max(0,1-a/.4)**2,bro=lambda t,a:14*max(0,1-a/.4)**2),fast=[(6.84,7.88,3),(15.3,15.6,4),(21.38,21.8,5)],capend={'mother-in-law.':2.76,'house.':4.70,'survived.':6.80,'smiled.':8.92,'Here!':16.16,'son.':17.2,'brother!':20.9,'tears.':13.1})
if __name__=='__main__': main()
