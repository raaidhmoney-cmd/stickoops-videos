from act import *
def nora(c,x,y,s,t,mood=0):
    """the speaker: a soft pastel can with a ring of light for a face"""
    e=KT.env_(t,'nora'); T=KT.TAU[0] or t; cc=mixc('#4fe0ff','#ff3b4e',mood); c.save(); c.translate(x,y); c.scale(s,s*(1+.05*e)); c.drawOval(skia.Rect.MakeXYWH(-110,-16,220,40),blur(pt('#0e1a3a',.5),10)); glow(c,0,-150,330*(1+.35*e),cc,.40+.4*e)
    z=cub([(-86,-10),(-92,-120),(-88,-230),(-78,-250),(-40,-268),(40,-268),(78,-250),(88,-230),(92,-120),(86,-10),(50,6),(-50,6),(-86,-10)],True); c.drawPath(z,skia.Paint(Shader=lin((-90,0),(90,0),['#ffffff','#f3ecff','#b9a9e0']),AntiAlias=True)); c.save(); c.clipPath(z,skia.ClipOp.kIntersect,True); [c.drawCircle(-80+i*18+(j%2)*9,-20-j*16,3.6,pt('#8d7bb8',.7)) for i in range(11) for j in range(6)]; c.restore(); S(c,z,13)
    c.drawOval(skia.Rect.MakeXYWH(-64,-276,128,30),pt(LN)); c.drawOval(skia.Rect.MakeXYWH(-54,-270,108,18),pt(cc))
    c.drawCircle(0,-168,60,pt('#1a1636')); c.drawCircle(0,-168,60,pt(LN,1,Style=skia.Paint.kStroke_Style,StrokeWidth=10))
    for q in range(16): a=q/16*2*math.pi+T*1.6; k=.35+.65*max(0,math.sin(a*2-T*9*(e>.05)))*min(1,.3+e); c.drawCircle(46*math.cos(a),-168+46*math.sin(a),6+3*e*k,pt(cc,k))
    if e>.05: z=skia.Path(); z.moveTo(-28,-168); [z.lineTo(-28+q*4,-168+22*e*math.sin(q*1.3+T*38)*math.sin(math.pi*q/14)) for q in range(1,15)]; S(c,z,7,cc)
    else: w=KT.blinkn(T,5); c.drawRoundRect(skia.Rect.MakeXYWH(-20,-172-9*w,40,8+18*w),9,9,pt(cc))
    c.restore()
