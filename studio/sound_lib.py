"""Sound effects and music, all synthesised (nothing downloaded), plus the final mix at -14 LUFS."""
import sys, math, numpy as np, soundfile as sf, pyloudnorm as pyln
sys.path.insert(0, '/root/.claude/skills/synced/a95940af-8934-462a-9c20-43c52aabc0b4_064d4247-8b58-43a2-8ee9-de35ac236e06/toon2d-shorts')
from toon2d import sfx as T, music as M

SR = 48000
rng = np.random.default_rng(7)


def _norm(x):
    return (x / (np.sqrt(np.mean(x[np.abs(x) > np.abs(x).max() * 0.05] ** 2)) + 1e-9)).astype(np.float32)


def kaching():
    n = int(1.1 * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for t0 in (0.0, 0.05):
        i0 = int(t0 * SR); m = int(0.035 * SR)
        x[i0:i0 + m] += rng.standard_normal(m) * np.exp(-np.arange(m) / SR / 0.007) * 0.8
    i0 = int(0.09 * SR); tt = t[:n - i0]
    bell = sum(a * np.sin(2 * np.pi * f * tt) * np.exp(-tt / d) for f, a, d in ((2093, 1, 0.42), (3136, 0.55, 0.3), (4186, 0.4, 0.2), (5274, 0.25, 0.14), (6272, 0.15, 0.1)))
    x[i0:] += bell
    return _norm(x), 0.09


def twinkle():
    n = int(0.9 * SR); x = np.zeros(n)
    for k, f in enumerate((2637, 3136, 3951, 4699, 5274)):
        i0 = int(k * 0.09 * SR); tt = np.arange(n - i0) / SR
        x[i0:] += 0.6 * np.sin(2 * np.pi * f * tt) * np.exp(-tt / 0.12)
    return _norm(x), 0.0


def sad_trombone():
    notes = [(196.0, 0.36), (185.0, 0.36), (174.6, 0.36), (164.8, 1.15)]
    out = []
    for i, (f0, d) in enumerate(notes):
        n = int(d * SR); t = np.arange(n) / SR
        vib = 1 + (0.022 * np.sin(2 * np.pi * 5.6 * t) * np.clip((t - 0.15) / 0.2, 0, 1) if i == 3 else 0)
        ph = 2 * np.pi * np.cumsum(f0 * vib) / SR
        env = np.clip(t / 0.03, 0, 1) * np.clip((d - t) / 0.08, 0, 1)
        wah = 0.35 + 0.65 * np.sin(np.pi * np.clip(t / min(d, 0.36), 0, 1))
        y = sum((1.0 / k) * np.exp(-k / (1.5 + 7 * wah)) * np.sin(k * ph) for k in range(1, 14))
        out.append(y * env)
    return _norm(np.concatenate(out)), 0.0


def gulp():
    n = int(0.42 * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for t0, f1, f2 in ((0.0, 420, 150), (0.17, 300, 110)):
        i0 = int(t0 * SR); m = int(0.13 * SR); tt = np.arange(m) / SR
        f = f1 + (f2 - f1) * tt / tt[-1]
        x[i0:i0 + m] += np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / 0.05)
    return _norm(x), 0.0


def stab(root, dur, trem=False):
    n = int(dur * SR); t = np.arange(n) / SR
    env = np.clip(t / 0.008, 0, 1) * np.exp(-t / (0.22 if not trem else 0.9))
    y = np.zeros(n)
    for mul, a in ((1, 1.0), (1.5, 0.7), (2, 0.6), (3, 0.25), (4, 0.18)):
        f = root * mul
        y += a * sum((1 / k) * np.sin(2 * np.pi * f * k * t + k) for k in range(1, 8))
    if trem: y *= 0.75 + 0.25 * np.sin(2 * np.pi * 7 * t)
    boom = np.sin(2 * np.pi * np.cumsum(70 * np.exp(-t / 0.25) + 38) / SR) * np.exp(-t / 0.35) * 2.2
    nz = rng.standard_normal(n) * np.exp(-t / 0.02) * 0.6
    return np.tanh((y * env + boom + nz) * 0.6)


def dun_dun_dun():
    a, b = stab(110.0, 0.32), stab(103.8, 0.32)
    c = stab(98.0, 1.8, trem=True)
    gap = int(0.3 * SR)
    x = np.zeros(gap * 2 + len(c))
    x[:len(a)] += a; x[gap:gap + len(b)] += b; x[2 * gap:] += c
    return _norm(x), 0.0


def thud():
    n = int(0.7 * SR); t = np.arange(n) / SR
    body = np.sin(2 * np.pi * np.cumsum(62 * np.exp(-t / 0.12) + 34) / SR) * np.exp(-t / 0.22)
    nz = rng.standard_normal(n) * np.exp(-t / 0.03)
    k = np.exp(-np.arange(80) / 12.0); nz = np.convolve(nz, k / k.sum(), 'same')
    return _norm(body * 1.6 + nz * 0.8), 0.0


def poof():
    n = int(0.35 * SR); t = np.arange(n) / SR
    nz = rng.standard_normal(n); k = np.exp(-np.arange(40) / 8.0); nz = np.convolve(nz, k / k.sum(), 'same')
    return _norm(nz * np.clip(t / 0.02, 0, 1) * np.exp(-t / 0.09)), 0.0


def bassoon(f):
    x = M._bassoon(f)
    return _norm(np.asarray(x, float)), 0.0


SOUNDS = dict(kaching=kaching, twinkle=twinkle, sad_trombone=sad_trombone, gulp=gulp, dun_dun_dun=dun_dun_dun,
              thud=thud, poof=poof, whoosh=T.whoosh, swish=T.swish, pop=T.pop, boom=T.boom, boing=T.boing,
              scratch=T.scratch, ding=T.ding, bassoon=bassoon)


def vine_boom():
    """Deep meme boom: sub drop + punchy body + short room tail."""
    n = int(1.6 * SR); t = np.arange(n) / SR
    f = 48 + 70 * np.exp(-t / 0.05)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.55)
    click = rng.standard_normal(n) * np.exp(-t / 0.006) * 0.5
    x = np.tanh((body * 1.8 + click) * 1.4)
    ir = rng.standard_normal(int(0.5 * SR)) * np.exp(-np.arange(int(0.5 * SR)) / SR / 0.12) * 0.03
    x = x + np.convolve(x, ir)[:n]
    return _norm(x), 0.0


def crickets():
    """Awkward-silence crickets: short chirp trains."""
    n = int(1.4 * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for t0 in (0.0, 0.42, 0.84):
        for k in range(4):
            s0 = int((t0 + k * 0.045) * SR); m = int(0.03 * SR); tt = np.arange(m) / SR
            x[s0:s0 + m] += np.sin(2 * np.pi * 4300 * tt) * np.sin(np.pi * tt / tt[-1]) ** 2 * (0.9 if k % 2 == 0 else 0.6)
    return _norm(x), 0.0


def slurp():
    """Coffee sip: band-passed noise with a rising whistle."""
    n = int(0.55 * SR); t = np.arange(n) / SR
    nz = rng.standard_normal(n)
    k = np.exp(-np.arange(30) / 6.0); nz = np.convolve(nz, k / k.sum(), 'same') - np.convolve(nz, np.ones(200) / 200, 'same')
    env = np.clip(t / 0.05, 0, 1) * np.clip((0.55 - t) / 0.12, 0, 1) * (0.6 + 0.4 * np.sin(2 * np.pi * 9 * t) ** 2)
    whis = np.sin(2 * np.pi * np.cumsum(900 + 900 * t / 0.55) / SR) * 0.15
    return _norm((nz + whis) * env), 0.0


def heart_pop():
    """Soft bubbly pop with a little rising tone."""
    n = int(0.3 * SR); t = np.arange(n) / SR
    f = 500 + 1400 * (1 - np.exp(-t / 0.04))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.07)
    return _norm(x), 0.0


SOUNDS.update(vine_boom=vine_boom, crickets=crickets, slurp=slurp, heart_pop=heart_pop)


def place(out, x, t, gain_db, pan=0.0):
    g = 10 ** (gain_db / 20)
    s0 = int(round(t * SR))
    a, b = max(0, s0), min(len(out), s0 + len(x))
    if b <= a: return
    seg = x[a - s0:b - s0] * g
    th = (pan + 1) * math.pi / 4
    out[a:b, 0] += seg * math.cos(th) * math.sqrt(2)
    out[a:b, 1] += seg * math.sin(th) * math.sqrt(2)


def music_bed(style, dur, bpm, seed=3):
    """Engine music in one style, skipping its 2-bar intro so it starts on the groove."""
    bar = 4 * 60.0 / bpm
    m = M.compose(dur + 2 * bar + 0.5, mood='auto', bpm=bpm, seed=seed, sections=[(0.0, style)])
    m = m[int(2 * bar * SR):int(2 * bar * SR) + int(dur * SR)]
    return np.asarray(m, float)


def mix(duration, voices, events, beds, out_wav, target_lufs=-14.0):
    """voices: [(t0, path)], events: [(t, kind, gain_db, pan, *args)], beds: [(t0, t1, array, gain_db, fade_in, fade_out)]"""
    n = int(math.ceil(duration * SR)); out = np.zeros((n, 2))
    vt = np.zeros((n, 2))
    for t0, path in voices:
        x, sr = sf.read(path); assert sr == SR
        place(vt, x, t0, 0.0)
    ref = np.sqrt(np.mean(vt[np.abs(vt[:, 0]) > 0.02, 0] ** 2)) + 1e-9
    ref_db = 20 * math.log10(ref)
    out += vt
    for t0, t1, arr, gain, fi, fo in beds:
        seg = arr[:int((t1 - t0) * SR)].copy()
        if seg.ndim == 1: seg = np.stack([seg, seg], 1)
        L = len(seg)
        env = np.ones(L)
        if fi: env[:int(fi * SR)] = np.linspace(0, 1, int(fi * SR))
        if fo: env[-int(fo * SR):] = np.linspace(1, 0, int(fo * SR))
        seg = seg * env[:, None]
        rms = np.sqrt(np.mean(seg ** 2)) + 1e-9
        seg = seg / rms * 10 ** ((ref_db + gain) / 20)
        s0 = int(t0 * SR); e = min(n, s0 + L)
        out[s0:e] += seg[:e - s0]
    for ev in events:
        t, kind, gain, pan = ev[:4]
        args = ev[4:] if len(ev) > 4 else ()
        x, hit = SOUNDS[kind](*args)
        x = np.asarray(x, float)
        rms = np.sqrt(np.mean(x[np.abs(x) > np.abs(x).max() * 0.05] ** 2)) + 1e-9
        place(out, x / rms * 10 ** (ref_db / 20), t - hit, gain, pan)
    meter = pyln.Meter(SR)
    lufs = meter.integrated_loudness(out)
    out = out * 10 ** ((target_lufs - lufs) / 20)
    pk = np.abs(out).max()
    if pk > 0.89:                                       # soft limiter on the few peaks
        out = np.where(np.abs(out) > 0.8, np.sign(out) * (0.8 + 0.09 * np.tanh((np.abs(out) - 0.8) / 0.09)), out)
    sf.write(out_wav, out.astype(np.float32), SR)
    return lufs, meter.integrated_loudness(out), float(np.abs(out).max())
