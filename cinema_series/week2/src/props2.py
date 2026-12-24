from act import *
def door_(c,x,y,cc,num,w=230,h=440):
    rr(c,x-w/2-22,y-h-22,w+44,h+22,8,'#fff6e4',LN,12); rr(c,x-w/2,y-h,w,h,6,cc,LN,11); [rr(c,x-w/2+28,y-h+yy,w-56,hh,8,None,None) if False else c.drawRoundRect(skia.Rect.MakeXYWH(x-w/2+28,y-h+yy,w-56,hh),8,8,pt('#000000',.14)) for yy,hh in ((70,150),(250,150))]; c.drawCircle(x+w/2-30,y-h*.46,14,pt(LN)); c.drawCircle(x+w/2-30,y-h*.46,8,pt('#ffd15c')); text(c,num,x,y-h+52,44,'#ffffff',LN,10)
def frame_(c,x,y,w,h,cc,cd):
    rr(c,x,y,w,h,6,'#b8834a',LN,11); rr(c,x+16,y+16,w-32,h-32,3,cc); c.save(); c.clipRect(skia.Rect.MakeXYWH(x+16,y+16,w-32,h-32)); F(c,hexs_([(x,y+h),(x+w*.4,y+h*.4),(x+w*.7,y+h*.75),(x+w*.85,y+h*.55),(x+w,y+h)]),cd); c.drawCircle(x+w*.72,y+h*.32,h*.10,pt('#ffe14a')); c.restore()
def plant(c,x,y,s=1):
    c.save(); c.translate(x,y); c.scale(s,s); [ (lambda z:(F(c,z,cc),S(c,z,9)))(cub([(0,-70),(q*30,-150),(q*70,-190),(q*86,-210+abs(q)*26),(q*60,-120),(q*30,-80),(0,-60)],True)) for q,cc in ((-1.3,'#2f9e57'),(1.3,'#2f9e57'),(-.6,'#3cb868'),(.7,'#3cb868'),(.05,'#57d084'))]; z=hexs_([(-52,-76),(52,-76),(40,0),(-40,0)]); F(c,z,'#e8743a'); S(c,z,11); rr(c,-60,-92,120,28,8,'#ff8d50',LN,10); c.restore()
