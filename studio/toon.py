"""Vector drawing of the owner's character style (traced from the photo) with skia."""
import json, math, numpy as np, skia

INK = skia.Color4f(0.07, 0.07, 0.07, 1)
def C(hexs, a=1.0):
    h = hexs.lstrip('#'); return skia.Color4f(int(h[0:2], 16) / 255, int(h[2:4], 16) / 255, int(h[4:6], 16) / 255, a)
SKIN = C('#f9eee8'); TANK = C('#e3d5ae'); SHORTS = C('#6087b2'); WHITE = C('#ffffff')

def fillp(col):
    p = skia.Paint(AntiAlias=True); p.setColor4f(col); return p
def strokep(w, col=INK, cap='round', join='round'):
    p = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w)
    p.setColor4f(col)
    p.setStrokeCap({'round': skia.Paint.kRound_Cap, 'butt': skia.Paint.kButt_Cap}[cap])
    p.setStrokeJoin({'round': skia.Paint.kRound_Join, 'miter': skia.Paint.kMiter_Join}[join])
    return p

def smooth_path(pts, closed=True, tension=0.5, path=None):
    """Catmull-Rom spline through points as cubic Beziers."""
    P = np.asarray(pts, float); n = len(P)
    path = path or skia.Path()
    if n < 2: return path
    path.moveTo(*P[0])
    segs = n if closed else n - 1
    for i in range(segs):
        p0 = P[(i - 1) % n] if (closed or i > 0) else P[i]
        p1 = P[i]; p2 = P[(i + 1) % n]
        p3 = P[(i + 2) % n] if (closed or i + 2 < n) else p2
        c1 = p1 + (p2 - p0) * tension / 3; c2 = p2 - (p3 - p1) * tension / 3
        path.cubicTo(*c1, *c2, *p2)
    if closed: path.close()
    return path

def shapes_path(shapes):
    path = skia.Path(); path.setFillType(skia.PathFillType.kEvenOdd)
    for s in shapes:
        smooth_path(s['pts'], True, 0.5, path)
    return path

def resample(pts, step):
    P = np.asarray(pts, float); d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]
    if d[-1] == 0: return P
    t = np.arange(0, d[-1], step); t = np.r_[t, d[-1]]
    return np.stack([np.interp(t, d, P[:, 0]), np.interp(t, d, P[:, 1])], 1)

def ellipse_path(cx, cy, rx, ry):
    p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(cx - rx, cy - ry, cx + rx, cy + ry)); return p

def smooth_path_corners(pts, corners=(), tension=0.5):
    """Closed Catmull-Rom path with sharp corners at the given indices."""
    P = np.asarray(pts, float); n = len(P); path = skia.Path(); path.moveTo(*P[0])
    def tang(i):
        if i in corners: return np.zeros(2)
        return (P[(i + 1) % n] - P[(i - 1) % n]) * tension
    for i in range(n):
        j = (i + 1) % n
        c1 = P[i] + tang(i) / 3; c2 = P[j] - tang(j) / 3
        path.cubicTo(*c1, *c2, *P[j])
    path.close(); return path

def open_path(pts, tension=0.5):
    return smooth_path(pts, closed=False, tension=tension)

def smooth1d(y, k=5):
    if len(y) < k: return np.asarray(y, float)
    pad = k // 2; yp = np.r_[np.repeat(y[0], pad), y, np.repeat(y[-1], pad)]
    return np.convolve(yp, np.ones(k) / k, mode='valid')


class Kid:
    """The owner's character, traced from the photo. All geometry in photo pixels (1199x1486)."""
    GROUND = (501.0, 1372.0)
    NECK = (505.0, 790.0)

    def __init__(self, rig='rig_kid.json', skin=SKIN, top=TANK, bottom=SHORTS):
        r = json.load(open(rig)); self.r = r
        self.skin, self.top, self.bottom = skin, top, bottom
        head = np.array(r['head'], float)
        tip_i = int(np.argmax(head[:, 0])); self.tip = head[tip_i]
        self.head_path = smooth_path_corners(head, corners={tip_i})
        self.head_w = r['head_w']
        self.hair_path = shapes_path(r['hair'])
        self.brow_l = shapes_path(r['brow_l']); self.brow_r = shapes_path(r['brow_r'])
        self.cheek = shapes_path(r['cheek']); self.nose = shapes_path(r['nose'])
        bl = np.vstack([s['pts'] for s in r['brow_l']]); br = np.vstack([s['pts'] for s in r['brow_r']])
        self.brow_c = [bl.mean(0), br.mean(0)]
        m = np.array(r['mouth'], float)
        m = m[m[:, 0] < 770]
        ys = smooth1d(m[:, 1], 7)
        mp = np.stack([m[:, 0], ys], 1)[::3]
        self.mouth = np.vstack([mp, [self.tip[0] - 2, self.tip[1] + 1]])
        self.build_body()
        self.legs = [np.vstack([[min(l[0][0], 598.0), 1100.0], np.array(l, float)]) for l in r['legs']]
        self.feet = shapes_path(r['feet'])
        self.eyes = r['eyes']
        self.pupil_home = {'l': (552.0, 494.5), 'r': (724.0, 490.5)}
        self.shoulders = {'b': (404.0, 804.0), 'f': (580.0, 800.0)}

    # ---------------------------------------------------------------- face
    def draw_eye(self, c, k, st):
        e = self.eyes[k]
        cx, cy, rx, ry = e['cx'], e['cy'], e['rx'], e['ry']
        rim = ellipse_path(cx, cy, rx, ry)
        xs = np.linspace(cx - rx - 10, cx + rx + 10, 48)
        lw = 6.4
        yt = np.polyval(e['top'], xs) - lw * 0.5 - 2.5 - st.get('lid_up', 0)
        yb = np.polyval(e['bot'], xs) + lw * 0.5 + 2.0 + st.get('lid_down', 0)
        blink = st.get('blink', 0.0)
        mid = (yt + yb) / 2; yt = yt + (mid - yt) * blink; yb = yb + (mid - yb) * blink
        slit = skia.Path(); slit.moveTo(xs[0], yt[0])
        for x, y in zip(xs[1:], yt[1:]): slit.lineTo(x, y)
        for x, y in zip(xs[::-1], yb[::-1]): slit.lineTo(x, y)
        slit.close()
        c.save(); c.clipPath(rim, doAntiAlias=True)
        c.drawPath(slit, fillp(WHITE))
        px, py = self.pupil_home[k]; dx, dy = st.get('look', (0, 0))
        pr = st.get('pupil_r', 11.0)
        c.save(); c.clipPath(slit, doAntiAlias=True)
        c.drawCircle(px + dx, py + dy, pr, fillp(INK)); c.restore()
        c.drawPath(open_path(np.stack([xs, yt], 1)), strokep(lw))
        if blink < 0.97:
            c.drawPath(open_path(np.stack([xs, yb], 1)), strokep(lw))
        c.restore()
        c.drawPath(rim, strokep(e['rim_w'] + 0.4))

    def draw_mouth(self, c, st):
        m = self.mouth
        op = st.get('mouth', 0.0)
        if st.get('mouth_shape') == 'O':
            ox, oy = st.get('o_at', (604, 730)); rx_, ry_ = 30 + 12 * op, 34 + 20 * op
            r = skia.Rect.MakeLTRB(ox - rx_, oy - ry_, ox + rx_, oy + ry_)
            c.drawOval(r, fillp(C('#4a1620')))
            c.save(); p = skia.Path(); p.addOval(r); c.clipPath(p, doAntiAlias=True)
            c.drawOval(skia.Rect.MakeLTRB(ox - rx_ * 0.8, oy + ry_ * 0.25, ox + rx_ * 0.8, oy + ry_ * 1.4), fillp(C('#e2707e'))); c.restore()
            c.drawOval(r, strokep(7.0))
            q = skia.Path(); q.moveTo(m[0][0] + 20, m[0][1] + 14); q.quadTo(m[0][0] + 60, m[0][1] + 40, m[0][0] + 95, m[0][1] + 45)
            return
        if op > 0.02:
            x0, x1 = m[0, 0], m[-1, 0]
            t = (m[:, 0] - x0) / (x1 - x0)
            prof = np.sin(np.pi * np.clip(t, 0, 1) ** 0.75) ** 0.9
            depth = op * st.get('mouth_depth', 46.0)
            low = m + np.stack([np.zeros_like(t), prof * depth], 1)
            hole = skia.Path(); hole.moveTo(*m[0])
            for p in m[1:]: hole.lineTo(*p)
            for p in low[::-1]: hole.lineTo(*p)
            hole.close()
            c.drawPath(hole, fillp(C('#4a1620')))
            c.save(); c.clipPath(hole, doAntiAlias=True)
            mid = low[int(len(low) * 0.42)]
            c.drawOval(skia.Rect.MakeXYWH(mid[0] - 70, mid[1] - depth * 0.45, 140, depth * 0.9), fillp(C('#e2707e')))
            c.restore()
            c.drawPath(open_path(low), strokep(7.0))
        c.drawPath(open_path(m), strokep(7.6))

    def draw_head(self, c, st):
        c.save()
        nx, ny = self.NECK
        c.translate(nx, ny); c.rotate(st.get('tilt', 0.0)); c.translate(-nx, -ny + st.get('head_dy', 0))
        c.drawPath(self.hair_path, fillp(INK))
        c.drawPath(self.head_path, fillp(self.skin))
        c.drawPath(self.head_path, strokep(self.head_w, join='miter'))
        bup = st.get('brow_up', 0.0); btilt = st.get('brow_tilt', 0.0)
        for path, (bx, by), sgn in ((self.brow_l, self.brow_c[0], 1), (self.brow_r, self.brow_c[1], -1)):
            c.save(); c.translate(bx, by - bup); c.rotate(btilt * sgn); c.translate(-bx, -by); c.drawPath(path, fillp(INK)); c.restore()
        self.draw_eye(c, 'l', st); self.draw_eye(c, 'r', st)
        c.drawPath(self.cheek, fillp(INK))
        self.draw_mouth(c, st)
        c.drawPath(self.nose, fillp(INK))
        c.restore()

    # ---------------------------------------------------------------- body
    def draw_legs(self, c, st):
        for l in self.legs:
            c.drawPath(open_path(l), strokep(self.r['leg_w'] + 0.5))
        c.drawPath(self.feet, fillp(INK))

    def build_body(self):
        # clean hand-built clothes, measured from the photo
        self.torso = smooth_path([(400, 766), (381, 830), (371, 905), (371, 985), (377, 1060), (383, 1112), (398, 1136),
                                  (445, 1150), (505, 1154), (566, 1146), (615, 1131), (634, 1104), (626, 1058),
                                  (611, 1006), (597, 955), (589, 900), (585, 840), (584, 790), (578, 762), (490, 752)], True, 0.5)
        wl = skia.Path(); wl.moveTo(360, 1043); wl.cubicTo(450, 1046, 540, 1036, 640, 1018)
        self.waist_line = wl
        below = skia.Path(); below.moveTo(340, 1043); below.cubicTo(450, 1046, 540, 1036, 660, 1014); below.lineTo(660, 1300); below.lineTo(340, 1300); below.close()
        self.shorts_area = below
        u = skia.Path(); u.moveTo(445, 740); u.cubicTo(446, 900, 470, 960, 503, 960); u.cubicTo(536, 960, 561, 900, 563, 740); u.close()
        self.neck_u = u
        ul = skia.Path(); ul.moveTo(445, 740); ul.cubicTo(446, 900, 470, 960, 503, 960); ul.cubicTo(536, 960, 561, 900, 563, 740)
        self.neck_line = ul
        al = skia.Path(); al.moveTo(424, 740); al.cubicTo(430, 830, 405, 885, 366, 902); al.lineTo(366, 740); al.close()
        all_ = skia.Path(); all_.moveTo(424, 740); all_.cubicTo(430, 830, 405, 885, 371, 902)
        ar = skia.Path(); ar.moveTo(556, 740); ar.cubicTo(556, 835, 572, 885, 596, 912); ar.lineTo(640, 912); ar.lineTo(640, 740); ar.close()
        arl = skia.Path(); arl.moveTo(556, 740); arl.cubicTo(556, 835, 572, 885, 593, 910)
        self.arm_holes = [al, ar]; self.arm_lines = [all_, arl]

    def draw_torso(self, c, st):
        c.save(); c.clipPath(self.torso, doAntiAlias=True)
        c.drawPath(self.torso, fillp(self.top))
        c.drawPath(self.shorts_area, fillp(self.bottom))
        c.drawPath(self.neck_u, fillp(self.skin))
        for h in self.arm_holes: c.drawPath(h, fillp(self.skin))
        c.drawPath(self.neck_line, strokep(8)); [c.drawPath(l, strokep(8)) for l in self.arm_lines]
        c.drawPath(self.waist_line, strokep(9))
        c.restore()
        c.drawPath(self.torso, strokep(self.r['body_w']))

    def draw_arm(self, c, side, arm):
        """arm = dict(elbow=(x,y), hand=(x,y), hand_shape='mitt'|'point'|'open'|'none')."""
        s = self.shoulders[side]; e = arm['elbow']; h = arm['hand']
        p = skia.Path(); p.moveTo(*s); p.quadTo(*e, *h) if arm.get('curve') else (p.lineTo(*e), p.lineTo(*h))
        c.drawPath(p, strokep(14.0))
        ang = math.degrees(math.atan2(h[1] - e[1], h[0] - e[0]))
        shape = arm.get('hand_shape', 'mitt')
        c.save(); c.translate(*h); c.rotate(ang)
        if shape != 'none':
            c.drawOval(skia.Rect.MakeXYWH(-4, -15, 34, 30), fillp(INK))
            c.drawCircle(10, -14 * arm.get('thumb', 1), 8, fillp(INK))
        if shape == 'point':
            c.drawPath(open_path([(20, 0), (56, -2)]), strokep(10))
        if shape == 'open':
            for a in (-38, -6, 26):
                q = skia.Path(); q.moveTo(20, 0); q.lineTo(20 + 40 * math.cos(math.radians(a)), 40 * math.sin(math.radians(a)))
                c.drawPath(q, strokep(11.5))
        c.restore()

    def draw(self, c, st, props_front=None, props_back=None):
        arms = st.get('arms', {})
        self.draw_legs(c, st)
        if 'b' in arms and arms['b'].get('behind'): self.draw_arm(c, 'b', arms['b'])
        self.draw_torso(c, st)
        if props_back: props_back(c)
        for side in ('b', 'f'):
            if side in arms and not arms[side].get('behind') and not arms[side].get('over_head'): self.draw_arm(c, side, arms[side])
        self.draw_head(c, st)
        if props_front: props_front(c)
        for side in ('b', 'f'):
            if side in arms and arms[side].get('over_head'): self.draw_arm(c, side, arms[side])


def cloud_path(cx, cy, w, h, lobes=3, seed=0):
    """A puffy shape (hair tufts, brows, moustache pieces) made of overlapping circles."""
    p = skia.Path()
    rng = np.random.default_rng(seed)
    for i in range(lobes):
        t = (i + 0.5) / lobes
        x = cx - w / 2 + t * w; r = h / 2 * (0.85 + 0.3 * math.sin(math.pi * t)) * (0.92 + 0.12 * rng.random())
        q = skia.Path(); q.addCircle(x, cy, r); p = skia.Op(p, q, skia.PathOp.kUnion_PathOp) if not p.isEmpty() else q
    return p


class Grandpa(Kid):
    """Same family look: the jutting chin, round eye rims (now real glasses), a curly nose; white hair and moustache."""
    def __init__(self, rig='rig_kid.json'):
        super().__init__(rig, skin=C('#f4e1d6'), top=C('#8aa883'), bottom=C('#6f5646'))
        self.shirt = C('#fbfaf6'); self.cane_col = C('#b07a45')
        # one lonely hair instead of three
        hp = skia.Path(); x0, y0 = 548, 182
        pts = [(x0 + 6 * math.sin(t * 0.9) + t * 3.2, y0 - t * 9.5) for t in np.linspace(0, 13, 30)]
        self.one_hair = open_path(pts)
        tuft = cloud_path(318, 400, 76, 58, 3, 1)
        tuft = skia.Op(tuft, cloud_path(310, 462, 70, 54, 3, 2), skia.PathOp.kUnion_PathOp)
        tuft = skia.Op(tuft, cloud_path(318, 522, 56, 44, 2, 5), skia.PathOp.kUnion_PathOp)
        self.tuft = tuft
        self.brows = [cloud_path(500, 352, 128, 42, 4, 3), cloud_path(684, 348, 120, 40, 4, 4)]
        m = skia.Path()
        smooth_path([(512, 668), (538, 642), (578, 633), (612, 646), (648, 632), (690, 640), (716, 668), (700, 684),
                     (668, 676), (640, 674), (612, 688), (584, 674), (556, 678), (526, 686)], True, 0.5, m)
        self.stache = m
        self.mouth_offset = 14.0

    def draw_head(self, c, st):
        c.save()
        nx, ny = self.NECK
        c.translate(nx, ny); c.rotate(st.get('tilt', 0.0)); c.translate(-nx, -ny + st.get('head_dy', 0))
        c.drawPath(self.tuft, fillp(WHITE)); c.drawPath(self.tuft, strokep(6))
        c.drawPath(self.head_path, fillp(self.skin))
        c.drawPath(self.head_path, strokep(self.head_w, join='miter'))
        c.drawPath(self.tuft, fillp(WHITE))
        c.drawPath(self.one_hair, strokep(5.5))
        c.save(); c.clipPath(self.head_path, doAntiAlias=True); c.restore()
        # wrinkles
        for (x0, y0, x1, y1, cy_) in ((470, 262, 610, 258, 244), (492, 288, 590, 285, 274)):
            q = skia.Path(); q.moveTo(x0, y0); q.quadTo((x0 + x1) / 2, cy_, x1, y1); c.drawPath(q, strokep(4.2))
        # eyes (with glasses rims drawn thicker)
        self.draw_eye(c, 'l', st); self.draw_eye(c, 'r', st)
        for k in ('l', 'r'):
            e = self.eyes[k]
            c.drawPath(ellipse_path(e['cx'], e['cy'], e['rx'] + 2, e['ry'] + 2), strokep(10.5))
        q = skia.Path(); q.moveTo(self.eyes['l']['cx'] - self.eyes['l']['rx'] - 2, 470); q.lineTo(318, 455); c.drawPath(q, strokep(8))
        bup = st.get('brow_up', 0.0); btilt = st.get('brow_tilt', 0.0)
        for b, (bx, by), sgn in ((self.brows[0], (500, 352), 1), (self.brows[1], (684, 348), -1)):
            c.save(); c.translate(bx, by - bup); c.rotate(btilt * sgn); c.translate(-bx, -by)
            c.drawPath(b, fillp(WHITE)); c.drawPath(b, strokep(5.5)); c.restore()
        c.drawPath(self.cheek, fillp(INK))
        c.save(); c.translate(0, self.mouth_offset); self.draw_mouth(c, st); c.restore()
        c.drawPath(self.stache, fillp(WHITE)); c.drawPath(self.stache, strokep(6.5))
        for (x0, y0, x1, y1) in ((560, 652, 572, 668), (650, 650, 640, 666)):
            q = skia.Path(); q.moveTo(x0, y0); q.lineTo(x1, y1); c.drawPath(q, strokep(3.5))
        c.save(); c.translate(604, 612); c.scale(1.22, 1.22); c.translate(-604, -612); c.drawPath(self.nose, fillp(INK)); c.restore()
        c.restore()

    def draw_legs(self, c, st):
        for l in self.legs:
            top = np.vstack([[l[0][0], 1090.0], l[:-3]])
            c.drawPath(open_path(top), strokep(40)); c.drawPath(open_path(top), strokep(29, self.bottom))
            c.drawPath(open_path(l[-4:]), strokep(13))
        c.save(); c.translate(501, 1366); c.scale(1.25, 1.2); c.translate(-501, -1366); c.drawPath(self.feet, fillp(INK)); c.restore()

    def draw_torso(self, c, st):
        c.save(); c.translate(500, 1000); c.scale(1.14, 1.0); c.translate(-500, -1000)
        c.save(); c.clipPath(self.torso, doAntiAlias=True)
        c.drawPath(self.torso, fillp(self.top))
        c.drawPath(self.shorts_area, fillp(self.bottom))
        v = skia.Path(); v.moveTo(452, 740); v.lineTo(505, 905); v.lineTo(556, 740); v.close()
        c.drawPath(v, fillp(self.shirt)); vl = skia.Path(); vl.moveTo(452, 740); vl.lineTo(505, 905); vl.lineTo(556, 740)
        c.drawPath(vl, strokep(8))
        q = skia.Path(); q.moveTo(505, 905); q.lineTo(505, 1040); c.drawPath(q, strokep(5))
        for y in (935, 975, 1015): c.drawCircle(522, y, 7.5, fillp(C('#3d3328')))
        for x in (420, 588):
            pk = skia.Rect.MakeXYWH(x - 26, 960, 52, 40); c.drawRect(pk, strokep(5))
        c.drawPath(self.waist_line, strokep(9))
        c.restore()
        c.drawPath(self.torso, strokep(self.r['body_w']))
        c.restore()

    def draw_cane(self, c, hand, foot):
        hx, hy = hand; fx, fy = foot
        p = skia.Path(); p.moveTo(fx, fy); p.lineTo(hx, hy - 6); p.cubicTo(hx, hy - 60, hx - 70, hy - 60, hx - 70, hy - 18)
        c.drawPath(p, strokep(19)); c.drawPath(p, strokep(10.5, self.cane_col))
