#!/usr/bin/env bash
# enc.sh <num> <src.mp4> : 720x1280 copy under ~0.97 MB for the Zapier->Pinterest upload (1 MB relay limit)
set -e
n=$1; s=$2
d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$s")
vb=$(python3 -c "print(max(200,int(7969*0.95/$d-56)))")
ffmpeg -v error -y -i "$s" -vf scale=720:1280:flags=lanczos -c:v libx264 -preset slower -b:v ${vb}k -pass 1 -passlogfile pl$n -an -f mp4 /dev/null
ffmpeg -v error -y -i "$s" -vf scale=720:1280:flags=lanczos -c:v libx264 -preset slower -b:v ${vb}k -pass 2 -passlogfile pl$n -pix_fmt yuv420p -c:a aac -b:a 48k -movflags +faststart P$n.mp4
echo "$n dur=$d vb=${vb}k size=$(stat -c %s P$n.mp4)"
