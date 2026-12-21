"""Mike & Linda series cast (from Ep4): Mike (tired everyday husband), Linda (wife), Guy (cocky pizza delivery guy)."""
import math, numpy as np, skia
from toon import *
from chars3 import Husband, Wife, union, circle_path

HOODIE = C('#7d8796'); HOODIE_D = C('#5f6878')


class Mike(Husband):
    """Tired husband: messy brown hair, light stubble, grey hoodie with drawstrings, jeans."""
    def __init__(self, rig='rig_kid.json'):
        super().__init__(rig)
        self.skin = C('#f1d3bd'); self.top = HOODIE; self.bottom = C('#3c5d8f')
        rng = np.random.default_rng(14)
        blobs = []
        for i in range(15):
            a = math.radians(188 + 164 * i / 14)
            r = 255 + 20 * rng.random()
            blobs.append(circle_path(556 + r * math.cos(a), 420 + r * 1.0 * math.sin(a), 70 + 18 * rng.random()))
        blobs.append(circle_path(556, 250, 150))
        self.mop = union(*blobs)
        fr = skia.Path(); fr.moveTo(200, 0); fr.lineTo(900, 0); fr.lineTo(900, 250)
        for k in range(12, -1, -1):
            x = 300 + 45 * k
            fr.lineTo(x, 250 + (26 if k % 2 else 0) + (40 if k < 2 else 0))
        fr.lineTo(200, 330); fr.close()
        self.fringe = fr
        self.stubble = [(520 + 150 * rng.random(), 680 + 70 * rng.random()) for _ in range(34)]

    def draw_head(self, c, st):
        c.save()
        nx, ny = self.NECK
        c.translate(nx, ny); c.rotate(st.get('tilt', 0.0)); c.translate(-nx, -ny + st.get('head_dy', 0))
        c.drawPath(self.mop, fillp(C('#5a3a22'))); c.drawPath(self.mop, strokep(6))
        c.drawPath(self.head_path, fillp(self.skin))
        c.save(); c.clipPath(self.head_path, doAntiAlias=True)
        c.save(); c.clipPath(self.fringe, doAntiAlias=True)
        c.drawRect(skia.Rect.MakeLTRB(200, 0, 900, 400), fillp(C('#5a3a22')))
        c.restore()
        c.save(); c.clipPath(self.fringe, doAntiAlias=True)
        fe = skia.Path(); fe.addPath(self.fringe); c.restore()
        for k in range(6):
            x = 330 + 80 * k
            q = skia.Path(); q.moveTo(x, 150); q.quadTo(x + 30, 210, x + 14, 250 - 4 * k); c.drawPath(q, strokep(5, C('#3f2716')))
        for (x, y) in self.stubble:
            c.drawCircle(x, y, 2.6, fillp(C('#8b6a55', 0.8)))
        edge = skia.Path(); edge.moveTo(300, 290)
        for k in range(13):
            edge.lineTo(300 + 45 * k, 250 + (26 if k % 2 else 0) + (40 if k < 2 else 0))
        c.drawPath(edge, strokep(6))
        c.restore()
        c.drawPath(self.head_path, strokep(self.head_w, join='miter'))
        bup = st.get('brow_up', 0.0); btilt = st.get('brow_tilt', 0.0)
        for path, (bx, by), sgn in ((self.brow_l, self.brow_c[0], 1), (self.brow_r, self.brow_c[1], -1)):
            c.save(); c.translate(bx, by - bup + 6); c.rotate(btilt * sgn); c.translate(-bx, -by); c.drawPath(path, fillp(C('#3f2716'))); c.restore()
        self.draw_eye(c, 'l', st); self.draw_eye(c, 'r', st)
        for k in ('l', 'r'):                                  # tired bags
            e = self.eyes[k]
            q = skia.Path(); q.moveTo(e['cx'] - e['rx'] * 0.6, e['cy'] + e['ry'] + 16)
            q.quadTo(e['cx'], e['cy'] + e['ry'] + 30, e['cx'] + e['rx'] * 0.6, e['cy'] + e['ry'] + 16)
            c.drawPath(q, strokep(3.5, C('#b08a78')))
        c.drawPath(self.cheek, fillp(INK))
        self.draw_mouth(c, st)
        c.drawPath(self.nose, fillp(INK))
        c.restore()

    def draw_torso(self, c, st):
        c.save(); c.clipPath(self.torso, doAntiAlias=True)
        c.drawPath(self.torso, fillp(self.top))
        c.drawPath(self.shorts_area, fillp(self.bottom))
        hood = skia.Path(); hood.moveTo(420, 735); hood.quadTo(505, 830, 590, 735); hood.lineTo(600, 700); hood.lineTo(410, 700); hood.close()
        c.drawPath(hood, fillp(HOODIE_D)); c.drawPath(hood, strokep(6))
        for sx in (-1, 1):
            c.drawLine(505 + sx * 30, 790, 505 + sx * 34, 900, strokep(5, WHITE)); c.drawCircle(505 + sx * 34, 905, 7, fillp(WHITE)); c.drawCircle(505 + sx * 34, 905, 7, strokep(3))
        pk = skia.Path(); pk.moveTo(420, 1010); pk.lineTo(590, 1010); pk.lineTo(570, 1080); pk.lineTo(440, 1080); pk.close()
        c.drawPath(pk, fillp(HOODIE_D)); c.drawPath(pk, strokep(5))
        c.drawPath(self.waist_line, strokep(9))
        c.restore()
        c.drawPath(self.torso, strokep(self.r['body_w']))


class Linda(Wife):
    """Wife: big dark-brown curly hair, gold hoops, red lips, teal top."""
    def __init__(self, rig='rig_kid.json'):
        super().__init__(rig)
        self.hair = C('#4b2a1b'); self.top = C('#17a596'); self.bottom = C('#2e3550')


class Guy(Husband):
    """Pizza delivery guy: slick pompadour under a red cap, pencil moustache, red uniform shirt with a slice logo."""
    def __init__(self, rig='rig_kid.json'):
        super().__init__(rig)
        self.top = C('#d93a2f'); self.bottom = C('#2a2f3d'); self.skin = C('#e9c4a4')

    def draw_head(self, c, st):
        super().draw_head(c, st)
        c.save()
        nx, ny = self.NECK
        c.translate(nx, ny); c.rotate(st.get('tilt', 0.0)); c.translate(-nx, -ny + st.get('head_dy', 0))
        cap = skia.Path(); cap.moveTo(300, 250); cap.cubicTo(320, 60, 760, 40, 800, 230); cap.lineTo(300, 250); cap.close()
        c.drawPath(cap, fillp(C('#e23b2e'))); c.drawPath(cap, strokep(7))
        brim = skia.Path(); brim.moveTo(560, 236); brim.quadTo(760, 200, 900, 262); brim.quadTo(760, 268, 560, 262); brim.close()
        c.drawPath(brim, fillp(C('#b72a20'))); c.drawPath(brim, strokep(6))
        sl = skia.Path(); sl.moveTo(500, 120); sl.lineTo(590, 130); sl.lineTo(540, 215); sl.close()
        c.drawPath(sl, fillp(C('#ffc93c'))); c.drawPath(sl, strokep(4))
        for (x, y) in ((535, 140), (555, 165)): c.drawCircle(x, y, 7, fillp(C('#d93a2f')))
        c.restore()

    def draw_torso(self, c, st):
        c.save(); c.clipPath(self.torso, doAntiAlias=True)
        c.drawPath(self.torso, fillp(self.top))
        c.drawPath(self.shorts_area, fillp(self.bottom))
        col = skia.Path(); col.moveTo(440, 740); col.lineTo(505, 800); col.lineTo(570, 740); col.close()
        c.drawPath(col, fillp(self.skin)); c.drawPath(col, strokep(5))
        for sx in (-1, 1):
            cl = skia.Path(); cl.moveTo(505 + sx * 66, 742); cl.lineTo(505 + sx * 4, 805); cl.lineTo(505 + sx * 50, 820); cl.lineTo(505 + sx * 104, 770); cl.close()
            c.drawPath(cl, fillp(WHITE)); c.drawPath(cl, strokep(5))
        sl = skia.Path(); sl.moveTo(560, 880); sl.lineTo(620, 886); sl.lineTo(588, 945); sl.close()
        c.drawPath(sl, fillp(C('#ffc93c'))); c.drawPath(sl, strokep(4))
        c.drawPath(self.waist_line, strokep(9))
        c.restore()
        c.drawPath(self.torso, strokep(self.r['body_w']))


def sitting_legs(self, c, st):
    """Seated, seen from the front: a short foreshortened lap, knees, shins hanging over the seat edge, feet."""
    if not getattr(self, 'sitting', True):
        return type(self).__mro__[1].draw_legs(self, c, st)
    lap = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(372, 1090, 632, 1205), 50, 50)
    c.drawRRect(lap, fillp(self.bottom)); c.drawRRect(lap, strokep(9))
    c.drawLine(502, 1150, 502, 1200, strokep(6))
    for hx, side in ((440, -1), (565, 1)):
        shin = skia.Path(); shin.moveTo(hx, 1195); shin.quadTo(hx + side * 4, 1270, hx + side * 2, 1335)
        c.drawPath(shin, strokep(42)); c.drawPath(shin, strokep(31, self.bottom))
        shoe = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(hx + side * 2 - 42, 1322, hx + side * 2 + 42, 1365), 20, 20)
        c.drawRRect(shoe, fillp(INK))


Mike.draw_legs = sitting_legs
Linda.draw_legs = sitting_legs
