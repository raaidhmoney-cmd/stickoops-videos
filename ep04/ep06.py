"""Episode 6 (Mike & Linda #3): THE SNORING RECORDING.
Linda, too sweet: 'Babe, I recorded your snoring last night.' Mike: 'Ugh. Is it that bad?'
Phone insert: SNORE... SNORE... then Mike's own whisper: 'She's asleep. Come over.'
Mike: 'I talk in my sleep!' Linda, deadly calm: 'Then explain the doorbell.' -> the phone plays DING-DONG -> freeze -> end card."""
import json, math, sys, os, numpy as np, skia, cv2
from anim_lib import *
from chars4 import Mike, Linda
from scene4 import couch_back, couch_front
from scene import draw_room
import sound_lib as S
import ep04 as E4
from scipy.signal import butter, sosfilt
import soundfile as sf

VDIR = 'ep6/voice'
LINES = json.load(open(f'{VDIR}/lines.json'))
DUR_OF = {l: LINES[l]['dur'] for l in LINES}


def wt_in(lid, word, edge='s'):
    for w, s, e in LINES[lid]['words']:
        if w.lower().strip('.,!?\'').startswith(word.lower()):
            return s if edge == 's' else e
    raise KeyError((lid, word))


# ------------------------------------------------------------------ timeline
START, END = {}, {}


def say(lid, t):
    START[lid] = t; END[lid] = t + DUR_OF[lid]; return END[lid]


e = say('L1', 0.10)
C_M1 = e + 0.03
e = say('M1', C_M1 + 0.04)
C_PLAY = e + 0.10                          # insert: the recording
T_TAP = C_PLAY + 0.08
T_SN1 = C_PLAY + 0.25
T_SN2 = T_SN1 + 0.95
e = say('MW', T_SN2 + 1.00)                # Mike's own whisper from the phone
T_RING = END['MW'] + 0.05
C_REACT = END['MW'] + 0.40                 # Mike CU: caught
e = say('M2', C_REACT + 0.12)
C_L2 = e + 0.05
e = say('L2', C_L2 + 0.10)
T_DOOR = START['L2'] + wt_in('L2', 'doorbell')
T_DING = e + 0.18                          # she taps play again: DING-DONG
C_FINAL = T_DING + 0.02
T_FREEZE = T_DING + 0.95
E4.T_CARD = T_CARD = T_FREEZE + 0.70
DUR = round(T_CARD + 1.25, 2)
FPS = 30
W, H = 1080, 1920

mike, linda = Mike(), Linda()
LX, LY, LS = 300, 1662, 0.62
MX, MY, MS = 792, 1662, 0.64

mouths = Mouths([(LINES[l]['who'], START[l], f'{VDIR}/{l}.wav') for l in START if l != 'MW'])
groups = []
for l in START:
    for g in LINES[l]['groups']:
        groups.append(dict(words=g['words'], keys=g['keys'], t0=START[l] + g['t0'], t1=START[l] + g['t1']))
groups += [dict(words=['*SNORE*'], keys=[1], t0=T_SN1, t1=T_SN1 + 0.7), dict(words=['*SNOOORE*'], keys=[1], t0=T_SN2, t1=T_SN2 + 0.75),
           dict(words=['*DING', 'DONG*'], keys=[1, 1], t0=T_DING, t1=T_DING + 0.8)]
groups.sort(key=lambda g: g['t0'])


def wp(pt, X, Y, Sc, F=1):
    return (X + (pt[0] - 501.0) * Sc * F, Y + (pt[1] - 1372.0) * Sc)


# ------------------------------------------------------------------ camera
cam = Tr((560, 1120, 1380))
cam.to(0.0, (520, 1110, 1180), C_M1 - 0.02, 'out')
cam.to(C_M1, (735, 1100, 880), 0.0)
cam.to(C_M1 + 0.01, (735, 1095, 800), C_PLAY - C_M1 - 0.02, 'io')
cam.to(C_REACT, (745, 1110, 760), 0.0)
cam.to(C_REACT + 0.01, (745, 1100, 660), C_L2 - C_REACT - 0.02, 'io')
cam.to(C_L2, (390, 1105, 880), 0.0)
cam.to(C_L2 + 0.01, (390, 1095, 700), C_FINAL - C_L2 - 0.02, 'io')
cam.to(C_FINAL, (742, 1090, 820), 0.0)
cam.to(C_FINAL + 0.01, (742, 1070, 560), DUR - C_FINAL - 0.02, 'out')

PUNCH = [(START['L1'] + wt_in('L1', 'snoring'), 0.08), (START['M1'], 0.05), (T_SN1, 0.0), (C_REACT, 0.14),
         (START['M2'] + wt_in('M2', 'sleep'), 0.08), (T_DOOR, 0.16), (T_DING, 0.20), (T_FREEZE, 0.12)]
SHAKES = [(C_REACT, 10, 0.3), (T_DING, 16, 0.5), (T_FREEZE, 8, 0.3)]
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


def shot(t):
    if C_PLAY <= t < C_REACT: return 'phone'
    return 'room'


# ------------------------------------------------------------------ Linda
L_SHOW = ((700, 880), (800, 760)); L_LAP_B = ((392, 960), (440, 1070)); L_TAP_B = ((420, 900), (700, 800))
l_armf = Tr(L_SHOW)
l_armb = Tr(L_LAP_B).to(T_DING - 0.25, L_TAP_B, 0.18, 'io').to(T_DING + 0.2, L_LAP_B, 0.3, 'io')
L_BLINKS = [START['M1'] + 0.3]


def linda_state(t):
    m = mouths.at('linda', t)
    talking = m > 0.05
    st = dict(lid_up=-36, lid_down=50, look=(22, -4), blink=blink(t, L_BLINKS), brow_up=18, brow_tilt=-12, mouth=0.4 + m * 0.6,
              mouth_depth=58, tilt=-5 + 1.0 * math.sin(t * 1.3) + (1.8 * math.sin(t * 8.0) * m if talking else 0), head_dy=1.2 * math.sin(t * 2.0))
    if t >= C_REACT:                                                   # deadly calm
        st.update(lid_up=-22, lid_down=30, brow_up=-4, brow_tilt=28, look=(24, 0), mouth=m * 0.8, mouth_depth=24, tilt=0.6 * math.sin(t * 1.3))
    ef, hf = l_armf.at(t); eb, hb = l_armb.at(t)
    st['arms'] = {'b': dict(elbow=eb, hand=hb, hand_shape='point' if hb[1] < 860 else 'mitt', thumb=-1),
                  'f': dict(elbow=ef, hand=hf, hand_shape='mitt', thumb=-1)}
    return st


def linda_phone(c, t):
    x, y = wp((800, 760), LX, LY, LS, 1)
    c.save(); c.translate(x + 4, y - 40); c.rotate(8); c.scale(0.62, 0.62)
    body = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-70, -125, 70, 125), 22, 22)
    c.drawRRect(body, fillp(C('#2b2d38'))); c.drawRRect(body, strokep(7))
    c.drawRect(skia.Rect.MakeLTRB(-58, -108, 58, 108), fillp(C('#1d2233')))
    for i in range(9):
        hgt = 10 + 40 * abs(math.sin(i * 1.7 + (t * 6 if t >= T_DING else 0)))
        c.drawRoundRect(skia.Rect.MakeLTRB(-48 + i * 11, -hgt / 2, -42 + i * 11, hgt / 2), 3, 3, fillp(C('#ff4d6d')))
    c.restore()


# ------------------------------------------------------------------ Mike
M_IDLE_B = ((392, 950), (420, 1070)); M_IDLE_F = ((612, 950), (600, 1070))
M_NECK_F = ((640, 860), (600, 700))                  # embarrassed hand on the back of the neck
M_HANDS_UP_F = ((690, 860), (780, 700)); M_HANDS_UP_B = ((320, 860), (230, 700))
m_armf = Tr(M_IDLE_F).to(START['M1'], M_NECK_F, 0.25, 'io').to(C_REACT, M_HANDS_UP_F, 0.15, 'back')
m_armb = Tr(M_IDLE_B).to(C_REACT, M_HANDS_UP_B, 0.15, 'back')
M_BLINKS = [0.6, C_L2 + 0.3]


def mike_state(t):
    m = mouths.at('mike', t)
    talking = m > 0.05
    st = dict(lid_up=-8, lid_down=10, look=(20, 2), blink=blink(t, M_BLINKS), brow_up=6, brow_tilt=-4, mouth=m * 0.85,
              mouth_depth=34, tilt=1.0 * math.sin(t * 1.1) + (1.8 * math.sin(t * 7.0) * m if talking else 0), head_dy=1.4 * math.sin(t * 1.7 + 1))
    if START['M1'] <= t < C_PLAY:                                     # embarrassed grin
        st.update(lid_up=-30, lid_down=40, brow_up=20, brow_tilt=-14, mouth=max(0.3, m * 0.9), mouth_depth=50, tilt=-4)
    if t >= C_REACT:                                                  # caught
        st.update(lid_up=70, lid_down=60, pupil_r=5.5, brow_up=30, brow_tilt=-16, look=(22, 0),
                  mouth=max(0.25, m * 0.9), mouth_shape='O', o_at=(612, 742), tilt=2 * math.sin(t * 40))
    if t >= T_DING:
        b = t - T_DING
        st.update(lid_up=92, lid_down=84, pupil_r=4.5, brow_up=38, look=(0, 0), mouth=0.6, head_dy=-14 * math.exp(-b / 0.2),
                  tilt=3 * math.sin(b * 50) * math.exp(-b * 4))
    ef, hf = m_armf.at(t); eb, hb = m_armb.at(t)
    st['arms'] = {'b': dict(elbow=eb, hand=hb, hand_shape='open' if hb[1] < 800 else 'mitt', thumb=-1),
                  'f': dict(elbow=ef, hand=hf, hand_shape='open' if hf[1] < 800 else 'mitt', thumb=-1)}
    return st


def sweat(c, t):
    if t < C_REACT: return
    a = t - C_REACT
    for i, (dx, dy) in enumerate(((-250, -380), (220, -420), (-300, -250), (260, -300))):
        u = ((a * 1.1 + i * 0.27) % 1.0)
        sweat_drop(c, MX + dx * MS, MY - 700 * MS + dy * 0.3 + 110 * u, 1.0)


# ------------------------------------------------------------------ the recording (phone insert)
def wave_level(t):
    lv = 0.06
    for t0, d in ((T_SN1, 0.75), (T_SN2, 0.85)):
        lv = max(lv, 0.9 * pulse(t, t0, d))
    lv = max(lv, 0.7 * (1.0 if START['MW'] <= t < END['MW'] else 0.0) * (0.6 + 0.4 * abs(math.sin(t * 23))))
    return lv


def phone_insert(c, t):
    a = (t - C_PLAY) / (C_REACT - C_PLAY)
    c.drawRect(skia.Rect.MakeWH(W, H), fillp(C('#c0563f')))
    for k in range(14):
        c.drawLine(-50, 150 * k, W + 50, 150 * k + 60, strokep(5, C('#ad4a35')))
    s = 1.0 + 0.12 * ease(min(1.0, a), 'io')
    c.save(); c.translate(W / 2, H / 2 + 40); c.scale(s, s); c.rotate(2)
    body = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-480, -800, 480, 800), 70, 70)
    sh = skia.Paint(AntiAlias=True); sh.setColor4f(skia.Color4f(0, 0, 0, 0.35)); sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 22))
    c.save(); c.translate(20, 30); c.drawRRect(body, sh); c.restore()
    c.drawRRect(body, fillp(C('#22242e'))); c.drawRRect(body, strokep(10))
    c.drawRect(skia.Rect.MakeLTRB(-440, -740, 440, 740), fillp(C('#151a28')))
    f = skia.Font(TF, 50); txt = 'Mike snoring 3:04 AM'; tw = f.measureText(txt)
    c.drawString(txt, -tw / 2, -520, f, fillp(WHITE))
    f2 = skia.Font(TF, 36); t2 = 'Voice memo'; tw2 = f2.measureText(t2)
    c.drawString(t2, -tw2 / 2, -460, f2, fillp(C('#8a93a8')))
    c.drawCircle(-340, -560, 14, fillp(C('#ff2d4b', 0.6 + 0.4 * abs(math.sin(t * 5)))))
    lv = wave_level(t)
    for i in range(33):
        x = -400 + i * 25
        hh = 20 + 520 * lv * (0.35 + 0.65 * abs(math.sin(i * 0.9 + t * 17))) * (1 - abs(i - 16) / 22)
        c.drawRoundRect(skia.Rect.MakeLTRB(x - 8, -hh / 2, x + 8, hh / 2), 8, 8, fillp(C('#ff4d6d')))
    prog = max(0.0, min(1.0, (t - T_TAP) / (END['MW'] + 0.3 - T_TAP)))
    c.drawRoundRect(skia.Rect.MakeLTRB(-380, 420, 380, 434), 7, 7, fillp(C('#3a4157')))
    c.drawRoundRect(skia.Rect.MakeLTRB(-380, 420, -380 + 760 * prog, 434), 7, 7, fillp(WHITE))
    c.drawCircle(-380 + 760 * prog, 427, 18, fillp(WHITE))
    c.drawCircle(0, 600, 80, fillp(WHITE))
    pl = skia.Path(); pl.moveTo(-22, 560); pl.lineTo(42, 600); pl.lineTo(-22, 640); pl.close()
    c.drawPath(pl, fillp(C('#151a28')))
    c.restore()
    if START['MW'] <= t:                                              # the whisper: red alarm ring around the waves
        b = t - START['MW']
        r = ease(min(1.0, b / 0.2), 'back')
        c.save(); c.translate(W / 2, H / 2 + 40); c.scale(r, r)
        c.drawOval(skia.Rect.MakeLTRB(-470, -300, 470, 300), strokep(14, C('#ff2d4b')))
        c.restore()
    for t0 in (T_SN1, T_SN2):                                          # Zzz
        b = t - t0
        if 0 <= b < 0.9:
            for k in range(3):
                u = b - k * 0.12
                if u < 0: continue
                f = skia.Font(TF, 90 - 18 * k)
                c.drawString('Z', 760 + 40 * k + 60 * u, 560 - 90 * k - 200 * u, f, fillp(C('#cfe9ff', max(0.0, 1 - u / 0.8))))


# ------------------------------------------------------------------ frame
def grade_fx(c, t):
    dark = 0.0; red = 0.0; flash = 0.0; focus = (540, 900)
    if C_REACT <= t: dark = 0.3; focus = (560, 860)
    if C_L2 <= t: dark = 0.38; red = 0.15
    if T_DING <= t:
        a = t - T_DING
        flash = 0.6 * max(0.0, 1 - a / 0.10); red = 0.35
    if t >= T_FREEZE:
        a = t - T_FREEZE
        flash = max(flash, max(0.0, 1 - a / 0.10)); red = 0.5
    grade(c, t, dark, focus, red, flash)


def place_char(c, char, st, x, y, s, facing=1):
    c.save(); c.translate(x, y); c.scale(s * facing, s); c.translate(-char.GROUND[0], -char.GROUND[1])
    char.draw(c, st, None, None); c.restore()


def draw_frame(c, t):
    tt = min(t, T_FREEZE)
    if shot(t) == 'phone':
        phone_insert(c, t)
        grade(c, t, 0.15, (540, 900), 0.5 * (1.0 if t >= START['MW'] else 0.0), 0.0)
        vignette(c, 0.3)
        captions(c, t, groups, y=1330)
        return
    cx, cy, h, sx, sy = camera(t)
    z = H / h
    c.save(); c.translate(W / 2 + sx, H / 2 + sy); c.scale(z, z); c.translate(-cx, -cy)
    draw_room(c)
    couch_back(c)
    couch_front(c)
    place_char(c, linda, linda_state(tt), LX, LY, LS, 1)
    place_char(c, mike, mike_state(tt), MX, MY, MS, -1)
    linda_phone(c, tt)
    sweat(c, tt)
    c.restore()
    E4.warm_grade(c)
    grade_fx(c, t)
    vignette(c, 0.22)
    E4.hook(c, t, 'WAIT FOR THE RECORDING', 0.0, 2.2)
    if t < T_FREEZE:
        captions(c, t, groups, y=1560)
    E4.end_card(c, t)


def whip_blur(img, t):
    return img


# ------------------------------------------------------------------ sound
R = np.random.default_rng(16)
SR = 48000


def _n(x): return (x / (np.sqrt(np.mean(x[np.abs(x) > np.abs(x).max() * 0.05] ** 2)) + 1e-9)).astype(np.float32)


def snore(long=False):
    d = 0.85 if long else 0.7
    n = int(d * SR); tt = np.arange(n) / SR
    env = np.sin(np.pi * np.clip(tt / d, 0, 1)) ** 1.5
    flutter = 0.5 + 0.5 * np.sign(np.sin(2 * np.pi * (28 if long else 34) * tt))
    nz = R.standard_normal(n); k = np.exp(-np.arange(40) / 9.0); nz = np.convolve(nz, k / k.sum(), 'same')
    body = np.sin(2 * np.pi * np.cumsum(70 + 25 * np.sin(2 * np.pi * 1.3 * tt)) / SR)
    x = (nz * 1.2 + body * 0.8) * flutter * env
    sos = butter(2, [60, 1800], 'bandpass', fs=SR, output='sos')
    return _n(sosfilt(sos, x)), 0.0


def phone_whisper(path, out):
    x, sr = sf.read(path)
    if x.ndim > 1: x = x.mean(1)
    sos = butter(4, [320, 3400], 'bandpass', fs=sr, output='sos')
    y = np.tanh(sosfilt(sos, x) * 2.2) * 0.7
    hiss = R.standard_normal(len(y)) * 0.004
    sf.write(out, (y + hiss).astype(np.float32), sr)


def phone_bell():
    a, _ = E4.doorbell()
    sos = butter(4, [400, 3600], 'bandpass', fs=SR, output='sos')
    return _n(np.tanh(sosfilt(sos, a) * 1.5)), 0.0


def tap():
    n = int(0.06 * SR); tt = np.arange(n) / SR
    return _n(R.standard_normal(n) * np.exp(-tt / 0.005) + np.sin(2 * np.pi * 1500 * tt) * np.exp(-tt / 0.01)), 0.0


S.SOUNDS.update(snore=lambda: snore(False), snore_long=lambda: snore(True), phone_bell=phone_bell, tap=tap)


def sound(out_wav):
    phone_whisper(f'{VDIR}/MW.wav', f'{VDIR}/MW_phone.wav')
    voices = [(START[l], f'{VDIR}/{l}.wav') for l in START if l != 'MW'] + [(START['MW'], f'{VDIR}/MW_phone.wav')]
    ev = [(0.0, 'whoosh', -16, 0.0), (C_PLAY, 'whoosh', -14, 0), (T_TAP, 'tap', -12, 0),
          (T_SN1, 'snore', -5, 0), (T_SN2, 'snore_long', -4, 0), (START['MW'] - 0.05, 'scratch', -16, 0),
          (C_REACT, 'vine_boom', -8, 0), (T_DOOR, 'boom', -14, 0), (T_DING - 0.06, 'tap', -12, -0.3), (T_DING, 'phone_bell', -4, -0.3),
          (T_DING + 0.05, 'dun_dun_dun', -9, 0), (T_FREEZE - 0.02, 'scratch', -7, 0), (T_CARD, 'swish', -12, 0), (T_CARD + 0.45, 'pop', -12, 0)]
    comedy = S.music_bed('comedy', C_PLAY + 0.2, 112, seed=61)
    susp = S.music_bed('suspense', T_FREEZE - C_REACT, 84, seed=62)
    beds = [(0.0, C_PLAY, comedy, -21, 0.05, 0.2), (C_REACT, T_DING, susp, -16, 0.1, 0.05)]
    return S.mix(DUR, voices, ev, beds, out_wav)


if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'times'
    if what == 'times':
        print({k: round(v, 2) for k, v in dict(DUR=DUR, M1=C_M1, PLAY=C_PLAY, SN1=T_SN1, SN2=T_SN2, MW=START['MW'], REACT=C_REACT,
                                                  L2=C_L2, DOOR=T_DOOR, DING=T_DING, FREEZE=T_FREEZE, CARD=T_CARD).items()})
    elif what == 'sound':
        print(sound(sys.argv[2]))
