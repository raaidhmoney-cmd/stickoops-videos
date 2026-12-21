"""Episode 7 (Mike & Linda #4): WHEN SHE SAYS "YOU'LL NEVER FORGET THIS GIFT".
Christmas. Mike bounces on the couch: 'Babe! What did you get me for Christmas?' Linda, smug: 'Something you'll never forget.'
The huge gift box shakes, the bow pops, the divorce lawyer (Ep3) springs out with papers: 'Surprise! Sign here.'
Mike, holding a tiny present: 'I got you socks.' -> freeze -> end card."""
import json, math, sys, numpy as np, skia
from anim_lib import *
from chars4 import Mike, Linda
from chars3 import Lawyer
from scene4 import couch_back, couch_front
from scene import draw_room
import sound_lib as S
import ep04 as E4

VDIR = 'ep7/voice'
LINES = json.load(open(f'{VDIR}/lines.json'))
DUR_OF = {l: LINES[l]['dur'] for l in LINES}


def wt_in(lid, word):
    for w, s, e in LINES[lid]['words']:
        if w.lower().strip('.,!?\'').startswith(word.lower()): return s
    raise KeyError((lid, word))


START, END = {}, {}


def say(lid, t):
    START[lid] = t; END[lid] = t + DUR_OF[lid]; return END[lid]


e = say('M1', 0.10)
C_L1 = e + 0.03
e = say('L1', C_L1 + 0.05)
T_SHAKE = e + 0.05
C_BOX = T_SHAKE
T_POP = T_SHAKE + 0.75
e = say('W1', T_POP + 0.25)
T_SIGN = START['W1'] + wt_in('W1', 'sign')
C_M2 = e + 0.25
T_SOCKS = C_M2 + 0.15
e = say('M2', C_M2 + 0.45)
T_FREEZE = e + 0.25
E4.T_CARD = T_CARD = T_FREEZE + 0.70
DUR = round(T_CARD + 1.25, 2)
FPS = 30
W, H = 1080, 1920

mike, linda, lawyer = Mike(), Linda(), Lawyer()
LX, LY, LS = 300, 1662, 0.62
MX, MY, MS = 792, 1662, 0.64
BX, BY = 548, 1905                      # gift box: bottom centre (foreground, in front of the couch)
WX, WY, WS = 548, 1820, 0.56            # the lawyer inside the box

mouths = Mouths([(LINES[l]['who'], START[l], f'{VDIR}/{l}.wav') for l in START])
groups = []
for l in START:
    for g in LINES[l]['groups']:
        groups.append(dict(words=g['words'], keys=g['keys'], t0=START[l] + g['t0'], t1=START[l] + g['t1']))
groups.sort(key=lambda g: g['t0'])


def wp(pt, X, Y, Sc, F=1):
    return (X + (pt[0] - 501.0) * Sc * F, Y + (pt[1] - 1372.0) * Sc)


cam = Tr((560, 1180, 1450))
cam.to(0.0, (560, 1170, 1380), C_L1 - 0.02, 'out')
cam.to(C_L1, (390, 1105, 900), 0.0)
cam.to(C_L1 + 0.01, (390, 1095, 780), C_BOX - C_L1 - 0.02, 'io')
cam.to(C_BOX, (548, 1400, 1250), 0.0)
cam.to(C_BOX + 0.01, (548, 1380, 1150), T_POP - C_BOX - 0.02, 'io')
cam.to(T_POP, (548, 1260, 1400), 0.18, 'out')
cam.to(T_POP + 0.2, (548, 1250, 1300), C_M2 - T_POP - 0.22, 'io')
cam.to(C_M2, (745, 1150, 860), 0.0)
cam.to(C_M2 + 0.01, (745, 1130, 640), DUR - C_M2 - 0.02, 'out')

PUNCH = [(START['M1'] + wt_in('M1', 'christmas'), 0.08), (START['L1'] + wt_in('L1', 'never'), 0.10), (T_POP, 0.20),
         (T_SIGN, 0.14), (START['M2'] + wt_in('M2', 'socks'), 0.16), (T_FREEZE, 0.12)]
SHAKES = [(T_SHAKE, 6, 0.7), (T_POP, 16, 0.45), (T_FREEZE, 8, 0.3)]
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
    return cx, cy, h / p, sx, sy


def blink(t, times, d=0.16):
    for b in times:
        if b <= t < b + d: return math.sin(math.pi * (t - b) / d)
    return 0.0


def linda_state(t):
    m = mouths.at('linda', t)
    st = dict(lid_up=-34, lid_down=44, look=(22, -2), blink=blink(t, [1.2]), brow_up=12, brow_tilt=-10, mouth=0.38 + m * 0.6,
              mouth_depth=56, tilt=-4 + 1.0 * math.sin(t * 1.3), head_dy=1.2 * math.sin(t * 2.0))
    if t >= T_POP:
        st.update(look=(20, 14), lid_up=-20, lid_down=30)
    st['arms'] = {'b': dict(elbow=(392, 960), hand=(440, 1070), hand_shape='mitt', thumb=-1),
                  'f': dict(elbow=(660, 930), hand=(430, 900), hand_shape='mitt', thumb=-1)}
    return st


M_IDLE_B = ((392, 950), (420, 1070)); M_IDLE_F = ((612, 950), (600, 1070))
M_CLAP_F = ((640, 880), (520, 820)); M_CLAP_B = ((380, 880), (500, 820))
M_SOCK_F = ((650, 900), (640, 800))
m_armf = Tr(M_CLAP_F).to(T_SHAKE, M_IDLE_F, 0.2, 'io').to(T_SOCKS, M_SOCK_F, 0.25, 'back')
m_armb = Tr(M_CLAP_B).to(T_SHAKE, M_IDLE_B, 0.2, 'io')


def mike_state(t):
    m = mouths.at('mike', t)
    talking = m > 0.05
    st = dict(lid_up=30, lid_down=10, look=(22, 0), blink=blink(t, [START['L1'] + 0.5]), brow_up=24, brow_tilt=-10, mouth=0.35 + m * 0.65,
              mouth_depth=52, tilt=2 * math.sin(t * 9) if t < C_L1 else 1.0 * math.sin(t * 1.1), head_dy=-10 * abs(math.sin(t * 9)) if t < C_L1 else 0)
    if t >= T_SHAKE:
        st.update(lid_up=10, lid_down=6, look=(-6, 22), brow_up=14, mouth=0.25)
    if t >= T_POP:
        a = t - T_POP
        st.update(lid_up=80, lid_down=70, pupil_r=5.5, brow_up=36, look=(-14, 10), mouth=0.5, mouth_shape='O', o_at=(612, 742),
                  head_dy=-14 * math.exp(-a / 0.2))
    if t >= C_M2:                                                     # defeated
        st.update(lid_up=-28, lid_down=26, pupil_r=7, brow_up=-2, brow_tilt=10, look=(0, 0), mouth=0.12 + m * 0.5, mouth_shape='O', o_at=(612, 742), mouth_depth=20,
                  tilt=-3, head_dy=4)
    ef, hf = m_armf.at(t); eb, hb = m_armb.at(t)
    st['arms'] = {'b': dict(elbow=eb, hand=hb, hand_shape='mitt', thumb=-1), 'f': dict(elbow=ef, hand=hf, hand_shape='mitt', thumb=-1)}
    return st


def socks_gift(c, t):
    if t < T_SOCKS: return
    x, y = wp((640, 800), MX, MY, MS, -1)
    s = pop_scale(t - T_SOCKS) * 0.9
    c.save(); c.translate(x + 60, y + 110); c.scale(s, s)
    c.drawRect(skia.Rect.MakeLTRB(-55, -45, 55, 45), fillp(C('#3fa34d'))); c.drawRect(skia.Rect.MakeLTRB(-55, -45, 55, 45), strokep(6))
    c.drawRect(skia.Rect.MakeLTRB(-10, -45, 10, 45), fillp(C('#ffd54a')))
    c.drawCircle(-14, -52, 14, fillp(C('#ffd54a'))); c.drawCircle(14, -52, 14, fillp(C('#ffd54a')))
    c.restore()


def lawyer_state(t):
    m = mouths.at('lawyer', t)
    st = dict(lid_up=10, lid_down=0, look=(0, 6), blink=0.0, brow_up=20, brow_tilt=-6, mouth=0.45 + m * 0.55, mouth_depth=60,
              tilt=3 * math.sin(t * 6), head_dy=0)
    sign = t >= T_SIGN - 0.1
    st['arms'] = {'b': dict(elbow=(330, 820), hand=(250, 640), hand_shape='open', thumb=-1),
                  'f': dict(elbow=(680, 860) if sign else (680, 820), hand=(760, 900) if sign else (760, 640), hand_shape='mitt' if sign else 'open', thumb=-1)}
    return st


def gift_box(c, t):
    shake = 0.0
    if T_SHAKE <= t < T_POP:
        k = (t - T_SHAKE) / (T_POP - T_SHAKE)
        shake = 6 * k * math.sin(t * 60)
    bw, bh = 560, 360
    c.save(); c.translate(BX, BY); c.rotate(shake)
    if t >= T_POP:                                                     # the lawyer springs up
        a = t - T_POP
        rise = 1.0 - math.exp(-a / 0.08) * math.cos(a * 22)
        c.save(); c.clipRect(skia.Rect.MakeLTRB(-1000, -3000, 1000, -bh + 10))
        place_char(c, lawyer, lawyer_state(t), 0, -bh + 600 - 560 * rise + (WY - BY) * 0, WS, 1)
        if t >= T_SIGN - 0.1:                                          # the divorce papers
            px, py = wp((760, 900), 0, -bh + 600 - 560 * rise, WS, 1)
            c.save(); c.translate(px, py); c.rotate(-8 + 3 * math.sin(t * 8))
            c.drawRect(skia.Rect.MakeLTRB(-70, -95, 70, 95), fillp(WHITE)); c.drawRect(skia.Rect.MakeLTRB(-70, -95, 70, 95), strokep(5))
            f = skia.Font(TF, 22); c.drawString('DIVORCE', -48, -60, f, fillp(C('#d93a2f')))
            for k in range(5): c.drawLine(-50, -30 + 22 * k, 50, -30 + 22 * k, strokep(3, C('#9aa3b5')))
            c.drawLine(-50, 70, 40, 70, strokep(3)); c.drawString('X', -60, 66, f, fillp(INK))
            c.restore()
        c.restore()
    body = skia.Rect.MakeLTRB(-bw / 2, -bh, bw / 2, 0)
    c.drawRect(body, fillp(C('#d93a2f'))); c.drawRect(body, strokep(8))
    c.drawRect(skia.Rect.MakeLTRB(-30, -bh, 30, 0), fillp(C('#ffd54a'))); c.drawRect(skia.Rect.MakeLTRB(-30, -bh, 30, 0), strokep(5))
    if t < T_POP:
        lid = skia.Rect.MakeLTRB(-bw / 2 - 24, -bh - 70, bw / 2 + 24, -bh)
        c.drawRect(lid, fillp(C('#e8463a'))); c.drawRect(lid, strokep(8))
        c.drawRect(skia.Rect.MakeLTRB(-30, -bh - 70, 30, -bh), fillp(C('#ffd54a')))
        for sx in (-1, 1):
            loop = skia.Path(); loop.moveTo(0, -bh - 70); loop.cubicTo(sx * 40, -bh - 190, sx * 170, -bh - 160, sx * 10, -bh - 80)
            c.drawPath(loop, fillp(C('#ffd54a'))); c.drawPath(loop, strokep(6))
    else:                                                              # lid + bow fly away
        a = t - T_POP
        if a < 0.6:
            c.save(); c.translate(-260 * a / 0.6, -bh - 70 - 900 * a + 600 * a * a); c.rotate(-200 * a)
            lid = skia.Rect.MakeLTRB(-bw / 2 - 24, -35, bw / 2 + 24, 35)
            c.drawRect(lid, fillp(C('#e8463a'))); c.drawRect(lid, strokep(8)); c.restore()
        if a < 0.5:
            for k in range(14):
                ang = k * 2 * math.pi / 14
                r = 120 + 900 * a
                col = (C('#ffd54a'), C('#3fa34d'), C('#ff2d4b'))[k % 3]
                c.drawRect(skia.Rect.MakeXYWH(r * math.cos(ang) - 10, -bh + r * math.sin(ang) * 0.7 - 6, 20, 12), fillp(col))
    c.restore()


def tree(c):
    x, y = 1010, 1150
    for k, (w, yy) in enumerate(((300, 0), (240, -140), (170, -270))):
        p = skia.Path(); p.moveTo(x - w / 2, y + yy); p.lineTo(x, y + yy - 230); p.lineTo(x + w / 2, y + yy); p.close()
        c.drawPath(p, fillp(C('#2f8f46'))); c.drawPath(p, strokep(6))
    for i, (dx, dy, col) in enumerate(((-60, -60, '#ff2d4b'), (50, -120, '#ffd54a'), (-30, -230, '#4fa3ff'), (70, -20, '#ffd54a'), (0, -330, '#ff2d4b'))):
        c.drawCircle(x + dx, y + dy, 14, fillp(C(col))); c.drawCircle(x + dx, y + dy, 14, strokep(4))
    c.drawRect(skia.Rect.MakeLTRB(x - 30, y, x + 30, y + 70), fillp(C('#7a4a2a'))); c.drawRect(skia.Rect.MakeLTRB(x - 30, y, x + 30, y + 70), strokep(5))


def fairy_lights(c, t):
    for i in range(16):
        x = 40 + i * 66; y = 520 + 26 * math.sin(i * 0.8)
        on = 0.5 + 0.5 * math.sin(t * 4 + i * 1.3)
        col = ('#ff4d6d', '#ffd54a', '#62d26f', '#4fa3ff')[i % 4]
        c.drawCircle(x, y, 10, fillp(C(col, 0.5 + 0.5 * on)))
    p = skia.Path(); p.moveTo(40, 520)
    for i in range(1, 16): p.lineTo(40 + i * 66, 520 + 26 * math.sin(i * 0.8))
    c.drawPath(p, strokep(3, C('#2b2d38')))


def place_char(c, char, st, x, y, s, facing=1):
    c.save(); c.translate(x, y); c.scale(s * facing, s); c.translate(-char.GROUND[0], -char.GROUND[1])
    char.draw(c, st, None, None); c.restore()


def draw_frame(c, t):
    tt = min(t, T_FREEZE)
    cx, cy, h, sx, sy = camera(t)
    z = H / h
    c.save(); c.translate(W / 2 + sx, H / 2 + sy); c.scale(z, z); c.translate(-cx, -cy)
    draw_room(c)
    fairy_lights(c, tt)
    tree(c)
    couch_back(c)
    couch_front(c)
    place_char(c, linda, linda_state(tt), LX, LY, LS, 1)
    place_char(c, mike, mike_state(tt), MX, MY, MS, -1)
    socks_gift(c, tt)
    if t < C_M2:
        gift_box(c, tt)
    c.restore()
    E4.warm_grade(c)
    dark = 0.25 if t >= C_M2 else 0.0
    red = 0.5 if t >= T_FREEZE else 0.0
    flash = max(0.0, 1 - (t - T_FREEZE) / 0.1) if t >= T_FREEZE else (0.5 * max(0.0, 1 - (t - T_POP) / 0.1) if t >= T_POP else 0.0)
    grade(c, t, dark, (560, 900), red, flash)
    vignette(c, 0.22)
    E4.hook(c, t, 'WAIT FOR HER GIFT', 0.0, 2.2)
    if t < T_FREEZE:
        captions(c, t, groups, y=1560 if t < C_BOX or t >= C_M2 else 1700)
    E4.end_card(c, t)


def whip_blur(img, t):
    return img


S.SOUNDS.update(doorbell=E4.doorbell)


def sound(out_wav):
    voices = [(START[l], f'{VDIR}/{l}.wav') for l in START]
    ev = [(0.0, 'whoosh', -16, 0), (T_SHAKE, 'drumroll', -12, 0) if 'drumroll' in S.SOUNDS else (T_SHAKE, 'boing', -14, 0),
          (T_POP - 0.02, 'pop', -4, 0), (T_POP, 'boom', -8, 0), (T_POP + 0.05, 'twinkle', -12, 0), (T_SIGN, 'swish', -12, 0.3),
          (T_SOCKS, 'pop', -12, 0.3), (START['M2'] + wt_in('M2', 'socks'), 'vine_boom', -9, 0), (T_FREEZE - 0.02, 'scratch', -7, 0),
          (T_CARD, 'swish', -12, 0), (T_CARD + 0.45, 'pop', -12, 0)]
    bed = S.music_bed('comedy', T_FREEZE, 118, seed=71)
    beds = [(0.0, T_FREEZE, bed, -21, 0.05, 0.1)]
    return S.mix(DUR, voices, ev, beds, out_wav)


if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'times'
    if what == 'times':
        print({k: round(v, 2) for k, v in dict(DUR=DUR, L1=C_L1, SHAKE=T_SHAKE, POP=T_POP, SIGN=T_SIGN, M2=C_M2, FREEZE=T_FREEZE).items()})
    elif what == 'sound':
        print(sound(sys.argv[2]))
