"""put.py FILM CAST : best take per line, fitted into the slots of the finished film -> toonml/FILM/{voice.npy,tl.json}"""
import sys,re,json,glob,os,subprocess,difflib,numpy as np,warnings; warnings.filterwarnings('ignore')
from faster_whisper import WhisperModel
import torch,librosa
from safetensors.torch import load_file
from chatterbox.models.voice_encoder import VoiceEncoder
import cast
F,CA=sys.argv[1:3]; STAGE=sys.argv[3] if len(sys.argv)>3 else 'final'; VCS={'mike','linda','mom'}; T='/home/claude/toonml/'; SR=48000; LN=getattr(cast,F); W=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=2); VE=VoiceEncoder(); VE.load_state_dict(load_file(glob.glob('/root/.cache/huggingface/hub/models--ResembleAI--chatterbox*/snapshots/*/ve.safetensors')[0])); VE.eval()
def emb(a): x=VE.embeds_from_wavs([np.tile(a[::3],max(1,int(np.ceil(1.7*SR/len(a))))).astype(np.float32)],sample_rate=16000); x=np.asarray(x)[0]; return x/np.linalg.norm(x)
old=f'{T}{F}/tl_old.json'; 
if not os.path.exists(old): json.dump(json.load(open(f'{T}{F}/tl.json')),open(old,'w')); np.save(f'{T}{F}/voice_old.npy',np.load(f'{T}{F}/voice.npy'))
tl=json.load(open(old)); D=tl['D']; OL=tl['lines']
SH={('spider',2):3.24,('spider',3):6.62}
for (f_,i_),t_ in SH.items():
    if f_==F: d_=t_-OL[i_]['t0']; OL[i_]['t0']=t_; OL[i_]['t1']+=d_
if F=='soak': OL[10]['line']="That's mold!"
assert len(OL)==len(LN)
FX=getattr(cast,'FX',{})
def rd(f,tempo=1,pre=None):
    af=(pre+',' if pre else '')+f'aresample={SR},atempo={tempo:.4f}'; return np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-af',af,'-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32).astype(np.float64)
nz=lambda s:re.sub(r"[^a-z0-9' ]",' ',s.lower()).split()
def trim(a):
    e=np.convolve(np.abs(a),np.ones(960)/960,'same'); th=max(e.max()*.04,.001); i=np.argmax(e>th); j=len(a)-np.argmax(e[::-1]>th); return a[max(0,i-1000):min(len(a),j+3600)]
def spread(a):
    a=a[::6]; sr=SR//6; n=int(.045*sr); out=[]; pk=np.abs(a).max()
    for i in range(0,len(a)-n,n//2):
        x=a[i:i+n]*np.hanning(n)
        if np.abs(x).max()<.12*pk: continue
        r=np.fft.irfft(np.abs(np.fft.rfft(x,2*n))**2)[:n]; lo,hi=int(sr/600),int(sr/75); k=lo+np.argmax(r[lo:hi])
        if r[k]>.45*r[0]: out.append(12*np.log2(sr/k))
    return float(np.std(out)) if len(out)>4 else 0
def files(i,s): 
    if STAGE=='final' and s in VCS: return sorted(glob.glob(f'vk/{F}_{CA}_{i}_*.wav'))
    g=sorted(glob.glob(f'tk/{F}_{CA}_{i}_*.wav')); return g or sorted(glob.glob(f'tk/{F}_S_{i}_*.wav'))
R=[]
for i,(s,t,d) in enumerate(LN):
    for f in files(i,s):
        a=trim(rd(f,1,FX.get(s))); b=a[::3].astype(np.float32); b/=max(1e-5,np.abs(b).max()); ws=[w for g in W.transcribe(b*.8,word_timestamps=True,condition_on_previous_text=False,beam_size=3)[0] for w in (g.words or [])]
        m=difflib.SequenceMatcher(None,nz(t),nz(' '.join(w.word for w in ws))).ratio(); R.append(dict(i=i,s=s,f=f,a=a,ws=ws,m=m,e=emb(a) if len(a)>SR*.3 else None,sp=spread(a),txt=' '.join(w.word for w in ws)))
cen={}
if STAGE=='rank':
    out=[]
    for i,(s,t,d) in enumerate(LN):
        if s not in VCS: continue
        o=OL[i]; nxt=OL[i+1]['t0'] if i+1<len(LN) else D; room=max(o['t1'],nxt-.04)-o['t0']; od=o['t1']-o['t0']; q=[]
        for r in R:
            if r['i']==i: du=len(r['a'])/SR; q.append((r['m']*3+min(r['sp'],7)*.1-max(0,du/room-1)*2.5-max(0,du/od-1.25)*.6,r['f']))
        out+=[(s,f) for _,f in sorted(q,reverse=True)[:3]]
    old_=json.load(open('v2.json')) if os.path.exists('v2.json') else []; json.dump(old_+out,open('v2.json','w')); print(F,len(out)); sys.exit()
if os.path.exists(f'cen_{CA}.npz'): cen=dict(np.load(f'cen_{CA}.npz'))
for s in {r['s'] for r in R}:
    if s in cen: continue
    E=np.stack([r['e'] for r in R if r['s']==s and r['e'] is not None and r['m']>.8 and len(r['a'])>SR*.9] or [r['e'] for r in R if r['s']==s and r['e'] is not None]); 
    for _ in range(3): c=E.mean(0); q=E@c; E2=E[q>=np.quantile(q,.35)]; c=E2.mean(0)
    cen[s]=c/np.linalg.norm(c)
for s in VCS&{r['s'] for r in R}: cen[s]=emb(rd(f'ref/{s}.wav'))
np.savez(f'cen_{CA}.npz',**cen)
aud=np.zeros(int(SR*(D+1.5))); out=[]
for i,(s,t,d) in enumerate(LN):
    o=OL[i]; t0=o['t0']; nxt=OL[i+1]['t0'] if i+1<len(LN) else D; room=max(o['t1'],nxt-.04)-t0; od=o['t1']-o['t0']; best=None
    for r in [r for r in R if r['i']==i]:
        du=len(r['a'])/SR; tm=max(1,du/room); sim=float(r['e']@cen[s]) if r['e'] is not None else .6; tight=max(0,du/od-1.25)*.5
        sc=r['m']*3+(sim*2.2 if len(r['a'])>SR*.6 else 1.7)+min(r['sp'],7)*.07-max(0,tm-1.0)*2.5-(5 if tm>1.3 else 0)-tight; r.update(tm=tm,sim=sim,sc=sc,du=du)
        if best is None or sc>best['sc']: best=r
    r=best; a=r['a']
    if r['tm']>1.005: a=trim(rd(r['f'],r['tm'],FX.get(s)))
    dur=len(a)/SR; q=t.split(); q=[w for w in o['line'].split()]; n=len(q); ws=r['ws']
    if len(ws)==n: tmw=[(w.start/r['tm'],min(dur,w.end/r['tm'])) for w in ws]
    else:
        e=np.convolve(np.abs(a),np.ones(960)/960,'same'); th=e.max()*.08; s0=np.argmax(e>th)/SR; s1=dur-np.argmax(e[::-1]>th)/SR; c=np.cumsum([0]+[len(w)+1.5 for w in q]); c=c/c[-1]; tmw=[(s0+(s1-s0)*c[k],s0+(s1-s0)*c[k+1]) for k in range(n)]
    f=int(.008*SR); a=a.copy(); a[:f]*=np.linspace(0,1,f); a[-f:]*=np.linspace(1,0,f)
    # gentle levelling: slow gain, soft peaks, no distortion
    e=np.sqrt(np.convolve(a**2,np.ones(2400)/2400,'same'))+1e-6; ref=np.quantile(e[e>e.max()*.15],.7); a*=(np.maximum(e,ref*.25)/ref)**(-.35); g=e>e.max()*.1; a*=.085/np.sqrt((a[g]**2).mean())*(1.18 if 'shout' in d.lower() or 'scream' in d.lower() else 1)
    pk=.42; a=np.where(np.abs(a)>pk*.6,np.sign(a)*(pk*.6+pk*.4*np.tanh((np.abs(a)-pk*.6)/(pk*.4))),a)
    p=int(t0*SR); aud[p:p+len(a)]+=a; out.append(dict(line=o['line'],t0=t0,t1=round(t0+dur,3),spk=s,words=[(w,round(t0+x,3),round(t0+max(y,x+.08),3)) for w,(x,y) in zip(q,tmw)]))
    print(f"{i:2d} {s:8s} {'OK   ' if r['m']>.85 and r['tm']<1.16 else 'CHECK'} {os.path.basename(r['f'])} m{r['m']:.2f} sim{r['sim']:.2f} sp{r['sp']:.1f} dur{r['du']:.2f}/{od:.2f} tempo{r['tm']:.2f} | {r['txt']}")
aud=aud[:int(D*SR)]; en=[float(np.sqrt(np.mean(aud[max(0,int((k/60-.02)*SR)):int((k/60+.03)*SR)+1]**2))) for k in range(int(D*60)+2)]; m=max(en); o=f'{T}{F}/'; json.dump(dict(D=D,lines=out,env=[min(1,x/m*1.6) for x in en]),open(f'{o}tl_{CA}.json','w')); np.save(f'{o}voice_{CA}.npy',aud)
