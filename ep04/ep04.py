"""Episode 4 (Mike & Linda #1): WHY MY WIFE NEVER WANTS PIZZA.
Mike flops on the couch: 'Babe, where do you wanna eat?' Linda (on her phone): 'I don't care. Anything.'
'Pizza?' 'No.' 'Burger?' 'Ew.' Mike to camera: 'So... anything.' -> DING-DONG -> whip pan to the door:
the pizza guy: 'Linda! Your Tuesday usual. Extra sausage.' -> Mike, slowly: 'You said no pizza.'
Linda, sweating: 'I said no to YOUR pizza.' -> freeze, record scratch, end card."""
import json, math, sys, os, numpy as np, skia, cv2
from anim_lib import *
from chars4 import Mike, Linda, Guy
from scene4 import couch_back, couch_front, doorway_frame
from scene import draw_room
import sound_lib as S

VDIR = 'ep4/voice'
LINES = json.load(open(f'{VDIR}/lines.json'))
DUR_OF = {l: LINES[l]['dur'] for l in LINES}


def wt_in(lid, word, edge='s'):
    for w, s, e in LINES[lid]['words']:
        if w.lower().strip('.,!?').startswith(word.lower()):
            return s if edge == 's' else e
    raise KeyError((lid, word))


# ------------------------------------------------------------------ timeline
START, END = {}, {}


def say(lid, t):
    START[lid] = t; END[lid] = t + DUR_OF[lid]; return END[lid]


T_FLOP = 0.0
e = say('M1', 0.10)
C_L1 = e + 0.02
e = say('L1', C_L1 + 0.04)
C_M2 = e + 0.02
e = say('M2', C_M2 + 0.02)
C_L2 = e + 0.0
e = say('L2', C_L2 + 0.02)
C_M3 = e + 0.02
e = say('M3', C_M3 + 0.02)
C_L3 = e + 0.0
e = say('L3', C_L3 + 0.02)
C_M4 = e + 0.05
e = say('M4', C_M4 + 0.12)
T_BELL = e + 0.12
C_TURN = T_BELL                        # both heads snap to the door (two-shot)
C_DOOR = T_BELL + 0.55                 # whip pan to the door
T_OPEN = C_DOOR + 0.20
e = say('G1', T_OPEN + 0.22)
T_SAUS = START['G1'] + wt_in('G1', 'sausage')
C_BACK = e + 0.10                      # whip back to the couch
e = say('M5', C_BACK + 0.45)
C_L4 = e + 0.05
e = say('L4', C_L4 + 0.05)
T_YOUR = START['L4'] + wt_in('L4', 'your')
T_FREEZE = e + 0.06
T_CARD = T_FREEZE + 0.75
DUR = round(T_CARD + 1.25, 2)
FPS = 30

mike, linda, guy = Mike(), Linda(), Guy()
LX, LY, LS = 300, 1662, 0.62
MX, MY, MS = 792, 1662, 0.64
GX, GY, GS = 1318, 1525, 0.60

mouths = Mouths([(LINES[l]['who'], START[l], f'{VDIR}/{l}.wav') for l in START])
groups = []
for l in START:
    for g in LINES[l]['groups']:
        groups.append(dict(words=g['words'], keys=g['keys'], t0=START[l] + g['t0'], t1=START[l] + g['t1']))
groups.sort(key=lambda g: g['t0'])


def wp(pt, X, Y, Sc, F=1):
    return (X + (pt[0] - 501.0) * Sc * F, Y + (pt[1] - 1372.0) * Sc)


def mike_y(t):
    if t < 0.0: return MY - 150
    a = t - T_FLOP
    if a < 0.14: return MY - 150 + 150 * ease(a / 0.14, 'in')
    return MY + 16 * math.sin(min(1.0, (a - 0.14) / 0.35) * math.pi) * math.exp(-(a - 0.14) * 4)


# ------------------------------------------------------------------ camera (world units: centre x, centre y, visible height)
TWO = (560, 1120, 1420)
L_CU = (390, 1110, 920)
M_CU = (735, 1090, 900)
cam = Tr((548, 1120, 1150))
cam.to(0.0, TWO, C_L1 - 0.02, 'out')
for c0, c1, tgt, push in ((C_L1, C_M2, L_CU, 0.92), (C_M2, C_L2, M_CU, 0.9), (C_L2, C_M3, L_CU, 0.9), (C_M3, C_L3, M_CU, 0.88), (C_L3, C_M4, L_CU, 0.88)):
    cam.to(c0, tgt, 0.0)
    cam.to(c0 + 0.01, (tgt[0], tgt[1], tgt[2] * push), max(0.05, c1 - c0 - 0.02), 'io')
cam.to(C_M4, (745, 1060, 860), 0.0)
cam.to(C_M4 + 0.01, (745, 1040, 660), T_BELL - C_M4 - 0.02, 'io')       # slow push into Mike's dead stare
cam.to(C_TURN, (600, 1120, 1300), 0.0)
cam.to(C_TURN + 0.01, (610, 1115, 1240), C_DOOR - C_TURN - 0.02, 'out')
cam.to(C_DOOR, (1300, 1120, 1120), 0.22, 'io5')                       # whip to the door
cam.to(C_DOOR + 0.23, (1305, 1100, 1000), C_BACK - C_DOOR - 0.25, 'io')
cam.to(C_BACK, (590, 1130, 1220), 0.22, 'io5')                        # whip back
cam.to(C_BACK + 0.23, (600, 1110, 1080), C_L4 - C_BACK - 0.25, 'io')
cam.to(C_L4, (385, 1100, 900), 0.0)
cam.to(C_L4 + 0.01, (385, 1090, 780), T_FREEZE - C_L4 - 0.02, 'io')
cam.to(T_FREEZE, (742, 1040, 760), 0.0)                               # freeze: snap to Mike's face
cam.to(T_FREEZE + 0.01, (742, 1030, 600), DUR - T_FREEZE - 0.02, 'out')

PUNCH = [(T_FLOP + 0.14, 0.08), (START['M1'] + wt_in('M1', 'eat'), 0.07), (START['L1'] + wt_in('L1', 'care'), 0.05),
         (START['M2'], 0.10), (START['L2'], 0.14), (START['M3'], 0.10), (START['L3'], 0.16), (T_BELL, 0.10),
         (START['G1'], 0.08), (T_SAUS, 0.16), (START['M5'] + wt_in('M5', 'no'), 0.08), (T_YOUR, 0.14), (T_FREEZE, 0.16)]
SHAKES = [(T_FLOP + 0.14, 10, 0.3), (T_BELL, 6, 0.25), (T_OPEN, 6, 0.25), (T_FREEZE, 14, 0.4)]
WHIPS = [(C_DOOR, C_DOOR + 0.22), (C_BACK, C_BACK + 0.22)]


def camera(t):
    cx, cy, h = cam.at(t)
    if h >= 1100:                                   # wide shots show the whole seated bodies
        cy += 0.12 * h; h *= 1.15
    p = 1.0
    for t0, a in PUNCH:
        if t >= t0: p += a * math.exp(-(t - t0) / 0.12) * min(1, (t - t0) / 0.05 + 0.3)
    sx = sy = 0.0
    for t0, amp, d in SHAKES:
        if t0 <= t < t0 + d:
            k = (1 - (t - t0) / d) ** 2
            sx += amp * k * math.sin(t * 91); sy += amp * k * math.cos(t * 77)
    return cx, cy, h / p, sx, sy


def blink(t, times, d=0.16):
    for b in times:
        if b <= t < b + d: return math.sin(math.pi * (t - b) / d)
    return 0.0


def shot(t):
    if t < C_L1: return 'two'
    if t < C_M2: return 'linda'
    if t < C_L2: return 'mike'
    if t < C_M3: return 'linda'
    if t < C_L3: return 'mike'
    if t < C_M4: return 'linda'
    if t < C_TURN: return 'mike'
    if t < C_DOOR: return 'two'
    if t < C_BACK: return 'door'
    if t < C_L4: return 'two'
    if t < T_FREEZE: return 'linda'
    return 'freeze'


# ------------------------------------------------------------------ Linda
L_PHONE = ((680, 980), (760, 1000)); L_LAP_B = ((392, 960), (440, 1070))
L_NERV = ((700, 900), (800, 760))                     # hand up by her face, guilty little wave
l_armf = Tr(L_PHONE).to(C_L4 + 0.05, L_NERV, 0.22, 'back')
L_BLINKS = [1.0, START['L1'] + 0.9, C_M4 + 0.3, C_BACK + 0.9]


def linda_state(t):
    m = mouths.at('linda', t)
    talking = m > 0.05
    st = dict(lid_up=-6, lid_down=14, look=(4, 16), blink=blink(t, L_BLINKS), brow_up=0, brow_tilt=4, mouth=m * 0.9,
              mouth_depth=38, tilt=1.0 * math.sin(t * 1.3) + (2.0 * math.sin(t * 8.0) * m if talking else 0), head_dy=1.5 * math.sin(t * 2.0))
    if START['L3'] - 0.05 <= t < C_M4 + 0.3:                       # 'Ew.'
        st.update(lid_up=4, lid_down=26, brow_tilt=-14, brow_up=6, look=(16, 4), tilt=-5)
    if T_BELL <= t < C_BACK:                                         # head snaps to the door, eyes wide
        a = t - T_BELL
        st.update(lid_up=40, lid_down=30, brow_up=26, brow_tilt=-6, look=(30, -2), tilt=-6 * math.exp(-a / 0.2), pupil_r=8)
    if t >= C_BACK:                                                  # caught: huge eyes, frozen smile
        st.update(lid_up=62, lid_down=48, brow_up=30, brow_tilt=-16, look=(-2, 0), pupil_r=6.5, mouth=max(m, 0.18), mouth_depth=56,
                  tilt=2.5 * math.sin(t * 30) * 0.3)
    if t >= C_L4:
        st.update(lid_up=46, lid_down=30, brow_up=34, brow_tilt=-20, look=(22, -2), mouth=0.25 + m * 0.8, mouth_depth=62)
    ef, hf = l_armf.at(t)
    st['arms'] = {'b': dict(elbow=L_LAP_B[0], hand=L_LAP_B[1], hand_shape='mitt', thumb=-1),
                  'f': dict(elbow=ef, hand=hf, hand_shape='open' if t >= C_L4 else 'mitt', thumb=-1)}
    return st


def linda_phone(c, t):
    if t >= C_L4 + 0.05: return
    ef, hf = l_armf.at(t)
    x, y = wp(hf, LX, LY, LS, 1)
    c.save(); c.translate(x - 6, y - 6); c.rotate(-14); c.scale(0.55, 0.55)
    body = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-70, -125, 70, 125), 22, 22)
    c.drawRRect(body, fillp(C('#2b2d38'))); c.drawRRect(body, strokep(7))
    scr = skia.Rect.MakeLTRB(-58, -108, 58, 108)
    p = skia.Paint(AntiAlias=True); p.setColor4f(skia.Color4f(0.55, 0.85, 1.0, 1.0)); c.drawRect(scr, p)
    off = (t * 140) % 80
    for k in range(4):
        y0 = -100 + k * 80 - off
        if -108 < y0 < 90: c.drawRoundRect(skia.Rect.MakeLTRB(-48, y0, 48, y0 + 56), 8, 8, fillp(C('#ffffff', 0.9)))
    c.restore()


# ------------------------------------------------------------------ Mike
M_IDLE_B = ((392, 950), (420, 1070)); M_IDLE_F = ((612, 950), (600, 1070))
M_SHRUG_F = ((700, 880), (820, 820)); M_SHRUG_B = ((300, 880), (180, 820))
M_CROSS_F = ((660, 930), (440, 900)); M_CROSS_B = ((350, 930), (560, 920))
m_armf = Tr(M_IDLE_F).to(START['M4'] + 0.3, M_SHRUG_F, 0.25, 'back').to(T_BELL, M_IDLE_F, 0.2, 'io') \
    .to(C_BACK + 0.25, M_CROSS_F, 0.35, 'io')
m_armb = Tr(M_IDLE_B).to(START['M4'] + 0.3, M_SHRUG_B, 0.25, 'back').to(T_BELL, M_IDLE_B, 0.2, 'io') \
    .to(C_BACK + 0.25, M_CROSS_B, 0.35, 'io')
M_BLINKS = [START['M2'] + 0.1, START['M4'] + 1.0, C_BACK + 1.2]


def mike_state(t):
    m = mouths.at('mike', t)
    talking = m > 0.05
    st = dict(lid_up=-10, lid_down=8, look=(18, 2), blink=blink(t, M_BLINKS), brow_up=0, brow_tilt=0, mouth=m * 0.85,
              mouth_depth=36, tilt=0.8 * math.sin(t * 1.1) + (1.8 * math.sin(t * 7.0) * m if talking else 0),
              head_dy=1.4 * math.sin(t * 1.7 + 1))
    if t < 0.4:
        st.update(lid_up=-20, lid_down=14, tilt=-4 * math.exp(-t / 0.2))
    if START['M2'] - 0.05 <= t < END['M3'] + 0.02:                   # hopeful
        st.update(lid_up=14, lid_down=6, brow_up=14, brow_tilt=-6)
    if START['L2'] <= t < START['M3'] or START['L3'] <= t < C_M4:    # rejected
        st.update(lid_up=-18, lid_down=10, brow_up=0, brow_tilt=-10)
    if C_M4 <= t < T_BELL:                                           # dead stare into the camera
        st.update(lid_up=-26, lid_down=18, look=(0, 0), brow_tilt=-4, pupil_r=7, tilt=0.0, head_dy=0)
    if T_BELL <= t < C_BACK:
        a = t - T_BELL
        st.update(lid_up=20, lid_down=12, look=(32, -2), brow_up=16, tilt=-5 * math.exp(-a / 0.2))
    if C_BACK <= t:                                                  # slowly turns to Linda: suspicious squint
        a = min(1.0, (t - C_BACK) / 0.6)
        st.update(lid_up=-30 + 6 * (1 - a), lid_down=26, look=(32 - 50 * ease(a, 'io'), 0), brow_tilt=16 * a, brow_up=-4, pupil_r=6.5,
                  tilt=-3 * a)
    if t >= T_YOUR - 0.05:                                           # betrayed: eyes pop, jaw drops
        b = t - T_YOUR
        st.update(lid_up=90, lid_down=80, pupil_r=5.5, brow_up=34, brow_tilt=-14, look=(-20, 0), mouth=0.55, mouth_shape='O', o_at=(612, 742),
                  tilt=-4 + 2 * math.sin(b * 50) * math.exp(-b * 6), head_dy=-10 * math.exp(-b / 0.2))
    ef, hf = m_armf.at(t); eb, hb = m_armb.at(t)
    st['arms'] = {'b': dict(elbow=eb, hand=hb, hand_shape='open' if hb[0] < 260 else 'mitt', thumb=-1),
                  'f': dict(elbow=ef, hand=hf, hand_shape='open' if hf[0] > 760 else 'mitt', thumb=-1)}
    return st


# ------------------------------------------------------------------ the pizza guy
G_BOX_F = ((640, 960), (690, 1010)); G_BOX_B = ((360, 960), (310, 1010))


def guy_state(t):
    m = mouths.at('guy', t)
    talking = m > 0.05
    st = dict(lid_up=6, lid_down=4, look=(-22, 0), blink=blink(t, [T_OPEN + 0.9]), brow_up=8, brow_tilt=-6, mouth=0.3 + m * 0.7,
              mouth_depth=46, tilt=2.0 * math.sin(t * 2.2) + (2.2 * math.sin(t * 9) * m if talking else 0),
              head_dy=-8 * math.exp(-max(0, t - T_OPEN) / 0.2))
    if t >= T_SAUS - 0.05:                                            # eyebrow wiggle + wink-ish squint
        a = t - T_SAUS
        st.update(brow_up=14 + 12 * math.sin(a * 28) * math.exp(-a * 2.5), lid_up=-30, lid_down=22)
    st['arms'] = {'b': dict(elbow=G_BOX_B[0], hand=G_BOX_B[1], hand_shape='mitt', thumb=-1),
                  'f': dict(elbow=G_BOX_F[0], hand=G_BOX_F[1], hand_shape='mitt', thumb=-1)}
    return st


def pizza_box(c, t):
    x, y = wp((500, 990), GX, GY, GS, -1)
    lift = 30 * ease((t - T_SAUS) / 0.2, 'back') if t >= T_SAUS else 0.0
    c.save(); c.translate(x, y - 10 - lift); c.rotate(-3)
    box = skia.Rect.MakeLTRB(-150, -36, 150, 24)
    c.drawRect(box, fillp(C('#f1dcb0'))); c.drawRect(box, strokep(6))
    c.drawLine(-150, -12, 150, -12, strokep(3.5, C('#c9a96a')))
    f = skia.Font(TF, 30); tw = f.measureText('HOT PIZZA')
    c.drawString('HOT PIZZA', -tw / 2, 14, f, fillp(C('#d93a2f')))
    for i in range(3):                                                 # steam
        ph = t * 2.0 + i * 2.1
        p = skia.Path(); x0 = -60 + i * 60; p.moveTo(x0, -44)
        for k in range(1, 4): p.lineTo(x0 + 7 * math.sin(ph + k * 0.9), -44 - k * 12)
        c.drawPath(p, strokep(5, C('#ffffff', 0.8)))
    c.restore()


# ------------------------------------------------------------------ front door (right of the room)
DX0, DY0, DX1, DY1 = 1170, 560, 1470, 1500


def front_door(c, t):
    u = 0.0 if t < T_OPEN else ease((t - T_OPEN) / 0.25, 'out')
    if u < 1.0:                                                       # hide the room's painted open door while ours is shut
        c.drawRect(skia.Rect.MakeLTRB(DX1 + 4, DY0 - 20, DX1 + 140, 1170), fillp(C('#cfe8e1')))
        c.drawRect(skia.Rect.MakeLTRB(DX1 + 4, 1172, DX1 + 140, 1192), fillp(C('#e9f5f1')))
        c.drawRect(skia.Rect.MakeLTRB(DX1 + 4, 1194, DX1 + 140, 1468), fillp(C('#b4d8ce')))
        c.drawRect(skia.Rect.MakeLTRB(DX1 + 4, 1472, DX1 + 140, 1500), fillp(C('#f6f1e6')))
        c.drawRect(skia.Rect.MakeLTRB(DX0, DY0, DX1, DY1), strokep(14, C('#b07d4b')))
    # porch, guy, then the door slab swinging open (hinge on the right)
    if u > 0.0:
        doorway_frame(c)
        shadow_ellipse(c, GX, GY, 220)
        place_char(c, guy, guy_state(t), GX, GY, GS, -1)
        pizza_box(c, t)
    lx = DX0 + (DX1 - DX0) * u
    rx = DX1 + 120 * u
    door = skia.Path(); door.moveTo(lx, DY0); door.lineTo(rx, DY0 + 40 * u); door.lineTo(rx, DY1 + 20 * u); door.lineTo(lx, DY1); door.close()
    c.drawPath(door, fillp(C('#c48c55'))); c.drawPath(door, strokep(5))
    if u < 0.6:
        kx = lx + 40 + 30 * u
        c.drawCircle(kx, (DY0 + DY1) / 2 + 30, 11, fillp(C('#f2c230'))); c.drawCircle(kx, (DY0 + DY1) / 2 + 30, 11, strokep(4))
    if t < T_OPEN and t >= T_BELL - 0.2:                               # doorbell glow
        g = pulse(t, T_BELL, 0.5)
        c.drawCircle(DX0 - 40, 1000, 16, fillp(C('#ffe066'))); c.drawCircle(DX0 - 40, 1000, 16, strokep(4))
        if g > 0: c.drawCircle(DX0 - 40, 1000, 16 + 26 * g, strokep(4, C('#ffe066', g)))


def shadow_ellipse(c, x, y, w):
    p = skia.Paint(AntiAlias=True); p.setColor4f(skia.Color4f(0.05, 0.05, 0.1, 0.25)); p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 6))
    c.drawOval(skia.Rect.MakeLTRB(x - w / 2, y - 14, x + w / 2, y + 14), p)


# ------------------------------------------------------------------ food bubbles (screen space)
def pizza_icon(c, s):
    sl = skia.Path(); sl.moveTo(-70, -60); sl.quadTo(0, -95, 70, -60); sl.lineTo(0, 80); sl.close()
    c.drawPath(sl, fillp(C('#ffc93c'))); c.drawPath(sl, strokep(7))
    cr = skia.Path(); cr.moveTo(-74, -62); cr.quadTo(0, -100, 74, -62); c.drawPath(cr, strokep(20, C('#c97a2b'))); c.drawPath(cr, strokep(5))
    for (x, y) in ((-25, -30), (20, -20), (0, 20)):
        c.drawCircle(x, y, 13, fillp(C('#d93a2f'))); c.drawCircle(x, y, 13, strokep(4))


def burger_icon(c, s):
    top = skia.Path(); top.moveTo(-80, -5); top.cubicTo(-80, -85, 80, -85, 80, -5); top.close()
    c.drawPath(top, fillp(C('#e3a24a'))); c.drawPath(top, strokep(7))
    for (x, y) in ((-30, -45), (5, -55), (35, -38)): c.drawOval(skia.Rect.MakeLTRB(x - 6, y - 3, x + 6, y + 3), fillp(WHITE))
    lt = skia.Path(); lt.moveTo(-88, 5)
    for k in range(9): lt.lineTo(-88 + 22 * k, 5 + (12 if k % 2 else -2))
    c.drawPath(lt, strokep(14, C('#5cbf4a')))
    c.drawRoundRect(skia.Rect.MakeLTRB(-84, 14, 84, 40), 12, 12, fillp(C('#6b3a1f'))); c.drawRoundRect(skia.Rect.MakeLTRB(-84, 14, 84, 40), 12, 12, strokep(6))
    c.drawRoundRect(skia.Rect.MakeLTRB(-80, 44, 80, 72), 14, 14, fillp(C('#e3a24a'))); c.drawRoundRect(skia.Rect.MakeLTRB(-80, 44, 80, 72), 14, 14, strokep(6))


def food_bubbles(c, t):
    for t0, t_no, t1, icon in ((START['M2'], START['L2'], C_M3, pizza_icon), (START['M3'], START['L3'], C_M4 + 0.15, burger_icon)):
        if not (t0 - 0.02 <= t < t1): continue
        age = t - t0
        s = pop_scale(age) * (1.0 if t < t1 - 0.1 else max(0.0, (t1 - t) / 0.1))
        x, y = 540, 470 + 6 * math.sin(t * 6)
        c.save(); c.translate(x, y); c.scale(1.25 * s, 1.25 * s)
        bub = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-120, -115, 120, 115), 60, 60)
        sh = skia.Paint(AntiAlias=True); sh.setColor4f(skia.Color4f(0, 0, 0, 0.25)); sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 10))
        c.save(); c.translate(6, 10); c.drawRRect(bub, sh); c.restore()
        c.drawRRect(bub, fillp(WHITE)); c.drawRRect(bub, strokep(8))
        icon(c, 1.0)
        if t >= t_no:                                                  # big red X stamp
            k = ease(min(1.0, (t - t_no) / 0.1), 'back')
            c.save(); c.scale(1.5 - 0.5 * k, 1.5 - 0.5 * k)
            for a in (45, -45):
                c.save(); c.rotate(a); c.drawRoundRect(skia.Rect.MakeLTRB(-130, -16, 130, 16), 12, 12, fillp(C('#ff2d3b', k))); c.drawRoundRect(skia.Rect.MakeLTRB(-130, -16, 130, 16), 12, 12, strokep(6, C('#111111', k))); c.restore()
            c.restore()
        c.restore()


# ------------------------------------------------------------------ overlays
def hook(c, t, text, t0=0.0, t1=2.4):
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


def crickets_txt(c, t):
    if not (START['M4'] + 0.5 <= t < T_BELL): return
    a = t - START['M4'] - 0.5
    f = skia.Font(TF, 46); txt = '*cricket noises*'
    tw = f.measureText(txt)
    al = min(1.0, a / 0.15)
    c.save(); c.translate(W / 2, 1830); c.rotate(2 * math.sin(t * 5))
    blob = skia.TextBlob.MakeFromString(txt, f)
    c.drawTextBlob(blob, -tw / 2, 0, strokep(9, C('#111111', al), join='round')); c.drawTextBlob(blob, -tw / 2, 0, fillp(C('#cfe9ff', al)))
    c.restore()


def end_card(c, t):
    if t < T_CARD: return
    a = t - T_CARD
    k = ease(min(1.0, a / 0.25), 'out')
    p = skia.Paint(AntiAlias=True); p.setColor4f(skia.Color4f(0.05, 0.04, 0.1, 0.72 * k)); c.drawRect(skia.Rect.MakeWH(W, H), p)
    s = ease(min(1.0, a / 0.3), 'back')
    for i, (txt, size, col, y) in enumerate((('Send this to the one', 70, WHITE, 760), ('who says', 70, WHITE, 850),
                                              ('"I\'m fine" 💀'.replace(' 💀', ''), 120, C('#ffd54a'), 1000))):
        f = skia.Font(TF, size); tw = f.measureText(txt)
        c.save(); c.translate(W / 2, y); c.scale(s, s)
        blob = skia.TextBlob.MakeFromString(txt, f)
        c.drawTextBlob(blob, -tw / 2, 0, strokep(size * 0.17, INK, join='round')); c.drawTextBlob(blob, -tw / 2, 0, fillp(col))
        c.restore()
    if a > 0.45:
        b = a - 0.45
        f = skia.Font(TF, 50); txt = 'FOLLOW for tomorrow\'s twist'
        tw = f.measureText(txt); sc = ease(min(1.0, b / 0.25), 'back')
        c.save(); c.translate(W / 2, 1250); c.scale(sc, sc)
        r = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-tw / 2 - 40, -62, tw / 2 + 40, 26), 40, 40)
        c.drawRRect(r, fillp(C('#ff2d4b'))); c.drawRRect(r, strokep(7))
        blob = skia.TextBlob.MakeFromString(txt, f); c.drawTextBlob(blob, -tw / 2, 0, fillp(WHITE))
        c.restore()


def place_char(c, char, st, x, y, s, facing=1):
    c.save(); c.translate(x, y); c.scale(s * facing, s); c.translate(-char.GROUND[0], -char.GROUND[1])
    char.draw(c, st, None, None); c.restore()


def grade_fx(c, t):
    dark = 0.0; red = 0.0; flash = 0.0; focus = (540, 900)
    if C_M4 <= t < T_BELL: dark = 0.25 * min(1.0, (t - C_M4) / 0.6)
    if C_BACK <= t < T_FREEZE: dark = 0.18
    if t >= T_FREEZE:
        a = t - T_FREEZE
        flash = max(0.0, 1 - a / 0.10); red = 0.5 * min(1.0, a / 0.2); dark = 0.3
    if T_BELL <= t < T_BELL + 0.08: flash = 0.25 * (1 - (t - T_BELL) / 0.08)
    grade(c, t, dark, focus, red, flash)


def warm_grade(c):
    """Series look: warm evening living room (soft amber overlay + gentle top-left light)."""
    p = skia.Paint(AntiAlias=True); p.setColor4f(skia.Color4f(1.0, 0.72, 0.42, 0.10)); p.setBlendMode(skia.BlendMode.kMultiply)
    c.drawRect(skia.Rect.MakeWH(W, H), p)
    q = skia.Paint(AntiAlias=True)
    q.setShader(skia.GradientShader.MakeRadial((260, 300), 1300, [skia.Color4f(1, 0.95, 0.8, 0.14).toColor(), skia.Color4f(1, 0.95, 0.8, 0.0).toColor()]))
    c.drawRect(skia.Rect.MakeWH(W, H), q)


# ------------------------------------------------------------------ frame
def draw_frame(c, t):
    tt = min(t, T_FREEZE)                                               # the picture freezes, the camera keeps zooming
    sh = shot(t)
    cx, cy, h, sx, sy = camera(t)
    z = H / h
    c.save(); c.translate(W / 2 + sx, H / 2 + sy); c.scale(z, z); c.translate(-cx, -cy)
    draw_room(c)
    front_door(c, tt)
    couch_back(c)
    couch_front(c)
    place_char(c, linda, linda_state(tt), LX, LY, LS, 1)
    linda_phone(c, tt)
    place_char(c, mike, mike_state(tt), MX, mike_y(tt), MS, -1)
    if tt >= C_BACK:                                                    # Linda's sweat
        a = tt - C_BACK
        for k, (dx, dy, s0) in enumerate(((-150, -330, 0.9), (-170, -250, 0.7), (60, -360, 0.6))):
            u = ((a * 0.9 + k * 0.37) % 1.0)
            sweat_drop(c, LX + dx * LS, LY - 700 * LS + dy * LS * 0.2 + 120 * u, s0 * 1.2)
    c.restore()
    warm_grade(c)
    grade_fx(c, t)
    vignette(c, 0.22)
    food_bubbles(c, tt)
    hook(c, t, 'WAIT FOR THE DOORBELL')
    crickets_txt(c, t)
    if t < T_FREEZE:
        captions(c, t, groups, y=1560)
    end_card(c, t)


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
R = np.random.default_rng(14)
SR = 48000


def _n(x): return (x / (np.sqrt(np.mean(x[np.abs(x) > np.abs(x).max() * 0.05] ** 2)) + 1e-9)).astype(np.float32)


def doorbell():
    n = int(1.3 * SR); tt = np.arange(n) / SR; x = np.zeros(n)
    for t0, f in ((0.0, 659.3), (0.42, 523.3)):
        i0 = int(t0 * SR); d = tt[:n - i0]
        x[i0:] += (np.sin(2 * np.pi * f * d) + 0.35 * np.sin(2 * np.pi * 2 * f * d) + 0.12 * np.sin(2 * np.pi * 3.01 * f * d)) * np.exp(-d / 0.45)
    return _n(x), 0.0


def buzzer():
    n = int(0.38 * SR); tt = np.arange(n) / SR
    x = np.sign(np.sin(2 * np.pi * 118 * tt)) * 0.6 + np.sign(np.sin(2 * np.pi * 236.5 * tt)) * 0.25
    env = np.clip(tt / 0.01, 0, 1) * np.clip((0.38 - tt) / 0.04, 0, 1)
    return _n(np.tanh(x * env * 1.4)), 0.0


def couch_thump():
    n = int(0.5 * SR); tt = np.arange(n) / SR
    body = np.sin(2 * np.pi * np.cumsum(70 * np.exp(-tt / 0.06) + 45) / SR) * np.exp(-tt / 0.12)
    nz = R.standard_normal(n) * np.exp(-tt / 0.03); k = np.exp(-np.arange(60) / 14.0); nz = np.convolve(nz, k / k.sum(), 'same')
    springs = sum(np.sin(2 * np.pi * f * tt) * np.exp(-tt / 0.15) * 0.06 for f in (410, 655, 980))
    return _n(body + nz * 0.8 + springs), 0.0


def door_open():
    n = int(0.6 * SR); tt = np.arange(n) / SR
    creak = np.sin(2 * np.pi * np.cumsum(220 + 90 * np.sin(2 * np.pi * 6 * tt)) / SR) * np.exp(-tt / 0.25) * 0.5
    latch = R.standard_normal(n) * np.exp(-tt / 0.008)
    return _n(creak + latch * 0.7), 0.0


S.SOUNDS.update(doorbell=doorbell, buzzer=buzzer, couch=couch_thump, door_open=door_open)


def sound(out_wav):
    voices = [(START[l], f'{VDIR}/{l}.wav') for l in START]
    ev = [(T_FLOP + 0.12, 'couch', -6, 0.2), (0.0, 'whoosh', -16, 0.2),
          (START['M2'] - 0.02, 'pop', -10, 0), (START['L2'] + 0.02, 'buzzer', -13, 0),
          (START['M3'] - 0.02, 'pop', -10, 0), (START['L3'] + 0.02, 'buzzer', -12, 0),
          (START['M4'] + 0.45, 'crickets', -14, 0),
          (T_BELL, 'doorbell', -6, 0.5), (C_DOOR, 'whoosh', -10, 0.5), (T_OPEN, 'door_open', -10, 0.6),
          (T_SAUS + 0.05, 'twinkle', -16, 0.5), (C_BACK, 'whoosh', -10, -0.3),
          (T_YOUR, 'vine_boom', -9, 0), (T_FREEZE - 0.02, 'scratch', -6, 0), (T_FREEZE + 0.05, 'vine_boom', -6, 0),
          (T_CARD, 'swish', -12, 0), (T_CARD + 0.45, 'pop', -12, 0)]
    comedy = S.music_bed('comedy', T_BELL - 0.02, 112, seed=41)
    groove = S.music_bed('comedy', T_FREEZE - C_DOOR, 112, seed=42)
    beds = [(0.0, START['M4'] + 0.2, comedy, -21, 0.05, 0.25), (C_DOOR + 0.2, T_FREEZE - 0.05, groove, -22, 0.2, 0.1)]
    return S.mix(DUR, voices, ev, beds, out_wav)


if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'times'
    if what == 'times':
        print({k: round(v, 2) for k, v in dict(DUR=DUR, L1=C_L1, M2=C_M2, L2=C_L2, M3=C_M3, L3=C_L3, M4=C_M4, BELL=T_BELL, DOOR=C_DOOR,
                                                  OPEN=T_OPEN, SAUS=T_SAUS, BACK=C_BACK, L4=C_L4, YOUR=T_YOUR, FREEZE=T_FREEZE, CARD=T_CARD).items()})
    elif what == 'sound':
        print(sound(sys.argv[2]))
