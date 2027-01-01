import sys,glob
exec(open('/home/claude/wake/wake.py').read().rsplit("if __name__=='__main__':",1)[0])
import cv2,numpy as np,skia
CAPS=[]
H=1100; Z=1920/H; X0=WX-H*9/32; Y0=WY-1300/Z
def man_(mouth,eye,brow,hr,px=0): return man(PJ,lambda c: scap(c,6),(110,66,36),soot=0,mouth=mouth,eye=eye,brow=brow,hr=hr,px=px)
def wife_(mouth,eye,brow,brow_a,hr):
    def f(cv):
        p=dict(eye=eye,py=0,brow=brow,brow_a=brow_a,mouth=mouth,blush=.6,hr=hr,lean=0)
        Lo.put(cv,lambda v_,pp,tt: rig.linda(v_,pp,tt,TH=dict(rig.TH_L,lid=rig.TH_L.get('skin','#f5d5c0'))),Lo.LP(**p),1.0,345,1318,.43,False)
    return f
PANELS=[(man_('open',.9,18,-4,-.6),wife_('smile',.9,8,0,10)),(man_('smile',.06,14,8),wife_('flat',.5,0,0,-6))]
def camh(t): return X0,Y0,Z
cur=0
def stage2(c,t):
    c.drawImageRect(BG,skia.Rect.MakeWH(1080,1920),CUB)
    h,w=PANELS[cur]
    inside(c,W0,[(h,54,1,.34)]); inside(c,W0,[(w,-46,1,.34)])
def shot(t): return 'A'
fs=[]
for i in (0,1):
    cur=i; fr=full(1.0); fs.append(fr[1300-650:1300+25].copy())
img=np.vstack(fs); cv2.imwrite('base.png',img)
print(img.shape,(WX-42-X0)*Z,(WX+50-X0)*Z,(WY-Y0)*Z)
