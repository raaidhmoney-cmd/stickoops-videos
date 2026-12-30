set -e; cd /home/claude/toonml/fix
R=/home/claude/stickoops-videos/cinema_series/week2/src/render.py
python3 $R spiderfilm 0 455 p1.mp4 1 >/dev/null 2>e1 & python3 $R spiderfilm 455 909 p2.mp4 1 >/dev/null 2>e2 & wait
! grep -h Error e1 e2
printf "file p1.mp4\nfile p2.mp4\n" > ls3.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i ls3.txt -i ../spider/mix.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-13.8:TP=-1.6:LRA=11 -ar 48000 -c:a aac -b:a 256k -t 30.3 in/3_The_Spider.mp4
python3 hks.py 3_The_Spider
