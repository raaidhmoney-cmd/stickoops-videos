"""gen.py lines.json K  : lines=[{id,persona,dir,text}] ; writes tk/<id>_<k>.wav"""
import torch,sys,time,os,json,soundfile as sf,warnings; warnings.filterwarnings('ignore'); torch.set_num_threads(2)
from qwen_tts import Qwen3TTSModel
m=Qwen3TTSModel.from_pretrained('Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign',device_map='cpu',dtype=torch.bfloat16,attn_implementation='sdpa')
L=json.load(open(sys.argv[1])); K=int(sys.argv[2]); os.makedirs('tk',exist_ok=True); t0=time.time()
for l in L:
    ks=[k for k in range(K) if not os.path.exists(f"tk/{l['id']}_{k}.wav")]
    if not ks: continue
    torch.manual_seed(l.get('seed',7)+ks[0]); w,sr=m.generate_voice_design(text=[l['text']]*len(ks),language=['English']*len(ks),instruct=[l['persona']+' '+l['dir']]*len(ks),max_new_tokens=int(60+7*len(l['text'].split())*2.2))
    for k,x in zip(ks,w): sf.write(f"tk/{l['id']}_{k}.wav",x,sr)
    print(l['id'],['%.1f'%(len(x)/sr) for x in w],'%.0fs'%(time.time()-t0),flush=True)
print('ALLDONE',flush=True)
