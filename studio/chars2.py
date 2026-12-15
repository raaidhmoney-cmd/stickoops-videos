"""More cast members in the owner's style: Dad, Mom and the Neighbor (same family head shape, same ink)."""
import math, numpy as np, skia
from toon import *
from scene import TF

BROWN = C('#3b2a20')


class Dad(Kid):
    """Balding dad: comb-over, thick brows, big moustache, polo shirt, khakis."""
    def __init__(self, rig='rig_kid.json'):
        super().__init__(rig, skin=C('#f3dccd'), top=C('#3e7fc4'), bottom=C('#bfa57a'))
        self.collar = C('#ffffff')
        m = skia.Path()
        smooth_path([(520, 664), (546, 640), (582, 632), (612, 645), (644, 632), (684, 640), (712, 664), (696, 682),
                     (666, 676), (640, 672), (612, 684), (586, 672), (558, 676), (530, 684)], True, 0.5, m)
        self.stache = m
        self.brows = [self._brow(500, 322, 1), self._brow(690, 318, -1)]
        self.mouth_offset = 14.0

    def _brow(self, cx, cy, s):
        p = skia.Path()
        smooth_path([(cx - 52, cy + 10), (cx - 20, cy - 16), (cx + 30, cy - 14), (cx + 54, cy + 6), (cx + 22, cy + 2), (cx - 24, cy + 2)], True, 0.5, p)
        return p

    def draw_head(self, c, st):
        c.save()
        nx, ny = self.NECK
        c.translate(nx, ny); c.rotate(st.get('tilt', 0.0)); c.translate(-nx, -ny + st.get('head_dy', 0))
        side = cloud_path(318, 470, 60, 120, 3, 3)
        c.drawPath(side, fillp(BROWN)); c.drawPath(side, strokep(5))
        c.drawPath(self.head_path, fillp(self.skin))
        c.drawPath(self.head_path, strokep(self.head_w, join='miter'))
        for k, (x0, y0, x1, y1, cy) in enumerate(((430, 230, 700, 214, 150), (452, 246, 716, 236, 172), (476, 262, 726, 258, 196))):
            q = skia.Path(); q.moveTo(x0, y0); q.quadTo((x0 + x1) / 2, cy, x1, y1); c.drawPath(q, strokep(5.0))
        bup = st.get('brow_up', 0.0); btilt = st.get('brow_tilt', 0.0)
        for b, (bx, by), sgn in ((self.brows[0], (500, 322), 1), (self.brows[1], (690, 318), -1)):
            c.save(); c.translate(bx, by - bup); c.rotate(btilt * sgn); c.translate(-bx, -by)
            c.drawPath(b, fillp(BROWN)); c.drawPath(b, strokep(4)); c.restore()
        self.draw_eye(c, 'l', st); self.draw_eye(c, 'r', st)
        c.drawPath(self.cheek, fillp(INK))
        c.save(); c.translate(0, self.mouth_offset); self.draw_mouth(c, st); c.restore()
        sd = st.get('stache_drop', 0.0)
        c.save(); c.translate(612, 660 + sd); c.rotate(min(35, sd * 0.05)); c.translate(-612, -660)
        c.drawPath(self.stache, fillp(BROWN)); c.drawPath(self.stache, strokep(6))
        c.restore()
        c.save(); c.translate(604, 612); c.scale(1.12, 1.12); c.translate(-604, -612); c.drawPath(self.nose, fillp(INK)); c.restore()
        c.restore()

    def draw_torso(self, c, st):
        c.save(); c.translate(500, 1000); c.scale(1.18, 1.0); c.translate(-500, -1000)
        c.save(); c.clipPath(self.torso, doAntiAlias=True)
        c.drawPath(self.torso, fillp(self.top))
        c.drawPath(self.shorts_area, fillp(self.bottom))
        col = skia.Path(); col.moveTo(440, 760); col.lineTo(505, 840); col.lineTo(570, 760); col.lineTo(548, 795); col.lineTo(505, 870); col.lineTo(462, 795); col.close()
        c.drawPath(col, fillp(self.collar)); c.drawPath(col, strokep(6))
        q = skia.Path(); q.moveTo(505, 870); q.lineTo(505, 960); c.drawPath(q, strokep(5))
        for y in (895, 935): c.drawCircle(522, y, 7, fillp(C('#1f3f66')))
        c.drawPath(self.waist_line, strokep(9))
        c.drawRect(skia.Rect.MakeLTRB(360, 1028, 660, 1056), fillp(C('#5a3a22')))
        c.drawRect(skia.Rect.MakeLTRB(488, 1024, 528, 1060), fillp(C('#d8b44a'))); c.drawRect(skia.Rect.MakeLTRB(488, 1024, 528, 1060), strokep(4))
        c.restore()
        c.drawPath(self.torso, strokep(self.r['body_w']))
        c.restore()

    def draw_legs(self, c, st):
        for l in self.legs:
            top = np.vstack([[l[0][0], 1090.0], l[:-3]])
            c.drawPath(open_path(top), strokep(42)); c.drawPath(open_path(top), strokep(31, self.bottom))
            c.drawPath(open_path(l[-4:]), strokep(13))
        c.save(); c.translate(501, 1366); c.scale(1.3, 1.25); c.translate(-501, -1366); c.drawPath(self.feet, fillp(INK)); c.restore()


class Mom(Kid):
    """Mom: big bun, lashes, lipstick, earrings, pink dress. Same smug eyes as her son."""
    def __init__(self, rig='rig_kid.json'):
        super().__init__(rig, skin=C('#f8e4d8'), top=C('#e8608a'), bottom=C('#e8608a'))
        self.hair = C('#7a4a2c')

    def draw_head(self, c, st):
        c.save()
        nx, ny = self.NECK
        c.translate(nx, ny); c.rotate(st.get('tilt', 0.0)); c.translate(-nx, -ny + st.get('head_dy', 0))
        bun = cloud_path(560, 120, 190, 150, 3, 11)
        c.drawPath(bun, fillp(self.hair)); c.drawPath(bun, strokep(7))
        c.drawPath(self.head_path, fillp(self.skin))
        c.save(); c.clipPath(self.head_path, doAntiAlias=True)
        cap = skia.Path(); cap.moveTo(250, 420); cap.cubicTo(330, 300, 520, 230, 800, 300); cap.lineTo(800, 100); cap.lineTo(250, 100); cap.close()
        c.drawPath(cap, fillp(self.hair))
        side = skia.Path(); side.moveTo(280, 380); side.cubicTo(330, 420, 345, 560, 300, 640); side.lineTo(260, 640); side.close()
        c.drawPath(side, fillp(self.hair))
        c.restore()
        q = skia.Path(); q.moveTo(250, 420); q.cubicTo(330, 300, 520, 230, 800, 300)
        c.save(); c.clipPath(self.head_path, doAntiAlias=True); c.drawPath(q, strokep(6)); c.restore()
        c.drawPath(self.head_path, strokep(self.head_w, join='miter'))
        bup = st.get('brow_up', 0.0); btilt = st.get('brow_tilt', 0.0)
        for path, (bx, by), sgn in ((self.brow_l, self.brow_c[0], 1), (self.brow_r, self.brow_c[1], -1)):
            c.save(); c.translate(bx, by - bup + 14); c.rotate(btilt * sgn); c.translate(-bx, -by); c.drawPath(path, fillp(INK)); c.restore()
        self.draw_eye(c, 'l', st); self.draw_eye(c, 'r', st)
        for k in ('l', 'r'):
            e = self.eyes[k]
            for a in (-30, -12, 6):
                x0 = e['cx'] + e['rx'] * math.cos(math.radians(a - 20)); y0 = e['cy'] + e['ry'] * math.sin(math.radians(a - 20)) - 6
                q = skia.Path(); q.moveTo(x0, y0); q.lineTo(x0 + 22 * math.cos(math.radians(a - 60)), y0 + 22 * math.sin(math.radians(a - 60)))
                c.drawPath(q, strokep(5))
        c.drawCircle(330, 600, 16, fillp(C('#f2c230'))); c.drawCircle(330, 600, 16, strokep(4))
        st2 = dict(st); st2['mouth_depth'] = 30
        m = self.mouth
        self.draw_mouth(c, st2)
        c.drawPath(open_path(m[int(len(m) * 0.25):int(len(m) * 0.75)]), strokep(9, C('#d63a5a')))
        c.drawPath(self.nose, fillp(INK))
        c.restore()

    def draw_torso(self, c, st):
        c.save(); c.clipPath(self.torso, doAntiAlias=True)
        c.drawPath(self.torso, fillp(self.top))
        u = skia.Path(); u.moveTo(450, 740); u.cubicTo(452, 840, 478, 870, 505, 870); u.cubicTo(532, 870, 556, 840, 558, 740); u.close()
        c.drawPath(u, fillp(self.skin))
        ul = skia.Path(); ul.moveTo(450, 740); ul.cubicTo(452, 840, 478, 870, 505, 870); ul.cubicTo(532, 870, 556, 840, 558, 740)
        c.drawPath(ul, strokep(8))
        for i in range(7):
            a = math.radians(200 + i * 20)
            c.drawCircle(505 + 52 * math.cos(a) * -1, 820 + 30 * math.sin(a) * -1 + 20, 8, fillp(WHITE))
        for x in range(390, 640, 46):
            c.drawCircle(x, 1080, 9, fillp(C('#ffd1e0')))
        c.restore()
        c.drawPath(self.torso, strokep(self.r['body_w']))


class Neighbor(Kid):
    """The man next door: same three curly hairs and smug eyes as the boy, plus a moustache."""
    def __init__(self, rig='rig_kid.json'):
        super().__init__(rig, skin=C('#f9eee8'), top=C('#5fae6a'), bottom=C('#4b4b57'))
        m = skia.Path()
        smooth_path([(540, 668), (566, 648), (600, 642), (612, 652), (626, 642), (662, 648), (690, 668), (670, 680), (612, 670), (558, 680)], True, 0.5, m)
        self.stache = m

    def draw_head(self, c, st):
        super().draw_head(c, st)
        c.save(); nx, ny = self.NECK
        c.translate(nx, ny); c.rotate(st.get('tilt', 0.0)); c.translate(-nx, -ny + st.get('head_dy', 0))
        c.drawPath(self.stache, fillp(INK)); c.restore()
