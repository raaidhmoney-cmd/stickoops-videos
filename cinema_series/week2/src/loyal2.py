import loyal as Lo
from loyal import *
TL=json.load(open('/home/claude/toonml/loyal2/tl.json')); D=TL['D']; ENV=TL['env']; LN_=TL['lines']; T0=[l['t0'] for l in LN_]; T1=[l['t1'] for l in LN_]
Lo.TL=TL; Lo.D=D; Lo.CH=Lo.chunks()
Lo.KEY={'model','husband.','one.','two.','three.','married!','passed!','again,','drowning.','wedding','photo.','Again!','bed.','roof.','thousand','Mike.','mom.','sweetie.'}
WT=lambda li,wi:LN_[li]['words'][wi][1]
def spk(t):
    for l in LN_:
        if l['t0']<=t<=l['t1']: return l['spk'] or ''
    return ''
def env_(t,who):
    i=int(t*60); return ENV[min(i,len(ENV)-1)] if spk(t)==who else 0
SHOT=[('cafe',0),('bar',T0[1]-.08),('no',T0[2]-.10),('call',T0[3]-.08),('split',T0[5]-.12),('beach',T0[6]-.08),('drown',T0[7]-.08),('throw',T0[8]-.06),('mom2',T0[9]-.10),('bed',T0[10]-.08),('roof',T0[12]-.08),('broke',T0[13]-.10),('street',WT(13,4)-.10),('hall',T0[14]-.10),('mike',T0[15]-.08),('girl',T0[16]-.06),('huh',T0[17]-.06),('mom',WT(17,1)-.08),('three',T0[18]-.10),('react',T1[18]+.12)]
CUT2=[s[1] for s in SHOT]+[D]
Lo.HOLD[:]=CUT2
OLD=dict(cafe=0,bar=1,no=2,call=9,street=10,hall=11,mike=12)
OC=list(Lo.CUTS)+[Lo.TL['D']]; ODUR={k:([0,2.55,3.88,5.88,8.58,9.28,9.98,10.72,11.86,14.66,16.08,18.5,19.98,21.40,22.56,23.96][v+1]-[0,2.55,3.88,5.88,8.58,9.28,9.98,10.72,11.86,14.66,16.08,18.5,19.98,21.40,22.56,23.96][v]) for k,v in OLD.items()}
_cap=Lo.captions
def reuse(c,name,a,d,t,who):
    i=OLD[name]; o=ODUR[name]; aa=min(a*(o/d if name in('cafe','hall','bar') else 1),o-.012); Lo.captions=lambda *k:None; Lo.env=lambda q:env_(t,who); Lo.frame2(c,Lo.CUTS[i]+aa); Lo.captions=_cap
# ------------------------------------------------------------ new places
def roof(c,r):
    grad(c,-200,1500,['#0d1244','#2b2f80','#7a4fa8','#f08a8a'],[0,.4,.75,1])
    for _ in range(90): c.drawCircle(r.uniform(-300,1380),r.uniform(-200,900),r.uniform(1.5,4),pt('#ffffff',r.uniform(.4,1)))
    c.drawCircle(300,330,170,pt('#fff6d8')); [c.drawCircle(300+x,330+y,s,pt('#ecdcae')) for x,y,s in ((-60,-30,30),(40,50,42),(60,-70,20),(-30,80,18))]; glow(c,300,330,700,'#fff3c4',.55)
    x=-300
    while x<1380: w=r.uniform(90,170); h=r.uniform(120,330); c.drawRect(skia.Rect.MakeXYWH(x,1120-h,w,h+80),pt('#1b1c50')); [c.drawRect(skia.Rect.MakeXYWH(xx,yy,10,14),pt('#ffd98a',.7)) for yy in range(int(1140-h),1110,30) for xx in range(int(x+12),int(x+w-14),24) if r.random()<.35]; x+=w
    # chimney
    rr(c,800,700,170,420,6,'#a8503c',LN,12); [c.drawLine(806,y,964,y,pt('#6d2c22',1,StrokeWidth=5)) for y in range(740,1100,40)]; rr(c,780,676,210,46,8,'#c96a50',LN,11)
    q=skia.Path(); q.moveTo(-300,1230); q.lineTo(1380,1050); q.lineTo(1380,2120); q.lineTo(-300,2120); q.close(); F(c,q,'#8e3b4f'); c.save(); c.clipPath(q,skia.ClipOp.kIntersect,True)
    for row in range(16):
        for i in range(-6,24):
            x=i*92+(46 if row%2 else 0)-120; y=1235-(x+300)*.107+row*66; z=skia.Path(); z.moveTo(x,y); z.lineTo(x+92,y-10); z.lineTo(x+92,y+50); z.quadTo(x+46,y+96,x,y+58); z.close(); F(c,z,('#b04c5c','#a04255','#bd5a66')[(i*7+row*3)%3]); S(c,z,6,'#5a1f33')
    c.restore(); S(c,quad((-300,1230),(540,1140),(1380,1050)),30,LN); S(c,quad((-300,1230),(540,1140),(1380,1050)),15,'#d9808a'); vign(c,'#05061a',.55)
def bedroom(c,r):
    grad(c,-200,1300,['#7d2350','#b8386a','#f07a86'])
    for y in range(-160,1040,104):
        for x in range(-280+(52 if (y//104)%2 else 0),1400,104): heart(c,x,y,.30,.16) if False else c.drawPath(cub([(x,y+12),(x-20,y-2),(x-18,y-18),(x-8,y-18),(x-2,y-18),(x,y-12),(x,y-9),(x,y-12),(x+2,y-18),(x+8,y-18),(x+18,y-18),(x+20,y-2),(x,y+12)],True),pt('#ffffff',.16))
    c.drawRect(skia.Rect.MakeLTRB(-300,1060,1380,1300),pt('#8a2a55')); L(c,-300,1060,1380,1060,16,'#ffc2c8',10)
    rr(c,760,250,250,330,14,'#ffc857',LN,11); rr(c,784,274,202,282,8,'#fdeedd',LN,7); c.save(); c.clipRect(skia.Rect.MakeXYWH(784,274,202,282)); c.translate(818,330); c.scale(.155,.155); c.translate(-300,60); mike(c,P()); c.translate(520,0); linda(c,LP()); c.restore()
    for x in (-60,): c.save(); c.translate(x,0); L(c,60,930,60,1240,16,'#ffc857',9); z=skia.Path(); z.moveTo(-30,930); z.lineTo(150,930); z.lineTo(112,780); z.lineTo(8,780); z.close(); F(c,z,'#fff0c8'); S(c,z,11); c.restore(); glow(c,0,860,560,'#ffdf98',.7)
    tiles(c,1300,'#8a4a5e','#9c566a'); vign(c,'#2a0618',.6)
def parlor(c,r):
    grad(c,-200,1300,['#2f7f74','#57ab95','#9ad0b4'])
    for x in range(-300,1400,90): c.drawRect(skia.Rect.MakeXYWH(x,-200,44,1500),pt('#ffffff',.07))
    for x,y,w,h in ((-20,260,230,270),(860,300,240,240)):
        rr(c,x,y,w,h,12,'#ffc857',LN,10); rr(c,x+20,y+20,w-40,h-40,6,'#fdeedd',LN,6); cx,cy=x+w/2,y+h/2+20; z=skia.Path(); z.addOval(skia.Rect.MakeXYWH(cx-50,cy-44,100,88)); z.moveTo(cx-46,cy-20); z.lineTo(cx-44,cy-74); z.lineTo(cx-10,cy-42); z.close(); z.moveTo(cx+46,cy-20); z.lineTo(cx+44,cy-74); z.lineTo(cx+10,cy-42); z.close(); F(c,z,'#ff9d4d' if x<0 else '#5a5570'); [c.drawCircle(cx+d,cy-8,8,pt(LN)) for d in (-18,18)]; S(c,quad((cx-10,cy+14),(cx,cy+22),(cx+10,cy+14)),5)
    z=cub([(200,1300),(190,900),(200,640),(540,620),(880,640),(890,900),(880,1300),(700,1330),(380,1330),(200,1300)],True); F(c,z,'#e88a9a'); S(c,z,13,LN)
    for x,y in ((330,760),(540,740),(750,760),(430,880),(650,880)): c.drawCircle(x,y,13,pt('#b8506a')); c.drawCircle(x,y,13,pt(LN,1,Style=skia.Paint.kStroke_Style,StrokeWidth=5))
    tiles(c,1300,'#c98a5a','#d9a070'); glow(c,540,500,900,'#ffe2a8',.35); vign(c,'#08201c',.5)
for n_,f_ in (('roof',roof),('bedroom',bedroom),('parlor',parlor)): setattr(Lo,n_,f_)
def st2(n):
    if n not in Lo.SETS: Lo.st(n) if n!='home' else Lo.ROOMSET()
    return Lo.SETS[n]
Lo_g=Lo.__dict__; [Lo_g.__setitem__(k,v) for k,v in dict(roof=roof,bedroom=bedroom,parlor=parlor).items()]
def W3(c,p,t,x,flip,y=1500,sc=.76,sh=True):
    if sh: shadow(c,x+6,y+4)
    put(c,mom,p,t,x,y,sc,flip)
def drink(c): rr(c,-30,-92,60,84,12,'#ff7ab0',LN,9); c.drawRect(skia.Rect.MakeXYWH(-24,-60,48,46),pt('#ffb0d0')); L(c,8,-86,30,-136,9,'#ffffff',5); c.drawCircle(-24,-96,16,pt('#ff9d2e')); c.drawCircle(-24,-96,16,pt(LN,1,Style=skia.Paint.kStroke_Style,StrokeWidth=6))
def frame_photo(c,x,y,rot,k):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); rr(c,-150,-120,300,240,14,'#ffc857',LN,13); c.save(); c.clipRect(skia.Rect.MakeXYWH(-124,-94,248,188)); c.drawRect(skia.Rect.MakeXYWH(-124,-94,248,188),pt('#bfe6ff')); f=FLIP[0]; FLIP[0]=False; c.translate(-62,150); c.scale(.24,.24); c.translate(-500,-1365+430); mike(c,P(),0); c.translate(500,0); linda(c,LP(),0); FLIP[0]=f; c.restore(); c.drawRect(skia.Rect.MakeXYWH(-124,-94,248,188),pt(LN,1,Style=skia.Paint.kStroke_Style,StrokeWidth=7)); c.restore()
def splash(c,x,y,t,n=9,s=1,seed=0):
    for q in range(n):
        g=(t*1.5+q*.137+seed)%1; an=math.pi*(.12+.76*((q*37)%10)/9); r=170*s; px=x+math.cos(an)*r*g*1.3; py=y-math.sin(an)*r*2.0*g+260*s*g*g; rad_=(16-10*g)*s; c.drawCircle(px,py,rad_+4,pt(LN)); c.drawCircle(px,py,rad_,pt('#dff8ff'))
    for q in range(3):
        g=(t*1.1+q/3)%1; c.drawOval(skia.Rect.MakeXYWH(x-(90+150*g)*s,y-(14+16*g)*s,2*(90+150*g)*s,2*(14+16*g)*s),pt('#ffffff',.8*(1-g),Style=skia.Paint.kStroke_Style,StrokeWidth=8*s))
def tag2(c,s,sub,a,y=170):
    k=lerp(.6,1,bk(cl(a/.14),2.6)); c.save(); c.translate(540,y); c.rotate(-3); c.scale(k,k); text(c,s,0,50,150,'#ffffff','#e3263e',46); c.restore()
    if a>.35: k=bk(cl((a-.35)/.14),2.4); c.save(); c.translate(540,y+150); c.scale(k,k); text(c,sub,0,30,92,'#ff4b3e','#050505',28); c.restore()
def rays(c,cx,cy,cc,al,t,n=12):
    for q in range(n):
        an=q*2*math.pi/n+t*.35; z=skia.Path(); z.moveTo(cx,cy); z.lineTo(cx+2200*math.cos(an),cy+2200*math.sin(an)); z.lineTo(cx+2200*math.cos(an+math.pi/n),cy+2200*math.sin(an+math.pi/n)); z.close(); c.drawPath(z,skia.Paint(Color=col(cc,al),BlendMode=skia.BlendMode.kScreen,AntiAlias=True))
def twinkle(c,x,y,g,s=1):
    s*=math.sin(cl(g)*math.pi)*1.3; c.save(); c.translate(x,y); c.rotate(g*80); z=skia.Path(); [(z.moveTo if q==0 else z.lineTo)((70 if q%2==0 else 14)*s*math.cos(q*math.pi/4),(70 if q%2==0 else 14)*s*math.sin(q*math.pi/4)) for q in range(8)]; z.close(); F(c,z,'#fff6b0'); c.restore()
CLUE=dict(watch=1)
def frame3(c,t):
    c.clear(skia.ColorBLACK); i=max(k for k in range(len(SHOT)) if t>=CUT2[k]-1e-6); name=SHOT[i][0]; a=t-CUT2[i]; d=CUT2[i+1]-CUT2[i]; last=False
    if name in OLD: reuse(c,name,a,d,t,{'no':'mike','call':'linda'}.get(name,'-'))
    if name=='bar': tag2(c,'TEST 1','-$1,000',a)
    elif name=='split':
        k=bk(cl(a/.18),1.4); e=env_(t,'mom')
        c.save(); c.clipRect(skia.Rect.MakeLTRB(0,0,W,960)); 
        def f(c):
            lp=LP(eye=.9*blink(a,[.9]),px=.25,py=.25,mouth='smile',brow=22,blush=1,armR=(716,700),bendR=1,handR=phone,armL=(430,860),bendL=1); lp['hr']=-4+3*math.sin(a*5); W_(c,'l',lp,t,500,False,1500,.80)
        scene(c,'home',520,1112,1.25+.03*a,0,f,t,dof=True); c.restore()
        c.save(); c.translate(0,lerp(960,0,k)); c.clipRect(skia.Rect.MakeLTRB(0,960,W,H))
        def g(c):
            mp=LP(eye=.62*blink(a,[.5]),px=-.1,talk=e if e>.06 else -1,mouth='smile',brow=14+16*ez(seg(a,.5,.7)),brow_a=8,armR=(716,700),bendR=1,handR=phone,armL=(392,1000),pearls=1,blush=.5); mp['hr']=3*math.sin(a*6); W3(c,mp,t,520,False,1500,.80)
        scene(c,'parlor',520,392,1.25+.03*a,0,g,t,dof=True); c.restore()
        y=lerp(1920,960,k); L(c,-20,y,1100,y,16,'#ffe14a',12)
    elif name=='beach':
        def f(c):
            wx=300; c.save(); c.clipRect(skia.Rect.MakeLTRB(-300,-300,1400,915)); gp=LP(eye=.5,mouth='smile',armR=(690,760+30*math.sin(a*12)),bendR=1,handR='open',armL=(392,1000)); put(c,model,gp,t,wx,1160+8*math.sin(t*3),.50,False); c.restore(); splash(c,wx,915,t,3,.6)
            mp=P(eye=.05,px=.55,watch=1,brow=8,armL=(585,870),bendL=1,handL='fist',armR=(700,960),handR=lambda c:(rr(c,-26,-70,52,78,8,'#ff9d4d',LN,8),L(c,6,-70,26,-120,8,'#ffffff',6))); W_(c,'m',mp,t,800,True)
            twinkle(c,735,1105,seg(a,.55,1.05),1.1)
            c.save(); c.translate(250,1660); c.rotate(-8); rr(c,-190,-70,380,140,50,'#ff5d8a',LN,12); [c.drawLine(x,-62,x,62,pt('#ffffff',1,StrokeWidth=22)) for x in (-110,-30,50,130)]; c.restore()
        scene(c,'pool',540,960,lerp(1.0,1.08,a/d)*punch(a),0,f,t); tag2(c,'TEST 2','-$3,000',a)
    elif name=='drown':
        def f(c):
            bob=22*math.sin(a*9); c.save(); c.clipRect(skia.Rect.MakeLTRB(-400,-400,1500,1150)); wv=math.sin(a*13)
            gp=LP(eye=.95 if a<.78 else .3,px=lerp(0,.9,ez(seg(a,.7,.82))),mouth='open' if a<.74 else 'smile',brow=30 if a<.78 else 10,armL=(248,640+50*wv),bendL=1,handL='open',over=1,armR=(690,640-60*wv),bendR=-1,handR='open'); gp['hr']=9*math.sin(a*8); put(c,model,gp,t,540,1500+bob,.80,False); c.restore()
            c.drawRect(skia.Rect.MakeLTRB(-400,1150,1500,2400),skia.Paint(Shader=lin((0,1150),(0,1900),['#35c6e6','#1679b8'])))
            p=skia.Path(); p.moveTo(-400,1160)
            for x in range(-400,1500,60): p.quadTo(x+30,1160-26*math.sin(x*.011+t*5),x+60,1160)
            p.lineTo(1500,1240); p.lineTo(-400,1240); p.close(); F(c,p,'#7fe3f5')
            for q in range(26): x=(q*173+60*math.sin(t+q))%1500-200; y=1230+(q*97)%700; c.drawLine(x,y,x+60+q%5*16,y,pt('#ffffff',.5,StrokeWidth=7,StrokeCap=skia.Paint.kRound_Cap))
            splash(c,380,1150,t,8,1.1); splash(c,700,1150,t,8,1.1,.4)
        scene(c,'pool',540,960,lerp(1.05,1.16,a/d)*punch(a),3*math.sin(a*3),f,t,dof=True)
    elif name=='throw':
        th=seg(a,.30,.42); fl=seg(a,.42,.98); hit=a>.98
        def f(c):
            wx=285; c.save(); c.clipRect(skia.Rect.MakeLTRB(-300,-300,1400,930)); gp=LP(eye=.95 if a<.98 else (.95 if a<1.25 else .25),px=.4,py=-.4 if fl>0 and not hit else 0,mouth='open' if not hit else 'lips',brow=26,armL=(330,660) if not hit else (400,1000),bendL=1,handL='open',armR=(690,660),bendR=-1 if not hit else 1,handR='open'); gp['hr']=8*math.sin(a*8) if not hit else -6; gp['sq']=1-.10*math.sin(cl((a-.98)/.2)*math.pi) if hit else 1; put(c,model,gp,t,wx,1235,.58,False); c.restore(); splash(c,wx,930,t,6 if not hit else 3,.8)
            ax=lerp(720,560,bk(th,2)) if a<.42 else 760; ay=lerp(620,560,th) if a<.42 else 960
            mp=P(eye=.62*blink(a,[1.3]) if not hit else .05,px=.55,smirk=0 if not hit else 1,mouth='flat' if not hit else 'smirk',watch=1,brow=-6 if not hit else 10,armR=(760,820) if a>=.36 else (430,640),bendR=1,handR='open' if a>=.42 else 'fist',armL=(400,1030),handL='fist'); mp['lean']=lerp(-9,8,ez(th)) if a<.9 else lerp(8,0,ez(seg(a,.9,1.1))); W_(c,'m',mp,t,810,True,1560,.80)
            if a<.42: frame_photo(c,lerp(960,850,th),lerp(560,600,th),lerp(24,-10,th),.62)
            elif not hit: frame_photo(c,lerp(760,wx+20,fl),lerp(760,520,fl)-300*math.sin(fl*math.pi),-540*fl,.62)
            else: g=cl((a-.98)/.25); frame_photo(c,wx+118,lerp(640,800,bk(g,2)),lerp(-30,6,g),.62)
            if .98<a<1.2: c.save(); c.translate(wx+20,470); s=bk(cl((a-.98)/.1),2); c.scale(s,s); c.rotate(-10); text(c,'BONK!',0,20,120,'#ffe14a','#050505',32); c.restore()
        scene(c,'pool',lerp(560,530,a/d),lerp(975,960,a/d),1.05*punch(a),0,f,t,sx=shake(a,.98,16,.3)[0])
    elif name=='mom2':
        e=env_(t,'mom')
        def g(c):
            mp=LP(eye=.92,px=.1,talk=e if e>.06 else -1,mouth='grin',brow=20,brow_a=16,armR=(716,700),bendR=1,handR=phone,armL=(400,870),bendL=1,handL=drink,pearls=2,blush=.6,over=1); mp['hr']=-5+4*math.sin(a*9); mp['sq']=1+.04*e; W3(c,mp,t,520,False,1500,.80); twinkle(c,560,1130,seg(a,.05,.5),1.2)
        scene(c,'shop',520,985,lerp(1.55,1.75,ez(a/d))*punch(a,.12),-3,g,t,dof=True)
    elif name=='bed':
        en=ez(seg(a,.50,.85)); sh=bk(seg(a,.98,1.15),2)
        def f(c):
            z=cub([(20,1190),(20,700),(60,560),(400,560),(740,560),(780,700),(780,1190),(560,1210),(240,1210),(20,1190)],True); F(c,z,'#8b1f4a'); S(c,z,14,LN); [c.drawCircle(x,y,12,pt('#ffc857')) for x in (130,270,410,550,690) for y in (680,800)]
            rr(c,90,900,280,200,60,'#ffffff',LN,11); rr(c,430,900,280,200,60,'#ffffff',LN,11)
            gp=LP(eye=.36*blink(a,[1.3]) if a>.4 else .5,px=.75,mouth='lips',brow=20,armR=(712,840),bendR=1,handR=lambda c:(S(c,quad((0,0),(6,-40),(2,-80)),10),S(c,quad((0,0),(6,-40),(2,-80)),5,'#2f9e57'),c.drawCircle(2,-96,30,pt(LN)),c.drawCircle(2,-96,22,pt('#ff3b5c')),S(c,quad((-8,-98),(4,-110),(10,-92)),5,'#a8152f')),armL=(400,980)); gp['hr']=4*math.sin(a*4); gp['blush']=1; put(c,model,gp,t,385,1480,.76,False)
            q=cub([(-20,1230),(60,1130),(240,1170),(400,1150),(560,1130),(740,1120),(830,1230),(850,1400),(850,1500),(820,1560),(560,1590),(240,1590),(-10,1560),(-40,1500),(-40,1400),(-20,1230)],True); F(c,q,'#e2355e'); S(c,q,14,LN); S(c,quad((-20,1250),(400,1190),(830,1250)),46,LN); S(c,quad((-20,1250),(400,1190),(830,1250)),30,'#ffd5dc'); [heart(c,x,y,.55) for x,y in ((90,1400),(250,1470),(420,1380),(590,1480),(740,1400))]
            for q_ in range(7): c.drawOval(skia.Rect.MakeXYWH((q_*157)%800,1640+(q_*61)%170,34,20),pt('#ff5d73'))
            mp=bl(P(eye=.05,px=.5,watch=1,kicks=1,armL=(400,1000),handL='fist',armR=(690,980),handR='fist'),P(eye=1,px=.4,smirk=0,mouth='open',m=1,brow=66,hair=1,sweat=1,watch=1,kicks=1,armL=(300,860),bendL=1,handL='open',armR=(740,820),bendR=1,handR='open'),sh); f1,f2,b=walk(a*16,60); 
            if en<1: mp['footL'],mp['footR']=f1,f2
            mp['sq']=1+.08*math.sin(cl((a-.98)/.3)*math.pi); W_(c,'m',mp,t,lerp(1300,850,en),True,1620-60*math.sin(cl((a-.98)/.3)*math.pi),.78); en>=1 and twinkle(c,838,1615,seg(a,1.25,1.75),1.1)
        scene(c,'bedroom',545,975,lerp(1.02,1.10,ez(a/d))*punch(a),0,f,t); a<.85 and tag2(c,'TEST 3','-$6,000',a)
    elif name=='roof':
        br=math.sin(t*3.2)
        def f(c):
            c.save(); c.translate(500,1085); c.rotate(-6.1); shadow(c,-60,150,460)
            rr(c,170,-74,250,130,56,'#ffffff',LN,12)                       # pillow
            c.save(); c.translate(-560,20); c.rotate(90); c.translate(0,0); mp=P(eye=0.0,smirk=1,mouth='smirk',chain=1,watch=1,kicks=1,armL=(400,1040),handL='fist',armR=(690,1000),handR='fist',brow=6); FLIP[0]=False; c.scale(-.72,.72); c.translate(-500,-1365); mike(c,mp,t*.4); c.restore()
            q=cub([(-520,70),(-500,-70+6*br),(-340,-110-10*br),(-180,-108-12*br),(-90,-104-8*br),(-30,-70),(-30,40),(-60,96),(-300,110),(-520,70)],True); F(c,q,'#4f8fe0'); S(c,q,13,LN); [c.drawCircle(x,y,15,pt('#ffffff',.85)) for x,y in ((-430,10),(-330,-40),(-250,40),(-150,-30),(-90,30))]; c.restore()
            cx,cy=880,676; z=skia.Path(); z.addOval(skia.Rect.MakeXYWH(cx-52,cy-104,104,108)); z.addOval(skia.Rect.MakeXYWH(cx-40,cy-168,80,74)); z.moveTo(cx-38,cy-138); z.lineTo(cx-34,cy-196); z.lineTo(cx-6,cy-164); z.close(); z.moveTo(cx+38,cy-138); z.lineTo(cx+34,cy-196); z.lineTo(cx+6,cy-164); z.close(); F(c,z,'#15152b'); S(c,cub([(cx+44,cy-10),(cx+110,cy-10),(cx+100,cy-90+20*br),(cx+130,cy-100+20*br)]),20,'#15152b'); o=1 if (a%1.0)<.85 else .1; [(c.drawOval(skia.Rect.MakeXYWH(cx+q-9,cy-140-9*o,18,18*o),pt('#ffe14a'))) for q in (-16,16)]
            for q in range(3):
                g=((a*.62+q/3)%1); text(c,'Z',620+60*g+20*math.sin(g*6),lerp(800,430,g),lerp(50,120,g),'#ffffff','#050505',24)
        scene(c,'roof',555,lerp(1015,985,a/d),lerp(1.04,1.12,a/d)*punch(a),0,f,t)
    elif name=='broke':
        op=bk(seg(a,.18,.34),2)
        def f(c):
            lp=LP(eye=lerp(.6,.95,cl(op)),px=.1,py=.45,mouth='lips' if a<.4 else 'open',brow=10+20*op,brow_a=-10,armL=(470,880),armR=(620,880),bendL=1,bendR=-1,handL='fist',handR='fist',blush=.2); W_(c,'l',lp,t,520,False,1500,.80)
            c.save(); c.translate(556,1118); c.rotate(180 if False else 0); rr(c,-92,-16-26*op,184,100,20,'#c2255c',LN,12); q=skia.Path(); q.addOval(skia.Rect.MakeXYWH(-84,-34-34*op,168,30+44*op)); F(c,q,'#4a0f24'); S(c,q,11,LN); c.restore()
            g=seg(a,.30,1.2)
            if g>0:
                mx=640+290*g+40*math.sin(g*15); my=1040-330*g; w=abs(math.sin(a*34)); c.save(); c.translate(mx,my); c.rotate(14); c.scale(1.35,1.35)
                for s in (-1,1): z=skia.Path(); z.moveTo(0,0); z.lineTo(s*62*(.35+w),-46); z.lineTo(s*54*(.35+w),34); z.close(); F(c,z,'#d8cbb0'); S(c,z,8)
                S(c,quad((0,-24),(0,0),(0,26)),18); c.restore()
        scene(c,'home',540,900,lerp(1.35,1.48,ez(a/d))*punch(a),0,f,t,dof=True)
        k=bk(seg(a,.05,.2),2.2); c.save(); c.translate(540,230); c.rotate(-3); c.scale(k,k); text(c,'-$10,000',0,50,170,'#ff4b3e','#050505',46,sh=10); c.restore()
    elif name=='girl':
        def f(c):
            gp=LP(eye=.42*blink(a,[.4]),px=-.2,mouth='smile',shades=1,shy=-72,brow=18,armR=(706,820),bendR=1,handR=drink,armL=(392,1000),blush=1); gp['hr']=lerp(10,-2,eo(a/.3)); W_(c,'g',gp,t,520,False,1500,.80)
        scene(c,'lair',500,985,lerp(1.72,1.52,eo(a/.35)),lerp(-4,2,eo(a/.4)),f,t,dof=True,pre=lambda c:rays(c,540,600,'#ff9adf',.16,t)); a<.07 and c.drawPaint(pt('#ffffff',.8*(1-a/.07)))
    elif name=='huh':
        def f(c):
            lp=LP(coat=1,shades=1,shy=lerp(0,40,ez(seg(a,.05,.3))),eye=.95,px=lerp(-.2,.7,ez(seg(a,.1,.35))),mouth='lips',brow=30,armL=(420,960),armR=(600,960)); lp['hr']=lerp(0,7,ez(seg(a,.1,.4))); W_(c,'l',lp,t,520,False,1500,.80)
        scene(c,'hall',525,975,lerp(1.45,1.62,ez(a/d))*punch(a),0,f,t,dof=True); c.drawPaint(skia.Paint(Shader=lin((1080,0),(200,0),[('#ff9d4d',.35),('#ff9d4d',0)]),BlendMode=skia.BlendMode.kScreen))
    elif name=='mom':
        k=eo(a/.35)
        def f(c):
            mp=LP(eye=.6,px=.1,shades=1,mouth='grin',brow=16,pearls=2,armR=(706,800),bendR=1,handR=cash(5,1.4,True),armL=(330,800),bendL=1,handL=cash(5,1.4,True),blush=.8); mp['hr']=4*math.sin(a*9); mp['sq']=1+.05*math.sin(cl(a/.3)*math.pi); W3(c,mp,t,540,False,1500,.84)
        scene(c,'lair',540,970,lerp(2.1,1.42,k)+.08*a,lerp(8,0,k),f,t,dof=True,sx=shake(a,.02,22,.4)[0],pre=lambda c:rays(c,540,700,'#ffe14a',.30,t,14)); a<.08 and c.drawPaint(pt('#ffffff',1-a/.08))
    elif name=='three':
        e=env_(t,'mom')
        def f(c):
            W_(c,'g',LP(eye=.5,px=.5,mouth='smile',shades=1,shy=-72,armR=(660,980),armL=(330,850),bendL=1,handL=drink,blush=1),t,170,False,1440,.58); W_(c,'m',P(robe=1,watch=1,eye=.05,px=.4,brow=10,armL=(400,1000),handL='fist',armR=(700,860),bendR=1,handR=cash(4,1.2)),t,935,True,1440,.58)
            lift=ez(seg(a,.06,.28)); mp=LP(eye=.75*blink(a,[.95]),px=0,shades=1,shy=lerp(0,-78,lift),talk=e if e>.06 else -1,mouth='grin',brow=20,pearls=2,armR=(716,760+34*math.sin(a*16)),bendR=1,handR='open',armL=(380,900),bendL=1,handL=cash(5,1.35,True),blush=.8); mp['hr']=4*math.sin(a*7); W3(c,mp,t,548,False,1540,.70)
        scene(c,'lair',545,985,lerp(1.02,1.10,a/d)*punch(a),0,f,t)
        for q in range(9): y=((t*330+q*230)%2300)-150; c.save(); c.translate((q*131+40*math.sin(t*2+q))%1080,y); c.rotate(math.sin(t*3+q)*50); c.scale(.62,.62*math.cos(t*4+q)); (y<520 or y>1330) and cash(1)(c); c.restore()
    elif name=='react':
        last=True; w=math.sin(a*34)
        def f(c):
            lp=LP(coat=1,shades=1 if a<.42 else 0,shy=40+1150*max(0,a-.08)**2*7,eye=.98,px=.25,mouth='open' if a<.42 else 'grin',brow=36 if a<.42 else 0,brow_a=0 if a<.42 else 24,blush=.1,armL=(420,960),armR=(600,960)); lp['twitch']=.5*max(0,w) if a>.42 else 0; lp['hx']=3*w if a>.42 else 0; W_(c,'l',lp,t,520,False,1500,.80)
        scene(c,'hall',535,975,lerp(1.45,1.9,ez(a/d))*punch(a,.1),lerp(-1,3,a/d),f,t,dof=True); c.drawPaint(skia.Paint(Shader=lin((1080,0),(200,0),[('#ff9d4d',.35),('#ff9d4d',0)]),BlendMode=skia.BlendMode.kScreen))
        if a>.30: k=bk(cl((a-.30)/.16),2.4); c.save(); c.translate(540,1215); c.scale(k,k); text(c,"WHO'S",0,-22,128,'#ffffff','#050505',32,sh=9); text(c,'THE WORST?',0,112,120,'#ffe14a','#050505',32,sh=9); c.restore()
    CAPY[0]=dict(split=960,roof=1440,broke=1465).get(name,1205)
    if not last: _cap(c,t)
def render3(t): s=skia.Surface(W,H); frame3(s.getCanvas(),t); return s.toarray(colorType=skia.kRGB_888x_ColorType)[:,:,:3].copy()
def run3(a,b,out):
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','15','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',out],stdin=subprocess.PIPE)
    for f in range(a,b): p.stdin.write(np.ascontiguousarray(render3(f/FPS)).tobytes())
    p.stdin.close(); p.wait()
if __name__=='__main__':
    import cv2
    if sys.argv[1]=='cuts': [print(s,round(v,2)) for s,v in SHOT]; print(D); sys.exit()
    ts=[]
    for x in sys.argv[1].split(','):
        if ':' in x: n,f=x.split(':'); k=[s[0] for s in SHOT].index(n); ts.append(CUT2[k]+float(f)*(CUT2[k+1]-CUT2[k]))
        else: ts.append(float(x))
    ims=[cv2.resize(render3(t)[:,:,::-1],(540,960),interpolation=cv2.INTER_AREA) for t in ts]
    while len(ims)%5: ims.append(np.zeros_like(ims[0]))
    cv2.imwrite(sys.argv[2],np.vstack([np.hstack(ims[i:i+5]) for i in range(0,len(ims),5)]))
