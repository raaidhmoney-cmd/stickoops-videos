"""Episode 3: THE DIVORCE LAWYER.
Wife slams a family photo on the desk: 'I caught my husband cheating. The only proof? Three kids.'
Lawyer: 'Kids aren't proof of cheating.' Wife: 'They are when I've NEVER been pregnant.' -> spit-take
-> the photo: every kid has the husband's moustache, the smallest one wears the lawyer's glasses and curl
-> 'Wait... that's MY son.' (lens cracks) -> husband bursts in: 'Honey, I can explain!'
-> lawyer stands, rips off his glasses: 'I'll take your case. For FREE.' + desk slam + lightning (loops to the opening slam)."""
import json, math, sys, os, numpy as np, skia, cv2
from anim_lib import *
from chars3 import Lawyer, Wife, Husband, PhotoKid, glasses
from scene3 import draw_office, chair, desk_back, desk_front, DOOR
import sound_lib as S

VDIR = 'ep3/voice'
LINES = json.load(open(f'{VDIR}/lines.json'))
DUR_OF = {l: LINES[l]['dur'] for l in LINES}


def wt_in(lid, word, edge='s'):
    for w, s, e in LINES[lid]['words']:
        if w.lower().strip('.,!?').startswith(word.lower()):
            return s if edge == 's' else e
    raise KeyError((lid, word))


# ------------------------------------------------------------------ timeline
T_SLAM = 0.10
START = {}
START['L1'] = 0.16
END = {}
END['L1'] = START['L1'] + DUR_OF['L1']
C_W1 = START['L1'] + wt_in('L1', 'the') - 0.10            # cut to the wife: "The only proof? THREE kids!"
T_THREE = START['L1'] + wt_in('L1', 'three')
C_L1 = END['L1'] + 0.02                                    # lawyer CU, sipping
T_SIP = C_L1 + 0.05
START['L2'] = C_L1 + 0.50
END['L2'] = START['L2'] + DUR_OF['L2']
C_W2 = END['L2'] + 0.06                                    # wife CU, furious
START['L3'] = C_W2 + 0.08
END['L3'] = START['L3'] + DUR_OF['L3']
T_NEVER = START['L3'] + wt_in('L3', 'never')
T_SPIT = END['L3'] + 0.04                                  # lawyer spit-take
C_PHOTO = T_SPIT + 1.10                                    # insert: the family photo
T_DUN = C_PHOTO + 1.05
C_ECU = C_PHOTO + 2.15                                     # lawyer extreme close-up
START['L4'] = C_ECU + 0.12
END['L4'] = START['L4'] + DUR_OF['L4']
T_MY = START['L4'] + wt_in('L4', 'my')
C_DOOR = END['L4'] + 0.22                                  # whip pan to the door
T_BANG = C_DOOR + 0.16
START['L5'] = C_DOOR + 0.34
END['L5'] = START['L5'] + DUR_OF['L5']
T_FREEZE = END['L5'] + 0.08
C_FINAL = T_FREEZE + 0.62                                  # whip back: the lawyer stands
T_STAND = C_FINAL + 0.02
T_RIP = C_FINAL + 0.30
START['L6'] = C_FINAL + 0.62
END['L6'] = START['L6'] + DUR_OF['L6']
T_FREE = START['L6'] + wt_in('L6', 'free')
T_SLAM2 = T_FREE + 0.04
DUR = round(END['L6'] + 0.80, 2)
FPS = 30

wife, law, hus = Wife(), Lawyer(), Husband()
kids = [PhotoKid('girl'), PhotoKid('boy'), PhotoKid('son')]
WX, WY, WS = 250, 1655, 0.74
LX, LY0, LY1, LS = 850, 1605, 1470, 0.76
HX, HY, HS = 1262, 1575, 0.70

mouths = Mouths([(LINES[l]['who'], START[l], f'{VDIR}/{l}.wav') for l in START])
groups = []
for l in START:
    for g in LINES[l]['groups']:
        groups.append(dict(words=g['words'], keys=g['keys'], t0=START[l] + g['t0'], t1=START[l] + g['t1']))
groups.sort(key=lambda g: g['t0'])


def wp(pt, X, Y, Sc, F=1):
    return (X + (pt[0] - 501.0) * Sc * F, Y + (pt[1] - 1372.0) * Sc)


def law_y(t):
    if t < T_STAND: return LY0
    return LY0 + (LY1 - LY0) * ease((t - T_STAND) / 0.28, 'back')


# ------------------------------------------------------------------ camera
cam = Tr((560, 1150, 1500))
cam.to(0.0, (555, 1120, 1340), C_W1 - 0.02, 'out')
cam.to(C_W1, (400, 1075, 900), 0.0)
cam.to(C_W1 + 0.02, (420, 1068, 840), C_L1 - C_W1 - 0.04, 'io')
cam.to(C_L1, (815, 1035, 820), 0.0)
cam.to(C_L1 + 0.02, (810, 1025, 740), C_W2 - C_L1 - 0.04, 'io')
cam.to(C_W2, (372, 1060, 760), 0.0)
cam.to(C_W2 + 0.02, (382, 1052, 700), T_SPIT - C_W2 - 0.04, 'io')
cam.to(T_SPIT, (805, 1030, 800), 0.0)
cam.to(T_SPIT + 0.02, (803, 1028, 770), C_PHOTO - T_SPIT - 0.04, 'out')
cam.to(C_ECU, (780, 935, 560), 0.0)
cam.to(C_ECU + 0.02, (780, 932, 470), C_DOOR - C_ECU - 0.04, 'io')
cam.to(C_DOOR, (1250, 1055, 1000), 0.22, 'io5')
cam.to(C_DOOR + 0.24, (1252, 1050, 930), C_FINAL - C_DOOR - 0.26, 'io')
cam.to(C_FINAL, (905, 1035, 1560), 0.22, 'io5')
cam.to(C_FINAL + 0.24, (890, 1030, 1420), DUR - C_FINAL - 0.24, 'io')

PUNCH = [(T_SLAM, 0.12), (START['L1'] + wt_in('L1', 'cheating'), 0.06), (START['L1'] + wt_in('L1', 'proof'), 0.06), (T_THREE, 0.14),
         (START['L2'] + wt_in('L2', 'proof'), 0.05), (T_NEVER, 0.15), (T_SPIT, 0.12), (T_MY, 0.16), (T_BANG, 0.08),
         (T_FREEZE, 0.06), (T_FREE, 0.18)]
SHAKES = [(T_SLAM, 16, 0.38), (T_NEVER, 10, 0.3), (T_SPIT, 12, 0.35), (T_MY, 9, 0.3), (T_BANG, 12, 0.3), (T_SLAM2, 22, 0.6)]
WHIPS = [(C_DOOR, C_DOOR + 0.22), (C_FINAL, C_FINAL + 0.22)]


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
    if t < C_W1: return 'two'
    if t < C_L1: return 'wife'
    if t < C_W2: return 'lawyer'
    if t < T_SPIT: return 'wife'
    if t < C_PHOTO: return 'lawyer'
    if t < C_ECU: return 'photo'
    if t < C_DOOR: return 'lawyer'
    if t < C_FINAL: return 'door'
    return 'final'


# ------------------------------------------------------------------ the wife
W_IDLE_B = ((388, 940), (394, 1060)); W_IDLE_F = ((604, 940), (606, 1060))
W_SLAM_UP = ((690, 880), (870, 740)); W_SLAM_DN = ((700, 870), (830, 905))
W_THREE = ((700, 900), (890, 720))
W_HIP_B = ((330, 905), (402, 1035)); W_HIP_F = ((690, 905), (612, 1035))
W_POINT = ((690, 900), (840, 820))
w_armf = Tr(W_SLAM_UP).to(0.0, W_SLAM_DN, T_SLAM, 'in').to(T_SLAM + 0.55, W_IDLE_F, 0.3, 'io') \
    .to(T_THREE - 0.16, W_THREE, 0.16, 'back').to(END['L1'] + 0.25, W_HIP_F, 0.3, 'io') \
    .to(START['L3'] - 0.05, W_POINT, 0.18, 'back').to(END['L3'] + 0.3, W_HIP_F, 0.3, 'io')
w_armb = Tr(W_IDLE_B).to(T_SLAM + 0.6, W_HIP_B, 0.3, 'io')
W_BLINKS = [1.4, 4.6, END['L3'] + 0.4]


def wife_state(t):
    m = mouths.at('wife', t)
    talking = m > 0.05
    st = dict(lid_up=-2, lid_down=4, look=(18, -4), blink=blink(t, W_BLINKS), brow_up=0, brow_tilt=18, mouth=m * 0.95,
              mouth_depth=42, tilt=1.0 * math.sin(t * 1.5) + (2.6 * math.sin(t * 8.4) * m if talking else 0),
              head_dy=1.8 * math.sin(t * 2.2))
    if t < T_SLAM + 0.3:
        st.update(tilt=6 * math.exp(-max(0, t - T_SLAM) / 0.2), lid_up=6, brow_tilt=24)
    if T_THREE - 0.1 <= t < END['L1'] + 0.2:
        st.update(lid_up=18, lid_down=12, brow_tilt=10, brow_up=10, look=(20, -8))
    if C_W2 <= t < T_SPIT + 0.4:
        a = t - C_W2
        st.update(lid_up=24 + 30 * pulse(t, T_NEVER, 0.5), lid_down=14 + 16 * pulse(t, T_NEVER, 0.5), brow_tilt=26, look=(24, 0),
                  tilt=6 + 2.6 * math.sin(t * 8.4) * m, head_dy=-6 * pulse(t, T_NEVER, 0.4))
    if t >= C_FINAL:
        st.update(lid_up=-8, lid_down=2, brow_tilt=-4, brow_up=8, mouth=0.55, mouth_depth=50, look=(22, -6))
    ef, hf = w_armf.at(t); eb, hb = w_armb.at(t)
    fshape = 'three' if abs(hf[0] - W_THREE[1][0]) < 30 and abs(hf[1] - W_THREE[1][1]) < 30 else \
        ('point' if abs(hf[0] - W_POINT[1][0]) < 30 and abs(hf[1] - W_POINT[1][1]) < 30 else 'mitt')
    st['arms'] = {'b': dict(elbow=eb, hand=hb, hand_shape='mitt', thumb=-1),
                  'f': dict(elbow=ef, hand=hf, hand_shape=fshape, thumb=-1, over_head=hf[1] < 700)}
    return st


# ------------------------------------------------------------------ the lawyer
L_MUG = ((650, 990), (712, 880)); L_SIP = ((640, 900), (668, 724)); L_DESK_B = ((380, 990), (440, 1110)); L_DESK_F = ((660, 1000), (760, 1110))
L_DROP = ((680, 1000), (760, 1060))
L_RIP_A = ((560, 760), (640, 500)); L_RIP_B = ((330, 700), (170, 430))
L_FIST_UP = ((700, 820), (790, 640)); L_FIST_DN = ((720, 1000), (840, 1160))
l_armf = Tr(L_MUG).to(T_SIP - 0.15, L_SIP, 0.2, 'io').to(START['L2'] - 0.18, L_MUG, 0.18, 'io') \
    .to(C_W2 + 0.1, L_SIP, 0.2, 'io').to(T_SPIT + 0.05, L_DROP, 0.12, 'snap') \
    .to(C_ECU - 0.05, L_DESK_F, 0.01).to(T_STAND + 0.05, L_FIST_UP, 0.35, 'back').to(T_FREE - 0.1, L_FIST_DN, 0.1, 'in')
l_armb = Tr(L_DESK_B).to(T_RIP - 0.18, L_RIP_A, 0.16, 'io').to(T_RIP, L_RIP_B, 0.14, 'snap').to(T_RIP + 0.4, L_DESK_B, 0.3, 'io')
L_BLINKS = [C_L1 + 0.9, START['L2'] + 1.6, C_ECU + 0.7]


def lawyer_state(t):
    m = mouths.at('lawyer', t)
    talking = m > 0.05
    st = dict(lid_up=-14, lid_down=2, look=(12, 8), blink=blink(t, L_BLINKS), brow_up=0, brow_tilt=6, mouth=m * 0.8,
              mouth_depth=32, pupil_r=10, tilt=0.8 * math.sin(t * 1.2) + (1.4 * math.sin(t * 6.2) * m if talking else 0),
              head_dy=1.4 * math.sin(t * 1.8 + 1))
    if T_SPIT <= t < C_PHOTO:                                      # spit-take
        a = t - T_SPIT
        st.update(lid_up=92, lid_down=82, pupil_r=7, brow_up=40, brow_tilt=-8, mouth=0.9, mouth_shape='O', o_at=(612, 742),
                  look=(26, 0), tilt=-7 * math.exp(-a / 0.3) + 3 * math.sin(a * 40) * math.exp(-a * 5), head_dy=-14 * math.exp(-a / 0.2))
    if t >= T_SPIT:
        st['glasses_dy'] = 40 * ease((t - T_SPIT) / 0.18, 'back')
    if C_ECU <= t < C_DOOR + 0.2:                                  # ...that's MY son
        a = t - C_ECU
        tw = 1.0 if (int(a * 30) % 7 in (0, 1) and a > 0.5) else 0.0
        st.update(lid_up=30 + 6 * tw, lid_down=24, pupil_r=6.5 + 1.5 * (t > T_MY), brow_up=22, brow_tilt=-4, look=(6, -2), tilt=-1.5)
        if t >= T_MY:
            st.update(lid_up=60, lid_down=50, brow_tilt=10, brow_up=6, pupil_r=5.5)
            st['crack'] = ease((t - T_MY) / 0.12, 'out')
    if t >= C_DOOR + 0.2:
        st.update(lid_up=-2, lid_down=6, brow_tilt=24, brow_up=0, look=(-22, 0), crack=1.0, pupil_r=8)
    if t >= T_RIP:
        st['no_glasses'] = True
        st.update(lid_up=4, brow_tilt=30, look=(-26, 2), pupil_r=8.5)
    if t >= T_FREE - 0.05:
        a = t - T_FREE
        st.update(lid_up=20, lid_down=10, brow_tilt=34, tilt=-6 * math.exp(-max(0, a) / 0.25), mouth=max(st['mouth'], 0.25 if a < 0.5 else 0.0))
    ef, hf = l_armf.at(t); eb, hb = l_armb.at(t)
    st['arms'] = {'b': dict(elbow=eb, hand=hb, hand_shape='open' if hb[0] < 250 else 'mitt', thumb=-1, over_head=hb[1] < 620),
                  'f': dict(elbow=ef, hand=hf, hand_shape='fist' if t >= T_STAND else 'mitt', thumb=-1, over_head=hf[1] < 760)}
    return st


def mug(c, t):
    if t >= T_SPIT + 0.05: return
    ef, hf = l_armf.at(t)
    x, y = wp(hf, LX, law_y(t), LS, -1)
    sipping = abs(hf[1] - L_SIP[1][1]) < 40
    c.save(); c.translate(x + 6, y - 20); c.rotate(24 if sipping else 0)
    body = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-34, -46, 34, 38), 9, 9)
    c.drawRRect(body, fillp(C('#f7f2e6'))); c.drawRRect(body, strokep(5.5))
    hdl = skia.Path(); hdl.addOval(skia.Rect.MakeLTRB(-62, -30, -26, 14)); c.drawPath(hdl, strokep(8))
    f = skia.Font(TF, 18); tw = f.measureText('LAW')
    c.drawString('LAW', -tw / 2, 0, f, fillp(C('#2d3f6b')))
    c.drawRect(skia.Rect.MakeLTRB(-34, -46, 34, -38), fillp(C('#5b3417')))
    c.restore()
    if not sipping:
        for i in range(2):
            ph = t * 1.7 + i * 1.9
            p = skia.Path(); x0 = x - 6 + i * 20; p.moveTo(x0, y - 78)
            for k in range(1, 6): p.lineTo(x0 + 6 * math.sin(ph + k * 0.9), y - 78 - k * 10)
            c.drawPath(p, strokep(4, C('#ffffff', 0.85)))


SPRAY = []
_r = np.random.default_rng(3)
for i in range(46):
    ang = math.radians(-160 + 60 * _r.random())        # out of the mouth towards the wife (left) and the camera
    sp = 700 + 900 * _r.random()
    SPRAY.append((sp * math.cos(ang), sp * math.sin(ang) - 200 * _r.random(), 6 + 12 * _r.random(), 0.02 * _r.random()))


def spray(c, t):
    a = t - T_SPIT
    if a < 0 or a > 1.0: return
    mx, my = wp((640, 740), LX, law_y(t), LS, -1)
    for vx, vy, r, d in SPRAY:
        u = a - d
        if u < 0: continue
        x = mx + vx * u; y = my + vy * u + 1400 * u * u
        al = max(0.0, 1 - u / 0.9)
        c.drawCircle(x, y, r * (1 + u), fillp(C('#8a5a2b', 0.9 * al)))
        c.drawCircle(x - r * 0.3, y - r * 0.3, r * 0.35, fillp(C('#ffffff', 0.6 * al)))


def flying_glasses(c, t):
    a = t - T_RIP
    if a < 0 or a > 1.2: return
    x0, y0 = wp((420, 480), LX, law_y(t), LS, -1)
    x = x0 + 900 * a; y = y0 - 700 * a + 1500 * a * a
    c.save(); c.translate(x, y); c.rotate(540 * a); c.scale(0.3, 0.3); c.translate(-594, -490)
    glasses(c, law.eyes, 0.0, 1.0)
    c.restore()


# ------------------------------------------------------------------ the husband
H_BOUQ = ((660, 860), (790, 760)); H_OPEN_B = ((330, 860), (250, 730)); H_DROP = ((640, 980), (700, 1100))
h_armf = Tr(H_BOUQ).to(T_FREE + 0.02, H_DROP, 0.25, 'in')
H_BLINKS = [T_FREEZE + 0.5]


def husband_state(t):
    m = mouths.at('husband', t)
    talking = m > 0.05
    a = t - T_BANG
    st = dict(lid_up=30, lid_down=20, look=(16, -4), blink=blink(t, H_BLINKS), brow_up=18, brow_tilt=-10, mouth=0.35 + m * 0.6,
              mouth_depth=48, tilt=3 * math.sin(t * 2.2) + (2.0 * math.sin(t * 9) * m if talking else 0), head_dy=-10 * math.exp(-max(0, a) / 0.2))
    if t >= T_FREEZE:
        b = t - T_FREEZE
        st.update(lid_up=90, lid_down=80, pupil_r=6.5, brow_up=36, brow_tilt=-14, mouth=0.4, mouth_shape='O', o_at=(612, 742),
                  look=(20, 0), tilt=-4 + 2 * math.sin(b * 50) * math.exp(-b * 6))
    ef, hf = h_armf.at(t)
    st['arms'] = {'b': dict(elbow=H_OPEN_B[0], hand=H_OPEN_B[1], hand_shape='open', thumb=-1),
                  'f': dict(elbow=ef, hand=hf, hand_shape='mitt', thumb=-1)}
    return st


def bouquet(c, t):
    ef, hf = h_armf.at(t)
    x, y = wp(hf, HX, HY, HS, -1)
    fall = max(0.0, t - T_FREE - 0.05)
    y += 900 * fall * fall * 2.2
    rot = -20 - 160 * min(1, fall * 2)
    droop = 1.0 if t >= T_FREEZE else 0.0
    c.save(); c.translate(x, y); c.rotate(rot + 25 * droop * (1 - min(1, fall * 3)))
    for k in range(5):
        c.drawLine(0, 0, -50 + 25 * k, -110, strokep(7, C('#2f8f5b')))
    wrap = skia.Path(); wrap.moveTo(-30, -10); wrap.lineTo(30, -10); wrap.lineTo(14, 60); wrap.lineTo(-14, 60); wrap.close()
    c.drawPath(wrap, fillp(C('#f7c6d9'))); c.drawPath(wrap, strokep(5))
    for k, col in enumerate(('#e8384f', '#f4c22b', '#e8384f', '#ff8fb3', '#e8384f')):
        fx, fy = -52 + 26 * k, -120 - 12 * (k % 2) + 18 * droop
        p = cloud_path(fx, fy, 46, 40, 3, k + 2)
        c.drawPath(p, fillp(C(col))); c.drawPath(p, strokep(4.5))
        c.drawCircle(fx, fy, 6, fillp(C('#5b3417')))
    c.restore()


# ------------------------------------------------------------------ the photo
def photo_back(c, t):
    """The frame standing on the desk after the slam (we see its back), or in her hand before."""
    if t < T_SLAM:
        ef, hf = w_armf.at(t); x, y = wp(hf, WX, WY, WS, 1); y += 40; rot = -20
    else:
        x, y, rot = 515, 1214, -4
    c.save(); c.translate(x, y); c.rotate(rot)
    r = skia.Rect.MakeLTRB(-70, -86, 70, 86)
    c.drawRect(r, fillp(C('#c9962e'))); c.drawRect(r, strokep(6))
    c.drawRect(skia.Rect.MakeLTRB(-56, -72, 56, 72), fillp(C('#7a4a26'))); c.drawRect(skia.Rect.MakeLTRB(-56, -72, 56, 72), strokep(3.5))
    c.drawLine(0, 20, 26, 90, strokep(7))
    c.restore()


def family_photo(c, t):
    """Insert: the photo, full frame, with a slow push-in on the smallest kid."""
    a = (t - C_PHOTO) / (C_ECU - C_PHOTO)
    u = ease(min(1.0, a / 0.85), 'io')
    tx, ty = 771, 1253
    s = 1.0 + 1.25 * u
    c.drawRect(skia.Rect.MakeWH(W, H), fillp(C('#5e3620')))
    for k in range(9):
        c.drawLine(-50, 200 * k + 40, W + 50, 200 * k + 10, strokep(6, C('#6e4127')))
    c.save()
    c.translate(W / 2, H / 2); c.scale(s, s); c.translate(-(W / 2 + (tx - W / 2) * u), -(H / 2 + (ty - H / 2) * u))
    c.rotate(-1.5)
    fr = skia.Rect.MakeLTRB(80, 330, 1000, 1560)
    sh = skia.Paint(AntiAlias=True); sh.setColor4f(skia.Color4f(0, 0, 0, 0.4)); sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 18))
    c.save(); c.translate(16, 22); c.drawRect(fr, sh); c.restore()
    c.drawRect(fr, fillp(C('#d4a238'))); c.drawRect(fr, strokep(8))
    inner = skia.Rect.MakeLTRB(130, 380, 950, 1510)
    bg = skia.Paint(AntiAlias=True)
    bg.setShader(skia.GradientShader.MakeRadial((540, 900), 700, [C('#bfe3ff').toColor(), C('#7fb6e6').toColor()]))
    c.drawRect(inner, bg)
    c.save(); c.clipRect(inner)
    hst = dict(lid_up=-6, lid_down=8, mouth=0.55, mouth_depth=50, look=(6, 0), brow_up=10)
    place_char(c, hus, dict(hst, arms={'b': dict(elbow=(330, 880), hand=(300, 990), hand_shape='mitt'), 'f': dict(elbow=(690, 880), hand=(720, 990), hand_shape='mitt')}),
               540, 1900, 1.0, 1)
    kst = dict(lid_up=-4, lid_down=10, mouth=0.5, mouth_depth=46, look=(0, 0), brow_up=8)
    arms = {'b': dict(elbow=(392, 950), hand=(398, 1065), hand_shape='mitt'), 'f': dict(elbow=(612, 950), hand=(620, 1065), hand_shape='mitt')}
    for k, (kx, ky, ks, f) in enumerate(((290, 1830, 0.62, 1), (540, 1870, 0.62, 1), (800, 1800, 0.62, -1))):
        place_char(c, kids[k], dict(kst, arms=arms), kx, ky, ks, f)
    c.restore()
    c.drawRect(inner, strokep(5))
    gl = skia.Paint(AntiAlias=True)
    gl.setShader(skia.GradientShader.MakeLinear([(130, 380), (520, 900)], [C('#ffffff', 0.28).toColor(), C('#ffffff', 0.0).toColor()]))
    c.drawRect(inner, gl)
    c.restore()
    if t >= T_DUN:
        b = t - T_DUN
        r = 300 * (1 + 0.03 * math.sin(b * 12))
        c.drawCircle(W / 2, H / 2, r * ease(min(1, b / 0.18), 'back'), strokep(14, C('#ff2d4b')))


# ------------------------------------------------------------------ fx and overlays
def grade_fx(c, t):
    dark = 0.0; red = 0.0; flash = 0.0; focus = (540, 900)
    if C_PHOTO <= t < C_ECU:
        dark = 0.15 + 0.35 * min(1, (t - C_PHOTO) / 1.2); red = 0.6 * pulse(t, T_DUN, 0.9)
    if C_ECU <= t < C_DOOR:
        dark = 0.42; focus = to_frame(t, 735, 930)
        red = 1.0 * pulse(t, T_MY, 0.7)
        flash = max(0.0, 1 - (t - T_MY) / 0.08) if t >= T_MY else 0.0
    if T_SPIT <= t < T_SPIT + 0.1:
        flash = 0.5 * (1 - (t - T_SPIT) / 0.1)
    if t >= T_FREE:
        a = t - T_FREE
        flash = max(flash, 0.9 * max(0.0, 1 - a / 0.12) + 0.6 * pulse(t, T_FREE + 0.26, 0.12))
        red = 0.5 * pulse(t, T_FREE, 0.6); dark = 0.25; focus = to_frame(t, LX, 980)
    grade(c, t, dark, focus, red, flash)


def lightning(t):
    if t < T_FREE: return 0.0, 0.0
    a = t - T_FREE
    f = max(0.0, 1 - a / 0.15) + 0.7 * pulse(t, T_FREE + 0.26, 0.14)
    return min(1.0, f), min(1.0, f * 1.2)


def hook(c, t, text, t0=0.0, t1=2.6):
    if t < t0 or t > t1 + 0.35: return
    age = t - t0
    s = 1.0 + 0.18 * (1 - ease(min(1.0, age / 0.22), 'out'))
    dy = -260 * ease((t - t1) / 0.35, 'in') if t > t1 else 0.0
    size = 80; font = skia.Font(TF, size); tw = font.measureText(text)
    if tw > 900: size = 80 * 900 / tw; font = skia.Font(TF, size); tw = font.measureText(text)
    c.save(); c.translate(W / 2, 255 + dy); c.rotate(-3); c.scale(s, s)
    r = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-tw / 2 - 44, -size * 0.95, tw / 2 + 44, size * 0.5), 26, 26)
    shp = skia.Paint(AntiAlias=True); shp.setColor4f(skia.Color4f(0, 0, 0, 0.3)); shp.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 10))
    c.save(); c.translate(6, 10); c.drawRRect(r, shp); c.restore()
    c.drawRRect(r, fillp(C('#ff3b5c'))); c.drawRRect(r, strokep(8))
    blob = skia.TextBlob.MakeFromString(text, font)
    c.drawTextBlob(blob, -tw / 2, 0, strokep(11, INK, join='round')); c.drawTextBlob(blob, -tw / 2, 0, fillp(WHITE))
    c.restore()


def place_char(c, char, st, x, y, s, facing=1, front=None, back=None):
    c.save(); c.translate(x, y); c.scale(s * facing, s); c.translate(-char.GROUND[0], -char.GROUND[1])
    char.draw(c, st, front, back); c.restore()


# ------------------------------------------------------------------ frame
def draw_frame(c, t):
    sh = shot(t)
    if sh == 'photo':
        family_photo(c, t)
        grade_fx(c, t)
        vignette(c, 0.3)
        captions(c, t, groups, y=1640)
        return
    cx, cy, h, sx, sy = camera(t)
    z = H / h
    c.save(); c.translate(W / 2 + sx, H / 2 + sy); c.scale(z, z); c.translate(-cx, -cy)
    fl, bolt = lightning(t)
    door_open = 0.0 if t < T_BANG else ease((t - T_BANG) / 0.14, 'out')
    draw_office(c, t, fl, door_open, bolt)
    show_h = t >= T_BANG - 0.02 and sh in ('door', 'final')
    if show_h:
        shadow(c, HX, HY, 250)
        place_char(c, hus, husband_state(t), HX, HY, HS, -1)
        bouquet(c, t)
    chair(c)
    ly = law_y(t)
    place_char(c, law, lawyer_state(t), LX, ly, LS, -1)
    mug(c, t)
    desk_back(c)
    desk_front(c)
    if (sh in ('two', 'wife', 'final') or t < C_W1) and t >= T_SLAM:
        photo_back(c, t)
    if sh in ('two', 'wife', 'final'):
        shadow(c, WX, WY, 260)
        place_char(c, wife, wife_state(t), WX, WY, WS, 1)
    if t < T_SLAM:
        photo_back(c, t)
    spray(c, t)
    flying_glasses(c, t)
    c.restore()
    grade_fx(c, t)
    vignette(c, 0.22)
    hook(c, t, 'WAIT FOR THE LAWYER...')
    captions(c, t, groups, y=1560)


# ------------------------------------------------------------------ whip blur (1080p pixel units)
def whip_blur(img, t):
    for a, b in WHIPS:
        if a <= t <= b:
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


# ------------------------------------------------------------------ sound
R = np.random.default_rng(11)
SR = 48000


def _n(x): return (x / (np.sqrt(np.mean(x[np.abs(x) > np.abs(x).max() * 0.05] ** 2)) + 1e-9)).astype(np.float32)


def slam():
    n = int(0.9 * SR); tt = np.arange(n) / SR
    body = np.sin(2 * np.pi * np.cumsum(58 * np.exp(-tt / 0.09) + 40) / SR) * np.exp(-tt / 0.25) * 1.6
    knock = R.standard_normal(n) * np.exp(-tt / 0.018)
    k = np.exp(-np.arange(24) / 5.0); knock = np.convolve(knock, k / k.sum(), 'same')
    rattle = sum(np.sin(2 * np.pi * f * tt) * np.exp(-tt / 0.06) * 0.12 for f in (620, 910, 1330))
    return _n(np.tanh((body + knock * 1.1 + rattle) * 1.3)), 0.0


def spit():
    n = int(0.6 * SR); tt = np.arange(n) / SR
    nz = R.standard_normal(n)
    hp = nz - np.convolve(nz, np.ones(12) / 12, 'same')
    env = np.clip(tt / 0.012, 0, 1) * np.exp(-tt / 0.16)
    lip = np.sin(2 * np.pi * 95 * tt) * np.exp(-tt / 0.05) * 0.6
    drops = np.zeros(n)
    for t0 in (0.12, 0.2, 0.27, 0.33, 0.41):
        i0 = int(t0 * SR); m = int(0.02 * SR); d = np.arange(m) / SR
        drops[i0:i0 + m] += np.sin(2 * np.pi * (1800 + 900 * R.random()) * d) * np.exp(-d / 0.005) * 0.4
    return _n(hp * env + lip + drops), 0.0


def tick(hi=True):
    n = int(0.12 * SR); tt = np.arange(n) / SR
    f = 2600 if hi else 1900
    x = np.sin(2 * np.pi * f * tt) * np.exp(-tt / 0.008) + R.standard_normal(n) * np.exp(-tt / 0.002) * 0.3
    return _n(x), 0.0


def crack():
    n = int(0.35 * SR); x = np.zeros(n)
    for t0 in (0.0, 0.018, 0.031, 0.05, 0.075, 0.11):
        i0 = int(t0 * SR); m = int(0.03 * SR); d = np.arange(m) / SR
        nz = R.standard_normal(m); nz = nz - np.convolve(nz, np.ones(6) / 6, 'same')
        x[i0:i0 + m] += nz * np.exp(-d / 0.006) * (1.0 - t0 * 4)
    tt = np.arange(n) / SR
    x += sum(np.sin(2 * np.pi * f * tt) * np.exp(-tt / 0.05) * 0.08 for f in (3100, 4700, 6200))
    return _n(x), 0.0


def door_bang():
    a, _ = slam()
    n = len(a); tt = np.arange(n) / SR
    creak = np.sin(2 * np.pi * np.cumsum(180 + 60 * np.sin(2 * np.pi * 7 * tt)) / SR) * np.exp(-tt / 0.15) * 0.25
    return _n(a + creak), 0.0


S.SOUNDS.update(slam=slam, spit=spit, tick=tick, crack=crack, door=door_bang, thunder=S.T.thunder)


def sound(out_wav):
    voices = [(START[l], f'{VDIR}/{l}.wav') for l in START]
    ev = [(T_SLAM, 'slam', -4, -0.2), (T_SLAM + 0.02, 'swish', -14, -0.3), (0.0, 'whoosh', -18, -0.4),
          (T_THREE - 0.02, 'pop', -12, 0.1), (T_THREE + 0.1, 'pop', -15, 0.2), (T_THREE + 0.2, 'pop', -17, 0.3),
          (T_SIP + 0.05, 'slurp', -12, 0.3), (C_W2 + 0.15, 'slurp', -19, 0.3),
          (T_NEVER, 'vine_boom', -10, 0), (T_SPIT - 0.03, 'scratch', -9, 0), (T_SPIT, 'spit', -7, 0.2),
          (C_PHOTO, 'whoosh', -12, 0)]
    k = 0; tt = C_PHOTO + 0.15
    while tt < T_DUN - 0.05:
        ev.append((tt, 'tick', -14, 0.15 if k % 2 == 0 else -0.15, k % 2 == 0)); tt += 0.42; k += 1
    ev += [(T_DUN, 'dun_dun_dun', -4, 0),
           (T_MY - 0.01, 'crack', -8, 0.2), (T_MY, 'vine_boom', -6, 0),
           (C_DOOR, 'whoosh', -10, 0.5), (T_BANG, 'door', -5, 0.6), (T_FREEZE + 0.05, 'scratch', -14, 0.4), (T_FREEZE + 0.25, 'gulp', -9, 0.5),
           (C_FINAL, 'whoosh', -10, -0.3), (T_RIP, 'swish', -10, -0.3),
           (T_SLAM2, 'slam', -2, 0), (T_FREE + 0.02, 'thunder', -6, 0), (T_FREE + 0.12, 'boom', -10, 0)]
    comedy = S.music_bed('comedy', T_SPIT + 0.2, 108, seed=21)
    susp = S.music_bed('suspense', C_DOOR - C_PHOTO + 0.3, 80, seed=22)
    beds = [(0.0, T_SPIT - 0.02, comedy, -19, 0.05, 0.08), (C_PHOTO + 0.05, C_DOOR, susp, -14, 0.3, 0.1)]
    return S.mix(DUR, voices, ev, beds, out_wav)


if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'times'
    if what == 'times':
        print({k: round(v, 2) for k, v in dict(DUR=DUR, SLAM=T_SLAM, W1=C_W1, THREE=T_THREE, L1c=C_L1, W2=C_W2, NEVER=T_NEVER, SPIT=T_SPIT,
                                                  PHOTO=C_PHOTO, DUN=T_DUN, ECU=C_ECU, MY=T_MY, DOOR=C_DOOR, BANG=T_BANG, FREEZE=T_FREEZE,
                                                  FINAL=C_FINAL, RIP=T_RIP, FREE=T_FREE).items()}, {k: round(v, 2) for k, v in START.items()})
    elif what == 'sound':
        print(sound(sys.argv[2]))
