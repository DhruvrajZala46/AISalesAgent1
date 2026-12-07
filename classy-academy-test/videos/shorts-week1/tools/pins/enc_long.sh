#!/usr/bin/env bash
# enc_long.sh <num> <src.mp4> : for Shorts over ~28 s: 540x960, 40k audio, two-pass, under ~0.96 MB
set -e
n=$1; s=$2
d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$s")
vb=$(python3 -c "print(int(7969*0.94/$d-44))")
ffmpeg -v error -y -i "$s" -vf scale=540:960:flags=lanczos -c:v libx264 -preset slower -b:v ${vb}k -pass 1 -passlogfile pl$n -an -f mp4 /dev/null
ffmpeg -v error -y -i "$s" -vf scale=540:960:flags=lanczos -c:v libx264 -preset slower -b:v ${vb}k -pass 2 -passlogfile pl$n -pix_fmt yuv420p -c:a aac -b:a 40k -movflags +faststart P$n.mp4
echo "$n dur=$d vb=${vb}k size=$(stat -c %s P$n.mp4)"
