"""Trace the owner's character photo into a vector rig (image coordinates of the 1199x1486 photo)."""
import cv2, numpy as np, json
from scipy import ndimage as ndi
im = cv2.imread('ref/char.jpg'); H, W = im.shape[:2]
blur = cv2.medianBlur(im, 3)
g = cv2.cvtColor(blur, cv2.COLOR_BGR2GRAY)
ink = g < 120
rgb = cv2.cvtColor(blur, cv2.COLOR_BGR2RGB).astype(np.int32)
def near(c, tol):
    return (np.abs(rgb - np.array(c)).sum(-1) < tol * 3) & ~ink
skin = near((249, 238, 232), 14); tank = near((227, 213, 174), 24); blue = near((96, 135, 178), 34)
white = (rgb.min(-1) > 247) & ~ink
labi, ni = ndi.label(ink, structure=np.ones((3, 3)))
E = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
U8 = lambda m: m.astype(np.uint8)

def runs_h(mask, y, x0, x1):
    row = mask[y, x0:x1].astype(int); d = np.diff(np.r_[0, row, 0]); s = np.nonzero(d == 1)[0]; e = np.nonzero(d == -1)[0]
    return [(int(a + x0), int(b - a)) for a, b in zip(s, e)]
def runs_v(mask, x, y0, y1):
    col = mask[y0:y1, x].astype(int); d = np.diff(np.r_[0, col, 0]); s = np.nonzero(d == 1)[0]; e = np.nonzero(d == -1)[0]
    return [(int(a + y0), int(b - a)) for a, b in zip(s, e)]

def contours(mask, eps=0.8, min_area=20):
    cs, hier = cv2.findContours(U8(mask), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    out = []
    for c, h in zip(cs, hier[0] if hier is not None else []):
        if cv2.contourArea(c) < min_area: continue
        a = cv2.approxPolyDP(c, eps, True)[:, 0, :]
        out.append({'hole': bool(h[3] >= 0), 'pts': a.astype(float).tolist()})
    return out


def smooth_closed(P, win=11, step=3.0):
    P = np.asarray(P, float)
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(np.vstack([P, P[:1]]), axis=0).T))]
    t = np.arange(0, d[-1], step)
    Q = np.stack([np.interp(t, d, np.r_[P[:, 0], P[0, 0]]), np.interp(t, d, np.r_[P[:, 1], P[0, 1]])], 1)
    k = np.ones(win) / win; pad = win // 2
    Qp = np.vstack([Q[-pad:], Q, Q[:pad]])
    return np.stack([np.convolve(Qp[:, 0], k, 'valid'), np.convolve(Qp[:, 1], k, 'valid')], 1)

rig = {}
# ---------- head ----------
lab, n = ndi.label(~ink)
head_int = lab == lab[260, 540]
solid = ndi.binary_fill_holes(head_int | (ink & (cv2.dilate(U8(head_int), E(12)) > 0)))
solid = cv2.morphologyEx(U8(solid), cv2.MORPH_OPEN, E(5)) > 0
l2, n2 = ndi.label(solid); s2 = ndi.sum(solid, l2, range(1, n2 + 1)); solid = l2 == (np.argmax(s2) + 1)
print('ring runs at y=500 (left edge):', runs_h(ink, 500, 280, 330), ' top at x=560:', runs_v(ink, 560, 150, 190))
ring_w = 14
cen = cv2.erode(U8(solid), E(ring_w // 2))
cs, _ = cv2.findContours(cen, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
c = max(cs, key=cv2.contourArea)
rig['head'] = cv2.approxPolyDP(c, 0.9, True)[:, 0, :].astype(float).tolist()
rig['head_w'] = 13.5
ringband = solid & ~(cv2.erode(U8(solid), E(ring_w + 3)) > 0)
# ---------- hairs ----------
hair = (labi == 1) & ~ringband
yy, xx = np.mgrid[0:H, 0:W]
hair &= (yy < 300) & (xx > 480) & (xx < 820)
hair &= ~(solid & ~(yy < 260))
rig['hair'] = contours(hair, 0.7, 30)
print('hair pieces', len(rig['hair']))
# ---------- brows, cheek, nose (filled ink shapes) ----------
rig['brow_l'] = contours(labi == 2, 0.6); rig['brow_r'] = contours(labi == 3, 0.6)
rig['cheek'] = contours(labi == 6, 0.6); rig['nose'] = contours(labi == 7, 0.6)
# ---------- eyes ----------
eyes = {}
for name, comp in (('l', 5), ('r', 4)):
    m = labi == comp
    filled = ndi.binary_fill_holes(m)
    cs, _ = cv2.findContours(U8(filled), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    (ex, ey), (ea, eb), ang = cv2.fitEllipse(max(cs, key=cv2.contourArea))
    # rim width
    mid_runs = runs_h(m, int(ey) - 40, int(ex - ea / 2) - 5, int(ex + ea / 2) + 5)
    rim_w = float(np.median([r[1] for r in mid_runs])) if mid_runs else 6
    inner = filled & ~(cv2.erode(U8(filled), E(int(rim_w) + 2)) > 0)
    band_ink = m & ~inner
    wb = white & filled
    # slit (white band) edges per column
    xs = range(int(ex - ea / 2) + 4, int(ex + ea / 2) - 3)
    top, bot = [], []
    for x in xs:
        col = np.nonzero(wb[:, x])[0]
        col = col[(col > ey - 10) & (col < ey + 60)]
        if len(col) >= 3: top.append((x, col.min())); bot.append((x, col.max()))
    top = np.array(top, float); bot = np.array(bot, float)
    pt = np.polyfit(top[:, 0], top[:, 1], 2); pb = np.polyfit(bot[:, 0], bot[:, 1], 2)
    # pupil = thickest ink column run inside band area
    pl, pn = ndi.label(band_ink)
    best = None
    for i in range(1, pn + 1):
        ys_, xs_ = np.nonzero(pl == i)
        if xs_.max() - xs_.min() < 40 and ys_.max() - ys_.min() > 12:
            best = (float(xs_.mean()), float(ys_.mean()), float(max(xs_.max() - xs_.min(), ys_.max() - ys_.min()) / 2 + 0.5))
    lid_runs = runs_v(band_ink, int(ex - 30), int(ey - 10), int(ey + 70))
    eyes[name] = dict(cx=ex, cy=ey, rx=ea / 2 - rim_w / 2, ry=eb / 2 - rim_w / 2, ang=ang, rim_w=rim_w,
                      top=pt.tolist(), bot=pb.tolist(), x0=float(top[0, 0]), x1=float(top[-1, 0]),
                      pupil=best, lid_runs=lid_runs)
    print(name, 'eye', {k: (round(v, 1) if isinstance(v, float) else v) for k, v in eyes[name].items() if k not in ('top', 'bot')})
rig['eyes'] = eyes
# ---------- smirk / mouth line ----------
mouth = (labi == 1) & solid & ~ringband & (yy > 450)
ys_, xs_ = np.nonzero(mouth)
pts = []
for x in range(xs_.min(), xs_.max() + 1, 3):
    col = ys_[xs_ == x]
    if len(col): pts.append((x, float(col.mean())))
pts = np.array(pts)
print('mouth x range', xs_.min(), xs_.max(), 'n', len(pts), 'widths sample', [runs_v(ink, x, 450, 790) for x in (360, 500, 650)])
rig['mouth'] = pts.tolist()
# ---------- body ----------
below = yy > 760
torso_fill = ((skin & below & ~solid) | tank | blue)
tf = cv2.morphologyEx(U8(torso_fill), cv2.MORPH_CLOSE, E(9)) > 0
tf = ndi.binary_fill_holes(tf)
l3, n3 = ndi.label(tf); s3 = ndi.sum(tf, l3, range(1, n3 + 1)); tf = l3 == (np.argmax(s3) + 1)
torso_solid = ndi.binary_fill_holes(tf | ((labi == 1) & (cv2.dilate(U8(tf), E(9)) > 0) & below))
torso_solid = (cv2.morphologyEx(U8(torso_solid), cv2.MORPH_OPEN, E(10)) > 0) & (xx < 642)
l4, n4 = ndi.label(torso_solid); s4 = ndi.sum(torso_solid, l4, range(1, n4 + 1)); torso_solid = l4 == (np.argmax(s4) + 1)
ys_, xs_ = np.nonzero(torso_solid); print('torso bbox', xs_.min(), xs_.max(), ys_.min(), ys_.max())
print('torso edge runs y=950:', runs_h(ink, 950, 360, 700), ' y=1080:', runs_h(ink, 1080, 360, 700))
bw = 13
tc = cv2.erode(U8(torso_solid), E(bw // 2))
cs, _ = cv2.findContours(tc, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
rig['torso'] = smooth_closed(max(cs, key=cv2.contourArea)[:, 0, :], 15, 3.0)[::2].tolist()
rig['body_w'] = bw
def region(mask, close=15, open_=0, min_area=400, win=11):
    m = cv2.morphologyEx(U8(mask), cv2.MORPH_CLOSE, E(close // 2)) > 0
    if open_: m = cv2.morphologyEx(U8(m), cv2.MORPH_OPEN, E(open_ // 2)) > 0
    m &= torso_solid
    l, n = ndi.label(m); sizes = ndi.sum(m, l, range(1, n + 1))
    m = np.isin(l, [i + 1 for i, sz in enumerate(sizes) if sz > min_area])
    m = cv2.dilate(U8(m), E(4)) > 0
    cs, hier = cv2.findContours(U8(m), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    out = []
    for c, h in zip(cs, hier[0]):
        if cv2.contourArea(c) < 200: continue
        out.append({'hole': bool(h[3] >= 0), 'pts': smooth_closed(c[:, 0, :], win, 3.0)[::2].tolist()})
    return out
rig['tank'] = region(tank, 15, 0); rig['shorts'] = region(blue, 15, 17)
print('tank shapes', [(x['hole'], len(x['pts'])) for x in rig['tank']], 'shorts', [(x['hole'], len(x['pts'])) for x in rig['shorts']])

# ---------- legs and feet ----------
legs = (labi == 1) & (yy > 1125)
feet = legs & (yy > 1335)
leg_lines = []
for x0, x1 in ((380, 520), (520, 680)):
    seg = []
    for y in range(1130, 1345, 6):
        r = [rr for rr in runs_h(legs, y, x0, x1) if rr[1] < 30]
        if r: seg.append((r[0][0] + r[0][1] / 2, y, r[0][1]))
    leg_lines.append(seg)
rig['legs'] = [[(a, b) for a, b, _ in s] for s in leg_lines]
rig['leg_w'] = float(np.median([w for s in leg_lines for _, _, w in s]))
rig['feet'] = contours(feet & ~(yy < 1340), 0.6)
print('leg width', rig['leg_w'], 'leg ends', [s[0][:2] for s in leg_lines], [s[-1][:2] for s in leg_lines])
# arm stroke width sample (left upper arm)
print('arm runs y=880:', runs_h(ink, 880, 400, 560), ' y=930:', runs_h(ink, 930, 470, 560))
json.dump(rig, open('rig_kid.json', 'w'))
print('saved rig_kid.json')
