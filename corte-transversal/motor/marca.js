import {R,gl} from './motor.js';
const CORTES=[];
const noise=()=>0;
const params=new URLSearchParams(location.search),modo=params.get('m')||'foto';
const [cw,chh]=modo=='foto'?[800,800]:[2560,1440];
function eyes2(){}
R.setSize(cw/2*1.5,chh/2*1.5,false);comp.setSize(cw/2*1.5,chh/2*1.5);grade.uniforms.px.value.set(1/cw,1/chh);cam.aspect=cw/chh;
const oc=document.createElement('canvas');oc.width=cw;oc.height=chh;const ox=oc.getContext('2d');
const pared=mesh(new THREE.PlaneGeometry(12,8),CON,0,1.5,-2.2);CON.map.repeat.set(3,2);pared.visible=false;const PF=foco('#ffb878',0,-.6,2.4,1.2,-1.5,1.2,-1.2,.45,S,1,1024),PB=foco('#4a86ff',0,-3.2,2.4,-1.2,-1.5,1.2,-1.2,.6,S,0);
window.cuadro=t=>{for(const o of[FR,SH,cabs,ARM])o.visible=false;CT.visible=true;CAB.visible=false;for(const l of[RED,LR,LF,LB])l.intensity=0;CT.position.set(0,0,-1.75);HE.intensity=.15;grade.uniforms.ab.value=0;grade.uniforms.t.value=3;
 CL1.intensity=70;CL2.intensity=22;CL3.intensity=1.6;CL3.color.set('#ffb080');eyesC(1.12,0,.03,1);boca(1);
 if(modo=='foto'){grade.uniforms.ex.value=1.15;p.g.visible=false;camset(.02,1.47,.25,0,1.47,-1.75,41,0);comp.render();ox.drawImage(gl,0,0,cw,chh)}
 else{grade.uniforms.ex.value=1.15;pared.visible=true;CT.position.set(.84,0,-1.75);camset(0,1.44,4.2,0,1.44,-1.5,lp(23,23,0),0);eyesC(1.1,-.30,.0,1);CL2.intensity=30;
  S.add(p.g);p.g.scale.setScalar(1);p.g.position.set(-1.52,.02,-1.2);p.g.visible=true;PF.intensity=26;PB.intensity=30;pose(1,{ny:.55,body:.5,k:.7,nx:.02,g:.25});p.mira(.35,0);p.cara({wide:.9,browup:.8,open:.2,part:.3});comp.render();ox.drawImage(gl,0,0,cw,chh);
  const g=ox.createLinearGradient(700,0,1860,0);g.addColorStop(0,'rgba(4,4,8,0)');g.addColorStop(.3,'rgba(4,4,8,.0)');g.addColorStop(1,'rgba(4,4,8,0)');ox.fillStyle=g;ox.fillRect(0,0,cw,chh);
  ox.textAlign='left';ox.fillStyle='#fff';ox.shadowColor='rgba(0,0,0,.95)';ox.shadowBlur=40;ox.font='700 112px Archivo';ox.font='700 138px Archivo';ox.fillText('Pick or',556,680);ox.fillStyle='#ff5a2c';ox.fillText('Panic',556,816);ox.font='700 46px Archivo';ox.fillStyle='#ffb27a';ox.fillText('You pick what happens next.',564,892);ox.shadowBlur=0}
 return oc.toDataURL('image/png').split(',')[1]};
const planta0=()=>{beams.position.y=.9};
