import sys, json
from sets import *
TL=json.load(open('/home/claude/toonml/loyal/tl.json')); D=TL['D']; ENV=TL['env']
SETS={}
def st(n):
    if n=='home': ROOMSET()
    if n not in SETS: SETS[n]=surf(globals()[n]) if n not in('far','mid','near') else layer(n)
    return SETS[n]
CUTS=[0,2.55,3.88,5.88,8.58,9.28,9.98,10.72,11.86,14.66,16.08,18.5,19.98,21.40,22.56]
def env(t): i=int(t*60); return ENV[min(i,len(ENV)-1)]
def chunks():
    out=[]
    for l in TL['lines']:
        cur=[]
        for w in l['words']:
            cur.append(w); n=sum(len(x[0]) for x in cur)
            if len(cur)==3 or n>=11 or w[0][-1] in '.,!?': out.append(cur); cur=[]
        if cur: out.append(cur)
    # fold single tiny words into neighbours
    m=[]
    for c in out:
        if m and len(c)==1 and len(c[0][0])<=2: m[-1]+=c
        else: m.append(c)
    return m
CH=chunks(); KEY={'model','husband.','flirted.','married!','proud,','dollars,','ALWAYS','angel!','followed','Mike.','half.','hundred','Five','No.'}
CAPY=[1205]; HOLD=[]
def captions(c,t):
    cur=None
    for i,ch in enumerate(CH):
        end=CH[i+1][0][1]-.02 if i+1<len(CH) else D
        lim=min([v for v in HOLD if v>ch[-1][1]+.05] or [1e9])   # never carry a caption over a cut
        if (ch[0][1]-.03 if i else -1)<=t<min(end,ch[-1][2]+.38,lim-.001): cur=ch
    if not cur: return
    a=t-(cur[0][1]-.03); f=skia.Font(TF,132); words=[w[0].upper().rstrip(',') if w[0]!='I' else 'I' for w in cur]; sz=132
    while True:
        f.setSize(sz); ws=[f.measureText(w) for w in words]; sp=sz*.3; tot=sum(ws)+sp*(len(ws)-1)
        if tot<=940: break
        sz-=4
    k=lerp(.72,1,bk(cl(a/.15),2.4)) if cur is not CH[0] else 1; c.save(); c.translate(540,CAPY[0]); c.scale(k,k); x=-tot/2
    for w,ww,(raw,s,e) in zip(words,ws,cur): text(c,w,x+ww/2,sz*.35,sz,'#ffe14a' if raw in KEY else '#ffffff','#050505',sz*.25,sh=sz*.07); x+=ww+sp
    c.restore()
# ---- props
def cash(n=1,sc=1.0,fan=False):
    def f(c):
        c.save(); c.scale(sc,sc)
        for i in range(n):
            c.save(); 
            if fan: c.rotate((i-(n-1)/2)*17); c.translate(0,-62)
            else: c.translate(0,-10-i*15)
            rr(c,-62,-32,124,64,8,'#5ec46d',LN,8); c.drawOval(skia.Rect.MakeXYWH(-20,-22,40,44),pt('#d9f7c8')); text(c,'$',0,14,42,'#1f7a38'); c.restore()
        c.restore()
    return f
def phone(c): c.save(); c.rotate(14); rr(c,-26,-86,52,104,12,'#20222c',LN,9); rr(c,-17,-72,34,70,5,'#8fe3ff'); c.restore()
def photo(c,x,y,rot,k,t):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); c.drawRect(skia.Rect.MakeXYWH(-150,-170,300,360),blur(pt('#000000',.4),12)); rr(c,-150,-180,300,360,10,'#ffffff',LN,11); c.save(); c.clipRect(skia.Rect.MakeXYWH(-124,-154,248,250)); c.drawRect(skia.Rect.MakeXYWH(-124,-154,248,250),pt('#8fd2d6')); o=FLIP[0]; c.translate(6,30); c.scale(.40,.40); c.translate(-540,-500); mike(c,P(),0); c.restore(); text(c,'MIKE',0,158,58,'#e3263e'); c.restore()
def halo(c,x,y,t,s=1,a=1):
    y+=math.sin(t*3)*8; c.save(); c.translate(x,y); c.scale(s,s); glow(c,0,0,260,'#fff2a0',.7*a); e=skia.Rect.MakeXYWH(-120,-30,240,60); c.drawOval(e,pt(LN,1,Style=skia.Paint.kStroke_Style,StrokeWidth=36)); c.drawOval(e,pt('#ffd83a',1,Style=skia.Paint.kStroke_Style,StrokeWidth=22)); c.drawOval(e.makeOffset(0,-4),pt('#fff6c0',1,Style=skia.Paint.kStroke_Style,StrokeWidth=6)); c.restore()
def wings(c,x,y,t,s=1):
    fl=math.sin(t*6)*8
    for d in (-1,1):
        c.save(); c.translate(x,y); c.scale(d*s,s); c.rotate(-12+fl); 
        p=cub([(40,60),(110,-90),(230,-190),(360,-190),(372,-150),(352,-110),(320,-90),(352,-70),(350,-30),(300,-6),(322,20),(300,56),(246,62),(256,96),(200,120),(130,110),(90,104),(60,90),(40,60)],True); F(c,p,'#ffffff'); S(c,p,12)
        for q in ((120,20,220,-70,320,-90),(120,50,210,0,300,-6),(110,80,180,60,246,62)): S(c,quad(q[:2],q[2:4],q[4:]),6,'#b9c4de')
        c.restore()
def walk(ph,amp=66,xo=500): 
    f=lambda q:(xo+amp*math.cos(q),1362-max(0,math.sin(q))*54); return f(ph),f(ph+math.pi),-abs(math.sin(ph))*0+9*abs(math.cos(ph))
def scene(c,setn,cx,cy,z,rot,fn,t,dof=False,bgdx=0,sx=0,sy=0,pre=None):
    im,b,r=st(setn); c.save(); cam(c,cx+bgdx+sx*.7,cy+sy*.7,z,rot,.84); c.drawImageRect(b if dof else im,r,LQ); c.restore()
    if pre: pre(c)
    c.save(); cam(c,cx+sx,cy+sy,z,rot); fn(c); c.restore()
def W_(c,who,p,t,x,flip,y=1500,sc=.76,sh=True):
    if sh: shadow(c,x+(-4 if flip else 6),y+4)
    put(c,{'m':mike,'l':linda,'g':model}[who],p,t,x,y,sc,flip)
def punch(a,k=.07): return 1+k*(1-eo(a/.2))
def tag(c,s,a,y=230):
    k=lerp(.6,1,bk(cl(a/.14),2.6)); c.save(); c.translate(540,y); c.rotate(-3); c.scale(k,k); text(c,s,0,50,150,'#ffffff','#e3263e',46,sh=0); text(c,s,0,50,150,'#ffffff','#050505',0); c.restore()
def minus(c,a,x,y):
    g=cl(a/.62); c.save(); c.translate(x,y-150*eo(g)); al=1-seg(g,.75,1); text(c,'-$500',0,0,92,col('#ff4b3e',al) if False else '#ff4b3e','#050505',26); c.restore()
# ---- the film
def frame2(c,t):
    c.clear(skia.ColorBLACK); i=max(k for k,v in enumerate(CUTS) if t>=v-1e-6); a=t-CUTS[i]; d=(CUTS+[D])[i+1]-CUTS[i]; e=env(t)
    if i==0:
        k=ez(seg(a,.0,.0001)); tk=ez(seg(a,.75,1.05)); ph=bk(seg(a,1.38,1.62),1.6)
        def f(c):
            lp=LP(eye=.62*blink(a,[.55]),px=.55,brow=16,brow_a=10*ez(seg(a,1.3,1.5)),mouth='smile' if a<1.4 else 'lips',armR=(700+6*math.sin(a*7),905),handR=cash(4,1.15) if a<.95 else 'open',bendR=1,armL=(392,1000)); lp['lean']=2*math.sin(a*4)
            gp=LP(eye=lerp(.45,.85,ez(seg(a,.2,.4))),px=.5,py=lerp(.35,0,tk),mouth='smile' if a>.9 else 'lips',brow=22*ez(seg(a,.2,.4)),armR=(712,900) if a>.75 else (640,980),handR=cash(4,1.15) if a>=.95 else 'open',bendR=1,armL=(392,1000)); gp['lean']=-2*math.sin(a*4+1); gp['blush']=.8
            W_(c,'l',lp,t,262,False); W_(c,'g',gp,t,822,True)
            # table
            c.save(); c.translate(540,1560); c.drawOval(skia.Rect.MakeXYWH(-330,150,660,90),blur(pt('#1b0a18',.5),14)); L(c,0,40,0,210,34,'#5a5570',14); q=skia.Path(); q.addOval(skia.Rect.MakeXYWH(-360,-46,720,150)); c.save(); c.translate(0,24); F(c,q,'#8d4b2e'); S(c,q,12); c.restore(); F(c,q,'#d98a4f'); c.drawOval(skia.Rect.MakeXYWH(-322,-32,644,108),pt('#eaa467')); S(c,q,12)
            for x,cc in ((-215,'#ffffff'),(225,'#8fd2d6')): rr(c,x-44,-66,88,78,16,cc,LN,9); c.drawOval(skia.Rect.MakeXYWH(x-44,-80,88,30),pt('#6b3417')); c.drawOval(skia.Rect.MakeXYWH(x-44,-80,88,30),pt(LN,1,Style=skia.Paint.kStroke_Style,StrokeWidth=8)); [c.drawPath(quad((x-12+q*22,-90),(x-24+q*22+8*math.sin(t*4+q),-120),(x-10+q*22,-150)),blur(pt('#ffffff',.6,Style=skia.Paint.kStroke_Style,StrokeWidth=8,StrokeCap=skia.Paint.kRound_Cap),4)) for q in (0,1)]
            c.restore()
            if ph>0: photo(c,540,lerp(2150,1560,ph),lerp(30,-6,ph),1.0,t)
        z=lerp(1.0,1.10,ez(a/d)); scene(c,'cafe',540,960+30*ez(a/d),z,0,f,t); warm(c,.8)
    elif i==1:
        k=ez(seg(a,.1,.45))
        def f(c):
            W_(c,'l',LP(coat=0,eye=.95,px=.7,mouth='lips',brow=20,armL=(420,1000)),t,92,False,1420,.60)
            plant(c,96,1520,1.28)
            gp=LP(eye=lerp(.6,.32,k)*blink(a,[.75]),px=.6,mouth='lips',brow=18,armR=(690,820),bendR=1,handR='open',armL=(392,1000),hr=2*k,blush=1); gp['lean']=2.5*k+1.5*math.sin(a*6); gp['sway']=-20*k
            W_(c,'g',gp,t,400,False)
            mp=P(eye=lerp(.05,.62,ez(seg(a,.45,.6))),px=.6,smirk=1,mouth='smirk',brow=26*ez(seg(a,.45,.6)),armL=(640,900),bendL=1,handL=lambda c:(rr(c,-34,-78,68,74,8,'#bfeef2',LN,8),rr(c,-28,-44,56,36,4,'#e88a2d')),armR=(690,980),handR='fist'); W_(c,'m',mp,t,890,True)
            for q in range(5): g=(a*.9+q*.2)%1; heart(c,560+60*math.sin(q*2+g*4)+q*22,lerp(640,330,g),lerp(.5,1.1,g),min(1,4*(1-g)))
        scene(c,'bar',545,lerp(960,930,a/d),lerp(1.04,1.12,a/d)*punch(a),-1.5,f,t)
    elif i==2:
        k=bk(seg(a,.10,.26),2.2); m_=e if t<5.75 else 0
        def f(c):
            gp=LP(eye=.95,px=.4,mouth='open',brow=30,armR=(640,960),blush=.3); gp['lean']=-10*ez(seg(a,.12,.3)); gp['hx']=-14*ez(seg(a,.12,.3)); W_(c,'g',gp,t,lerp(330,250,ez(seg(a,.12,.35))),False)
            mp=P(eye=.62*blink(a,[1.5]),px=.6,smirk=0,mouth='talk' if e>.10 else 'flat',m=e,brow=-8,brow_a=-16,armR=(790,lerp(1000,800,k)),handR='open',bendR=1,armL=(400,1040),handL='fist'); mp['hy']=-10*e; W_(c,'m',mp,t,800,True)
            hx,hy=800-(790-500)*.76,1500+(lerp(1000,800,k)-1365)*.76
            if a>.9: # ring flash
                g=seg(a,.95,1.35); c.save(); c.translate(618,1050); c.rotate(g*90); s=math.sin(g*math.pi)*1.6; z=skia.Path(); [(z.moveTo if q==0 else z.lineTo)((70 if q%2==0 else 14)*s*math.cos(q*math.pi/4),(70 if q%2==0 else 14)*s*math.sin(q*math.pi/4)) for q in range(8)]; z.close(); F(c,z,'#fff6b0'); c.restore()
        scene(c,'bar',lerp(640,690,ez(a/d)),lerp(960,980,ez(a/d)),lerp(1.22,1.38,ez(a/d))*punch(a,.1),2,f,t,dof=True,sx=shake(a,.2,10,.3)[0])
    elif i==3:
        j=abs(math.sin(a*7))*(1 if a<1.5 else .3)
        def f(c):
            for q in range(10): 
                an=q*math.pi/5+t*.5; z=skia.Path(); z.moveTo(540,850); z.lineTo(540+1500*math.cos(an),850+1500*math.sin(an)); z.lineTo(540+1500*math.cos(an+.3),850+1500*math.sin(an+.3)); z.close(); c.drawPath(z,pt('#ffe14a',.13))
            g=ez(seg(a,1.25,1.5)); lp=LP(eye=.9*blink(a,[.5]),px=lerp(.3,.5,g),py=-.15*(1-g),mouth='grin' if g<.5 else 'smile',brow=26,blush=1,armL=(lerp(455,392,g),lerp(850,1000,g)),armR=(lerp(600,720,g),lerp(850,880,g)),bendR=lerp(-1,1,round(g)),handL='fist',handR='fist' if g<.5 else cash(5,1.25)); lp['sq']=1+.05*j; lp['hr']=4*math.sin(a*6)
            shadow(c,540,1504); W_(c,'l',lp,t,520,False,1500-46*j,.80,False)
            for x,y0 in ((455,905),(640,900)):
                g2=(a*1.2+(x%7)*.1)%1; y=y0+g2*110; q=skia.Path(); q.moveTo(x,y-24); q.cubicTo(x+4,y-8,x+15,y,x+15,y+9); q.cubicTo(x+15,y+27,x-15,y+27,x-15,y+9); q.cubicTo(x-15,y,x-4,y-8,x,y-24); a<1.25 and (F(c,q,'#8fd6f5'),S(c,q,5))
            plant(c,40,1620,1.5); plant(c,1050,1640,1.6,'#3f7fc9')
        scene(c,'bar',540,lerp(960,975,a/d),lerp(1.16,1.30,ez(a/d))*punch(a),-2+3*a/d,f,t,dof=True)
    elif i in (4,5,6,7):
        n=i-4; setn=('gym','shop','pool','cafe')[n]; wk=(2,5,9,14)[n]; o=(1-eo(a/.16))*(1 if n%2 else -1); fl=n%2==1; mx,gx=(800,290) if not fl else (280,800)
        def f(c):
            k=bk(seg(a,.10,.24),2); arm=lerp(1000,790,k)
            gp=[LP(eye=.5,mouth='smile',armL=(330,700),bendL=1,handL='open',armR=(660,960)),LP(eye=.4,mouth='lips',armR=(690,860),bendR=1,handR=lambda c:(c.drawCircle(0,-34,34,pt('#e2524f')),c.drawCircle(0,-34,34,pt(LN,1,Style=skia.Paint.kStroke_Style,StrokeWidth=8)),S(c,quad((0,-66),(4,-84),(20,-90)),8,'#2f7d4a'))),LP(eye=.5,shades=1,shy=-70,mouth='smile',armR=(690,900),bendR=1,handR='open'),LP(eye=.35,mouth='lips',armR=(700,820),bendR=1,handR='open')][n]
            gp['lean']=8-14*ez(seg(a,.2,.36)); gp['eye']=lerp(gp['eye'],.9,ez(seg(a,.2,.36))); gp['px']=.5
            W_(c,'g',gp,t,gx,fl)
            mp=P(eye=[.05,.3,.05,.0][n],px=.55,smirk=0,mouth='flat',brow=[0,10,4,16][n],armR=(792,arm),handR='open',bendR=1,armL=(400,1040),handL=[lambda c:(L(c,-46,0,46,0,14,'#aeb9c4',8),rr(c,-76,-40,34,80,8,'#ff5d3d',LN,8),rr(c,42,-40,34,80,8,'#ff5d3d',LN,8)),'fist',lambda c:(rr(c,-26,-70,52,78,8,'#ff9d4d',LN,8),L(c,6,-70,26,-120,8,'#ffffff',6)),lambda c:rr(c,-30,-52,60,56,10,'#ffffff',LN,8)][n]); mp['hr']=-4; W_(c,'m',mp,t,mx,not fl)
        c.save(); c.translate(o*760,0); scene(c,setn,540,960,1.06+.05*a,0,f,t); c.restore(); tag(c,f'WEEK {wk}',a); minus(c,a,540,560)
    elif i==8:
        g=ez(a/.5)
        def pre(c):
            for q in range(12):
                an=q*math.pi/6+t*.35; z=skia.Path(); z.moveTo(540,760); z.lineTo(540+1900*math.cos(an),760+1900*math.sin(an)); z.lineTo(540+1900*math.cos(an+.26),760+1900*math.sin(an+.26)); z.close(); c.drawPath(z,skia.Paint(Color=col('#fff2a0',.22),BlendMode=skia.BlendMode.kScreen,AntiAlias=True))
        def f(c):
            fy=1430-26*math.sin(t*2.4); no=seg(a,1.9,2.2); wings(c,548,985+fy-1430,t,1.05*bk(cl(a/.4)))
            shadow(c,540,1520,150); mp=P(eye=.04,px=.2,smirk=1,mouth='smirk',brow=22,armL=(440,900),armR=(590,880),bendL=1,bendR=-1,handL='fist',handR='fist',footL=(470,1350),footR=(548,1352)); mp['hr']=3*math.sin(t*2.4); W_(c,'m',mp,t,545,True,fy,.84,False); halo(c,560,fy-1015,t,1.15)
            for q in range(14):
                g2=(a*.45+q*.137)%1; x=90+(q*173)%920; c.save(); c.translate(x,lerp(1500,300,g2)); c.rotate(a*90+q*40); s=.9*math.sin(g2*math.pi); z=skia.Path(); [(z.moveTo if w==0 else z.lineTo)((26 if w%2==0 else 7)*s*math.cos(w*math.pi/4),(26 if w%2==0 else 7)*s*math.sin(w*math.pi/4)) for w in range(8)]; z.close(); F(c,z,'#fff6b0'); c.restore()
        ROOMSET(); scene(c,'home',540,lerp(1010,985,a/d),lerp(1.22,1.10,ez(a/d))*punch(a,.05),0,f,t,dof=True,pre=pre); c.drawPaint(skia.Paint(Shader=rad((540,700),1100,[('#fff0b0',.30),('#fff0b0',0)]),BlendMode=skia.BlendMode.kScreen)); 
        if a<1.0: tag(c,'WEEK 20',a,118)
        if a<.12: c.drawPaint(pt('#ffffff',1-a/.12))
    elif i==9:
        ROOMSET()
        def f(c):
            lp=LP(eye=.95*blink(a,[1.05]),px=.25,py=-.1,talk=e if e>.08 else .12,brow=24,blush=1,armR=(716,700),bendR=1,handR=phone,over=0,armL=(430,860),bendL=1,handL='fist'); lp['hr']=-6+5*math.sin(a*8); lp['sq']=1+.03*e; W_(c,'l',lp,t,500,False,1500,.80)
            for q in range(5): g=(a*.8+q*.2)%1; heart(c,(150,930,210,980,120)[q],lerp(1000,330,g),lerp(.6,1.3,g),min(1,4*(1-g)))
        scene(c,'home',530,985,lerp(1.42,1.52,a/d)*punch(a),-2,f,t,dof=True); warm(c,1)
    elif i==10:
        g=skia.Paint(Shader=lin((0,0),(0,1300),['#141a4a','#2f3680','#6a4a9c'])); c.drawPaint(g); 
        for q in range(50): c.drawCircle((q*197)%1080,(q*89)%620,1.5+(q%3),pt('#ffffff',.4+.5*abs(math.sin(t*2+q))))
        c.drawCircle(820,250,86,pt('#fff6d8')); glow(c,820,250,420,'#fff3c4',.5); X=a*250; z=lerp(1.10,1.02,ez(a/d)); c.save(); c.translate(540,960); c.scale(z,z); c.translate(-540,-960)
        c.drawImage(st('far'),-300-X*.25,-200); c.drawImage(st('mid'),-420-X*.75,-200)
        f1,f2,b=walk(t*8.4); gp=LP(eye=.5,px=.6,mouth='smile',footL=f1,footR=f2,armL=(400+60*math.sin(t*8.4),960),armR=(650,960),handR=lambda c:(rr(c,-44,6,88,72,12,'#e8437a',LN,9),S(c,quad((-26,8),(0,-34),(26,8)),9)),handL='fist'); gp['sway']=-26+10*math.sin(t*8.4); gp['lean']=3
        gx=lerp(700,790,a/d); shadow(c,gx,1532); put(c,model,gp,t,gx,1524-b,.72,False)
        f1,f2,b=walk(t*10+1,50); look=math.sin(a*5); lp=LP(coat=1,shades=1,shy=0,eye=.5,mouth='lips',footL=f1,footR=f2,armL=(470,880),armR=(600,880),bendL=1,bendR=-1,handL='fist',handR='fist'); lp['lean']=9; lp['hr']=5*look; lx=lerp(150,250,a/d); shadow(c,lx,1532); put(c,linda,lp,t,lx,1524-b*1.2,.70,False)
        c.drawImage(st('near'),-760-X*1.5,-200); c.restore(); c.drawPaint(skia.Paint(Shader=rad((540,900),1200,[('#05061a',0),('#05061a',0),('#05061a',.7)],[0,.5,1])))
    elif i==11:
        o=ez(seg(a,.28,.95)); 
        def f(c):
            dx,dy,dw,dh=560,520,400,790
            rr(c,dx-34,dy-34,dw+68,dh+34,10,'#c47a44',LN,12); c.save(); c.clipRect(skia.Rect.MakeXYWH(dx,dy,dw,dh)); c.drawRect(skia.Rect.MakeXYWH(dx,dy,dw,dh),skia.Paint(Shader=lin((dx,dy),(dx,dy+dh),['#ffe9a0','#ff9d4d','#ff4fa3'])))
            if o>.35: c.save(); c.translate(dx+dw*.42,dy+dh+10); c.scale(-.60,.60); c.translate(-500,-1365); sil=skia.Paint(ColorFilter=skia.ColorFilters.Blend(col('#2a0f22'),skia.BlendMode.kSrcIn)); c.saveLayer(None,sil); FLIP[0]=True; mike(c,P(robe=1,armL=(330,700),handL='open',bendL=1),t); c.restore(); c.restore()
            c.restore(); w=dw*(1-o*.80); sk=60*o; q=skia.Path(); q.moveTo(dx+dw,dy); q.lineTo(dx+dw-w,dy-sk*.55); q.lineTo(dx+dw-w,dy+dh+sk); q.lineTo(dx+dw,dy+dh); q.close(); F(c,q,'#b5433f'); S(c,q,12)
            for yy in (0,1): 
                y0=dy+60+yy*380; q=skia.Path(); q.moveTo(dx+dw-w*.14,y0); q.lineTo(dx+dw-w*.84,y0-sk*.3+yy*sk*.6); q.lineTo(dx+dw-w*.84,y0+300-sk*.1+yy*sk*.7); q.lineTo(dx+dw-w*.14,y0+300); q.close(); F(c,q,'#96332f'); S(c,q,8)
            c.drawCircle(dx+dw-w*.90,dy+430,16,pt('#ffd15c')); c.drawCircle(dx+dw-w*.90,dy+430,16,pt(LN,1,Style=skia.Paint.kStroke_Style,StrokeWidth=8))
            if o>0: q=skia.Path(); q.moveTo(dx,dy+dh); q.lineTo(dx+dw-w,dy+dh); q.lineTo(dx+dw-w-180,2000); q.lineTo(dx-520,2000); q.close(); c.drawPath(q,skia.Paint(Shader=lin((0,dy+dh),(0,1950),[('#ffd98a',.65*o),('#ffd98a',0)]),AntiAlias=True)); glow(c,dx+150,dy+400,800,'#ffb45c',.55*o)
            lp=LP(coat=1,shades=1,shy=lerp(0,34,ez(seg(a,.5,.7))),eye=.95,px=.6,mouth='lips' if o<.4 else 'open',brow=20+20*o,armL=(420,960),armR=(620,900),handR='open',bendR=-1); lp['lean']=lerp(6,-5,o); W_(c,'l',lp,t,235,False)
        scene(c,'hall',540,975,lerp(1.05,1.14,ez(a/d))*punch(a),0,f,t); 
    elif i==12:
        k=bk(seg(a,.0,.22),2)
        def f(c):
            mp=P(robe=1,watch=1,eye=lerp(.05,.05,k),px=.4,smirk=1,mouth='smirk',brow=30*k,armL=(420,1000),armR=(700,760),bendR=1,handR=lambda c:(S(c,quad((0,0),(0,-30),(0,-52)),9),(lambda q:(F(c,q,'#ffe9a0'),S(c,q,8)))(cub([(-30,-130),(-26,-80),(-14,-54),(0,-54),(14,-54),(26,-80),(30,-130),(10,-126),(-10,-126),(-30,-130)],True))),handL='fist'); mp['hy']=4*math.sin(a*6); mp['hr']=lerp(-10,3,k); W_(c,'m',mp,t,560,True,1500,.80)
        scene(c,'lair',545,975,lerp(1.75,1.5,eo(a/.4))+.06*a,lerp(4,-2,eo(a/.5)),f,t,dof=True); c.drawPaint(skia.Paint(Shader=rad((540+300*math.sin(t*3),400),900,[('#ff4fa3',.28),('#ff4fa3',0)]),BlendMode=skia.BlendMode.kScreen)); 
        if a<.08: c.drawPaint(pt('#ffffff',.8*(1-a/.08)))
    elif i==13:
        g=ez(seg(a,.08,.42))
        def f(c):
            gp=LP(eye=.5,px=.6,mouth='smile',armR=(700,884),bendR=1,handR=cash(5,1.35,True) if g>.8 else 'open',blush=1,armL=(392,1000)); gp['lean']=2*math.sin(a*7); W_(c,'g',gp,t,255,False)
            mp=P(robe=1,eye=.05,px=.55,smirk=0 if e>.1 else 1,mouth='talk' if e>.1 else 'smirk',m=e,brow=14,armR=(lerp(650,782,g),lerp(900,845,g)),bendR=1,handR=cash(5,1.35,True) if g<=.8 else 'open',armL=(380,1000),handL=cash(4,1.1),bendL=1); W_(c,'m',mp,t,815,True)
        scene(c,'lair',540,970,lerp(1.02,1.08,a/d)*punch(a),0,f,t); 
        for q in range(9): y=((t*330+q*230)%2300)-150; c.save(); c.translate((q*131+40*math.sin(t*2+q))%1080,y); c.rotate(math.sin(t*3+q)*50); c.scale(.62,.62*math.cos(t*4+q)); cash(1)(c); c.restore()
    else:
        w=math.sin(a*34)
        def f(c):
            lp=LP(coat=1,shades=1 if a<.42 else 0,shy=34+1150*max(0,a-.08)**2*7,eye=.98,px=.25,mouth='open' if a<.55 else 'grin',brow=36 if a<.55 else 0,brow_a=0 if a<.55 else 24,blush=.1,armL=(420,960),armR=(600,960)); lp['twitch']=.5*max(0,w) if a>.55 else 0; lp['hx']=3*w if a>.55 else 0; W_(c,'l',lp,t,520,False,1500,.80)
        scene(c,'hall',535,975,lerp(1.45,1.9,ez(a/d))*punch(a,.1),lerp(-1,3,a/d),f,t,dof=True); c.drawPaint(skia.Paint(Shader=lin((1080,0),(200,0),[('#ff9d4d',.35),('#ff9d4d',0)]),BlendMode=skia.BlendMode.kScreen))
        if a>.45:
            k=bk(cl((a-.45)/.16),2.4); c.save(); c.translate(540,1215); c.scale(k,k); text(c,'GENIUS',0,-22,128,'#ffffff','#050505',32,sh=9); text(c,'OR JERK?',0,112,128,'#ffe14a','#050505',32,sh=9); c.restore()
    if i<14: captions(c,t)
def ROOMSET():
    if 'home' not in SETS:
        im=paint_room(); q=skia.Surface(im.width()//2,im.height()//2); q.getCanvas().drawImageRect(im,skia.Rect.MakeWH(im.width()//2,im.height()//2),LQ,skia.Paint(ImageFilter=skia.ImageFilters.Blur(5,5))); SETS['home']=(im,q.makeImageSnapshot(),skia.Rect.MakeXYWH(-OX,-OY,BW,BH))
def render2(t,blurry=False):
    if not blurry: s=skia.Surface(W,H); frame2(s.getCanvas(),t); return s.toarray(colorType=skia.kRGB_888x_ColorType)[:,:,:3].copy()
    acc=None
    for q in range(4):
        x=render2(t+q/4/FPS*.7).astype(np.uint16); acc=x if acc is None else acc+x
    return (acc//4).astype(np.uint8)
def run2(a,b,out):
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','15','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',out],stdin=subprocess.PIPE)
    for f in range(a,b):
        t=f/FPS; p.stdin.write(np.ascontiguousarray(render2(t,any(v<=t<v+.14 for v in CUTS[4:8]))).tobytes())
    p.stdin.close(); p.wait()
if __name__=='__main__':
    import cv2; ts=[float(x) for x in sys.argv[1].split(',')]; ims=[cv2.resize(render2(t)[:,:,::-1],(540,960),interpolation=cv2.INTER_AREA) for t in ts]
    while len(ims)%4: ims.append(np.zeros_like(ims[0]))
    cv2.imwrite(sys.argv[2],np.vstack([np.hstack(ims[i:i+4]) for i in range(0,len(ims),4)]))
