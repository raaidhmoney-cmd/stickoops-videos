"""python3 patch.py NAME OUT t0-t1,t0-t1   re-render only these seconds, rebuild the film with the current mix.wav"""
import sys,os,json,subprocess as sp
n,o,rs=sys.argv[1:4]; N=int(json.load(open(n+'/tl.json'))['D']*30); R=sorted((max(0,int(float(a)*30)-1),min(N,int(float(b)*30)+2)) for a,b in (x.split('-') for x in rs.split(','))) if rs!='-' else []
src=n+'/base.mp4'
if not os.path.exists(src) or max(os.path.getmtime(n+'/q1.mp4'),os.path.getmtime(n+'/q2.mp4'))>os.path.getmtime(src): sp.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',n+'/l.txt','-c','copy',src],check=True)
jobs=[sp.Popen([sys.executable,'-c',f"import {n}film as f\nfor i,(a,b) in enumerate({R}):\n    if i%2=={k}: f.KT.run(a,b,'{n}/p%d.mp4'%i)"],stderr=open(f'{n}/pe{k}','w')) for k in (0,1)]; [j.wait() for j in jobs]
for k in (0,1):
    e=open(f'{n}/pe{k}').read()
    if 'Error' in e: print(e[-1500:]); sys.exit(1)
inp=['-i',src]; fl='';parts='';cur=0;m=0
seg=[]
for i,(a,b) in enumerate(R):
    if a>cur: seg.append((0,cur,a))
    seg.append((i+1,0,b-a)); cur=b
if cur<N: seg.append((0,cur,N))
for i in range(len(R)): inp+=['-i',f'{n}/p{i}.mp4']
k=sum(s[0]==0 for s in seg); fl=f'[0:v]split={k}'+''.join(f'[s{j}]' for j in range(k))+';' if k>1 else ''; j=0
for q,(i,a,b) in enumerate(seg):
    s=(f'[s{j}]' if k>1 else '[0:v]') if i==0 else f'[{i}:v]'; j+=i==0; fl+=f'{s}trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS[v{q}];'; parts+=f'[v{q}]'
fl+=f'{parts}concat=n={len(seg)}:v=1,fps=30,format=yuv420p[v];[{len(R)+1}:a]loudnorm=I=-13.8:TP=-1.6:LRA=11[a]'
C=['-c:v','libx264','-preset','medium','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709']
sp.run(['ffmpeg','-y','-loglevel','error',*inp,'-i',n+'/mix.wav','-filter_complex',fl,'-map','[v]','-map','[a]',*C,'-crf','20','-maxrate','12M','-bufsize','24M','-ar','48000','-c:a','aac','-b:a','256k','-t',str(N/30),'-movflags','+faststart',f'week2/{o}.mp4'],check=True)
print(sp.run(f"ffprobe -v error -show_entries stream=width,height,nb_frames -of csv week2/{o}.mp4; ffmpeg -hide_banner -i week2/{o}.mp4 -af ebur128=peak=true -vf blackdetect=d=0.05:pix_th=0.05 -f null - 2>&1 | grep -E '^ +(I|Peak):|black_start'; ls -la week2/{o}.mp4; python3 asr.py week2/{o}.mp4",shell=True,capture_output=True,text=True).stdout)
