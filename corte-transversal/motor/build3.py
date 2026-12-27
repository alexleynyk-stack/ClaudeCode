h=open('escena1.js').read().split('// ---- planos')[0]
h=h.replace("fetch('voz.json')","fetch('voz3.json')")
h=h.replace("String((i+N/2)%N+1)","String(i+N/2+1)").replace("pl.castShadow=false}\ncaja(4.6","pl.castShadow=false;g.visible=i+N/2+1<=12}\ncaja(4.6")
t=open('escena1.js').read();fn=t[t.index("function eyesC"):t.index("const CH=chunks")]
s=open('short1.js').read();piezas=s.split('// ---- planta por tiempo')[0]
base=s[s.index("let G,Ee"):s.index("const PL=[")];fin=s[s.index("function tarjeta2"):s.index("const CORTES")]
open('escena3.js','w').write(h+piezas+"const noise=(t,s)=>fbm(t*9+s*31,s*17+3,2)-.5;const planta=F=>{beams.position.y=(N/2-(F-1))*fl};\n".replace("const planta=F=>{beams.position.y=(N/2-(F-1))*fl};" if "const planta=F" in piezas else "@@","")+base+fin+fn+open('long1.js').read()+"\nconst CH=chunks(J,40);window.listo=1;window.CORTES=CORTES;window.J_FIN=J.dur;\n")
