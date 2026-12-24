import torch,sys,os,re,time,soundfile as sf,warnings,random; warnings.filterwarnings('ignore'); torch.set_num_threads(2)
from chatterbox.tts_turbo import ChatterboxTurboTTS as M
m=M.from_pretrained('cpu'); K=int(sys.argv[2])
for f in sys.argv[1].split(','):
    os.makedirs(f'tk/{f}',exist_ok=True); cur=None
    L=[l.rstrip('\n').split('|') for l in open(f'L/{f}.txt') if l.strip()]
    for i in sorted(range(len(L)),key=lambda i:(L[i][0],L[i][1])):
        s,md,tx=L[i]; ref='r_'+s+('_'+md if md else '')+'.wav'
        if ref!=cur: m.prepare_conditionals(ref); cur=ref
        for k in range(K):
            o=f'tk/{f}/{i}_{k}.wav'
            if os.path.exists(o): continue
            torch.manual_seed(100*i+k); a=m.generate(tx,temperature=(.7,.85,1.0,.9)[k%4]); sf.write(o,a[0].numpy(),m.sr)
    print('done',f,time.strftime('%H:%M:%S'),flush=True)
