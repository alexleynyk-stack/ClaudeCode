# largo 1 (horizontal): 12 trozos, 4 a la vez
export HZ=1;N=$(python3 -c "import json;print(int(json.load(open('voz3.json'))['dur']*30))");K=12
for i in $(seq 0 $((K-1)));do [ -f v$i.mp4 ]||echo "$((N*i/K)) $((N*(i+1)/K)) v$i.mp4";done|xargs -P4 -L1 node r.mjs escena3 r 1280
for i in $(seq 0 $((K-1)));do echo "file v$i.mp4";done>l3.txt
ffmpeg -v error -y -f concat -i l3.txt -i mix3b.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 20 -maxrate 3700k -bufsize 7400k -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart largo1.mp4 && ls -la largo1.mp4
