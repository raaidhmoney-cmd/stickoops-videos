"""Shared Mike & Linda helpers (Ep8+): timeline, camera with punches/shakes, place_char, couch layout, phones."""
import json, math, numpy as np, skia
from anim_lib import *
from chars4 import Mike, Linda
from scene4 import couch_back, couch_front
from scene import draw_room
import sound_lib as S
import ep04 as E4

W, H, FPS = 1080, 1920, 30
LX, LY, LS = 300, 1662, 0.62
MX, MY, MS = 792, 1662, 0.64
TWO = (560, 1120, 1420)
L_CU = (390, 1105, 900)
M_CU = (742, 1100, 860)


class Ep:
    def __init__(self, vdir):
        self.vdir = vdir
        self.lines = json.load(open(f'{vdir}/lines.json'))
        self.START, self.END = {}, {}

    def say(self, lid, t):
        self.START[lid] = t; self.END[lid] = t + self.lines[lid]['dur']; return self.END[lid]

    def wt(self, lid, word):
        for w, s, e in self.lines[lid]['words']:
            if w.lower().strip('.,!?\'"').startswith(word.lower()): return self.START[lid] + s
        raise KeyError((lid, word))

    def finish(self, skip_mouth=()):
        self.mouths = Mouths([(self.lines[l]['who'], self.START[l], f'{self.vdir}/{l}.wav') for l in self.START if l not in skip_mouth])
        g = []
        for l in self.START:
            for gg in self.lines[l]['groups']:
                g.append(dict(words=gg['words'], keys=gg['keys'], t0=self.START[l] + gg['t0'], t1=self.START[l] + gg['t1']))
        self.groups = sorted(g, key=lambda x: x['t0'])


class Cam:
    def __init__(self, start):
        self.tr = Tr(start); self.punch = []; self.shakes = []

    def cut(self, t, a, b, until):
        self.tr.to(t, a, 0.0); self.tr.to(t + 0.01, b, max(0.05, until - t - 0.02), 'io'); return self

    def at(self, t):
        cx, cy, h = self.tr.at(t)
        if h >= 1100:                                   # wide shots show the whole seated bodies
            cy += 0.12 * h; h *= 1.15
        p = 1.0
        for t0, a in self.punch:
            if t >= t0: p += a * math.exp(-(t - t0) / 0.12) * min(1, (t - t0) / 0.05 + 0.3)
        sx = sy = 0.0
        for t0, amp, d in self.shakes:
            if t0 <= t < t0 + d:
                k = (1 - (t - t0) / d) ** 2
                sx += amp * k * math.sin(t * 91); sy += amp * k * math.cos(t * 77)
        return cx, cy, h / p, sx, sy


def blink(t, times, d=0.16):
    for b in times:
        if b <= t < b + d: return math.sin(math.pi * (t - b) / d)
    return 0.0


def wp(pt, X, Y, Sc, F=1):
    return (X + (pt[0] - 501.0) * Sc * F, Y + (pt[1] - 1372.0) * Sc)


def place_char(c, char, st, x, y, s, facing=1):
    c.save(); c.translate(x, y); c.scale(s * facing, s); c.translate(-char.GROUND[0], -char.GROUND[1])
    char.draw(c, st, None, None); c.restore()


def room(c, cam, t, linda, lst, mike, mst, extra_back=None, extra_front=None, extra_mid=None):
    cx, cy, h, sx, sy = cam.at(t)
    z = H / h
    c.save(); c.translate(W / 2 + sx, H / 2 + sy); c.scale(z, z); c.translate(-cx, -cy)
    draw_room(c)
    if extra_back: extra_back(c)
    couch_back(c)
    couch_front(c)
    place_char(c, linda, lst, LX, LY, LS, 1)
    place_char(c, mike, mst, MX, MY, MS, -1)
    if extra_mid: extra_mid(c)
    if extra_front: extra_front(c)
    c.restore()


def phone_body(c, w=140, h=250):
    body = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2), w * 0.16, w * 0.16)
    c.drawRRect(body, fillp(C('#2b2d38'))); c.drawRRect(body, strokep(7))


def sweat(c, t0, t, X, Y, Sc, n=4):
    if t < t0: return
    a = t - t0
    for i, (dx, dy) in enumerate(((-250, -380), (220, -420), (-300, -250), (260, -300))[:n]):
        u = ((a * 1.1 + i * 0.27) % 1.0)
        sweat_drop(c, X + dx * Sc, Y - 700 * Sc + dy * 0.3 + 110 * u, 1.0)


def finish_frame(c, t, ep, hook_txt, t_freeze, dark=0.0, red=0.0, flash=0.0, cap_y=1560):
    E4.warm_grade(c)
    if t >= t_freeze:
        red = 0.5; flash = max(flash, max(0.0, 1 - (t - t_freeze) / 0.1))
    grade(c, t, dark, (560, 900), red, flash)
    vignette(c, 0.22)
    E4.hook(c, t, hook_txt, 0.0, 2.2)
    if t < t_freeze:
        captions(c, t, ep.groups, y=cap_y)
    E4.end_card(c, t)


R = np.random.default_rng(80)
SR = 48000


def _n(x): return (x / (np.sqrt(np.mean(x[np.abs(x) > np.abs(x).max() * 0.05] ** 2)) + 1e-9)).astype(np.float32)


def vibrate():
    n = int(1.2 * SR); tt = np.arange(n) / SR
    gate = ((tt % 0.6) < 0.4).astype(float)
    x = np.sin(2 * np.pi * 150 * tt) * (0.6 + 0.4 * np.sign(np.sin(2 * np.pi * 37 * tt))) * gate
    return _n(x), 0.0


def phone_ring():
    n = int(1.6 * SR); tt = np.arange(n) / SR
    gate = ((tt % 0.8) < 0.5).astype(float)
    x = (np.sin(2 * np.pi * 880 * tt) + np.sin(2 * np.pi * 1320 * tt)) * gate * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 20 * tt)))
    return _n(x), 0.0


def sparkle():
    n = int(0.8 * SR); tt = np.arange(n) / SR
    x = sum(np.sin(2 * np.pi * f * tt) * np.exp(-(tt - d) * 10) * (tt > d) for f, d in ((2093, 0), (2637, 0.08), (3136, 0.16), (4186, 0.24)))
    return _n(x), 0.0


def phone_voice(path, out):
    import soundfile as sf
    from scipy.signal import butter, sosfilt
    x, sr = sf.read(path)
    if x.ndim > 1: x = x.mean(1)
    sos = butter(4, [320, 3400], 'bandpass', fs=sr, output='sos')
    y = np.tanh(sosfilt(sos, x) * 2.2) * 0.7
    sf.write(out, (y + R.standard_normal(len(y)) * 0.004).astype(np.float32), sr)


S.SOUNDS.update(vibrate=vibrate, phone_ring=phone_ring, sparkle=sparkle, doorbell=E4.doorbell)
