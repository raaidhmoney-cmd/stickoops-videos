"""Episode 5 (Mike & Linda #2): "I'M FINE".
Linda angrily stabs her phone. Mike: 'Babe, are you okay?' Linda (ice cold): 'I'm fine.' 'Are you sure?' 'I said I'm fine.' (steam)
Mike peeks at her phone: she's searching 'how to look sad at a funeral'. Mike (whisper): 'Whose funeral?'
Linda, suddenly sweet: 'I made your favorite dinner, honey.' -> thunder, Mike gulps -> freeze -> end card."""
import json, math, sys, os, numpy as np, skia, cv2
from anim_lib import *
from chars4 import Mike, Linda
from scene4 import couch_back, couch_front
from scene import draw_room
import sound_lib as S
import ep04 as E4                       # shared series pieces: hook banner, end card, warm grade, sounds, whip blur maths

VDIR = 'ep5/voice'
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


e = say('M1', 0.12)
C_L1 = e + 0.02
e = say('L1', C_L1 + 0.04)
C_M2 = e + 0.05
e = say('M2', C_M2 + 0.03)
C_L2 = e + 0.02
e = say('L2', C_L2 + 0.04)
T_STEAM = START['L2'] + wt_in('L2', 'fine')
C_PEEK = e + 0.25                      # Mike's eyes slide to her phone
C_PHONE = C_PEEK + 0.45                # insert: the search bar
T_TYPE0 = C_PHONE + 0.15
T_TYPE1 = T_TYPE0 + 1.35
T_DUN = T_TYPE1 + 0.12
C_M3 = T_DUN + 0.75
e = say('M3', C_M3 + 0.12)
C_L3 = e + 0.18                        # Linda turns: suddenly sweet
T_TURN = C_L3 + 0.02
e = say('L3', C_L3 + 0.40)
T_HONEY = START['L3'] + wt_in('L3', 'honey')
T_THUNDER = T_HONEY + 0.05
C_GULP = e + 0.15
T_GULP = C_GULP + 0.20
T_FREEZE = T_GULP + 0.45
E4.T_CARD = T_CARD = T_FREEZE + 0.70
DUR = round(T_CARD + 1.25, 2)
FPS = 30
W, H = 1080, 1920

mike, linda = Mike(), Linda()
LX, LY, LS = 300, 1662, 0.62
MX, MY, MS = 792, 1662, 0.64
SEARCH = 'how to look sad at a funeral'

mouths = Mouths([(LINES[l]['who'], START[l], f'{VDIR}/{l}.wav') for l in START])
groups = []
for l in START:
    for g in LINES[l]['groups']:
        groups.append(dict(words=g['words'], keys=g['keys'], t0=START[l] + g['t0'], t1=START[l] + g['t1']))
groups.sort(key=lambda g: g['t0'])


def wp(pt, X, Y, Sc, F=1):
    return (X + (pt[0] - 501.0) * Sc * F, Y + (pt[1] - 1372.0) * Sc)


# ------------------------------------------------------------------ camera
TWO = (560, 1120, 1420)
L_CU = (390, 1110, 900)
M_CU = (735, 1090, 880)
cam = Tr((575, 1110, 1300))
cam.to(0.0, TWO, C_L1 - 0.02, 'out')
for c0, c1, tgt, push in ((C_L1, C_M2, L_CU, 0.9), (C_M2, C_L2, M_CU, 0.9), (C_L2, C_PEEK, L_CU, 0.8)):
    cam.to(c0, tgt, 0.0)
    cam.to(c0 + 0.01, (tgt[0], tgt[1], tgt[2] * push), max(0.05, c1 - c0 - 0.02), 'io')
cam.to(C_PEEK, (700, 1080, 820), 0.0)                       # Mike CU, eyes slide down-left
cam.to(C_PEEK + 0.01, (700, 1075, 760), C_PHONE - C_PEEK - 0.02, 'io')
cam.to(C_M3, (745, 1120, 780), 0.0)
cam.to(C_M3 + 0.01, (745, 1110, 680), C_L3 - C_M3 - 0.02, 'io')
cam.to(C_L3, (390, 1100, 900), 0.0)
cam.to(C_L3 + 0.01, (390, 1085, 720), C_GULP - C_L3 - 0.02, 'io')
cam.to(C_GULP, (742, 1060, 760), 0.0)
cam.to(C_GULP + 0.01, (742, 1040, 560), DUR - C_GULP - 0.02, 'out')

PUNCH = [(START['M1'] + wt_in('M1', 'okay'), 0.06), (START['L1'], 0.14), (START['M2'], 0.05), (T_STEAM, 0.18),
         (T_DUN, 0.16), (START['M3'] + wt_in('M3', 'funeral'), 0.10), (T_TURN + 0.25, 0.08), (T_HONEY, 0.18), (T_GULP, 0.10), (T_FREEZE, 0.14)]
SHAKES = [(T_STEAM, 9, 0.3), (T_DUN, 8, 0.3), (T_THUNDER, 18, 0.55), (T_FREEZE, 10, 0.35)]
WHIPS = []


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
    if C_M3 <= t < C_L3:                                     # Mike trembling
        sx += 2.5 * math.sin(t * 60)
    return cx, cy, h / p, sx, sy


def blink(t, times, d=0.16):
    for b in times:
        if b <= t < b + d: return math.sin(math.pi * (t - b) / d)
    return 0.0


def shot(t):
    if C_PHONE <= t < C_M3: return 'phone'
    if t >= T_FREEZE: return 'freeze'
    return 'room'


# ------------------------------------------------------------------ Linda
L_STAB_A = ((680, 960), (760, 980)); L_STAB_B = ((680, 960), (740, 1010))
L_CROSS_F = ((660, 930), (430, 900)); L_LAP_B = ((392, 960), (440, 1070))
L_SWEET = ((700, 900), (790, 790))
l_armf = Tr(L_STAB_A).to(C_L3 + 0.1, L_SWEET, 0.25, 'back')
L_BLINKS = [START['M2'] + 0.2]


def linda_state(t):
    m = mouths.at('linda', t)
    talking = m > 0.05
    st = dict(lid_up=-14, lid_down=22, look=(6, 14), blink=blink(t, L_BLINKS), brow_up=-4, brow_tilt=26, mouth=m * 0.85,
              mouth_depth=26, tilt=0.8 * math.sin(t * 1.3) + (1.8 * math.sin(t * 8.0) * m if talking else 0), head_dy=1.2 * math.sin(t * 2.0))
    if START['L1'] - 0.05 <= t < C_M2 or C_L2 <= t < C_PEEK:          # glaring at Mike
        st.update(look=(24, -2), lid_up=-10, lid_down=30, brow_tilt=32)
    if T_STEAM <= t < C_PEEK:
        st.update(tilt=4 * math.sin((t - T_STEAM) * 40) * math.exp(-(t - T_STEAM) * 4))
    if t >= T_TURN:                                                    # suddenly sweet: closed happy eyes, big smile
        a = t - T_TURN
        k = ease(min(1.0, a / 0.3), 'out')
        st.update(lid_up=-40 * k - 10 * (1 - k), lid_down=60 * k + 22 * (1 - k), brow_up=22 * k, brow_tilt=-14 * k, look=(22, -6),
                  mouth=max(m, 0.45 * k), mouth_depth=60, tilt=-7 * k + 2 * math.sin(t * 3))
    ef, hf = l_armf.at(t)
    if t < C_L3 + 0.1:                                                  # stabbing the phone
        u = 0.5 + 0.5 * math.sin(t * 16)
        hf = (hf[0] - 10 * u, hf[1] + 30 * u)
    st['arms'] = {'b': dict(elbow=L_LAP_B[0], hand=L_LAP_B[1], hand_shape='mitt', thumb=-1),
                  'f': dict(elbow=ef, hand=hf, hand_shape='point' if t < C_L3 else 'open', thumb=-1)}
    return st


def linda_phone(c, t):
    if t >= C_L3 + 0.1: return
    x, y = wp((760, 1000), LX, LY, LS, 1)
    c.save(); c.translate(x - 8, y + 18); c.rotate(-12); c.scale(0.55, 0.55)
    body = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-70, -125, 70, 125), 22, 22)
    c.drawRRect(body, fillp(C('#2b2d38'))); c.drawRRect(body, strokep(7))
    c.drawRect(skia.Rect.MakeLTRB(-58, -108, 58, 108), fillp(C('#f4f6fb')))
    c.drawRoundRect(skia.Rect.MakeLTRB(-48, -96, 48, -70), 12, 12, strokep(4, C('#9aa3b5')))
    c.restore()


def steam(c, t):
    a = t - T_STEAM
    if a < 0 or t >= C_PEEK + 0.2: return
    for side in (-1, 1):
        x0, y0 = wp((505 + side * 300, 420), LX, LY, LS, 1)
        for k in range(3):
            u = ((a * 1.6 + k * 0.33) % 1.0)
            puff(c, x0 + side * 40 * u, y0 - 160 * u, 26 + 30 * u, alpha=1 - u)


def frost(c, t):
    """'I'm fine.' is ice cold: frost creeps in from the frame edges."""
    if not (START['L1'] <= t < C_M2 + 0.1): return
    a = min(1.0, (t - START['L1']) / 0.25)
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial((W / 2, H / 2), 1100, [skia.Color4f(0.7, 0.9, 1, 0).toColor(), skia.Color4f(0.75, 0.92, 1, 0.55 * a).toColor()], [0.55, 1.0]))
    c.drawRect(skia.Rect.MakeWH(W, H), p)
    rng = np.random.default_rng(5)
    for i in range(14):
        side = i % 4
        x = (rng.random() * W) if side < 2 else (0 if side == 2 else W)
        y = (0 if side == 0 else H) if side < 2 else rng.random() * H
        r = (60 + 60 * rng.random()) * a
        for k in range(6):
            ang = k * math.pi / 3
            c.drawLine(x, y, x + r * math.cos(ang), y + r * math.sin(ang), strokep(5, C('#ffffff', 0.85 * a)))


# ------------------------------------------------------------------ Mike
M_IDLE_B = ((392, 950), (420, 1070)); M_IDLE_F = ((612, 950), (600, 1070))
M_REACH_F = ((660, 900), (760, 860))                # careful hand towards her shoulder
M_HANDS_UP_F = ((690, 860), (780, 700)); M_HANDS_UP_B = ((320, 860), (230, 700))
m_armf = Tr(M_REACH_F).to(START['L1'], M_IDLE_F, 0.15, 'snap').to(T_STEAM, M_HANDS_UP_F, 0.15, 'back').to(C_PEEK, M_IDLE_F, 0.3, 'io') \
    .to(T_TURN + 0.3, M_HANDS_UP_F, 0.2, 'back')
m_armb = Tr(M_IDLE_B).to(T_STEAM, M_HANDS_UP_B, 0.15, 'back').to(C_PEEK, M_IDLE_B, 0.3, 'io').to(T_TURN + 0.3, M_HANDS_UP_B, 0.2, 'back')
M_BLINKS = [START['M1'] + 1.0, C_PEEK + 0.05]


def mike_state(t):
    m = mouths.at('mike', t)
    talking = m > 0.05
    st = dict(lid_up=6, lid_down=4, look=(20, 2), blink=blink(t, M_BLINKS), brow_up=14, brow_tilt=-10, mouth=m * 0.85,
              mouth_depth=34, tilt=1.2 * math.sin(t * 1.1) + (1.8 * math.sin(t * 7.0) * m if talking else 0),
              head_dy=1.4 * math.sin(t * 1.7 + 1))
    if START['L1'] <= t < C_M2:                                       # flinch at the cold
        st.update(lid_up=30, lid_down=20, brow_up=24, tilt=-4 * math.exp(-(t - START['L1']) / 0.2))
    if T_STEAM <= t < C_PEEK:
        st.update(lid_up=40, lid_down=30, brow_up=30, brow_tilt=-14, tilt=-6 * math.exp(-(t - T_STEAM) / 0.2))
    if C_PEEK <= t < C_M3:                                            # eyes slide down to her phone
        a = min(1.0, (t - C_PEEK) / 0.25)
        st.update(lid_up=-6, lid_down=10, look=(20 + 6 * a, 2 + 22 * a), brow_up=4, brow_tilt=8 * a)
    if C_M3 <= t:                                                     # terrified
        st.update(lid_up=70, lid_down=60, pupil_r=5.5, brow_up=30, brow_tilt=-16, look=(22, 0), mouth=max(0.22, m * 0.9), mouth_shape='O', o_at=(612, 742))
    if t >= T_GULP - 0.1:
        b = t - T_GULP
        st.update(look=(0, 0), lid_up=88, lid_down=78, pupil_r=5.0, mouth=0.3, mouth_shape='O', o_at=(612, 742),
                  head_dy=-12 * pulse(t, T_GULP, 0.3))
    ef, hf = m_armf.at(t); eb, hb = m_armb.at(t)
    st['arms'] = {'b': dict(elbow=eb, hand=hb, hand_shape='open' if hb[1] < 800 else 'mitt', thumb=-1),
                  'f': dict(elbow=ef, hand=hf, hand_shape='open' if hf[1] < 800 else 'mitt', thumb=-1)}
    return st


def gulp_fx(c, t):
    a = t - T_GULP
    if a < 0 or t >= T_CARD: return
    x, y = wp((560, 760), MX, MY, MS, -1)
    k = min(1.0, a / 0.12)
    f = skia.Font(TF, 64)
    c.save(); c.translate(x - 170, y - 250); c.rotate(-8); c.scale(k, k)
    blob = skia.TextBlob.MakeFromString('*gulp*', f)
    c.drawTextBlob(blob, 0, 0, strokep(11, INK, join='round')); c.drawTextBlob(blob, 0, 0, fillp(WHITE))
    c.restore()
    for i, (dx, dy) in enumerate(((-260, -380), (210, -420), (-300, -250))):
        u = ((a * 1.2 + i * 0.3) % 1.0)
        sweat_drop(c, MX + dx * MS, MY - 700 * MS + dy * 0.3 + 100 * u, 1.0)


# ------------------------------------------------------------------ the phone insert
def phone_insert(c, t):
    a = (t - C_PHONE) / (C_M3 - C_PHONE)
    c.drawRect(skia.Rect.MakeWH(W, H), fillp(C('#c0563f')))
    for k in range(14):
        c.drawLine(-50, 150 * k, W + 50, 150 * k + 60, strokep(5, C('#ad4a35')))
    s = 1.0 + 0.10 * ease(min(1.0, a), 'io')
    c.save(); c.translate(W / 2, H / 2 + 40); c.scale(s, s); c.rotate(-3)
    body = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-480, -800, 480, 800), 70, 70)
    sh = skia.Paint(AntiAlias=True); sh.setColor4f(skia.Color4f(0, 0, 0, 0.35)); sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 22))
    c.save(); c.translate(20, 30); c.drawRRect(body, sh); c.restore()
    c.drawRRect(body, fillp(C('#22242e'))); c.drawRRect(body, strokep(10))
    scr = skia.Rect.MakeLTRB(-440, -740, 440, 740)
    c.drawRect(scr, fillp(C('#f6f7fb')))
    c.drawRoundRect(skia.Rect.MakeLTRB(-70, -775, 70, -752), 11, 11, fillp(C('#111111')))
    # search bar
    bar = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-420, -540, 420, -400), 70, 70)
    c.drawRRect(bar, fillp(WHITE)); c.drawRRect(bar, strokep(6, C('#9aa3b5')))
    c.drawCircle(-362, -478, 24, strokep(7, C('#6b7280'))); c.drawLine(-345, -461, -322, -438, strokep(8, C('#6b7280')))
    n = int(len(SEARCH) * max(0.0, min(1.0, (t - T_TYPE0) / (T_TYPE1 - T_TYPE0))))
    txt = SEARCH[:n]
    f = skia.Font(TF, 46)
    c.drawString(txt, -300, -454, f, fillp(C('#1f2430')))
    if int(t * 4) % 2 == 0 or n < len(SEARCH):
        cx_ = -300 + f.measureText(txt) + 4
        c.drawLine(cx_, -500, cx_, -428, strokep(4, C('#1f6feb')))
    # previous searches
    prev = ['how to stay calm', 'is it normal to be this angry', 'how long can a man live on pizza']
    for i, ptxt in enumerate(prev):
        y = -250 + i * 120
        c.drawCircle(-370, y - 14, 22, strokep(5, C('#9aa3b5'))); c.drawLine(-370, y - 14, -370, y - 28, strokep(4, C('#9aa3b5'))); c.drawLine(-370, y - 14, -358, y - 7, strokep(4, C('#9aa3b5')))
        c.drawString(ptxt, -320, y, skia.Font(TF, 34), fillp(C('#6b7280')))
    c.restore()
    if t >= T_DUN:                                                     # red ring around the search
        b = t - T_DUN
        r = ease(min(1.0, b / 0.18), 'back')
        c.save(); c.translate(W / 2 - 20, H / 2 + 40 - 470); c.rotate(-3); c.scale(r, r)
        c.drawOval(skia.Rect.MakeLTRB(-500, -110, 500, 110), strokep(14, C('#ff2d4b')))
        c.restore()


# ------------------------------------------------------------------ frame
def lightning_fx(c, t):
    if t < T_THUNDER or t > T_THUNDER + 0.6: return
    a = t - T_THUNDER
    f = max(0.0, 1 - a / 0.12) + 0.7 * pulse(t, T_THUNDER + 0.22, 0.12)
    p = skia.Paint(AntiAlias=True); p.setColor4f(skia.Color4f(0.85, 0.9, 1.0, min(0.85, f))); c.drawRect(skia.Rect.MakeWH(W, H), p)


def grade_fx(c, t):
    dark = 0.0; red = 0.0; flash = 0.0; focus = (540, 900)
    if C_PEEK <= t < C_PHONE: dark = 0.2
    if C_M3 <= t < C_L3: dark = 0.35; focus = (560, 860)
    if C_L3 <= t: dark = 0.42; red = 0.25 * min(1.0, (t - C_L3) / 0.5); focus = (560, 860)
    if t >= T_FREEZE:
        a = t - T_FREEZE
        flash = max(0.0, 1 - a / 0.10); red = 0.5
    grade(c, t, dark, focus, red, flash)


def place_char(c, char, st, x, y, s, facing=1):
    c.save(); c.translate(x, y); c.scale(s * facing, s); c.translate(-char.GROUND[0], -char.GROUND[1])
    char.draw(c, st, None, None); c.restore()


def draw_frame(c, t):
    tt = min(t, T_FREEZE)
    if shot(t) == 'phone':
        phone_insert(c, t)
        grade(c, t, 0.15, (540, 600), 0.6 * pulse(t, T_DUN, 0.7), 0.0)
        vignette(c, 0.3)
        return
    cx, cy, h, sx, sy = camera(t)
    z = H / h
    c.save(); c.translate(W / 2 + sx, H / 2 + sy); c.scale(z, z); c.translate(-cx, -cy)
    draw_room(c)
    couch_back(c)
    couch_front(c)
    place_char(c, linda, linda_state(tt), LX, LY, LS, 1)
    linda_phone(c, tt)
    place_char(c, mike, mike_state(tt), MX, MY, MS, -1)
    steam(c, tt)
    gulp_fx(c, tt)
    c.restore()
    E4.warm_grade(c)
    grade_fx(c, t)
    lightning_fx(c, t)
    frost(c, t)
    vignette(c, 0.22)
    E4.hook(c, t, 'SHE SAID "I\'M FINE"', 0.0, 2.3)
    if t < T_FREEZE:
        captions(c, t, groups, y=1560)
    E4.end_card(c, t)


def whip_blur(img, t):
    return img


# ------------------------------------------------------------------ sound
R = np.random.default_rng(15)
SR = 48000


def _n(x): return (x / (np.sqrt(np.mean(x[np.abs(x) > np.abs(x).max() * 0.05] ** 2)) + 1e-9)).astype(np.float32)


def key_click():
    n = int(0.05 * SR); tt = np.arange(n) / SR
    x = R.standard_normal(n) * np.exp(-tt / 0.004) + np.sin(2 * np.pi * 3200 * tt) * np.exp(-tt / 0.006) * 0.4
    return _n(x), 0.0


def ice():
    n = int(0.7 * SR); tt = np.arange(n) / SR
    x = sum(np.sin(2 * np.pi * f * tt) * np.exp(-tt / d) for f, d in ((2637, 0.3), (3520, 0.22), (4186, 0.18), (5274, 0.12)))
    crk = R.standard_normal(n) * np.exp(-tt / 0.02) * 0.6
    return _n(x * 0.5 + crk), 0.0


def steam_hiss():
    n = int(0.9 * SR); tt = np.arange(n) / SR
    nz = R.standard_normal(n); hp = nz - np.convolve(nz, np.ones(8) / 8, 'same')
    env = np.clip(tt / 0.03, 0, 1) * np.exp(-tt / 0.35)
    whistle = np.sin(2 * np.pi * np.cumsum(1800 + 600 * tt) / SR) * env * 0.4
    return _n(hp * env + whistle), 0.0


S.SOUNDS.update(key=key_click, ice=ice, hiss=steam_hiss, doorbell=E4.doorbell, buzzer=E4.buzzer)


def sound(out_wav):
    voices = [(START[l], f'{VDIR}/{l}.wav') for l in START]
    ev = [(0.0, 'whoosh', -16, 0.0), (START['L1'], 'ice', -12, -0.2), (T_STEAM, 'hiss', -10, -0.3), (T_STEAM + 0.02, 'boing', -18, 0),
          (C_PEEK + 0.05, 'swish', -16, 0.2), (C_PHONE, 'whoosh', -12, 0)]
    for i in range(len(SEARCH)):
        if SEARCH[i] != ' ':
            ev.append((T_TYPE0 + (T_TYPE1 - T_TYPE0) * i / len(SEARCH), 'key', -20 + 3 * (i % 3), 0.1 * ((i % 5) - 2)))
    ev += [(T_DUN, 'dun_dun_dun', -5, 0), (T_TURN + 0.1, 'twinkle', -14, -0.3), (T_THUNDER, 'boom', -6, 0),
           (T_THUNDER + 0.02, 'vine_boom', -10, 0), (T_GULP, 'gulp', -6, 0.2), (T_FREEZE - 0.02, 'scratch', -7, 0),
           (T_CARD, 'swish', -12, 0), (T_CARD + 0.45, 'pop', -12, 0)]
    comedy = S.music_bed('comedy', C_PEEK + 0.2, 112, seed=51)
    susp = S.music_bed('suspense', C_L3 - C_PHONE, 84, seed=52)
    beds = [(0.0, C_PEEK, comedy, -21, 0.05, 0.25), (C_PHONE + 0.05, C_L3, susp, -16, 0.2, 0.1)]
    return S.mix(DUR, voices, ev, beds, out_wav)


if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'times'
    if what == 'times':
        print({k: round(v, 2) for k, v in dict(DUR=DUR, L1=C_L1, M2=C_M2, L2=C_L2, STEAM=T_STEAM, PEEK=C_PEEK, PHONE=C_PHONE, DUN=T_DUN,
                                                  M3=C_M3, L3=C_L3, HONEY=T_HONEY, GULP=T_GULP, FREEZE=T_FREEZE, CARD=T_CARD).items()})
    elif what == 'sound':
        print(sound(sys.argv[2]))
