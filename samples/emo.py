import sys,math,subprocess,numpy as np,skia
sys.path.insert(0,'/home/claude/toonml')
from rig import mike,P,col,cub,quad,F,S,lerp,K
W,H=1080,1920
def cl(x): return max(0,min(1,x))
def ez(x): x=cl(x); return x*x*(3-2*x)
def ov(x): x=cl(x); return 1+2.7*(x-1)**3+1.7*(x-1)**2
def tr(t,keys):
    """(time,value[,ease]) ; ease of the segment arriving at that key"""
    if t<=keys[0][0]: return keys[0][1]
    for a,b in zip(keys,keys[1:]):
        if t<b[0]:
            e=(b[2] if len(b)>2 else ez)((t-a[0])/(b[0]-a[0]))
            if isinstance(a[1],tuple): return tuple(lerp(x,y,e) for x,y in zip(a[1],b[1]))
            return lerp(a[1],b[1],e)
    return keys[-1][1]
def mouth(t):
    m=[(0,'smirk'),(1.15,'talk'),(2.35,'smirk'),(2.75,'talk'),(3.45,'open'),(4.75,'flat'),(5.75,'worry'),(7.3,'talk')]
    return [v for a,v in m if t>=a][-1]
def pose(t):
    p=P()
    p['eye']=tr(t,[(0,.5),(.9,.5),(1.15,.04),(2.3,.04),(2.5,.55),(2.8,.02),(3.3,.02),(3.5,1.0,ov),(4.7,1.0),(4.9,.45),(5.0,.06),(5.1,.6),(5.8,.62),(6.6,.8),(7.1,.8),(7.45,0.0),(10,0.0)])
    p['px']=tr(t,[(0,.55),(1.0,.5),(2.5,.6),(3.45,.55),(3.75,.1),(4.55,.1),(5.1,.6),(5.6,.6),(6.0,.3),(6.6,0)])
    p['py']=tr(t,[(0,-.1),(3.45,-.2),(3.7,.9),(4.6,.95),(4.9,-.3),(5.4,-.3),(5.7,.9),(6.4,.9),(6.8,-.2)])
    p['brow']=tr(t,[(0,10),(1.1,34,ov),(2.4,28),(3.3,30),(3.5,70,ov),(4.7,66),(5.1,0),(5.8,18),(6.6,34),(7.4,6)])
    p['brow_a']=tr(t,[(0,0),(3.4,0),(3.55,-6),(4.9,-4),(5.8,-22),(6.8,-36),(7.4,-30),(10,-34)])
    p['mouth']=mouth(t); p['smirk']=tr(t,[(0,1),(2.6,1),(2.75,0),(4.7,0)])
    p['m']=tr(t,[(1.15,.25),(1.45,.8),(2.0,.55),(2.35,.1),(2.75,.1),(3.2,1.0,ov),(3.45,.3),(3.65,1.0,ov),(4.7,.9),(7.3,.15),(7.55,1.0,ov),(10,.95)])
    if t>=7.3: p['sad']=1; p['m']*=.82+.18*math.sin((t-7.55)*13)
    # body: sway with joy, wind up, freeze, deflate, sob
    bob=math.sin(t*9)*(1-ez((t-2.4)/.3))
    p['hy']=-22*abs(bob)+tr(t,[(0,0),(2.4,0),(2.75,35),(3.1,-30),(3.4,-20),(3.55,-55,ov),(4.7,-45),(5.2,0),(5.8,55),(6.6,95),(7.3,45),(7.55,-40,ov),(8.1,20),(10,40)])
    p['hr']=7*math.sin(t*4.5)*(1-ez((t-2.4)/.3))+tr(t,[(0,0),(2.75,-10),(3.2,6),(3.55,0),(4.9,0),(5.2,8),(5.8,14),(6.6,6),(7.2,-4),(7.55,-20,ov),(8.3,-8),(9.0,-18),(10,-10)])
    p['sq']=tr(t,[(0,1),(2.4,1),(2.75,.92),(3.1,1.07,ov),(3.45,1.0),(3.55,1.09,ov),(3.85,1.05),(4.9,1.04),(5.8,.95),(6.6,.91),(7.25,.88),(7.55,1.07,ov),(8.0,.95),(8.5,1.03),(9.0,.93),(9.5,1.01),(10,.94)])
    p['lean']=tr(t,[(0,0),(2.75,6),(3.2,-6),(3.55,-10,ov),(4.8,-8),(5.8,6),(6.6,9),(7.55,-9,ov),(8.6,4),(10,2)])
    p['armL']=tr(t,[(0,(300,830)),(1.0,(300,820)),(1.3,(360,720),ov),(2.4,(330,760)),(2.75,(260,900)),(3.1,(250,700),ov),(3.5,(250,700)),(3.65,(210,640),ov),(4.8,(230,700)),(5.8,(300,980)),(6.8,(330,1020)),(7.3,(330,1000)),(7.6,(430,560),ov),(10,(430,565))])
    p['armR']=tr(t,[(0,(785,850)),(1.15,(790,830),ov),(1.55,(720,760),ov),(1.85,(720,760)),(2.25,(785,850)),(2.75,(790,880)),(3.2,(775,820),ov),(4.9,(775,820)),(5.2,(760,790)),(5.8,(760,900)),(6.8,(770,975)),(7.3,(765,975)),(7.6,(790,660),ov),(8.4,(780,900)),(9.0,(785,680),ov),(10,(780,900))])
    p['over']=0
    if 8.35<t<9.35: p['hr']+=9*math.sin((t-8.35)*15)*math.sin(math.pi*(t-8.35))
    if p['over']: p['armL']=(430+34*math.sin(t*13),600); p['handL']='fist'
    if 8.0<t: s=math.sin((t-8)*12)*8; p['hy']+=s
    if 3.55<=t<4.7: j=math.sin(t*75)*3*(1-ez((t-4.2)/.5)); p['hx']=j
    else: p['hx']=0
    p['footL']=(tr(t,[(0,412),(3.4,412),(3.6,360,ov),(7.5,380),(10,370)]),1362); p['footR']=(tr(t,[(0,582),(3.4,582),(3.6,640,ov),(10,630)]),1360)
    p['sweat']=tr(t,[(3.4,0),(3.7,.9),(4.9,.7),(5.4,0)]); p['hair']=tr(t,[(3.4,0),(3.55,1,ov),(4.8,.6),(5.6,0)]); p['blush']=tr(t,[(0,.5),(3,.4),(3.5,0),(7,0),(7.6,.9)])
    p['bendL']=1; p['bendR']=1; p['handL']='fist' if (5.5<=t<=7.4 or p['over']) else 'open'
    return p
def headspace(c,p):
    c.translate(500,1365); c.scale(1/math.sqrt(p['sq']),p['sq']); c.translate(-500,-1365); c.translate(500,1130); c.rotate(p['lean']); c.translate(-500,-1130); c.translate(500+p['hx'],760+p['hy']); c.rotate(p['hr']); c.translate(-500,-760)
def drop(c,x,y,r,a=1):
    d=cub([(x,y-r*1.6),(x+r*.2,y-r*.7),(x+r,y-r*.2),(x+r,y+r*.2),(x+r,y+r*1.5),(x-r,y+r*1.5),(x-r,y+r*.2),(x-r,y-r*.2),(x-r*.2,y-r*.7),(x,y-r*1.6)],True); F(c,d,col('#6fd0f7',a)); S(c,d,4,col('#050505',a))
def shut(c,happy):
    skin=col('#f7ede8')
    for ex,ey,sd in ((508,494,1),(683,488,-1)):
        z=skia.Path(); z.addOval(skia.Rect.MakeXYWH(ex-92,ey-108,184,216)); c.drawPath(z,skia.Paint(Color=skin,AntiAlias=True)); S(c,z,6)
        if happy: S(c,quad((ex-62,ey+18),(ex,ey-62),(ex+62,ey+18)),17)
        else: S(c,cub([(ex-58*sd,ey-44),(ex-10*sd,ey-10),(ex+52*sd,ey+2),(ex-4*sd,ey+10),(ex-52*sd,ey+48)]),17)
def face_fx(c,p,t):
    if 1.15<=t<2.3 or 2.82<=t<3.42: shut(c,True)
    if t>=7.45:
        shut(c,False)
    wet=ez((t-6.0)/1.0)
    if wet>0 and t<7.3:                                   # eyes fill up
        for ex,ey in ((508,494),(683,488)):
            h=78-44*wet; z=cub([(ex-66,ey+58),(ex-30,ey+h-6+6*math.sin(t*14+ex)),(ex+30,ey+h+8-6*math.sin(t*14)),(ex+66,ey+56),(ex+40,ey+102),(ex-40,ey+104),(ex-66,ey+58)],True); F(c,z,col('#8fdcfa',.85)); S(c,z,3,col('#3a9fd0',.9))
            c.drawCircle(ex-22,ey-28,11*wet,skia.Paint(Color=col('#ffffff'),AntiAlias=True)); c.drawCircle(ex+24,ey+16,6*wet,skia.Paint(Color=col('#ffffff'),AntiAlias=True))
    if 6.75<t<7.45:                                       # the first tear
        k=(t-6.75)/.65; drop(c,450,575+170*k*k,17)
    if t>=7.45:                                           # streams and flying drops
        g=ez((t-7.45)/.35)
        for ex,s in ((508,-1),(683,1)):
            e=(ex+s*8,500)
            for wd,cc in ((34,'#050505'),(25,'#6fd0f7')):
                S(c,cub([(ex+s*40,505),(ex+s*120,500),(ex+s*128,600),(ex+s*120,505+260*g)]),wd,col(cc))
            S(c,cub([(ex+s*52,520),(ex+s*112,520),(ex+s*122,590),(ex+s*120,500+200*g)]),7,col('#ffffff',.85))
            for i in range(4):
                u=((t-7.45)*1.9+i*.25+(s>0)*.12)%1
                drop(c,ex+s*(70+250*u),500-150*u+330*u*u,13-4*u,1-u*u)
def cone(c):
    z=skia.Path(); z.moveTo(-42,-46); z.lineTo(42,-46); z.lineTo(3,62); z.close(); F(c,z,'#e9a94e'); S(c,z,8)
    for a,b in (((-30,-18),(18,-46)),((-18,12),(32,-30)),((30,-18),(-18,-46)),((18,12),(-32,-30))): S(c,quad(a,((a[0]+b[0])/2,(a[1]+b[1])/2),b),4,'#a9702a')
def scoop(c,x,y,r,flat=0):
    c.save(); c.translate(x,y); c.scale(1+.9*flat,1-.62*flat)
    for dy,cc in ((0,'#ff7fae'),):
        z=skia.Path(); z.addCircle(0,dy,r); F(c,z,cc); S(c,z,9)
    S(c,quad((-r*.55,-r*.25),(-r*.3,-r*.65),(r*.15,-r*.68)),9,'#ffd0e0'); c.restore()
SC,MX,MY=.93,520,1660
def to_world(p,q):
    """hand position including squash"""
    x,y=q; x=500+(x-500)/math.sqrt(p['sq']); y=1365+(y-1365)*p['sq']; return (MX+(x-500)*SC,MY+(y-1365)*SC)
def bg(c,t):
    sad=ez((t-5.2)/2.0)
    def m(a,b): return skia.Color(*[int(lerp(x,y,sad)) for x,y in zip(a,b)])
    c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,1500)],[m((92,196,255),(96,112,150)),m((255,232,180),(168,170,190))])))
    for x,y,s in ((170,300,1.0),(820,220,.8),(960,620,.6)):
        for dx,dy,r in ((0,0,70),(70,-25,85),(140,5,62)): c.drawCircle(x+dx*s+t*12,y+dy*s,r*s,skia.Paint(Color=m((255,255,255),(190,194,208)),AntiAlias=True))
    for x,r,cc in ((60,300,(118,205,110)),(470,240,(134,214,120)),(960,330,(108,196,104))): c.drawCircle(x,1560,r,skia.Paint(Color=m(cc,(96,128,112)),AntiAlias=True))
    c.drawRect(skia.Rect.MakeXYWH(0,1500,W,420),skia.Paint(Color=m((226,196,146),(150,142,140))))
    S(c,quad((0,1500),(540,1494),(1080,1500)),9)
def cam(t):
    """(focus x, focus y, zoom): cuts, no slow drifting zoom"""
    if t<3.45: return (540,1010,1.0)
    if t<4.75: return (545,800,1.55)
    if t<5.75: return (540,1010,1.0)
    if t<7.45: return (525,880,1.5+.08*ez((t-5.75)/1.7))
    return (530,950,1.12)
def frame(c,t):
    p=pose(t); c.save(); fx,fy,z=cam(t)
    if 3.0<=t<3.45: fx,fy=540,1010
    sh=9*math.exp(-9*(t-3.55))*math.sin(t*90) if t>3.55 else 0
    c.translate(540,960+sh); c.scale(z,z); c.translate(-fx,-fy)
    bg(c,t)
    c.drawOval(skia.Rect.MakeXYWH(MX-240,MY-28,480,60),skia.Paint(Color=col('#000000',.18),AntiAlias=True))
    hw=to_world(p,p['armR']); FALL=3.05
    def cone_hand(cv): cv.translate(0,-6); cone(cv)
    p['handR']=cone_hand
    c.save(); c.translate(MX,MY); c.scale(SC,SC); c.translate(-500,-1365); mike(c,p,t)
    c.save(); headspace(c,p); face_fx(c,p,t); c.restore(); c.restore()
    top=(hw[0],hw[1]-92*SC)
    if t<FALL: scoop(c,top[0]+(0 if t<2.6 else 16*math.sin((t-2.6)*22)),top[1],66)
    else:
        u=t-FALL; s0=to_world(pose(FALL),pose(FALL)['armR']); y0=s0[1]-92*SC; y=y0+180*u+2600*u*u; gy=1690
        if y<gy: scoop(c,s0[0]+150*u,y,66)
        else:
            hit=(-180+math.sqrt(180**2+4*2600*(gy-y0)))/5200; a=u-hit; x=s0[0]+150*hit; f=cl(a/.12)
            F(c,cub([(x-150*f,gy+30),(x-90,gy-6),(x+90,gy-10),(x+160*f,gy+26),(x+80,gy+62),(x-80,gy+66),(x-150*f,gy+30)],True),'#ff9fc2'); scoop(c,x,gy+8,66,.8*f)
            if a<.45:
                for i in range(7):
                    g=-math.pi*(i+.5)/7; drop_c=skia.Paint(Color=col('#ff7fae'),AntiAlias=True); c.drawCircle(x+math.cos(g)*330*a,gy+math.sin(g)*520*a+1500*a*a,13*(1-a/.45),drop_c)
    c.restore()
def render(t):
    s=skia.Surface(W,H); c=s.getCanvas(); frame(c,t); return s.makeImageSnapshot()
if __name__=='__main__':
    if sys.argv[1]=='stills':
        ts=[float(x) for x in sys.argv[2].split(',')]; n=len(ts); cols=min(6,n); s=skia.Surface(360*cols,640*((n+cols-1)//cols)); c=s.getCanvas()
        for i,t in enumerate(ts): c.drawImageRect(render(t),skia.Rect.MakeXYWH(360*(i%cols),640*(i//cols),360,640),skia.SamplingOptions(skia.FilterMode.kLinear))
        s.makeImageSnapshot().save(sys.argv[3],skia.kPNG)
    else:
        ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p',sys.argv[2]],stdin=subprocess.PIPE)
        for i in range(300): ff.stdin.write(render(i/30).toarray(colorType=skia.kBGRA_8888_ColorType).tobytes())
        ff.stdin.close(); ff.wait()
