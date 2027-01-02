#!/bin/bash
# render.sh <work dir>  -> reel-town.mp4 (with music) and reel-town-no-music.mp4 (voice and effects only)
D=$1; cd "$(dirname "$0")"; N=$(python3 -c "import json;print(int(json.load(open('$D/timeline.json'))['dur']*30))"); P=12; K=$(( (N+P-1)/P )); : > $D/list.txt
for i in $(seq 0 $((P-1))); do echo "file '$D/p$i.mp4'" >> $D/list.txt; b=$(( (i+1)*K )); [ $b -gt $N ] && b=$N; echo "$((i*K)) $b $D/p$i.mp4"; done | xargs -P 4 -L 1 node render.js $D seg || exit 1
for v in voice music; do o=../reel-town$([ $v = voice ] && echo -no-music).mp4; ffmpeg -y -loglevel error -f concat -safe 0 -i $D/list.txt -i $D/$v.wav -c:v copy -af "alimiter=limit=0.8:level=false:attack=1" -c:a aac -b:a 192k -shortest -movflags +faststart $o & done; wait; ls -la ../reel-town*.mp4
