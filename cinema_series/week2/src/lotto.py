"""The Lottery Ticket"""
import json
from kit import *
import kit as Kt
TL=json.load(open('/home/claude/toonml/lotto/tl.json')); D=TL['D']
HAND_=Di.HAND; NUM=(7,14,21,33,42); BC=('#e3263e','#ffb52e','#3cb868','#4f8fe0','#b05ce0')
# ------------------------------------------------ the lawyer
def _h_law(c,t):
    z=cub([(312,420),(284,300),(330,170),(470,120),(620,70),(790,130),(806,270),(812,320),(800,380),(782,420),(772,360),(760,300),(720,262),(600,262),(480,262),(380,300),(352,400),(346,440),(330,450),(312,420)][:19],False); z.close(); F(c,z,'#17151f'); S(c,z,13)
    for q in ((352,250,480,150,700,130),(372,290,520,200,770,220),(560,120,680,110,770,170)): S(c,quad(q[:2],q[2:4],q[4:]),9,'#5b6a9a')
def _f_law(c,t,p):
    z=cub([(520,664),(550,640),(590,652),(604,662),(620,652),(660,640),(694,660),(660,668),(630,672),(604,672),(580,672),(550,674),(520,664)],True); F(c,z,'#17151f'); S(c,z,5)
LAW=dict(skin='#eec19c',suit='#4a2f6e',suitD='#33204f',tie='#ffc857',hairs=_h_law,face=_f_law)
# ------------------------------------------------ props
def ticket(c,s=1,date='DEC 12',hot=0,t=0,thumb=0,back=False):
    c.save(); c.scale(s,s); z=skia.Path(); z.moveTo(-200,-290)
    for q in range(10): z.lineTo(-180+q*40,-276); z.lineTo(-160+q*40,-290)
    z.lineTo(200,290)
    for q in range(10): z.lineTo(200-q*40-20,276); z.lineTo(200-(q+1)*40,290)
    z.close(); c.save(); c.translate(10,14); c.drawPath(z,blur(pt('#000000',.45),9)); c.restore(); c.drawPath(z,skia.Paint(Shader=lin((0,-290),(0,290),['#fff9e4','#ffeebc']),AntiAlias=True)); S(c,z,13)
    if back: [text(c,'MEGA',(-60,70)[q%2],-190+q*96,58,'#ecc98a') for q in range(5)]; c.restore(); return
    c.drawRect(skia.Rect.MakeXYWH(-193,-262,386,104),pt('#e3263e')); text(c,'MEGA CASH',0,-190,62,'#ffe14a','#7d0f22',12); text(c,'5 NUMBERS',0,-118,34,'#5e2b16')
    for q,(n_,cc) in enumerate(zip(NUM,BC)):
        x=-148+q*74; h_=cl(hot*5-q); h_>0 and glow(c,x,-56,64,'#ffe14a',.8*h_); k=1+.12*h_*math.sin(t*9+q); c.save(); c.translate(x,-56); c.scale(k,k); c.drawCircle(0,0,35,pt(LN)); c.drawCircle(0,0,28,pt(cc)); c.drawCircle(-9,-10,8,pt('#ffffff',.6)); text(c,str(n_),0,13,36,'#ffffff','#241a33',7); c.restore()
    c.drawLine(-170,8,170,8,pt('#b98a5c',1,StrokeWidth=5)); text(c,'DRAW DATE',0,56,38,'#5e2b16'); text(c,date,0,132,82,'#b3122b' if date=='DEC 12' else '#1f8a3a')
    r=random.Random(3); x=-150
    while x<150: w=r.choice((5,8,12)); c.drawRect(skia.Rect.MakeXYWH(x,172,w,70),pt('#241a33')); x+=w+r.choice((5,8))
    if thumb>0:   # a careless thumb sits exactly on the date
        c.save(); c.translate(lerp(330,0,thumb),lerp(150,0,thumb)); S(c,quad((330,250),(190,104),(-104,102)),124); S(c,quad((330,250),(190,104),(-104,102)),96,'#f7ede8'); c.drawOval(skia.Rect.MakeXYWH(-150,64,74,64),pt(LN)); c.drawOval(skia.Rect.MakeXYWH(-143,70,60,51),pt('#ffd9cf')); S(c,quad((20,66),(34,80),(24,98)),6,'#d9b8ae'); c.restore()
    c.restore()
hT=lambda s=.34,date='DEC 12',rot=0,hot=0,back=False:(lambda c:(c.save(),c.rotate(rot),c.translate(0,-80),ticket(c,s,date,hot,back=back),c.restore()))
def purse(c,x,y,s=1,tk=0,t=0,open_=0):
    c.save(); c.translate(x,y); c.scale(s,s)
    S(c,cub([(-86,-150),(-90,-270),(90,-270),(86,-150)]),24); S(c,cub([(-86,-150),(-90,-270),(90,-270),(86,-150)]),11,'#ffc857')
    if tk>0: c.save(); c.translate(20,-150-tk); c.rotate(9); ticket(c,.34,'DEC 19',1 if tk>90 else 0,t); c.restore()
    z=cub([(-120,-150),(-60,-164),(60,-164),(120,-150),(150,-90),(150,-20),(120,4),(60,14),(-60,14),(-120,4),(-150,-20),(-150,-90),(-120,-150)],True); F(c,z,'#c2255c'); S(c,z,14); S(c,quad((-126,-108),(0,-60),(126,-108)),9,'#7d0f3a'); c.drawCircle(0,-82,20,pt(LN)); c.drawCircle(0,-82,13,pt('#ffc857')); S(c,quad((-104,-40),(-100,-20),(-80,-10)),8,'#ff7ab0'); c.restore()
def car(c,x,y,s,t,sp=1,cast=None):
    """red convertible, drives to the right"""
    b=3*math.sin(t*23)*sp; c.save(); c.translate(x,y); c.scale(s,s); c.drawOval(skia.Rect.MakeXYWH(-560,20,1120,70),blur(pt('#1b0a18',.6),16)); c.save(); c.translate(0,b); c.rotate(-1.2*sp)
    z=cub([(-120,-260),(-110,-360),(-80,-380),(-60,-380),(-20,-380),(-20,-330),(-20,-260)],False); cast and (c.save(),c.clipRect(skia.Rect.MakeLTRB(-600,-900,600,-215)),cast(c),c.restore())
    S(c,quad((250,-250),(200,-380),(150,-420)),26); S(c,quad((250,-250),(200,-380),(150,-420)),12,'#b9e6f6')
    z=cub([(-540,-190),(-540,-250),(-470,-268),(-380,-268),(-200,-272),(120,-262),(250,-258),(360,-254),(500,-230),(545,-170),(566,-140),(566,-80),(550,-40),(400,-26),(-400,-26),(-530,-40),(-556,-80),(-552,-140),(-540,-190)],True); c.drawPath(z,skia.Paint(Shader=lin((0,-270),(0,-30),['#ff5a5f','#e3263e','#a3122b']),AntiAlias=True)); S(c,z,17)
    S(c,quad((-520,-206),(0,-236),(480,-196)),11,'#ffb0a8'); S(c,skia.Path().moveTo(-60,-250).lineTo(-66,-60),8); S(c,skia.Path().moveTo(230,-246).lineTo(214,-60),8); rr(c,-40,-196,74,18,9,'#ffd15c',LN,7); rr(c,470,-176,74,54,24,'#fff6c0',LN,10); rr(c,-552,-168,36,50,14,'#ff9d2e',LN,9); rr(c,-566,-66,1132,34,16,'#c9d3dd',LN,11); c.restore()
    for wx in (-340,340):
        c.save(); c.translate(wx,-20); c.drawCircle(0,0,104,pt('#15131c')); c.drawCircle(0,0,60,pt('#c9d3dd')); c.rotate(t*900*sp); [c.drawLine(0,0,56*math.cos(q*1.2566),56*math.sin(q*1.2566),pt('#4a4a5c',1,StrokeWidth=13)) for q in range(5)]; c.drawCircle(0,0,17,pt('#e3263e')); c.restore(); c.drawCircle(wx,-20,60,pt(LN,1,Style=skia.Paint.kStroke_Style,StrokeWidth=8))
    c.restore()
def confetti(c,a,n=60,seed=1,g=900,v=900,cy=900,slow=1):
    r=random.Random(seed); a*=slow
    for q in range(n):
        an=-math.pi*r.uniform(.12,.88); sp=v*r.uniform(.5,1.35); dr=1-math.exp(-1.9*a); x=540+math.cos(an)*sp*dr*.8+18*math.sin(a*5+q); y=cy+math.sin(an)*sp*dr+g*.32*a*a+60*a; w=r.uniform(16,30); c.save(); c.translate(x,y); c.rotate(r.uniform(0,360)+a*r.uniform(-420,420)); f=abs(math.cos(a*r.uniform(5,10)+q)); cc=r.choice(('#ff5d73','#ffe14a','#57e07a','#4f8fe0','#ff9adf','#ffffff')); c.scale(1,max(.15,f)); c.drawRect(skia.Rect.MakeXYWH(-w/2-3,-w*.35-3,w+6,w*.7+6),pt(LN)); c.drawRect(skia.Rect.MakeXYWH(-w/2,-w*.35,w,w*.7),pt(cc)); c.restore()
# ------------------------------------------------ sets
def living(c,r):
    grad(c,-200,1300,['#143a4a','#1d5a66','#2f8080'])
    for x in range(-300,1400,84): c.drawRect(skia.Rect.MakeXYWH(x,-200,42,1500),pt('#ffffff',.035))
    c.drawRect(skia.Rect.MakeLTRB(620,60,980,520),pt(LN)); c.drawRect(skia.Rect.MakeLTRB(640,80,960,500),skia.Paint(Shader=lin((0,80),(0,500),['#0c1038','#3a2f7a']))); c.drawCircle(860,190,52,pt('#fff6d8')); [c.drawCircle(660+(q*83)%290,100+(q*57)%360,2.5+q%3,pt('#ffffff',.9)) for q in range(16)]; [c.drawLine(*q,pt('#d8e4ee',1,StrokeWidth=20)) for q in ((800,80,800,500),(640,290,960,290))]; c.drawRect(skia.Rect.MakeLTRB(632,72,968,508),pt('#d8e4ee',1,Style=skia.Paint.kStroke_Style,StrokeWidth=18)); c.drawRect(skia.Rect.MakeLTRB(620,60,980,520),pt(LN,1,Style=skia.Paint.kStroke_Style,StrokeWidth=9))
    for x,s_ in ((590,1),(1010,-1)): z=cub([(x-s_*50,20),(x+s_*110,30),(x+s_*90,260),(x+s_*20,560),(x-s_*10,620),(x-s_*40,620),(x-s_*60,600)],False); z.close(); F(c,z,'#e2524f'); S(c,z,12); S(c,quad((x+s_*50,40),(x+s_*30,300),(x-s_*10,580)),7,'#a3323a')
    rr(c,110,150,330,280,12,'#ffc857',LN,14); rr(c,146,186,258,208,4,'#ffe9d2',LN,9); c.save(); c.translate(275,392); c.save(); c.clipRect(skia.Rect.MakeLTRB(-125,-202,125,0)); [ (c.save(),c.translate(x,26),c.scale(.21*f_,.21),c.translate(-500,-1365),fn(c,p,0),c.restore()) for fn,p,x,f_ in ((mike,P(guy=DEAD,eye=.6),56,-1),(linda,LP(eye=.6,mouth='grin',veil=.0),-50,1))]; c.restore(); c.restore()
    glow(c,60,760,620,'#ffb45c',.75); L(c,60,820,60,1290,20,'#8a5a3a',11); z=cub([(-30,820),(0,660),(0,660),(20,640),(100,640),(120,660),(120,660),(140,760),(150,820)],False) if False else hexs_([(-50,830),(0,640),(120,640),(170,830)]); F(c,z,'#ffe2a0'); S(c,z,13)
    c.drawRect(skia.Rect.MakeLTRB(-300,1240,1380,1300),pt('#e9dcc0')); S(c,skia.Path().moveTo(-300,1240).lineTo(1380,1240),9,LN); tiles(c,1300,'#7a4a34','#8d5a40'); z=skia.Path(); z.addOval(skia.Rect.MakeXYWH(-60,1420,1200,460)); F(c,z,'#c2446a'); S(c,z,12); z=skia.Path(); z.addOval(skia.Rect.MakeXYWH(40,1465,1000,370)); S(c,z,14,'#ffc857'); vign(c,'#04101c',.7)
def hexs_(p_): z=skia.Path(); z.moveTo(*p_[0]); [z.lineTo(*q) for q in p_[1:]]; z.close(); return z
def sofa(c,x=540,y=1560):
    rr(c,x-430,y-520,860,420,80,'#e8a23a',LN,16); [S(c,skia.Path().moveTo(x+q,y-500).lineTo(x+q,y-190),8,'#b87418') for q in (-140,140)]; [c.drawCircle(x+q,y-380,11,pt('#b87418')) for q in (-285,0,285)]
    rr(c,x-400,y-230,800,130,40,'#f4b750',LN,15); rr(c,x-490,y-370,130,300,56,'#e8a23a',LN,16); rr(c,x+360,y-370,130,300,56,'#e8a23a',LN,16); rr(c,x-430,y-120,860,80,20,'#d08c28',LN,15); [rr(c,x+q-24,y-44,48,50,8,'#5e2b16',LN,11) for q in (-380,380)]
def office(c,r):
    grad(c,-200,1300,['#6b3a1f','#8a4f2a','#a86636'])
    for x in range(-280,1400,220): rr(c,x,-160,196,620,10,'#94552c','#5e2f16',9); rr(c,x+24,-130,148,560,6,'#a5642f','#7a3f1e',7); rr(c,x,500,196,760,10,'#94552c','#5e2f16',9); rr(c,x+24,530,148,700,6,'#a5642f','#7a3f1e',7)
    # window with the city
    c.drawRect(skia.Rect.MakeLTRB(-60,60,330,760),pt(LN)); c.save(); c.clipRect(skia.Rect.MakeLTRB(-42,78,312,742)); c.drawRect(skia.Rect.MakeLTRB(-60,60,330,760),skia.Paint(Shader=lin((0,60),(0,760),['#4fa8ff','#a9dcff','#fff0cf']))); c.drawCircle(230,190,46,pt('#fff6c0')); 
    for x,h_,cc in ((-50,330,'#5d7fb8'),(40,470,'#7698cc'),(120,280,'#4c6ca6'),(190,410,'#6a8cc2'),(262,520,'#7ea0d2')): c.drawRect(skia.Rect.MakeXYWH(x,760-h_,82,h_),pt(cc)); [c.drawRect(skia.Rect.MakeXYWH(x+12+i*22,780-h_+j*36,11,17),pt('#ffe9a0' if (i+j)%3 else '#3a5a8a')) for i in range(3) for j in range(int(h_//36))]
    c.restore(); [c.drawLine(*q,pt('#f2e2c4',1,StrokeWidth=18)) for q in ((135,70,135,750),(-50,410,320,410))]; c.drawRect(skia.Rect.MakeLTRB(-60,60,330,760),pt('#f2e2c4',1,Style=skia.Paint.kStroke_Style,StrokeWidth=26)); c.drawRect(skia.Rect.MakeLTRB(-76,44,346,776),pt(LN,1,Style=skia.Paint.kStroke_Style,StrokeWidth=9))
    # law books
    rr(c,760,40,460,1230,10,'#5e2f16',LN,14)
    for y in (270,490,710,930,1150):
        x=785
        while x<1190: w=r.uniform(34,58); h_=r.uniform(130,176); cc=r.choice(('#8f1d3f','#1f6a4a','#27518f','#b87418','#5b3a7a')); rr(c,x,y-h_,w-3,h_,5,cc,LN,7); c.drawRect(skia.Rect.MakeXYWH(x+7,y-h_+22,w-17,12),pt('#ffc857')); c.drawRect(skia.Rect.MakeXYWH(x+7,y-40,w-17,9),pt('#ffc857')); x+=w
        c.drawRect(skia.Rect.MakeXYWH(766,y,460,18),pt('#8a4f2a')); S(c,skia.Path().moveTo(766,y+18).lineTo(1226,y+18),7,LN)
    # the sign that sets the tone
    rr(c,392,90,320,240,14,'#fff6de',LN,14); text(c,'DIVORCE',552,158,60,'#b3122b'); text(c,'2nd ONE',552,226,56,'#241a33'); text(c,'50% OFF',552,300,66,'#1f8a3a'); [c.drawCircle(q,108,8,pt('#8d99a6')) for q in (412,692)]
    tiles(c,1300,'#7d4a2a','#8f5832'); z=hexs_([(130,1330),(950,1330),(1180,2120),(-100,2120)]); F(c,z,'#1f5a52'); S(c,z,12); z=hexs_([(170,1360),(910,1360),(1120,2120),(-40,2120)]); S(c,z,12,'#ffc857')
    z=hexs_([(-40,80),(310,80),(760,1900),(180,1900)]); c.drawPath(z,skia.Paint(Shader=lin((0,80),(0,1900),[('#ffe9b0',.36),('#ffe9b0',0)]),BlendMode=skia.BlendMode.kScreen,AntiAlias=True)); vign(c,'#1c0a04',.55)
def desk(c,t,y=1290,docs=True):
    c.drawOval(skia.Rect.MakeXYWH(40,y+330,1000,120),blur(pt('#1b0a08',.6),18)); rr(c,110,y+40,860,340,14,'#6d331b',LN,17); [rr(c,x,y+86,236,240,10,'#8a4526','#4a1f0e',10) for x in (142,422,702)]; [c.drawCircle(x,y+200,13,pt('#ffc857')) for x in (352,540,732)]
    z=hexs_([(130,y-46),(950,y-46),(1020,y+44),(60,y+44)]); c.drawPath(z,skia.Paint(Shader=lin((0,y-46),(0,y+44),['#c57a44','#9a5630']),AntiAlias=True)); S(c,z,16); rr(c,60,y+36,960,34,8,'#8a4526',LN,14); S(c,quad((190,y-24),(500,y-30),(860,y-26)),6,'#e2a06a')
    if docs: z=hexs_([(440,y-30),(610,y-30),(640,y+22),(410,y+22)]); F(c,z,'#fffaf0'); S(c,z,9); [c.drawLine(450-q*6,y-16+q*11,600+q*6,y-16+q*11,pt('#8d99a6',1,StrokeWidth=4)) for q in range(3)]
    rr(c,176,y-74,190,62,8,'#ffd15c',LN,11); text(c,'DAVE, LAW',271,y-32,29,'#5e2b16'); 
def street(c,r):
    grad(c,-200,1250,['#3b2a7a','#c2446a','#ff8a5a','#ffd28a'],[0,.42,.75,1]); glow(c,760,900,760,'#ffe9a0',.9); c.drawCircle(760,900,170,pt('#fff0b8'))
    for x,h_ in ((-280,420),(-150,300),(-30,520),(90,360),(220,460),(360,300),(470,250),(980,340),(1090,480),(1220,380)): c.drawRect(skia.Rect.MakeXYWH(x,1190-h_,124,h_+20),pt('#4a2a66')); [c.drawRect(skia.Rect.MakeXYWH(x+16+i*34,1212-h_+j*46,17,24),pt('#ffc857',.85 if (i*j+int(x))%3 else .15)) for i in range(3) for j in range(int(h_//46))]
    for x,s_ in ((60,1.0),(930,1.15)):
        S(c,quad((x,1240),(x+30,900),(x+10,560/s_)),40); S(c,quad((x,1240),(x+30,900),(x+10,560/s_)),22,'#7a4a34')
        for q in range(7): an=-2.9+q*.42; tx,ty=x+10,560/s_; z=skia.Path(); z.moveTo(tx,ty); z.quadTo(tx+170*math.cos(an),ty+170*math.sin(an)-50,tx+270*math.cos(an),ty+270*math.sin(an)+90); z.quadTo(tx+140*math.cos(an),ty+140*math.sin(an),tx,ty); z.close(); F(c,z,'#1f5a52'); S(c,z,9)
    c.drawRect(skia.Rect.MakeLTRB(-300,1200,1380,1330),pt('#d9b0a0')); [S(c,skia.Path().moveTo(x,1200).lineTo(x-40,1330),6,'#a87a78') for x in range(-280,1420,150)]; S(c,skia.Path().moveTo(-300,1200).lineTo(1380,1200),9,LN); c.drawRect(skia.Rect.MakeLTRB(-300,1326,1380,1366),pt('#8d7a8a')); S(c,skia.Path().moveTo(-300,1326).lineTo(1380,1326),9,LN); S(c,skia.Path().moveTo(-300,1366).lineTo(1380,1366),9,LN)
    c.drawRect(skia.Rect.MakeLTRB(-300,1368,1380,2120),skia.Paint(Shader=lin((0,1368),(0,2120),['#5a4766','#362a4a']))); [rr(c,x,1690,210,34,6,'#ffd28a') for x in range(-260,1400,360)]; vign(c,'#160828',.55)
for f_ in (living,office,street): setattr(Lo,f_.__name__,f_)
# ------------------------------------------------ people, posed
WM='#ffd9a0'
def tvlight(c,t,k=1): f_=.5+.5*nz(t*9,3); c.drawPaint(skia.Paint(Shader=rad((540,2100),1700,[(('#6ad0ff','#ffe14a','#ff7ab0')[int(t*5)%3],.34*k*(.5+.5*f_)),('#000000',0)]),BlendMode=skia.BlendMode.kScreen))
def win(c,t,a,d):       # sofa: the moment
    def f(c):
        sofa(c,560,1640); j=abs(math.sin(a*9.5))*46*ez(seg(a,.05,.2)); e=.6+.4*abs(math.sin(a*19)); p=P(eye=1,px=.1+.1*math.sin(a*30),py=.3,smirk=0,mouth='talk',m=e,brow=56,hair=.7,armL=(262,560),bendL=1,handL=hT(.50,rot=-9,hot=1),armR=(752,640),bendR=-1,handR='open',over=1,sq=1+.05*math.sin(a*19)); lit(c,mike,p,t,560,1600-j,.86,False,side=1,warm_='#8fe0ff',dark='#04182a',a=.42)
    scene(c,'living',f,t); tvlight(c,t); confetti(c,a+.12,46,2,v=1150,cy=1250)
def tv(c,t,a,d):        # the draw
    c.drawPaint(pt('#0c2a38')); im,b,r=Lo.st('living'); c.save(); cam(c,540,900,1.35,0); c.drawImageRect(b,r,LQ); c.restore(); c.drawPaint(pt('#04101c',.45)); z=lerp(1.0,1.07,a/d); c.save(); c.translate(540,820); c.scale(z,z); glow(c,0,0,900,'#6ad0ff',.55)
    rr(c,-500,-430,1000,800,50,'#2b2440',LN,20); c.save(); q=skia.Path(); q.addRoundRect(skia.Rect.MakeXYWH(-456,-388,912,690),36,36); c.clipPath(q,skia.ClipOp.kIntersect,True); c.drawPaint(skia.Paint(Shader=rad((0,-60),760,['#7d3fe0','#3a1a8a','#160a44']))); rays(c,0,-40,'#ffe14a',.13,t,14)
    text(c,'JACKPOT',0,-250,150,'#ffe14a','#7d0f22',36,sh=10)
    for i,(n_,cc) in enumerate(zip(NUM,BC)):
        k=eo(seg(a,-.18+i*.07,.10+i*.07)); x=lerp(620,-344+i*172,k); bo=abs(math.sin(seg(a,.10+i*.07,.40+i*.07)*math.pi*2))*26*(1-seg(a,.10+i*.07,.40+i*.07)); c.save(); c.translate(x,-80-bo); c.drawOval(skia.Rect.MakeXYWH(-64,64+bo,128,22),pt('#000000',.35)); c.rotate((1-k)*540); c.drawCircle(0,0,80,pt(LN)); c.drawCircle(0,0,68,skia.Paint(Shader=rad((-20,-24),100,['#ffffff',cc,cc],[0,.45,1]),AntiAlias=True)); c.drawCircle(0,0,42,pt('#ffffff')); text(c,str(n_),0,20,58,'#241a33'); c.restore()
    k=bk(seg(a,.34,.50),1.6); k>0 and (c.save(),c.translate(0,150),c.scale(k,k),text(c,'$10,000,000',0,40,116,'#57e07a','#050505',34,sh=9),c.restore()); [c.drawLine(-460,y,460,y,pt('#ffffff',.045,StrokeWidth=4)) for y in range(-390,310,11)]; c.drawPath(hexs_([(-456,-388),(-120,-388),(-420,302),(-456,302)]),pt('#ffffff',.07)); c.restore()
    c.drawRoundRect(skia.Rect.MakeXYWH(-456,-388,912,690),36,36,pt(LN,1,Style=skia.Paint.kStroke_Style,StrokeWidth=14)); c.drawCircle(430,336,13,pt('#ff3b4e')); [rr(c,q-40,370,80,60,8,'#2b2440',LN,14) for q in (-300,300)]; c.restore()
def tick1(c,t,a,d):     # he checks it; his thumb is on the date
    im,b,r=Lo.st('living'); c.save(); cam(c,560,1000,1.9+.2*a,-4); c.drawImageRect(b,r,LQ); c.restore(); c.drawPaint(pt('#04101c',.35)); k=lerp(1.75,2.0,ez(a/d)); glow(c,540,760,900,'#ffe14a',.45); c.save(); c.translate(540+4*math.sin(a*41),790+4*math.cos(a*37)); c.rotate(-5+2*math.sin(a*6)); ticket(c,k,'DEC 12',cl(a/.35),t,1); c.restore(); tvlight(c,t,.7)
def ring(c,t,a,d):      # the wedding ring leaves the picture
    im,b,r=Lo.st('living'); c.save(); cam(c,540+500*a,900,1.7,0); c.drawImageRect(b,r,LQ); c.restore(); c.drawPaint(pt('#04101c',.25)); x=lerp(250,900,a/d); y=1250-1750*(a/d)*(1-(a/d)*.62)*1.0; sp=a*1500; k=lerp(1.0,2.6,ez(a/d)); f_=math.cos(math.radians(sp)); c.save(); c.translate(x*.6+210,y+260*(a/d)); c.scale(k,k); c.rotate(24+a*160); glow(c,0,0,230,'#ffe9a0',.8); w=max(14,abs(f_)*92); q=skia.Rect.MakeLTRB(-w,-92,w,92)
    c.drawOval(q,pt(LN,1,Style=skia.Paint.kStroke_Style,StrokeWidth=44)); c.drawOval(q,skia.Paint(Shader=lin((-90,-90),(90,90),['#fff6c0','#ffc21f','#b87418']),Style=skia.Paint.kStroke_Style,StrokeWidth=26,AntiAlias=True)); z=hexs_([(-34,-116),(34,-116),(52,-142),(0,-196),(-52,-142)]); F(c,z,'#c9f2ff'); S(c,z,10); S(c,quad((-30,-140),(0,-134),(30,-140)),5,'#6fb8d8'); c.restore()
    for q_ in range(3): star_(c,x*.6+210+(q_-1)*150,y+(q_*97)%200,cl(a*3-q_*.3),.8)
def star_(c,x,y,g,s=1.2):
    s*=math.sin(cl(g)*math.pi)*1.3
    if s<.12: return
    c.save(); c.translate(x,y); c.rotate(g*90); z=skia.Path(); [(z.moveTo if q==0 else z.lineTo)((80 if q%2==0 else 15)*s*math.cos(q*math.pi/4),(80 if q%2==0 else 15)*s*math.sin(q*math.pi/4)) for q in range(8)]; z.close(); F(c,z,'#fff6b0'); S(c,z,5); c.restore()
def cake(c,x,y,s,t,front=1):
    c.save(); c.translate(x,y); c.scale(s,s); c.drawOval(skia.Rect.MakeXYWH(-250,-24,500,66),pt(LN)); c.drawOval(skia.Rect.MakeXYWH(-236,-20,472,50),pt('#e6f4ff')); rr(c,-200,-190,400,190,26,'#ff9adf',LN,15); z=cub([(-200,-150),(-200,-210),(-150,-214),(0,-214),(150,-214),(200,-210),(200,-150),(180,-100),(150,-100),(130,-150),(110,-80),(70,-80),(50,-150),(20,-100),(-20,-100),(-50,-150),(-80,-70),(-120,-80),(-130,-150),(-150,-110),(-190,-110),(-200,-150)],True); F(c,z,'#fffaf0'); S(c,z,12)
    if front: text(c,"WE'RE",0,-52,74,'#b3122b','#ffffff',12); text(c,"RICH!",0,8,80,'#b3122b','#ffffff',12)
    for q in (-110,0,110): L(c,q,-214,q,-290,16,('#4f8fe0','#ffe14a','#57e07a')[(q+110)//110],9); f_=1+.15*math.sin(t*21+q); glow(c,q,-320,110*f_,'#ffb45c',.8); z=cub([(q,-296),(q-19*f_,-314),(q-9,-342),(q,-360),(q+9,-342),(q+19*f_,-314),(q,-296)],True); F(c,z,'#ff9d2e'); S(c,z,6); c.drawOval(skia.Rect.MakeXYWH(q-5,-326,10,22),pt('#fff6c0'))
    c.restore()
def wife(c,t,a,d):      # she is baking. Look at the purse.
    def f(c):
        lp=LP(eye=.62,px=.2,py=.35,mouth='smile',blush=1,brow=12,armL=(470,985),bendL=1,armR=(690+14*math.sin(a*8),900+8*math.cos(a*8)),bendR=1,handR=lambda c:(L(c,0,10,0,-90,17,'#d9a06a',10),rr(c,-24,-150,48,70,16,'#fffaf0',LN,9)),over=1); lp['hr']=4*math.sin(a*3); lit(c,linda,lp,t,470,1560,.90,False,side=1,warm_='#fff0c0',dark='#1a3a2a',a=.26); rr(c,-300,1270,1700,44,6,'#fff6de',LN,13); rr(c,-300,1310,1700,500,4,'#e07b3a',LN,13); [rr(c,x,1350,250,400,16,'#f28f4e',LN,11) for x in range(-280,1300,290)]; cake(c,700,1275,.86,t,0); purse(c,185,1275,.86,34+3*math.sin(t*3),t); star_(c,235,1040,seg(a,.18,.75),.8)
    scene(c,'kitchen',f,t,dof=True); warm(c,1)
def pile(c,t,a,d,k0=0,n=6):  # ten years of the same numbers land on the table
    c.drawPaint(skia.Paint(Shader=rad((540,760),1300,['#c57a44','#8a4526','#4a1f0e']))); [S(c,quad((-50,y),(500,y+30),(1130,y-10)),7,'#6d331b') for y in range(60,1960,150)]
    if k0: pile(c,t,99,1,0,4) 
    Y=('2016','2017','2018','2019','2020','2021','2022','2023','2024','2025','2026'); per=d/n
    for q in range(n):
        g=seg(a,q*per*.92,q*per*.92+.10)
        if g<=0 and (q or k0): continue
        r=random.Random(k0*50+q); x,y,rt=540+r.uniform(-130,130),800+r.uniform(-150,150),r.uniform(-24,24); k=lerp(2.9,1.42,eo(g)) if q or k0 else 1.42; c.save(); c.translate(x,lerp(y-500,y,eo(g)) if q or k0 else y); c.rotate(rt+(1-g)*30); ticket(c,k,'DEC 12' if False else ('MAR 3','JUN 9','SEP 27','JAN 14','OCT 5','AUG 22')[(q+k0)%6],0,t); c.restore()
def wall(c,t,a,d):      # pull back: the wall is made of them
    im,b,r=Lo.st('living'); cx,cy,z,rot=OV[0]; c.save(); cam(c,cx,cy,z,rot); c.drawImageRect(im,r,LQ); c.save(); r_=random.Random(5)
    for j in range(9):
        for i in range(12): x,y=-230+i*142+r_.uniform(-14,14),-70+j*164+r_.uniform(-10,10); c.save(); c.translate(x,y); c.rotate(r_.uniform(-9,9)); c.scale(.29,.29); c.drawPicture(TPIC[(i+j)%3]); c.restore(); c.drawCircle(x,y-78,8,pt(BC[(i*3+j)%5]))
    c.restore(); c.drawPaint(skia.Paint(Shader=rad((540,900),1200,[('#04101c',0),('#04101c',.62)]))); 
    g=ez(seg(a,.25,.5)); lit(c,linda,LP(eye=.62,px=.6,mouth='smile',blush=1,brow=12,armR=(700,980),bendR=1,handR='fist',hr=5*g),t,330,1690,.78,False,side=1,warm_=WM,dark='#04182a',a=.34); lit(c,mike,P(eye=.55,px=.5,smirk=.7,brow=8,armR=(700,985),bendR=1,handR='fist',armL=(400,1000),hr=-3*g),t,770,1690,.78,True,side=1,warm_=WM,dark='#04182a',a=.34); heart(c,550,1010-40*g,1.2*g+.01,g); c.restore()
def _tp(date): r_=skia.PictureRecorder(); q=r_.beginRecording(skia.Rect.MakeLTRB(-400,-400,400,400)); ticket(q,1,date); return r_.finishRecordingAsPicture()
TPIC=[_tp(x) for x in ('MAR 3','JUN 9','OCT 5')]
def hide(c,t,a,d):      # he says nothing. She nearly does.
    def f(c):
        sofa(c,620,1560); g=seg(a,0,d); wx=lerp(-60,470,eo(g)); st=a*9; lp=LP(eye=.62,px=lerp(.7,.45,g),mouth='smile',blush=1,brow=14+8*math.sin(a*5),armR=(700,930),bendR=1,handR=lambda c:purse(c,0,205,.72,30,t),armL=(400+30*math.sin(st),1000)); lp['hy']=-7*abs(math.sin(st)); lp['hr']=3*math.sin(st)
        lit(c,mike,P(eye=.55,px=-.75 if a<.75 else .3,py=.1,smirk=1 if a>.55 else .3,mouth='smirk',brow=22,sweat=1,armR=(706,1010),armL=(330,930),bendL=1,handL=hT(.36,rot=-20,back=True),hr=4*ez(seg(a,.5,.7))),t,800,1650,.88,True,side=1,warm_='#8fe0ff',dark='#04182a',a=.4); lit(c,linda,lp,t,wx,1690,.90,False,side=1,warm_=WM,dark='#04182a',a=.36)
    scene(c,'living',f,t); tvlight(c,t,.6)
# ---- the office
def pL(t,**k): e=env_(t,'linda'); return LP(**{**dict(eye=.55,px=.35,mouth='lips',brow=8,armR=(660,985),bendR=1,handR='fist',armL=(420,1000),talk=e if e>.07 else -1,blush=.5),**k})
def pM(t,**k): e=env_(t,'mike'); q=dict(eye=.35,px=.5,smirk=1,mouth='smirk',brow=12,armL=(400,1010),armR=(690,985),bendR=1,handR='fist'); 
def pM(t,**k):
    e=env_(t,'mike'); q=dict(eye=.40,px=.5,smirk=1,mouth='smirk',brow=12,armL=(400,1010),armR=(690,985),bendR=1,handR='fist',chain=1)
    if e>.07: q.update(smirk=0,mouth='talk',m=e,eye=.7)
    return P(**{**q,**k})
def pB(t,**k):
    e=env_(t,'boss'); q=dict(guy=LAW,eye=.45,px=0,smirk=0,mouth='talk' if e>.07 else 'flat',m=e,brow=8,armL=(420,1010),armR=(690,985),bendR=1,handR='fist'); return P(**{**q,**k})
DG=lambda **k:{**dict(eye=.6,px=.3,mouth='flat'),**k}
def room(c,t,L_=None,M_=None,B_=None,G_=None,dof=False,post_=None,pre=None,gx=540,gy=1890,lx=205,mx=880,bgz=None,ly=1740,my=1740,ps=.92,by=1560,bs=.80,gf=False,gs=.60,mrot=0):
    def f(c):
        if B_: lit(c,mike,B_,t,540,by,bs,False,side=-1,warm_='#ffe9b0',dark='#1c0a04',a=.34,feet=False)
        desk(c,t)
        if L_: lit(c,linda,L_,t,lx,ly,ps,False,side=-1,warm_='#ffe9b0',dark='#1c0a04',a=.32); purse(c,lx-100,ly+6,.62,30,t)
        if M_: lit(c,mike,M_,t,mx,my,ps,True,side=-1,warm_='#ffe9b0',dark='#1c0a04',a=.36)
        if G_: lit(c,dog,G_,t,gx,gy,gs,gf,side=-1,a=.3)
        post_ and post_(c)
    scene(c,'office',f,t,dof=dof,pre=pre,bgz=bgz); dust(c,t,'#fff2c8',18,.4)
def off(c,t,a,d):
    e=env_(t,'boss'); lk=math.sin(a*3.4); room(c,t,pL(t,px=.5),pM(t,px=.3),pB(t,px=.7*(1 if lk>0 else -1),hr=5*lk),DG(px=-.5,tail=16*math.sin(t*9)),lx=165,mx=925,ps=.74,by=1440,bs=.78,ly=1720,my=1720)
def lawq(c,t,a,d): room(c,t,None,None,pB(t,px=.55,eye=.62,brow=10+14*env_(t,'boss'),hr=-4,armR=(720,800),bendR=1,handR='point',armL=(420,1010)),None,dof=True)
def mikeA(c,t,a,d): g=ez(seg(a,.05,.22)); w_=math.sin(a*17); room(c,t,None,pM(t,px=.35,brow=24*g,armR=(770,lerp(985,760,g)+14*w_),bendR=-1,handR='open',hr=-6*g+3*w_,hy=-6*g),None,None,dof=True)
def linR(c,t,a,d,**k): room(c,t,pL(t,eye=.55,px=.75,mouth='smile' if a>.2 else 'lips',brow=8+16*ez(seg(a,.15,.35)),hr=-3*ez(seg(a,.15,.35)),**k),None,None,None,dof=True)
def linp(c,t,a,d): # she just watches him, one hand on the purse
    linR(c,t,a,d)
def pol(c,kind):
    c.drawRect(skia.Rect.MakeXYWH(-250,-290,520,600),blur(pt('#000000',.5),14)); rr(c,-260,-310,520,600,10,'#fffdf6',LN,14); c.save(); c.clipRect(skia.Rect.MakeLTRB(-220,-270,220,150)); c.drawRect(skia.Rect.MakeLTRB(-220,-270,220,150),skia.Paint(Shader=lin((0,-270),(0,150),['#7cc8ff','#d8f1ff'])))
    if kind=='house': c.drawRect(skia.Rect.MakeLTRB(-220,70,220,150),pt('#5cba5a')); rr(c,-130,-70,260,170,4,'#fff0cf',LN,11); z=hexs_([(-165,-64),(0,-200),(165,-64)]); F(c,z,'#e2524f'); S(c,z,12); rr(c,-30,10,60,90,4,'#8a4526',LN,9); [rr(c,x,-30,54,50,4,'#8fd6f5',LN,9) for x in (-104,50)]; rr(c,80,-180,34,70,2,'#c9743f',LN,9)
    if kind=='car': c.drawRect(skia.Rect.MakeLTRB(-220,70,220,150),pt('#8d7a8a')); car(c,0,100,.34,0,0)
    if kind=='dog': c.drawRect(skia.Rect.MakeLTRB(-220,60,220,150),pt('#5cba5a')); c.save(); c.translate(-10,190); c.scale(.50,.50); c.translate(-540,-1365); dog(c,dict(eye=.8,px=.1,brow=10),0); c.restore()
    c.restore(); S(c,skia.Path().addRect(skia.Rect.MakeLTRB(-220,-270,220,150)),11); text(c,{'house':'the house','car':'the car','dog':'Biscuit'}[kind],0,246,92,'#1f2a6b',tf=HAND_)
def give(c,t,a,d,kind): # photos slide across the desk, stamp comes down
    c.drawPaint(skia.Paint(Shader=rad((540,760),1300,['#d08a50','#9a5630','#4a1f0e']))); [S(c,quad((-50,y),(500,y+26),(1130,y-10)),6,'#7a3f1e') for y in range(40,1960,130)]; c.drawRect(skia.Rect.MakeXYWH(-20,1180,400,900),pt('#000000',.10)); text(c,'HERS',210,320,120,'#fff6de','#5e2b16',20); text(c,'HIS',880,320,120,'#fff6de','#5e2b16',20); [c.drawLine(560,y,560,y+44,pt('#fff6de',.7,StrokeWidth=10)) for y in range(60,1900,84)]
    s0=.10; g=eo(seg(a,s0,s0+.26)) if kind!='dog' else .34*eo(seg(a,.04,.16))+.66*eo(seg(a,.50,.72)); x=lerp(850,320,g); k=1.02; tw=8*(1-g)
    for q,kk in enumerate(('house','car')[:('house','car','dog').index(kind)]): c.save(); c.translate(205+q*70,1255+q*110); c.rotate(-12+q*19); c.scale(.50,.50); pol(c,kk); stamp(c,1); c.restore()
    c.save(); c.translate(x,830); c.rotate(-6+tw+(3*math.sin(a*60) if kind=='dog' and .16<a<.5 else 0)); c.scale(k,k); pol(c,kind); st=seg(a,d-.30,d-.22) if kind!='dog' else seg(a,.78,.86); st>0 and stamp(c,st); c.restore()
    hx=x+ (300 if g<1 else 300+900*seg(a,s0+.3,s0+.5)); S(c,quad((1240,1500),(1100,1050),(hx-20,900)),96); S(c,quad((1240,1500),(1100,1050),(hx-20,900)),70,'#f7ede8'); [ (S(c,quad((hx,880+q*44),(hx-70,866+q*44),(hx-120,884+q*44)),46),S(c,quad((hx,880+q*44),(hx-70,866+q*44),(hx-120,884+q*44)),26,'#f7ede8')) for q in range(3)]
    if kind=='dog': # the paw says no
        pg=eo(seg(a,.12,.22))-eo(seg(a,.52,.66)); py=lerp(2100,1000,pg); S(c,quad((x-60,2200),(x-50,1500),(x-40,py)),130); S(c,quad((x-60,2200),(x-50,1500),(x-40,py)),100,'#d79a5b'); c.drawOval(skia.Rect.MakeXYWH(x-140,py-90,200,150),pt(LN)); c.drawOval(skia.Rect.MakeXYWH(x-126,py-76,172,122),pt('#f6dfbf')); [S(c,quad((x-90+q*50,py-74),(x-92+q*50,py-50),(x-90+q*50,py-30)),9) for q in range(3)]
def stamp(c,g):
    k=lerp(2.4,1,eo(g)); c.save(); c.rotate(-16); c.scale(k,k); c.drawRoundRect(skia.Rect.MakeXYWH(-226,-88,452,166),20,20,pt('#b3122b',cl(g*1.4),Style=skia.Paint.kStroke_Style,StrokeWidth=17)); text(c,'LINDA',0,46,134,('#b3122b')); c.restore()
def dogs(c,t,a,d,w_=0): # betrayal, close
    def f(c): p=DG(brow=14 if not w_ else -6,hr=lerp(0,-10,ez(seg(a,.1,.3))),tail=0); p.update(eye=.95 if not w_ else .30,px=.45 if not w_ else -.3,py=-.35,mouth='flat'); lit(c,dog,p,t,520,1660,1.25,False,side=-1,a=.34); 
    scene(c,'office',f,t,dof=True)
def sign(c,t,a,d):      # pen on paper
    z=lerp(1.0,1.10,ez(a/d)); c.drawPaint(pt('#8a4526')); c.save(); c.translate(540,960); c.rotate(-5); c.scale(z,z); c.translate(-540,-960); c.drawRect(skia.Rect.MakeLTRB(40,-100,1080,2100),blur(pt('#000000',.5),24)); c.drawRect(skia.Rect.MakeLTRB(20,-120,1060,2100),pt('#fffdf4')); S(c,skia.Path().addRect(skia.Rect.MakeLTRB(20,-120,1060,2100)),13); text(c,'DIVORCE',540,250,170,'#241a33'); [c.drawLine(120,y,960-(y%3)*70,y,pt('#b9b0c4',1,StrokeWidth=14)) for y in range(330,560,54)]
    for y,nm in ((760,'Mike'),(1040,'Linda')): c.drawLine(120,y+30,960,y+30,pt('#241a33',1,StrokeWidth=8)); text(c,'X',170,y+10,90,'#b3122b')
    hw(c,'Mike',520,748,190,'#1f2a6b',1); g=seg(a,.02,.40); x,y=hw(c,'Linda',560,1028,220,'#b3122b',g); 
    if g<1: x,y=x+10*math.sin(a*60),y+26*math.sin(a*47)
    k=ez(seg(a,.42,.6)); heart(c,880,960,1.1*bk(seg(a,.40,.54),2)+.01,1); c.save(); c.translate(x+300*k,y+200*k); c.rotate(28); rr(c,-20,-420,40,400,14,'#27518f',LN,12); z_=hexs_([(-18,-24),(18,-24),(0,16)]); F(c,z_,'#ffc857'); S(c,z_,9); rr(c,-22,-200,44,30,4,'#ffc857',LN,9); c.restore(); c.save(); c.translate(x+300*k+150,y+200*k-130); S(c,quad((500,700),(260,300),(-40,40)),100); S(c,quad((500,700),(260,300),(-40,40)),74,'#fbe3d6'); [(S(c,quad((40+q*18,10+q*46),(-40,-10+q*46),(-110+q*8,20+q*40)),46),S(c,quad((40+q*18,10+q*46),(-40,-10+q*46),(-110+q*8,20+q*40)),26,'#fbe3d6'),c.drawOval(skia.Rect.MakeXYWH(-126+q*8,4+q*40,34,30),pt('#d22b3f'))) for q in range(3)]; c.restore(); c.restore()
def yell(c,t,a,d):      # he cannot hold it any longer
    g=ez(seg(a,.06,.24))+(.12*math.exp(-6*(a-.24))*math.sin(15*(a-.24)) if a>.24 else 0); an=-.05*math.sin(math.pi*cl(a/.07)); j=abs(math.sin(max(0,a-.3)*9))*34
    def f(c):
        lit(c,mike,pB(t,eye=1,px=.6,py=-.3,mouth='open',m=.5,brow=50,hr=8),t,860,1560,.74,True,side=-1,warm_='#ffe9b0',dark='#1c0a04',a=.34,feet=False)
        e=max(.5,env_(t,'mike')); p=P(chain=1,eye=1,px=.05,smirk=0,mouth='talk',m=e,brow=60,hair=.9,armL=(262+12*math.sin(a*21),lerp(980,560,g)),bendL=1,handL=hT(.52,rot=-9,hot=1),armR=(742,lerp(980,600,g)),bendR=-1,handR='open',over=1,sq=1+an+.06*math.sin(cl((a-.05)/.3)*math.pi)); p['hr']=16*math.sin(math.pi*seg(a,.06,.3))+4*math.sin(a*11); desk(c,t,docs=False); lit(c,mike,p,t,lerp(700,560,ez(seg(a,.0,.2))),lerp(1740,1300,g)-j,.98,False,side=-1,warm_='#ffe9b0',dark='#1c0a04',a=.36); lit(c,dog,DG(brow=10,hr=-14),t,150,1890,.56,False,side=-1,a=.3)
    scene(c,'office',f,t,pre=lambda c:rays(c,540,760,'#ffe14a',.34,t,16)); confetti(c,a-.08,90,4,v=1500,cy=1350)
def baby(c,t,a,d): g=ez(seg(a,.02,.2)); room(c,t,pL(t,eye=.42,px=.6,mouth='smile' if a>.75 else 'lips',brow=14,hr=7*g,armL=(420,1000)),None,None,None,dof=True); confetti(c,.9+a*.5,34,4,v=1500,cy=1200)
def date(c,t,a,d):      # the thumb moves
    im,b,r=Lo.st('office'); c.save(); cam(c,560,800,1.9+.15*a,3); c.drawImageRect(b,r,LQ); c.restore(); c.drawPaint(pt('#1c0a04',.45)); k=lerp(1.9,2.0,a/d); z=ez(seg(a,.26,.50)); c.save(); c.translate(540,lerp(800,560,z)); c.rotate(-4); c.scale(1+z*.32,1+z*.32); ticket(c,k,'DEC 12',0,t,1-eo(seg(a,.12,.34))); g=seg(a,.44,.66)
    if g>0: q=skia.Path(); q.addArc(skia.Rect.MakeXYWH(-185*k*.97,56*k,370*k*.97,100*k),-100,min(359,365*g)); S(c,q,26); S(c,q,15,'#e3263e')
    c.restore()
def fall(c,t,a,d):      # the room moves away from him
    k=ez(cl(a/d)); fr=ez(seg(a,.22,.5)); sl=1.2; p=pM(t,eye=lerp(.9,1,fr),px=lerp(.3,.0,fr),py=lerp(0,.12,fr),smirk=1-fr,mouth='smirk' if fr<.45 else 'worry',brow=lerp(30,46,fr),hair=.5*(1-fr),sweat=fr,armR=(720,lerp(720,760,fr)),handR=hT(.40,rot=6),bendR=1,noblink=1); p['guy']=None if fr<.6 else dict(skin='#e9e4ea'); p['chain']=1
    room(c,t,None,{k_:v for k_,v in p.items() if not(k_=='guy' and v is None)},None,None,dof=True,bgz=lerp(1.0,1.75,k)); dark(c,540,760,1050,.75*k,'#0a0418'); confetti(c,1.0+a*.22,40,4,v=1500,cy=1200)
def have(c,t,a,d):      # purse opens, gold light
    g=ez(seg(a,.10,.55)); 
    def lp_(c): glow(c,205+140,1420,620,'#ffe14a',.85*g)
    def f(c):
        lp=pL(t,eye=.55,px=.35,py=.35*(1-g),brow=16,mouth='smile' if a>.8 else 'lips',armR=(706,lerp(985,770,g)),bendR=1,handR=hT(.42,'DEC 19',rot=6,hot=g),armL=(594,905),bendL=1,over=1); lp['hr']=5*g; lit(c,linda,lp,t,470,1700,1.0,False,side=1,warm_='#ffe14a',dark='#1c0a04',a=.30+.2*g); purse(c,560,1500,1.0,0,t)
        glow(c,560,1370,460,'#ffe14a',.8*g); star_(c,760,1010,seg(a,.45,.95),1.1); star_(c,640,900,seg(a,.55,1.0),.7)
    scene(c,'office',f,t,dof=True)
def date2(c,t,a,d):
    im,b,r=Lo.st('office'); c.save(); cam(c,560,800,1.9+.15*a,-3); c.drawImageRect(b,r,LQ); c.restore(); c.drawPaint(pt('#1c0a04',.35)); rays(c,540,820,'#ffe14a',.30,t,16); glow(c,540,820,900,'#ffe14a',.7); c.save(); c.translate(540,790); c.rotate(4-3*a); ticket(c,lerp(1.9,2.1,ez(a/d)),'DEC 19',1,t); c.restore(); [star_(c,x,y,(a*1.8+q*.3)%1,.9) for q,(x,y) in enumerate(((170,420),(900,560),(210,1120),(880,1150)))]
def soft(c,t,a,d):      # the line that hurts
    def f(c):
        lp=pL(t,eye=.60,px=.45,py=.05,brow=20,brow_a=-14,blush=.9,mouth='smile',armR=(640,880),bendR=1,handR=hT(.30,'DEC 19',rot=-6),armL=(470,900),bendL=1); lp['hr']=-4+2*math.sin(a*2); lit(c,linda,lp,t,480,1700,1.0,False,side=-1,warm_='#ffe9b0',dark='#1c0a04',a=.30)
        g=seg(a,.30,1.2); x,y=480+(716-500)*1.0+4*g-14*g*g,1700+(560-1365)*1.0+170*g**1.7; a>.3 and (c.drawCircle(x,y,16,pt(LN)),c.drawCircle(x,y,10,pt('#8fd6f5')),c.drawCircle(x-3,y-4,4,pt('#ffffff')))
    scene(c,'office',f,t,dof=True); warm(c,1)
def memo(c,t,a,d):      # last night's cake, seen from the front
    def f(c):
        lit(c,linda,LP(eye=.95,px=.1,mouth='grin',blush=1,brow=26,armL=(300,680),armR=(740,680),bendL=1,bendR=-1,handL='open',handR='open',over=1,hr=3*math.sin(a*9)),t,540,1500,.86,False,side=1,warm_='#fff0c0',dark='#1a3a2a',a=.24); rr(c,-300,1270,1700,44,6,'#fff6de',LN,13); rr(c,-300,1310,1700,500,4,'#e07b3a',LN,13); [rr(c,x,1350,250,400,16,'#f28f4e',LN,11) for x in range(-280,1300,290)]; cake(c,540,1290,1.25,t,1); purse(c,150,1280,.8,30,t)
        for q,(x,cc) in enumerate(((120,'#ff5d73'),(930,'#4f8fe0'),(250,'#ffe14a'),(830,'#57e07a'))): y=430+(q%2)*170+14*math.sin(t*2+q); S(c,quad((x,y+110),(x+20,y+300),(x-10,y+470)),6); c.drawOval(skia.Rect.MakeXYWH(x-84,y-104,168,210),pt(LN)); c.drawOval(skia.Rect.MakeXYWH(x-72,y-92,144,186),pt(cc)); c.drawOval(skia.Rect.MakeXYWH(x-44,y-70,30,46),pt('#ffffff',.6))
    scene(c,'kitchen',f,t,dof=True); confetti(c,.35+a,40,8,v=1000,cy=700); c.drawPaint(skia.Paint(Shader=rad((540,900),1150,[('#ffe9c8',0),('#ffe9c8',.15),('#fff3dc',.95)],[0,.55,1])))
def melt(c,t,a,d):      # he goes down like a body with no bones left
    g=ez(seg(a,.10,.70))**1.5; p=pM(t,eye=.95,px=-.1,py=.2,smirk=0,mouth='worry',brow=44,guy=dict(skin='#e9e4ea'),noblink=1,armR=(700,1000),armL=(400,1010),chain=1); p['hr']=lerp(0,22,g); room(c,t,None,None,None,None,dof=True,post_=lambda c:(c.save(),c.translate(lerp(0,30,g),0),lit(c,mike,p,t,540,lerp(1640,2360,g),.98,True,side=-1,warm_='#ffe9b0',dark='#1c0a04',a=.36),c.restore()))
    x=640+90*math.sin(a*5); y=lerp(700,1250,seg(a,.25,1.1)); c.save(); c.translate(x,y); c.rotate(26*math.sin(a*5+1)); ticket(c,.52,'DEC 12',0,t); c.restore()
def flirt(c,t,a,d):
    g=ez(seg(a,.0,.28)); cm=ez(seg(a,.42,.55)); w=ez(seg(a,1.02,1.10))-ez(seg(a,1.26,1.36))
    def f(c):
        b=pB(t,eye=.42,px=.75,brow=16+16*max(0,math.sin(a*15))*seg(a,.9,1.0),armR=(lerp(690,700,cm),lerp(985,430,cm)-20*math.sin(a*10)*cm),bendR=1,handR='open',over=1); b['hr']=lerp(-6,10,g); 
        if env_(t,'boss')<=.07 and a>.3: b['mouth']='smirk'; b['smirk']=1
        lit(c,mike,b,t,lerp(200,330,g),1700,.98,False,side=-1,warm_='#ffd0e0',dark='#1c0a04',a=.34,feet=False); desk(c,t,1400,False)
        lp=pL(t,eye=.8,px=-.7,mouth='lips',brow=lerp(8,30,seg(a,.9,1.05)),armR=(640,880),bendR=1,handR=hT(.26,'DEC 19',rot=-6)); lp['hr']=5*ez(seg(a,.9,1.1)); lit(c,linda,lp,t,840,1760,.94,True,side=-1,warm_='#ffd0e0',dark='#1c0a04',a=.32); star_(c,520,900,seg(a,1.0,1.4),1.0)
    scene(c,'office',f,t,dof=True); c.drawPaint(pt('#ff7ab0',.07)); [heart(c,(50,1040,40)[q]+12*math.sin(a*5+q),lerp(1200,300,(a*.6+q*.3)%1),lerp(.5,1.1,(a*.6+q*.3)%1),min(1,3*(1-(a*.6+q*.3)%1))) for q in range(3)]
def last(c,t,a,d):
    x=lerp(-420,430,eo(seg(a,0,.62))) if a<.8 else 430+2300*(a-.8)**1.8; sp=1 if a<.5 or a>.8 else .5
    def cast(c):
        c.save(); c.translate(-400,-128); c.scale(.43,.43); c.translate(-500,-1100); mike(c,pB(t,eye=.5,px=.5,smirk=1,mouth='smirk',armR=(720,700),bendR=-1,handR='open',hr=4*math.sin(t*5)),t); c.restore()
        c.save(); c.translate(-190,-180); c.scale(.52,.52); c.translate(-540,-1200); dog(c,dict(eye=.4,px=.4,hat=1,brow=0,mouth='flat',hr=3*math.sin(t*7)),t); c.restore()
        c.save(); c.translate(70,-128); c.scale(.46,.46); c.translate(-500,-1100); linda(c,LP(eye=.6,px=.6,mouth='grin',shades=1,sway=-60+20*math.sin(t*11),armR=(740,900),bendR=-1,handR='fist',hr=-3),t); c.restore()
    def f(c):
        lit(c,mike,P(eye=.55 if a>.7 else .8,px=-.7 if a<.85 else .6,py=.1,smirk=0,mouth='worry',brow=34,brow_a=-12,chain=1,armL=(400,1000),armR=(720,860),bendR=1,handR=hT(.36,rot=8)),t,860,1420,.62,True,side=-1,warm_='#ffd28a',dark='#160828',a=.40); suitcase(c,690,1420,.62); car(c,x,1735,.92,t,sp,cast)
        for q in range(9): g=(a*1.5+q/9)%1; gx=x-520-260*g; a>.1 and c.drawCircle(gx,1660-90*g+(q%3)*24,lerp(18,86,g),blur(pt('#e6d2dc',.6*(1-g)),7))
        for q in range(7): g=(a*1.1+q/7)%1; c.save(); c.translate(x-200-520*g,1330-160*math.sin(g*3)+90*(q%3)); c.rotate(g*300+q*50); rr(c,-46,-24,92,48,6,'#5ec46d',LN,8); text(c,'$',0,15,40,'#1f7a38'); c.restore()
    scene(c,'street',f,t)
    if a>.42:
        k=bk(cl((a-.42)/.16),1.0); c.save(); c.translate(540,430); c.scale(k,k); text(c,'YOU WIN $10M.',0,-40,120,'#57e07a','#050505',32,sh=9); k2=bk(cl((a-.62)/.16),1.0); k2>0 and (c.translate(0,110),c.scale(k2,k2),text(c,'TELL HER?',0,20,158,'#ffffff','#050505',38,sh=10)); c.restore()
G=lambda k:(lambda c,t,a,d:give(c,t,a,d,k))
PI=lambda k0,n:(lambda c,t,a,d:pile(c,t,a,d,k0,n))
INS_=dict(win=win,tv=tv,tick1=tick1,ring=ring,wife=wife,p1=PI(0,4),p2=PI(3,5),wall=wall,hide=hide,off=off,lawq=lawq,mikeA=mikeA,linp=linp,ghouse=G('house'),gcar=G('car'),gdog=G('dog'),dogs=dogs,dogsad=lambda c,t,a,d:dogs(c,t,a,d,1),sign=sign,yell=yell,baby=baby,date=date,fall=fall,have=have,date2=date2,soft=soft,memo=memo,melt=melt,flirt=flirt,last=last)
# faces: Linda in the office (205,1740,.92); Mike (880,1740,.92 flipped); lawyer (540,1560,.80)
fL=(290,950); fM=(800,940); fB=(585,865)
EDL_=[
(0,'win',(560,940,1.18,-3),(560,920,1.34,1),'s','',1500),
(.62,'tv',None,None,'s','whipl',1440),
(1.32,'tick1',None,None,'s','zoom',1560),
(1.90,'ring',None,None,'s','cut',1500),
(2.62,'wife',(520,990,1.05,0),(470,1010,1.16,-1),'s','whipr',1500),
(3.56,'p1',None,None,'s','whipl',1500),
(4.52,'p2',None,None,'s','cut',1500),
(5.38,'wall',(540,960,2.3,0),(540,980,1.0,0),'e','zoom',1560),
(6.52,'hide',(540,1010,1.0,0),(560,1000,1.10,1),'s','whipr',1500),
(7.16,'hide',(560,1000,1.10,1),V(700,960,1.55,-2,720),'c','',1500),
(7.92,'off',(540,1060,1.0,-1),(540,1050,1.05,0),'s','fade',1540),
(8.62,'lawq',V(*fB,1.55,2),V(*fB,1.70,0),'s','cut',1460),
(9.46,'mikeA',V(*fM,1.40,-2),V(*fM,1.55,1),'s','whipr',1460),
(10.06,'ghouse',None,None,'s','whipl',1560),
(10.64,'lawq',V(*fB,1.80,-3),V(*fB,1.95,-1),'s','cut',1460),
(11.30,'gcar',None,None,'s','whipl',1560),
(11.94,'mikeA',V(*fM,1.70,3),V(*fM,1.85,0),'s','cut',1460),
(12.36,'linp',V(*fL,1.70,-2),V(*fL,1.85,0),'s','whipl',1460),
(12.72,'dogs',(560,1200,1.0,0),(570,1120,1.32,2),'c','cut',1650),
(13.28,'gdog',None,None,'s','whipr',1650),
(14.20,'dogsad',(560,1150,1.15,-2),(565,1120,1.28,0),'s','cut',1650),
(14.68,'sign',None,None,'s','cut',1500),
(15.50,'yell',(560,1010,1.0,0),(560,860,1.16,-2),'e','flash',1560),
(16.10,'yell',V(520,560,1.22,3,700),V(520,580,1.36,-2,700),'s','cut',1560),
(16.92,'baby',V(*fL,1.55,0),V(*fL,1.68,1),'s','cut',1460),
(17.72,'baby',V(*fL,1.95,2),V(*fL,2.05,3),'s','',1460),
(18.22,'date',None,None,'s','whipr',1600),
(19.28,'fall',V(*fM,1.40,0),V(*fM,1.62,0),'s','cut',1460),
(20.16,'have',(520,1100,1.05,-1),(545,1010,1.25,1),'s','whipl',1560),
(21.02,'date2',None,None,'s','zoom',1600),
(21.58,'soft',V(545,880,1.42,0,730),V(548,870,1.58,0,730),'s','fade',1500),
(22.42,'memo',(540,1000,1.0,0),(540,990,1.10,0),'s','flash',1560),
(23.10,'melt',(540,960,1.12,0),(540,980,1.16,0),'s','whipr',1500),
(23.82,'flirt',(540,1040,1.08,-2),(540,1020,1.20,1),'s','whipl',1560),
(24.76,'flirt',V(490,985,1.28,2),V(490,985,1.38,0),'c','',1560),
(25.44,'last',(540,960,1.0,0),(545,950,1.05,0),'s','whipr',1560)]
setup(TL,EDL_,INS_,{'million','dollars.','divorced','wife.','Same','numbers.','ten','years.','nothing.','house?','have','car?','it!','dog?','him!','signed.','lottery!','Baby.','last',"week's",'this',"week's.",'surprise','single?'},
 shk=dict(yell=lambda t,a:24*max(0,1-a/.4)**2 if t<16 else 3,win=lambda t,a:5,tick1=lambda t,a:2,fall=lambda t,a:1.5),fast=[(15.5,15.95,6),(1.9,2.62,3),(25.44,27.7,3),(3.56,5.38,3)],capend={'dollars.':1.90,'nothing.':7.90,'lottery!':16.90,'you.':23.08})
if __name__=='__main__': main()
