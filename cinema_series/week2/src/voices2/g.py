import torch,sys,time,soundfile as sf,json,warnings; warnings.filterwarnings('ignore'); torch.set_num_threads(2)
from qwen_tts import Qwen3TTSModel
m=Qwen3TTSModel.from_pretrained('Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign',device_map='cpu',dtype=torch.bfloat16,attn_implementation='sdpa')
print('loaded',flush=True)
for o,seed,ins,tx in json.load(open(sys.argv[1])):
    import os
    if os.path.exists(o): continue
    t=time.time(); torch.manual_seed(seed); w,sr=m.generate_voice_design(text=tx,language='English',instruct=ins,max_new_tokens=600)
    sf.write(o,w[0],sr); print(o,'%.1fs audio in %.0fs'%(len(w[0])/sr,time.time()-t),flush=True)
