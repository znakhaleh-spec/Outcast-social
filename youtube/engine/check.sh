#!/bin/bash
# check.sh <video> <story.json> <work>: format, length, loudness, black or frozen parts, narration heard correctly. Writes check.jpg.
V=$1; S=$2; W=$3; T=$(mktemp -d); bad=0; no() { echo "FAIL $1"; bad=1; }
ffmpeg -hide_banner -nostats -i "$V" -vf "scale=270:-1,blackdetect=d=0.2:pix_th=0.05,freezedetect=n=0.0005:d=2" -af ebur128=peak=true:framelog=quiet -f null - 2> $T/f & 
ffmpeg -y -loglevel error -i "$V" -vf "fps=1/2,scale=216:-1,tile=10x3" -frames:v 1 "$W/check.jpg" &
"$W/venv/bin/python" - "$V" "$S" > $T/w 2>/dev/null <<'P' &
import sys, json, re, subprocess, difflib, numpy as np
from faster_whisper import WhisperModel
a = np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',sys.argv[1],'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout, np.int16).astype('float32')/32768
n = lambda s: re.sub(r"[^a-z' ]", ' ', s.lower()).split()
got = n(' '.join(x.text for x in WhisperModel('base.en',device='cpu',compute_type='int8').transcribe(a)[0])); want = n(' '.join(l['say'] for l in json.load(open(sys.argv[2]))['lines']))
print(round(difflib.SequenceMatcher(None, want, got, False).ratio()*100))
P
wait; I=$(ffprobe -v error -show_entries stream=codec_name,width,height -of csv=p=0 "$V" | tr '\n' ' '); L=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$V"); U=$(grep ' I:' $T/f | tail -1 | awk '{print $2}'); H=$(cat $T/w)
echo "format: $I| length: $L | loudness: $U | words heard: $H%"
[[ $I == *h264,1080,1920*aac* ]] || no format; awk "BEGIN{exit !($L>30 && $L<59.5)}" || no "length must be 30 to 59 seconds"; awk "BEGIN{exit !($U>-17 && $U<-11)}" || no loudness; grep -q black_start $T/f && no "black part"; grep -q freeze_start $T/f && no "frozen part"; [ "${H:-0}" -ge 85 ] || no "narration unclear"
[ $bad = 0 ] && echo "ALL OK"; exit $bad
