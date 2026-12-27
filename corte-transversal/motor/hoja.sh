# hoja.sh salida t1..t8 : dos procesos en paralelo
o=$1;shift;rm -rf h_$o;n=$(( ($#+1)/2 ));timeout 95 node r.mjs escena1 s 540 h_$o "${@:1:$n}" & timeout 95 node r.mjs escena1 s 540 h_$o "${@:$((n+1))}" & wait
i="";c="";k=0;for t in "$@";do i="$i -i h_$o/$t.jpg";done;h=$((($#+1)/2));ffmpeg -v error -y $i -filter_complex "$(for((k=0;k<h;k++));do printf "[$k]";done)hstack=$h[a];$(for((k=h;k<2*h;k++));do printf "[$k]";done)hstack=$h[b];[a][b]vstack,scale=1800:-1" $o.jpg
