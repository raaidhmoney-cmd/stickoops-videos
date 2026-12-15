import shutil, time, sys, json
from concurrent.futures import ThreadPoolExecutor
from gradio_client import Client, handle_file
REFS = {
 'boy': ('voxref/boy_1.wav', "Hey Dad, guess what? I finally finished my science project, and it actually works this time! Wanna see?"),
 'dad': ('voxref/dad_1.wav', "Okay, okay. Let me just sit down for a second. It has been a really, really long day at the office."),
 'mom': ('voxref/mom_2.wav', "Sweetie, dinner is ready. And no, you can't have dessert before you finish your vegetables."),
}
LINES = [
 ('L1', 'boy', "Dad! I'm in love with Lily... the neighbor's daughter!"),
 ('L2', 'dad', "Son... you can't. She's... your sister."),
 ('L3', 'boy', "WHAT?! Okay... then Emma, across the street?"),
 ('L4', 'dad', "Also your sister."),
 ('L5', 'boy', "Sophie, from my school?!"),
 ('L6', 'dad', "Sister."),
 ('L7', 'mom', "Marry anyone you want, sweetie. He's not your father."),
]
def run(job):
    (lid, who, text), take = job
    ref, rtxt = REFS[who]
    t0 = time.time(); err = ''
    for attempt in range(3):
        try:
            c = Client("openbmb/VoxCPM-Demo", verbose=False)
            r = c.predict(text, "", handle_file(ref), True, rtxt, 2.0, False, False, api_name="/generate")
            p = r[0] if isinstance(r, (list, tuple)) else r
            if isinstance(p, dict): p = p.get('path') or p.get('value')
            ext = str(p).rsplit('.', 1)[-1][:4]
            shutil.copy(p, f"voxlines/{lid}_{who}_t{take}.{ext}")
            return lid, take, 'ok', round(time.time()-t0, 1)
        except Exception as e:
            err = repr(e)[:200]; time.sleep(5)
    return lid, take, 'ERR ' + err, round(time.time()-t0, 1)
takes = [int(a) for a in sys.argv[1:]] or [1, 2]
jobs = [(L, k) for k in takes for L in LINES]
with ThreadPoolExecutor(5) as ex:
    for res in ex.map(run, jobs): print(res, flush=True)
