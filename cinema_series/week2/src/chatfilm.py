"""WRONG CHAT: the whole story happens inside a phone"""
from act import *
from partfilm import ST
from props2 import door_
TX='#1d2030'
_t=json.load(open('/home/claude/toonml/chat/tl.json')); _l=_t['lines']; A_=[x['t0'] for x in _l]; Z_=[x['t1'] for x in _l]
TS_=Z_[1]+.18                     # the thumb comes down
HD=TS_+.75                         # who is this
V1,PIN,DOTS,V2,PH,V4,RM,ADD=A_[3]-.12,Z_[4]-.35,Z_[4]+.75,A_[5]-.12,A_[6]-.25,A_[8],Z_[8]+.55,Z_[8]+1.75
SEEN=HD+.95; G1=Z_[3]+.15; G2=G1+.62; ST0=A_[9]-.12; END=Z_[9]+.75
CR="My wife's cooking tastes like a crime scene."
LT.update(side=0,warm_='#7fb4ff',dark='#120a3a',a=.34)
F2=lambda s:skia.Font(HAND_,s)
def face(c,x,y,r,who,cc,t=0,**k):
    """a round profile picture"""
    c.save(); c.clipPath(skia.Path().addCircle(x,y,r),skia.ClipOp.kIntersect,True); c.drawCircle(x,y,r,pt(cc)); s=r/330; q=KT.TAU[0]; w,ex={'mike':('mike',{}),'linda':('linda',dict(th='pink')),'mom':('mom',{}),'steve':('mike',dict(who=ST)),'gp':('mike',dict(who=GP)),'priest':('mike',dict(who=PRI))}[who]
    p=dict(MB if w=='mike' else LB,x=x-60*s,y=y+(1365-430)*s,sc=s,eye=.6,px=0,gest=0,**ex); p['mouth']='flat' if w=='mike' else 'smile'; p.update(k); who in('steve',) and p.update(smirk=1,mouth='smirk'); chr_(c,w,.0,p,feet=False,spk='none',lt=dict(a=.0)); c.restore(); c.drawCircle(x,y,r,pt('#ffffff',1,Style=skia.Paint.kStroke_Style,StrokeWidth=5))
def _gp(c,t): z=cub([(300,430),(250,470),(250,560),(300,580),(330,520),(330,440)],True); F(c,z,'#e8e6f2'); S(c,z,11); z=cub([(780,430),(830,470),(830,560),(790,580),(760,520),(760,440)],True); F(c,z,'#e8e6f2'); S(c,z,11)
def _gpf(c,t,p): z=cub([(450,664),(490,612),(570,640),(606,656),(640,640),(720,612),(760,660),(700,700),(640,696),(606,676),(570,700),(500,700),(450,664)],True); F(c,z,'#e8e6f2'); S(c,z,10)
GP=dict(skin='#f3c9ae',hairs=_gp,face=_gpf); PRI={k:v for k,v in RG.PRIEST.items()}
C_=dict(mike='#5ad0ff',linda='#ff8fc0',mom='#b99cff',gp='#8fdc45',priest='#ffd15c',steve='#ff9d5c')
NM=dict(linda='Linda',mom="Linda's Mom",gp='Grandpa',priest='Father Bob',steve='Steve'); NC=dict(linda='#e8327c',mom='#7a4fd0',gp='#3f8f1a',priest='#c98a0a',steve='#e8622a')
_im={}
def av(c,x,y,r,who):
    if who not in _im: s=skia.Surface(200,200); face(s.getCanvas(),100,100,94,who,C_[who]); _im[who]=s.makeImageSnapshot()
    c.drawImageRect(_im[who],skia.Rect.MakeXYWH(x-r,y-r,2*r,2*r),LQ)
def wrap(tx,sz,w):
    f=skia.Font(TF,sz); L_=[]; u=''
    for x in tx.split():
        if u and f.measureText(u+' '+x)>w: L_.append(u); u=x
        else: u=(u+' '+x).strip()
    return L_+[u],f
def heads(c,x,y,s=1): [av(c,x+q*44*s,y,40*s,w) for q,w in enumerate(('priest','gp','mom','linda'))]
MSG=[ # time, who, kind, content
(-9,'mom','t','Sunday lunch was lovely.'),(-8,'gp','t','I need new teeth.'),(-7,'linda','t','You are all welcome!'),
(TS_,'mike','t',CR),(V1,'mom','v',3),(G1,'gp','t','He is right.'),(G2,'priest','t','Praying for you, Mike.'),(PIN,None,'s','Mike pinned a message'),(V2,'linda','v',5),(PH,'linda','p',None),(RM,None,'x','Linda removed Mike'),(ADD,None,'g','Linda added Steve'),(ST0,'steve','v',9)]
def hgt(k,x):
    if k=='t': return 70+72*len(wrap(x,58,690)[0])+(46)
    return dict(v=214,s=104,x=150,g=150,p=690)[k]
def bub(c,x,y,w,h,mine):
    c.drawRoundRect(skia.Rect.MakeXYWH(x+3,y+8,w,h),40,40,pt('#1a2a5a',.22)); c.drawRoundRect(skia.Rect.MakeXYWH(x,y,w,h),40,40,pt('#b9f59a' if mine else '#ffffff')); z=skia.Path(); 
    if mine: z.moveTo(x+w-40,y+8); z.quadTo(x+w+10,y+8,x+w+26,y-4); z.quadTo(x+w+16,y+36,x+w-4,y+60)
    else: z.moveTo(x+40,y+8); z.quadTo(x-10,y+8,x-26,y-4); z.quadTo(x-16,y+36,x+4,y+60)
    z.close(); F(c,z,'#b9f59a' if mine else '#ffffff')
def crime(c,x,y,w,h,T):
    """dinner, as photographed by the wife"""
    c.save(); c.clipPath(skia.Path().addRoundRect(skia.Rect.MakeXYWH(x,y,w,h),26,26),skia.ClipOp.kIntersect,True); c.drawRect(skia.Rect.MakeXYWH(x,y,w,h),pt('#3a4a6a')); [c.drawRect(skia.Rect.MakeXYWH(x+q*90,y,45,h),pt('#44567a')) for q in range(9)]; q0=(x+w/2,y+h*.53); c.drawOval(skia.Rect.MakeXYWH(q0[0]-250,q0[1]-150,500,320),pt('#101628',.5)); c.drawOval(skia.Rect.MakeXYWH(q0[0]-250,q0[1]-166,500,320),pt('#ffffff')); c.drawOval(skia.Rect.MakeXYWH(q0[0]-186,q0[1]-118,372,220),pt('#dfe6f2'))
    c.save(); c.translate(q0[0],q0[1]-10); z=cub([(-120,10),(-130,-60),(-60,-84),(0,-80),(80,-80),(130,-40),(120,20),(80,60),(-60,64),(-120,10)],True); S(c,z,40,'#ffffff'); F(c,z,'#e8923a'); S(c,z,9); [ (S(c,quad((sx*100,20),(sx*150,30),(sx*170,-10)),34),S(c,quad((sx*100,20),(sx*150,30),(sx*170,-10)),20,'#e8923a'),c.drawCircle(sx*172,-20,17,pt(LN)),c.drawCircle(sx*172,-20,10,pt('#fff6e4'))) for sx in (-1,1)]; [ (L(c,sx*36-13,-30,sx*36+13,-4,9,LN),L(c,sx*36+13,-30,sx*36-13,-4,9,LN)) for sx in (-1,1)]; S(c,quad((-26,34),(0,18),(26,34)),8); c.restore()
    for (a,b,rr_) in ((x+80,y+h*.36,-4),(x+w-90,y+h*.84,3)): c.save(); c.translate(a,b); c.rotate(rr_); z=hexs_([(-36,34),(0,-40),(36,34)]); F(c,z,'#ffd23f'); S(c,z,7); text(c,'1' if a<x+w/2 else '2',0,26,46,TX); c.restore()
    for yy,ro in ((y+66,-7),(y+h-40,5)): c.save(); c.translate(x+w/2,yy); c.rotate(ro); c.drawRect(skia.Rect.MakeXYWH(-500,-30,1000,60),pt('#ffd23f')); f=skia.Font(TF,42); c.drawString('CRIME SCENE    CRIME SCENE    CRIME SCENE',-440,15,f,pt(TX)); c.restore()
    c.restore()
def one(c,T,t0,who,k,x,y):
    a=T-t0; p=bk(cl(a/.18),1.4) if a<.3 else 1; mine=who=='mike'; h=hgt(k,x)
    c.save(); ax=1000 if mine else 150; c.translate(ax,y+40); c.scale(p,p); c.translate(-ax,-y-40)
    if k=='t':
        L_,f=wrap(x,58,690); w=max(max(f.measureText(q) for q in L_)+80,(f.measureText(NM.get(who,''))*.72+90) if not mine else 0,230); H=h-34; X=1030-w if mine else 150; bub(c,X,y,w,H,mine); yy=y+(24 if mine else 62)
        if not mine: av(c,78,y+40,54,who); c.drawString(NM[who],X+40,y+54,skia.Font(TF,40),pt(NC[who]))
        [c.drawString(q,X+40,yy+58+72*i,f,pt(TX)) for i,q in enumerate(L_)]
        if mine and a>.25:   # two ticks, then blue
            cc='#1f9bff' if T>SEEN else '#8d99a6'; [S(c,skia.Path().moveTo(X+w-88+q*20,y+H-28).lineTo(X+w-78+q*20,y+H-18).lineTo(X+w-56+q*20,y+H-44),7,cc) for q in (0,1)]
    if k=='v':
        i=x; w=700; bub(c,150,y,w,170,False); av(c,78,y+40,54,who); c.drawString(NM[who],190,y+50,skia.Font(TF,40),pt(NC[who])); pl=A_[i]-.05<T<Z_[i]; c.drawCircle(230,y+108,42,pt(NC[who])); (rr(c,213,y+90,12,36,4,'#ffffff',None),rr(c,235,y+90,12,36,4,'#ffffff',None)) if False else ([c.drawRect(skia.Rect.MakeXYWH(q,y+90,11,36),pt('#ffffff')) for q in (214,234)] if pl else F(c,hexs_([(218,y+86),(218,y+130),(254,y+108)]),'#ffffff')); u=seg(T,A_[i],Z_[i])
        for q in range(26): g=12+44*abs(math.sin(q*1.9+i)*math.cos(q*.7+i*2)); g*=(1+.5*KT.env_(T,_l[i]['spk'])*math.sin(T*30+q)) if pl else 1; L(c,300+q*20,y+108-g/2,300+q*20,y+108+g/2,10,NC[who] if q/26<=u else '#c3cbd8')
    if k=='p': bub(c,150,y,740,656,False); av(c,78,y+40,54,who); (crime(c,168,y+18,704,530,T),c.drawString("Dinner's ready.",190,y+624,skia.Font(TF,58),pt(TX)))
    if k in 'sxg': cc={'s':'#fff3b0','x':'#ff5d6d','g':'#7fe07a'}[k]; sz={'s':44,'x':68,'g':68}[k]; f=skia.Font(TF,sz); w=f.measureText(x)+90; hh=h-30; c.save(); c.translate(540,y+hh/2); (k!='s') and c.scale(1+.05*math.sin(a*14)*math.exp(-2*a),1); c.drawRoundRect(skia.Rect.MakeXYWH(-w/2,-hh/2,w,hh),hh/2,hh/2,pt(cc)); k!='s' and c.drawRoundRect(skia.Rect.MakeXYWH(-w/2,-hh/2,w,hh),hh/2,hh/2,pt(LN,1,Style=skia.Paint.kStroke_Style,StrokeWidth=9)); c.drawString(x,-w/2+45,sz*.36,f,pt('#ffffff' if k=='x' else TX)); c.restore()
    c.restore()
def dots_(c,T,y,who='linda'):
    bub(c,150,y,230,110,False); av(c,78,y+40,54,who); [c.drawCircle(214+q*50,y+55-14*max(0,math.sin(T*9-q*.9)),15,pt('#8d99a6')) for q in range(3)]
TYP=[(DOTS,DOTS+.95),(DOTS+1.25,V2)] if V2-DOTS>1.6 else [(DOTS,V2)]
def screen(c,T,h,z=1.0):
    """the phone, h tall"""
    c.save(); c.clipRect(skia.Rect.MakeXYWH(0,0,1080,h)); c.drawRect(skia.Rect.MakeXYWH(0,0,1080,h),skia.Paint(Shader=lin((0,0),(0,h),['#8fd0f0','#b7b0f2','#f3b6d8'])))
    for q in range(60): x,y=(q*263)%1080,(q*397)%int(h); c.save(); c.translate(x,y); c.rotate(q*50); (heart(c,0,0,.34) if False else c.drawRoundRect(skia.Rect.MakeXYWH(-18,-18,36,36),10+8*(q%2),10+8*(q%2),pt('#ffffff',.14))); c.restore()
    foot=170; ty=T<TS_+.05; kb=0
    vis=[(m,hgt(m[2],m[3])) for m in MSG if T>=m[0]]; tot=sum(H*(ez(seg(T,m[0],m[0]+.20)) if m[0]>0 else 1) for m,H in vis); typ=any(a<=T<b for a,b in TYP); th=140*max([ez(seg(T,a,a+.12))*(1-ez(seg(T,b-.05,b))) for a,b in TYP]); y=min(h-foot-24-tot-th,226+124*ez(seg(T,PIN+.05,PIN+.28)))
    for m,H in vis:
        if y+H>150: one(c,T,m[0],m[1],m[2],m[3],y)
        y+=H*(ez(seg(T,m[0],m[0]+.20)) if m[0]>0 else 1)
    typ and dots_(c,T,h-foot-160)
    # header
    c.drawRect(skia.Rect.MakeXYWH(0,0,1080,190),pt('#5a3fd0')); k=T>HD-.1
    gone=RM+.05<T; av(c,120,110,62,'linda'); c.drawString("LINDA'S FAMILY",206,104,skia.Font(TF,66),pt('#ffffff'))
    on='Linda is typing...' if typ else ('Linda, Mom, Grandpa, Father Bob, Steve' if T>ADD else 'Linda, Mom, Grandpa, Father Bob, Mike'); c.drawString(on,208,160,skia.Font(TF,36),pt('#8fffb0' if typ else '#d8ccff'))
    if T>PIN+.05: k=bk(seg(T,PIN+.05,PIN+.28),1.2); c.save(); c.clipRect(skia.Rect.MakeXYWH(0,190,1080,140)); c.translate(0,-130*(1-k)); c.drawRect(skia.Rect.MakeXYWH(0,190,1080,122),pt('#fff3b0')); c.drawRect(skia.Rect.MakeXYWH(0,190,14,122),pt('#ff9d2e')); c.drawRect(skia.Rect.MakeXYWH(0,308,1080,6),pt('#c9a83a',.6)); c.drawString('PINNED BY MIKE',44,236,skia.Font(TF,34),pt('#c9620a')); c.drawString('...tastes like a crime scene.',44,290,skia.Font(TF,48),pt(TX)); c.restore()
    if SEEN<T<V1+1.2: k=bk(seg(T,SEEN,SEEN+.2),1.4)*(1-ez(seg(T,V1+1.0,V1+1.2))); c.save(); c.translate(1010,h-foot-20 if T<V1 else h-foot-20); c.restore()
    # input
    c.drawRect(skia.Rect.MakeXYWH(0,h-foot,1080,foot),pt('#f4f1ff'))
    if gone and T<99: c.drawRect(skia.Rect.MakeXYWH(0,h-foot,1080,foot),pt('#2a2140')); text(c,"You can't send messages here.",540,h-foot/2+18,56,'#b9b0d8')
    else:
        c.drawRoundRect(skia.Rect.MakeXYWH(30,h-foot+26,860,118),59,59,pt('#ffffff')); c.drawRoundRect(skia.Rect.MakeXYWH(30,h-foot+26,860,118),59,59,pt('#c9c0e8',1,Style=skia.Paint.kStroke_Style,StrokeWidth=5)); pr=.16*math.exp(-((T-TS_)/.07)**2); c.save(); c.translate(980,h-foot/2); c.scale(1-pr,1-pr); c.drawCircle(0,0,68,pt('#23c55e')); F(c,hexs_([(-26,-32),(40,0),(-26,32),(-14,0)]),'#ffffff'); c.restore()
        s=''.join((w['line'][:0]) for w in [])
        if T<TS_: W0=_l[0]['words']; n=sum(1 for w in W0 if T>=w[1]); s=' '.join(CR.split()[:n]); s=s if len(s)<27 else '...'+s[-26:]; c.drawString(s+('|' if int(T*3)%2 else ''),76,h-foot+106,skia.Font(TF,54),pt(TX))
        elif Z_[3]<T<PIN: c.drawString('Message',76,h-foot+106,skia.Font(TF,54),pt('#b9b3c6'))
    c.restore()
def finger(c,x,y,s=1): 
    c.save(); c.translate(x,y); c.rotate(-24); c.scale(s,s); z=cub([(-90,560),(-100,240),(-96,80),(-70,-10),(-30,-44),(30,-44),(70,-10),(96,80),(100,240),(90,560)],False); F(c,z,'#fbe3d6'); S(c,z,15); n=cub([(-44,60),(-48,10),(-26,-22),(0,-26),(26,-22),(48,10),(44,60),(20,76),(-20,76),(-44,60)],True); F(c,n,'#fff6f0'); S(c,n,9); c.restore()
def bed6(c,r):
    c.drawRect(skia.Rect.MakeLTRB(-400,-200,1500,1500),skia.Paint(Shader=lin((0,-200),(0,1500),['#241a5e','#3a2a86','#5a3fa8']))); [c.drawLine(x,-200,x,1500,pt('#6f52c4',.35,StrokeWidth=26)) for x in range(-380,1500,110)]
    rr(c,-40,420,330,440,10,'#ffffff',LN,15); c.drawRect(skia.Rect.MakeXYWH(-14,446,278,388),skia.Paint(Shader=lin((0,446),(0,834),['#0e1546','#3a4aa0']))); c.drawCircle(190,540,44,pt('#fff6c8')); [c.drawCircle(-14+(q*97)%270,460+(q*53)%240,4,pt('#ffffff',.9)) for q in range(12)]; L(c,125,446,125,834,12,'#ffffff'); L(c,-14,640,264,640,12,'#ffffff')
    c.drawRect(skia.Rect.MakeLTRB(-400,1440,1500,2400),pt('#2a1c62')); c.drawLine(-400,1440,1500,1440,pt(LN,1,StrokeWidth=11))
Lo.SETS['bed6_']=surf(bed6,1900,2600,1.15,400,200)
DR=A_[8]-.75
def mk_(T):
    d=_l
    return act(T,[(-1,dict(eye=.5,px=.1,py=.5,brow=6,mouth='smirk')),(A_[1]-.05,dict(eye=.45,hr=6,brow=16)),(TS_+.1,dict(mouth='smirk',eye=.35,hr=-5)),(HD+.1,dict(eye=.7,mouth='flat',hr=0,brow=10)),(HD+.45,dict(eye=1,brow=54,py=.35)),(A_[2]-.05,dict(eye=1,brow=58,hr=4)),(V1,dict(mouth='worry',brow=40,brow_a=-14,sweat=.8)),(G1,dict(px=-.3)),(G2,dict(px=.3)),(A_[4]-.1,dict(eye=1,brow=50,brow_a=20,mouth='grit',sweat=1.4,hr=0)),(PIN+.1,dict(eye=1,brow=60,brow_a=0,mouth='open',py=0)),(DOTS+.2,dict(mouth='grit',brow=40,brow_a=-18,py=.45,hr=0)),(V2,dict(mouth='worry')),(PH+.1,dict(eye=1,brow=60,mouth='open',hr=-5)),(A_[7]-.1,dict(brow=44,brow_a=-20,hr=5)),(DR+.1,dict(eye=1,px=.0,py=.1,mouth='grit',hr=0,brow=54,brow_a=-10)),(V4+.15,dict(px=.9,eye=1)),(Z_[8]+.1,dict(px=.9,mouth='worry')),(RM+.15,dict(px=0,py=.5,mouth='flat',brow=30,brow_a=0,sweat=0)),(ADD+.2,dict(eye=1,brow=58,mouth='open')),(ST0+.1,dict(mouth='flat',eye=.7,brow=10,brow_a=-12,sad=1)),(END,dict(px=0,py=0,eye=.45))],dict(MB,x=500,y=1960,sc=1.0,sweat=0,sad=0,gest=0,armL=(560,1000),armR=(700,960),bendL=1,handR='fist'))
def room6(c,T):
    im,b,r=Lo.st('bed6_'); c.drawImageRect(im,r,LQ); o=ez(seg(T,DR,DR+.55)); x0,y0,w,h=860,620,330,830
    rr(c,x0-26,y0-26,w+52,h+30,10,'#ffffff',LN,15); c.drawRect(skia.Rect.MakeXYWH(x0,y0,w,h),pt('#ffb35c' if o>0 else '#3a2a86'))
    if o>0:
        glow(c,x0+w/2,y0+400,620*o,'#ff9d4a',.8*o); c.save(); c.clipRect(skia.Rect.MakeXYWH(x0,y0,w,h)); p=act(T,[(0,dict(eye=.45,px=-.6,mouth='smile',brow=-6,brow_a=20)),(Z_[8],dict(mouth='smile',eye=.36))],dict(LB,x=x0+170,y=1490,sc=.62,th='red',armL=(420,1010),armR=(690,930),bendR=-1,handR=lambda c:plate(c))); chr_(c,'linda',T,p,lt=dict(warm_='#ffb35c')); c.restore()
    ww=w*(1-.84*o); rr(c,x0,y0,ww,h,4,'#7a5ad8',LN,13); o<.5 and c.drawCircle(x0+ww-34,y0+420,16,pt('#ffd15c'))
    # headboard and pillow
    z=cub([(120,1500),(100,1180),(180,1060),(480,1050),(780,1060),(860,1180),(840,1500)],False); z.close(); F(c,z,'#ff7f90'); S(c,z,17); z=cub([(190,1420),(170,1220),(260,1170),(480,1180),(700,1170),(790,1220),(770,1420),(480,1450),(190,1420)],True); F(c,z,'#ffffff'); S(c,z,14)
def plate(c): c.save(); c.scale(1.5,1.5); c.drawOval(skia.Rect.MakeXYWH(-70,-24,140,44),pt(LN)); c.drawOval(skia.Rect.MakeXYWH(-61,-19,122,34),pt('#ffffff')); z=cub([(-34,-14),(-36,-50),(0,-62),(36,-50),(34,-14),(0,-4),(-34,-14)],True); F(c,z,'#e8923a'); S(c,z,8); [ (L(c,sx*13-4,-40,sx*13+4,-32,4,LN),L(c,sx*13+4,-40,sx*13-4,-32,4,LN)) for sx in (-1,1)]; c.restore()
def mike6(c,T):
    p=mk_(T); m=chr_(c,'mike',T,p,feet=False); z=cub([(-60,1780),(60,1700),(320,1690),(500,1712),(700,1690),(960,1700),(1100,1780),(1300,2500),(-300,2500),(-60,1780)],True); F(c,z,'#3f8fe0'); S(c,z,17); [S(c,quad((150+q*230,1730),(130+q*230,1900),(90+q*240,2100)),10,'#2a6ab8') for q in range(4)]
    c.save(); c.translate(560,1720); c.rotate(-4); [c.drawCircle(x,30,40,pt(LN)) for x in (-150,150)]; rr(c,-150,-70,300,190,26,'#20222c',LN,13); rr(c,-40,-30,34,34,10,'#3a3f52',None) if False else None; c.drawCircle(-104,-28,18,pt('#3a3f52')); c.drawCircle(-104,-28,9,pt('#7fb4ff')); [c.drawCircle(x,30,30,pt('#fbe3d6')) for x in (-150,150)]; c.restore()
    glow(c,520,1500,640,'#7fc4ff',.34+.05*math.sin(T*7)); sh=.9*math.exp(-((T-RM)/.12)**2); sh>.05 and glow(c,520,1400,800,'#ff5d6d',sh)
def bubble_cam(c,T): q=KT.OV[0]; cam(c,*q)
SPL=1120
def split(c,t,a,d):
    T=t; c.save(); c.clipRect(skia.Rect.MakeXYWH(0,SPL,1080,1920-SPL)); q=KT.OV[0]; c.translate(0,560); cam(c,q[0],q[1],q[2],q[3]); room6(c,T); mike6(c,T); c.restore(); screen(c,T,SPL); c.drawRect(skia.Rect.MakeXYWH(0,SPL-9,1080,18),pt(LN))
    if TS_-.6<T<TS_+.55: k=ez(seg(T,TS_-.55,TS_-.06))*(1-ez(seg(T,TS_+.12,TS_+.5))); finger(c,lerp(1300,985,k),lerp(1700,1060,k)+20*math.exp(-((T-TS_)/.06)**2),1.0)
def solo(c,t,a,d): c.save(); cam(c,*KT.OV[0]); room6(c,t); mike6(c,t); c.restore()
def chatz(c,t,a,d): c.save(); q=KT.OV[0]; cam(c,*q); screen(c,t,1920); c.restore()
def mash(c,t,a,d):
    c.save(); cam(c,*KT.OV[0]); screen(c,t,1920); c.restore(); u=(t*9)%1; 
    if t<PIN+.1: x,y=((300,820),(760,900),(420,1010),(700,760))[int(t*9)%4]; finger(c,x,y+90*math.sin(u*math.pi*2)**2,1.5); [c.drawCircle(x,y,60+130*u,pt('#ffffff',.6*(1-u),Style=skia.Paint.kStroke_Style,StrokeWidth=12))]
def fin(c,t,a,d): split(c,t,a,d); title(c,a-.0,"WHO'S IN YOUR",'FAMILY CHAT?',1010,112,132)
def R(x,y,z,r=0,sy=960): return (x,y+(960-sy)/z,z,r)
M0=lambda z,r=0,x=520:(x,1025+18/(z*.72),z*.72,r)
EDL_=[
(0,'sp0',M0(1.0),M0(1.08),'s','',1165),
(1.98,'so',(500,1130,1.15,3),(500,1120,1.32,0),'s','zoom',1560),
(A_[1]-.10,'sp',M0(1.05),M0(1.16),'s','cut',1165),
(TS_+.42,'cz',(540,960,1.0,0),(600,860,1.16,0),'s','cut',1480),
(HD+.42,'so',(500,1200,1.05,0),(500,1190,1.45,0),'e','zoom',1560),
(V1-.10,'sp',M0(1.05),M0(1.15,1),'s','cut',1165),
(A_[4]-.10,'ma',(540,960,1.12,-3),(540,960,1.24,3),'s','whipl',1480),
(PIN+.02,'cz',(540,960,1.0,0),(440,738,1.32,0),'s','zoom',1480),
(DOTS-.05,'sp',M0(1.12),M0(1.35,-1),'s','cut',1165),
(V2-.06,'sp',M0(1.35,1),M0(1.45,2),'s','',1165),
(PH-.02,'cz',(540,960,1.0,0),(500,1090,1.18,0),'s','zoom',760),
(A_[7]-.10,'so',(500,1210,1.25,4),(500,1200,1.40,0),'e','whipl',1560),
(DR-.02,'so',(690,1180,1.0,0),(720,1160,1.10,0),'s','cut',1560),
(V4-.06,'so',(960,1010,1.7,-2),(980,1000,1.9,0),'s','zoom',1500),
(RM-.12,'sp',M0(1.1),M0(1.15),'s','cut',1165),
(ST0-.02,'sp',M0(1.2),M0(1.3),'s','',1165),
(END,'fin',M0(1.3),M0(1.42),'s','',1165)]
def split0(c,t,a,d):
    split(c,t,a,d); a<1.55 and title(c,a+.3,"HE'S IN THE",'WRONG CHAT',620,130,170)
film('chat',EDL_,dict(sp0=split0,sp=split,cz=chatz,so=solo,ma=mash,fin=fin),{'cooking','crime','scene.','Dave.','not','told','Linda.','Delete!','all','ready.','hungry!','are.','family!'},shk=dict(so=lambda t,a:imp(t,HD+.45,22)+imp(t,A_[7],16),sp=lambda t,a:imp(t,TS_,10)+imp(t,RM,26)+imp(t,ADD,16),cz=lambda t,a:imp(t,PH,18)),capend={'ready.':0})
KT.CAPY[:]=[(KT.ET[i]-.04,KT.ET[i+1]-.04,.628) for i,e in enumerate(KT.EDL) if e[1] in ('sp','sp0','fin')]      # above his head, not on it
if __name__=='__main__': KT.main()
