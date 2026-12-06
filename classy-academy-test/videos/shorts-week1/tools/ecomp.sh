# ecomp.sh in.mp4 prefix t1 t2 t3 out.mp4 -> fades the three end-card layers in at t1/t2/t3
in=$1; p=$2; t1=$3; t2=$4; t3=$5; out=$6
ffmpeg -nostdin -v error -y -i "$in" -loop 1 -i ec/${p}_L1.png -loop 1 -i ec/${p}_L2.png -loop 1 -i ec/${p}_L3.png -filter_complex \
"[1:v]format=rgba,fade=in:st=$t1:d=0.45:alpha=1[a];[2:v]format=rgba,fade=in:st=$t2:d=0.35:alpha=1[b];[3:v]format=rgba,fade=in:st=$t3:d=0.35:alpha=1[c];[0:v][a]overlay=0:0:shortest=1[x];[x][b]overlay=0:0:shortest=1[y];[y][c]overlay=0:0:shortest=1,format=yuv420p[v]" \
-map "[v]" -map 0:a -c:v libx264 -crf 17 -preset slow -c:a copy -movflags +faststart "$out"
