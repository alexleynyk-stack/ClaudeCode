// cartel.mjs foto salida arriba abajo [medio] : rotula una portada vertical 1080x1920
import {createRequire} from 'module';import fs from 'fs';const {chromium}=createRequire('/opt/node22/lib/node_modules/')('playwright');
const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});const B=f=>fs.readFileSync(f).toString('base64');
for(const l of fs.readFileSync(process.argv[2],'utf8').trim().split('\n')){const[f,o,a,d,m]=l.split('|');
await p.setContent(`<style>@font-face{font-family:A;src:url(data:font/woff2;base64,${B('node_modules/@fontsource/archivo/files/archivo-latin-700-normal.woff2')})}body{margin:0}canvas{display:block}</style><canvas width=1080 height=1920></canvas>`);
await p.evaluate(async([f,a,d,m])=>{await document.fonts.load('700 100px A');const i=new Image;i.src='data:image/jpeg;base64,'+f;await i.decode();const c=document.querySelector('canvas').getContext('2d');c.drawImage(i,0,0,1080,1920);c.textAlign='center';c.lineJoin='round';c.strokeStyle='#0a0608';c.shadowColor='rgba(0,0,0,.95)';
const T=(s,y,mx,k)=>{c.font='700 400px A';const z=Math.min(mx,400*960/c.measureText(s).width);c.font=`700 ${z}px A`;c.lineWidth=34;c.shadowBlur=50;c.strokeText(s,540,y);c.shadowBlur=0;c.fillStyle=k;c.fillText(s,540,y)};T(a,370,330,'#fff');if(m)T(m,540,130,'#ffd08a');T(d,1650,300,'#fff')},[B(f),a,d,m||'']);
await p.screenshot({path:o,type:'jpeg',quality:88})}await b.close();
