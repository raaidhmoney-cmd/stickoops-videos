import skia, math, random, sys, numpy as np, subprocess, os
from rig import *
import os as _os
W,H=(1920,1080) if _os.environ.get('WIDE') else (1080,1920); FPS,DUR=30,14.4
FD='/root/.claude/skills/synced/a95940af-8934-462a-9c20-43c52aabc0b4_064d4247-8b58-43a2-8ee9-de35ac236e06/toon2d-shorts/toon2d/fonts/Poppins-ExtraBold.ttf'
TF=skia.Typeface.MakeFromFile(FD); TF2=skia.Typeface.MakeFromFile('/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf')
def cl(x,a=0.,b=1.): return max(a,min(b,x))
def ez(x): x=cl(x); return x*x*(3-2*x)
def eo(x): x=cl(x); return 1-(1-x)**3
def bk(x,s=1.9): x=cl(x)-1; return x*x*((s+1)*x+s)+1
def seg(t,a,b): return cl((t-a)/(b-a))
def bl(A,B,k):
    o=dict(A)
    for q in B:
        a,b=A.get(q),B[q]
        if isinstance(b,tuple) and isinstance(a,tuple): o[q]=(lerp(a[0],b[0],k),lerp(a[1],b[1],k))
        elif isinstance(b,(int,float)) and isinstance(a,(int,float)): o[q]=lerp(a,b,k)
        else: o[q]=b if k>=.45 else a
    return o
def blur(p,s): p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,s)); return p
def pt(h,a=1,**k): return skia.Paint(Color=col(h,a),AntiAlias=True,**k)
def rr(c,x,y,w,h,r,f,ol=None,ow=6):
    c.drawRoundRect(skia.Rect.MakeXYWH(x,y,w,h),r,r,pt(f))
    if ol: c.drawRoundRect(skia.Rect.MakeXYWH(x,y,w,h),r,r,pt(ol,1,Style=skia.Paint.kStroke_Style,StrokeWidth=ow))
def lin(a,b,cols,pos=None): return skia.GradientShader.MakeLinear([a,b],[col(*x) if isinstance(x,tuple) else col(x) for x in cols],pos)
def rad(ct,r,cols,pos=None): return skia.GradientShader.MakeRadial(ct,r,[col(*x) if isinstance(x,tuple) else col(x) for x in cols],pos)
def text(c,s,cx,y,size,fill='#ffffff',out=None,ow=0,tf=TF,sh=0):
    f=skia.Font(tf,size); f.setSubpixel(True); w=f.measureText(s); x=cx-w/2; b=skia.TextBlob.MakeFromString(s,f)
    if sh: c.drawTextBlob(b,x,y+sh,pt('#000000',.55,Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=ow,StrokeJoin=skia.Paint.kRound_Join))
    if out: c.drawTextBlob(b,x,y,pt(out,1,Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=ow,StrokeJoin=skia.Paint.kRound_Join))
    c.drawTextBlob(b,x,y,pt(fill)); return w

# ---------------------------------------------------------------- set
OX,OY,BW,BH,BS=300,200,1680,2320,1.5
FL=1300
def paint_room():
    s=skia.Surface(int(BW*BS),int(BH*BS)); c=s.getCanvas(); c.scale(BS,BS); c.translate(OX,OY); ln='#1c3a44'
    c.drawRect(skia.Rect.MakeLTRB(-300,-200,1380,FL),skia.Paint(Shader=lin((0,-200),(0,FL),['#1f6d78','#3c98a0','#58b3b3'])))
    for i in range(-300,1400,84):
        c.drawRect(skia.Rect.MakeXYWH(i,-200,42,FL+200),pt('#ffffff',.045))
        for j in range(-160,FL-190,118):
            y=j+(59 if (i//84)%2 else 0); q=cub([(i+21,y-15),(i+36,y-6),(i+36,y+10),(i+21,y+18),(i+6,y+10),(i+6,y-6),(i+21,y-15)],True); c.drawPath(q,pt('#0e4b57',.20))
    # wainscot
    c.drawRect(skia.Rect.MakeLTRB(-300,1070,1380,FL),skia.Paint(Shader=lin((0,1070),(0,FL),['#f3e6cf','#d9c4a1'])))
    c.drawRect(skia.Rect.MakeLTRB(-300,1050,1380,1082),pt('#fff4de')); 
    for y in (1050,1082): c.drawLine(-300,y,1380,y,pt(ln,1,StrokeWidth=6))
    for x in range(-280,1400,190):
        rr(c,x,1108,158,140,10,'#eadbbd','#a98f68',5); c.drawLine(x+10,1240,x+148,1240,pt('#ffffff',.6,StrokeWidth=5))
    c.drawRect(skia.Rect.MakeLTRB(-300,1266,1380,FL),pt('#fff4de')); c.drawLine(-300,1266,1380,1266,pt('#a98f68',1,StrokeWidth=5))
    # floor
    c.drawRect(skia.Rect.MakeLTRB(-300,FL,1380,2120),skia.Paint(Shader=lin((0,FL),(0,2120),['#b9743f','#d8924f','#a9632f'])))
    ys=[FL]; st=26
    while ys[-1]<2120: ys.append(ys[-1]+st); st*=1.27
    rnd=random.Random(4)
    for a,b in zip(ys,ys[1:]):
        x=-300+rnd.random()*100
        while x<1380:
            w=rnd.uniform(240,520)*(1+(a-FL)/1400); c.drawRect(skia.Rect.MakeLTRB(x,a,x+w,b),pt('#ffd9a0' if rnd.random()<.5 else '#6b3417',rnd.uniform(.03,.16)))
            c.drawLine(x,a,x-(540-x)*.02,b,pt('#5b2c14',.75,StrokeWidth=4))
            for _ in range(3):
                yy=rnd.uniform(a+3,b-3); xx=rnd.uniform(x,x+w*.7); c.drawPath(quad((xx,yy),(xx+w*.12,yy-3),(xx+w*.25,yy)),pt('#5b2c14',.28,Style=skia.Paint.kStroke_Style,StrokeWidth=3))
            x+=w
        c.drawLine(-300,a,1380,a,pt('#5b2c14',.8,StrokeWidth=4))
    c.drawLine(-300,FL,1380,FL,pt(ln,1,StrokeWidth=7))
    # window with night city
    wx,wy,ww,wh=622,330,400,520
    c.drawRect(skia.Rect.MakeXYWH(wx+14,wy+22,ww+30,wh+36),blur(pt('#06262e',.45),16))
    rr(c,wx-26,wy-26,ww+52,wh+52,14,'#fff4de',ln,8)
    c.save(); c.clipRect(skia.Rect.MakeXYWH(wx,wy,ww,wh)); c.drawRect(skia.Rect.MakeXYWH(wx,wy,ww,wh),skia.Paint(Shader=lin((0,wy),(0,wy+wh),['#1a1b4b','#4a3b86','#d9739a','#ffb27a'],[0,.45,.82,1])))
    c.drawCircle(wx+290,wy+110,130,skia.Paint(Shader=rad((wx+290,wy+110),130,[('#fff3c4',.65),('#fff3c4',0)]))); c.drawCircle(wx+290,wy+110,48,pt('#fff6d8')); c.drawCircle(wx+276,wy+98,9,pt('#ecdcae')); c.drawCircle(wx+304,wy+124,13,pt('#ecdcae'))
    for _ in range(40): c.drawCircle(wx+rnd.random()*ww,wy+rnd.random()*250,rnd.uniform(1,3),pt('#ffffff',rnd.uniform(.4,1)))
    for lay,(cc,mn,mx) in enumerate((('#3a2f6e',190,320),('#221c4d',90,240))):
        x=wx-20
        while x<wx+ww:
            w=rnd.uniform(46,86); h=rnd.uniform(mn,mx); c.drawRect(skia.Rect.MakeXYWH(x,wy+wh-h,w,h),pt(cc))
            for yy in range(int(wy+wh-h+14),wy+wh,24):
                for xx in range(int(x+9),int(x+w-10),18):
                    if rnd.random()<.45: c.drawRect(skia.Rect.MakeXYWH(xx,yy,8,12),pt('#ffd98a',.85 if lay else .45))
            x+=w+4
    c.drawPath(cub([(wx+40,wy),(wx+90,wy),(wx+150,wy),(wx+180,wy),(wx+120,wy+200),(wx+60,wy+380),(wx,wy+wh),(wx-10,wy+wh),(wx-10,wy+wh),(wx-10,wy+wh-120)],True),pt('#ffffff',.07)); c.restore()
    for a in ((wx+ww/2,wy,wx+ww/2,wy+wh),(wx,wy+wh*.42,wx+ww,wy+wh*.42)):
        c.drawLine(*a,pt(ln,1,StrokeWidth=24)); c.drawLine(*a,pt('#fff4de',1,StrokeWidth=12))
    c.drawRect(skia.Rect.MakeXYWH(wx,wy,ww,wh),pt(ln,1,Style=skia.Paint.kStroke_Style,StrokeWidth=6)); rr(c,wx-46,wy+wh+20,ww+92,34,8,'#fff4de',ln,7)
    c.drawLine(560,276,1086,276,pt(ln,1,StrokeWidth=24)); c.drawLine(560,276,1086,276,pt('#ffc857',1,StrokeWidth=12)); 
    for side in (0,1):
        c.save()
        if side: c.translate(2*(wx+ww/2),0); c.scale(-1,1)
        q=cub([(566,284),(620,290),(700,288),(738,284),(736,460),(690,620),(618,700),(622,800),(640,900),(650,950),(620,966),(586,956),(560,962),(556,760),(572,480),(566,284)],True)
        c.drawPath(q,skia.Paint(Shader=lin((560,0),(740,0),['#e2524f','#f77c62','#d64a4d']),AntiAlias=True))
        for k in (606,648,690): c.drawPath(quad((k,288),(k-4,520),(k-34 if k>620 else k-10,690)),pt('#a92f3c',.7,Style=skia.Paint.kStroke_Style,StrokeWidth=6))
        c.drawPath(q,pt(ln,1,Style=skia.Paint.kStroke_Style,StrokeWidth=9,StrokeJoin=skia.Paint.kRound_Join)); c.drawLine(566,706,628,700,pt(ln,1,StrokeWidth=26)); c.drawLine(568,706,626,700,pt('#ffc857',1,StrokeWidth=14)); c.restore()
    # wardrobe with mirror
    c.drawRect(skia.Rect.MakeXYWH(-120,330,560,990),blur(pt('#06262e',.5),22))
    rr(c,-150,300,560,1010,16,'#8a4b2c',ln,9); rr(c,-166,276,592,54,14,'#a65f38',ln,8)
    rr(c,-122,356,250,850,10,'#a65f38',ln,6); rr(c,-92,392,190,350,8,'#8f4f2f','#5b2c14',5); rr(c,-92,780,190,380,8,'#8f4f2f','#5b2c14',5)
    rr(c,150,356,232,850,10,'#a65f38',ln,6); rr(c,172,380,188,802,90,'#ffc857',ln,7)
    m=skia.Path(); m.addRoundRect(skia.Rect.MakeXYWH(188,398,156,766),76,76); c.save(); c.clipPath(m,skia.ClipOp.kIntersect,True); c.drawRect(skia.Rect.MakeXYWH(180,390,180,790),skia.Paint(Shader=lin((188,398),(344,1164),['#d8f6f4','#8fd2d6','#4f9fae'])))
    for x in (200,250): c.drawLine(x+190,390,x-120,900,pt('#ffffff',.38,StrokeWidth=26 if x==200 else 10))
    c.restore(); c.drawPath(m,pt(ln,1,Style=skia.Paint.kStroke_Style,StrokeWidth=6)); c.drawCircle(138,790,12,pt('#ffc857')); c.drawCircle(138,790,12,pt(ln,1,Style=skia.Paint.kStroke_Style,StrokeWidth=5))
    rr(c,-150,1220,560,90,8,'#74401f',ln,8)
    # wedding photo
    rr(c,452,470,120,150,8,'#ffc857',ln,7); rr(c,466,484,92,122,4,'#fdeedd',ln,4)
    c.save(); c.clipRect(skia.Rect.MakeXYWH(466,484,92,122)); c.translate(486,498); c.scale(.075,.075); c.translate(-330,80); mike(c,P()); c.translate(540,0); linda(c,LP()); c.restore()
    # rug
    e=skia.Rect.MakeLTRB(-40,1400,1120,1660); c.drawOval(e.makeOffset(0,12),blur(pt('#3b1a0a',.4),8)); c.drawOval(e,pt('#7a3fa0')); 
    for k,cc in ((26,'#ffd15c'),(44,'#9b5bc4'),(120,'#7a3fa0'),(132,'#ffd15c'),(142,'#b983dc')): c.drawOval(e.makeInset(k*1.6,k*.62),pt(cc))
    c.drawOval(e,pt(ln,1,Style=skia.Paint.kStroke_Style,StrokeWidth=8))
    # light: lamp glow, moon pool, corners
    c.drawPaint(skia.Paint(Shader=rad((520,560),1100,[('#ffe2a8',.42),('#ffe2a8',.10),('#ffe2a8',0)],[0,.5,1]),BlendMode=skia.BlendMode.kScreen))
    c.drawPaint(skia.Paint(Shader=lin((0,-200),(0,500),[('#041820',.62),('#041820',0)])))
    c.drawPaint(skia.Paint(Shader=rad((540,900),1350,[('#07131f',0),('#07131f',0),('#07131f',.62)],[0,.5,1])))
    return s.makeImageSnapshot()
ROOM=None; LQ=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)
ROOMB=None
def room(c,b=False): c.drawImageRect(ROOMB if b else ROOM,skia.Rect.MakeXYWH(-OX,-OY,BW,BH),LQ)
def cam(c,cx,cy,z,rot=0,depth=1.0):
    c.translate(W/2,H/2); c.rotate(rot*depth); zz=1+(z-1)*(0.80+.2*depth) if depth<1 else z; c.scale(zz,zz); c.translate(-(540+(cx-540)*depth),-(960+(cy-960)*depth))
FY,SC=1500,.76
MX,LX=822,272
def shadow(c,x,y,w=190): c.drawOval(skia.Rect.MakeXYWH(x-w,y-26,2*w,58),blur(pt('#1b0a18',.55),14))
def put(c,fn,p,t,x,y,sc,flip):
    FLIP[0]=flip; c.save(); c.translate(x,y); c.scale(-sc if flip else sc,sc); c.translate(-500,-1365); fn(c,p,t); c.restore()
def place(c,who,p,t,x=None,y=FY,sc=SC,sh=True):
    if who=='m': x=MX if x is None else x; sh and shadow(c,x-4,y+4); put(c,mike,p,t,x,y,sc,True)
    else: x=LX if x is None else x; sh and shadow(c,x+8,y+4); put(c,linda,p,t,x,y,sc,False)
def bubble(c,lines,cx,cy,k,size=64,tail=(0,1),tx=0,fill='#ffffff'):
    if k<=0: return
    f=skia.Font(TF,size); w=max(f.measureText(l) for l in lines)+76; h=len(lines)*size*1.06+52
    c.save(); c.translate(cx,cy); c.scale(k,k)
    p=skia.Path(); p.addRoundRect(skia.Rect.MakeXYWH(-w/2,-h/2,w,h),46,46)
    if tail:
        q=skia.Path(); q.moveTo(tx-34,h/2-8); q.quadTo(tx-20,h/2+36,tx+(-46 if tail[0]<0 else 46 if tail[0]>0 else 0),h/2+66); q.quadTo(tx+30,h/2+30,tx+36,h/2-8); q.close(); p=skia.Op(p,q,skia.PathOp.kUnion_PathOp)
    c.save(); c.translate(0,12); c.drawPath(p,blur(pt('#000000',.4),9)); c.restore()
    F(c,p,fill); S(c,p,10)
    for i,l in enumerate(lines): text(c,l,0,-h/2+26+size*(.86+i*1.06),size,'#121212')
    c.restore()

def cap(c,a,lines,y=1190,size=112,key=()):
    """lines: list of lists of (word,time). Words pop in one by one; newest word is yellow."""
    f=skia.Font(TF,size); sp=size*.33; al=[w for l in lines for w in l]; on=[w for w in al if a>=w[1]]
    if not on: return
    cur=on[-1]; hold=a-cur[1]
    for i,l in enumerate(lines):
        ws=[f.measureText(w) for w,_ in l]; tot=sum(ws)+sp*(len(l)-1); x=W/2-tot/2; yy=y+(i-(len(lines)-1)/2)*size*1.05+size*.35
        for (w,t0),ww in zip(l,ws):
            if a>=t0:
                q=cl((a-t0)/.14); k=1+.16*(1-eo(q)) if t0>0 else 1; c.save(); c.translate(x+ww/2,yy-size*.35); c.scale(k,k)
                hot=((w,t0) is cur or (w,t0)==cur) and hold<.5 or w in key
                text(c,w,0,size*.35,size,'#ffe14a' if hot else '#ffffff','#050505',size*.24,sh=size*.07); c.restore()
            x+=ww+sp
# ---------------------------------------------------------------- bomb
YES,NO=(-250,-196),(250,-196)
def wire(c,a,b,cc,ph,cut=False):
    p=cub([a,(a[0]*1.9,a[1]-150),(b[0]*1.35,b[1]+130),b]); S(c,p,28); S(c,p,17,cc); 
    q=cub([(a[0]-3,a[1]-3),(a[0]*1.9-4,a[1]-153),(b[0]*1.35-4,b[1]+127),(b[0]-3,b[1])]); c.drawPath(q,pt('#ffffff',.5,Style=skia.Paint.kStroke_Style,StrokeWidth=4,StrokeCap=skia.Paint.kRound_Cap))
def bomb(c,x,y,sc,num,t,red=1,hot=None,table=True):
    c.save(); c.translate(x,y); c.scale(sc,sc)
    if table:
        c.drawOval(skia.Rect.MakeXYWH(-300,196,600,80),blur(pt('#1b0a18',.6),14))
        for q in (-170,170): S(c,quad((q,90),(q*1.05,160),(q*1.18,226)),34); S(c,quad((q,90),(q*1.05,160),(q*1.18,226)),18,'#8a4b2c')
        e=skia.Path(); e.addOval(skia.Rect.MakeXYWH(-292,42,584,116)); c.save(); c.translate(0,22); F(c,e,'#6b3417'); S(c,e,12); c.restore(); F(c,e,'#c47a44'); c.drawOval(skia.Rect.MakeXYWH(-258,54,516,84),pt('#dc9458')); S(c,e,12)
    wire(c,(-96,-60),YES,'#ff3b3b',0); wire(c,(96,-60),NO,'#2fc45a',0)
    for i,xx in enumerate((-176,-60,56)):
        r=skia.Rect.MakeXYWH(xx,-92,120,196); c.drawRoundRect(r,22,22,skia.Paint(Shader=lin((xx,0),(xx+120,0),['#a81722','#f0383f','#ff6a5f','#c81f2b','#8d101b'],[0,.25,.42,.75,1]),AntiAlias=True)); c.drawRoundRect(r,22,22,pt('#050505',1,Style=skia.Paint.kStroke_Style,StrokeWidth=11))
        c.drawOval(skia.Rect.MakeXYWH(xx+8,-104,104,34),pt('#ff8a78')); c.drawOval(skia.Rect.MakeXYWH(xx+8,-104,104,34),pt('#050505',1,Style=skia.Paint.kStroke_Style,StrokeWidth=8))
    rr(c,-190,58,380,24,8,'#3a3a44','#050505',8)
    rr(c,-150,-58,300,118,20,'#2a2c36','#050505',11); rr(c,-128,-40,256,82,10,'#12070a','#050505',6)
    cc='#ff3a2f' if red else '#46ff7c'
    c.drawRect(skia.Rect.MakeXYWH(-120,-34,240,70),blur(pt(cc,.35),18)); text(c,num,0,30,78,cc,tf=TF2)
    for (lx,ly),s,fc,on in ((YES,'YES','#ff4b4b',hot=='y'),(NO,'NO','#2fc45a',hot=='n')):
        c.save(); c.translate(lx,ly); c.rotate((-7 if lx<0 else 7)+math.sin(t*3+lx)*2); k=1.18 if on else 1; c.scale(k,k); text(c,s,0,26,92,fc,'#050505',24,sh=6); c.restore()
    c.restore()
def pliers(c,x,y,rot,op,sc=1.0,arm=None):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(sc,sc)
    for s in (-1,1):
        c.save(); c.rotate(s*(5+op*15)); h=cub([(0,0),(s*46,50),(s*58,130),(s*34,230)]); S(c,h,46); S(c,h,30,'#ffb52e'); 
        j=cub([(-s*4,6),(-s*40,-30),(-s*30,-92),(-s*2,-118),(-s*2,-80),(s*10,-30),(s*16,0)],True); F(c,j,'#aeb9c4'); S(c,j,10); c.restore()
    c.drawCircle(0,0,17,pt('#6d7884')); c.drawCircle(0,0,17,pt('#050505',1,Style=skia.Paint.kStroke_Style,StrokeWidth=8))
    if arm:
        S(c,quad((0,150),(arm[0]*.3,arm[1]*.6),arm),30); c.drawCircle(0,146,44,pt('#050505'))
        for i in range(4): c.drawLine(-58,112+i*24,54,108+i*24,pt('#050505',1,StrokeWidth=19,StrokeCap=skia.Paint.kRound_Cap)); c.drawLine(-46,107+i*24,30,104+i*24,pt('#ffffff',.22,StrokeWidth=4,StrokeCap=skia.Paint.kRound_Cap))
    c.restore()
def skull(c,x,y,k,t):
    if k<=0:return
    c.save(); c.translate(x,y+math.sin(t*9)*5); c.scale(k,k); p=skia.Path(); p.addOval(skia.Rect.MakeXYWH(-62,-66,124,108)); q=skia.Path(); q.addRoundRect(skia.Rect.MakeXYWH(-36,16,72,52),12,12); p=skia.Op(p,q,skia.PathOp.kUnion_PathOp); F(c,p,'#ffffff'); S(c,p,10)
    for s in (-1,1): c.drawOval(skia.Rect.MakeXYWH(s*27-17,-24,34,40),pt('#050505'))
    for xx in (-13,0,13): c.drawLine(xx,46,xx,66,pt('#050505',1,StrokeWidth=6))
    c.restore()
def sign(c,x,y,rot,lines,burnt=0,k=1,size=62,st=250):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); S(c,quad((0,60),(0,160),(0,st)),30); S(c,quad((0,60),(0,160),(0,st)),16,'#c98a4e'); w,h=430,212
    if burnt:
        p=skia.Path(); r=random.Random(3); p.moveTo(-w/2,-h/2+40)
        for i in range(12): p.lineTo(-w/2+w*i/14,-h/2+r.uniform(0,56))
        for i in range(8): p.lineTo(w/2-w*.18+r.uniform(-46,36),-h/2+h*i/8+20)
        for i in range(12): p.lineTo(w*.3-w*i/14*.95,h/2-r.uniform(0,40))
        p.close(); F(c,p,'#6e5b47'); S(c,p,22,'#ff8a2a'); S(c,p,11)
    else: rr(c,-w/2,-h/2,w,h,18,'#fff8e6','#050505',12); c.drawRoundRect(skia.Rect.MakeXYWH(-w/2+15,-h/2+15,w-30,h-30),10,10,pt('#ff5d73',1,Style=skia.Paint.kStroke_Style,StrokeWidth=6))
    for i,l in enumerate(lines): text(c,l,-20 if burnt else 0,(-14 if len(lines)>1 else 24)+i*size*1.12,size,'#1b120c' if burnt else '#e3263e')
    c.restore()
def heart(c,x,y,s,a=1):
    p=cub([(0,30),(-50,-4),(-46,-44),(-20,-44),(-6,-44),(0,-32),(0,-24),(0,-32),(6,-44),(20,-44),(46,-44),(50,-4),(0,30)],True); c.save(); c.translate(x,y); c.scale(s,s); F(c,p,col('#ff4f73',a)); S(c,p,7,col('#050505',a)); c.restore()
def alarm(c,t,k):
    if k<=0:return
    pul=.5+.5*math.sin(t*2*math.pi*1.6); c.drawPaint(skia.Paint(Color=skia.Color(int(lerp(255,205,k)),int(lerp(255,92+34*pul,k)),int(lerp(255,104+30*pul,k))),BlendMode=skia.BlendMode.kMultiply))
    for q in (0,math.pi):
        a=t*3.4+q; p=skia.Path(); cx,cy=540,-120; L=2600; p.moveTo(cx,cy); p.lineTo(cx+L*math.sin(a*.5-.2),cy+L*abs(math.cos(a*.5-.2))); p.lineTo(cx+L*math.sin(a*.5+.2),cy+L*abs(math.cos(a*.5+.2))); p.close()
        c.drawPath(p,skia.Paint(Shader=rad((cx,cy),2300,[('#ff5a3c',.55*k),('#ff2a2a',0)]),BlendMode=skia.BlendMode.kScreen,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,40)))
    c.drawPaint(skia.Paint(Shader=rad((540,900),1250,[('#000000',0),('#000000',0),('#1a0004',.7*k)],[0,.45,1])))
def warm(c,k=1): c.drawPaint(skia.Paint(Shader=rad((540,700),1200,[('#ffdf9e',.16*k),('#ffdf9e',0)]),BlendMode=skia.BlendMode.kScreen)); c.drawPaint(skia.Paint(Shader=rad((540,960),1250,[('#0b0a1c',0),('#0b0a1c',0),('#0b0a1c',.45)],[0,.6,1])))
def shake(t,t0,amp,d=.5):
    k=cl(1-(t-t0)/d) if t>=t0 else 0; return amp*k*k*math.sin(t*97),amp*k*k*math.cos(t*83)
def blink(t,times): 
    for b in times:
        if b<=t<b+.14: return 1-math.sin((t-b)/.14*math.pi)
    return 1
def hud(c,num,t,k=1,y=1215):
    b=(t%.5)/.5; z=k*(1+.14*(1-eo(b*2))); c.save(); c.translate(540,y); c.scale(z,z); text(c,num,0,62,176,'#ff3426','#050505',34,tf=TF2,sh=9); c.restore()


# ---------------------------------------------------------------- poses
SMUG=P(eye=.05); 
SHOCK=P(eye=1,px=.25,py=.05,smirk=0,mouth='open',m=.9,brow=62,armL=(290,1010),armR=(720,960),bendL=1,bendR=-1,handL='open',handR='open',hair=.9,sweat=.7)
PANIC=P(eye=.95,px=.3,py=.25,smirk=0,mouth='grit',brow=40,brow_a=-14,armL=(560,930),armR=(700,900),bendL=1,bendR=1,handL='fist',handR='fist',hair=.45,sweat=1)
LIDLE=LP(); LGRIN=LP(eye=.92,px=.35,mouth='grin',brow_a=24,blush=.3,handR='fist',armR=(640,980)); LSOFT=LP(eye=.62,mouth='smile',blush=1,brow=14,armL=(470,850),armR=(590,850),bendL=1,bendR=-1,handL='fist',handR='fist',hr=-5)
LMAD=LP(eye=.34,px=.55,mouth='lips',brow_a=26,blush=.2,armL=(392,1000),armR=(610,1000),bendL=1,bendR=-1,handR='fist',hr=3)
CUT=[0,1.75,3.45,5.05,6.2,7.9,9.55,10.35,11.35,11.95]
def alarm_soft(c,t,k):
    if k<=0:return
    pul=.5+.5*math.sin(t*2*math.pi*1.6); c.drawPaint(skia.Paint(Color=skia.Color(255,int(lerp(255,196+22*pul,k)),int(lerp(255,190+22*pul,k))),BlendMode=skia.BlendMode.kMultiply)); c.drawPaint(skia.Paint(Shader=rad((540,900),1250,[('#000000',0),('#000000',0),('#1a0004',.55*k)],[0,.5,1])))
def wide(c,t,cx,cy,z,rot,m,l,al=0,extra=None,mid=None,sx=0,sy=0,dof=False):
    a0=t-max(v for v in CUT if t>=v-1e-6)
    if t>1.7: z*=1+.07*(1-eo(a0/.2))
    c.save(); cam(c,cx+sx*.7,cy+sy*.7,z,rot,.86); room(c,dof); c.restore(); alarm(c,t,al)
    c.save(); cam(c,cx+sx,cy+sy,z,rot); 
    if mid: mid(c)
    if l: place(c,'l',l,t,l.get('x'))
    if m: place(c,'m',m,t,m.get('x'))
    if extra: extra(c)
    c.restore(); alarm_soft(c,t,al)
def frame(c,t):
    c.clear(skia.ColorBLACK); i=max(k for k,v in enumerate(CUT) if t>=v-1e-6); a=t-CUT[i]
    if i==0:   # the question
        k=bk(seg(a,.95,1.16)); m=bl(P(eye=.05*blink(a,[.5])+0.0),SHOCK,k); m['sq']=1+.09*math.sin(cl((a-.95)/.32)*math.pi)-(.07*math.sin(cl((a-.78)/.17)*math.pi)); m['hy']=math.sin(a*5)*3
        l=bl(LIDLE,LP(eye=.7,brow=26,mouth='lips'),ez(seg(a,.55,.8))); l['eye']*=blink(a,[.32]); l['lean']=2.6*math.sin(a*5.2); l['sway']=16*math.sin(a*5.2-.7); l['armR']=(680+20*math.sin(a*6),930)
        z=lerp(1.0,1.075,ez(a/1.7)); wide(c,t,540,960+20*ez(a/1.7),z,0,m,l); warm(c)
        cap(c,a,[[('DO',0),('I',0),('LOOK',0)],[('FAT',.22),('IN',.40),('THIS?',.52)]],1190,122,key=('FAT',))
    elif i==1: # bomb drop
        al=ez(seg(a,.0,.1)); d=seg(a,.12,.40); y=lerp(-500,1360,d*d); land=.40; sx,sy=shake(a,land,34,.6)
        b=1-.18*math.sin(cl((a-land)/.16)*math.pi) if a>land else 1.05
        m=dict(SHOCK); m['py']=lerp(-.7,.5,ez(seg(a,.2,.45))); m['px']=.5; j=math.sin(cl((a-land)/.35)*math.pi) if a>land else 0; m['hy']=-26*j; m['sq']=1+.05*j; m['mouth']='grit' if a>.75 else 'open'
        l=dict(LP(eye=.7,px=.3,mouth='smile')); l['sway']=30*j; l['eye']*=blink(a,[1.2])
        k=ez(seg(a,.62,1.05)); z=lerp(1.0,1.27,k)+.04*seg(a,1.05,1.7)
        def ex(c):
            if a>land:
                for q in range(12):
                    g=seg(a,land,land+.5); an=math.pi*(q/11); r=lerp(60,420,eo(g)); c.drawCircle(560+r*math.cos(an),1560-r*.25*math.sin(an),lerp(46,8,g),pt('#e9cfae',.8*(1-g)))
            c.save(); c.translate(552,1500); c.scale(2-b,b); c.translate(-552,-1500); bomb(c,552,y,.92,'00:05' if a<1.3 else '00:04',t); c.restore()
        wide(c,t,lerp(540,552,k),lerp(960,1110,k),z,0,m,l,extra=ex,sx=sx,sy=sy,al=al)
        if a<.1: c.drawPaint(pt('#ffffff',.8*(1-a/.1)))
    elif i==2: # Mike close-up
        dart=math.copysign(1,math.sin(a*7.2)); m=dict(PANIC); m['px']=lerp(m['px'],.8*dart,.95); m['py']=.3; m['hy']=math.sin(a*46)*3.2; m['hx']=math.cos(a*39)*2.6; m['hair']=.4+.1*math.sin(a*30)
        m['armL']=(420,1040); m['armR']=(735+4*math.sin(a*33),945+5*math.sin(a*27)); m['handL']='fist'; m['bendL']=1; z=lerp(1.72,1.95,ez(a/1.6)); 
        wide(c,t,800,982,z,lerp(-2.5,-5,ez(a/1.6)),m,None,sx=math.sin(a*31)*2,al=.95,dof=True,extra=lambda c:pliers(c,822-(m['armR'][0]-500)*.76-6,1500+(m['armR'][1]-1365)*.76-78,-6+math.sin(a*21)*5,.5+.5*math.sin(a*14),.56,arm=(26,150)))
        hud(c,'00:04' if a<.75 else '00:03',t)
    elif i==3: # Linda close-up
        l=dict(LGRIN); l['twitch']=.55*max(0,math.sin(a*26)) if a>.45 else 0; l['hr']=lerp(-2,7,ez(a/1.0)); l['eye']=.92; z=lerp(1.55,1.76,ez(a/1.1))
        wide(c,t,300,966,z,lerp(1.5,4,ez(a/1.1)),None,l,al=.9,dof=True); cap(c,a,[[('WELL?',.30)]],1215,170)
    elif i==4: # wires insert
        k=ez(seg(a,.62,.86)); x=lerp(262,818,k); y=1215-130*math.sin(k*math.pi)
        c.save(); cam(c,560,1230,1.35+.06*a,0,.86); room(c,True); c.restore(); alarm(c,t,.95); c.drawPaint(pt('#12060c',.25))
        sh=math.sin(a*60)*(3 if a>.9 else 1.5); c.save(); c.translate(sh,0); bomb(c,540,1240,1.4,'00:03' if a<.7 else '00:02',t,hot='y' if .2<a<.6 else 'n' if a>.86 else None); 
        pliers(c,x,y,lerp(14,-14,k),.6+.4*math.sin(a*19),1.4,arm=(lerp(-60,60,k),900)); c.restore(); alarm_soft(c,t,.9)
        skull(c,200,640,bk(seg(a,.28,.42))*(1-seg(a,.62,.7))*1.5,t); skull(c,880,640,bk(seg(a,.94,1.08))*1.5,t)
    elif i==5: # the "perfect" sign
        k=ez(seg(a,.30,.46)); m=bl(PANIC,P(eye=.05,px=.5,smirk=1,mouth='smirk',armL=(560,1000),bendL=1,handL='fist',armR=(752,868),bendR=1,handR='fist'),k); s=bk(seg(a,.46,.70),1.5)
        m['sq']=1+.05*math.sin(cl((a-.3)/.3)*math.pi); al=1-ez(seg(a,.66,.8)); l=bl(LP(eye=.8,mouth='lips',brow_a=18,blush=.2),LSOFT,ez(seg(a,1.0,1.2))); l['px']=.5; l['sq']=1+.03*math.sin(cl((a-1.0)/.3)*math.pi)
        z=lerp(1.18,1.0,ez(seg(a,.2,.8)))+.03*a
        def ex(c):
            bomb(c,552,1470,.72,'00:01',t,red=0 if a>.70 else 1)
            pass
        def md(c):
            pass
        wide(c,t,547,lerp(1010,925,ez(seg(a,.3,.8))),z,0,m,l,extra=ex,mid=md,al=al); warm(c,1-al); cap(c,a,[[('YOU’RE',.62)],[('PERFECT.',.86)]],1190,140,key=('PERFECT.',))
        if .22<a<.60:
            u=bk(seg(a,.22,.36)); c.save(); c.translate(900,235); c.scale(u*1.3,u*1.3); c.drawCircle(0,0,120,skia.Paint(Shader=rad((0,0),120,[('#fff2a0',.9),('#fff2a0',0)]))); p=cub([(-22,52),(-24,26),(-54,10),(-54,-28),(-54,-62),(-28,-84),(0,-84),(28,-84),(54,-62),(54,-28),(54,10),(24,26),(22,52)],True); F(c,p,'#ffe14a'); S(c,p,9); rr(c,-20,54,40,28,7,'#aeb9c4','#050505',8); c.restore()
        if .70<a<1.0: c.drawPaint(pt('#8dffb0',.35*(1-seg(a,.7,1.0))))
    elif i==6: # Linda melts
        l=dict(LSOFT); l['eye']=.62*blink(a,[.25]); l['lean']=2*math.sin(a*8); l['sway']=14*math.sin(a*8); z=lerp(1.5,1.6,a/.8); wide(c,t,300,930,z,-2,None,l,dof=True); warm(c,1.0)
        for q in range(6):
            g=((a*1.0+q*.19)%1); heart(c,(90,985,190,900,70,1010)[q]+18*math.sin(g*7+q),lerp(900,260,g),lerp(.7,1.5,g),min(1,3*(1-g)))
    elif i==7: # the trap
        k=ez(seg(a,.05,.2)); l=bl(LSOFT,LMAD,k); l['hr']=lerp(-5,6,k); z=lerp(1.58,1.78,ez(a/1.0)); wide(c,t,300,968,z,lerp(-2,3,k),None,l,al=k*.95,dof=True); warm(c,1-k)
        cap(c,a,[[('SO',.12),('I',.22),('WASN’T',.30)],[('BEFORE?!',.50)]],1225,122,key=('BEFORE?!',))
    elif i==8: # 00:00
        m=dict(SHOCK); m['px']=0; m['py']=.1; m['mouth']='worry'; m['hy']=math.sin(a*60)*3; z=lerp(1.95,2.25,eo(a/.6)); wide(c,t,800,992,z,0,m,None,al=1,dof=True); hud(c,'00:01' if a<.28 else '00:00',t,1.1,1260)
    else: # boom + aftermath
        b=seg(a,0,.62)
        if a<.62:
            sx,sy=shake(a,0,60,.7); wide(c,t,540,960,1.1,0,dict(SHOCK),dict(LMAD),sx=sx,sy=sy); c.save(); c.translate(540+sx,1050+sy); r=lerp(120,1500,eo(b*1.5)); rn=random.Random(int(a*15))
            for rr_,cc in ((1.0,'#050505'),(.965,'#ff4b1f'),(.76,'#ff9d1f'),(.54,'#ffe14a'),(.30,'#ffffff')):
                p=skia.Path(); n=22; rn=random.Random(int(a*12))
                for q in range(n*2):
                    an=q*math.pi/n; R_=r*rr_*(1 if q%2==0 else .74)*(1+.10*rn.uniform(-1,1)); (p.moveTo if q==0 else p.lineTo)(R_*math.cos(an),R_*math.sin(an))
                p.close(); F(c,p,cc)
            k=bk(seg(a,.04,.2)); c.rotate(-7); c.scale(k,k); text(c,'BOOM!',0,80,236,'#ff2f2f','#ffffff',46,sh=0); text(c,'BOOM!',0,80,236,'#ff2f2f','#050505',18); c.restore()
            if a<.07: c.drawPaint(pt('#ffffff',1))
        v=seg(a,.50,.62)
        if a>=.50:
            c.saveLayerAlpha(None,int(255*v)); u=a-.5
            m=P(soot=1,eye=.85*blink(u,[.55,.72,1.5]),px=.1,py=0,smirk=0,mouth='flat' if u<1.0 else 'worry',hair=1,brow=10,armL=(400,1060),armR=(668,1040),bendL=1,bendR=-1,handL='open',handR='open'); m['hy']=2*math.sin(u*3)
            l=LP(eye=.42*blink(u,[1.2]),px=.55,mouth='lips',brow=30,armL=(392,1000),armR=(612,1000),bendR=-1,handR='fist'); l['lean']=1.5*math.sin(u*2.4); l['sway']=10*math.sin(u*2.4)
            def md(c):
                c.drawOval(skia.Rect.MakeXYWH(260,1430,860,220),blur(pt('#0c0608',.75),22))
                for q in range(7): c.drawPath(quad((640,1520),(640+math.cos(q*.9)*180,1520+math.sin(q*.9)*40),(640+math.cos(q*.9)*(380+30*(q%3)),1520+math.sin(q*.9)*90)),blur(pt('#0c0608',.55,Style=skia.Paint.kStroke_Style,StrokeWidth=22),6))
            def ex(c):
                for q in range(9):
                    g=(u*.42+q*.113)%1; c.drawCircle(MX-60+q*17+40*math.sin(g*5+q),lerp(640,150,g),lerp(16,84,g),blur(pt('#8b8290' if q%2 else '#5d5663',.55*(1-g)*min(1,g*6)),7))
            wide(c,t,555,975,lerp(1.05,1.11,ez(u/2)),0,m,l,extra=ex,mid=md); warm(c,.7); c.drawPaint(pt('#2a1420',.14))
            r=random.Random(9)
            for q in range(16):
                x0,s=r.random()*1080,r.uniform(60,170); y=(r.random()*1920+u*s)%1920; c.drawCircle(x0+20*math.sin(u*2+q),y,r.uniform(3,7),pt('#ff9a3c' if q%3==0 else '#1c1418',.75))
            k=bk(seg(u,.55,.78)); 
            if k>0:
                cap(c,u-.55,[[('WHAT',0.001),('SHOULD',.10)],[('HE',.22),('HAVE',.30),('SAID?',.40)]],1200,118,key=('SAID?',))
            c.restore()
GR=None
def init():
    global ROOM,ROOMB,GR
    if ROOM is None: ROOM=paint_room(); q=skia.Surface(ROOM.width()//2,ROOM.height()//2); q.getCanvas().drawImageRect(ROOM,skia.Rect.MakeWH(ROOM.width()//2,ROOM.height()//2),LQ,skia.Paint(ImageFilter=skia.ImageFilters.Blur(5,5))); ROOMB=q.makeImageSnapshot(); r=np.random.default_rng(1); GR=[(r.normal(0,3.2,(H//2,W//2)).astype(np.float32)) for _ in range(4)]
def render(t):
    init(); s=skia.Surface(W,H); frame(s.getCanvas(),t); return s.toarray(colorType=skia.kRGB_888x_ColorType)[:,:,:3]
def run(a,b,out):
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','14','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',out],stdin=subprocess.PIPE)
    for f in range(a,b): p.stdin.write(np.ascontiguousarray(render(f/FPS)).tobytes())
    p.stdin.close(); p.wait()
if __name__=='__main__':
    ts=[float(x) for x in sys.argv[1].split(',')]; import cv2; ims=[cv2.resize(render(t)[:,:,::-1],(540,960),interpolation=cv2.INTER_AREA) for t in ts]
    n=4; rows=[np.hstack(ims[i:i+n]+[np.zeros_like(ims[0])]*(n-len(ims[i:i+n]))) for i in range(0,len(ims),n)]; cv2.imwrite(sys.argv[2],np.vstack(rows))
