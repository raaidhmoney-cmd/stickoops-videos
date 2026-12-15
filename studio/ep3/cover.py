import sys; sys.path.insert(0, '.')
import skia, numpy as np, cv2
import ep03 as E
from anim_lib import W, H
from toon import C, fillp, strokep, INK, WHITE
from scene import TF

def frame(t):
    s = skia.Surface(W, H); c = s.getCanvas(); c.clear(skia.ColorWHITE)
    E.draw_frame.__globals__['captions'] = lambda *a, **k: None
    E.draw_frame.__globals__['hook'] = lambda *a, **k: None
    E.draw_frame(c, t)
    return s, c

def title(c, lines, y0, size=150, col=C('#ffd54a')):
    for i, ln in enumerate(lines):
        f = skia.Font(TF, size); tw = f.measureText(ln)
        sz = size * min(1.0, 960 / tw); f = skia.Font(TF, sz); tw = f.measureText(ln)
        y = y0 + i * sz * 1.08
        blob = skia.TextBlob.MakeFromString(ln, f)
        sh = skia.Paint(AntiAlias=True); sh.setColor4f(skia.Color4f(0, 0, 0, 0.45)); sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 12))
        c.drawTextBlob(blob, (W - tw) / 2 + 6, y + 10, sh)
        c.drawTextBlob(blob, (W - tw) / 2, y, strokep(sz * 0.2, INK, join='round'))
        c.drawTextBlob(blob, (W - tw) / 2, y, fillp(col if i == 1 else WHITE))

s, c = frame(8.18)
title(c, ["HER PROOF?", "3 KIDS!"], 330)
img = np.ascontiguousarray(s.makeImageSnapshot().toarray()[:, :, :3])
cv2.imwrite('ep3/out/cover_1080x1920.jpg', img, [cv2.IMWRITE_JPEG_QUALITY, 92])
print('ok')
