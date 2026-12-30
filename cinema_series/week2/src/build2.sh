set -e; cd /home/claude/toonml/fix
R=/home/claude/stickoops-videos/cinema_series/week2/src/render.py
python3 $R soakfilm 0 465 s1.mp4 1 >/dev/null 2>e1 & python3 $R soakfilm 465 930 s2.mp4 1 >/dev/null 2>e2 & wait
! grep -h Error e1 e2
printf "file s1.mp4\nfile s2.mp4\n" > ls.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i ls.txt -i ../soak/mix.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-13.8:TP=-1.6:LRA=11 -ar 48000 -c:a aac -b:a 256k -t 31 in/2_Its_Soaking.mp4
python3 hk.py 2_Its_Soaking
ffmpeg -y -loglevel error -i out/2_Its_Soaking.mp4 -filter_complex "[0:v]split=5[a][b][c][d][e];[a]trim=0:17.3,setpts=(PTS-STARTPTS)/1.08[v0];[b]trim=17.3:19.45,setpts=(PTS-STARTPTS)/1.6[v1];[c]trim=19.45:23.88,setpts=(PTS-STARTPTS)/1.08[v2];[d]trim=23.88:27.25,setpts=(PTS-STARTPTS)/1.6[v3];[e]trim=start=27.25,setpts=(PTS-STARTPTS)/1.08[v4];[v0][v1][v2][v3][v4]concat=n=5:v=1,fps=30[v];[0:a]asplit=5[f][g][h][i][j];[f]atrim=0:17.3,asetpts=PTS-STARTPTS,atempo=1.08[a0];[g]atrim=17.3:19.45,asetpts=PTS-STARTPTS,atempo=1.6[a1];[h]atrim=19.45:23.88,asetpts=PTS-STARTPTS,atempo=1.08[a2];[i]atrim=23.88:27.25,asetpts=PTS-STARTPTS,atempo=1.6[a3];[j]atrim=start=27.25,asetpts=PTS-STARTPTS,atempo=1.08[a4];[a0][a1][a2][a3][a4]concat=n=5:v=0:a=1,alimiter=limit=0.8:level=false[au]" -map "[v]" -map "[au]" -c:v libx264 -preset medium -crf 20 -maxrate 10M -bufsize 20M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -ar 48000 -movflags +faststart final2.mp4
