# Short 2: 8 trozos, 4 a la vez; si se corta, sigue donde iba
N=$(python3 -c "import json;print(int(json.load(open('voz4.json'))['dur']*30))");K=8
for i in $(seq 0 $((K-1)));do [ -f s$i.mp4 ]||echo "$((N*i/K)) $((N*(i+1)/K)) s$i.mp4";done|xargs -P4 -L1 node r.mjs escena4 r 720
for i in $(seq 0 $((K-1)));do echo "file s$i.mp4";done>l4.txt
ffmpeg -v error -y -f concat -i l4.txt -i mix4.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 21 -maxrate 9M -bufsize 18M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart short2.mp4 && ls -la short2.mp4
