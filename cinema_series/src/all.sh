#!/bin/bash
cd /home/claude/toonml
one(){ # name module setup nframes split mix out sound
 N=$1; python3 $8 2>&1 | grep "voice vs"
 (python3 -c "$2; f.run(0,$5,'$N/r1.mp4')" >/dev/null 2>$N/e1 & python3 -c "$2; f.run($5,$4,'$N/r2.mp4')" >/dev/null 2>$N/e2 & wait); grep -h Error $N/e1 $N/e2
 printf "file r1.mp4\nfile r2.mp4\n" > $N/lr.txt
 ffmpeg -y -loglevel error -f concat -safe 0 -i $N/lr.txt -i $N/$6 -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 -c:a aac -b:a 256k -shortest -movflags +faststart $N/$7.mp4
 echo "== $N $(ffprobe -v error -show_entries stream=width,height,nb_frames,duration -of csv $N/$7.mp4 | tr '\n' ' ') $(ffmpeg -hide_banner -i $N/$7.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E '^ +(I|Peak):' | tr '\n' ' ')"; python3 asr.py $N/$7.mp4; }
nf(){ python3 -c "import json;print(int(json.load(open('$1/tl.json'))['D']*30))"; }
X="$@"; for k in $X; do n=$(nf $k); case $k in
 fake) one fake "import fakecut as f" $n $n 440 mix2.wav fake_death fakecut_sound2.py;;
 lotto) one lotto "import lotto as f" $n $n 389 mix.wav lottery_ticket lotto_sound2.py;;
 am3) ./mk.sh am3 three_am;; mil) ./mk.sh mil mother_in_law;; sale) ./mk.sh sale husband_for_sale;;
 loyal2) one loyal2 "import remix as r; r.use('loyal2'); import kit as f" $n $n $((n/2)) mix3.wav loyalty_test_v2 loyal2_sound3.py;;
 diary) one diary "import remix as r; r.use('diary'); import kit as f" $n $n $((n/2)) mix3.wav the_diary diary_sound3.py;;
esac; echo "DONE $k"; done
