"""Episode 9 (Mike & Linda #6): WHO IS "BATTERY LOW"?
Mike's phone buzzes on the couch: caller 'Battery Low'. Linda grabs it: 'Who is Battery Low?' Mike: 'Nobody! Just my phone.'
She hits speaker. A husky voice: 'Mikey, is she gone? I'm wearing the red one.' Linda: 'MOM?!' -> freeze -> end card."""
import sys, math, skia
from mlkit import *

ep = Ep('ep9/voice')
T_BUZZ = 0.0
e = ep.say('L1', 0.15)
C_M1 = e + 0.03
e = ep.say('M1', C_M1 + 0.04)
C_PHONE = e + 0.10                         # insert: the call screen, speaker on
T_SPK = C_PHONE + 0.35
e = ep.say('X1', T_SPK + 0.30)
C_L2 = e + 0.10
e = ep.say('L2', C_L2 + 0.08)
T_SCREAM = ep.START['L2']
T_FREEZE = e + 0.45
E4.T_CARD = T_CARD = T_FREEZE + 0.70
DUR = round(T_CARD + 1.25, 2)
ep.finish(skip_mouth=('X1',))
S_ = ep.START

mike, linda = Mike(), Linda()
cam = Cam((560, 1140, 1420))
cam.tr.to(0.0, (430, 1120, 1080), C_M1 - 0.02, 'out')
cam.cut(C_M1, M_CU, (742, 1095, 780), C_PHONE)
cam.cut(C_L2, (390, 1110, 900), (390, 1100, 760), T_SCREAM + 0.55)
cam.tr.to(T_SCREAM + 0.55, (742, 1080, 760), 0.0); cam.tr.to(T_SCREAM + 0.56, (742, 1060, 560), DUR - T_SCREAM - 0.57, 'out')
cam.punch = [(0.05, 0.08), (ep.wt('L1', 'battery'), 0.10), (S_['M1'], 0.08), (T_SCREAM, 0.26), (T_FREEZE, 0.12)]
cam.shakes = [(T_SCREAM, 22, 0.6), (T_FREEZE, 8, 0.3)]
WHIPS = []
FPS = 30
L_PHONE_F = ((690, 880), (790, 760))


def linda_state(t):
    m = ep.mouths.at('linda', t)
    st = dict(lid_up=-8, lid_down=26, look=(22, -2), blink=blink(t, [S_['M1'] + 0.4]), brow_up=0, brow_tilt=24, mouth=m * 0.85,
              mouth_depth=26, tilt=1.0 * math.sin(t * 1.3) + (2 * math.sin(t * 8) * m if m > 0.05 else 0), head_dy=1.2 * math.sin(t * 2.0))
    if t >= T_SCREAM - 0.05:
        a = t - T_SCREAM
        st.update(lid_up=95, lid_down=85, pupil_r=4.5, brow_up=40, brow_tilt=-20, look=(0, 0), mouth=0.6 + 0.4 * m, mouth_shape='O',
                  o_at=(612, 742), tilt=6 * math.sin(a * 45) * math.exp(-a * 3), head_dy=-16 * math.exp(-a / 0.2))
    st['arms'] = {'b': dict(elbow=(392, 960), hand=(440, 1070), hand_shape='mitt', thumb=-1),
                  'f': dict(elbow=L_PHONE_F[0], hand=L_PHONE_F[1], hand_shape='mitt', thumb=-1)}
    return st


def mike_state(t):
    m = ep.mouths.at('mike', t)
    st = dict(lid_up=40, lid_down=30, look=(-8, 20), blink=0.0, brow_up=24, brow_tilt=-14, mouth=m * 0.85, mouth_depth=34,
              tilt=1.5 * math.sin(t * 30) if t < 0.6 else 1.0 * math.sin(t * 1.1), head_dy=0)
    if S_['M1'] - 0.05 <= t:                                           # panic
        st.update(lid_up=60, lid_down=50, brow_up=30, look=(22, 0), pupil_r=6, mouth=max(0.25, m), mouth_shape='O', o_at=(612, 742),
                  tilt=2 * math.sin(t * 40))
    if t >= T_SCREAM:
        st.update(look=(0, 0), lid_up=92, lid_down=84, pupil_r=4.5, mouth=0.55)
    st['arms'] = {'b': dict(elbow=(320, 860), hand=(230, 700), hand_shape='open', thumb=-1) if t >= S_['M1'] else dict(elbow=(392, 950), hand=(420, 1070), hand_shape='mitt', thumb=-1),
                  'f': dict(elbow=(690, 860), hand=(780, 700), hand_shape='open', thumb=-1) if t >= S_['M1'] else dict(elbow=(612, 950), hand=(600, 1070), hand_shape='mitt', thumb=-1)}
    return st


def battery_icon(c, x, y, s, col):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawRoundRect(skia.Rect.MakeLTRB(-40, -20, 34, 20), 6, 6, strokep(6, WHITE))
    c.drawRect(skia.Rect.MakeLTRB(36, -8, 44, 8), fillp(WHITE))
    c.drawRect(skia.Rect.MakeLTRB(-34, -14, -18, 14), fillp(col))
    c.restore()


def held_phone(c, t):
    x, y = wp((790, 760), LX, LY, LS, 1)
    if t < 0.15:                                                         # buzzing on the cushion before she grabs it
        x, y = 560, 1395
    vib = 4 * math.sin(t * 70) if t < C_PHONE else 0
    c.save(); c.translate(x + vib, y - 40); c.rotate(10); c.scale(0.7, 0.7)
    phone_body(c)
    c.drawRect(skia.Rect.MakeLTRB(-58, -108, 58, 108), fillp(C('#1e8f4e')))
    c.drawString('Battery', -48, -40, skia.Font(TF, 24), fillp(WHITE)); c.drawString('Low', -48, -12, skia.Font(TF, 24), fillp(WHITE))
    battery_icon(c, 0, 40, 0.9, C('#ff3b3b'))
    c.restore()


def call_insert(c, t):
    a = t - C_PHONE
    c.drawRect(skia.Rect.MakeWH(W, H), fillp(C('#c0563f')))
    for k in range(14): c.drawLine(-50, 150 * k, W + 50, 150 * k + 60, strokep(5, C('#ad4a35')))
    s = 1.0 + 0.10 * ease(min(1.0, a / (C_L2 - C_PHONE)), 'io')
    c.save(); c.translate(W / 2, H / 2 + 40); c.scale(s, s); c.rotate(-2)
    body = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-480, -800, 480, 800), 70, 70)
    c.drawRRect(body, fillp(C('#22242e'))); c.drawRRect(body, strokep(10))
    bg = skia.Paint(AntiAlias=True)
    bg.setShader(skia.GradientShader.MakeLinear([(0, -740), (0, 740)], [C('#1b6b46').toColor(), C('#0e2f22').toColor()]))
    c.drawRect(skia.Rect.MakeLTRB(-440, -740, 440, 740), bg)
    c.drawCircle(0, -420, 150, fillp(C('#2f9e66'))); c.drawCircle(0, -420, 150, strokep(6, WHITE))
    battery_icon(c, 0, -420, 2.6, C('#ff3b3b'))
    f = skia.Font(TF, 96); tw = f.measureText('Battery Low')
    c.drawString('Battery Low', -tw / 2, -170, f, fillp(WHITE))
    f2 = skia.Font(TF, 44); s2 = 'on speaker  0:0' + str(int(min(9, max(0, t - T_SPK)))); tw2 = f2.measureText(s2)
    c.drawString(s2, -tw2 / 2, -100, f2, fillp(C('#bfe8d2')))
    for i, (lab, x) in enumerate((('mute', -280), ('speaker', 0), ('end', 280))):
        on = (lab == 'speaker' and t >= T_SPK)
        col = C('#ffffff') if on else C('#ffffff', 0.25)
        if lab == 'end': col = C('#ff3b3b')
        c.drawCircle(x, 420, 95, fillp(col))
        f3 = skia.Font(TF, 36); tw3 = f3.measureText(lab)
        c.drawString(lab, x - tw3 / 2, 560, f3, fillp(WHITE))
    if t >= T_SPK:                                                     # speaker waves
        for k in range(3):
            r = 110 + 50 * k + 30 * ((t * 2) % 1)
            p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(-r, 420 - r, r, 420 + r), -45, 90)
            c.drawPath(p, strokep(7, C('#ffffff', 0.6 - 0.15 * k)))
    c.restore()
    if t >= S_['X1'] + 0.3:                                             # red heart pulse: she's flirting
        b = t - S_['X1'] - 0.3
        for k in range(5):
            u = ((b * 0.8 + k * 0.2) % 1.0)
            x = W / 2 + 330 * math.sin(k * 2.1); y = H / 2 + 300 - 500 * u
            c.save(); c.translate(x, y); c.scale(1.6, 1.6)
            hp = skia.Path(); hp.moveTo(0, 0); hp.cubicTo(-20, -30, -55, 0, 0, 40); hp.cubicTo(55, 0, 20, -30, 0, 0)
            c.drawPath(hp, fillp(C('#ff2d4b', 1 - u))); c.restore()


def draw_frame(c, t):
    tt = min(t, T_FREEZE)
    if C_PHONE <= t < C_L2:
        call_insert(c, t); grade(c, t, 0.1, (540, 900), 0.15, 0.0); vignette(c, 0.3)
        captions(c, t, ep.groups, y=1330)
        return
    room(c, cam, t, linda, linda_state(tt), mike, mike_state(tt),
         extra_front=lambda cc: (held_phone(cc, tt), sweat(cc, S_['M1'], tt, MX, MY, MS)))
    flash = 0.5 * max(0.0, 1 - (t - T_SCREAM) / 0.1) if t >= T_SCREAM else 0.0
    finish_frame(c, t, ep, 'WHO IS "BATTERY LOW"?', T_FREEZE, dark=0.25 if t >= C_L2 else 0.0, flash=flash)


def whip_blur(img, t):
    return img


def sound(out_wav):
    phone_voice('ep9/voice/X1.wav', 'ep9/voice/X1_phone.wav')
    voices = [(S_[l], f'ep9/voice/{l}.wav') for l in S_ if l != 'X1'] + [(S_['X1'], 'ep9/voice/X1_phone.wav')]
    ev = [(0.0, 'vibrate', -8, 0.2), (C_PHONE, 'whoosh', -12, 0), (T_SPK, 'pop', -12, 0),
          (S_['X1'] + 0.1, 'twinkle', -18, 0), (T_SCREAM, 'vine_boom', -6, 0), (T_SCREAM + 0.02, 'boom', -10, 0),
          (T_FREEZE - 0.02, 'scratch', -7, 0), (T_CARD, 'swish', -12, 0), (T_CARD + 0.45, 'pop', -12, 0)]
    bed = S.music_bed('comedy', C_PHONE, 112, seed=91)
    susp = S.music_bed('suspense', T_SCREAM - C_PHONE, 84, seed=92)
    return S.mix(DUR, voices, ev, [(0.0, C_PHONE, bed, -21, 0.05, 0.1), (C_PHONE, T_SCREAM, susp, -17, 0.05, 0.05)], out_wav)


if __name__ == '__main__':
    if sys.argv[1:] and sys.argv[1] == 'sound': print(sound(sys.argv[2]))
    else: print({k: round(v, 2) for k, v in dict(DUR=DUR, M1=C_M1, PHONE=C_PHONE, SPK=T_SPK, X1=S_['X1'], L2=C_L2, FREEZE=T_FREEZE).items()})
