#!/bin/bash
# after the seven Shorts: re-render only the shaking frames of Blanket War and rebuild both files
cd /home/claude/toonml
while [ "$(cat /tmp/tt/done 2>/dev/null | wc -l)" -lt 7 ]; do sleep 5; done
fix(){ T=$1; O=$2; (python3 warpatch.py $T 0 2>war/seg/f0 & python3 warpatch.py $T 1 2>war/seg/f1 & wait); grep -h Error war/seg/f0 war/seg/f1
python3 - $T $O <<'P'
import sys,json,subprocess as sp
T,O=sys.argv[1:]; R=json.load(open(f'war/seg/{T}_r.json')); N=2062; seg=[]; cur=0
for i,(a,b) in enumerate(R):
    if a>cur: seg.append((0,cur,a))
    seg.append((i+1,0,b-a)); cur=b
if cur<N: seg.append((0,cur,N))
k=sum(s[0]==0 for s in seg); fl=f'[0:v]split={k}'+''.join(f'[s{j}]' for j in range(k))+';'; parts=''; j=0; inp=['-i',f'war/seg/{T}.mp4']
for i in range(len(R)): inp+=['-i',f'war/seg/{T}p{i}.mp4']
for q,(i,a,b) in enumerate(seg):
    s=f'[s{j}]' if i==0 else f'[{i}:v]'; j+=i==0; fl+=f'{s}trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS[v{q}];'; parts+=f'[v{q}]'
fl+=f'{parts}concat=n={len(seg)}:v=1,fps=30,format=yuv420p[v]'
sp.run(['ffmpeg','-y','-loglevel','error',*inp,'-i',f'final2/{O}.mp4','-filter_complex',fl,'-map','[v]','-map',f'{len(R)+1}:a','-c:a','copy','-c:v','libx264','-preset','medium','-crf','19','-maxrate','10800k','-bufsize','21600k','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g','60','-movflags','+faststart',f'final2/{O}.new.mp4'],check=True)
P
mv final2/$O.new.mp4 final2/$O.mp4; echo $T >> /tmp/tt/wardone; }
rm -f /tmp/tt/wardone; export WIDE=1; fix w Blanket_War_16x9; unset WIDE; fix v Blanket_War_9x16
