import skia,numpy as np
from rig import *
W,H=1800,2000
s=skia.Surface(W,H); c=s.getCanvas(); c.clear(skia.ColorWHITE)
def at(x,y,sc,fn,p,flip=False):
    c.save(); c.translate(x,y); c.scale(-sc if flip else sc,sc); c.translate(-500,0); fn(c,p,0.3); c.restore()
at(400,0,.72,mike,P()); at(950,0,.72,mike,P(eye=.95,px=0,py=0,smirk=0,mouth='grit',brow=45,armL=(330,1010),armR=(690,1010),bendL=1,bendR=-1,handL='open',handR='open',sweat=1)); at(1450,0,.72,mike,P(soot=1,eye=.8,px=0,smirk=0,mouth='worry',hair=1,brow=20,armL=(380,1060),armR=(650,1050),bendL=1,bendR=-1,handL='open',handR='open'))
at(350,1000,.7,linda,LP()); at(900,1000,.7,linda,LP(mouth='grin',eye=.9,px=.3,brow_a=22,twitch=.4,handL='open',armL=(330,960)),True); at(1450,1000,.7,linda,LP(mouth='lips',eye=.3,brow=40,armL=(392,1000),handR='point',armR=(700,840)))
s.makeImageSnapshot().save('out/sheet.png',skia.kPNG)
