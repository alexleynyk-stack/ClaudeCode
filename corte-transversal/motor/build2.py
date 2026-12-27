h=open('escena1.js').read().split('// ---- planos')[0]
h=h.replace("fetch('voz.json')","fetch('voz2.json')")
h=h.replace("String((i+N/2)%N+1)","String(i+N/2+1)").replace("pl.castShadow=false}\ncaja(4.6","pl.castShadow=false;g.visible=i+N/2+1<=12}\ncaja(4.6")
h=h.replace("export const CORTES","const CORTES")
t=open('escena1.js').read()
fn=t[t.index("function eyesC"):t.index("const CH=chunks")]
open('escena2.js','w').write(h+open('short1.js').read()+fn+"const CH=chunks(J);window.listo=1;window.CORTES=CORTES;\n")
