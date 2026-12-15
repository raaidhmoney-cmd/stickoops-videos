"""Chosen VoxCPM takes -> cleaned 48 kHz lines + word/caption timings -> voice/vox/lines.json
Captions: each phrase is matched to one speech run (pauses split runs); words inside a run are spread by syllables."""
import json, re, numpy as np, soundfile as sf, librosa, pyloudnorm as pyln
from scipy.signal import butter, sosfilt

SR = 48000
import sys
TAKES = {'L1': ('wife', 'w1'), 'L2': ('lawyer', 'l1c'), 'L3': ('wife', 'w1'), 'L4': ('lawyer', 'l1'), 'L5': ('husband', 'H5'), 'L6': ('lawyer', 'L6')}
for a in sys.argv[1:]:
    k, v = a.split('=')
    TAKES[k] = (TAKES[k][0], v)
PHRASES = {
    'L1': [[('I', 0), ('caught', 1), ('|', 0), ('my', 0), ('husband', 0), ('|', 0), ('cheating.', 1)],
           [('the', 0), ('only', 0), ('proof?', 1)], [('THREE', 1), ('kids!', 1)]],
    'L2': [[("ma'am.", 0)], [('kids', 0), ("aren't", 0), ('|', 0), ('proof', 1), ('of', 0), ('cheating.', 0)]],
    'L3': [[('they', 0), ('are', 0), ('|', 0), ('when', 0), ("I've", 0), ('|', 0), ('NEVER', 1), ('|', 0), ('been', 0), ('pregnant!', 1)]],
    'L4': [[('wait...', 0)], [("that's", 0), ('MY', 1), ('son.', 1)]],
    'L5': [[('honey,', 0), ('|', 0), ('I', 0), ('can', 0), ('explain!', 1)]],
    'L6': [[("I'll", 0), ('take', 0), ('|', 0), ('your', 0), ('case.', 0)], [('for', 0), ('FREE.', 1)]],
}
KEEP = {'I', "I've", "I'll", 'THREE', 'NEVER', 'MY', 'FREE.'}
MAX_GAP = {'L4': 0.55, 'L1': 0.32}
DEFAULT_GAP = 0.30



def syl(w):
    w = re.sub(r"[^a-z]", "", w.lower())
    n = len(re.findall(r"[aeiouy]+", w))
    if w.endswith('e') and n > 1 and not w.endswith('le'): n -= 1
    return max(1, n)


def runs(y, sr, floor_db=32, min_gap=0.12, min_run=0.05):
    hop = sr // 100
    e = np.array([np.sqrt(np.mean(y[i:i + hop] ** 2)) for i in range(0, len(y) - hop, hop)])
    db = 20 * np.log10(e + 1e-7); on = db > db.max() - floor_db
    idx = np.nonzero(on)[0]
    out = []; s = idx[0]; prev = idx[0]
    for i in idx[1:]:
        if (i - prev) / 100 > min_gap:
            out.append([s / 100, (prev + 1) / 100]); s = i
        prev = i
    out.append([s / 100, (prev + 1) / 100])
    return [r for r in out if r[1] - r[0] >= min_run]


meter = pyln.Meter(SR)
res = {}
for lid, (who, take) in TAKES.items():
    x, sr = sf.read(f'voxlines/{lid}_{take}.wav')
    if x.ndim > 1: x = x.mean(1)
    y = librosa.resample(x.astype(np.float64), orig_sr=sr, target_sr=SR)
    sos = butter(2, 75 if who == 'lawyer' else 95, 'highpass', fs=SR, output='sos'); y = sosfilt(sos, y)
    R = runs(y, SR)
    P = [list(p) for p in PHRASES[lid]]
    want = len(P)
    if len(R) != want:                       # merge the closest runs until the count matches
        while len(R) > want:
            gaps = [R[i + 1][0] - R[i][1] for i in range(len(R) - 1)]
            k = int(np.argmin(gaps)); R[k] = [R[k][0], R[k + 1][1]]; del R[k + 1]
        while len(P) > len(R):
            P[-2] = P[-2] + [('|', 0)] + P[-1]; del P[-1]
        
    # rebuild audio: lead 0.05 s, pauses capped, tail 0.12 s
    cap = MAX_GAP.get(lid, DEFAULT_GAP)
    pieces = []; new_runs = []; t = 0.05
    fz = int(0.012 * SR)
    pieces.append(np.zeros(int(0.05 * SR)))
    for i, (a, b) in enumerate(R):
        a0 = max(0, int((a - 0.02) * SR)); b0 = min(len(y), int((b + (0.12 if i == len(R) - 1 else 0.03)) * SR))
        seg = y[a0:b0].copy(); seg[:fz] *= np.linspace(0, 1, fz); seg[-fz:] *= np.linspace(1, 0, fz)
        new_runs.append([t + 0.02, t + (b - a) + 0.02])
        pieces.append(seg); t += len(seg) / SR
        if i + 1 < len(R):
            g = min(cap, R[i + 1][0] - b); g = max(0.10, g - 0.05)
            pieces.append(np.zeros(int(g * SR))); t += g
    z = np.concatenate(pieces)
    lufs = meter.integrated_loudness(np.concatenate([z, z]) if len(z) < SR else z)
    z = z * 10 ** ((-17.0 - lufs) / 20)
    pk = np.abs(z).max()
    if pk > 0.89: z = np.where(np.abs(z) > 0.8, np.sign(z) * (0.8 + 0.09 * np.tanh((np.abs(z) - 0.8) / 0.09)), z)
    sf.write(f'voice/{lid}.wav', z.astype(np.float32), SR)
    # word timings
    groups = []; words_t = []
    for (a, b), ph in zip(new_runs, P):
        ws = [w for w in ph]
        real = [(w, k) for w, k in ws if w != '|']
        wts = [syl(w) + 0.35 for w, _ in real]; tot = sum(wts); acc = a
        times = []
        for (w, k), wt in zip(real, wts):
            d = (b - a) * wt / tot; times.append((w, k, acc, acc + d)); acc += d
        words_t += times
        cur = []; it = iter(times)
        for w, k in ws:
            if w == '|':
                if cur: groups.append(cur); cur = []
                continue
            cur.append(next(it))
        if cur: groups.append(cur)
    G = [dict(words=[w if w in KEEP else w.lower() for w, _, _, _ in g], keys=[k for _, k, _, _ in g],
              t0=round(g[0][2], 3), t1=round(g[-1][3], 3)) for g in groups]
    res[lid] = dict(who=who, dur=round(len(z) / SR, 3), runs=[[round(a, 3), round(b, 3)] for a, b in new_runs], groups=G,
                    words=[[w, round(s, 3), round(e, 3)] for w, _, s, e in words_t])
    print(lid, who, res[lid]['dur'], 'runs', res[lid]['runs'], '|', ' / '.join(f"{' '.join(g['words'])}@{g['t0']:.2f}-{g['t1']:.2f}" for g in G))
json.dump(res, open('voice/lines.json', 'w'), indent=1)
