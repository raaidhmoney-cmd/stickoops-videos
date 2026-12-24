#!/bin/bash
# mk2.sh NAME OUT [sound]
cd /home/claude/toonml; N=$1; O=$2
python3 $N/cues.py 2>&1 | grep -v ontconf | tail -4
[ "$3" = sound ] && { python3 asr.py $N/mix.wav; exit; }
n=$(python3 -c "import json;print(int(json.load(open('$N/tl.json'))['D']*30))"); h=$((n*${3:-49}/100))
(nice -n -2 python3 -c "import ${N}film as f;f.KT.run(0,$h,'$N/q1.mp4')" >/dev/null 2>$N/e1 & nice -n -2 python3 -c "import ${N}film as f;f.KT.run($h,$n,'$N/q2.mp4')" >/dev/null 2>$N/e2 & wait); grep -h Error $N/e1 $N/e2; printf "file q1.mp4\nfile q2.mp4\n" > $N/l.txt
python3 patch.py $N $O -
ffmpeg -y -loglevel error -i week2/$O.mp4 -vf "fps=2.9,scale=170:-1,tile=15x7" -frames:v 1 $N/cs.png
