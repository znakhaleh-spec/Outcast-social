#!/bin/bash
# make.sh stills <story.json> <work>          -> sheet1.jpg, sheet2.jpg .. : one frame near the end of every shot
# make.sh video  <story.json> <work> <out.mp4> (about 8 minutes, run it in the background)
E=$(cd "$(dirname "$0")" && pwd); M=$1; S=$2; W=$3; O=$4; set -e
H=$(cat "$S" "$E/voice.py" | md5sum); if [ "$H" != "$(cat "$W/voice.key" 2>/dev/null)" ] || [ ! -s "$W/mix.wav" ]; then if grep -q '"voice": "human:' "$S"; then /tmp/tts/v/bin/python "$E/human.py" "$S" "$W" 2>/dev/null; fi; "$W/venv/bin/python" "$E/voice.py" "$S" "$W"; echo "$H" > "$W/voice.key"; fi
if [ $M = stills ]; then
  rm -f "$W"/s*_*.jpg "$W"/sheet*.jpg; python3 -c "
import json
s=json.load(open('$W/timeline.json'))['shots']
for g in range(4):
    q=[str(round(x['t0']+(x['t1']-x['t0'])*.72,2)) for x in s[g::4]]
    if q: print(','.join(q),'$W/s%d_'%g)" | xargs -P 4 -L 1 node "$E/render.js" "$W" stills
  n=0; for i in $(seq -w 0 40 | sed "s/^\(.\)$/0\1/"); do for g in 0 1 2 3; do f="$W/s${g}_$i.jpg"; [ -f "$f" ] && { cp "$f" "$W/s_$(printf %02d $n).jpg"; n=$((n+1)); }; done; done; true
  ffmpeg -y -loglevel error -i "$W/s_%02d.jpg" -vf "scale=360:-1,tile=6x2:padding=6" "$W/sheet%d.jpg"; ls "$W"/sheet*.jpg; exit; fi
N=$(python3 -c "import json;print(int(json.load(open('$W/timeline.json'))['dur']*30))"); P=12; K=$(( (N+P-1)/P )); rm -f "$W"/part*.mp4; : > "$W/list.txt"
node "$E/render.js" "$W" stills 0.5 "$W/warm_"
for i in $(seq 0 $((P-1))); do echo "file '$W/part$i.mp4'" >> "$W/list.txt"; b=$(( (i+1)*K )); [ $b -gt $N ] && b=$N; echo "$((i*K)) $b $W/part$i.mp4"; done | xargs -P 4 -L 1 node "$E/render.js" "$W" seg
ffmpeg -y -loglevel error -f concat -safe 0 -i "$W/list.txt" -i "$W/mix.wav" -c:v copy -af "loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 -c:a aac -b:a 160k -shortest -movflags +faststart "$O"; ls -la "$O"
