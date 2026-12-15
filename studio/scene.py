import skia, numpy as np, math, cv2
from toon import *
FONT = '/root/.claude/skills/synced/a95940af-8934-462a-9c20-43c52aabc0b4_064d4247-8b58-43a2-8ee9-de35ac236e06/toon2d-shorts/toon2d/fonts/Poppins-ExtraBold.ttf'
TF = skia.Typeface.MakeFromFile(FONT)
W, H = 1080, 1920

def draw_room(c):
    c.drawRect(skia.Rect.MakeLTRB(-400, -400, W + 900, H + 400), fillp(C('#cfe8e1')))
    # wallpaper dots
    for y in range(60, 1200, 90):
        for x in range(30 + (y // 90 % 2) * 45 - 450, W + 900, 90):
            c.drawCircle(x, y, 5, fillp(C('#bddcd3')))
    c.drawRect(skia.Rect.MakeLTRB(-400, 1190, W + 900, 1500), fillp(C('#b4d8ce')))
    for x in range(40 - 450, W + 900, 150):
        c.drawRoundRect(skia.Rect.MakeLTRB(x, 1225, x + 110, 1460), 10, 10, strokep(4, C('#93c3b6')))
    c.drawRect(skia.Rect.MakeLTRB(-400, 1172, W + 900, 1192), fillp(C('#e9f5f1'))); c.drawLine(-400, 1172, W + 900, 1172, strokep(4)); c.drawLine(-400, 1192, W + 900, 1192, strokep(4))
    c.drawRect(skia.Rect.MakeLTRB(-400, 1500, W + 900, H + 400), fillp(C('#e6c597')))
    for y, a in ((1560, 0), (1640, 1), (1740, 0), (1860, 1)):
        c.drawLine(-400, y, W + 900, y, strokep(3.5, C('#d3ad78')))
        for x in range(120 + a * 160 - 640, W + 900, 320): c.drawLine(x, y, x + 6, y + (80 if y < 1800 else 120), strokep(3, C('#d3ad78')))
    c.drawRect(skia.Rect.MakeLTRB(-400, 1470, W + 900, 1502), fillp(C('#f6f1e6'))); c.drawLine(-400, 1470, W + 900, 1470, strokep(4)); c.drawLine(-400, 1502, W + 900, 1502, strokep(5))
    # doorway (right, off-frame in the usual shots)
    dx0, dy0, dx1, dy1 = 1170, 560, 1470, 1500
    c.drawRect(skia.Rect.MakeLTRB(dx0, dy0, dx1, dy1), fillp(C('#f4e6cf')))
    hall = skia.Paint(AntiAlias=True)
    hall.setShader(skia.GradientShader.MakeLinear([(0, dy0), (0, dy1)], [C('#fbe9c8').toColor(), C('#e9cf9f').toColor()]))
    c.drawRect(skia.Rect.MakeLTRB(dx0 + 18, dy0 + 18, dx1 - 18, dy1), hall)
    c.drawRect(skia.Rect.MakeLTRB(dx0, dy0, dx1, dy1), strokep(14, C('#b07d4b'))); c.drawRect(skia.Rect.MakeLTRB(dx0 - 7, dy0 - 7, dx1 + 7, dy1), strokep(5))
    door = skia.Path(); door.moveTo(dx1, dy0); door.lineTo(dx1 + 120, dy0 + 40); door.lineTo(dx1 + 120, dy1 + 20); door.lineTo(dx1, dy1); door.close()
    c.drawPath(door, fillp(C('#c48c55'))); c.drawPath(door, strokep(5))
    c.drawCircle(dx1 + 100, (dy0 + dy1) / 2 + 30, 10, fillp(C('#f2c230'))); c.drawCircle(dx1 + 100, (dy0 + dy1) / 2 + 30, 10, strokep(4))
    # window
    wx0, wy0, wx1, wy1 = 70, 300, 430, 820
    sky = skia.Paint(AntiAlias=True)
    sky.setShader(skia.GradientShader.MakeLinear([(0, wy0), (0, wy1)], [C('#8fd0f2').toColor(), C('#d9f1fb').toColor()]))
    c.drawRect(skia.Rect.MakeLTRB(wx0, wy0, wx1, wy1), sky)
    for (x, y, s) in ((170, 420, 1.0), (330, 560, 0.8)):
        cl = cloud_path(x, y, 120 * s, 46 * s, 3, int(x)); c.drawPath(cl, fillp(WHITE))
    c.drawCircle(360, 380, 34, fillp(C('#ffe27a')))
    c.drawRect(skia.Rect.MakeLTRB(wx0, wy0, wx1, wy1), strokep(14, C('#ffffff'))); c.drawRect(skia.Rect.MakeLTRB(wx0 - 7, wy0 - 7, wx1 + 7, wy1 + 7), strokep(5))
    c.drawLine((wx0 + wx1) / 2, wy0, (wx0 + wx1) / 2, wy1, strokep(12, WHITE)); c.drawLine(wx0, (wy0 + wy1) / 2, wx1, (wy0 + wy1) / 2, strokep(12, WHITE))
    c.drawRect(skia.Rect.MakeLTRB(wx0 - 25, wy1, wx1 + 25, wy1 + 26), fillp(WHITE)); c.drawRect(skia.Rect.MakeLTRB(wx0 - 25, wy1, wx1 + 25, wy1 + 26), strokep(5))
    for side in (0, 1):
        x0 = wx0 - 60 if side == 0 else wx1 - 10
        cp = skia.Path(); cp.moveTo(x0, wy0 - 40); cp.lineTo(x0 + 70, wy0 - 40)
        cp.cubicTo(x0 + 60, wy0 + 200, x0 + 85, wy1 - 100, x0 + 80, wy1 + 70); cp.lineTo(x0 - 5, wy1 + 70)
        cp.cubicTo(x0 + 5, wy1 - 150, x0 - 10, wy0 + 200, x0, wy0 - 40); cp.close()
        c.drawPath(cp, fillp(C('#f3a48e'))); c.drawPath(cp, strokep(5))
        for k in (1, 2): c.drawLine(x0 + 23 * k, wy0, x0 + 26 * k, wy1 + 40, strokep(3, C('#d98670')))
    c.drawRoundRect(skia.Rect.MakeLTRB(wx0 - 90, wy0 - 52, wx1 + 90, wy0 - 34), 9, 9, fillp(C('#9b6a43'))); c.drawRoundRect(skia.Rect.MakeLTRB(wx0 - 90, wy0 - 52, wx1 + 90, wy0 - 34), 9, 9, strokep(4))
    # picture frame
    fx0, fy0, fx1, fy1 = 700, 380, 940, 640
    c.drawRect(skia.Rect.MakeLTRB(fx0, fy0, fx1, fy1), fillp(C('#c48c55'))); c.drawRect(skia.Rect.MakeLTRB(fx0, fy0, fx1, fy1), strokep(5))
    c.drawRect(skia.Rect.MakeLTRB(fx0 + 22, fy0 + 22, fx1 - 22, fy1 - 22), fillp(C('#fff4dc'))); c.drawRect(skia.Rect.MakeLTRB(fx0 + 22, fy0 + 22, fx1 - 22, fy1 - 22), strokep(4))
    c.save(); c.clipRect(skia.Rect.MakeLTRB(fx0 + 24, fy0 + 24, fx1 - 24, fy1 - 24))
    hill = skia.Path(); hill.moveTo(fx0, fy1 - 60); hill.quadTo(fx0 + 90, fy0 + 120, fx0 + 170, fy1 - 80); hill.quadTo(fx0 + 210, fy1 - 110, fx1, fy1 - 70); hill.lineTo(fx1, fy1); hill.lineTo(fx0, fy1); hill.close()
    c.drawPath(hill, fillp(C('#8cc084'))); c.drawPath(hill, strokep(4)); c.drawCircle(fx1 - 75, fy0 + 75, 24, fillp(C('#f6b25a'))); c.drawCircle(fx1 - 75, fy0 + 75, 24, strokep(4))
    c.restore()
    c.drawLine((fx0 + fx1) / 2, fy0, (fx0 + fx1) / 2 - 60, fy0 - 60, strokep(3)); c.drawLine((fx0 + fx1) / 2, fy0, (fx0 + fx1) / 2 + 60, fy0 - 60, strokep(3)); c.drawCircle((fx0 + fx1) / 2, fy0 - 62, 7, fillp(INK))
    # lamp (right) and plant (left)
    c.drawLine(1010, 900, 1010, 1505, strokep(16)); c.drawLine(1010, 900, 1010, 1505, strokep(8, C('#e9b44c')))
    sh = skia.Path(); sh.moveTo(950, 900); sh.lineTo(1070, 900); sh.lineTo(1045, 780); sh.lineTo(975, 780); sh.close()
    c.drawPath(sh, fillp(C('#ffd36b'))); c.drawPath(sh, strokep(5))
    c.drawOval(skia.Rect.MakeLTRB(965, 1490, 1060, 1525), fillp(C('#6b5a4a'))); c.drawOval(skia.Rect.MakeLTRB(965, 1490, 1060, 1525), strokep(4))
    for a, l in ((-70, 170), (-100, 200), (-125, 160), (-50, 150), (-150, 120), (-30, 120)):
        x2 = 95 + l * math.cos(math.radians(a)); y2 = 1420 + l * math.sin(math.radians(a))
        lf = skia.Path(); lf.moveTo(95, 1420); lf.quadTo((95 + x2) / 2 + 30, (1420 + y2) / 2, x2, y2); lf.quadTo((95 + x2) / 2 - 30, (1420 + y2) / 2, 95, 1420)
        c.drawPath(lf, fillp(C('#5fae6a'))); c.drawPath(lf, strokep(4))
    pot = skia.Path(); pot.moveTo(40, 1410); pot.lineTo(150, 1410); pot.lineTo(135, 1530); pot.lineTo(55, 1530); pot.close()
    c.drawPath(pot, fillp(C('#e0855e'))); c.drawPath(pot, strokep(5))

def shadow(c, x, y, w):
    p = skia.Paint(AntiAlias=True); p.setColor4f(skia.Color4f(0.15, 0.25, 0.25, 0.22)); p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 6))
    c.drawOval(skia.Rect.MakeLTRB(x - w / 2, y - 14, x + w / 2, y + 14), p)

def place(c, char, st, x, y, s, facing=1, front=None, back=None):
    c.save(); c.translate(x, y); c.scale(s * facing, s); c.translate(-char.GROUND[0], -char.GROUND[1])
    char.draw(c, st, front, back); c.restore()

def vignette(c, strength=0.28):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial((W / 2, H * 0.52), H * 0.78, [skia.Color4f(0, 0, 0, 0).toColor(), skia.Color4f(0.05, 0.1, 0.12, strength).toColor()], [0.55, 1.0]))
    c.drawRect(skia.Rect.MakeWH(W, H), p)

def paper(c, x0, y0, w, h, tilt=-6):
    c.save(); c.translate(x0 + w / 2, y0 + h / 2); c.rotate(tilt); c.translate(-(x0 + w / 2), -(y0 + h / 2))
    r = skia.Rect.MakeXYWH(x0, y0, w, h)
    c.drawRect(r, fillp(WHITE)); c.drawRect(r, strokep(6))
    for i, t in enumerate(('LIFE', 'INSURANCE')):
        f = skia.Font(TF, 34); tw = f.measureText(t)
        if tw > w - 30: f = skia.Font(TF, 34 * (w - 30) / tw); tw = f.measureText(t)
        c.drawString(t, x0 + (w - tw) / 2, y0 + 50 + i * 38, f, fillp(C('#1f3c6e')))
    for i in range(4): c.drawLine(x0 + 24, y0 + 115 + i * 22, x0 + w - 24 - (40 if i == 3 else 0), y0 + 115 + i * 22, strokep(5, C('#b9c3cf')))
    f2 = skia.Font(TF, 58)
    c.save(); c.translate(x0 + w / 2, y0 + h - 40); c.rotate(-10)
    tw = f2.measureText('ME!'); c.drawString('ME!', -tw / 2, 20, f2, fillp(C('#e23b3b')))
    c.drawOval(skia.Rect.MakeLTRB(-tw / 2 - 18, -42, tw / 2 + 18, 38), strokep(5, C('#e23b3b')))
    c.restore(); c.restore()

def text_blob(txt, size):
    f = skia.Font(TF, size); return f, f.measureText(txt)

def caption(c, words, y, size=84, col_key=C('#ffd54a')):
    """words: list of (text, is_key). Draws centred, white with black outline and soft shadow."""
    font = skia.Font(TF, size)
    widths = [font.measureText(w + ' ') for w, _ in words]
    total = sum(widths) - font.measureText(' ')
    x = (W - total) / 2
    for (w, key), ww in zip(words, widths):
        blob = skia.TextBlob.MakeFromString(w, font)
        sh = skia.Paint(AntiAlias=True); sh.setColor4f(skia.Color4f(0, 0, 0, 0.35)); sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 8))
        c.drawTextBlob(blob, x + 4, y + 8, sh)
        c.drawTextBlob(blob, x, y, strokep(size * 0.16, INK, join='round'))
        c.drawTextBlob(blob, x, y, fillp(col_key if key else WHITE))
        x += ww

def to_bgr(surf):
    return np.ascontiguousarray(surf.makeImageSnapshot().toarray()[:, :, :3])
