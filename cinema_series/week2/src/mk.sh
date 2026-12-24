#!/bin/bash
# final/ mk.sh NAME OUT  -> sound, two-core render, mux, checks
set -e; cd /home/claude/toonml; N=$1; O=$2
sed "s/@@/$N/g" snd_head.txt > ${N}_sound.py; cat $N/cues.py >> ${N}_sound.py; sed "s/@@/$N/g" snd_foot.txt >> ${N}_sound.py; python3 ${N}_sound.py 2>&1 | grep -v ontconf | tail -3
[ "$3" = sound ] || { n=$(python3 -c "import json;print(int(json.load(open('$N/tl.json'))['D']*30))"); h=$((n*${4:-49}/100))
(python3 -c "import ${N}film as f;f.run(0,$h,'$N/q1.mp4')" >/dev/null 2>$N/e1 & python3 -c "import ${N}film as f;f.run($h,$n,'$N/q2.mp4')" >/dev/null 2>$N/e2 & wait); grep -h Error $N/e1 $N/e2 || true; printf "file q1.mp4\nfile q2.mp4\n" > $N/l.txt; }
ffmpeg -y -loglevel error -f concat -safe 0 -i $N/l.txt -i $N/mix.wav -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 -c:a aac -b:a 256k -shortest -movflags +faststart $N/$O.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -of csv $N/$O.mp4; ffmpeg -hide_banner -i $N/$O.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "^ +(I|Peak):"; python3 asr.py $N/$O.mp4
ffmpeg -y -loglevel error -i $N/$O.mp4 -c:v libx264 -preset medium -crf 20 -maxrate 12M -bufsize 24M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a copy -movflags +faststart week2/$O.mp4; ls -la week2/$O.mp4
ffmpeg -y -loglevel error -i $N/$O.mp4 -vf "fps=3.6,scale=170:-1,tile=15x7" -frames:v 1 $N/cs.png
