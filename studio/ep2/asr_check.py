import sys, glob, json, time
from concurrent.futures import ThreadPoolExecutor
from gradio_client import Client, handle_file
REPO = 'csukuangfj/sherpa-onnx-medasr-ctc-en-int8-2025-12-25'
def asr(path):
    for attempt in range(3):
        try:
            c = Client("k2-fsa/automatic-speech-recognition", verbose=False)
            r = c.predict('Medical dictation English', REPO, 'en', 'greedy_search', 4, 'Yes', handle_file(path), api_name='/process_uploaded_file')
            txt = r[0] if isinstance(r, (list, tuple)) else r
            return path, str(txt).strip()
        except Exception as e:
            err = repr(e)[:150]; time.sleep(3)
    return path, 'ERR ' + err
files = sys.argv[1:]
with ThreadPoolExecutor(4) as ex:
    for p, t in ex.map(asr, files): print(f"{p:28} | {t}", flush=True)
