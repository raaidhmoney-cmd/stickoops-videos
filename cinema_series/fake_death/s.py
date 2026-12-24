import sys; sys.path.insert(0,'/home/claude/toonml')
from film import *
import rig
from rig import BOSS,STEVE,PRIEST,DEAD,widow
s=skia.Surface(2400,1050); c=s.getCanvas(); c.clear(skia.ColorWHITE)
N=dict(smirk=0,mouth='flat',eye=.6,armL=(400,1040),armR=(690,980),handL='fist',handR='open',bendR=-1)
put(c,mike,P(**N,guy=BOSS),.3,210,980,.66,False); put(c,mike,P(**N,guy=STEVE),.3,620,980,.66,False); put(c,mike,P(**{**N,'mouth':'talk'},guy=PRIEST),.3,1030,980,.66,False)
put(c,mike,P(guy=DEAD,eye=0,smirk=0,mouth='flat',armL=(560,900),armR=(600,900),handL='fist',handR='fist',fly=(640,560,-20),vein=1),.3,1430,980,.66,False); put(c,widow,LP(veil=1,mouth='lips'),.3,1810,980,.66,False); put(c,widow,LP(veil=.0,mouth='grin',eye=.9),.3,2190,980,.66,False)
s.makeImageSnapshot().save('fake/sheet.png',skia.kPNG)
