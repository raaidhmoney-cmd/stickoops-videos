from film import *
LN='#241a33'
def surf(fn,w=1680,h=2320,bs=1.3,ox=300,oy=200):
    s=skia.Surface(int(w*bs),int(h*bs)); c=s.getCanvas(); c.scale(bs,bs); c.translate(ox,oy); fn(c,random.Random(7)); im=s.makeImageSnapshot()
    q=skia.Surface(im.width()//2,im.height()//2); q.getCanvas().drawImageRect(im,skia.Rect.MakeWH(im.width()//2,im.height()//2),LQ,skia.Paint(ImageFilter=skia.ImageFilters.Blur(5,5)))
    return im,q.makeImageSnapshot(),skia.Rect.MakeXYWH(-ox,-oy,w,h)
def L(c,x0,y0,x1,y1,w,cc,ow=0):
    if ow: c.drawLine(x0,y0,x1,y1,pt(LN,1,StrokeWidth=w+ow,StrokeCap=skia.Paint.kRound_Cap))
    c.drawLine(x0,y0,x1,y1,pt(cc,1,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap))
def grad(c,y0,y1,cols,pos=None): c.drawRect(skia.Rect.MakeLTRB(-300,y0,1380,y1),skia.Paint(Shader=lin((0,y0),(0,y1),cols,pos)))
def glow(c,x,y,r,cc,a): c.drawCircle(x,y,r,skia.Paint(Shader=rad((x,y),r,[(cc,a),(cc,a*.35),(cc,0)],[0,.4,1]),BlendMode=skia.BlendMode.kScreen))
def vign(c,cc='#0a0618',a=.55): c.drawPaint(skia.Paint(Shader=rad((540,900),1350,[(cc,0),(cc,0),(cc,a)],[0,.5,1])))
def tiles(c,y0,a,b,n=9,ln=LN):
    c.drawRect(skia.Rect.MakeLTRB(-300,y0,1380,2120),pt(a)); ys=[y0]; st=34
    while ys[-1]<2120: ys.append(ys[-1]+st); st*=1.34
    for r,(p,q) in enumerate(zip(ys,ys[1:])):
        f=lambda y:1+(y-y0)/620
        for i in range(-24,24):
            if (i+r)%2: continue
            w=112; z=skia.Path(); z.moveTo(540+i*w*f(p),p); z.lineTo(540+(i+1)*w*f(p),p); z.lineTo(540+(i+1)*w*f(q),q); z.lineTo(540+i*w*f(q),q); z.close(); F(c,z,b)
    c.drawRect(skia.Rect.MakeLTRB(-300,y0,1380,y0+150),skia.Paint(Shader=lin((0,y0),(0,y0+150),[('#000000',.35),('#000000',0)]))); c.drawLine(-300,y0,1380,y0,pt(ln,1,StrokeWidth=8))
def bottle(c,x,y,cc,h=110):
    p=skia.Path(); p.addRoundRect(skia.Rect.MakeXYWH(x-20,y-h*.62,40,h*.62),9,9); q=skia.Path(); q.addRect(skia.Rect.MakeXYWH(x-8,y-h,16,h*.5)); p=skia.Op(p,q,skia.PathOp.kUnion_PathOp); F(c,p,cc); S(c,p,6,LN); c.drawRect(skia.Rect.MakeXYWH(x-15,y-h*.40,30,h*.2),pt('#fff6de')); c.drawLine(x-12,y-h*.55,x-12,y-10,pt('#ffffff',.45,StrokeWidth=5))
def plant(c,x,y,s=1,pot='#d9643a'):
    c.save(); c.translate(x,y); c.scale(s,s)
    for i,(a,l) in enumerate(((-78,300),(-52,380),(-28,430),(-4,470),(20,430),(46,390),(72,310),(-64,220),(60,230),(10,330))):
        r=math.radians(a); ex,ey=l*math.sin(r)*.9,-110-l*math.cos(r)*.9; mx,my=l*.35*math.sin(r),-120-l*.62; nx,ny=math.cos(r)*46,math.sin(r)*46
        z=skia.Path(); z.moveTo(0,-90); z.quadTo(mx-nx,my-ny,ex,ey); z.quadTo(mx+nx,my+ny,0,-90); z.close(); F(c,z,('#2f9e57','#3cb868','#248049')[i%3]); S(c,z,8,LN); S(c,quad((0,-90),(mx,my),(ex*.9,ey*.9)),4,'#1c6a3b')
    z=cub([(-92,-130),(-60,-122),(60,-122),(92,-130),(84,-60),(74,-20),(62,0),(30,8),(-30,8),(-62,0),(-74,-20),(-84,-60),(-92,-130)],True); F(c,z,pot); S(c,z,10,LN); rr(c,-104,-146,208,40,12,pot,LN,10); c.drawLine(-60,-90,-48,-20,pt('#ffffff',.35,StrokeWidth=12,StrokeCap=skia.Paint.kRound_Cap)); c.restore()
def cafe(c,r):
    grad(c,-200,1300,['#f6b24d','#f9c877','#fbdca0'])
    for y in range(-180,1040,58):
        for x in range(-300+(29 if (y//58)%2 else 0),1380,116): c.drawRoundRect(skia.Rect.MakeXYWH(x+3,y+3,110,52),6,6,pt('#c96f2f',.10 if r.random()<.6 else .22))
    c.drawRect(skia.Rect.MakeLTRB(-300,1020,1380,1300),pt('#8d4b2e')); L(c,-300,1020,1380,1020,16,'#b86c43',10)
    for x in range(-280,1400,120): rr(c,x,1060,96,200,8,'#7c3f26','#5a2a18',6)
    # big window
    rr(c,-60,250,560,640,20,'#fff4de',LN,10); c.save(); c.clipRect(skia.Rect.MakeXYWH(-30,280,500,580)); c.drawRect(skia.Rect.MakeXYWH(-30,280,500,580),skia.Paint(Shader=lin((0,280),(0,860),['#6fc7f2','#c9efff'])))
    for x,y in ((60,360),(320,330)): 
        for d in ((0,0,44),(44,10,36),(-42,12,32)): c.drawCircle(x+d[0],y+d[1],d[2],pt('#ffffff'))
    for x,w,h,cc in ((-30,120,330,'#f28f6b'),(90,110,400,'#8fb7e8'),(200,130,290,'#f7d56b'),(330,150,370,'#b58be0')):
        c.drawRect(skia.Rect.MakeXYWH(x,780-h+80,w,h),pt(cc)); c.drawRect(skia.Rect.MakeXYWH(x,780-h+80,w,h),pt(LN,.6,Style=skia.Paint.kStroke_Style,StrokeWidth=5))
        for yy in range(int(890-h),800,56):
            for xx in range(x+16,x+w-24,40): c.drawRect(skia.Rect.MakeXYWH(xx,yy,22,30),pt('#fff8d8',.85))
    c.drawRect(skia.Rect.MakeXYWH(-30,800,500,60),pt('#6cae5e')); c.restore(); L(c,220,270,220,870,14,'#fff4de',10); L(c,-40,560,480,560,14,'#fff4de',10); rr(c,-90,884,620,38,10,'#fff4de',LN,9)
    for i in range(7):
        z=skia.Path(); x=-80+i*86; z.moveTo(x,210); z.lineTo(x+86,210); z.lineTo(x+86,300); z.quadTo(x+43,350,x,300); z.close(); F(c,z,'#e2524f' if i%2 else '#fff8ea'); S(c,z,8,LN)
    # menu board and shelves
    rr(c,640,270,340,300,16,'#2b4038',LN,12); rr(c,656,286,308,268,8,'#33513f'); text(c,'COFFEE',810,352,54,'#fff4de'); 
    for i,(a,b) in enumerate((('LATTE','$5'),('MOCHA','$6'),('LIES','$500'))): text(c,a,748,416+i*52,36,'#ffd98a'); text(c,b,900,416+i*52,36,'#ffffff')
    for y in (740,920):
        rr(c,610,y,420,26,8,'#7c3f26',LN,9)
        for i in range(5): 
            x=656+i*82
            if (i+y)%2: bottle(c,x,y,('#d9643a','#3cb5a0','#ffd15c')[i%3],104)
            else: rr(c,x-28,y-56,52,54,10,('#ffffff','#8fd2d6')[i%2],LN,7); c.drawCircle(x+30,y-30,14,pt(LN,1,Style=skia.Paint.kStroke_Style,StrokeWidth=8))
    tiles(c,1300,'#f3e3c4','#c9623f')
    for x in (150,560,940):
        L(c,x,-200,x,120,5,LN); z=cub([(x-70,200),(x-66,140),(x-36,112),(x,112),(x+36,112),(x+66,140),(x+70,200),(x+30,212),(x-30,212),(x-70,200)],True); F(c,z,'#2f8f88'); S(c,z,9,LN); c.drawCircle(x,208,24,pt('#fff2b8')); glow(c,x,230,430,'#ffdf98',.55)
    vign(c,'#3a1408',.5)
def bar(c,r):
    grad(c,-200,1300,['#241046','#4a1f78','#7a2f8f'])
    for x in range(-300,1400,70): c.drawLine(x,-200,x,1300,pt('#000000',.12,StrokeWidth=8))
    rr(c,330,330,720,560,20,'#3b1a2e',LN,12); c.drawRect(skia.Rect.MakeXYWH(350,350,680,520),skia.Paint(Shader=rad((690,600),480,['#ffb45c','#c5503f','#5a1f4a'])))
    for y in (510,690,870):
        rr(c,344,y,692,24,6,'#7c3f26',LN,8)
        for i in range(9): bottle(c,392+i*74,y,r.choice(('#3cb5a0','#ffd15c','#ff6b6b','#7fb2ff','#b983dc','#9ede6b')),r.choice((104,122,136)))
    # neon cocktail + heart
    def neon(p,cc): 
        for w,a in ((40,.18),(22,.35),(12,1)): c.drawPath(p,pt(cc,a,Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join))
        c.drawPath(p,pt('#ffffff',.9,Style=skia.Paint.kStroke_Style,StrokeWidth=4))
    z=skia.Path(); z.moveTo(-20,360); z.lineTo(200,360); z.lineTo(90,500); z.close(); z.moveTo(90,500); z.lineTo(90,640); z.moveTo(30,644); z.lineTo(150,644); neon(z,'#33e6ff')
    neon(cub([(90,320),(20,280),(30,226),(62,226),(80,226),(90,240),(90,252),(90,240),(100,226),(118,226),(150,226),(160,280),(90,320)],True),'#ff4fa3'); glow(c,90,420,520,'#ff4fa3',.35); glow(c,700,560,620,'#ffb45c',.45)
    c.drawRect(skia.Rect.MakeLTRB(-300,1010,1380,1310),skia.Paint(Shader=lin((0,1010),(0,1310),['#8a4a2c','#4e2417']))); rr(c,-320,970,1720,56,14,'#c47a44',LN,11); c.drawLine(-300,984,1380,984,pt('#ffd9a0',.7,StrokeWidth=7))
    for x in range(-270,1400,170): rr(c,x,1056,136,206,10,'#6b3417','#3a190e',7)
    tiles(c,1300,'#3a2358','#5a3585'); vign(c,'#080314',.7)
def gym(c,r):
    grad(c,-200,1300,['#0f6f8a','#29a3b5','#7fd8d2'])
    for i in range(3): rr(c,-90+i*400,280,360,620,14,'#e8fbff',LN,11); c.drawRect(skia.Rect.MakeXYWH(-72+i*400,298,324,584),skia.Paint(Shader=lin((0,298),(0,882),['#bfeef2','#79c5d2']))); c.drawLine(120+i*400,310,-20+i*400,700,pt('#ffffff',.6,StrokeWidth=26)); 
    rr(c,-300,150,1700,76,0,'#ff5d3d',LN,9); text(c,'NO PAIN  NO GAIN  NO PAIN  NO GAIN',540,208,52,'#ffffff')
    for y in (1010,1150):
        rr(c,-300,y,1700,30,6,'#3c4454',LN,9)
        for i in range(12):
            x=-230+i*140; cc=('#ff5d3d','#ffd15c','#5bd08a')[i%3]; L(c,x-30,y-34,x+30,y-34,14,'#aeb9c4',8); rr(c,x-52,y-66,30,62,8,cc,LN,7); rr(c,x+22,y-66,30,62,8,cc,LN,7)
    tiles(c,1300,'#46506a','#525d7a'); vign(c,'#04202a',.5)
def shop(c,r):
    grad(c,-200,1300,['#fdf6e0','#ffeab8','#ffd98a'])
    for y in (430,620,810,1000,1190):
        c.drawRect(skia.Rect.MakeLTRB(-300,y-160,1380,y),pt('#e9b96a')); x=-300
        while x<1380:
            w=r.uniform(52,96); h=r.uniform(86,138); cc=r.choice(('#e2524f','#3cb5a0','#4f8fe0','#ffd15c','#b983dc','#ff9d4d','#7ccf5f')); rr(c,x+3,y-h,w-6,h,7,cc,LN,6); c.drawRect(skia.Rect.MakeXYWH(x+10,y-h*.62,w-20,h*.3),pt('#ffffff',.85)); x+=w
        rr(c,-320,y,1720,30,4,'#ffffff',LN,8)
        for q in range(-280,1380,130): rr(c,q,y+3,56,24,4,'#ffe14a')
    rr(c,360,110,360,120,14,'#2f7d4a',LN,11); text(c,'AISLE 5',540,192,66,'#ffffff'); tiles(c,1300,'#fbf3e4','#dfe9ee'); vign(c,'#402008',.4)
def pool(c,r):
    grad(c,-200,760,['#2aa7ee','#8fdcff','#fff0c4']); c.drawCircle(860,240,96,pt('#fff6c0')); glow(c,860,240,520,'#fff2a0',.8)
    for x,y in ((120,260),(480,150)): 
        for d in ((0,0,60),(62,14,48),(-60,16,44),(20,-30,40)): c.drawCircle(x+d[0],y+d[1],d[2],pt('#ffffff'))
    grad(c,740,1010,['#1b8fd0','#35c6e6']); 
    for i in range(40): x=r.uniform(-300,1380); y=r.uniform(750,1000); c.drawLine(x,y,x+r.uniform(30,110),y,pt('#ffffff',.55,StrokeWidth=5,StrokeCap=skia.Paint.kRound_Cap))
    for x,s in ((-60,1.0),(1130,1.15)):
        S(c,quad((x,1300),(x+30*s,900),(x+90*(1 if x<0 else -1),520)),62,LN); S(c,quad((x,1300),(x+30*s,900),(x+90*(1 if x<0 else -1),520)),44,'#b5763f'); tx=x+90*(1 if x<0 else -1)
        for a in (-160,-125,-90,-55,-20,20,200): 
            q=math.radians(a); z=skia.Path(); z.moveTo(tx,520); z.quadTo(tx+170*math.cos(q)+40,520+200*math.sin(q)-60,tx+330*math.cos(q),560+230*math.sin(q)+90); z.quadTo(tx+130*math.cos(q),540+140*math.sin(q)+20,tx,520); z.close(); F(c,z,'#2fae5c'); S(c,z,8,LN)
    c.drawRect(skia.Rect.MakeLTRB(-300,1000,1380,2120),skia.Paint(Shader=lin((0,1000),(0,2120),['#ffe6a8','#f2c677']))); c.drawLine(-300,1000,1380,1000,pt(LN,1,StrokeWidth=8))
    for i in range(160): c.drawCircle(r.uniform(-300,1380),r.uniform(1020,2100),r.uniform(2,6),pt('#c98f45',.5))
    vign(c,'#5a2a08',.3)
def hall(c,r):
    grad(c,-200,1300,['#1d2350','#343a7c','#5056a0'])
    for x in range(-300,1400,120): c.drawRect(skia.Rect.MakeXYWH(x,-200,60,1500),pt('#ffffff',.05))
    c.drawRect(skia.Rect.MakeLTRB(-300,1040,1380,1300),pt('#252a5c')); L(c,-300,1040,1380,1040,18,'#6a70c0',10); 
    rr(c,150,300,150,150,12,'#ffd15c',LN,9); rr(c,170,320,110,110,6,'#2b3a6b'); text(c,'7B',225,396,58,'#ffffff')
    tiles(c,1300,'#4b2f4f','#6b4468'); glow(c,225,140,600,'#ffd98a',.5); L(c,225,-200,225,60,5,LN); c.drawCircle(225,96,40,pt('#fff0b8')); c.drawCircle(225,96,40,pt(LN,1,Style=skia.Paint.kStroke_Style,StrokeWidth=9)); vign(c,'#05061a',.65)
def cashpile(c,x,y,n,s=1,seed=1):
    r=random.Random(seed); c.save(); c.translate(x,y); c.scale(s,s)
    for row in range(n):
        for i in range(n-row):
            px=(i-(n-row-1)/2)*112+r.uniform(-7,7); py=-row*50; rr(c,px-54,py-48,108,48,7,'#5ec46d',LN,7); c.drawRect(skia.Rect.MakeXYWH(px-13,py-48,26,48),pt('#fff3c4')); c.drawLine(px-46,py-34,px-18,py-34,pt('#2f8a45',1,StrokeWidth=4)); c.drawLine(px+18,py-16,px+46,py-16,pt('#2f8a45',1,StrokeWidth=4))
    c.restore()
def lair(c,r):
    grad(c,-200,1300,['#3d0f3f','#8b1f5b','#e0563f'])
    for x in range(-300,1400,96): 
        for y in range(-180,1040,96): z=skia.Path(); z.moveTo(x+48,y); z.lineTo(x+96,y+48); z.lineTo(x+48,y+96); z.lineTo(x,y+48); z.close(); c.drawPath(z,pt('#ffd15c',.10,Style=skia.Paint.kStroke_Style,StrokeWidth=5))
    rr(c,230,250,620,380,18,'#15151d',LN,14); c.drawRect(skia.Rect.MakeXYWH(252,272,576,336),skia.Paint(Shader=lin((252,272),(828,608),['#19c1c9','#5a3ff0','#ff4fa3']))); text(c,'LOYALTY FUND',540,420,70,'#ffffff',LN,18); text(c,'$10,000',540,540,120,'#ffe14a',LN,24)
    for x in (110,970): rr(c,x-60,320,120,330,14,'#23202e',LN,10); c.drawCircle(x,420,36,pt('#5a5570')); c.drawCircle(x,550,50,pt('#5a5570')); c.drawCircle(x,420,14,pt(LN)); c.drawCircle(x,550,20,pt(LN))
    c.drawRect(skia.Rect.MakeLTRB(-300,1040,1380,1300),pt('#5a1f3f')); L(c,-300,1040,1380,1040,18,'#ffc857',10)
    z=cub([(120,1010),(160,820),(300,800),(540,800),(780,800),(920,820),(960,1010),(1010,1010),(1030,1060),(1020,1240),(700,1270),(380,1270),(60,1240),(50,1060),(70,1010),(120,1010)],True); F(c,z,'#7a35c9'); S(c,z,13,LN); S(c,quad((540,820),(536,960),(540,1080)),8,'#4e1f8c'); S(c,quad((130,1080),(540,1110),(950,1080)),10,'#4e1f8c')
    tiles(c,1300,'#f4c34f','#ffe39a'); cashpile(c,-40,1390,5,1.05,2); cashpile(c,1130,1400,5,1.05,5)
    for x in (540,): c.drawCircle(x,60,92,pt('#d8dcf0')); 
    for i in range(7): c.drawCircle(540,60,92-0,pt(LN,.35,Style=skia.Paint.kStroke_Style,StrokeWidth=3)); c.drawOval(skia.Rect.MakeXYWH(540-i*14,-32,i*28,184),pt(LN,.4,Style=skia.Paint.kStroke_Style,StrokeWidth=4)); c.drawLine(450,-10+i*23,630,-10+i*23,pt(LN,.35,StrokeWidth=4))
    c.drawCircle(540,60,92,pt(LN,1,Style=skia.Paint.kStroke_Style,StrokeWidth=11)); L(c,540,-200,540,-36,6,LN); glow(c,540,440,900,'#ff9adf',.35); vign(c,'#1a0418',.55)
def layer(kind):
    W2=3000; s=skia.Surface(W2,2320); c=s.getCanvas(); r=random.Random({'far':1,'mid':2,'near':3}[kind]); c.translate(0,200)
    if kind=='far':
        x=0
        while x<W2: w=r.uniform(150,260); h=r.uniform(420,820); c.drawRect(skia.Rect.MakeXYWH(x,1240-h,w,h),pt('#2b2f6e')); [c.drawRect(skia.Rect.MakeXYWH(xx,yy,16,24),pt('#ffd98a',.55)) for yy in range(int(1270-h),1200,52) for xx in range(int(x+20),int(x+w-24),38) if r.random()<.35]; x+=w-4
    if kind=='mid':
        x=0; k=0
        while x<W2:
            w=r.uniform(330,440); h=r.uniform(720,980); cc=('#8a3f5e','#3f5a93','#7a4a93','#a35a43')[k%4]; y=1300-h; c.drawRect(skia.Rect.MakeXYWH(x,y,w,h),skia.Paint(Shader=lin((0,y),(0,1300),[cc,'#2a1f4a']))); c.drawRect(skia.Rect.MakeXYWH(x,y,w,h),pt(LN,1,Style=skia.Paint.kStroke_Style,StrokeWidth=9)); rr(c,x-12,y-26,w+24,44,6,'#d9c4e8',LN,9)
            for yy in range(int(y+70),940,170):
                for xx in range(int(x+44),int(x+w-90),130): on=r.random()<.5; rr(c,xx,yy,76,104,6,'#ffdf8a' if on else '#27305e',LN,8); c.drawLine(xx+38,yy,xx+38,yy+104,pt(LN,1,StrokeWidth=6)); on and glow(c,xx+38,yy+52,130,'#ffcf70',.3)
            rr(c,x+w*.5-62,1070,124,230,10,'#3a1f2e',LN,10); c.drawCircle(x+w*.5+38,1190,9,pt('#ffd15c'))
            for i in range(5): z=skia.Path(); q=x+30+i*(w-60)/5; z.moveTo(q,990); z.lineTo(q+(w-60)/5,990); z.lineTo(q+(w-60)/5,1040); z.quadTo(q+(w-60)/10,1074,q,1040); z.close(); F(c,z,'#ff7a6b' if i%2 else '#fff0dc'); S(c,z,7,LN)
            x+=w+14; k+=1
        c.drawRect(skia.Rect.MakeXYWH(0,1300,W2,900),skia.Paint(Shader=lin((0,1300),(0,1750),['#6a6f9c','#3b3f6a']))); c.drawLine(0,1300,W2,1300,pt(LN,1,StrokeWidth=9))
        for i in range(0,W2,240): c.drawLine(i,1300,i-90,1560,pt(LN,.6,StrokeWidth=6))
        c.drawRect(skia.Rect.MakeXYWH(0,1560,W2,30),pt('#9aa0cc')); c.drawLine(0,1560,W2,1560,pt(LN,1,StrokeWidth=8)); c.drawLine(0,1592,W2,1592,pt(LN,1,StrokeWidth=8)); c.drawRect(skia.Rect.MakeXYWH(0,1596,W2,700),pt('#262a4c'))
        for i in range(0,W2,330): rr(c,i,1720,180,22,6,'#ffe14a')
    if kind=='near':
        for x in range(260,W2,760):
            L(c,x,1640,x,420,26,'#20243f',14); S(c,quad((x,430),(x,340),(x+96,340)),30,LN); S(c,quad((x,430),(x,340),(x+96,340)),16,'#20243f'); z=skia.Path(); z.moveTo(x+50,350); z.lineTo(x+150,350); z.lineTo(x+126,306); z.lineTo(x+74,306); z.close(); F(c,z,'#20243f'); S(c,z,9,LN); c.drawCircle(x+100,362,24,pt('#fff2b8')); 
            q=skia.Path(); q.moveTo(x+70,370); q.lineTo(x+130,370); q.lineTo(x+400,1620); q.lineTo(x-200,1620); q.close(); c.drawPath(q,skia.Paint(Shader=lin((0,370),(0,1620),[('#ffe9a0',.42),('#ffe9a0',.03)]),AntiAlias=True)); glow(c,x+100,362,300,'#ffe9a0',.8)
    return s.makeImageSnapshot()
