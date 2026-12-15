"""Animation library for the two-character comedy Shorts (owner's character style).
Everything is drawn as vectors with skia, so close-ups stay sharp."""
import math, json, subprocess, numpy as np, skia, soundfile as sf
import imageio_ffmpeg
from toon import *
from scene import draw_room, shadow, vignette, paper, TF, W, H

FPS = 30
SR = 48000
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()


# ------------------------------------------------------------------ easing and keyframes
def ease(u, kind='io'):
    u = min(1.0, max(0.0, u))
    if kind == 'lin': return u
    if kind == 'in': return u * u
    if kind == 'out': return 1 - (1 - u) ** 2
    if kind == 'snap': return 1 - (1 - u) ** 4
    if kind == 'back':
        s = 2.2; v = u - 1; return v * v * ((s + 1) * v + s) + 1
    if kind == 'io5': return u ** 3 * (u * (6 * u - 15) + 10)
    return u * u * (3 - 2 * u)


def lerp(a, b, u):
    if isinstance(a, (tuple, list, np.ndarray)):
        return tuple(lerp(x, y, u) for x, y in zip(a, b))
    return a + (b - a) * u


class Tr:
    """A value that moves: Tr(v0).to(t, value, dur, ease). Moves must not overlap."""
    def __init__(self, v0):
        self.v0 = v0; self.moves = []

    def to(self, t, v, dur=0.3, kind='io'):
        self.moves.append((t, dur, v, kind)); self.moves.sort(key=lambda m: m[0]); return self

    def at(self, t):
        v = self.v0
        for ts, dur, tgt, kind in self.moves:
            if t < ts: break
            u = 1.0 if dur <= 0 else (t - ts) / dur
            v = lerp(v, tgt, ease(u, kind))
        return v


def pulse(t, t0, dur, peak=1.0):
    """0 -> peak -> 0 bump."""
    if t < t0 or t > t0 + dur: return 0.0
    u = (t - t0) / dur
    return peak * math.sin(math.pi * u)


# ------------------------------------------------------------------ lip sync
class Mouths:
    """Mouth opening from the loudness of each character's own lines."""
    def __init__(self, placed):
        self.env = {}
        for who, t0, path in placed:
            x, sr = sf.read(path)
            hop = sr // 100
            n = len(x) // hop
            fr = x[:n * hop].reshape(n, hop)
            db = 20 * np.log10(np.sqrt((fr ** 2).mean(1)) + 1e-6)
            o = np.clip((db + 40) / 26, 0, 1)
            sm = np.zeros_like(o); a = 0.0
            for i, v in enumerate(o):                      # fast open, slower close
                a = a + (v - a) * (0.65 if v > a else 0.30); sm[i] = a
            self.env.setdefault(who, []).append((t0, sm))

    def at(self, who, t):
        for t0, sm in self.env.get(who, []):
            k = int((t - t0) * 100)
            if 0 <= k < len(sm):
                v = sm[k]
                return float(v * (0.86 + 0.14 * math.sin(t * 38)))   # small jaw chatter
        return 0.0


# ------------------------------------------------------------------ grandpa extras
def hair_path(base, L, th0, bend, amp, waves=1.6, phase=0.0):
    pts = []; x, y = base; th = math.radians(th0)
    n = 26
    for i in range(n + 1):
        s = i / n
        a = th + math.radians(bend) * s
        if i: x += math.cos(a) * L / n; y += math.sin(a) * L / n
        off = amp * math.sin(2 * math.pi * waves * s + phase) * min(1, s * 3)
        pts.append((x - math.sin(a) * off, y + math.cos(a) * off))
    return open_path(pts)


HAIR = dict(normal=(120, -80, 26, 7), perk=(150, -92, 4, 9), wilt=(165, -72, 175, 3), up=(165, -90, 0, 0))


def hair_mix(a, b, u):
    return tuple(x + (y - x) * u for x, y in zip(HAIR[a], HAIR[b]))


class GrandpaX(Grandpa):
    def draw_eye(self, c, k, st):
        d = st.get('dollar', 0.0)
        if d <= 0.01:
            return super().draw_eye(c, k, st)
        e = self.eyes[k]
        c.drawPath(ellipse_path(e['cx'], e['cy'], e['rx'], e['ry']), fillp(WHITE))
        f = skia.Font(TF, 150)
        tw = f.measureText('$')
        c.save(); c.translate(e['cx'], e['cy']); c.scale(d * (-1 if st.get('mirror') else 1), d)
        blob = skia.TextBlob.MakeFromString('$', f)
        c.drawTextBlob(blob, -tw / 2, 52, strokep(13, INK))
        c.drawTextBlob(blob, -tw / 2, 52, fillp(C('#2bb35c')))
        c.restore()
        c.drawPath(ellipse_path(e['cx'], e['cy'], e['rx'], e['ry']), strokep(e['rim_w'] + 0.4))

    def draw_head(self, c, st):
        h = st.get('hair')
        if h is not None:
            L, th0, bend, amp = h
            self.one_hair = hair_path((548, 186), L, th0 + st.get('hair_wob', 0), bend, amp, phase=st.get('hair_phase', 0))
        super().draw_head(c, st)


def sweat_drop(c, x, y, s, col=C('#8fd3ff')):
    d = skia.Path(); d.moveTo(x, y - 34 * s); d.cubicTo(x + 22 * s, y - 2 * s, x + 18 * s, y + 18 * s, x, y + 18 * s)
    d.cubicTo(x - 18 * s, y + 18 * s, x - 22 * s, y - 2 * s, x, y - 34 * s)
    c.drawPath(d, fillp(col)); c.drawPath(d, strokep(4.5 * max(0.6, s)))
    c.drawCircle(x - 6 * s, y + 2 * s, 4 * s, fillp(WHITE))


# ------------------------------------------------------------------ props
def phone(c, cx, cy, s=1.0, tilt=-8):
    """Phone held up showing the 'bride': a rich old lady with pearls and sunglasses."""
    c.save(); c.translate(cx, cy); c.rotate(tilt); c.scale(s, s)
    body = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-70, -125, 70, 125), 22, 22)
    c.drawRRect(body, fillp(C('#2b2d38'))); c.drawRRect(body, strokep(6))
    scr = skia.Rect.MakeLTRB(-58, -108, 58, 108)
    sky = skia.Paint(AntiAlias=True)
    sky.setShader(skia.GradientShader.MakeLinear([(0, -108), (0, 108)], [C('#ffd6f0').toColor(), C('#ffeccc').toColor()]))
    c.drawRect(scr, sky)
    c.save(); c.clipRect(scr)
    # lady
    dress = skia.Path(); dress.moveTo(-60, 108); dress.cubicTo(-55, 40, 55, 40, 60, 108); dress.close()
    c.drawPath(dress, fillp(C('#8e44ad'))); c.drawPath(dress, strokep(4))
    bun = cloud_path(0, -70, 92, 56, 3, 9); c.drawPath(bun, fillp(C('#d9d9e3'))); c.drawPath(bun, strokep(4))
    c.drawOval(skia.Rect.MakeLTRB(-36, -60, 36, 34), fillp(C('#f7e1d3'))); c.drawOval(skia.Rect.MakeLTRB(-36, -60, 36, 34), strokep(4.5))
    for sx in (-15, 15):
        c.drawOval(skia.Rect.MakeLTRB(sx - 14, -28, sx + 14, -10), fillp(C('#1d1d24')))
    c.drawLine(-2, -20, 2, -20, strokep(4))
    m = skia.Path(); m.moveTo(-12, 10); m.quadTo(0, 20, 12, 10); c.drawPath(m, strokep(5, C('#d63a5a')))
    for i in range(9):
        a = math.radians(200 + i * 17.5)
        c.drawCircle(math.cos(a) * 30, 44 + math.sin(a) * -14 + 10, 5.5, fillp(WHITE)); c.drawCircle(math.cos(a) * 30, 44 + math.sin(a) * -14 + 10, 5.5, strokep(2))
    c.restore()
    f = skia.Font(TF, 30)
    c.drawString('$$$', -30, 95, f, fillp(C('#1f9e4f')))
    c.drawRect(scr, strokep(4))
    c.restore()


def sparkle(c, x, y, r, col=C('#ffe066')):
    p = skia.Path(); p.moveTo(x, y - r); p.quadTo(x, y, x + r, y); p.quadTo(x, y, x, y + r); p.quadTo(x, y, x - r, y); p.quadTo(x, y, x, y - r)
    c.drawPath(p, fillp(col)); c.drawPath(p, strokep(max(2, r * 0.12)))


def puff(c, x, y, r, alpha=1.0):
    p = cloud_path(x, y, r * 2.2, r, 3, int(x) % 7)
    c.drawPath(p, fillp(C('#ffffff', 0.9 * alpha))); c.drawPath(p, strokep(4, C('#111111', alpha)))


# ------------------------------------------------------------------ overlays
def text_line(c, words, keys, cx, y, size, scale=1.0, alpha=1.0, key_col=C('#ffd54a')):
    font = skia.Font(TF, size)
    sp = font.measureText(' ')
    ws = [font.measureText(w) for w in words]
    total = sum(ws) + sp * (len(words) - 1)
    c.save(); c.translate(cx, y); c.scale(scale, scale)
    x = -total / 2
    for w, k, ww in zip(words, keys, ws):
        blob = skia.TextBlob.MakeFromString(w, font)
        sh = skia.Paint(AntiAlias=True); sh.setColor4f(skia.Color4f(0, 0, 0, 0.35 * alpha)); sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 8))
        c.drawTextBlob(blob, x + 4, 9, sh)
        c.drawTextBlob(blob, x, 0, strokep(size * 0.17, skia.Color4f(0.06, 0.06, 0.06, alpha), join='round'))
        col = key_col if k else WHITE
        c.drawTextBlob(blob, x, 0, fillp(skia.Color4f(col.fR, col.fG, col.fB, alpha)))
        x += ww + sp
    c.restore()
    return total * scale


def pop_scale(age):
    if age < 0: return 0.0
    if age < 0.07: return 0.6 + 0.55 * ease(age / 0.07, 'out')
    if age < 0.18: return 1.15 - 0.15 * ease((age - 0.07) / 0.11, 'io')
    return 1.0


def captions(c, t, groups, y=1470, size=104):
    for i, g in enumerate(groups):
        nxt = groups[i + 1]['t0'] if i + 1 < len(groups) else 1e9
        end = min(nxt - 0.02, g['t1'] + 0.45)          # never two captions on screen at once
        if g['t0'] - 0.02 <= t < end:
            s = pop_scale(t - g['t0'] + 0.02)
            font = skia.Font(TF, size)
            wid = sum(font.measureText(w) for w in g['words']) + font.measureText(' ') * (len(g['words']) - 1)
            fit = min(1.0, 900 / max(1, wid))
            text_line(c, g['words'], g['keys'], W / 2, y, size * fit, s)


def hook_banner(c, t, text, t0=0.12, t1=2.75):
    if t < t0 or t > t1 + 0.35: return
    age = t - t0
    s = 0.0 if age < 0 else (1.0 if age > 0.3 else ease(age / 0.3, 'back'))
    dy = 0.0
    if t > t1: dy = -260 * ease((t - t1) / 0.35, 'in')
    font = skia.Font(TF, 74)
    tw = font.measureText(text)
    c.save(); c.translate(W / 2, 250 + dy); c.rotate(-3); c.scale(s, s)
    r = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-tw / 2 - 46, -70, tw / 2 + 46, 38), 26, 26)
    shp = skia.Paint(AntiAlias=True); shp.setColor4f(skia.Color4f(0, 0, 0, 0.3)); shp.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 10))
    c.save(); c.translate(6, 10); c.drawRRect(r, shp); c.restore()
    c.drawRRect(r, fillp(C('#ff3b5c'))); c.drawRRect(r, strokep(7))
    blob = skia.TextBlob.MakeFromString(text, font)
    c.drawTextBlob(blob, -tw / 2, 0, strokep(10, INK, join='round')); c.drawTextBlob(blob, -tw / 2, 0, fillp(WHITE))
    c.restore()


def subscribe_pop(c, t, t0, y=1640):
    if t < t0: return
    age = t - t0
    s = ease(age / 0.3, 'back') if age < 0.3 else 1.0 + 0.04 * math.sin(age * 9)
    font = skia.Font(TF, 70)
    txt = 'SUBSCRIBE'; tw = font.measureText(txt)
    c.save(); c.translate(W / 2, y); c.scale(s, s)
    r = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-tw / 2 - 46, -68, tw / 2 + 122, 34), 50, 50)
    c.drawRRect(r, fillp(C('#ff1f1f'))); c.drawRRect(r, strokep(7))
    blob = skia.TextBlob.MakeFromString(txt, font)
    c.drawTextBlob(blob, -tw / 2 - 6, 0, fillp(WHITE))
    bx = tw / 2 + 52; by = -16                         # bell
    bell = skia.Path(); bell.moveTo(bx - 20, by + 18); bell.cubicTo(bx - 20, by - 26, bx + 20, by - 26, bx + 20, by + 18); bell.close()
    c.drawPath(bell, fillp(WHITE)); c.drawCircle(bx, by + 24, 6, fillp(WHITE))
    c.restore()


def grade(c, t, dark, focus, red=0.0, flash=0.0):
    """Mood light: darker room with a pool of light on the face (suspense), red tint, white flash."""
    if dark > 0.001:
        p = skia.Paint(AntiAlias=True)
        p.setShader(skia.GradientShader.MakeRadial(focus, 1050, [skia.Color4f(0.08, 0.03, 0.2, 0.0).toColor(),
                                                                 skia.Color4f(0.08, 0.03, 0.2, 0.12 * dark).toColor(),
                                                                 skia.Color4f(0.06, 0.02, 0.16, 0.85 * dark).toColor()], [0.30, 0.55, 1.0]))
        c.drawRect(skia.Rect.MakeWH(W, H), p)
    if red > 0.001:
        q = skia.Paint(AntiAlias=True); q.setColor4f(skia.Color4f(0.9, 0.05, 0.1, 0.22 * red)); q.setBlendMode(skia.BlendMode.kMultiply)
        c.drawRect(skia.Rect.MakeWH(W, H), q)
    if flash > 0.001:
        q = skia.Paint(AntiAlias=True); q.setColor4f(skia.Color4f(1, 1, 1, 0.85 * flash)); c.drawRect(skia.Rect.MakeWH(W, H), q)


# ------------------------------------------------------------------ render
def render(draw_frame, dur, out, preset='medium', crf=16):
    n = int(round(dur * FPS))
    cmd = [FFMPEG, '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-an', '-c:v', 'libx264', '-preset', preset, '-crf', str(crf), '-pix_fmt', 'yuv420p', '-profile:v', 'high',
           '-movflags', '+faststart', out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    surf = skia.Surface(W, H)
    for i in range(n):
        c = surf.getCanvas(); c.clear(skia.ColorWHITE)
        draw_frame(c, i / FPS)
        p.stdin.write(surf.makeImageSnapshot().toarray().tobytes())
    p.stdin.close(); p.wait()
    return n


def still(draw_frame, t, path):
    surf = skia.Surface(W, H); c = surf.getCanvas(); c.clear(skia.ColorWHITE); draw_frame(c, t)
    import cv2
    cv2.imwrite(path, np.ascontiguousarray(surf.makeImageSnapshot().toarray()[:, :, :3]))
