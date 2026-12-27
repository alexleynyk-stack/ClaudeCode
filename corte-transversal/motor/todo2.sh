N=$(python3 -c "import json;print(int(json.load(open('voz2.json'))['dur']*30))");rm -f r?.mp4
for i in 0 1 2 3;do node r.mjs escena2 r 720 $((N*i/4)) $((N*(i+1)/4)) r$i.mp4 & done;wait
printf "file r0.mp4\nfile r1.mp4\nfile r2.mp4\nfile r3.mp4\n">l2.txt
ffmpeg -v error -y -f concat -i l2.txt -i mix2.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 21 -maxrate 9M -bufsize 18M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart short1.mp4 && ls -la short1.mp4
