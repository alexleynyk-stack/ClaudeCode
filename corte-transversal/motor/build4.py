import re
h=open('escena1.js').read().split('// ---- planos')[0]
h=h.replace("fetch('voz.json')","fetch('voz4.json')")
h=h.replace("String((i+N/2)%N+1)","String(i+N/2+1)").replace("pl.castShadow=false}\ncaja(4.6","pl.castShadow=false;g.visible=i+N/2+1<=12}\ncaja(4.6")
t=open('escena1.js').read();fn=t[t.index("function eyesC"):t.index("const CH=chunks")]
s=open('short1.js').read();piezas=s.split('// ---- planta por tiempo')[0]
base=s[s.index("let G,Ee"):s.index("const PL=[")];fin=s[s.index("function tarjeta2"):s.index("const CORTES")]
l=open('long1.js').read();dec=l.split('// ---- planos')[0]
# funciones comunes del largo (sin la persona de Otis)
a=dec.index("PLT.add(o2.g)");b=dec.index("const oP=");dec=dec[:a]+"\n"+dec[b:]
ln=[x.split(';const res0')[0]+(';' if x.startswith('const MIO') else '') for x in l.split('\n') if x.startswith(('const MIO=','const RF=','const solo=','const foso=','function ny('))]
open('escena4.js','w').write(h+piezas+"const noise=(t,s)=>fbm(t*9+s*31,s*17+3,2)-.5;\n"+base+fin+fn+dec+'\n'.join(ln)+'\n'+open('short2.js').read()+"\nconst CH=chunks(J);window.listo=1;window.CORTES=CORTES;window.J_FIN=J.dur;\n")
