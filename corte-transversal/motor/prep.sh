# prep.sh n : monta escena n y renombra los identificadores que choquen
n=$1;k=$((n-2));python3 build56.py $n
for i in $(seq 15);do e=$(node --check --input-type=module < escena$n.js 2>&1 | grep -oP "Identifier '\K[^']+"); [ -z "$e" ]&&break; echo "choca $e"; sed -i -E "s/\b$e\b/${e}q$k/g" short$k.js; python3 build56.py $n;done
node --check --input-type=module < escena$n.js && echo ok
