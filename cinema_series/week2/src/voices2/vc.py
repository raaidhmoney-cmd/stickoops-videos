"""make one fixed reference per character from its most typical takes, then pull every take onto that voice (acting stays, person stays the same)"""
import sys,glob,os,numpy as np,soundfile as sf,librosa,torch,json,warnings; warnings.filterwarnings('ignore'); torch.set_num_threads(2)
import cast
from chatterbox.vc import ChatterboxVC
from simck import emb
films=['photo','trip','soak','spider','nora','chat','part']; os.makedirs('ref',exist_ok=True); os.makedirs('vk',exist_ok=True)
def takes(s): return [g for f in films for i,(q,t,d) in enumerate(getattr(cast,f)) if q==s for g in sorted(glob.glob(f'tk/{f}_C_{i}_*.wav')) or sorted(glob.glob(f'tk/{f}_S_{i}_*.wav'))]
def mkref(s):
    o=f'ref/{s}.wav'
    if os.path.exists(o): return o
    X=[]
    for g in takes(s):
        a,_=librosa.load(g,sr=24000); a=librosa.effects.trim(a,top_db=32)[0]
        if len(a)>24000*.8: X.append((g,a,emb(librosa.resample(a,orig_sr=24000,target_sr=16000))))
    E=np.stack([e for *_,e in X]); S=E@E.T; k=int(np.argmax(np.sort(S,1)[:,-8:].mean(1))); od=np.argsort(-S[k]); out=[];n=0;used=set()
    for j in od:
        ln=X[j][0].rsplit('_',1)[0]
        if ln in used: continue
        used.add(ln); a=X[j][1]; out+=[a/np.abs(a).max()*.7,np.zeros(4800)]; n+=len(a); print('  ref',s,X[j][0],'%.2f'%S[k][j])
        if n>24000*9: break
    sf.write(o,np.concatenate(out),24000); return o
if __name__=='__main__':
    m=ChatterboxVC.from_pretrained('cpu'); L=json.load(open(sys.argv[1])); bys={}
    for s,g in L: bys.setdefault(s,[]).append(g)
    for s,G in bys.items():
        r=mkref(s); m.set_target_voice(r); re_=emb(librosa.load(r,sr=16000)[0])
        for g in G:
            o='vk/'+os.path.basename(g)
            if not os.path.exists(o): torch.manual_seed(1); w=m.generate(g); sf.write(o,w[0].numpy(),m.sr)
            print(s,os.path.basename(g),'to ref: %.2f -> %.2f'%(emb(librosa.load(g,sr=16000)[0])@re_,emb(librosa.load(o,sr=16000)[0])@re_),flush=True)
