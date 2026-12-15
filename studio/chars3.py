"""Ep3 cast in the owner's style (same family head shape, same ink): the old divorce Lawyer, the angry Wife,
the sleazy Husband, and the kids in the family photo."""
import math, numpy as np, skia
from toon import *
from scene import TF

GREY = C('#d3d4da')
GOLD = C('#f2c230')


def union(*paths):
    p = paths[0]
    for q in paths[1:]:
        p = skia.Op(p, q, skia.PathOp.kUnion_PathOp)
    return p


def circle_path(x, y, r):
    p = skia.Path(); p.addCircle(x, y, r); return p


def curl_path(x0, y0, s=1.0):
    """One big hair curl standing on the head (a loop like a cursive 'e')."""
    pts = []
    for i in range(60):
        u = i / 59
        a = math.radians(-90 + 400 * u)
        r = 46 * s * (1 - 0.55 * u)
        cx, cy = x0 + 26 * s * u, y0 - 70 * s - 10 * s * u
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    pts = [(x0 - 4 * s, y0 + 6 * s), (x0 - 2 * s, y0 - 20 * s)] + pts
    return open_path(pts)


def glasses(c, eyes, dy=0.0, crack=0.0, w=12.0, lens=C('#cfe7ff', 0.18)):
    """Thick round black glasses over the eye rims; dy slides them down the nose; crack 0..1 breaks the right lens."""
    c.save(); c.translate(0, dy)
    for k in ('l', 'r'):
        e = eyes[k]
        rim = ellipse_path(e['cx'], e['cy'], e['rx'] + 4, e['ry'] + 4)
        c.drawPath(rim, fillp(lens))
        g = skia.Path(); g.addArc(skia.Rect.MakeLTRB(e['cx'] - e['rx'] * 0.62, e['cy'] - e['ry'] * 0.7, e['cx'] + e['rx'] * 0.5, e['cy'] + e['ry'] * 0.3), 200, 60)
        c.drawPath(g, strokep(7, C('#ffffff', 0.85)))
        c.drawPath(rim, strokep(w))
    l, r = eyes['l'], eyes['r']
    br = skia.Path(); br.moveTo(l['cx'] + l['rx'] + 2, l['cy'] - 18); br.quadTo((l['cx'] + r['cx']) / 2, l['cy'] - 46, r['cx'] - r['rx'] - 2, r['cy'] - 18)
    c.drawPath(br, strokep(w * 0.8))
    tm = skia.Path(); tm.moveTo(l['cx'] - l['rx'] - 3, l['cy'] - 22); tm.lineTo(312, l['cy'] - 40); c.drawPath(tm, strokep(w * 0.75))
    if crack > 0.01:
        e = r; ox, oy = e['cx'] + 14, e['cy'] - 22
        legs = [(-70, 92), (-15, 80), (40, 96), (110, 70), (170, 88), (230, 74)]
        for k, (ang, L) in enumerate(legs):
            L *= min(1.0, crack * 1.6)
            pts = [(ox, oy)]; a = math.radians(ang)
            for j in range(1, 4):
                jit = (10 if (j + k) % 2 else -10)
                pts.append((ox + math.cos(a) * L * j / 3 + jit * math.sin(a), oy + math.sin(a) * L * j / 3 - jit * math.cos(a)))
            c.save(); c.clipPath(ellipse_path(e['cx'], e['cy'], e['rx'] + 2, e['ry'] + 2), doAntiAlias=True)
            c.drawPath(open_path(pts, 0.0), strokep(4.5, C('#ffffff')))
            c.drawPath(open_path(pts, 0.0), strokep(2.2, INK))
            c.restore()
    c.restore()



class BigHands:
    """Readable gestures for close-ups: thicker arms, bigger hands, optional suit sleeves, and two extra hand
    shapes: 'three' (three fingers up) and 'fist'."""
    ARM_W = 18.0
    HAND_S = 1.45
    SLEEVE = None

    def draw_arm(self, c, side, arm):
        s = self.shoulders[side]; e = arm['elbow']; h = arm['hand']
        p = skia.Path(); p.moveTo(*s); p.lineTo(*e); p.lineTo(*h)
        if self.SLEEVE is not None:
            c.drawPath(p, strokep(46)); c.drawPath(p, strokep(34, self.SLEEVE))
            c.drawCircle(h[0], h[1], 17, fillp(WHITE)); c.drawCircle(h[0], h[1], 17, strokep(5))
        else:
            c.drawPath(p, strokep(self.ARM_W))
        ang = math.degrees(math.atan2(h[1] - e[1], h[0] - e[0]))
        shape = arm.get('hand_shape', 'mitt')
        c.save(); c.translate(*h); c.rotate(ang); c.scale(self.HAND_S, self.HAND_S)
        if shape == 'fist':
            c.drawOval(skia.Rect.MakeXYWH(-6, -22, 50, 44), fillp(INK))
            for k in (-8, 6):
                c.drawLine(30, k, 40, k, strokep(3, C('#555555')))
        elif shape == 'three':
            c.drawOval(skia.Rect.MakeXYWH(-4, -16, 36, 32), fillp(INK))
            for a in (-34, 0, 34):
                q = skia.Path(); q.moveTo(22, 0); q.lineTo(22 + 50 * math.cos(math.radians(a)), 50 * math.sin(math.radians(a)))
                c.drawPath(q, strokep(13))
            c.drawCircle(12, 16 * arm.get('thumb', 1), 9, fillp(INK))
        elif shape != 'none':
            c.drawOval(skia.Rect.MakeXYWH(-4, -15, 34, 30), fillp(INK))
            c.drawCircle(10, -14 * arm.get('thumb', 1), 8, fillp(INK))
            if shape == 'point':
                c.drawPath(open_path([(20, 0), (62, -2)]), strokep(11))
            if shape == 'open':
                for a in (-38, -6, 26):
                    q = skia.Path(); q.moveTo(20, 0); q.lineTo(20 + 42 * math.cos(math.radians(a)), 42 * math.sin(math.radians(a)))
                    c.drawPath(q, strokep(11.5))
        c.restore()


# ====================================================================== the lawyer
class Lawyer(BigHands, Kid):
    SLEEVE = C('#2d3f6b')
    """Old divorce lawyer: bald, grey side tufts, ONE big curl on top, thick round black glasses, bushy grey brows,
    navy suit, white shirt, red tie."""
    def __init__(self, rig='rig_kid.json'):
        super().__init__(rig, skin=C('#f1d6c2'), top=C('#2d3f6b'), bottom=C('#2a2f3d'))
        self.tie = C('#d0333d')
        self.tuft = union(cloud_path(318, 410, 76, 58, 3, 1), cloud_path(308, 470, 70, 56, 3, 2), cloud_path(316, 528, 58, 44, 2, 5))
        self.brows = [cloud_path(500, 350, 136, 46, 4, 3), cloud_path(684, 346, 128, 44, 4, 4)]
        self.curl = curl_path(560, 186)
        self.mouth_offset = 8.0

    def draw_head(self, c, st):
        c.save()
        nx, ny = self.NECK
        c.translate(nx, ny); c.rotate(st.get('tilt', 0.0)); c.translate(-nx, -ny + st.get('head_dy', 0))
        c.drawPath(self.tuft, fillp(GREY)); c.drawPath(self.tuft, strokep(6))
        c.drawPath(self.head_path, fillp(self.skin))
        c.drawPath(self.head_path, strokep(self.head_w, join='miter'))
        c.drawPath(self.tuft, fillp(GREY))
        c.drawPath(self.curl, strokep(9))
        for (x0, y0, x1, y1, cy_) in ((468, 266, 614, 262, 246), (490, 292, 594, 289, 277)):
            q = skia.Path(); q.moveTo(x0, y0); q.quadTo((x0 + x1) / 2, cy_, x1, y1); c.drawPath(q, strokep(4.4))
        self.draw_eye(c, 'l', st); self.draw_eye(c, 'r', st)
        if not st.get('no_glasses'):
            glasses(c, self.eyes, st.get('glasses_dy', 0.0), st.get('crack', 0.0))
        bup = st.get('brow_up', 0.0); btilt = st.get('brow_tilt', 0.0)
        for b, (bx, by), sgn in ((self.brows[0], (500, 350), 1), (self.brows[1], (684, 346), -1)):
            c.save(); c.translate(bx, by - bup); c.rotate(btilt * sgn); c.translate(-bx, -by)
            c.drawPath(b, fillp(GREY)); c.drawPath(b, strokep(5.5)); c.restore()
        c.drawPath(self.cheek, fillp(INK))
        c.save(); c.translate(0, self.mouth_offset); self.draw_mouth(c, st); c.restore()
        c.save(); c.translate(604, 612); c.scale(1.2, 1.2); c.translate(-604, -612); c.drawPath(self.nose, fillp(INK)); c.restore()
        c.restore()

    def draw_torso(self, c, st):
        c.save(); c.translate(500, 1000); c.scale(1.2, 1.0); c.translate(-500, -1000)
        c.save(); c.clipPath(self.torso, doAntiAlias=True)
        c.drawPath(self.torso, fillp(self.top))
        c.drawPath(self.shorts_area, fillp(self.bottom))
        v = skia.Path(); v.moveTo(446, 740); v.lineTo(505, 930); v.lineTo(562, 740); v.close()
        c.drawPath(v, fillp(WHITE))
        tie = skia.Path(); tie.moveTo(488, 770); tie.lineTo(522, 770); tie.lineTo(532, 900); tie.lineTo(505, 940); tie.lineTo(478, 900); tie.close()
        c.drawPath(tie, fillp(self.tie)); c.drawPath(tie, strokep(5))
        knot = skia.Path(); knot.moveTo(484, 752); knot.lineTo(526, 752); knot.lineTo(518, 782); knot.lineTo(492, 782); knot.close()
        c.drawPath(knot, fillp(self.tie)); c.drawPath(knot, strokep(5))
        for sx in (-1, 1):                               # lapels
            lp = skia.Path(); lp.moveTo(505 + sx * 58, 742); lp.lineTo(505 + sx * 8, 930); lp.lineTo(505 + sx * 64, 860); lp.lineTo(505 + sx * 96, 760); lp.close()
            c.drawPath(lp, fillp(C('#243457'))); c.drawPath(lp, strokep(6))
        for y in (965, 1010): c.drawCircle(505, y, 8, fillp(C('#151d33')))
        pk = skia.Path(); pk.moveTo(560, 860); pk.lineTo(600, 852); pk.lineTo(604, 870); pk.lineTo(564, 878); pk.close()
        c.drawPath(pk, fillp(WHITE)); c.drawPath(pk, strokep(3.5))
        c.drawPath(self.waist_line, strokep(9))
        c.restore()
        c.drawPath(self.torso, strokep(self.r['body_w']))
        c.restore()

    def draw_legs(self, c, st):
        for l in self.legs:
            top = np.vstack([[l[0][0], 1090.0], l[:-3]])
            c.drawPath(open_path(top), strokep(42)); c.drawPath(open_path(top), strokep(31, self.bottom))
            c.drawPath(open_path(l[-4:]), strokep(13))
        c.save(); c.translate(501, 1366); c.scale(1.3, 1.25); c.translate(-501, -1366); c.drawPath(self.feet, fillp(INK)); c.restore()


# ====================================================================== the wife
class Wife(BigHands, Kid):
    """Angry wife: a big mane of curly auburn hair, gold hoops, red lipstick, lashes, sharp brows, purple top."""
    def __init__(self, rig='rig_kid.json'):
        super().__init__(rig, skin=C('#f7dfcf'), top=C('#8a3fb0'), bottom=C('#3b2f52'))
        self.hair = C('#b8452a')
        rng = np.random.default_rng(5)
        blobs = []
        for i in range(26):
            a = math.radians(150 + 240 * i / 25)
            rr = 300 + 30 * rng.random()
            blobs.append(circle_path(548 + rr * math.cos(a) * 0.92, 470 + rr * math.sin(a) * 0.95, 86 + 26 * rng.random()))
        blobs.append(circle_path(548, 470, 300))
        self.mane = union(*blobs)
        self.brows_p = []
        for (cx, cy, s) in ((505, 318, 1), (684, 314, -1)):
            p = skia.Path(); smooth_path([(cx - 62, cy + 14), (cx - 20, cy - 12), (cx + 50, cy - 14), (cx + 64, cy - 2), (cx + 18, cy + 6), (cx - 30, cy + 18)], True, 0.5, p)
            self.brows_p.append(p)

    def draw_head(self, c, st):
        c.save()
        nx, ny = self.NECK
        c.translate(nx, ny); c.rotate(st.get('tilt', 0.0)); c.translate(-nx, -ny + st.get('head_dy', 0))
        c.drawPath(self.mane, fillp(self.hair)); c.drawPath(self.mane, strokep(7))
        c.drawPath(self.head_path, fillp(self.skin))
        c.save(); c.clipPath(self.head_path, doAntiAlias=True)
        bang = skia.Path(); bang.moveTo(260, 470)
        bang.cubicTo(300, 250, 520, 190, 830, 280); bang.lineTo(830, 120); bang.lineTo(260, 120); bang.close()
        c.drawPath(bang, fillp(self.hair))
        for k in range(5):
            x = 330 + k * 105
            q = skia.Path(); q.moveTo(x, 200); q.quadTo(x + 40, 255 - 8 * k, x + 20, 300 - 14 * k); c.drawPath(q, strokep(5, C('#8e321d')))
        c.restore()
        edge = skia.Path(); edge.moveTo(260, 470); edge.cubicTo(300, 250, 520, 190, 830, 280)
        c.save(); c.clipPath(self.head_path, doAntiAlias=True); c.drawPath(edge, strokep(6)); c.restore()
        c.drawPath(self.head_path, strokep(self.head_w, join='miter'))
        bup = st.get('brow_up', 0.0); btilt = st.get('brow_tilt', 0.0)
        for path, (bx, by), sgn in ((self.brows_p[0], (505, 318), 1), (self.brows_p[1], (684, 314), -1)):
            c.save(); c.translate(bx, by - bup); c.rotate(btilt * sgn); c.translate(-bx, -by); c.drawPath(path, fillp(INK)); c.restore()
        self.draw_eye(c, 'l', st); self.draw_eye(c, 'r', st)
        for k in ('l', 'r'):
            e = self.eyes[k]
            for a in (-34, -16, 2):
                x0 = e['cx'] + e['rx'] * math.cos(math.radians(a - 20)); y0 = e['cy'] + e['ry'] * math.sin(math.radians(a - 20)) - 6
                q = skia.Path(); q.moveTo(x0, y0); q.lineTo(x0 + 26 * math.cos(math.radians(a - 60)), y0 + 26 * math.sin(math.radians(a - 60)))
                c.drawPath(q, strokep(5.5))
        ring = skia.Path(); ring.addCircle(326, 640, 34)
        c.drawPath(ring, strokep(13, INK)); c.drawPath(ring, strokep(7, GOLD))
        st2 = dict(st); st2['mouth_depth'] = st.get('mouth_depth', 40)
        m = self.mouth
        self.draw_mouth(c, st2)
        c.drawPath(open_path(m[int(len(m) * 0.22):int(len(m) * 0.78)]), strokep(10, C('#e0283f')))
        c.drawPath(self.nose, fillp(INK))
        c.restore()

    def draw_torso(self, c, st):
        c.save(); c.clipPath(self.torso, doAntiAlias=True)
        c.drawPath(self.torso, fillp(self.top))
        c.drawPath(self.shorts_area, fillp(self.bottom))
        u = skia.Path(); u.moveTo(448, 740); u.lineTo(505, 880); u.lineTo(560, 740); u.close()
        c.drawPath(u, fillp(self.skin))
        ul = skia.Path(); ul.moveTo(448, 740); ul.lineTo(505, 880); ul.lineTo(560, 740); c.drawPath(ul, strokep(8))
        nk = skia.Path(); nk.moveTo(460, 752); nk.quadTo(505, 830, 548, 752); c.drawPath(nk, strokep(5, GOLD))
        c.drawCircle(505, 806, 11, fillp(GOLD)); c.drawCircle(505, 806, 11, strokep(3.5))
        c.drawRect(skia.Rect.MakeLTRB(350, 1024, 660, 1052), fillp(INK))
        c.drawRect(skia.Rect.MakeLTRB(486, 1020, 524, 1056), fillp(GOLD)); c.drawRect(skia.Rect.MakeLTRB(486, 1020, 524, 1056), strokep(4))
        c.restore()
        c.drawPath(self.torso, strokep(self.r['body_w']))


# ====================================================================== the husband
class Husband(BigHands, Kid):
    """Sleazy husband: a slick black pompadour, a pencil moustache, an open yellow shirt and a gold chain."""
    def __init__(self, rig='rig_kid.json'):
        super().__init__(rig, skin=C('#f3dccd'), top=C('#f4c22b'), bottom=C('#6b4a33'))
        p = skia.Path()
        smooth_path([(270, 430), (262, 300), (330, 170), (470, 92), (640, 84), (790, 150), (838, 236), (780, 228),
                     (700, 196), (600, 214), (500, 250), (400, 300), (330, 380)], True, 0.5, p)
        self.pomp = p
        m = skia.Path()
        smooth_path([(548, 664), (580, 650), (612, 656), (644, 650), (676, 664), (644, 662), (612, 668), (580, 662)], True, 0.5, m)
        self.stache = m

    def draw_head(self, c, st):
        c.save()
        nx, ny = self.NECK
        c.translate(nx, ny); c.rotate(st.get('tilt', 0.0)); c.translate(-nx, -ny + st.get('head_dy', 0))
        c.drawPath(self.head_path, fillp(self.skin))
        c.drawPath(self.pomp, fillp(C('#1c1a22')))
        sh = skia.Path(); sh.moveTo(400, 200); sh.cubicTo(480, 140, 600, 120, 700, 150); c.drawPath(sh, strokep(9, C('#6c6a7a')))
        c.drawPath(self.pomp, strokep(6))
        c.drawPath(self.head_path, strokep(self.head_w, join='miter'))
        bup = st.get('brow_up', 0.0); btilt = st.get('brow_tilt', 0.0)
        for path, (bx, by), sgn in ((self.brow_l, self.brow_c[0], 1), (self.brow_r, self.brow_c[1], -1)):
            c.save(); c.translate(bx, by - bup + 6); c.rotate(btilt * sgn); c.translate(-bx, -by); c.drawPath(path, fillp(INK)); c.restore()
        self.draw_eye(c, 'l', st); self.draw_eye(c, 'r', st)
        c.drawPath(self.cheek, fillp(INK))
        self.draw_mouth(c, st)
        c.drawPath(self.stache, fillp(INK))
        c.drawPath(self.nose, fillp(INK))
        c.restore()

    def draw_torso(self, c, st):
        c.save(); c.clipPath(self.torso, doAntiAlias=True)
        c.drawPath(self.torso, fillp(self.top))
        c.drawPath(self.shorts_area, fillp(self.bottom))
        u = skia.Path(); u.moveTo(440, 740); u.lineTo(505, 900); u.lineTo(570, 740); u.close()
        c.drawPath(u, fillp(self.skin))
        for (x, y) in ((488, 820), (520, 845), (500, 865)):
            q = skia.Path(); q.moveTo(x, y); q.quadTo(x + 8, y - 10, x + 14, y); c.drawPath(q, strokep(3.5))
        nk = skia.Path(); nk.moveTo(452, 752); nk.quadTo(505, 860, 558, 752); c.drawPath(nk, strokep(7, GOLD))
        for sx in (-1, 1):
            col = skia.Path(); col.moveTo(505 + sx * 66, 742); col.lineTo(505 + sx * 6, 905); col.lineTo(505 + sx * 30, 860); col.lineTo(505 + sx * 104, 790); col.close()
            c.drawPath(col, fillp(C('#ffd95c'))); c.drawPath(col, strokep(6))
        for y in (950, 1000): c.drawCircle(512, y, 7, fillp(C('#b8860b')))
        for (x, y) in ((420, 960), (590, 930), (450, 1080), (600, 1040), (530, 1110)):
            c.drawCircle(x, y, 13, fillp(C('#ff7a59'))); c.drawCircle(x, y, 13, strokep(3))
        c.drawPath(self.waist_line, strokep(9))
        c.restore()
        c.drawPath(self.torso, strokep(self.r['body_w']))

    def draw_legs(self, c, st):
        for l in self.legs:
            top = np.vstack([[l[0][0], 1090.0], l[:-3]])
            c.drawPath(open_path(top), strokep(40)); c.drawPath(open_path(top), strokep(29, self.bottom))
            c.drawPath(open_path(l[-4:]), strokep(13))
        c.save(); c.translate(501, 1366); c.scale(1.25, 1.2); c.translate(-501, -1366); c.drawPath(self.feet, fillp(INK)); c.restore()


# ====================================================================== the kids in the photo
class PhotoKid(Kid):
    """A kid in the family photo. Every one has the husband's pencil moustache.
    kind: 'girl' (pigtails, pink), 'boy' (mini pompadour, yellow) or 'son' (the lawyer's curl + thick glasses, navy)."""
    def __init__(self, kind, rig='rig_kid.json'):
        top = {'girl': C('#ff8fb3'), 'boy': C('#f4c22b'), 'son': C('#2d3f6b')}[kind]
        super().__init__(rig, skin=C('#f6e2d6'), top=top, bottom=top)
        self.kind = kind
        self.hus = Husband(rig)
        if kind == 'son':
            self.curl = curl_path(560, 186)
        if kind == 'girl':
            self.tails = [union(cloud_path(250, 330, 150, 120, 3, 8), cloud_path(236, 420, 110, 100, 2, 9)),
                          union(cloud_path(840, 300, 150, 120, 3, 10), cloud_path(860, 390, 110, 100, 2, 11))]

    def draw_head(self, c, st):
        c.save()
        nx, ny = self.NECK
        c.translate(nx, ny); c.rotate(st.get('tilt', 0.0)); c.translate(-nx, -ny + st.get('head_dy', 0))
        if self.kind == 'girl':
            for tl in self.tails: c.drawPath(tl, fillp(C('#5a3420'))); c.drawPath(tl, strokep(6))
        c.drawPath(self.head_path, fillp(self.skin))
        if self.kind == 'girl':
            c.save(); c.clipPath(self.head_path, doAntiAlias=True)
            cap = skia.Path(); cap.moveTo(250, 400); cap.cubicTo(330, 270, 540, 210, 830, 290); cap.lineTo(830, 100); cap.lineTo(250, 100); cap.close()
            c.drawPath(cap, fillp(C('#5a3420'))); c.restore()
        if self.kind == 'boy':
            c.drawPath(self.hus.pomp, fillp(C('#1c1a22'))); c.drawPath(self.hus.pomp, strokep(6))
        c.drawPath(self.head_path, strokep(self.head_w, join='miter'))
        if self.kind == 'son':
            c.drawPath(self.curl, strokep(9))
        for path, (bx, by) in ((self.brow_l, self.brow_c[0]), (self.brow_r, self.brow_c[1])):
            c.drawPath(path, fillp(INK))
        self.draw_eye(c, 'l', st); self.draw_eye(c, 'r', st)
        if self.kind == 'son':
            glasses(c, self.eyes, 0.0, 0.0, w=13)
        c.drawPath(self.cheek, fillp(INK))
        self.draw_mouth(c, st)
        c.save(); c.translate(612, 662); c.scale(1.7, 2.2); c.translate(-612, -662); c.drawPath(self.hus.stache, fillp(INK)); c.restore()
        c.drawPath(self.nose, fillp(INK))
        c.restore()
