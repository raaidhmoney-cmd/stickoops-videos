import shutil, time, sys, json
from concurrent.futures import ThreadPoolExecutor
from gradio_client import Client
REF = {
 'boy': ("Hey Dad, guess what? I finally finished my science project, and it actually works this time! Wanna see?",
         "A 13-year-old American boy with a bright, high, youthful voice that has not broken yet. Speaks fast and excitedly, natural and casual, like a real kid."),
 'dad': ("Okay, okay. Let me just sit down for a second. It has been a really, really long day at the office.",
         "A middle-aged American father in his 40s with a deep, low, warm and slightly husky voice. Speaks slowly and tiredly, natural and conversational, like a real dad."),
 'mom': ("Sweetie, dinner is ready. And no, you can't have dessert before you finish your vegetables.",
         "A 40-year-old American mother with a smooth, sweet, calm mid-pitched voice. Speaks casually and a little deadpan, slightly smug, natural like a sitcom mom."),
}
def run(job):
    who, k = job
    text, ins = REF[who]
    t0 = time.time()
    for attempt in range(3):
        try:
            c = Client("openbmb/VoxCPM-Demo", verbose=False)
            r = c.predict(text, ins, None, False, "", 2.0, False, False, api_name="/generate")
            p = r[0] if isinstance(r, (list, tuple)) else r
            if isinstance(p, dict): p = p.get('path') or p.get('value')
            ext = str(p).rsplit('.', 1)[-1][:4]
            shutil.copy(p, f"voxref/{who}_{k}.{ext}")
            return who, k, 'ok', round(time.time()-t0, 1)
        except Exception as e:
            err = repr(e)[:200]; time.sleep(4)
    return who, k, 'ERR ' + err, round(time.time()-t0, 1)
jobs = [(w, k) for w in REF for k in (1, 2)]
with ThreadPoolExecutor(6) as ex:
    for res in ex.map(run, jobs): print(res, flush=True)
