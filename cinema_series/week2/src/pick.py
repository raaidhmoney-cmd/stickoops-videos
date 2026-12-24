"""python3 pick.py FILM   choose the best take of every line -> FILM/m1.wav, m1_words.json, script.txt"""
import sys,re,json,wave,subprocess,difflib,glob,os,numpy as np
from faster_whisper import WhisperModel
CB='/home/claude/cb'; PITCH=dict(goo=1.16,spidey=1.34,lion=.93,lioness=.95)
W=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=2)
def rd(f,r=1.0,sr=48000):
    af=f'asetrate={int(24000*r)},aresample=48000,atempo={1/r:.4f}' if r!=1 else 'aresample=48000'
    return np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-af',af,'-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32).astype(np.float64)
nz=lambda s:re.sub(r"[^a-z0-9' ]",'',s.lower().replace('-',' ')).split()
def f0spread(a,sr=48000):
    a=a[::6]; sr//=6; n=int(.045*sr); out=[]; pk=np.abs(a).max()
    for i in range(0,len(a)-n,n//2):
        x=a[i:i+n]*np.hanning(n)
        if np.abs(x).max()<.12*pk: continue
        r=np.fft.irfft(np.abs(np.fft.rfft(x,2*n))**2)[:n]; lo,hi=int(sr/520),int(sr/75); k=lo+np.argmax(r[lo:hi])
        if r[k]>.45*r[0]: out.append(12*np.log2(sr/k))
    return float(np.std(out)) if len(out)>4 else 0
def trim(a,sr=48000):
    e=np.convolve(np.abs(a),np.ones(480)/480,'same'); th=max(e.max()*.03,.0015); i=np.argmax(e>th); j=len(a)-np.argmax(e[::-1]>th); return a[max(0,i-1400):min(len(a),j+3400)]
def main(film):
    L=[l.rstrip('\n').split('|') for l in open(f'{CB}/L/{film}.txt') if l.strip()]; aud=[];words=[];scr=[];t=.2; aud.append(np.zeros(int(.2*48000)))
    for i,(spk,md,tx) in enumerate(L):
        if film=='spider' and spk=='goo': spk='spidey'
        clean=re.sub(r'\[.*?\]\s*','',tx); best=None
        for f in sorted(glob.glob(f'{CB}/tk/{film}/{i}_*.wav')):
            a=trim(rd(f,PITCH.get(spk,1.0))); b=a[::3].astype(np.float32); b=b/max(1e-5,np.abs(b).max())*.8
            sg=list(W.transcribe(b,word_timestamps=True,condition_on_previous_text=False,beam_size=3,initial_prompt=None)[0]); ws=[w for s in sg for w in (s.words or [])]; got=nz(' '.join(w.word for w in ws)); want=nz(clean); m=difflib.SequenceMatcher(None,want,got).ratio(); sp=f0spread(a); dur=len(a)/48000; rate=len(want)/max(.2,dur); pen=(.25 if rate<1.15 and len(want)>2 else 0)+(.25 if dur>1.4+.62*len(want) else 0)
            sc=m*3+min(sp,9)*.10-pen; print(f'   {i} {os.path.basename(f)} match {m:.2f} spread {sp:.1f} dur {dur:.2f} -> {sc:.2f}  "{" ".join(got)}"')
            if best is None or sc>best[0]: best=(sc,a,ws,m,f)
        sc,a,ws,m,f=best; q=clean.split(); n=len(q); dur=len(a)/48000
        # word times: whisper where the words line up, otherwise by length inside the speech
        if len(ws)==n: tm=[(max(0,w.start),min(dur,w.end)) for w in ws]
        else:
            e=np.convolve(np.abs(a),np.ones(960)/960,'same'); th=e.max()*.08; s0=np.argmax(e>th)/48000; s1=dur-np.argmax(e[::-1]>th)/48000; c=np.cumsum([0]+[len(w)+1.5 for w in q]); c=c/c[-1]; tm=[(s0+(s1-s0)*c[k],s0+(s1-s0)*c[k+1]) for k in range(n)]
        for w,(x,y) in zip(q,tm): words.append(dict(w=w,s=round(t+x,3),e=round(t+max(y,x+.08),3)))
        words[-1]['e']=round(t+dur-.10,3); words[-n]['s']=round(t+min(tm[0][0],.10) if '[' in tx else t+tm[0][0],3); aud+=[a,np.zeros(int(.4*48000))]; t+=dur+.4; scr.append(f'[{spk}{":shout" if md in("shout","panic") else ""}] {clean}'); print(i,'OK ' if m>.8 else 'CHECK',os.path.basename(f),round(m,2),clean)
    x=np.concatenate(aud); x=x/np.abs(x).max()*.9; q=wave.open(f'{film}/m1.wav','wb'); q.setnchannels(1); q.setsampwidth(2); q.setframerate(48000); q.writeframes((x*32767).astype('<i2').tobytes()); q.close(); json.dump(dict(words=words),open(f'{film}/m1_words.json','w')); open(f'{film}/script.txt','w').write('\n'.join(scr)+'\n')
for f in sys.argv[1:]: main(f)
