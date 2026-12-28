# build56.py 5|6 : monta escena5/escena6 (Shorts del 31 y del 1) sobre la base del Short 2
import re,sys
n=sys.argv[1];s2=open('short2.js').read();b=open('escena4.js').read()
b=b[:b.index("// ==== decorados del Short 2")].replace("voz4.json",f"voz{n}.json")
a,r=s2.split("const B7=",1);r=r[r.index("// seis cables: uno extra"):]
open(f'escena{n}.js','w').write(b+a+open('extra56.js').read()+open(f'short{int(n)-2}.js').read()+"\n"+r+"\nconst CH=chunks(J);window.listo=1;window.CORTES=CORTES;window.J_FIN=J.dur;\n")
