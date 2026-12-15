"""Episode 2: THE NEIGHBOR'S DAUGHTER.
Boy loves every girl -> Dad: 'she's your sister' (x3) -> Mom: 'he's not your father' -> Dad's moustache falls off
-> Boy is delighted -> the neighbour at the window has the boy's three curly hairs (so Lily IS his sister)."""
import json, math, sys, os, subprocess, numpy as np, skia, cv2
from anim_lib import *
from chars2 import Dad, Mom, Neighbor
import sound_lib as S

VDIR = 'ep2/voice/vox'
LINES = json.load(open(f'{VDIR}/lines.json'))
SHIFT = 0.25
START = {k: round(v - SHIFT, 3) for k, v in {'L1': 0.31, 'L2': 3.40, 'L3': 7.30, 'L4': 10.20, 'L5': 11.98, 'L6': 13.75, 'L7': 15.35}.items()}
END = {l: START[l] + LINES[l]['dur'] for l in START}


def wt(lid, word, edge='s'):
    for w, s, e in LINES[lid]['words']:
        if w.lower().strip('.,!?').startswith(word.lower()):
            return START[lid] + (s if edge == 's' else e)
    raise KeyError((lid, word))


T_LOVE, T_LILY, T_DAUGHTER = wt('L1', 'love'), wt('L1', 'lily'), wt('L1', 'daughter')
T_SIS1 = wt('L2', 'sister'); T_WHAT = START['L3'] + 0.07; T_OKAY = wt('L3', 'okay'); T_EMMA = wt('L3', 'emma')
T_SIS2 = wt('L4', 'sister'); T_SOPHIE = START['L5'] + 0.07; T_SIS3 = START['L6'] + 0.07
T_SWEET_END = wt('L7', 'sweetie', 'e'); T_HES = wt('L7', "he's"); T_FATHER = wt('L7', 'father')

C_DAD1 = START['L2'] - 0.10
C_KID1 = END['L2'] + 0.04
C_DAD2 = START['L4'] - 0.10
C_KID2 = START['L5'] - 0.08
C_DAD3 = START['L6'] - 0.10
C_KID3 = END['L6'] + 0.08
C_MOM = C_KID3 + 0.55                      # whip pan to mom
C_SHOCK = END['L7'] + 0.02
T_STACHE = C_SHOCK + 0.30; T_STACHE_LAND = T_STACHE + 0.55
C_KID4 = C_SHOCK + 1.30
C_WIN = C_KID4 + 1.00                      # whip to the window
C_KID5 = C_WIN + 1.45
T_TROMBONE = C_KID5 + 0.30
T_SUB = C_KID5 + 0.70
DUR = round(C_KID5 + 2.10, 2)

kid, dad, mom, nb = Kid(), Dad(), Mom(), Neighbor()
KX, KY, KS = 300, 1630, 0.70
DX, DY, DS = 790, 1640, 0.74
MX, MY, MS = 1300, 1625, 0.70
NX, NY, NS = 226, 985, 0.42
WIN = (77, 307, 423, 813)                   # window glass in world space

mouths = Mouths([(LINES[l]['who'], START[l], f'{VDIR}/{l}.wav') for l in START])
groups = []
for l in START:
    for g in LINES[l]['groups']:
        groups.append(dict(words=g['words'], keys=g['keys'], t0=START[l] + g['t0'], t1=START[l] + g['t1']))
groups.sort(key=lambda g: g['t0'])


def wp(pt, X, Y, Sc, F=1):
    """character-space point -> world."""
    return (X + (pt[0] - 501.0) * Sc * F, Y + (pt[1] - 1372.0) * Sc)


# ------------------------------------------------------------------ camera
K_C = 322; D_C = 768
cam = Tr((548, 1092, 1380))
cam.to(0.0, (548, 1085, 1340), C_DAD1 - 0.05, 'io')
cam.to(C_DAD1, (D_C, 1045, 900), 0.0)
cam.to(C_DAD1 + 0.02, (D_C, 1030, 790), C_KID1 - C_DAD1 - 0.1, 'io')
cam.to(C_KID1, (K_C, 1045, 820), 0.0)
cam.to(C_KID1 + 0.02, (K_C + 8, 1035, 760), C_DAD2 - C_KID1 - 0.1, 'io')
cam.to(C_DAD2, (D_C, 1030, 770), 0.0)
cam.to(C_DAD2 + 0.02, (D_C, 1022, 710), C_KID2 - C_DAD2 - 0.1, 'io')
cam.to(C_KID2, (K_C, 1020, 820), 0.0)
cam.to(C_KID2 + 0.02, (K_C + 4, 1012, 760), C_DAD3 - C_KID2 - 0.1, 'io')
cam.to(C_DAD3, (D_C - 10, 1000, 590), 0.0)
cam.to(C_DAD3 + 0.02, (D_C - 12, 995, 550), C_KID3 - C_DAD3 - 0.05, 'io')
cam.to(C_KID3, (K_C + 8, 1030, 760), 0.0)
cam.to(C_MOM, (1262, 1045, 900), 0.26, 'io5')
cam.to(C_MOM + 0.28, (1262, 1028, 800), C_SHOCK - C_MOM - 0.32, 'io')
cam.to(C_SHOCK, (D_C - 10, 1010, 690), 0.0)
cam.to(C_SHOCK + 0.02, (D_C - 10, 1040, 740), 1.0, 'out')
cam.to(C_KID4, (K_C, 1040, 820), 0.0)
cam.to(C_KID4 + 0.02, (K_C + 6, 1030, 760), C_WIN - C_KID4 - 0.05, 'io')
cam.to(C_WIN, (250, 585, 740), 0.24, 'io5')
cam.to(C_WIN + 0.26, (250, 575, 650), C_KID5 - C_WIN - 0.3, 'io')
cam.to(C_KID5, (K_C + 8, 1030, 760), 0.0)
cam.to(C_KID5 + 0.02, (K_C + 10, 1024, 690), DUR - C_KID5, 'io')

PUNCH = [(T_LOVE, 0.05), (T_DAUGHTER, 0.06), (T_SIS1, 0.13), (T_WHAT, 0.12), (T_EMMA, 0.05), (T_SIS2, 0.09),
         (T_SOPHIE, 0.08), (T_SIS3, 0.10), (T_FATHER, 0.07), (C_SHOCK + 0.02, 0.15), (C_KID4 + 0.05, 0.06),
         (C_WIN + 0.55, 0.08), (T_TROMBONE, 0.05)]
SHAKES = [(T_SIS1, 10, 0.35), (T_WHAT, 14, 0.4), (T_SOPHIE, 8, 0.35), (C_SHOCK + 0.02, 18, 0.55), (T_STACHE_LAND, 8, 0.25)]
WHIPS = [(C_MOM, C_MOM + 0.26), (C_WIN, C_WIN + 0.24)]


def camera(t):
    cx, cy, h = cam.at(t)
    p = 1.0
    for t0, a in PUNCH:
        if t >= t0: p += a * math.exp(-(t - t0) / 0.12) * min(1, (t - t0) / 0.05 + 0.3)
    sx = sy = 0.0
    for t0, amp, d in SHAKES:
        if t0 <= t < t0 + d:
            k = (1 - (t - t0) / d) ** 2
            sx += amp * k * math.sin(t * 91); sy += amp * k * math.cos(t * 77)
    return cx, cy, h / p, sx, sy


def to_frame(t, wx, wy):
    cx, cy, h, sx, sy = camera(t); z = H / h
    return (W / 2 + sx + (wx - cx) * z, H / 2 + sy + (wy - cy) * z)


def blink(t, times, d=0.16):
    for b in times:
        if b <= t < b + d: return math.sin(math.pi * (t - b) / d)
    return 0.0


def shot(t):
    if t < C_DAD1: return 'two'
    if t < C_KID1: return 'dad'
    if t < C_DAD2: return 'kid'
    if t < C_KID2: return 'dad'
    if t < C_DAD3: return 'kid'
    if t < C_KID3: return 'dad'
    if t < C_MOM: return 'kid'
    if t < C_SHOCK: return 'mom'
    if t < C_KID4: return 'shock'
    if t < C_WIN: return 'kid'
    if t < C_KID5: return 'window'
    return 'kid'


# ------------------------------------------------------------------ the boy
IDLE_B = ((388, 940), (394, 1060)); IDLE_F = ((604, 940), (606, 1060))
KPOSE = dict(clasp_b=((392, 905), (478, 860)), clasp_f=((640, 905), (548, 860)),
             point_b=((332, 868), (300, 650)),
             head_b=((300, 800), (262, 545)), head_f=((735, 790), (796, 525)))
k_armb = Tr(IDLE_B).to(T_LOVE - 0.12, KPOSE['clasp_b'], 0.25, 'back').to(T_DAUGHTER + 0.4, IDLE_B, 0.3) \
    .to(T_EMMA - 0.15, KPOSE['point_b'], 0.22, 'back').to(END['L3'] + 0.05, IDLE_B, 0.01) \
    .to(C_KID2 + 0.02, KPOSE['head_b'], 0.2, 'back').to(C_KID3, IDLE_B, 0.01) \
    .to(C_KID4 + 0.03, KPOSE['clasp_b'], 0.2, 'back')
k_armf = Tr(IDLE_F).to(T_LOVE - 0.12, KPOSE['clasp_f'], 0.25, 'back').to(T_DAUGHTER + 0.4, IDLE_F, 0.3) \
    .to(C_KID2 + 0.02, KPOSE['head_f'], 0.2, 'back').to(C_KID3, IDLE_F, 0.01) \
    .to(C_KID4 + 0.03, KPOSE['clasp_f'], 0.2, 'back')
K_BLINKS = [1.9, 5.2, 9.75, 13.1, C_KID3 + 0.3, C_KID4 + 0.6, C_KID5 + 1.2]


def kid_state(t):
    m = mouths.at('boy', t)
    talking = m > 0.05
    st = dict(lid_up=4, lid_down=0, look=(16, -2), blink=blink(t, K_BLINKS), brow_up=0, brow_tilt=0, mouth=m * 0.95,
              tilt=1.2 * math.sin(t * 1.7) + (2.4 * math.sin(t * 8.0) * m if talking else 0), head_dy=2.0 * math.sin(t * 2.4))
    if t < C_DAD1:                                            # lovestruck
        st.update(lid_up=12, brow_up=14 + 6 * pulse(t, T_LOVE, 0.4), look=(18, -6))
    elif C_KID1 <= t < C_DAD2:
        if t < T_OKAY - 0.05:                                 # WHAT?!
            st.update(lid_up=88, lid_down=78, pupil_r=7.5, brow_up=34, mouth=max(0.45, m), mouth_shape='O', o_at=(606, 732),
                      head_dy=-14 * math.exp(-max(0, t - T_WHAT) / 0.2) + 2 * math.sin(t * 2.4), look=(-30, 0))
        elif t < T_EMMA - 0.15:
            st.update(lid_up=6, brow_up=4, look=(12, 2), brow_tilt=-6)
        else:                                                 # hopeful
            st.update(lid_up=14, brow_up=18, look=(-16, -8))
    elif C_KID2 <= t < C_DAD3:                                # desperate
        st.update(lid_up=46, lid_down=34, brow_up=14, brow_tilt=-14, look=(-10, -2), pupil_r=8.5,
                  tilt=6 * math.sin(t * 13) * math.exp(-max(0, t - C_KID2) / 0.9) + (2.4 * math.sin(t * 8) * m if talking else 0))
    elif C_KID3 <= t < C_MOM + 0.3:                           # deadpan stare
        st.update(lid_up=-9, lid_down=4, look=(4, 0), brow_up=0, tilt=0.0, head_dy=0.0)
    elif C_MOM + 0.3 <= t < C_SHOCK:
        st.update(lid_up=-4, look=(-10, 0))
    elif C_KID4 <= t < C_WIN + 0.3:                           # pure joy
        st.update(mouth=0.62, mouth_depth=52, lid_up=-2, lid_down=16, brow_up=20, look=(0, -4),
                  head_dy=-6 * abs(math.sin((t - C_KID4) * 7)), tilt=3 * math.sin((t - C_KID4) * 7))
    elif t >= C_KID5:                                         # ...wait. Lily IS my sister.
        a = t - C_KID5
        if a < 0.55: st.update(mouth=0.45, mouth_shape='O', o_at=(606, 732), lid_up=88, lid_down=78, pupil_r=7.5, brow_up=34,
                              look=(-30, 0), tilt=0.0, head_dy=-6 * math.exp(-a / 0.15))
        else: st.update(mouth=0.18, mouth_shape='O', o_at=(606, 740), lid_up=-2, lid_down=10, brow_tilt=-20, brow_up=8,
                        look=(-24, 12), tilt=-3.5, head_dy=5)
    eb, hb = k_armb.at(t); ef, hf = k_armf.at(t)
    bshape = 'point' if abs(hb[0] - KPOSE['point_b'][1][0]) < 25 and abs(hb[1] - KPOSE['point_b'][1][1]) < 25 else \
        ('open' if hb[1] < 640 else 'mitt')
    fshape = 'open' if hf[1] < 640 else 'mitt'
    st['arms'] = {'b': dict(elbow=eb, hand=hb, hand_shape=bshape, thumb=-1, over_head=(hb[1] < 640)),
                  'f': dict(elbow=ef, hand=hf, hand_shape=fshape, thumb=-1, over_head=(hf[1] < 640))}
    return st


# ------------------------------------------------------------------ dad
D_IDLE_B = ((392, 950), (398, 1065)); D_IDLE_F = ((612, 950), (620, 1065))
D_PAPER_B = ((330, 880), (352, 700)); D_PAPER_F = ((712, 880), (742, 700))
D_LOW_B = ((352, 960), (392, 1040)); D_LOW_F = ((672, 960), (632, 1040))
d_armb = Tr(D_PAPER_B).to(T_DAUGHTER - 0.05, D_LOW_B, 0.32, 'io')
d_armf = Tr(D_PAPER_F).to(T_DAUGHTER - 0.05, D_LOW_F, 0.32, 'io')
d_paper = Tr(0.0).to(T_DAUGHTER - 0.05, 1.0, 0.32, 'io')       # 0 = covering face, 1 = lowered
D_BLINKS = [4.6, 6.4, 10.9, 12.6]


def dad_state(t):
    m = mouths.at('dad', t)
    st = dict(lid_up=8, lid_down=0, look=(-8, 6), blink=blink(t, D_BLINKS), brow_up=6, brow_tilt=8, mouth=m * 0.9,
              mouth_depth=34, pupil_r=9.5, mirror=True, tilt=1.0 * math.sin(t * 1.3) + (1.6 * math.sin(t * 6.5) * m if m > 0.05 else 0),
              head_dy=1.6 * math.sin(t * 2.1 + 1))
    if t < C_DAD1:
        st.update(lid_up=55, lid_down=42, pupil_r=8, brow_up=22, look=(14, 0))     # caught behind the paper
    elif t < C_KID1:
        st.update(lid_up=26 + 30 * pulse(t, T_SIS1, 0.6), lid_down=16 + 20 * pulse(t, T_SIS1, 0.6), look=(-12, 10) if t < T_SIS1 else (16, 0), brow_tilt=10)
    elif C_DAD2 <= t < C_KID2:
        st.update(lid_up=2, look=(-22, 2), brow_tilt=12, brow_up=2)                # side-eye
    elif C_DAD3 <= t < C_KID3 + 0.6:
        st.update(blink=0.55, brow_tilt=16, brow_up=10, mouth=m * 0.5, mouth_depth=20)
    elif C_MOM <= t < C_SHOCK:
        st.update(lid_up=10, look=(-18, 0), brow_tilt=8)
    elif C_SHOCK <= t < C_KID4 + 1:
        a = t - C_SHOCK
        st.update(lid_up=92, lid_down=82, pupil_r=7.0, brow_up=40, brow_tilt=-6, look=(-36, 4), mouth=0.95, mouth_shape='O',
                  o_at=(606, 752), tilt=-5 + 2.5 * math.sin(a * 60) * math.exp(-a * 4))
        if t >= T_STACHE:
            u = (t - T_STACHE) / (T_STACHE_LAND - T_STACHE)
            st['stache_drop'] = 980 * ease(min(1, u), 'in') if u < 1 else 980
    eb, hb = d_armb.at(t); ef, hf = d_armf.at(t)
    st['arms'] = {'b': dict(elbow=eb, hand=hb, hand_shape='mitt', thumb=-1), 'f': dict(elbow=ef, hand=hf, hand_shape='mitt', thumb=-1)}
    return st


def newspaper(c, t):
    u = d_paper.at(t)
    cx, cy = 748, 1000 + 330 * u
    w, h = 344, 268
    c.save(); c.translate(cx, cy); c.rotate(-4 + 3 * u)
    r = skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2)
    shp = skia.Paint(AntiAlias=True); shp.setColor4f(skia.Color4f(0, 0, 0, 0.18)); shp.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 9))
    c.save(); c.translate(8, 12); c.drawRect(r, shp); c.restore()
    c.drawRect(r, fillp(C('#f4f1ea'))); c.drawRect(r, strokep(6))
    c.drawLine(0, -h / 2, 0, h / 2, strokep(3, C('#bdb6a8')))
    f = skia.Font(TF, 40); tw = f.measureText('DAILY NEWS')
    c.drawString('DAILY NEWS', -tw / 2, -h / 2 + 50, f, fillp(INK))
    c.drawLine(-w / 2 + 18, -h / 2 + 64, w / 2 - 18, -h / 2 + 64, strokep(4))
    c.drawRect(skia.Rect.MakeLTRB(-w / 2 + 22, -h / 2 + 82, -16, -h / 2 + 178), fillp(C('#c9c2b4')))
    c.drawRect(skia.Rect.MakeLTRB(-w / 2 + 22, -h / 2 + 82, -16, -h / 2 + 178), strokep(3))
    for i in range(5):
        c.drawLine(16, -h / 2 + 92 + i * 20, w / 2 - 22 - (30 if i == 4 else 0), -h / 2 + 92 + i * 20, strokep(5, C('#a9a296')))
    for i in range(3):
        c.drawLine(-w / 2 + 22, -h / 2 + 200 + i * 20, w / 2 - 22 - (60 if i == 2 else 0), -h / 2 + 200 + i * 20, strokep(5, C('#a9a296')))
    for sx in (-1, 1):                                            # dad's fists gripping the corners
        c.drawOval(skia.Rect.MakeXYWH(sx * (w / 2 - 6) - 22, h / 2 - 56, 44, 40), fillp(INK))
        c.drawCircle(sx * (w / 2 - 6) - sx * 4, h / 2 - 60, 10, fillp(INK))
    c.restore()


def dad_sweat(c, t):
    drops = []
    if T_DAUGHTER + 0.15 < t < C_KID1: drops.append((630, 790, 0.9, T_DAUGHTER + 0.15))
    if C_DAD1 < t < C_KID1 and t > wt('L2', 'you'): drops.append((880, 830, 0.8, wt('L2', 'you')))
    if C_DAD2 <= t < C_KID2: drops += [(630, 800, 1.0, C_DAD2 + 0.1), (885, 860, 0.8, C_DAD2 + 0.5)]
    if C_DAD3 <= t < C_KID3: drops += [(615, 780, 1.1, C_DAD3), (890, 830, 1.0, C_DAD3 + 0.08), (650, 900, 0.8, C_DAD3 + 0.2),
                                        (860, 740, 0.85, C_DAD3 + 0.3), (905, 950, 0.7, C_DAD3 + 0.4)]
    if C_SHOCK + 0.1 < t < C_KID4: drops += [(612, 760, 1.1, C_SHOCK + 0.1), (895, 800, 1.0, C_SHOCK + 0.2)]
    for x, y, s, t0 in drops:
        a = t - t0
        if a < 0: continue
        sc = s * (ease(a / 0.15, 'back') if a < 0.15 else 1.0)
        sweat_drop(c, x, y + 26 * min(a, 1.4), sc)


def falling_stache(c, t):
    """After it lands: the moustache lying on the floor (drawn in world space)."""
    if t < T_STACHE_LAND: return


# ------------------------------------------------------------------ mom
M_IDLE_B = ((330, 950), (395, 1035))
M_MUG_F = ((650, 890), (705, 722)); M_SIP_F = ((655, 870), (640, 690))
m_armf = Tr(M_MUG_F).to(T_SWEET_END + 0.02, M_SIP_F, 0.2, 'io').to(T_HES - 0.16, M_MUG_F, 0.16, 'io')
M_BLINKS = [C_MOM + 0.9, T_FATHER + 0.5]


def mom_state(t):
    m = mouths.at('mom', t)
    st = dict(lid_up=-7, lid_down=2, look=(10, 0), blink=blink(t, M_BLINKS), brow_up=6, brow_tilt=0, mouth=m * 0.85,
              mirror=True, tilt=1.0 * math.sin(t * 1.1) + (1.4 * math.sin(t * 6.0) * m if m > 0.05 else 0), head_dy=1.4 * math.sin(t * 1.9))
    if t >= T_HES: st.update(brow_up=12 + 5 * pulse(t, T_FATHER, 0.5), lid_up=-9)
    ef, hf = m_armf.at(t)
    st['arms'] = {'b': dict(elbow=M_IDLE_B[0], hand=M_IDLE_B[1], hand_shape='mitt', thumb=-1),
                  'f': dict(elbow=ef, hand=hf, hand_shape='mitt', thumb=-1)}
    return st


def mug(c, t):
    ef, hf = m_armf.at(t)
    x, y = wp(hf, MX, MY, MS, -1)
    sip = 1.0 if T_SWEET_END + 0.12 < t < T_HES - 0.12 else 0.0
    c.save(); c.translate(x - 8, y - 30); c.rotate(-18 * sip)
    body = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-40, -52, 40, 44), 10, 10)
    c.drawRRect(body, fillp(WHITE)); c.drawRRect(body, strokep(5.5))
    hdl = skia.Path(); hdl.addOval(skia.Rect.MakeLTRB(28, -34, 64, 16)); c.drawPath(hdl, strokep(8))
    f = skia.Font(TF, 22); tw = f.measureText('#1 MOM')
    c.drawString('#1 MOM', -tw / 2 - 2, -2, f, fillp(C('#e23b5a')))
    c.drawRect(skia.Rect.MakeLTRB(-40, -52, 40, -42), fillp(C('#6b3b22')))
    c.restore()
    if not sip:
        for i in range(2):
            ph = t * 1.6 + i * 1.7
            p = skia.Path(); x0 = x - 18 + i * 22; p.moveTo(x0, y - 92)
            for k in range(1, 7):
                p.lineTo(x0 + 7 * math.sin(ph + k * 0.9), y - 92 - k * 11)
            c.drawPath(p, strokep(4, C('#ffffff', 0.85)))


# ------------------------------------------------------------------ neighbour in the window
def nb_state(t):
    a = t - C_WIN
    st = dict(lid_up=-8, lid_down=2, look=(-6, 4), blink=blink(t, [C_WIN + 0.95]), brow_up=8 + 14 * abs(math.sin(max(0, a - 0.5) * 9)) * (a > 0.5),
              mouth=0.0, tilt=2 * math.sin(t * 2), head_dy=0)
    wave = 30 * math.sin(a * 11)
    st['arms'] = {'b': dict(elbow=(392, 950), hand=(398, 1065), hand_shape='mitt'),
                  'f': dict(elbow=(720, 800), hand=(770 + wave, 560), hand_shape='open', thumb=-1, over_head=True)}
    return st


def window_front(c):
    wx0, wy0, wx1, wy1 = 70, 300, 430, 820
    c.drawRect(skia.Rect.MakeLTRB(wx0, wy0, wx1, wy1), strokep(14, C('#ffffff'))); c.drawRect(skia.Rect.MakeLTRB(wx0 - 7, wy0 - 7, wx1 + 7, wy1 + 7), strokep(5))
    c.drawRect(skia.Rect.MakeLTRB(wx0 - 25, wy1, wx1 + 25, wy1 + 26), fillp(WHITE)); c.drawRect(skia.Rect.MakeLTRB(wx0 - 25, wy1, wx1 + 25, wy1 + 26), strokep(5))
    for side in (0, 1):
        x0 = wx0 - 60 if side == 0 else wx1 - 10
        cp = skia.Path(); cp.moveTo(x0, wy0 - 40); cp.lineTo(x0 + 70, wy0 - 40)
        cp.cubicTo(x0 + 60, wy0 + 200, x0 + 85, wy1 - 100, x0 + 80, wy1 + 70); cp.lineTo(x0 - 5, wy1 + 70)
        cp.cubicTo(x0 + 5, wy1 - 150, x0 - 10, wy0 + 200, x0, wy0 - 40); cp.close()
        c.drawPath(cp, fillp(C('#f3a48e'))); c.drawPath(cp, strokep(5))
        for k in (1, 2): c.drawLine(x0 + 23 * k, wy0, x0 + 26 * k, wy1 + 40, strokep(3, C('#d98670')))
    c.drawRoundRect(skia.Rect.MakeLTRB(wx0 - 90, wy0 - 52, wx1 + 90, wy0 - 34), 9, 9, fillp(C('#9b6a43'))); c.drawRoundRect(skia.Rect.MakeLTRB(wx0 - 90, wy0 - 52, wx1 + 90, wy0 - 34), 9, 9, strokep(4))


# ------------------------------------------------------------------ fx
def heart(c, x, y, r, col=C('#ff3b6b'), rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot)
    p = skia.Path(); p.moveTo(0, r * 0.9)
    p.cubicTo(-r * 1.6, -r * 0.2, -r * 0.7, -r * 1.25, 0, -r * 0.45)
    p.cubicTo(r * 0.7, -r * 1.25, r * 1.6, -r * 0.2, 0, r * 0.9); p.close()
    c.drawPath(p, fillp(col)); c.drawPath(p, strokep(max(3, r * 0.14)))
    c.drawOval(skia.Rect.MakeXYWH(-r * 0.62, -r * 0.62, r * 0.36, r * 0.24), fillp(C('#ffffff', 0.85)))
    c.restore()


HEARTS = [  # (t0, x, y, r, drift)
    (T_LOVE, 150, 860, 42, -1), (T_LOVE + 0.12, 525, 790, 34, 1), (T_LILY + 0.1, 480, 660, 46, 1), (T_LILY + 0.2, 180, 700, 32, -1),
    (T_EMMA + 0.05, 500, 760, 28, 1),
    (C_KID4 + 0.05, 150, 820, 36, -1), (C_KID4 + 0.12, 525, 760, 30, 1), (C_KID4 + 0.22, 470, 610, 40, 1), (C_KID4 + 0.3, 200, 640, 28, -1),
    (C_KID4 + 0.5, 360, 560, 26, 1),
]


def hearts(c, t):
    for t0, x, y, r, d in HEARTS:
        a = t - t0
        if a < 0 or a > 1.6: continue
        if t0 >= C_KID4 and t >= C_WIN + 0.1: continue
        if t0 < C_DAD1 and t >= C_DAD1: continue
        if C_KID1 <= t0 < C_DAD2 and t >= C_DAD2: continue
        s = pop_scale(a) * (1 - ease(max(0, a - 1.2) / 0.4))
        heart(c, x + d * 14 * a + 6 * math.sin(a * 6), y - 70 * a, r * s, rot=d * 8 * math.sin(a * 5))


def dark_and_flash(c, t):
    dark = 0.0; red = 0.0; flash = 0.0; focus = (540, 860)
    if C_MOM + 0.3 <= t < C_SHOCK:
        dark = 0.38 * min(1, (t - C_MOM - 0.3) / 0.6) + 0.12 * (t > T_HES)
        focus = to_frame(t, 1259, 1001)
    if C_SHOCK <= t < C_KID4:
        dark = 0.55; red = pulse(t, C_SHOCK, 0.7, 1.0)
        flash = max(0.0, 1 - (t - C_SHOCK) / 0.09)
        focus = to_frame(t, 746, 980)
    if C_KID5 + 0.3 <= t:
        dark = 0.30 * min(1, (t - C_KID5 - 0.3) / 0.4); focus = to_frame(t, 341, 1006)
    grade(c, t, dark, focus, red, flash)


def hook(c, t, text, t0=0.0, t1=2.75, sub=None):
    if t < t0 or t > t1 + 0.35: return
    age = t - t0
    s = 1.0 + 0.18 * (1 - ease(min(1.0, age / 0.22), 'out'))
    dy = -260 * ease((t - t1) / 0.35, 'in') if t > t1 else 0.0
    size = 74; font = skia.Font(TF, size); tw = font.measureText(text)
    if tw > 880: size = 74 * 880 / tw; font = skia.Font(TF, size); tw = font.measureText(text)
    c.save(); c.translate(W / 2, 250 + dy); c.rotate(-3); c.scale(s, s)
    r = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-tw / 2 - 44, -size * 0.95, tw / 2 + 44, size * 0.5), 26, 26)
    shp = skia.Paint(AntiAlias=True); shp.setColor4f(skia.Color4f(0, 0, 0, 0.3)); shp.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 10))
    c.save(); c.translate(6, 10); c.drawRRect(r, shp); c.restore()
    c.drawRRect(r, fillp(C('#ff3b5c'))); c.drawRRect(r, strokep(7))
    blob = skia.TextBlob.MakeFromString(text, font)
    c.drawTextBlob(blob, -tw / 2, 0, strokep(10, INK, join='round')); c.drawTextBlob(blob, -tw / 2, 0, fillp(WHITE))
    if sub:
        f2 = skia.Font(TF, 52); w2 = f2.measureText(sub); b2 = skia.TextBlob.MakeFromString(sub, f2)
        c.drawTextBlob(b2, -w2 / 2, 96, strokep(11, INK, join='round')); c.drawTextBlob(b2, -w2 / 2, 96, fillp(C('#ffd54a')))
    c.restore()


# ------------------------------------------------------------------ frame
def place_char(c, char, st, x, y, s, facing=1, front=None, back=None):
    c.save(); c.translate(x, y); c.scale(s * facing, s); c.translate(-char.GROUND[0], -char.GROUND[1])
    char.draw(c, st, front, back); c.restore()


def draw_frame(c, t):
    cx, cy, h, sx, sy = camera(t)
    z = H / h
    sh = shot(t)
    c.save(); c.translate(W / 2 + sx, H / 2 + sy); c.scale(z, z); c.translate(-cx, -cy)
    draw_room(c)
    # the neighbour leaning in at the window
    if t >= C_WIN - 0.05:
        c.save(); c.clipRect(skia.Rect.MakeLTRB(*WIN))
        place_char(c, nb, nb_state(t), NX, NY, NS, 1)
        if t > C_WIN + 0.55:
            a = t - C_WIN - 0.55
            for i, (dx, dy) in enumerate(((-60, -150), (40, -175), (110, -140))):
                r = 22 * math.sin(math.pi * min(1, ((a * 2.2 + i * 0.3) % 1.0)))
                if r > 1: sparkle(c, 250 + dx, 610 + dy, r)
        c.restore()
        window_front(c)
    show_kid = sh in ('two', 'kid') or (sh == 'window' and t < C_WIN + 0.24) or (sh == 'mom' and t < C_MOM + 0.3)
    show_dad = sh in ('two', 'dad', 'shock') or (sh == 'mom' and t < C_MOM + 0.3)
    show_mom = sh == 'mom'
    if show_mom:
        shadow(c, MX, MY, 270)
        place_char(c, mom, mom_state(t), MX, MY, MS, -1)
        mug(c, t)
    if show_dad:
        shadow(c, DX, DY, 320)
        place_char(c, dad, dad_state(t), DX, DY, DS, -1)
        if t < C_DAD1: newspaper(c, t)
        dad_sweat(c, t)
    if show_kid:
        shadow(c, KX, KY, 290)
        place_char(c, kid, kid_state(t), KX, KY, KS, 1)
        hearts(c, t)
        if t > C_KID5 + 0.6:
            a = t - C_KID5 - 0.6
            sweat_drop(c, 268, 1000 + 40 * min(a, 1.0), 0.8 * min(1, a / 0.12), C('#7cc8ff'))
    c.restore()
    dark_and_flash(c, t)
    vignette(c, 0.22)
    hook(c, t, "WHY I CAN'T DATE ANYONE", sub='wait for mom...')
    captions(c, t, groups)
    if t > T_SUB: subscribe_pop(c, t, T_SUB, 1660)


# ------------------------------------------------------------------ render with whip blur
def whip_blur(img, t):
    for a, b in WHIPS:
        if a <= t <= b:
            p0 = to_frame(t - 0.5 / FPS, 540, 900); p1 = to_frame(t + 0.5 / FPS, 540, 900)
            cx0, cy0, h0, _, _ = camera(t - 0.5 / FPS); cx1, cy1, h1, _, _ = camera(t + 0.5 / FPS)
            z = H / ((h0 + h1) / 2)
            dx, dy = -(cx1 - cx0) * z, -(cy1 - cy0) * z
            L = int(min(90, math.hypot(dx, dy) * 0.9))
            if L < 3: return img
            k = np.zeros((L, L), np.float32)
            ang = math.atan2(dy, dx)
            x0 = L / 2 - math.cos(ang) * L / 2; y0 = L / 2 - math.sin(ang) * L / 2
            cv2.line(k, (int(x0), int(y0)), (int(L - x0), int(L - y0)), 1.0, 1)
            k /= max(1e-6, k.sum())
            return cv2.filter2D(img, -1, k)
    return img


def render_range(i0, i1, out):
    cmd = [FFMPEG, '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-an', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p', '-profile:v', 'high', out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    surf = skia.Surface(W, H)
    for i in range(i0, i1):
        t = i / FPS
        c = surf.getCanvas(); c.clear(skia.ColorWHITE)
        draw_frame(c, t)
        img = np.ascontiguousarray(surf.makeImageSnapshot().toarray()[:, :, :3])
        img = whip_blur(img, t)
        p.stdin.write(img.tobytes())
    p.stdin.close(); p.wait()


def sound(out_wav):
    voices = [(START[l], f'{VDIR}/{l}.wav') for l in START]
    ev = [(0.0, 'boom', -16, 0), (0.02, 'pop', -15, 0),
          (T_LOVE, 'heart_pop', -15, -0.3), (T_LOVE + 0.12, 'heart_pop', -17, 0.3), (T_LILY + 0.1, 'twinkle', -17, 0.2),
          (T_DAUGHTER - 0.05, 'swish', -12, 0.3), (END['L1'] + 0.05, 'gulp', -11, 0.3),
          (T_SIS1, 'vine_boom', -6, 0), (C_KID1, 'scratch', -9, 0), (T_WHAT, 'boing', -15, 0),
          (T_EMMA, 'ding', -16, -0.3), (T_EMMA + 0.05, 'heart_pop', -17, 0.2),
          (T_SIS2, 'vine_boom', -9, 0), (T_SOPHIE, 'boing', -16, 0),
          (T_SIS3, 'vine_boom', -11, 0), (END['L6'] + 0.12, 'crickets', -15, 0.4),
          (C_MOM, 'whoosh', -11, 0.6), (T_SWEET_END + 0.12, 'slurp', -13, -0.2),
          (C_SHOCK, 'dun_dun_dun', -3, 0), (C_SHOCK, 'boom', -13, 0), (T_STACHE, 'boing', -14, 0), (T_STACHE + 0.05, 'whoosh', -20, 0),
          (T_STACHE_LAND, 'thud', -9, 0),
          (C_KID4 + 0.03, 'twinkle', -13, 0), (C_KID4 + 0.05, 'heart_pop', -15, -0.3), (C_KID4 + 0.22, 'heart_pop', -16, 0.3),
          (C_WIN, 'whoosh', -11, -0.6), (C_WIN + 0.55, 'ding', -9, -0.2),
          (C_KID5 - 0.02, 'scratch', -11, 0), (T_TROMBONE, 'sad_trombone', -7, 0), (T_SUB, 'pop', -14, 0)]
    comedy = S.music_bed('comedy', END['L6'] + 0.1, 104, seed=11)
    susp = S.music_bed('suspense', C_SHOCK - C_MOM + 0.2, 84, seed=12)
    outro = S.music_bed('comedy', C_KID5 - C_KID4 + 0.3, 104, seed=13)
    beds = [(0.0, END['L6'] + 0.1, comedy, -18, 0.25, 0.25), (C_MOM - 0.05, C_SHOCK, susp, -15, 0.4, 0.05),
            (C_KID4, C_KID5 + 0.05, outro, -19, 0.1, 0.25)]
    return S.mix(DUR, voices, ev, beds, out_wav)


if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'times'
    if what == 'times':
        print(dict(DUR=DUR, LOVE=T_LOVE, LILY=T_LILY, DAUGHTER=T_DAUGHTER, SIS1=T_SIS1, KID1=C_KID1, WHAT=T_WHAT, EMMA=T_EMMA,
                   DAD2=C_DAD2, SIS2=T_SIS2, KID2=C_KID2, DAD3=C_DAD3, KID3=C_KID3, MOM=C_MOM, HES=T_HES, FATHER=T_FATHER,
                   SHOCK=C_SHOCK, STACHE=T_STACHE, KID4=C_KID4, WIN=C_WIN, KID5=C_KID5, SUB=T_SUB))
    elif what == 'stills':
        os.makedirs('ep2/qa', exist_ok=True)
        for t in [float(x) for x in sys.argv[2].split(',')]:
            surf = skia.Surface(W, H); c = surf.getCanvas(); c.clear(skia.ColorWHITE); draw_frame(c, t)
            img = whip_blur(np.ascontiguousarray(surf.makeImageSnapshot().toarray()[:, :, :3]), t)
            cv2.imwrite(f'ep2/qa/f_{t:05.2f}.jpg', img, [cv2.IMWRITE_JPEG_QUALITY, 88])
    elif what == 'part':
        i0, i1, out = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
        render_range(i0, i1, out)
    elif what == 'sound':
        print(sound(sys.argv[2]))
