#!/bin/bash
# render.sh <hoodie|cap> <outfile>: draws the frames in parallel parts, joins them and adds the sound (OUT = work folder holding <name>.wav)
set -e; n=$1; N=$(node $n.js len); P=8; k=$(( (N+P-1)/P )); : > $OUT/$n.txt
for i in $(seq 0 $((P-1))); do echo "file '$OUT/$n-$i.mp4'" >> $OUT/$n.txt; echo "$n.js $OUT/$n-$i.mp4 seg $((i*k)) $((i*k+k))"; done | xargs -P 4 -L 1 node
ffmpeg -y -loglevel error -f concat -safe 0 -i $OUT/$n.txt -i $OUT/$n.wav -c:v copy -af "volume=-2dB,highpass=f=30,alimiter=limit=0.6:level=false:attack=1" -c:a aac -b:a 192k -shortest -movflags +faststart $2
