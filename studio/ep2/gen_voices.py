import shutil, time, json
from gradio_client import Client
from concurrent.futures import ThreadPoolExecutor
CAST = {'boy': ('en-US-BrianMultilingualNeural - en-US (Male)', 6, 8),
        'dad': ('en-US-ChristopherNeural - en-US (Male)', -6, -12),
        'mom': ('en-US-AvaMultilingualNeural - en-US (Female)', -8, -2)}
LINES = [
    ('L1', 'boy', "Dad! I'm in love with Lily, the neighbor's daughter!"),
    ('L2', 'dad', "Son... you can't. She's your sister."),
    ('L3', 'boy', "WHAT?! Okay... then Emma, across the street?"),
    ('L4', 'dad', "Also your sister."),
    ('L5', 'boy', "Sophie, from my school?!"),
    ('L6', 'dad', "...Sister."),
    ('L7', 'mom', "Marry anyone you want, sweetie. He's not your father."),
]
c = Client("innoai/Edge-TTS-Text-to-Speech", verbose=False)
def run(L):
    lid, who, text = L
    voice, rate, pitch = CAST[who]
    for attempt in range(3):
        try:
            audio, warn = c.predict(text, voice, rate, pitch, api_name="/tts_interface")
            ext = audio.rsplit('.', 1)[-1]
            shutil.copy(audio, f"voice/{lid}_{who}.{ext}"); return f"ok {lid} {who} {ext} {warn or ''}"
        except Exception as e:
            err = f"{type(e).__name__} {str(e)[:150]}"; time.sleep(3)
    return f"FAIL {lid} {err}"
import sys
only = sys.argv[1:] or None
with ThreadPoolExecutor(3) as ex:
    for r in ex.map(run, [L for L in LINES if not only or L[1] in only]): print(r)
json.dump([dict(id=a, who=b, text=c_) for a, b, c_ in LINES], open('voice/lines.json', 'w'), indent=1)
