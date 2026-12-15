import shutil, time, sys
from concurrent.futures import ThreadPoolExecutor
from gradio_client import Client, handle_file
REFS = {
 'wife2': ('voxref/wife_2.wav', "Oh, don't you dare tell me to calm down. I have waited three whole years for this, and I am done being nice!"),
 'wife1': ('voxref/wife_1.wav', "Oh, don't you dare tell me to calm down. I have waited three whole years for this, and I am done being nice!"),
 'lawyer1': ('voxref/lawyer_1.wav', "Look. I have handled four hundred divorces in thirty years. Nothing surprises me anymore. Sit down."),
 'husb3': ('voxref/husband_3.wav', "Okay, okay, I know how this looks, but I swear it is not what you think! Just give me five seconds!"),
 'husb4': ('voxref/husband_4.wav', "Okay, okay, I know how this looks, but I swear it is not what you think! Just give me five seconds!"),
}
LINES = {
 'L1': "I caught my husband cheating. The only proof? Three kids!",
 'L2': "Ma'am. Kids aren't proof of cheating.",
 'L3': "They are when I've never been pregnant!",
 'L4': "Wait... that's my son.",
 'L5': "Honey, I can explain!",
 'L6': "I'll take your case. For free.",
}
CTRL = {
 'L1': "Furious and loud, fast, sassy attitude.",
 'L3': "Screaming with fury, very loud and sharp.",
 'L4': "A shocked, trembling whisper, slow.",
 'L6': "Cold, intense and menacing, slow, the last word growled.",
 'L5': "Panicking, fast and pleading.",
}
def run(job):
    lid, ref, use_ctrl, tag = job
    rpath, rtxt = REFS[ref]
    t0 = time.time(); err = ''
    for attempt in range(3):
        try:
            c = Client("openbmb/VoxCPM-Demo", verbose=False)
            r = c.predict(LINES[lid], CTRL.get(lid, "") if use_ctrl else "", handle_file(rpath), True, rtxt, 2.0, False, False, api_name="/generate")
            p = r[0] if isinstance(r, (list, tuple)) else r
            if isinstance(p, dict): p = p.get('path') or p.get('value')
            ext = str(p).rsplit('.', 1)[-1][:4]
            shutil.copy(p, f"voxlines/{lid}_{tag}.{ext}")
            return lid, tag, 'ok', round(time.time()-t0, 1)
        except Exception as e:
            err = repr(e)[:200]; time.sleep(5)
    return lid, tag, 'ERR ' + err, round(time.time()-t0, 1)
which = sys.argv[1]
if which == 'main':
    jobs = []
    for lid in ('L1', 'L3'):
        jobs += [(lid, 'wife2', False, 'w2'), (lid, 'wife2', True, 'w2c'), (lid, 'wife1', False, 'w1')]
    for lid in ('L2', 'L4', 'L6'):
        jobs += [(lid, 'lawyer1', False, 'l1'), (lid, 'lawyer1', True, 'l1c')]
elif which == 'husband':
    jobs = [('L5', 'husb3', False, 'h3'), ('L5', 'husb3', True, 'h3c'), ('L5', 'husb4', False, 'h4'), ('L5', 'husb4', True, 'h4c')]
with ThreadPoolExecutor(6) as ex:
    for res in ex.map(run, jobs): print(res, flush=True)
