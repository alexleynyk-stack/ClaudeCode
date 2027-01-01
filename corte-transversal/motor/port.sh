# port.sh n salida t1 t2 ... : fotogramas 1080x1920 de escena n sin subtitulos ni rotulos
n=$1;o=$2;shift 2
sed -E 's/const CH=chunks\(J(,[0-9]+)?\);/const CH=[];/; s/G\.extra=/G.nada=/g' escena$n.js > escenaP$n.js
timeout 100 node r.mjs escenaP$n s ${W:-1080} $o "$@"
