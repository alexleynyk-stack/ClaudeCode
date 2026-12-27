h=open('escena1.js').read().split('// ---- planos')[0]
h=h.replace("fetch('voz.json')","fetch('voz2.json')")
h=h.replace("String((i+N/2)%N+1)","String(i+N/2+1)").replace("pl.castShadow=false}\ncaja(4.6","pl.castShadow=false;g.visible=i+N/2+1<=12}\ncaja(4.6")
h=h.replace("export const CORTES","const CORTES")
t=open('escena1.js').read()
fn=t[t.index("function eyesC"):t.index("const CH=chunks")]
open('marca_.js','w').write("import {R,gl} from './motor.js';\n"+h.replace('.75:','.75:')+open('marca.js').read().split('\n',1)[1]+fn+"const CH=chunks(J);window.listo=1;window.CORTES=CORTES;\n")
