"""Ep4+ living room: the Ep2 room (scene.draw_room) + a couch + front door with a pizza guy (door on the right, x 1170-1470)."""
import math, skia
from toon import *
from scene import draw_room, shadow, vignette, TF, W, H

COUCH = C('#c0563f'); COUCH_D = C('#9c4231'); CUSH = C('#d8694f')


COUCH_DY = 110


def couch_back(c):
    c.save(); c.translate(0, COUCH_DY)
    r = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(130, 1080, 950, 1390), 60, 60)
    c.drawRRect(r, fillp(COUCH)); c.drawRRect(r, strokep(7))
    for x0 in (170, 545):
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, 1110, x0 + 365, 1370), 40, 40)
        c.drawRRect(rr, fillp(CUSH)); c.drawRRect(rr, strokep(5))
        c.drawCircle(x0 + 182, 1230, 6, fillp(COUCH_D))
    c.restore()


def couch_front(c):
    c.save(); c.translate(0, COUCH_DY)
    seat = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(120, 1390, 960, 1560), 34, 34)
    c.drawRRect(seat, fillp(CUSH)); c.drawRRect(seat, strokep(7))
    c.drawLine(540, 1395, 540, 1555, strokep(5))
    base = skia.Rect.MakeLTRB(130, 1555, 950, 1640)
    c.drawRect(base, fillp(COUCH_D)); c.drawRect(base, strokep(7))
    for x in (170, 910):
        c.drawRect(skia.Rect.MakeLTRB(x - 14, 1640, x + 14, 1690), fillp(C('#5a3a22'))); c.drawRect(skia.Rect.MakeLTRB(x - 14, 1640, x + 14, 1690), strokep(5))
    for x0, x1 in ((40, 190), (890, 1040)):
        arm = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, 1250, x1, 1640), 50, 50)
        c.drawRRect(arm, fillp(COUCH)); c.drawRRect(arm, strokep(7))
    c.restore()


def pizza_box(c, x, y, s=1.0, rot=0.0, open_=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    top = skia.Path(); top.moveTo(-170, -20); top.lineTo(170, -20); top.lineTo(150, 30); top.lineTo(-150, 30); top.close()
    c.drawRect(skia.Rect.MakeLTRB(-170, -20, 170, 40), fillp(C('#f1dcb0'))); c.drawRect(skia.Rect.MakeLTRB(-170, -20, 170, 40), strokep(6))
    f = skia.Font(TF, 34); tw = f.measureText('PIZZA')
    c.drawString('PIZZA', -tw / 2, 22, f, fillp(C('#d93a2f')))
    c.restore()


def doorway_frame(c, open_=1.0):
    """Front door seen from inside, at the right of the room: an open door showing the night porch."""
    dx0, dy0, dx1, dy1 = 1170, 560, 1470, 1500
    night = skia.Paint(AntiAlias=True)
    night.setShader(skia.GradientShader.MakeLinear([(0, dy0), (0, dy1)], [C('#1b2340').toColor(), C('#3b3f63').toColor()]))
    c.drawRect(skia.Rect.MakeLTRB(dx0 + 18, dy0 + 18, dx1 - 18, dy1), night)
    for (x, y) in ((1230, 640), (1400, 700), (1320, 610)):
        c.drawCircle(x, y, 4, fillp(C('#fff6c8')))
    c.drawRect(skia.Rect.MakeLTRB(dx0 + 18, 1380, dx1 - 18, dy1), fillp(C('#55506a')))
    c.drawCircle(dx0 + 40, 760, 30, fillp(C('#ffe7a0', 0.9)))
