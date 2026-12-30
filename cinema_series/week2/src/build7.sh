set -e; cd /home/claude/toonml/fix
R=/home/claude/stickoops-videos/cinema_series/week2/src/render.py
python3 $R partfilm 0 345 w1.mp4 1 >/dev/null 2>e1 & python3 $R partfilm 345 699 w2.mp4 1 >/dev/null 2>e2 & wait
! grep -h Error e1 e2
ffmpeg -y -loglevel error -f concat -safe 0 -i l.txt -i ../part/mix.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-13.8:TP=-1.6:LRA=11 -ar 48000 -c:a aac -b:a 256k -t 23.3 in/7_The_Big_Wardrobe.mp4
python3 hk.py 7_The_Big_Wardrobe
ffmpeg -y -loglevel error -i out/7_The_Big_Wardrobe.mp4 -filter_complex "[0:v]split=3[a][b][c];[a]trim=0:11.89,setpts=(PTS-STARTPTS)/1.08[v0];[b]trim=11.89:13.25,setpts=(PTS-STARTPTS)/1.6[v1];[c]trim=start=13.25,setpts=(PTS-STARTPTS)/1.08[v2];[v0][v1][v2]concat=n=3:v=1,fps=30[v];[0:a]asplit=3[d][e][f];[d]atrim=0:11.89,asetpts=PTS-STARTPTS,atempo=1.08[a0];[e]atrim=11.89:13.25,asetpts=PTS-STARTPTS,atempo=1.6[a1];[f]atrim=start=13.25,asetpts=PTS-STARTPTS,atempo=1.08[a2];[a0][a1][a2]concat=n=3:v=0:a=1,alimiter=limit=0.8:level=false[au]" -map "[v]" -map "[au]" -c:v libx264 -preset medium -crf 20 -maxrate 10M -bufsize 20M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -ar 48000 -movflags +faststart final7.mp4
