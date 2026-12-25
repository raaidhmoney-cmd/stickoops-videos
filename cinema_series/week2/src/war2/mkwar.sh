#!/bin/bash
cd /home/claude/toonml; mkdir -p war/seg final2
go(){ # go TAG WIDEVALUE OUT
 n=$(python3 -c "import json;print(int(json.load(open('war/tl.json'))['D']*30))"); s=$((n/8+1)); export WIDE=$2; [ -z "$2" ] && unset WIDE
 w(){ for k in $@; do a=$((k*s)); b=$(( (k+1)*s<n ? (k+1)*s : n )); [ -s war/seg/$1x ] ; [ -s war/seg/$T$k.mp4 ] || { python3 -c "import war2film as f;f.run($a,$b,'war/seg/$T$k.tmp.mp4')" 2>>war/seg/$T.err && mv war/seg/$T$k.tmp.mp4 war/seg/$T$k.mp4; }; done; }
 T=$1; w $4 & w $5 & wait
 for k in 0 1 2 3 4 5 6 7; do echo "file $T$k.mp4"; done > war/seg/$T.txt
 ffmpeg -y -loglevel error -f concat -safe 0 -i war/seg/$T.txt -c copy war/seg/$T.mp4
 ffmpeg -y -loglevel error -i war/seg/$T.mp4 -i war/mix.wav -map 0:v -map 1:a -af "lowpass=f=15500:p=2,loudnorm=I=-14:TP=-2:LRA=11,alimiter=limit=0.78:attack=2:release=50:level=false" -c:v libx264 -preset medium -crf 19 -maxrate 16M -bufsize 32M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -ar 48000 -c:a aac -b:a 256k -shortest -movflags +faststart final2/$3
 echo "$1 $(date)" >> war/seg/done; }
rm -f war/seg/w1.mp4 war/seg/w4.mp4 war/seg/w5.mp4 war/seg/w6.mp4 war/seg/v*.mp4 war/seg/done
go w 1 Blanket_War_16x9.mp4 "1 5" "4 6"
go v "" Blanket_War_9x16.mp4 "0 2 4 6" "1 3 5 7"
