#!/bin/bash
# scenes.sh FILE -> FILE.scenes.txt (cut times, scene>0.3), plus duration on first line
f=$1; o=${f%.*}.scenes.txt; [ -s "$o" ] && exit 0
d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f")
{ echo "$d"; ffmpeg -hide_banner -i "$f" -vf "scale=320:-2,select='gt(scene,0.30)',showinfo" -an -f null - 2>&1 | grep showinfo | grep -o "pts_time:[ ]*[0-9.]*" | sed 's/pts_time:[ ]*//'; } > "$o.tmp" && mv "$o.tmp" "$o"
