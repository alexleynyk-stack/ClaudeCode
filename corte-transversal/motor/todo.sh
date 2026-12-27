N=$(python3 -c "import json;print(int(json.load(open('voz.json'))['dur']*30))");rm -f p?.mp4
for i in 0 1 2 3;do node r.mjs escena1 r 720 $((N*i/4)) $((N*(i+1)/4)) p$i.mp4 & done;wait
printf "file p0.mp4\nfile p1.mp4\nfile p2.mp4\nfile p3.mp4\n">l.txt
ffmpeg -v error -y -f concat -i l.txt -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart test15.mp4 && ls -la test15.mp4
