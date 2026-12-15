"""The divorce lawyer's office (Ep3), in the same flat-ink style as the living room."""
import math, skia
from toon import *
from scene import TF, W, H

WALL = C('#cfdcc7'); WALL2 = C('#c3d3bb'); WOOD = C('#a7683f'); WOOD_D = C('#7d4a2a'); WOOD_L = C('#c4875a')
FLOOR = C('#8f4d48'); FLOOR_L = C('#9e5a54')
DOOR = (1120, 560, 1400, 1505)          # door frame in world space (the husband bursts in here)
WIN = (600, 300, 1000, 860)             # window behind the lawyer
DESK = (440, 1292, 1110, 2400)          # desk: top surface at y=1292
BOOKS = [C(x) for x in ('#c0392b', '#2e5c9a', '#2f8f5b', '#d9a03a', '#6d3a8f', '#1f2a44', '#b5553a', '#3b7a8c')]


def font(sz):
    return skia.Font(TF, sz)


def draw_office(c, t, flash=0.0, door_open=0.0, bolt=0.0):
    # wall
    c.drawRect(skia.Rect.MakeLTRB(-500, -500, 1900, 1500), fillp(WALL))
    for x in range(-480, 1900, 120):
        c.drawRect(skia.Rect.MakeLTRB(x, -500, x + 56, 1240), fillp(WALL2))
    # wainscot
    c.drawRect(skia.Rect.MakeLTRB(-500, 1240, 1900, 1505), fillp(WOOD))
    for x in range(-460, 1900, 170):
        c.drawRoundRect(skia.Rect.MakeLTRB(x, 1270, x + 130, 1470), 8, 8, strokep(4, WOOD_D))
    c.drawRect(skia.Rect.MakeLTRB(-500, 1226, 1900, 1250), fillp(WOOD_L)); c.drawLine(-500, 1226, 1900, 1226, strokep(4)); c.drawLine(-500, 1250, 1900, 1250, strokep(4))
    # floor (carpet)
    c.drawRect(skia.Rect.MakeLTRB(-500, 1505, 1900, 2500), fillp(FLOOR))
    for y in (1580, 1690, 1830, 2000):
        c.drawLine(-500, y, 1900, y, strokep(3, FLOOR_L))
    c.drawRect(skia.Rect.MakeLTRB(-500, 1490, 1900, 1510), fillp(WOOD_D)); c.drawLine(-500, 1490, 1900, 1490, strokep(4)); c.drawLine(-500, 1510, 1900, 1510, strokep(4))
    bookshelf(c)
    diploma(c)
    window(c, flash, bolt)
    door(c, door_open)
    clock(c, t)


def bookshelf(c):
    x0, y0, x1, y1 = -40, 320, 380, 1240
    c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), fillp(WOOD_D)); c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), strokep(6))
    c.drawRect(skia.Rect.MakeLTRB(x0 + 20, y0 + 20, x1 - 20, y1 - 20), fillp(C('#5e3620')))
    shelves = [y0 + 20 + k * 225 for k in range(5)]
    k = 0
    for i in range(4):
        top, bot = shelves[i] + 18, shelves[i + 1]
        x = x0 + 30
        while x < x1 - 50:
            w = 34 + (k * 17) % 26; hgt = (bot - top) - (k * 23) % 50
            col = BOOKS[k % len(BOOKS)]
            lean = 7 if k % 9 == 4 else 0
            r = skia.Rect.MakeLTRB(x, bot - hgt, x + w, bot)
            c.save(); c.translate(x + w / 2, bot); c.rotate(lean); c.translate(-(x + w / 2), -bot)
            c.drawRect(r, fillp(col)); c.drawRect(r, strokep(4))
            c.drawLine(x + 6, bot - hgt + 22, x + w - 6, bot - hgt + 22, strokep(3, C('#f2d27a')))
            c.drawLine(x + 6, bot - 26, x + w - 6, bot - 26, strokep(3, C('#f2d27a')))
            c.restore()
            x += w + 4; k += 1
        c.drawRect(skia.Rect.MakeLTRB(x0 + 14, bot, x1 - 14, bot + 18), fillp(WOOD)); c.drawRect(skia.Rect.MakeLTRB(x0 + 14, bot, x1 - 14, bot + 18), strokep(4))


def diploma(c):
    x0, y0, x1, y1 = 420, 420, 575, 620
    c.drawRect(skia.Rect.MakeLTRB(x0 - 14, y0 - 14, x1 + 14, y1 + 14), fillp(C('#c9962e'))); c.drawRect(skia.Rect.MakeLTRB(x0 - 14, y0 - 14, x1 + 14, y1 + 14), strokep(5))
    c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), fillp(C('#fbf6e6'))); c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), strokep(3))
    f = font(28); tw = f.measureText('LAW')
    c.drawString('LAW', (x0 + x1) / 2 - tw / 2, y0 + 50, f, fillp(INK))
    for i in range(3): c.drawLine(x0 + 22, y0 + 82 + i * 22, x1 - 22 - (30 if i == 2 else 0), y0 + 82 + i * 22, strokep(3.5, C('#b9b2a0')))
    c.drawCircle(x1 - 40, y1 - 36, 20, fillp(C('#d63a3a'))); c.drawCircle(x1 - 40, y1 - 36, 20, strokep(3.5))


def window(c, flash, bolt):
    x0, y0, x1, y1 = WIN
    sky = skia.Paint(AntiAlias=True)
    top, bot = C('#2c3d6e'), C('#e59b67')
    if flash > 0.01:
        top = skia.Color4f(0.17 + 0.78 * flash, 0.24 + 0.72 * flash, 0.43 + 0.55 * flash, 1)
        bot = skia.Color4f(0.9 + 0.08 * flash, 0.61 + 0.35 * flash, 0.4 + 0.55 * flash, 1)
    sky.setShader(skia.GradientShader.MakeLinear([(0, y0), (0, y1)], [top.toColor(), bot.toColor()]))
    c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), sky)
    c.save(); c.clipRect(skia.Rect.MakeLTRB(x0, y0, x1, y1))
    for (bx, by, bw, bh) in ((640, 760, 70, 110), (720, 700, 60, 170), (790, 735, 80, 140), (880, 690, 55, 180), (940, 750, 70, 120)):
        c.drawRect(skia.Rect.MakeLTRB(bx, by, bx + bw, y1), fillp(C('#1e2747')))
        for wy in range(by + 18, y1 - 10, 30):
            for wx in range(bx + 10, bx + bw - 10, 20):
                c.drawRect(skia.Rect.MakeLTRB(wx, wy, wx + 8, wy + 12), fillp(C('#ffd56b', 0.85)))
    if bolt > 0.01:
        p = skia.Path(); pts = [(840, 300), (805, 430), (850, 450), (780, 620), (830, 640), (760, 860)]
        p.moveTo(*pts[0])
        for q in pts[1:]: p.lineTo(*q)
        c.drawPath(p, strokep(16, C('#ffffff', bolt), join='miter')); c.drawPath(p, strokep(7, C('#fff7b0', bolt), join='miter'))
    c.restore()
    # blinds: slats, half raised
    for k, y in enumerate(range(y0 + 10, y0 + 260, 26)):
        c.drawRect(skia.Rect.MakeLTRB(x0 - 6, y, x1 + 6, y + 16), fillp(C('#f1ead9'))); c.drawRect(skia.Rect.MakeLTRB(x0 - 6, y, x1 + 6, y + 16), strokep(3))
    c.drawRect(skia.Rect.MakeLTRB(x0 - 14, y0 + 266, x1 + 14, y0 + 286), fillp(C('#e3dac4'))); c.drawRect(skia.Rect.MakeLTRB(x0 - 14, y0 + 266, x1 + 14, y0 + 286), strokep(4))
    c.drawLine(x1 - 30, y0 + 286, x1 - 30, y0 + 470, strokep(3))
    c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), strokep(16, WHITE)); c.drawRect(skia.Rect.MakeLTRB(x0 - 8, y0 - 8, x1 + 8, y1 + 8), strokep(5))
    c.drawLine((x0 + x1) / 2, y0 + 286, (x0 + x1) / 2, y1, strokep(10, WHITE)); c.drawLine((x0 + x1) / 2, y0 + 286, (x0 + x1) / 2, y1, strokep(3))
    c.drawRect(skia.Rect.MakeLTRB(x0 - 26, y1, x1 + 26, y1 + 24), fillp(WHITE)); c.drawRect(skia.Rect.MakeLTRB(x0 - 26, y1, x1 + 26, y1 + 24), strokep(5))


def door(c, open_=0.0):
    x0, y0, x1, y1 = DOOR
    hall = skia.Paint(AntiAlias=True)
    hall.setShader(skia.GradientShader.MakeLinear([(0, y0), (0, y1)], [C('#fbe9c8').toColor(), C('#e2c28d').toColor()]))
    c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), hall)
    c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), strokep(16, WOOD_D)); c.drawRect(skia.Rect.MakeLTRB(x0 - 8, y0 - 8, x1 + 8, y1), strokep(5))
    # the door leaf swings open towards the room (hinge on the right)
    w = (x1 - x0) * (1 - 0.82 * open_)
    lx = x1 - w
    leaf = skia.Path(); leaf.moveTo(lx, y0 + 6 - 30 * open_); leaf.lineTo(x1, y0 + 6); leaf.lineTo(x1, y1); leaf.lineTo(lx, y1 + 40 * open_); leaf.close()
    c.drawPath(leaf, fillp(C('#9c5d34'))); c.drawPath(leaf, strokep(5))
    if open_ < 0.6:
        for (a, b) in ((0.16, 0.45), (0.55, 0.9)):
            px0 = lx + w * 0.18; px1 = x1 - w * 0.18
            c.drawRect(skia.Rect.MakeLTRB(px0, y0 + (y1 - y0) * a, px1, y0 + (y1 - y0) * b), strokep(4, WOOD_D))
        c.drawCircle(lx + w * 0.12, (y0 + y1) / 2 + 30, 13, fillp(C('#e4b84a'))); c.drawCircle(lx + w * 0.12, (y0 + y1) / 2 + 30, 13, strokep(4))


def clock(c, t):
    cx, cy, r = 220, 190, 70
    c.drawCircle(cx, cy, r, fillp(WHITE)); c.drawCircle(cx, cy, r, strokep(8))
    for k in range(12):
        a = math.radians(k * 30)
        c.drawLine(cx + math.cos(a) * (r - 14), cy + math.sin(a) * (r - 14), cx + math.cos(a) * (r - 6), cy + math.sin(a) * (r - 6), strokep(4))
    a = math.radians(-90 + int(t) * 6)
    c.drawLine(cx, cy, cx + math.cos(a) * (r - 18), cy + math.sin(a) * (r - 18), strokep(4, C('#d63a3a')))
    c.drawLine(cx, cy, cx + 30, cy - 22, strokep(7)); c.drawLine(cx, cy, cx - 6, cy - 48, strokep(6))


def chair(c):
    p = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(640, 860, 960, 1400), 60, 60)
    c.drawRRect(p, fillp(C('#7a2e2e'))); c.drawRRect(p, strokep(7))
    for (x, y) in ((700, 950), (800, 940), (900, 950), (700, 1060), (800, 1050), (900, 1060)):
        c.drawCircle(x, y, 9, fillp(C('#5a1f1f'))); c.drawCircle(x, y, 9, strokep(3))


def desk_back(c):
    """Things on the desk behind the characters' hands (lamp, papers)."""
    x0, y0, x1, _ = DESK
    # lamp
    c.drawRect(skia.Rect.MakeLTRB(1020, 1170, 1034, 1292), fillp(C('#c9a227'))); c.drawRect(skia.Rect.MakeLTRB(1020, 1170, 1034, 1292), strokep(4))
    c.drawOval(skia.Rect.MakeLTRB(985, 1276, 1070, 1300), fillp(C('#c9a227'))); c.drawOval(skia.Rect.MakeLTRB(985, 1276, 1070, 1300), strokep(4))
    sh = skia.Path(); sh.moveTo(950, 1180); sh.quadTo(1027, 1110, 1104, 1180); sh.close()
    c.drawPath(sh, fillp(C('#2f8f5b'))); c.drawPath(sh, strokep(5))
    glow = skia.Paint(AntiAlias=True)
    glow.setShader(skia.GradientShader.MakeRadial((1027, 1200), 170, [C('#fff2b0', 0.45).toColor(), C('#fff2b0', 0.0).toColor()]))
    c.drawCircle(1027, 1200, 170, glow)
    # papers
    for k, (px, py, rot) in enumerate(((470, 1272, -6), (500, 1268, 4))):
        c.save(); c.translate(px, py); c.rotate(rot)
        r = skia.Rect.MakeLTRB(-60, -22, 60, 22); c.drawRect(r, fillp(C('#fbfaf6'))); c.drawRect(r, strokep(4)); c.restore()


def desk_front(c):
    x0, y0, x1, y1 = DESK
    top = skia.Path(); top.moveTo(x0 - 30, y0); top.lineTo(x1 + 30, y0); top.lineTo(x1 + 50, y0 + 46); top.lineTo(x0 - 50, y0 + 46); top.close()
    c.drawPath(top, fillp(WOOD_L)); c.drawPath(top, strokep(6))
    c.drawRect(skia.Rect.MakeLTRB(x0 - 50, y0 + 46, x1 + 50, y1), fillp(WOOD)); c.drawRect(skia.Rect.MakeLTRB(x0 - 50, y0 + 46, x1 + 50, y1), strokep(6))
    for k in range(3):
        px0 = x0 - 20 + k * (x1 - x0 + 40) / 3
        c.drawRoundRect(skia.Rect.MakeLTRB(px0 + 18, y0 + 90, px0 + (x1 - x0 + 40) / 3 - 18, y0 + 420), 10, 10, strokep(5, WOOD_D))
    # name plate on the front edge
    pr = skia.Rect.MakeLTRB(640, y0 + 60, 910, y0 + 124)
    c.drawRect(pr, fillp(C('#d9b44a'))); c.drawRect(pr, strokep(5))
    f = font(36); txt = 'ATTORNEY'; tw = f.measureText(txt)
    c.drawString(txt, (pr.left() + pr.right()) / 2 - tw / 2, pr.bottom() - 18, f, fillp(INK))
