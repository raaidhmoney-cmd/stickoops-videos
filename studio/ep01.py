"""Episode 1: THE RICH BRIDE. Two characters, one twist in the last line."""
import json, math, sys, numpy as np
from anim_lib import *
import sound_lib as S

TITLE_HOOK = "GRANDPA'S NEW BRIDE"
LINES = json.load(open('voice/proc/lines.json'))
START = {'L1': 0.10, 'L2': 3.05, 'L3': 5.45, 'L4': 9.20, 'L5': 12.05}
DUR = 18.2
A = lambda lid, k=0, edge='t0': START[lid] + LINES[lid]['groups'][k][edge]   # absolute time of a caption group

kid, gp = Kid(), GrandpaX()
KX, KY, KS = 300, 1630, 0.70
GX, GY, GS = 800, 1640, 0.72
mouths = Mouths([(LINES[l]['who'], START[l], f'voice/proc/{l}.wav') for l in START])
groups = []
for l in START:
    for g in LINES[l]['groups']:
        groups.append(dict(words=g['words'], keys=g['keys'], t0=START[l] + g['t0'], t1=START[l] + g['t1']))
groups.sort(key=lambda g: g['t0'])

T_MILL = A('L1', 4); T_DIED = A('L3', 2); T_DIED_END = A('L3', 2, 't1')
T_SO = A('L4', 0); T_SMILE_END = A('L4', 2, 't1'); T_INS_END = A('L5', 1, 't1'); T_NAME = A('L5', 3); T_NAME_END = A('L5', 3, 't1')
T_CUT1 = T_DIED_END + 0.03          # record scratch, cut to grandpa
T_SHOCK = START['L5'] + LINES['L5']['dur'] + 0.03
T_HIT3 = T_SHOCK + 0.60
T_FALL = T_SHOCK + 1.15; T_LAND = T_FALL + 0.43
T_LOOK = T_LAND + 0.32

# ------------------------------------------------------------------ camera
cam = Tr((548, 1160, 1560))
cam.to(0.0, (545, 1140, 1420), 1.75, 'io')
cam.to(T_MILL + 0.02, (745, 1065, 1050), 0.36, 'io5')
cam.to(T_MILL + 0.42, (755, 1040, 920), START['L3'] - 0.25 - (T_MILL + 0.42), 'io')
cam.to(START['L3'] - 0.22, (350, 1065, 1050), 0.22, 'io5')                 # whip to the kid
cam.to(START['L3'] + 0.02, (340, 1045, 930), T_DIED - START['L3'], 'io')
cam.to(T_CUT1, (760, 1035, 950), 0.0)                                       # hard cut on the scratch
cam.to(T_CUT1 + 0.05, (765, 1025, 880), T_SO - T_CUT1 - 0.1, 'io')
cam.to(T_SO, (770, 1015, 800), T_SMILE_END - T_SO, 'io')
cam.to(T_SMILE_END + 0.06, (335, 1015, 760), 0.2, 'io5')                    # whip to the kid's grin
cam.to(T_SMILE_END + 0.3, (333, 1010, 720), T_INS_END - T_SMILE_END - 0.25, 'io')
cam.to(T_INS_END + 0.06, (430, 1110, 1150), 0.36, 'io5')                   # reveal the paper
cam.to(T_INS_END + 0.45, (420, 1090, 1020), T_SHOCK - T_INS_END - 0.5, 'io')
cam.to(T_SHOCK, (775, 1000, 760), 0.0)                                      # hard cut to the shock
cam.to(T_FALL - 0.1, (560, 1180, 1650), 0.62, 'io5')                        # pull out as he faints
cam.to(T_LAND + 0.2, (430, 1150, 1400), DUR - T_LAND - 0.2, 'io')

PUNCH = [(A('L1', 2), 0.06), (T_MILL + 0.15, 0.08), (A('L2', 0), 0.07), (A('L3', 1), 0.05), (T_DIED, 0.10), (A('L4', 2), 0.07),
         (T_NAME, 0.12), (T_SHOCK + 0.3, 0.06), (T_HIT3, 0.16)]
SHAKES = [(T_HIT3, 16, 0.5), (T_LAND, 22, 0.45)]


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


# ------------------------------------------------------------------ the grandson
IDLE_B = ((388, 940), (394, 1060)); IDLE_F = ((604, 940), (606, 1060))
POSE = dict(phone_f=((690, 905), (792, 842)), three_f=((712, 880), (812, 760)), paper_f=((688, 915), (782, 905)),
            hip_b=((318, 925), (372, 1012)))
k_lid = Tr(2).to(0.08, 14, 0.2).to(3.0, 2, 0.4).to(T_SMILE_END + 0.1, 0, 0.2).to(T_NAME - 0.3, -3, 0.3).to(T_LOOK, 6, 0.25)
k_look = Tr((0, 0)).to(T_LOOK, (-44, -3), 0.22, 'io5')
k_btilt = Tr(0).to(T_SMILE_END + 0.1, 0, 0.1).to(START['L5'] + 0.2, 13, 0.4).to(T_LOOK, 0, 0.3)
k_armf = Tr(IDLE_F).to(0.12, POSE['phone_f'], 0.35, 'back').to(4.65, IDLE_F, 0.3).to(A('L3', 1) - 0.14, POSE['three_f'], 0.22, 'back') \
    .to(A('L3', 1, 't1') + 0.3, IDLE_F, 0.3).to(T_INS_END + 0.03, POSE['paper_f'], 0.25, 'back')
k_armb = Tr(IDLE_B).to(T_SMILE_END + 0.04, POSE['hip_b'], 0.25, 'io5')
k_phone = Tr(0.0).to(0.14, 1.0, 0.3, 'back').to(4.6, 0.0, 0.25, 'in')
k_paper = Tr(0.0).to(T_INS_END + 0.05, 1.0, 0.28, 'back')
K_BLINKS = [1.7, 4.3, 6.9, 10.2, 13.0, 17.3]
K_WIGGLE = [T_SMILE_END + 0.12, T_LOOK + 0.25]


def blink(t, times, d=0.16):
    for b in times:
        if b <= t < b + d: return math.sin(math.pi * (t - b) / d)
    return 0.0


def kid_state(t):
    m = mouths.at('kid', t)
    talking = m > 0.05
    bu = 0.0
    for w in K_WIGGLE:
        bu += pulse(t, w, 0.25, 15) + pulse(t, w + 0.3, 0.25, 15)
    st = dict(lid_up=k_lid.at(t) + (8 if t < 2.8 else 0) * 0, look=k_look.at(t), blink=blink(t, K_BLINKS),
              brow_up=bu + (10 if 0.1 < t < 2.8 else 0), brow_tilt=k_btilt.at(t), mouth=m * 0.95,
              tilt=1.2 * math.sin(t * 1.7) + (2.2 * math.sin(t * 7.5) * m if talking else 0),
              head_dy=2.0 * math.sin(t * 2.4))
    ef, hf = k_armf.at(t); eb, hb = k_armb.at(t)
    fshape = 'open' if abs(hf[1] - 760) < 30 else 'mitt'
    st['arms'] = {'f': dict(elbow=ef, hand=hf, hand_shape=fshape, thumb=-1, over_head=(fshape == 'open')), 'b': dict(elbow=eb, hand=hb, hand_shape='mitt', thumb=-1)}
    return st


def kid_props(t):
    ps = k_phone.at(t); qs = k_paper.at(t)
    ef, hf = k_armf.at(t)
    def f(c):
        if ps > 0.01: phone(c, hf[0] + 50, hf[1] - 95, 0.85 * ps, -8)
        if qs > 0.01:
            c.save(); c.translate(hf[0] - 10, hf[1] - 100); c.scale(qs, qs); c.translate(-(hf[0] - 10), -(hf[1] - 100))
            paper(c, hf[0] - 12, hf[1] - 105, 210, 265, -5); c.restore()
    return f


# ------------------------------------------------------------------ grandpa
G_IDLE_B = ((392, 950), (398, 1065)); G_CANE_F = ((650, 950), (716, 1010))
G_EXCITED_B = ((372, 870), (326, 752)); G_STROKE_B = ((470, 960), (566, 704)); G_CHEST_B = ((418, 948), (492, 888))
g_lid = Tr(8).to(A('L1', 2) + 0.05, 16, 0.2).to(T_CUT1 + 0.02, 12, 0.1).to(T_SO - 0.05, -7, 0.3).to(T_INS_END + 0.1, 18, 0.3) \
    .to(T_SHOCK, 44, 0.06, 'snap')
g_lidd = Tr(0).to(T_SO - 0.05, -5, 0.3).to(T_INS_END + 0.1, 4, 0.3).to(T_SHOCK, 20, 0.06, 'snap')
g_brow = Tr(0).to(A('L1', 2) + 0.05, 18, 0.2).to(T_CUT1 + 0.02, 8, 0.15).to(T_SO - 0.05, -6, 0.3).to(T_INS_END + 0.1, 14, 0.3) \
    .to(T_SHOCK, 34, 0.06, 'snap')
g_btilt = Tr(0).to(T_CUT1 + 0.05, -12, 0.25).to(T_SO - 0.05, 10, 0.3).to(T_INS_END + 0.1, -10, 0.3).to(T_SHOCK, -4, 0.06)
g_dollar = Tr(0.0).to(T_MILL + 0.17, 1.25, 0.14, 'out').to(T_MILL + 0.31, 1.0, 0.12, 'io').to(T_CUT1 + 0.03, 0.0, 0.1, 'in')
g_armb = Tr(G_IDLE_B).to(START['L2'] - 0.05, G_EXCITED_B, 0.25, 'back').to(START['L2'] + 1.8, G_IDLE_B, 0.3) \
    .to(T_SO - 0.1, G_STROKE_B, 0.3).to(T_SMILE_END + 0.2, G_IDLE_B, 0.3).to(T_SHOCK, G_CHEST_B, 0.08, 'snap')
g_tilt = Tr(0).to(T_SO - 0.1, 4, 0.4).to(T_SHOCK, -7, 0.08, 'snap').to(T_SHOCK + 0.3, -4, 0.3)
G_BLINKS = [0.9, 3.9, 6.3, 12.4]


def gp_hair(t):
    if t < T_MILL + 0.17: return HAIR['normal'], 0
    if t < T_CUT1 + 0.12:
        u = ease((t - T_MILL - 0.17) / 0.25, 'back')
        return hair_mix('normal', 'perk', min(1, u)), 5 * math.sin((t - T_MILL) * 18) * math.exp(-(t - T_MILL) * 2)
    if t < T_SHOCK:
        u = ease((t - T_CUT1 - 0.12) / 0.75, 'io')
        return hair_mix('perk', 'wilt', u), 0
    u = ease((t - T_SHOCK - 0.03) / 0.12, 'snap')
    return hair_mix('wilt', 'up', u), 5 * math.sin((t - T_SHOCK) * 75) * math.exp(-(t - T_SHOCK) * 2.5)


def faint_angle(t):
    if t < T_FALL: return 0.0
    if t < T_LAND: return 84 * ease((t - T_FALL) / (T_LAND - T_FALL), 'in')
    u = t - T_LAND
    return 84 - 5 * math.sin(min(u, 0.3) / 0.3 * math.pi) * math.exp(-u * 3)


def gp_state(t):
    m = mouths.at('grandpa', t)
    hair, wob = gp_hair(t)
    eb, hb = g_armb.at(t)
    if eb == G_STROKE_B[0] or (T_SO < t < T_SMILE_END):
        hb = (hb[0] + 12 * math.sin(t * 15), hb[1] + 4 * math.cos(t * 15))
    shock = t >= T_SHOCK
    st = dict(lid_up=g_lid.at(t), lid_down=g_lidd.at(t), brow_up=g_brow.at(t), brow_tilt=g_btilt.at(t),
              blink=1.0 if t > T_FALL + 0.1 else blink(t, G_BLINKS), dollar=g_dollar.at(t), mirror=True,
              hair=hair, hair_wob=wob, hair_phase=t * 2.0,
              mouth=(0.9 if shock else m * 0.85), mouth_shape=('O' if shock else None), o_at=(612, 716),
              mouth_depth=(22 if T_SO - 0.1 < t < T_SMILE_END + 0.2 else 34),
              pupil_r=7.5 if shock else 11.0, look=(-38, 6) if shock else (0, 0),
              tilt=g_tilt.at(t) + (1.5 * math.sin(t * 6.5) * m if m > 0.05 else 0) + 1.0 * math.sin(t * 1.3),
              head_dy=1.6 * math.sin(t * 2.1 + 1))
    st['arms'] = {'f': dict(elbow=G_CANE_F[0], hand=G_CANE_F[1], hand_shape='mitt', thumb=-1),
                  'b': dict(elbow=eb, hand=hb, hand_shape='open' if eb == G_EXCITED_B[0] else 'mitt',
                            over_head=(eb[0] > 450 and hb[1] < 760))}
    return st


def gp_front(t):
    def f(c):
        drops = []
        if T_CUT1 + 0.9 < t < T_SO + 1.0: drops.append((300, 360, 0.9, T_CUT1 + 0.9))
        if t >= T_SHOCK + 0.12:
            drops += [(292, 350, 1.0, T_SHOCK + 0.12), (262, 460, 0.8, T_SHOCK + 0.3), (840, 380, 0.85, T_SHOCK + 0.45)]
        for x, y, s, t0 in drops:
            a = t - t0
            if a < 0: continue
            sc = s * (ease(a / 0.15, 'back') if a < 0.15 else 1.0)
            sweat_drop(c, x, y + 30 * min(a, 1.2), sc)
    return f


# ------------------------------------------------------------------ frame
def head_frame(cx, cy, h, sx, sy, wx, wy):
    z = H / h
    return (W / 2 + sx + (wx - cx) * z, H / 2 + sy + (wy - cy) * z)


def draw_frame(c, t):
    cx, cy, h, sx, sy = camera(t)
    z = H / h
    c.save(); c.translate(W / 2 + sx, H / 2 + sy); c.scale(z, z); c.translate(-cx, -cy)
    draw_room(c)
    shadow(c, KX, KY, 290)
    if faint_angle(t) < 20: shadow(c, GX, GY, 330)
    # grandpa (with the faint)
    ang = faint_angle(t)
    c.save(); c.translate(GX, GY); c.rotate(ang); c.translate(-GX, -GY)
    gst = gp_state(t)
    place_char(c, gp, gst, GX, GY, GS, -1, front=gp_front(t), back=lambda cc: gp.draw_cane(cc, G_CANE_F[1], (770, 1368)))
    c.restore()
    # sparkles around the dollar eyes
    if T_MILL + 0.15 < t < T_MILL + 1.2:
        a = t - T_MILL - 0.15
        for i, (dx, dy) in enumerate(((-150, -120), (120, -150), (160, 40), (-170, 60), (0, -200))):
            ph = (a * 3 + i * 0.37) % 1.0
            r = 22 * math.sin(math.pi * ph)
            if r > 1: sparkle(c, 776 + dx, 998 + dy, r)
    # dollar eyes vanish: puff
    if T_CUT1 < t < T_CUT1 + 0.45:
        a = (t - T_CUT1) / 0.45
        for dx in (-62, 62):
            puff(c, 776 + dx, 1000 - 40 * a, 30 + 40 * a, 1 - a)
    # landing dust
    if T_LAND < t < T_LAND + 0.7:
        a = (t - T_LAND) / 0.7
        for dx in (240, 420, 600, 780):
            puff(c, GX + dx * 0.9, GY - 20 - 60 * a, 26 + 34 * a, 1 - a)
    kst = kid_state(t)
    place_char(c, kid, kst, KX, KY, KS, 1, back=kid_props(t))
    c.restore()
    # light and colour
    dark = 0.0
    if T_SO - 0.4 < t < T_LAND + 0.5:
        dark = min(1, (t - (T_SO - 0.4)) / 0.5) * 0.55
        if t > T_LAND: dark *= max(0, 1 - (t - T_LAND) / 0.5)
    red = pulse(t, T_HIT3, 0.6, 1.0)
    flash = max(0.0, 1 - (t - T_HIT3) / 0.1) if T_HIT3 <= t < T_HIT3 + 0.1 else 0.0
    fx, fy = (540, 900)
    grade(c, t, dark, (fx, fy), red, flash)
    vignette(c, 0.22)
    hook_banner(c, t, TITLE_HOOK)
    captions(c, t, groups)
    if t > T_LOOK + 0.25: subscribe_pop(c, t, T_LOOK + 0.25, 1660)


def place_char(c, char, st, x, y, s, facing=1, front=None, back=None):
    c.save(); c.translate(x, y); c.scale(s * facing, s); c.translate(-char.GROUND[0], -char.GROUND[1])
    char.draw(c, st, front, back); c.restore()


# ------------------------------------------------------------------ sound
def sound(out_wav):
    voices = [(START[l], f'voice/proc/{l}.wav') for l in START]
    ev = [(T_MILL + 0.0, 'whoosh', -15, 1), (T_MILL + 0.17, 'kaching', -5, 0), (T_MILL + 0.22, 'twinkle', -13, 0.3),
          (T_MILL + 0.2, 'boing', -17, 0), (A('L3', 0) - 0.18, 'whoosh', -13, -1), (A('L3', 1), 'pop', -15, 0),
          (T_CUT1, 'scratch', -5, 0), (T_CUT1 + 0.05, 'poof', -13, 0), (T_CUT1 + 0.14, 'sad_trombone', -9, 0),
          (T_SMILE_END + 0.04, 'whoosh', -13, -1), (T_SMILE_END + 0.14, 'bassoon', -9, 0, 98.0), (T_SMILE_END + 0.44, 'bassoon', -9, 0, 130.8),
          (T_INS_END + 0.05, 'swish', -10, 0), (T_NAME, 'pop', -15, 0), (T_SHOCK, 'dun_dun_dun', -2, 0),
          (T_SHOCK + 0.05, 'boing', -12, 0), (T_FALL + 0.15, 'whoosh', -15, 1), (T_LAND, 'thud', -3, 0), (T_LAND, 'boom', -12, 0),
          (T_LOOK + 0.25, 'bassoon', -9, 0, 98.0), (T_LOOK + 0.55, 'bassoon', -9, 0, 130.8), (T_LOOK + 0.27, 'pop', -14, 0)]
    comedy = S.music_bed('comedy', T_CUT1 + 0.1, 104, seed=5)
    susp = S.music_bed('suspense', T_SHOCK - (T_SO - 0.35) + 0.1, 84, seed=6)
    outro = S.music_bed('comedy', DUR - T_LOOK + 0.2, 104, seed=8)
    beds = [(0.0, T_CUT1, comedy, -17, 0.25, 0.04), (T_SO - 0.35, T_SHOCK, susp, -15, 0.5, 0.08), (T_LOOK, DUR, outro, -19, 0.3, 0.6)]
    return S.mix(DUR, voices, ev, beds, out_wav)


if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'stills'
    if what == 'stills':
        ts = [float(x) for x in sys.argv[2].split(',')]
        for t in ts: still(draw_frame, t, f'qa/f_{t:05.2f}.jpg')
        print('times', dict(MILL=T_MILL, CUT1=T_CUT1, SO=T_SO, SMILE_END=T_SMILE_END, INS_END=T_INS_END, NAME=T_NAME, SHOCK=T_SHOCK, HIT3=T_HIT3, FALL=T_FALL, LAND=T_LAND, LOOK=T_LOOK))
