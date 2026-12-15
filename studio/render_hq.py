"""High-quality renderer for StickOops episodes (any scale, e.g. 2 = native 4K 2160x3840).

    python3 render_hq.py <episode_module> <frame0> <frame1> <out.mp4> [scale]
    python3 render_hq.py <episode_module> still <t1,t2,...> <outdir> [scale]

The episode module must define W, H (logical 1080x1920 canvas), FPS and draw_frame(canvas, t).
Optional: whip_blur(img, t) and WHIPS (motion blur in 1080p pixel units) - applied here at 1080p
size and scaled back up (a blurred frame loses nothing by being blurred at a smaller size).
Encode: x264 High, tune animation, BT.709 matrix and tags, closed 2 s GOP.
Env: CRF (default 16), MAXRATE (default 24M), PRESET (default medium).
"""
import sys, os, importlib, subprocess, numpy as np, skia, cv2

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
mod = importlib.import_module(sys.argv[1])
from anim_lib import FFMPEG

W, H, FPS = mod.W, mod.H, mod.FPS


def frame(surf, S, t):
    c = surf.getCanvas()
    c.clear(skia.ColorWHITE)
    c.save(); c.scale(S, S)
    mod.draw_frame(c, t)
    c.restore()
    img = surf.makeImageSnapshot().toarray()            # BGRA
    wb = getattr(mod, 'whip_blur', None)
    if wb is not None:
        if S == 1:
            img = np.ascontiguousarray(wb(img, t))
        else:
            small = cv2.resize(img, (W, H), interpolation=cv2.INTER_AREA)
            out = wb(small, t)
            if out is not small:
                img = cv2.resize(out, (img.shape[1], img.shape[0]), interpolation=cv2.INTER_LINEAR)
    return np.ascontiguousarray(img)


def encoder(out, PW, PH):
    crf = os.environ.get('CRF', '16')
    mr = os.environ.get('MAXRATE', '24M')
    buf = str(int(float(mr[:-1]) * 2)) + mr[-1]
    level = '5.1' if PW * PH > 2_100_000 else '4.1'
    return [FFMPEG, '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{PW}x{PH}', '-r', str(FPS),
            '-i', '-', '-an', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p',
            '-c:v', 'libx264', '-preset', os.environ.get('PRESET', 'medium'), '-tune', 'animation', '-crf', crf,
            '-maxrate', mr, '-bufsize', buf, '-profile:v', 'high', '-level', level,
            '-g', str(2 * FPS), '-keyint_min', str(FPS), '-x264-params', 'rc-lookahead=20:ref=4', '-threads', '3',
            '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', out]


if __name__ == '__main__':
    S = float(sys.argv[5]) if len(sys.argv) > 5 else 2.0
    PW, PH = int(round(W * S)), int(round(H * S))
    surf = skia.Surface(PW, PH)
    if sys.argv[2] == 'still':
        os.makedirs(sys.argv[4], exist_ok=True)
        for t in [float(x) for x in sys.argv[3].split(',')]:
            img = frame(surf, S, t)
            cv2.imwrite(os.path.join(sys.argv[4], f'f_{t:05.2f}.jpg'), img[:, :, :3], [cv2.IMWRITE_JPEG_QUALITY, 92])
        sys.exit(0)
    i0, i1, out = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    p = subprocess.Popen(encoder(out, PW, PH), stdin=subprocess.PIPE)
    for i in range(i0, i1):
        p.stdin.write(frame(surf, S, i / FPS).tobytes())
    p.stdin.close(); p.wait()
    print('DONE', out)
