import shutil, time, sys
from concurrent.futures import ThreadPoolExecutor
from gradio_client import Client
REF = {
 'wife': ("Oh, don't you dare tell me to calm down. I have waited three whole years for this, and I am done being nice!",
          "A 35-year-old American woman with a sharp, loud, slightly raspy mid-high voice. Furious and sassy, speaks fast with attitude, like an angry sitcom wife."),
 'lawyer': ("Look. I have handled four hundred divorces in thirty years. Nothing surprises me anymore. Sit down.",
          "A 65-year-old American man with a very deep, gravelly, raspy low voice. Dry, deadpan and unimpressed, speaks slowly like a tired old divorce attorney."),
 'husband': ("Okay, okay, I know how this looks, but I swear it is not what you think! Just give me five seconds!",
          "A 30-year-old American man with a thin, higher-pitched, nasal voice. Nervous and panicking, speaks fast and pleading with a slight voice crack, like a guilty sitcom husband."),
}
def run(job):
    who, k = job
    text, ins = REF[who]
    t0 = time.time(); err = ''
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
