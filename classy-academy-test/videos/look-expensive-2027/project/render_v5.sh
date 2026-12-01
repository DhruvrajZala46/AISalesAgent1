#!/bin/bash
# 2027 video: the timeline starts at START=1.9 s (frame 57); render 4 chunks, concat, mux the trimmed mix
cd "$(dirname "$0")/.."
F0=57; N=16914; Q=$(( (N-F0)/4 + 1 ))
for i in 0 1 2 3; do a=$((F0+i*Q)); b=$((F0+(i+1)*Q)); [ $b -gt $N ] && b=$N; python3 tools/render_chunk.py $a $b out/part_$i.mp4 > out/part_$i.log 2>&1 & done; wait
printf "file 'part_%d.mp4'\n" 0 1 2 3 > out/parts.txt
ffmpeg -v error -y -f concat -safe 0 -i out/parts.txt -ss 1.9 -i mix.wav -map 0:v -map 1:a -c:v copy -af "afade=t=in:d=0.25,loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 -c:a aac -b:a 256k -shortest -movflags +faststart "$1"
