set -e
python mix.py
python render.py ep1 & a=$!; python render.py ep2 & b=$!; wait $a; wait $b
python render.py ep3 & a=$!; python render.py ep4 & b=$!; wait $a; wait $b
for i in 1 2 3 4; do ffmpeg -y -loglevel error -i ep$i.video.mp4 -i ep$i.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-15:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -movflags +faststart -shortest outcast-founders-part$i.mp4; done
echo ALL DONE
