import json,glob,numpy as np,soundfile as sf,librosa,torch
from safetensors.torch import load_file
from chatterbox.models.voice_encoder import VoiceEncoder
VE=VoiceEncoder(); VE.load_state_dict(load_file(glob.glob('/root/.cache/huggingface/hub/models--ResembleAI--chatterbox*/snapshots/*/ve.safetensors')[0])); VE.eval()
def emb(a): x=np.asarray(VE.embeds_from_wavs([np.tile(a,max(1,int(np.ceil(1.7*16000/len(a))))).astype(np.float32)],sample_rate=16000))[0]; return x/np.linalg.norm(x)
def main():
 import cast,sys,re
 P={}
 for f in ['photo','trip','soak','spider','nora','chat','part']:
     for i,(s,t,d) in enumerate(getattr(cast,f)):
         for g in glob.glob(f'tk/{f}_C_{i}_*.wav'): a=librosa.load(g,sr=16000)[0]; P.setdefault(s,[]).append((g,emb(a)))
 for g in glob.glob('../cb/tk/*/*.wav')[:0]: pass
 np.savez('E.npz',**{s:np.stack([e for _,e in v]) for s,v in P.items()})
 c={s:(lambda m:m/np.linalg.norm(m))(np.stack([e for _,e in v]).mean(0)) for s,v in P.items()}
 ks=sorted(P); print('own-centroid mean sim, p10; nearest other')
 for s in ks: q=np.array([e@c[s] for _,e in P[s]]); o=max(((float(np.mean([e@c[z] for _,e in P[s]])),z) for z in ks if z!=s)); print(s,len(q),'%.2f %.2f'%(q.mean(),np.percentile(q,10)),'other %.2f %s'%o)
 # old cloned Mike as a yardstick for one single speaker
 old=[]
 L=[l.split('|') for l in open('../cb/L/chat.txt') if l.strip()]
 for i,l in enumerate(L):
     if l[0]=='mike':
         for g in glob.glob(f'../cb/tk/chat/{i}_*.wav'): old.append(emb(librosa.load(g,sr=16000)[0]))
 O=np.stack(old); m=O.mean(0); m/=np.linalg.norm(m); print('one cloned speaker yardstick %.2f p10 %.2f'%((O@m).mean(),np.percentile(O@m,10)))
 
if __name__=="__main__": main()
