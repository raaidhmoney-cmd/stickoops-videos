#!/bin/bash
cd /home/claude/funny
N=$(python3 -c "import ep02; print(int(round(ep02.DUR*30)))" 2>/dev/null)
H=$((N/2))
echo "frames $N half $H"
python3 ep02.py part 0 $H ep2/out/p1.mp4 2>/dev/null &
P1=$!
python3 ep02.py part $H $N ep2/out/p2.mp4 2>/dev/null &
P2=$!
python3 ep02.py sound ep2/out/mix.wav 2>/dev/null
wait $P1 $P2
printf "file 'p1.mp4'\nfile 'p2.mp4'\n" > ep2/out/list.txt
FF=$(python3 -c "import imageio_ffmpeg;print(imageio_ffmpeg.get_ffmpeg_exe())")
$FF -y -loglevel error -f concat -safe 0 -i ep2/out/list.txt -i ep2/out/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart ep2/out/ep02_final.mp4
echo DONE
