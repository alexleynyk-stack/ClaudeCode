# todo56.sh 5|6 : imagen del Short en 8 trozos, 4 a la vez; se puede reanudar
n=$1;N=$(python3 -c "import json;print(int(json.load(open('voz$n.json'))['dur']*30))");K=8
for i in $(seq 0 $((K-1)));do [ -f v$n$i.mp4 ]||echo "$((N*i/K)) $((N*(i+1)/K)) v$n$i.mp4";done|xargs -r -P4 -L1 node r.mjs escena$n r 720
for i in $(seq 0 $((K-1)));do echo "file v$n$i.mp4";done>l$n.txt;echo imagen $n lista
