// ==== piezas comunes de los Shorts 3 y 4
// ropa de 1945 (uniforme azul) o jersey normal
const JER=p.ms.find(o=>o.material.normalMap&&o.castShadow&&!o.material.vertexColors&&o.material.side==2)||p.ms.find(o=>o.material.normalMap&&o.castShadow);const JC=JER.material.color.clone(),J45=new THREE.Color('#1d3a66');
// monton de cables en el foso: aros que van cayendo
const BOB=PZ.children.filter(o=>o.material===KT);BOB.forEach(o=>o.geometry.computeBoundingSphere());
const MON=[];for(let j=0;j<34;j++){const q=j/34,R=lp(1.15,.42,q)*(.8+.4*rnd()),P=[],n=70,cx0=(rnd()-.5)*.9*(1-q*.6),cz=(rnd()-.5)*.8*(1-q*.6)+.1,f=rnd()*6.28;for(let k=0;k<=n;k++){const a=k/n*6.283*1.93+f,w=1+.16*Math.sin(3*a+j)+.08*Math.sin(5*a+j*2);P.push(new THREE.Vector3(cx0+Math.cos(a)*R*w,.07*Math.sin(2*a+j)+.05*Math.sin(k*.35+j),cz+Math.sin(a)*R*w))}const o=mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(P),130,.034,8),KT,0,0,0,PZ);o.userData={y:-.62+j*.047,v:rnd()};MON.push(o)}
// llegan(u): u=cuantos aros han caido; ap=aplastado 0..1
const llegan=(u,ap=0,t=0)=>MON.forEach((o,j)=>{const k=u-j;o.visible=k>0;const y=-.62+(o.userData.y+.62)*(1-.55*ap);const f=Math.max(0,1-k/3);o.position.y=y+f*f*4+.03*ap*Math.sin(t*30+j)*Math.exp(-ap*2);o.rotation.x=f*.5*(o.userData.v-.5);o.rotation.y=f*2});
const PZk=foco('#ffb468',0,2.0,2.6,2.6,0,.0,0,.6,PZ,1,1024);
// aire que empuja desde abajo
const AIR=[...Array(150)].map(()=>{const m=mesh(new THREE.BoxGeometry(.013,1,.013),new THREE.MeshBasicMaterial({color:new THREE.Color(.75,1.35,2.2),transparent:true,opacity:.6,depthWrite:false}),0,0,0,S);m.castShadow=m.receiveShadow=false;return{m,x:rnd()*2-1,z:rnd()*2-1,p:rnd(),v:.7+rnd()*.6}});
const aire=(t,k,alto=4)=>AIR.forEach(q=>{const u=(t*q.v*.9+q.p)%1;q.m.visible=k>.01;const y=-alto+(alto-.25)*(1-Math.pow(1-u,2.2)),ab=Math.max(0,u-.78)/.22;q.m.position.set(q.x*.95*(1+ab*.28*0),y,q.z*.8);q.m.scale.set(1,(.7-.45*u)*(.4+.6*k),1);q.m.material.opacity=.75*k*Math.sin(Math.PI*u)});
// hueco estrecho
const TI=grupo(S);for(const s of[-1,1])caja(.3,60,3.4,CON,s*1.42,0,-.2,TI,.5);caja(4,60,.3,CON,0,0,-1.6,TI,.5);
// iman del freno
const IMA=grupo(FR,0,1.02,.0);const IM=new THREE.MeshStandardMaterial({color:'#b8682c',roughness:.35,metalness:.8,emissive:'#3f9bff',emissiveIntensity:0});for(const s of[-1,1]){const c=cil(.24,.42,IRD,s*1.12,0,0,IMA,40);c.rotation.z=Math.PI/2;for(let i=0;i<9;i++){const r=mesh(new THREE.TorusGeometry(.245,.024,10,48),IM,s*(.95+i*.042),0,0,IMA);r.rotation.y=Math.PI/2}}
const RAY=[...Array(6)].map((_,i)=>{const m=mesh(new THREE.BufferGeometry(),new THREE.MeshBasicMaterial({color:new THREE.Color(1.6,3.2,8)}),0,0,0,IMA);m.castShadow=m.receiveShadow=false;m.frustumCulled=false;return m});const IL=punto('#4aa0ff',0,5,0,.1,.9,IMA);
const iman=(t,k)=>{IM.emissiveIntensity=1.5*k*(.75+.25*Math.sin(t*37));IL.intensity=16*k*(.75+.35*Math.abs(noise(t*2,5)));RAY.forEach((m,i)=>{m.visible=k>.05;if(!m.visible)return;const s=i%2?1:-1,P=[];const q=Math.floor(t*18)+i*7,z=n=>{const v=Math.sin(q*12.9898+n*78.233)*43758.5453;return v-Math.floor(v)-.5};const y0=z(1)*.36;for(let j=0;j<=6;j++)P.push(new THREE.Vector3(s*(.90-j*.13),y0*(1-j/6)+z(j+2)*.13+.12,.2+z(j+9)*.12));m.geometry.dispose();m.geometry=new THREE.TubeGeometry(new THREE.CatmullRomCurve3(P),20,.007*k,4)})};
// freno a voluntad: b=0 abierto, 1 cerrado
const fren=(t,b,an,s0=1e9)=>{freno(t,1e9,0,0);IMA.visible=true;SHO.forEach((o,i)=>o.rotation.z=(i?-1:1)*b*.16);SPR.scale.x=1+.35*b;SPR.position.y=1.02-b*.06;dr.rotation.z=an;const u=t-s0;SPK.forEach(q=>{const w=u-q.t;q.m.visible=w>0&&w<.4;if(q.m.visible){const vx=q.s*Math.cos(q.a)*q.v,vy=Math.sin(q.a+.5)*q.v;q.m.position.set(q.s*.6+vx*w,.15+vy*w-4*w*w,.28+w*.8);q.m.rotation.z=Math.atan2(vy-8*w,vx)}});SP2.intensity=u>0?6*Math.exp(-u*3):0;G.sk=u>0?.06*Math.exp(-u*4):.003};
MIO.push(PZ,TI);
const rst0=rst;let rstB=()=>{rst0();AIR.forEach(q=>q.m.visible=false);PZk.intensity=0;IMA.visible=false;IL.intensity=0;IM.emissiveIntensity=0;RAY.forEach(m=>m.visible=false);MON.forEach(o=>o.visible=false);BOB.forEach(o=>o.visible=true);JER.material.color.copy(JC);FL.intensity=55;FL2.intensity=28;NYd.intensity=1.5;NYh.intensity=1.4;BOM.visible=true;SHl.intensity=0;PZb.position.set(-1.6,5.5,2.4)};
const y45=()=>JER.material.color.copy(J45);
const cae=(d,v=3,a=2.9)=>{beams.position.y=(v*d+a*d*d)%fl};
const fosa=()=>{solo();PZ.visible=true;CT.visible=false;BOB.forEach(o=>o.visible=false);PZk.intensity=90;PZb.intensity=70;HE.intensity=.3};
const SHl=punto('#8fa8ff',0,14,0,0,.4,S);
