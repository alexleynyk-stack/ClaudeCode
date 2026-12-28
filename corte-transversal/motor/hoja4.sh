# hoja4.sh salida p0_.5 ... : pruebas verticales del Short 2 (4 procesos, 8 por fila)
o=$1;shift;rm -rf h_$o;mkdir h_$o;a=("$@");for k in 0 1 2 3;do b=();for((i=k;i<${#a[@]};i+=4));do b+=(${a[i]});done;[ ${#b[@]} -gt 0 ]&&timeout 200 node r.mjs escena4 s 360 h_$o ${b[@]} & done;wait
f=();for t in "$@";do f+=(h_$o/$t.jpg);done;python3 -c "
import sys;from PIL import Image
f=sys.argv[2:];w,h,n=288,512,7;r=-(-len(f)//n);o=Image.new('RGB',(w*min(n,len(f)),h*r))
for i,p in enumerate(f):
  try:o.paste(Image.open(p).resize((w,h)),(i%n*w,i//n*h))
  except Exception as e:print(e)
o.save(sys.argv[1])" $o.jpg ${f[@]}
