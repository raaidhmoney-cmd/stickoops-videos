import subprocess,sys,json
S='/home/claude/toonml/week2/'
# name: (teaser start, teaser end, story end or None)
P={'1_One_Trip':(13.05,14.05,None),'2_Its_Soaking':(12.05,12.95,None),'3_The_Spider':(22.38,23.35,29.2),
'4_Not_Guilty':(18.967,20.30,None),'5_Safari_Photo':(20.18,21.45,None),'6_Wrong_Chat':(14.25,16.0,26.2),
'7_The_Big_Wardrobe':(15.55,16.25,22.4)}
T=0.2
PRE={'1_One_Trip':"split=3[x][y][z];[x]trim=end=24,setpts=PTS-STARTPTS[p1];[y]trim=start=24:end=27.4,setpts=PTS-STARTPTS,format=gbrp,tmix=frames=7,format=yuv420p[p2];[z]trim=start=27.4,setpts=PTS-STARTPTS[p3];[p1][p2][p3]concat=n=3:v=1,fps=30,",
'3_The_Spider':'split[q][w];[q]trim=start_frame=18:end_frame=36,setpts=2*(PTS-STARTPTS),fps=30[s1];[w]trim=start_frame=36,setpts=PTS-STARTPTS[s2];[s1][s2]concat=n=2:v=1,fps=30,'}
for n,(a,b,e) in P.items():
    if len(sys.argv)>1 and n not in sys.argv[1:]: continue
    f=S+n+'.mp4'
    L=e or float(subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=duration','-of','csv=p=0',f]))
    a=round(a*30)/30; b=round(b*30)/30; d=b-a
    fc=(f"[0:v]trim=start={a}:end={b+T},setpts=PTS-STARTPTS,fps=30,settb=AVTB[tv];"
        f"[1:v]{PRE.get(n,'')}trim=end={L},setpts=PTS-STARTPTS,tpad=start=6:start_mode=clone,fps=30,settb=AVTB[mv];"
        f"[tv][mv]xfade=transition=hblur:duration={T}:offset={d:.4f},format=yuv420p[v];"
        f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.015,afade=t=out:st={d-0.03:.4f}:d=0.03,aformat=sample_rates=48000:channel_layouts=stereo[ta];"
        f"anoisesrc=r=48000:d={T}:c=pink:a=0.5:seed=3,highpass=f=300,lowpass=f=5000,afade=t=in:d=0.12:curve=qua,afade=t=out:st=0.12:d=0.08,aformat=channel_layouts=stereo[wh];"
        f"[1:a]atrim=0:{L},asetpts=PTS-STARTPTS,afade=t=out:st={L-0.25:.4f}:d=0.25,aformat=sample_rates=48000:channel_layouts=stereo[ma];"
        f"[ta][wh][ma]concat=n=3:v=0:a=1,alimiter=limit=0.85:level=false[au]")
    o=f'out/{n}.mp4'
    subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-i',f,'-filter_complex',fc,'-map','[v]','-map','[au]','-c:v','libx264','-crf','20','-maxrate','10M','-bufsize','20M','-preset','medium','-r','30','-c:a','aac','-b:a','192k','-movflags','+faststart','out/tmp_'+n+'.mp4'],check=True)
    import os; os.replace('out/tmp_'+n+'.mp4',o)
    print(n,round(d+T+L,2),flush=True)
