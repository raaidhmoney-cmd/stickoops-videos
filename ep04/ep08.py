"""Episode 8 (Mike & Linda #5): WHEN SHE FINDS THE HIDDEN PARCEL.
Linda shakes a parcel at Mike: 'Babe, why is there a box under the bed?' Mike: 'It's nothing!'
She opens it: a ring. 'A ring? Aww, for me?' Mike: 'Of course, babe!' A card falls out: 'For Jessica <3'.
Linda, sweet and calm: 'Go get the shovel, honey.' -> thunder -> freeze on Mike -> end card."""
import sys, math, skia
from mlkit import *

ep = Ep('ep8/voice')
e = ep.say('L1', 0.10)
C_M1 = e + 0.03
e = ep.say('M1', C_M1 + 0.04)
T_OPEN = e + 0.15
C_RING = T_OPEN
e = ep.say('L2', T_OPEN + 0.45)
C_M2 = e + 0.03
e = ep.say('M2', C_M2 + 0.04)
T_CARDFALL = e + 0.15                  # the card slips out
C_NOTE = T_CARDFALL + 0.25
C_L3 = C_NOTE + 1.0
e = ep.say('L3', C_L3 + 0.15)
T_SHOVEL = ep.wt('L3', 'shovel')
T_FREEZE = e + 0.30
E4.T_CARD = T_CARD = T_FREEZE + 0.70
DUR = round(T_CARD + 1.25, 2)
ep.finish()
S_, E_ = ep.START, ep.END

mike, linda = Mike(), Linda()
cam = Cam((560, 1140, 1400))
cam.tr.to(0.0, (440, 1120, 1150), C_M1 - 0.02, 'out')
cam.cut(C_M1, M_CU, (742, 1095, 780), T_OPEN)
cam.cut(T_OPEN, (430, 1180, 1000), (430, 1170, 860), C_M2)
cam.cut(C_M2, M_CU, (742, 1095, 760), T_CARDFALL)
cam.cut(T_CARDFALL, (560, 1150, 1300), (560, 1150, 1250), C_NOTE)
cam.cut(C_L3, (390, 1100, 880), (390, 1090, 680), T_FREEZE)
cam.tr.to(T_FREEZE, (742, 1080, 760), 0.0); cam.tr.to(T_FREEZE + 0.01, (742, 1060, 560), DUR - T_FREEZE - 0.02, 'out')
cam.punch = [(ep.wt('L1', 'box'), 0.08), (S_['M1'], 0.12), (T_OPEN + 0.2, 0.10), (ep.wt('L2', 'me'), 0.08), (S_['M2'], 0.06),
             (C_NOTE, 0.0), (T_SHOVEL, 0.18), (T_FREEZE, 0.12)]
cam.shakes = [(S_['M1'], 6, 0.25), (T_SHOVEL, 16, 0.5), (T_FREEZE, 8, 0.3)]
WHIPS = []
FPS = 30

# Linda holds the parcel (front hand) and later the ring box
L_HOLD_F = ((690, 900), (790, 820)); L_HOLD_B = ((380, 900), (600, 860))
L_CHEST = ((640, 900), (560, 760))


def linda_state(t):
    m = ep.mouths.at('linda', t)
    st = dict(lid_up=-12, lid_down=26, look=(22, -2), blink=blink(t, [S_['M1'] + 0.5]), brow_up=0, brow_tilt=22, mouth=m * 0.85,
              mouth_depth=26, tilt=1.0 * math.sin(t * 1.3) + (2 * math.sin(t * 8) * m if m > 0.05 else 0), head_dy=1.2 * math.sin(t * 2.0))
    if T_OPEN + 0.3 <= t < T_CARDFALL:                                 # touched: soft happy eyes
        st.update(lid_up=-30, lid_down=48, brow_up=22, brow_tilt=-14, look=(10, 10), mouth=max(m, 0.4), mouth_depth=56)
    if T_CARDFALL <= t < C_L3:
        st.update(lid_up=40, lid_down=20, brow_up=10, brow_tilt=10, look=(14, 22), mouth=0.12, mouth_depth=10)
    if t >= C_L3:                                                       # sweet, calm, deadly
        st.update(lid_up=-40, lid_down=60, brow_up=18, brow_tilt=-10, look=(22, -4), mouth=0.4 + m * 0.6, mouth_depth=60, tilt=-6)
    f = L_CHEST if t >= T_OPEN else L_HOLD_F
    b = L_HOLD_B if t < T_OPEN else ((392, 960), (440, 1070))
    st['arms'] = {'b': dict(elbow=b[0], hand=b[1], hand_shape='mitt', thumb=-1), 'f': dict(elbow=f[0], hand=f[1], hand_shape='mitt', thumb=-1)}
    return st


def mike_state(t):
    m = ep.mouths.at('mike', t)
    st = dict(lid_up=4, lid_down=6, look=(20, 2), blink=blink(t, [0.9]), brow_up=8, brow_tilt=-6, mouth=m * 0.85, mouth_depth=34,
              tilt=1.0 * math.sin(t * 1.1) + (1.8 * math.sin(t * 7) * m if m > 0.05 else 0), head_dy=1.4 * math.sin(t * 1.7))
    if S_['M1'] - 0.05 <= t < T_OPEN:                                  # panic
        st.update(lid_up=60, lid_down=50, brow_up=30, brow_tilt=-16, pupil_r=6, mouth=max(0.25, m), mouth_shape='O', o_at=(612, 742),
                  tilt=2 * math.sin(t * 40))
    if C_M2 <= t < T_CARDFALL:                                         # fake confident grin
        st.update(lid_up=-10, lid_down=30, brow_up=18, brow_tilt=-10, mouth=0.4 + m * 0.6, mouth_depth=60)
    if t >= T_CARDFALL:
        st.update(lid_up=70, lid_down=60, pupil_r=5.5, brow_up=34, look=(10, 16), mouth=0.3, mouth_shape='O', o_at=(612, 742))
    if t >= T_SHOVEL:
        st.update(look=(0, 0), lid_up=92, lid_down=84, pupil_r=4.5, mouth=0.6)
    st['arms'] = {'b': dict(elbow=(392, 950), hand=(420, 1070), hand_shape='mitt', thumb=-1),
                  'f': dict(elbow=(612, 950), hand=(600, 1070), hand_shape='mitt', thumb=-1) if t < S_['M1'] else dict(elbow=(690, 860), hand=(780, 700), hand_shape='open', thumb=-1)}
    return st


def parcel(c, t):
    if t >= T_OPEN + 0.15: return
    x, y = wp((790, 820), LX, LY, LS, 1)
    sh = 8 * math.sin(t * 30) if t < C_M1 else 0
    c.save(); c.translate(x + 30, y - 30 + sh); c.rotate(6)
    c.drawRect(skia.Rect.MakeLTRB(-95, -70, 95, 70), fillp(C('#c9965e'))); c.drawRect(skia.Rect.MakeLTRB(-95, -70, 95, 70), strokep(6))
    c.drawRect(skia.Rect.MakeLTRB(-95, -10, 95, 10), fillp(C('#e8d29a')))
    c.drawString('?', -14, -22, skia.Font(TF, 44), fillp(INK))
    c.restore()


def ring_box(c, t):
    if t < T_OPEN: return
    x, y = wp((560, 760), LX, LY, LS, 1)
    s = pop_scale(t - T_OPEN) * 1.1
    c.save(); c.translate(x + 40, y + 120); c.scale(s, s)
    c.drawRoundRect(skia.Rect.MakeLTRB(-60, -10, 60, 45), 10, 10, fillp(C('#7a1f3d'))); c.drawRoundRect(skia.Rect.MakeLTRB(-60, -10, 60, 45), 10, 10, strokep(5))
    lid = skia.Path(); lid.moveTo(-60, -10); lid.lineTo(60, -10); lid.lineTo(50, -70); lid.lineTo(-50, -70); lid.close()
    c.drawPath(lid, fillp(C('#93264a'))); c.drawPath(lid, strokep(5))
    c.drawCircle(0, -8, 24, strokep(9, C('#ffd54a'))); c.drawCircle(0, -8, 24, strokep(2.5))
    d = skia.Path(); d.moveTo(0, -52); d.lineTo(16, -36); d.lineTo(0, -20); d.lineTo(-16, -36); d.close()
    c.drawPath(d, fillp(C('#bfefff'))); c.drawPath(d, strokep(4))
    for k in range(4):
        a = t * 3 + k * 1.57; r = 50 + 12 * math.sin(t * 6 + k)
        c.drawCircle(r * math.cos(a), -36 + r * math.sin(a) * 0.6, 5, fillp(C('#ffffff', 0.9)))
    c.restore()


def falling_card(c, t):
    if not (T_CARDFALL <= t < C_NOTE): return
    a = (t - T_CARDFALL) / (C_NOTE - T_CARDFALL)
    x0, y0 = wp((560, 760), LX, LY, LS, 1); y0 += 150
    c.save(); c.translate(x0 + 60 * a, y0 + 300 * a * a); c.rotate(40 * a)
    c.drawRect(skia.Rect.MakeLTRB(-50, -32, 50, 32), fillp(C('#ffe3ec'))); c.drawRect(skia.Rect.MakeLTRB(-50, -32, 50, 32), strokep(4))
    c.restore()


def note_insert(c, t):
    a = t - C_NOTE
    c.drawRect(skia.Rect.MakeWH(W, H), fillp(C('#c0563f')))
    for k in range(14): c.drawLine(-50, 150 * k, W + 50, 150 * k + 60, strokep(5, C('#ad4a35')))
    s = 0.9 + 0.12 * ease(min(1.0, a / (C_L3 - C_NOTE)), 'io')
    c.save(); c.translate(W / 2, H / 2 - 40); c.rotate(-6); c.scale(s, s)
    card = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-420, -260, 420, 260), 24, 24)
    sh = skia.Paint(AntiAlias=True); sh.setColor4f(skia.Color4f(0, 0, 0, 0.35)); sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 20))
    c.save(); c.translate(16, 26); c.drawRRect(card, sh); c.restore()
    c.drawRRect(card, fillp(C('#fff1f5'))); c.drawRRect(card, strokep(9))
    for i, (txt, size, col, y) in enumerate((('To my Jessica', 92, C('#d1245a'), -60), ('Can\'t wait to', 58, INK, 60), ('marry you  - M', 58, INK, 140))):
        f = skia.Font(TF, size); tw = f.measureText(txt)
        c.drawString(txt, -tw / 2, y, f, fillp(col))
    hp = skia.Path(); hp.moveTo(330, -150); hp.cubicTo(300, -200, 250, -150, 330, -90); hp.cubicTo(410, -150, 360, -200, 330, -150)
    c.drawPath(hp, fillp(C('#ff2d4b'))); c.drawPath(hp, strokep(5))
    c.restore()
    if a > 0.35:
        r = ease(min(1.0, (a - 0.35) / 0.15), 'back')
        c.save(); c.translate(W / 2, H / 2 - 100); c.rotate(-6); c.scale(r, r)
        c.drawOval(skia.Rect.MakeLTRB(-360, -110, 360, 110), strokep(14, C('#ff2d4b')))
        c.restore()


def draw_frame(c, t):
    tt = min(t, T_FREEZE)
    if C_NOTE <= t < C_L3:
        note_insert(c, t); grade(c, t, 0.15, (540, 900), 0.3, 0.0); vignette(c, 0.3)
        return

    def front(cc):
        parcel(cc, tt); ring_box(cc, tt); falling_card(cc, tt); sweat(cc, S_['M1'], tt, MX, MY, MS)
    room(c, cam, t, linda, linda_state(tt), mike, mike_state(tt), extra_front=front)
    dark = 0.35 if t >= C_L3 else (0.2 if t >= T_CARDFALL else 0.0)
    flash = 0.8 * max(0.0, 1 - (t - T_SHOVEL) / 0.12) if t >= T_SHOVEL else 0.0
    finish_frame(c, t, ep, 'WHAT\'S IN THE BOX?', T_FREEZE, dark=dark, red=0.2 if t >= C_L3 else 0.0, flash=flash)


def whip_blur(img, t):
    return img


def sound(out_wav):
    voices = [(S_[l], f'ep8/voice/{l}.wav') for l in S_]
    ev = [(0.0, 'whoosh', -16, 0), (S_['M1'], 'boing', -14, 0), (T_OPEN, 'pop', -8, 0), (T_OPEN + 0.08, 'sparkle', -10, 0),
          (T_CARDFALL, 'swish', -12, 0), (C_NOTE, 'dun_dun_dun', -6, 0), (T_SHOVEL, 'boom', -6, 0), (T_SHOVEL + 0.02, 'vine_boom', -10, 0),
          (T_FREEZE - 0.02, 'scratch', -7, 0), (T_CARD, 'swish', -12, 0), (T_CARD + 0.45, 'pop', -12, 0)]
    bed = S.music_bed('comedy', C_NOTE, 112, seed=81)
    susp = S.music_bed('suspense', T_FREEZE - C_NOTE, 84, seed=82)
    return S.mix(DUR, voices, ev, [(0.0, C_NOTE, bed, -21, 0.05, 0.1), (C_NOTE, T_FREEZE, susp, -16, 0.05, 0.1)], out_wav)


if __name__ == '__main__':
    if sys.argv[1:] and sys.argv[1] == 'sound': print(sound(sys.argv[2]))
    else: print({k: round(v, 2) for k, v in dict(DUR=DUR, M1=C_M1, OPEN=T_OPEN, M2=C_M2, CARDFALL=T_CARDFALL, NOTE=C_NOTE, L3=C_L3, SHOVEL=T_SHOVEL, FREEZE=T_FREEZE).items()})
