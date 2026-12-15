"""Chosen VoxCPM takes -> cleaned 48 kHz lines + word/caption timings -> voice/vox/lines.json
Captions: each phrase is matched to one speech run (pauses split runs); words inside a run are spread by syllables."""
import json, re, numpy as np, soundfile as sf, librosa, pyloudnorm as pyln
from scipy.signal import butter, sosfilt

SR = 48000
TAKES = {'L1': ('boy', 1), 'L2': ('dad', 2), 'L3': ('boy', 1), 'L4': ('dad', 1), 'L5': ('boy', 1), 'L6': ('dad', 2), 'L7': ('mom', 1)}
# phrases (one per speech run); word, key-word flag; '|' starts a new caption group
PHRASES = {
    'L1': [[('Dad!', 0)], [("I'm", 0), ('in', 0), ('love', 1), ('|', 0), ('with', 0), ('Lily...', 1)], [('the', 0), ("neighbor's", 0), ('|', 0), ('daughter!', 1)]],
    'L2': [[('Son...', 0)], [('you', 0), ("can't.", 0)], [("She's...", 0)], [('your', 0), ('sister.', 1)]],
    'L3': [[('WHAT?!', 1)], [('okay...', 0)], [('then', 0), ('Emma,', 1)], [('across', 0), ('the', 0), ('street?', 0)]],
    'L4': [[('also', 0), ('your', 0), ('|', 0), ('sister.', 1)]],
    'L5': [[('Sophie,', 1)], [('from', 0), ('my', 0), ('school?!', 0)]],
    'L6': [[('sister.', 1)]],
    'L7': [[('marry', 0), ('anyone', 0), ('|', 0), ('you', 0), ('want,', 0), ('sweetie.', 0)], [("he's", 0), ('not', 1)], [('your', 1), ('father.', 1)]],
}
MAX_GAP = {'L2': 0.48, 'L7': 0.55}       # longest pause kept inside a line (comic beats stay)
DEFAULT_GAP = 0.40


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
    x, sr = sf.read(f'voxlines/{lid}_{who}_t{take}.wav')
    y = librosa.resample(x.astype(np.float64), orig_sr=sr, target_sr=SR)
    sos = butter(2, 75 if who == 'dad' else 95, 'highpass', fs=SR, output='sos'); y = sosfilt(sos, y)
    R = runs(y, SR)
    want = len(PHRASES[lid])
    if len(R) != want:                       # merge the closest runs until the count matches
        while len(R) > want:
            gaps = [R[i + 1][0] - R[i][1] for i in range(len(R) - 1)]
            k = int(np.argmin(gaps)); R[k] = [R[k][0], R[k + 1][1]]; del R[k + 1]
        assert len(R) == want, (lid, R)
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
    sf.write(f'voice/vox/{lid}.wav', z.astype(np.float32), SR)
    # word timings
    groups = []; words_t = []
    for (a, b), ph in zip(new_runs, PHRASES[lid]):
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
    G = [dict(words=[w.lower() if w not in ('WHAT?!',) else w for w, _, _, _ in g], keys=[k for _, k, _, _ in g],
              t0=round(g[0][2], 3), t1=round(g[-1][3], 3)) for g in groups]
    res[lid] = dict(who=who, dur=round(len(z) / SR, 3), runs=[[round(a, 3), round(b, 3)] for a, b in new_runs], groups=G,
                    words=[[w, round(s, 3), round(e, 3)] for w, _, s, e in words_t])
    print(lid, who, res[lid]['dur'], 'runs', res[lid]['runs'], '|', ' / '.join(f"{' '.join(g['words'])}@{g['t0']:.2f}-{g['t1']:.2f}" for g in G))
json.dump(res, open('voice/vox/lines.json', 'w'), indent=1)
