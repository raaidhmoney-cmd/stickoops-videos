"""StickOops channel art: banner 2560x1440 (safe area 1546x423 in the middle) and an 800x800 profile picture."""
import math, numpy as np, skia, cv2
from toon import *
from anim_lib import GrandpaX, HAIR, sweat_drop, sparkle
from scene import TF, paper

kid, gp = Kid(), GrandpaX()
YEL = C('#ffd54a'); RED = C('#ff3b5c')


def rays(c, cx, cy, n, r, col_a, col_b):
    for i in range(n):
        a0 = 2 * math.pi * i / n; a1 = 2 * math.pi * (i + 0.5) / n
        p = skia.Path(); p.moveTo(cx, cy); p.lineTo(cx + r * math.cos(a0), cy + r * math.sin(a0)); p.lineTo(cx + r * math.cos(a1), cy + r * math.sin(a1)); p.close()
        c.drawPath(p, fillp(col_a if i % 2 == 0 else col_b))


def halftone(c, x0, y0, x1, y1, step, col):
    for y in np.arange(y0, y1, step):
        for x in np.arange(x0 + (step / 2 if int(y / step) % 2 else 0), x1, step):
            c.drawCircle(float(x), float(y), step * 0.13, fillp(col))


def place(c, char, st, x, y, s, facing=1, front=None, back=None):
    c.save(); c.translate(x, y); c.scale(s * facing, s); c.translate(-char.GROUND[0], -char.GROUND[1])
    char.draw(c, st, front, back); c.restore()


def logo(c, cx, cy, size):
    f = skia.Font(TF, size)
    a, b = 'Stick', 'Oops'
    wa, wb = f.measureText(a), f.measureText(b)
    x = cx - (wa + wb) / 2
    sh = skia.Paint(AntiAlias=True); sh.setColor4f(skia.Color4f(0, 0, 0, 0.35)); sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 12))
    for txt, xx, col, rot in ((a, x, WHITE, -2.5), (b, x + wa + size * 0.02, YEL, 3.0)):
        blob = skia.TextBlob.MakeFromString(txt, f)
        w = f.measureText(txt)
        c.save(); c.translate(xx + w / 2, cy); c.rotate(rot); c.translate(-(xx + w / 2), -cy)
        c.drawTextBlob(blob, xx + 10, cy + 16, sh)
        c.drawTextBlob(blob, xx, cy, strokep(size * 0.20, INK, join='round'))
        c.drawTextBlob(blob, xx, cy, fillp(col))
        c.restore()


def pill(c, cx, cy, text, size, bg=INK, fg=WHITE):
    f = skia.Font(TF, size); w = f.measureText(text)
    r = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(cx - w / 2 - size * 0.8, cy - size * 0.95, cx + w / 2 + size * 0.8, cy + size * 0.5), size * 0.7, size * 0.7)
    c.drawRRect(r, fillp(bg))
    c.drawString(text, cx - w / 2, cy + size * 0.05, f, fillp(fg))


def banner(path):
    W, H = 2560, 1440
    surf = skia.Surface(W, H); c = surf.getCanvas()
    g = skia.Paint(AntiAlias=True)
    g.setShader(skia.GradientShader.MakeRadial((W / 2, H / 2), 1500, [C('#ffe27a').toColor(), C('#ffb703').toColor()]))
    c.drawRect(skia.Rect.MakeWH(W, H), g)
    rays(c, W / 2, H / 2, 36, 2200, C('#ffd23f', 0.0), C('#ffffff', 0.18))
    halftone(c, 0, 0, W, H, 46, C('#e09a00', 0.25))
    # comic panel band behind the safe area
    band = skia.Path(); band.moveTo(0, 470); band.lineTo(W, 430); band.lineTo(W, 1010); band.lineTo(0, 970); band.close()
    c.drawPath(band, fillp(C('#cfe8e1'))); c.drawPath(band, strokep(10))
    halftone(c, 0, 440, W, 1000, 54, C('#9fd0c3', 0.6))
    c.save(); c.clipPath(band, doAntiAlias=True)
    # grandson (left): smug, holding the policy
    kst = dict(arms={'b': dict(elbow=(318, 925), hand=(372, 1012), hand_shape='mitt', thumb=-1),
                     'f': dict(elbow=(604, 940), hand=(606, 1060), hand_shape='mitt', thumb=-1)}, brow_tilt=8)
    place(c, kid, kst, 650, 1215, 0.55, 1)
    # grandpa (right): shocked, hair straight up
    gst = dict(lid_up=44, lid_down=20, pupil_r=7.5, look=(-38, 6), brow_up=34, mouth=0.9, mouth_shape='O', o_at=(612, 716),
               hair=HAIR['up'], mirror=True, tilt=-5,
               arms={'b': dict(elbow=(418, 948), hand=(492, 888), hand_shape='mitt'),
                     'f': dict(elbow=(650, 950), hand=(716, 1010), hand_shape='mitt', thumb=-1)})
    place(c, gp, gst, 1885, 1222, 0.56, -1, front=lambda cc: [sweat_drop(cc, 300, 360, 1.1), sweat_drop(cc, 268, 470, 0.85)],
          back=lambda cc: gp.draw_cane(cc, (716, 1010), (770, 1368)))
    c.restore()
    c.drawPath(band, strokep(10))
    for (x, y, r) in ((1010, 560, 30), (1560, 590, 24), (1180, 905, 20), (1460, 880, 26)):
        sparkle(c, x, y, r, WHITE)
    logo(c, W / 2, 735, 170)
    pill(c, W / 2, 875, 'DARK COMEDY  •  UNEXPECTED TWISTS', 40)
    f = skia.Font(TF, 34); t = 'NEW SHORT EVERY DAY'; w = f.measureText(t)
    c.drawString(t, W / 2 - w / 2, 560, f, strokep(8, INK)); c.drawString(t, W / 2 - w / 2, 560, f, fillp(WHITE))
    img = np.ascontiguousarray(surf.makeImageSnapshot().toarray()[:, :, :3])
    cv2.imwrite(path, img, [cv2.IMWRITE_JPEG_QUALITY, 93])
    # previews: what desktop (2560x423) and phones (1546x423) show
    sa = img[508:931]
    cv2.imwrite(path.replace('.jpg', '_desktop_view.jpg'), cv2.resize(sa, (1280, 211)))
    cv2.imwrite(path.replace('.jpg', '_phone_view.jpg'), img[508:931, 507:2053])


def avatar(path):
    S = 800
    surf = skia.Surface(S, S); c = surf.getCanvas(); c.clear(skia.ColorTRANSPARENT)
    clip = skia.Path(); clip.addCircle(S / 2, S / 2, S / 2)
    c.save(); c.clipPath(clip, doAntiAlias=True)
    g = skia.Paint(AntiAlias=True); g.setShader(skia.GradientShader.MakeRadial((S / 2, S / 2), S * 0.7, [C('#ffe27a').toColor(), C('#ffb703').toColor()]))
    c.drawRect(skia.Rect.MakeWH(S, S), g)
    rays(c, S / 2, S / 2, 20, 900, C('#ffd23f', 0.0), C('#ffffff', 0.22))
    st = dict(arms={'b': dict(elbow=(388, 940), hand=(394, 1060), hand_shape='mitt'), 'f': dict(elbow=(604, 940), hand=(606, 1060), hand_shape='mitt')})
    place(c, kid, st, 410, 1290, 0.95, 1)
    c.restore()
    c.drawCircle(S / 2, S / 2, S / 2 - 10, strokep(20))
    img = surf.makeImageSnapshot().toarray()
    cv2.imwrite(path, np.ascontiguousarray(img))


if __name__ == '__main__':
    banner('deliver/StickOops banner 2560x1440.jpg')
    avatar('deliver/StickOops profile picture.png')
    print('ok')
