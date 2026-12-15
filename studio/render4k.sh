#!/bin/bash
# render4k.sh <episode_module> <mix.wav> <out_4k.mp4> [out_1080.mp4]
# Native 4K (2160x3840) render in two parallel halves, concat with the mix (AAC 320k/48k).
# If a 4th argument is given, also writes a 1080x1920 high-bitrate copy for Instagram/Facebook.
set -e
cd /home/claude/funny
MOD=$1; MIX=$2; OUT=$3; OUT1080=$4
TMP=$(mktemp -d /tmp/r4k.XXXX)
N=$(python3 -c "import $MOD; print(int(round($MOD.DUR*$MOD.FPS)))" 2>/dev/null)
HALF=$((N/2))
echo "frames $N half $HALF tmp $TMP"
python3 render_hq.py $MOD 0 $HALF $TMP/p1.mp4 2 2>/dev/null &
P1=$!
python3 render_hq.py $MOD $HALF $N $TMP/p2.mp4 2 2>/dev/null &
P2=$!
wait $P1 $P2
printf "file '$TMP/p1.mp4'\nfile '$TMP/p2.mp4'\n" > $TMP/list.txt
FF=$(python3 -c "import imageio_ffmpeg;print(imageio_ffmpeg.get_ffmpeg_exe())")
$FF -y -loglevel error -f concat -safe 0 -i $TMP/list.txt -i $MIX -map 0:v -map 1:a -c:v copy \
    -c:a aac -b:a 320k -ar 48000 -shortest -movflags +faststart $OUT
if [ -n "$OUT1080" ]; then
  $FF -y -loglevel error -i $OUT -vf "scale=1080:1920:flags=lanczos" -c:v libx264 -preset slow -tune animation \
      -crf 14 -maxrate 16M -bufsize 32M -profile:v high -level 4.1 -pix_fmt yuv420p -g 60 -keyint_min 30 \
      -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv \
      -c:a aac -b:a 256k -ar 48000 -movflags +faststart $OUT1080
fi
rm -rf $TMP
echo DONE
