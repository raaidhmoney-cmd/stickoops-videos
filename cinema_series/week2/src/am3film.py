"""3 AM"""
import json
from lotto import *
import lotto as Z
TL=json.load(open('/home/claude/toonml/am3/tl.json')); D=TL['D']
SL='#0a0c2a'
def _h_bob(c,t):
    z=hexs_([(330,300),(770,280),(800,120),(300,140)]); F(c,z,'#ffffff'); S(c,z,13); S(c,quad((316,236),(550,262),(790,214)),30,'#e3263e'); S(c,quad((540,130),(560,200),(556,240)),7,'#c9d3dd')
    for x in (330,772): S(c,quad((x,310),(x+(8 if x>500 else -8),380),(x,430)),34); S(c,quad((x,310),(x+(8 if x>500 else -8),380),(x,430)),18,'#c9743f')
def _f_bob(c,t,p):
    z=cub([(490,664),(520,628),(570,640),(604,656),(640,640),(680,628),(716,660),(690,684),(640,690),(604,676),(570,692),(520,688),(490,664)],True); F(c,z,'#c9743f'); S(c,z,9)
BOB=dict(skin='#f4c9a8',suit='#e3263e',suitD='#b3122b',shirt='#ffffff',tie=None,belly=.55,hairs=_h_bob,face=_f_bob)
def burger(c,x,y,s,bite=0,drip=0,t=0):
    c.save(); c.translate(x,y); c.scale(s,s); c.saveLayer()
    z=cub([(-210,60),(-216,120),(-150,140),(0,140),(150,140),(216,120),(210,60)],False); z.close(); F(c,z,'#d98a3a'); S(c,z,14)
    for yy,cc in ((40,'#7a3f1e'),(-24,'#7a3f1e'),(-88,'#7a3f1e')):
        rr(c,-222,yy-26,444,54,26,cc,LN,13); z=skia.Path(); z.moveTo(-226,yy-34); [z.lineTo(-226+q*41,yy-34+(26 if q%2 else 0)) for q in range(12)]; z.lineTo(226,yy-46); z.lineTo(-226,yy-46); z.close(); F(c,z,'#ffc21f'); S(c,z,9)
    z=cub([(-236,-124),(-180,-88),(-140,-140),(-90,-104),(-40,-86),(0,-140),(50,-100),(100,-84),(150,-140),(236,-120),(200,-160),(-200,-160),(-236,-124)],True); F(c,z,'#5fc05a'); S(c,z,10); rr(c,-200,-172,400,30,14,'#ff4b3e',LN,10)
    z=cub([(-212,-166),(-216,-300),(-90,-352),(0,-352),(90,-352),(216,-300),(212,-166)],False); z.close(); c.drawPath(z,skia.Paint(Shader=lin((0,-350),(0,-160),['#ffc070','#e8923a']),AntiAlias=True)); S(c,z,15)
    for q in range(9): xx,yy=-140+(q*67)%290,-310+(q*41)%90; c.save(); c.translate(xx,yy); c.rotate(q*37); c.drawOval(skia.Rect.MakeXYWH(-11,-6,22,12),pt('#fff6de')); c.restore()
    if bite: [c.drawCircle(xx,yy,r_,skia.Paint(BlendMode=skia.BlendMode.kClear,AntiAlias=True)) for xx,yy,r_ in ((-214,-250,74),(-222,-150,66),(-206,-60,60))]
    c.restore()
    if bite: S(c,cub([(-150,-306),(-128,-262),(-128,-222),(-158,-200),(-134,-170),(-140,-120),(-166,-104),(-138,-70),(-144,-20),(-180,-4)]),12)
    for q in range(4): g=(t*.7+q*.27)%1; drip and c.drawPath(cub([(-120+q*84,56),(-134+q*84,80+60*g),(-120+q*84,104+60*g),(-108+q*84,100+60*g),(-98+q*84,80+60*g),(-104+q*84,60),(-120+q*84,56)],True),pt('#ffe14a'))
    c.restore()
def bedtop(c,r):
    for y in range(-240,2200,110): c.drawRect(skia.Rect.MakeLTRB(-300,y,1380,y+110),pt(('#2a2358','#30286a')[(y//110)%2])); c.drawLine(-300,y,1380,y,pt('#17123a',1,StrokeWidth=7)); [c.drawLine(x+(y//110)%3*190,y,x+(y//110)%3*190,y+110,pt('#17123a',1,StrokeWidth=6)) for x in range(-300,1400,420)]
    c.drawRoundRect(skia.Rect.MakeLTRB(20,150,1120,1960),40,40,blur(pt('#000000',.6),30)); rr(c,20,130,1040,130,40,'#6d4a2e',LN,16); rr(c,40,220,1000,1760,30,'#e6e4f6',LN,16)
    for x in (80,560): z=cub([(x,330),(x+30,250),(x+140,268),(x+210,262),(x+300,250),(x+400,250),(x+424,340),(x+410,480),(x+424,560),(x+400,640),(x+300,628),(x+200,622),(x+100,640),(x+16,640),(x+10,540),(x,330)],True); F(c,z,'#ffffff'); S(c,z,13); S(c,quad((x+40,590),(x+90,570),(x+120,600)),6,'#b9b6d8')
    vign(c,'#04041c',.6)
def yard(c,r):
    grad(c,-200,1300,['#0c0f38','#26246a','#5a3a86']); [c.drawCircle(r.uniform(-250,1330),r.uniform(-180,760),r.uniform(2,5),pt('#ffffff',r.uniform(.4,1))) for q in range(70)]; c.drawCircle(180,200,96,pt('#fff6d8')); c.drawCircle(150,180,20,pt('#e6d9b0')); glow(c,180,200,420,'#fff6d8',.5)
    for x,h_ in ((-280,380),(-130,260),(20,330),(160,230),(300,290),(880,300),(1010,420),(1160,340)): c.drawRect(skia.Rect.MakeXYWH(x,1130-h_,130,h_+80),pt('#1a1648')); [c.drawRect(skia.Rect.MakeXYWH(x+18+i*36,1156-h_+j*50,18,24),pt('#ffc857',.8 if (i*3+j+int(x))%4==0 else .10)) for i in range(3) for j in range(int(h_//50))]
    c.drawRect(skia.Rect.MakeLTRB(-300,1200,1380,2120),skia.Paint(Shader=lin((0,1200),(0,2120),['#3a3568','#1d1a40']))); S(c,skia.Path().moveTo(-300,1200).lineTo(1380,1200),9,LN); [rr(c,x,1760,200,30,6,'#ffd28a') for x in range(-260,1400,360)]; vign(c,'#04041c',.5)
def grill(c,r):
    grad(c,-200,1300,['#7d1f2e','#a82c3a','#c93e42'])
    for y in range(-200,1000,96):
        for x in range(-300,1400,96): c.drawRect(skia.Rect.MakeXYWH(x+4,y+4,88,88),pt('#ffffff' if (x//96+y//96)%2 else '#3a0a14',.10))
    rr(c,60,40,960,300,20,'#1d1a26',LN,16); text(c,'BIG BUNS',540,150,104,'#ffe14a'); text(c,'REGULAR   -   HUGE   -   SHAMEFUL',540,232,42,'#ffffff'); text(c,'WE NEVER TELL YOUR WIFE',540,298,40,'#ff7ab0')
    rr(c,-300,900,1700,60,4,'#c9d3dd',LN,13); rr(c,-300,955,1700,360,4,'#8d99a6',LN,13); [rr(c,x,985,300,280,14,'#a9b4c0','#5f6b78',9) for x in (-250,80,410,740,1070)]; tiles(c,1300,'#e9e4d8','#5a2a34'); glow(c,540,300,900,'#ffd28a',.45); vign(c,'#1c0408',.5)
for f_ in (bedtop,yard,grill): setattr(Lo,f_.__name__,f_)
def quilt(c,x0,x1,y0,dy=0,sag=0):
    z=cub([(x0,y0+40+dy),(x0+60,y0-20+dy),((x0+x1)/2-90,y0+30+sag),((x0+x1)/2,y0+20+sag),((x0+x1)/2+90,y0+30+sag),(x1-60,y0-20),(x1,y0+40),(x1+10,1500),(x1,1800),(x1,2150),(x0,2150),(x0,2150),(x0,2150),(x0,1800),(x0-10,1500),(x0,y0+40+dy)],True); F(c,z,'#4a5ac8'); c.save(); c.clipPath(z,skia.ClipOp.kIntersect,True)
    for j in range(8):
        for i in range(8): (i+j)%2 and c.drawRect(skia.Rect.MakeXYWH(x0+i*150,y0+140+j*150,150,150),pt('#6d7fe8'))
    c.restore(); S(c,z,16); S(c,quad((x0+20,y0+96+dy),((x0+x1)/2,y0+120+sag),(x1-20,y0+96)),11,'#c9d3ff')
def lamp3(c,t,k=.62): c.drawPaint(skia.Paint(Shader=lin((0,0),(1080,1900),[('#8fb0ff',.30*k),('#1a1a5a',.10*k)]),BlendMode=skia.BlendMode.kMultiply)); c.drawPaint(pt('#0a0c3a',.20*k)); c.drawPath(hexs_([(700,-100),(1000,-100),(620,2100),(120,2100)]),pt('#bcd0ff',.12))
def bed(c,t,a,d,kind):
    def f(c):
        sn=math.sin(t*2.1); g=ez(seg(a,.10,.55)) if kind=='go' else 0
        lit(c,mike,P(eye=0 if kind!='back' else .34*ez(seg(a,1.0,1.12)),px=-.7,smirk=0,mouth='open',m=.35+.3*sn,brow=0,hr=-8+2*sn,armL=(420,980),armR=(640,980)),t,800,1500,.86,True,side=1,warm_='#bcd0ff',dark=SL,a=.36,feet=False)
        if kind!='gone':
            op=ez(seg(a,.45,.52)) if kind=='hook' else 1; p=LP(eye=.95*op if kind=='hook' else .7,px=.5 if kind!='go' else -.6,mouth='lips' if kind!='back' else 'smile',brow=26*op,hr=6-14*g,armL=(420,980),armR=(640,960),bendR=1,handR='fist',blush=.6 if kind!='back' else 1)
            if kind=='back': p.update(brow=14,sq=1+.03*math.sin(a*13),hy=-6*abs(math.sin(a*6.5)),eye=.55,px=-.2)
            c.save(); c.translate(-560*g,-60*g); c.rotate(-9*g); lit(c,linda,p,t,285,1530,.86,False,side=1,warm_='#bcd0ff',dark=SL,a=.34,feet=False)
            if kind=='back':
                for q in range(5): u=(a*.8+q*.21)%1; x=(80,430,120,400,250)[q]; y=(640,700,820,610,560)[q]; c.drawOval(skia.Rect.MakeXYWH(x-9,y+60*u*u-13,18,26),pt(LN,1-u)); c.drawOval(skia.Rect.MakeXYWH(x-6,y+60*u*u-9,12,18),pt('#8fd6f5',1-u))
                mustard(c,212,905)
            c.restore()
        quilt(c,50,1030,1010,-190*0+60*g,0)
        if kind in('hook','back','gone'):
            for q in range(3): u=(t*.42+q/3)%1; c.save(); c.translate(870+90*u,560-330*u); c.rotate(-10+20*u); text(c,'Z',0,0,60+90*u,'#ffffff',LN,16) if u<.9 else None; c.restore()
    scene(c,'bedtop',f,t); lamp3(c,t)
def mustard(c,x,y,s=1): c.save(); c.translate(x,y); c.scale(s,s); z=cub([(-20,0),(-22,-18),(-4,-22),(8,-14),(26,-18),(28,2),(14,10),(16,34),(4,40),(-6,30),(-2,12),(-16,12),(-20,0)],True); F(c,z,'#ffd21f'); S(c,z,7); c.restore()
def clk(c,t,a,d):
    im,b,r=Lo.st('night_'); c.save(); cam(c,540,900,1.4,0); c.drawImageRect(b,r,LQ); c.restore(); c.drawPaint(pt('#04041c',.35)); z=lerp(1,1.08,ez(a/d)); c.save(); c.translate(540,820); c.scale(z,z); glow(c,0,0,820,'#ff3b4e',.45); rr(c,-450,-230,900,470,70,'#2b2440',LN,20); rr(c,-390,-170,780,340,36,'#12060c',LN,14); on=a>.16; s_='3:00' if on else '2:59'; f=skia.Font(TF2,300)
    c.saveLayer(None,skia.Paint(ImageFilter=skia.ImageFilters.Blur(22,22),Alphaf=.9)); text(c,s_,-60,108,300,'#ff3b4e',tf=TF2); c.restore(); text(c,s_,-60,108,300,'#ff6a72',tf=TF2); text(c,'AM',300,108,92,'#ff6a72',tf=TF2); [rr(c,x-50,236,100,50,14,'#2b2440',LN,14) for x in (-280,280)]; rr(c,-120,-276,240,50,20,'#c9d3dd',LN,13); c.restore()
def tip(c,t,a,d):   # tiptoe out, shoes in hand
    def f(c):
        ph=a*10; x=lerp(180,760,a/d); lp=LP(eye=.8,px=-.7 if a<.32 else .6,mouth='lips',brow=20,armL=(330,760),bendL=1,handL='open',armR=(720,800),bendR=1,handR=lambda c:[(c.save(),c.translate(q*30-10,30),z_(c),c.restore()) for q in (0,1) for z_ in (lambda c:(F(c,hexs_([(-14,0),(14,0),(60,46),(56,60),(10,40),(6,64),(-8,64)]),'#f2555a'),S(c,hexs_([(-14,0),(14,0),(60,46),(56,60),(10,40),(6,64),(-8,64)]),8)),)],footL=(440+60*math.sin(ph),1362-34*max(0,math.cos(ph))),footR=(560-60*math.sin(ph),1362-34*max(0,-math.cos(ph)))); lp['hy']=-9*abs(math.sin(ph)); lp['hr']=-8 if a<.32 else 5; lit(c,linda,lp,t,x,1640,.86,False,side=-1,warm_='#ffe0a0',dark=SL,a=.42)
    scene(c,'hall',f,t); dust(c,t,'#ffe0a0',14,.4)
def bushy(c):
    for q in range(9): an=q*.7; x,y=46*math.cos(an)*(1+q%2*.5),-90+58*math.sin(an)*(1+q%3*.3); c.drawCircle(x,y,46,pt(LN))
    for q in range(9): an=q*.7; x,y=46*math.cos(an)*(1+q%2*.5),-90+58*math.sin(an)*(1+q%3*.3); c.drawCircle(x,y,37,pt(('#2f9e57','#3cb868','#248049')[q%3]))
    L(c,0,30,0,-40,12,'#7a4a34',8)
def truck(c,t,open_=0,sil=True,a=0):
    c.drawOval(skia.Rect.MakeXYWH(120,1590,940,110),blur(pt('#04041c',.7),20)); glow(c,640,900,900,'#ffb45c',.45)
    rr(c,200,560,860,1010,50,'#e3263e',LN,18); c.drawRect(skia.Rect.MakeXYWH(210,1330,840,90),pt('#ffe9d2')); rr(c,200,560,860,1010,50,None,LN,18) if False else None
    rr(c,300,420,660,170,24,'#1d1a26',LN,16); fl=1 if math.sin(t*31)>-.9 else .4; c.saveLayer(None,skia.Paint(ImageFilter=skia.ImageFilters.Blur(16,16),Alphaf=.9*fl)); text(c,'BIG BUNS',630,548,118,'#ff7ab0'); c.restore(); text(c,'BIG BUNS',630,548,118,'#ffd0e4'); text(c,'OPEN 24H',630,628,44,'#ffe14a','#5e0f1a',12)
    wr=skia.Rect.MakeXYWH(300,700,660,540); c.save(); c.clipRect(wr); c.drawRect(wr,skia.Paint(Shader=rad((640,960),520,['#fff2b8','#ffc857','#e88a2a'])))
    if sil:
        c.saveLayer(None,skia.Paint(ColorFilter=skia.ColorFilters.Blend(col('#3a1408'),skia.BlendMode.kSrcIn),ImageFilter=skia.ImageFilters.Blur(3,3),Alphaf=.92)); sil(c) if callable(sil) else None; c.restore()
        [c.drawLine(300,y,960,y,pt('#c9702a',.35,StrokeWidth=7)) for y in range(716,1240,36)]
    c.restore(); c.drawRect(wr,pt(LN,1,Style=skia.Paint.kStroke_Style,StrokeWidth=16)); rr(c,276,1232,710,46,8,'#c9d3dd',LN,13)
    for q in range(8): z=hexs_([(280+q*88,650),(368+q*88,650),(378+q*90,730),(272+q*90,730)]); F(c,z,'#ffffff' if q%2 else '#ff5a5f'); S(c,z,9)
    for wx in (380,880): c.drawCircle(wx,1580,98,pt('#15131c')); c.drawCircle(wx,1580,50,pt('#c9d3dd')); c.drawCircle(wx,1580,50,pt(LN,1,Style=skia.Paint.kStroke_Style,StrokeWidth=9))
def shadows(t,kind,a):
    e1,e2=env_(t,'boss'),env_(t,'linda')
    def f(c):
        b=P(guy=BOB,eye=.6,smirk=0,mouth='talk' if e1>.07 else 'flat',m=e1,armR=(700,900),bendR=1,handR='fist'); l=LP(eye=.6,mouth='lips',talk=e2 if e2>.07 else -1,armL=(400,980)); b['hr']=4*math.sin(t*3); l['hr']=-6+3*math.sin(t*2.4)
        if kind=='big': b['armR']=(770,700); b['armL']=(280,700); b['handL']=b['handR']='open'; b['over']=1; l['armL']=(300,560); l['armR']=(770,560); l['handL']=l['handR']='open'; l['over']=1
        if kind=='sauce': sh=math.sin(a*26)*16; b['armR']=(760,560+sh); b['handR']=lambda c:(c.rotate(150),rr(c,-24,-120,48,120,10,'#ffd21f'),hexs_([(-14,-120),(14,-120),(0,-164)]) and F(c,hexs_([(-14,-120),(14,-120),(0,-164)]),'#ffd21f')); b['over']=1; l['armL']=(340,520); l['handL']='open'; l['armR']=(760,520); l['handR']='open'; l['over']=1; l['hr']=-14
        lit(c,mike,b,t,450,1345,.50,False,feet=False); lit(c,linda,l,t,810,1335,.50,True,feet=False)
        if kind=='sauce':
            for q in range(10): u=(a*2.2+q/10)%1; c.drawCircle(600+90*u+8*math.sin(q*4),905+60*u+260*u*u,11-5*u,pt('#3a1408'))
    return f
def follow(c,t,a,d):
    def f(c):
        ph=a*9; x=lerp(180,560,a/d); stp=max(0,math.sin(ph)); p=P(eye=.75,px=.7,smirk=0,mouth='flat',brow=22,brow_a=8,robe=1,armL=(300,820),bendL=1,handL=lambda c:bushy(c),armR=(770,790),bendR=-1,handR=lambda c:bushy(c),over=1,footL=(412+66*math.sin(ph),1362-40*max(0,math.cos(ph))),footR=(582-66*math.sin(ph),1360-40*max(0,-math.cos(ph)))); p['hy']=-10*abs(math.sin(ph)); p['hr']=4*math.sin(ph); lit(c,mike,p,t,x,1700,.90,False,side=1,warm_='#ffb45c',dark=SL,a=.44)
        g=eo(a/.9); lp=LP(eye=.6,px=.7,mouth='smile',footL=(440+60*math.sin(ph*1.3),1362),footR=(560-60*math.sin(ph*1.3),1362)); lit(c,linda,lp,t,lerp(720,1010,g),1400,.42,False,side=1,warm_='#ffb45c',dark=SL,a=.4)
    scene(c,'yard',f,t)
def wide(c,t,a,d,kind='talk',ear=1):
    def f(c):
        lit(c,dog,DG(eye=.7,px=-.5,hat=1,hr=4*math.sin(t*2)),t,1010,1420,.34,True,side=1,a=.3); truck(c,t,sil=shadows(t,kind,a)); e=ez(seg(a,0,.25)); p=P(eye=.9,px=.5,py=-.3,smirk=0,mouth='flat',brow=34,robe=1,armL=(300,840),bendL=1,handL=lambda c:bushy(c),armR=(700,980),over=1,hr=9*e); lit(c,mike,p,t,lerp(120,196,e),1760,.80,False,side=1,warm_='#ffb45c',dark=SL,a=.44)
    scene(c,'yard',f,t)
def sil_(c,t,a,d,kind): 
    def f(c): truck(c,t,sil=shadows(t,kind,a))
    scene(c,'yard',f,t)
def hor(c,t,a,d,k):  # Mike hears it
    def f(c):
        c.save(); c.translate(330,0); truck(c,t,sil=None); c.restore(); g=bk(seg(a,.03,.16),2); p=P(eye=lerp(.6,1,g),px=.35,py=-.1,smirk=0,mouth='flat' if k==0 else 'open',m=lerp(.2,1.25,g) if k else 0,brow=lerp(20,58,g),hair=.0 if k==0 else .8*g,robe=1,sweat=1 if k else .6,armL=(280,860),bendL=1,handL=lambda c:bushy(c),armR=(700,980),over=1,noblink=1,hr=6*g); p['hx']=3*math.sin(a*70)*g; lit(c,mike,p,t,430,1560,.96,False,side=1,warm_='#ffb45c',dark=SL,a=.46)
        for q in range(9): u=seg(a,.10+q*.05,.95+q*.05); k and 0<u<1 and (c.save(),c.translate(220+60*math.sin(q*3+u*6),1080+520*u*u),c.rotate(q*50+300*u),c.drawOval(skia.Rect.MakeXYWH(-24,-12,48,24),pt(LN)),c.drawOval(skia.Rect.MakeXYWH(-18,-7,36,14),pt('#3cb868')),c.restore())
    scene(c,'yard',f,t,dof=True)
def rage(c,t,a,d):
    r_=cl(a/d)
    def f(c):
        p=P(eye=.75,px=.4,smirk=0,mouth='grit',brow=-12,brow_a=26,vein=1.7,robe=1,hair=.6,armL=(330,900),bendL=1,armR=(720,900),bendR=-1,guy=dict(skin='#ff8f7d' if r_>.35 else '#ffb3a6'),over=1); p['hx']=6*r_*math.sin(a*85); p['hy']=4*r_*math.cos(a*77); lit(c,mike,p,t,520,1620,1.0,False,side=1,warm_='#ff7a2a',dark=SL,a=.3)
        for s_ in (-1,1):
            for q in range(6): g=(a*2.4+q/6)%1; c.drawCircle(540+s_*(210+250*g),800-90*g,lerp(16,76,g),blur(pt('#ffffff',.85*(1-g)),5))
    scene(c,'yard',f,t,dof=True); c.drawPaint(pt('#ff2a1a',.12+.10*r_))
def kick(c,t,a,d):
    def f(c):
        c.save(); c.translate(120,0); truck(c,t,sil=None); c.restore(); g=ez(seg(a,.10,.20)); bk_=seg(a,.0,.10); hit=max(0,a-.20)
        p=P(eye=.9,px=.6,smirk=0,mouth='talk',m=.9,brow=-6,brow_a=24,vein=1.6,robe=1,hair=.8,guy=dict(skin='#ff8f7d'),footR=(lerp(582,840,g)-60*bk_*(1-g),lerp(1360,1060,g)),armL=(280,820),armR=(640,760),bendR=1,over=1,noblink=1); p['lean']=-14*g+6*bk_*(1-g); lit(c,mike,p,t,lerp(120,330,g),1720,.98,False,side=1,warm_='#ff7a2a',dark=SL,a=.34)
        if hit>0:
            c.save(); c.translate(760+900*hit,1100-300*hit+900*hit*hit); c.rotate(760*hit); rr(c,-110,-190,220,380,14,'#b3122b',LN,15); c.drawCircle(70,20,16,pt('#ffc857')); c.restore()
            k=1-cl(hit/.22); [c.drawLine(700+90*math.cos(q),1120+90*math.sin(q),700+(150+260*hit*5)*math.cos(q),1120+(150+260*hit*5)*math.sin(q),pt('#fff6c0',k,StrokeWidth=16)) for q in np.linspace(0,6.28,12)]
    scene(c,'yard',f,t)
def counter(c,y): rr(c,-300,y,1700,50,6,'#f3efe6',LN,14); rr(c,-300,y+45,1700,700,4,'#e3263e',LN,14); [c.drawRect(skia.Rect.MakeXYWH(x,y+52,70,690),pt('#ffffff',.9)) for x in range(-300,1400,140)]
def boo(c,t,a,d):    # in the doorway
    def f(c):
        e=max(.35,env_(t,'mike')); p=P(eye=1,px=.2,smirk=0,mouth='talk',m=e,brow=-4,brow_a=26,vein=1.6*(1-seg(a,.9,1.05)) or None,robe=1,hair=.8,guy=dict(skin='#ff9d8c'),armL=(300,900),bendL=1,armR=(790,690+14*math.sin(a*22)),bendR=-1,handR='point',over=1); p['hy']=-10*e; lit(c,mike,p,t,520,1640,1.02,False,side=-1,warm_='#ffd28a',dark='#2a0810',a=.34)
    scene(c,'grill',f,t,dof=True,pre=lambda c:rays(c,520,820,'#ff5a1a',.30,t,16))
def guilty(a,t,talk): return LP(eye=lerp(1,.85,cl(a)),px=-.55,mouth='lips',talk=talk,brow=34,armL=(420,900),armR=(600,900),bendL=1,bendR=-1,blush=1,noblink=1)
def shine(c,x,y,a): star_(c,x,y,seg(a,.0,.5),1)
def feast(c,t,a,d):  # the affair
    def f(c):
        b=P(guy=BOB,eye=.9,px=.4,smirk=0,mouth='flat',brow=30,armR=(706,870),bendR=1,handR=lambda c:(c.rotate(-20),rr(c,-24,-130,48,130,10,'#ffd21f',LN,10),F(c,hexs_([(-14,-130),(14,-130),(0,-172)]),'#ffd21f'),S(c,hexs_([(-14,-130),(14,-130),(0,-172)]),8))); lit(c,mike,b,t,250,1430,.80,False,side=-1,warm_='#ffe0a0',dark='#2a0810',a=.34,feet=False)
        lp=guilty(a,t,-1); lp['hr']=-3; lit(c,linda,lp,t,700,1560,.94,False,side=-1,warm_='#ffe0a0',dark='#2a0810',a=.28,feet=False); mustard(c,610,900,1.3); mustard(c,905,850,1.1); mustard(c,800,1000,.9); counter(c,1300); burger(c,730,1250,.98,1,1,t)
        for q in range(3): c.save(); c.translate(200+q*22,1290-q*42); rr(c,-90,-40,180,42,12,'#ffc070',LN,10); c.restore()
    scene(c,'grill',f,t)
def mouthful(c,t,a,d):
    e=env_(t,'linda')
    def f(c):
        ch=math.sin(a*17); lp=guilty(a,t,e*.6 if e>.07 else -1); lp['eye']=.8; lp['px']=-.4; lp['hy']=3*ch; lp['sq']=1+.008*ch; lit(c,linda,lp,t,480,1640,1.02,False,side=-1,warm_='#ffe0a0',dark='#2a0810',a=.28,feet=False)
        for x in (372,664): c.drawOval(skia.Rect.MakeXYWH(x-62,870+3*ch,124,104),pt('#fbe3d6')); S(c,quad((x-52 if x<500 else x+52,890),(x-76 if x<500 else x+76,926+3*ch),(x-44 if x<500 else x+44,966)),9); c.drawOval(skia.Rect.MakeXYWH(x-34,896,68,44),pt('#ff6f7d',.4))
        mustard(c,430,985,1.3); mustard(c,690,1000,1.2); counter(c,1440); burger(c,560,1400,1.0,1,1,t)
    scene(c,'grill',f,t,dof=True)
def chart(c,t,a,d):
    c.drawPaint(skia.Paint(Shader=lin((0,0),(1080,1920),['#e9f4f8','#b9cfd8']))); z=lerp(1.0,1.07,a/d); c.save(); c.translate(540,900); c.scale(z,z); c.rotate(-3); c.drawRect(skia.Rect.MakeXYWH(-420,-620,860,1100),blur(pt('#1a2a3a',.5),18)); rr(c,-430,-640,860,1100,10,'#fffef6',LN,15); text(c,'OUR DIET',0,-480,150,'#1f8a3a',tf=HAND_); text(c,'(we promise)',0,-400,72,'#1f2a6b',tf=HAND_)
    for q in range(28):
        x,y=-330+(q%7)*110,-310+(q//7)*108; rr(c,x-46,y-46,92,92,8,'#f1f7ea',LN,7); n_=int(28*eo(seg(a,.05,.55))); q<n_ and S(c,skia.Path().moveTo(x-24,y).lineTo(x-6,y+22).lineTo(x+30,y-26),13,'#1f8a3a')
    c.save(); c.translate(-150,450); c.scale(.30,.30); c.translate(-500,-1365); mike(c,P(eye=.6,smirk=1,armR=(690,900),handR=lambda c:(F(c,cub([(-40,0),(-80,-90),(-20,-150),(0,-150),(20,-150),(80,-90),(40,0)],False),'#5fc05a'),S(c,cub([(-40,0),(-80,-90),(-20,-150),(0,-150),(20,-150),(80,-90),(40,0)],False),10)),bendR=1),0); c.restore(); c.save(); c.translate(180,450); c.scale(.30,.30); c.translate(-500,-1365); linda(c,LP(eye=.6,mouth='grin'),0); c.restore()
    for x,y,cc in ((-390,-600,'#e3263e'),(390,-600,'#4f8fe0')): c.drawCircle(x,y,30,pt(LN)); c.drawCircle(x,y,21,pt(cc))
    c.restore()
def broke(c,t,a,d):
    def f(c):
        s_=math.sin(a*9)*.5; p=P(eye=.75,px=-.1,py=.35,smirk=0,mouth='worry',brow=40,brow_a=-14,robe=1,armL=(440,900),bendL=1,armR=(590,900),bendR=1,over=1); p['hr']=lerp(0,-9,ez(seg(a,.1,.5))); p['hy']=6*ez(seg(a,.1,.5)); lit(c,mike,p,t,520,1660,1.0,False,side=-1,warm_='#8fb0ff',dark='#120a2a',a=.40)
        for q,x0 in ((0,410),(1,650)): u=(a*.95+q*.45)%1; c.drawCircle(x0,850+230*u**1.6,15,pt(LN)); c.drawCircle(x0,850+230*u**1.6,10,pt('#8fd6f5'))
        k=ez(seg(a,.35,.6)); h_=2.3*bk(seg(a,.1,.3),1.5)+.01; c.save(); c.translate(530,1150); c.scale(h_,h_); heart(c,0,0,1,1); k>0 and [S(c,skia.Path().moveTo(4,-30).lineTo(-9,-30+20*k).lineTo(9,-30+36*k).lineTo(-6,-30+54*k).lineTo(2,-30+74*k),w_,cc_) for w_,cc_ in ((13,LN),(6,'#ffe9d2'))]; c.restore()
    scene(c,'grill',f,t,dof=True); dark(c,540,860,900,.8,'#0a0820')
def heyy(c,t,a,d):
    def f(c):
        e=env_(t,'boss'); w_=math.sin(a*16); b=P(guy=BOB,eye=.62,px=.35,smirk=0 if e>.07 else 1,mouth='talk' if e>.07 else 'smirk',m=e,brow=24,armR=(745+18*w_,640),bendR=-1,handR='open',armL=(420,980),over=1); b['hr']=5+3*w_; lit(c,mike,b,t,500,1620,1.0,False,side=-1,warm_='#ffe0a0',dark='#2a0810',a=.30,feet=False); rr(c,-300,1370,1700,50,6,'#f3efe6',LN,14); rr(c,-300,1415,1700,460,4,'#e3263e',LN,14); [c.drawRect(skia.Rect.MakeXYWH(x,1422,70,450),pt('#ffffff',.9)) for x in range(-300,1400,140)]; burger(c,850,1366,.5)
    scene(c,'grill',f,t,dof=True)
def turn(c,t,a,d):   # she turns her head, very slowly
    g=ez(seg(a,.08,d*.8))
    def f(c): lp=guilty(a,t,-1); lp.update(eye=lerp(.8,.42,g),px=lerp(-.8,.75,g),brow=lerp(20,4,g),brow_a=26*g,mouth='lips'); lp['hr']=lerp(-6,8,g); lit(c,linda,lp,t,480,1640,1.02,False,side=-1,warm_='#ffe0a0',dark='#2a0810',a=.30,feet=False); mustard(c,430,985,1.3); mustard(c,690,1000,1.2); counter(c,1460); burger(c,560,1420,1.0,1,1,t)
    scene(c,'grill',f,t,dof=True); dark(c,540,820,1000,.5*g,'#1c0408')
def month(c,t,a,d):  # the wall of fame
    c.drawPaint(pt('#a82c3a')); [c.drawRect(skia.Rect.MakeXYWH(x,y,120,120),pt('#ffffff',.08)) for y in range(0,1960,240) for x in range((y//240%2)*120,1200,240)]; z=lerp(1.0,1.12,ez(a/d)); c.save(); c.translate(540,800); c.scale(z,z); c.rotate(2); c.drawRect(skia.Rect.MakeXYWH(-370,-470,760,1010),blur(pt('#1c0408',.6),20)); rr(c,-380,-490,760,1010,16,'#ffc857',LN,18); rr(c,-326,-436,652,902,8,'#fff6de',LN,11); text(c,'CUSTOMER',0,-346,96,'#b3122b'); text(c,'OF THE YEAR',0,-262,82,'#b3122b'); c.save(); q=skia.Path(); q.addRect(skia.Rect.MakeLTRB(-270,-226,270,300)); c.clipPath(q); c.drawPaint(skia.Paint(Shader=rad((0,0),460,['#fff0a0','#ff9d2e']))); rays(c,0,40,'#ffffff',.3,t,14); c.save(); c.translate(0,560); c.scale(.72,.72); c.translate(-560,-1365); mike(c,P(eye=.6,smirk=0,mouth='talk',m=.9,brow=30,armL=(300,660),armR=(760,660),bendL=1,bendR=-1,handL='open',handR='open',over=1),t); c.restore(); burger(c,-10,250,.62); c.restore(); S(c,q,13); text(c,'MIKE',0,424,140,'#1f2a6b',tf=HAND_); c.restore(); [star_(c,x,y,(a*1.6+q*.3)%1,.9) for q,(x,y) in enumerate(((150,330),(930,420),(180,1280),(900,1240)))]
def caught(c,t,a,d):
    def f(c): g=ez(seg(a,.05,.25)); p=P(eye=.9,px=lerp(.2,-.8,g),smirk=1,mouth='smirk',brow=40,sweat=1.4,robe=1,armL=(400,1000),armR=(700,980),noblink=1); p['hx']=2*math.sin(a*60); lit(c,mike,p,t,520,1660,1.02,False,side=-1,warm_='#ffe0a0',dark='#2a0810',a=.32)
    scene(c,'grill',f,t,dof=True)
def fin(c,t,a,d):
    def f(c):
        b=P(guy=BOB,eye=.35,px=.0,smirk=1,mouth='smirk',brow=10,armR=(706,985),bendR=1); lit(c,mike,b,t,540,1400,.66,False,side=-1,warm_='#ffe0a0',dark='#2a0810',a=.34,feet=False); rr(c,-300,1290,1700,46,6,'#f3efe6',LN,14); rr(c,-300,1330,1700,200,4,'#e3263e',LN,14); [c.drawRect(skia.Rect.MakeXYWH(x,1337,70,190),pt('#ffffff',.9)) for x in range(-300,1400,140)]
        lit(c,dog,DG(eye=.5,px=-.3,hat=1,tail=18*math.sin(t*12)),t,600,1840,.34,True,side=-1,a=.3); burger(c,520,1846,.16,1)
        lp=LP(eye=.40,px=.8,mouth='lips',brow=2,brow_a=26,armL=(400,1000),armR=(640,930),bendR=1,hr=6,noblink=1); lit(c,linda,lp,t,250,1790,.94,False,side=-1,warm_='#ffe0a0',dark='#2a0810',a=.30); mustard(c,205,1140,1.2); mustard(c,410,1150,1.1); burger(c,390,1470,.42,1,0,t); g=ez(seg(a,.75,1.5)); p=P(eye=.9,px=-.7,smirk=1,mouth='smirk',brow=44,sweat=1.5,robe=1,armL=(400,1000),armR=(700,980),noblink=1,footL=(412+50*math.sin(a*26)*(g>0 and g<1),1362),footR=(582-50*math.sin(a*26)*(g>0 and g<1),1360)); p['hr']=5*g; lit(c,mike,p,t,lerp(830,1150,g),1790,.94,True,side=-1,warm_='#ffe0a0',dark='#2a0810',a=.32)
    scene(c,'grill',f,t)
    if a>.18: k=bk(cl((a-.18)/.16),1.0); c.save(); c.translate(540,480); c.scale(k,k); text(c,'WHO CHEATED',0,-20,124,'#ffffff','#050505',34,sh=9); text(c,'FIRST?',0,120,168,'#ffe14a','#050505',40,sh=10); c.restore()
w1=lambda f,*k:(lambda c,t,a,d:f(c,t,a,d,*k))
INS_=dict(bhook=w1(bed,'hook'),clk=clk,bgo=w1(bed,'go'),tip=tip,bback=w1(bed,'back'),follow=follow,wide=wide,hor0=w1(hor,0),hor1=w1(hor,1),sbig=w1(sil_,'big'),stalk=w1(sil_,'talk'),ssauce=w1(sil_,'sauce'),rage=rage,kick=kick,boo=boo,feast=feast,mouthful=mouthful,chart=chart,broke=broke,heyy=heyy,turn=turn,month=month,caught=caught,fin=fin)
W0=(630,960)
EDL_=[
(0,'bhook',(540,930,1.0,-5),(520,900,1.12,-3),'s','',1420),
(.42,'bhook',(520,900,1.12,-3),V(300,810,1.9,-7,720),'c','',1420),
(.92,'clk',None,None,'s','zoom',1420),
(1.86,'bgo',(520,930,1.05,4),(500,930,1.12,2),'s','cut',1420),
(2.66,'tip',(480,1040,1.0,0),(580,1030,1.08,-1),'s','whipr',1560),
(3.42,'bback',V(300,820,1.55,-6,720),V(300,820,1.7,-3,720),'s','fade',1480),
(4.74,'bback',V(300,820,1.7,-3,720),V(320,850,2.35,3,740),'c','',1480),
(5.36,'bback',V(690,800,1.5,5,720),V(690,800,1.62,3,720),'s','whipr',1480),
(5.84,'follow',(540,1040,1.0,-1),(560,1040,1.10,1),'s','whipl',1560),
(7.18,'wide',(560,1040,.98,0),(600,1030,1.06,0),'s','whipr',1700),
(8.02,'hor0',V(430,800,1.35,-4),V(440,800,1.55,-1),'c','',1480),
(8.88,'stalk',V(*W0,1.45,2,780),V(*W0,1.58,0,780),'s','whipr',1480),
(9.98,'sbig',V(*W0,1.50,-2,780),V(*W0,1.62,0,780),'s','',1480),
(10.62,'hor0',V(430,800,1.7,3),V(430,800,1.95,0),'s','whipl',1480),
(11.22,'ssauce',V(*W0,1.45,0,780),V(*W0,1.62,-2,780),'s','whipr',1480),
(12.36,'hor1',V(430,820,1.5,0),V(430,850,2.0,-4),'c','cut',1520),
(13.36,'rage',V(520,830,1.15,-2),V(520,830,1.75,3),'x','cut',1520),
(14.34,'kick',(520,1080,1.0,-3),(560,1080,1.10,1),'s','cut',1620),
(14.94,'boo',V(520,850,1.25,3),V(520,850,1.42,-2),'s','flash',1480),
(15.98,'feast',(560,1040,1.0,0),(620,1040,1.12,0),'s','cut',1560),
(16.50,'mouthful',V(510,880,1.35,0),V(510,880,1.48,0),'s','cut',1520),
(17.26,'chart',None,None,'s','zoom',1560),
(17.94,'broke',V(520,880,1.15,-2),V(520,900,1.35,1),'s','fade',1520),
(19.40,'feast',(620,1040,1.12,0),(620,1040,1.15,0),'s','cut',1560),
(19.76,'heyy',V(510,820,1.25,3),V(510,820,1.40,0),'s','whipl',1480),
(20.30,'turn',V(510,880,1.30,0),V(510,880,1.42,0),'s','cut',1520),
(20.64,'month',None,None,'s','whipr',1560),
(21.42,'caught',V(520,860,1.4,0),V(520,860,1.65,0),'c','whipl',1480),
(21.98,'fin',(540,1000,1.0,0),(540,990,1.05,0),'s','cut',1560)]
setup(TL,EDL_,INS_,{'three','A.M.,','bed.','sweaty.','smiling.','followed','man.','big?','biggest','sauce?','Everywhere!','mind.','cheating','me!','diet.','heartbroken.','Mike!','usual?'},
 shk=dict(rage=lambda t,a:3+6*a,kick=lambda t,a:26*max(0,1-abs(a-.22)/.3)**2,boo=lambda t,a:14*max(0,1-a/.4)**2,hor1=lambda t,a:2),fast=[(14.34,14.94,5),(5.84,7.18,2),(2.66,3.42,2)],capend={'bed.':3.40,'smiling.':5.80,'Everywhere!':13.3,'diet.':17.90,'usual?':21.40,'heartbroken.':19.39,'me!':15.96})
if __name__=='__main__': main()
