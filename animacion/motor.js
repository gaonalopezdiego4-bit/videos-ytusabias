import * as T from 'three';
import {LineSegments2} from 'three/addons/lines/LineSegments2.js';
import {LineSegmentsGeometry} from 'three/addons/lines/LineSegmentsGeometry.js';
import {LineMaterial} from 'three/addons/lines/LineMaterial.js';
import {GTAOPass} from 'three/addons/postprocessing/GTAOPass.js';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
import {CW,CH,FX,FY,lerp,cl,ease,spring} from './chars.js';
const V=new URLSearchParams(location.search).get('v'),W=1080,H=1920,FPS=30,PI=Math.PI;
await document.fonts.load('900 70px LF');await document.fonts.ready;

let sd=7;const rnd=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};
const R=new T.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true});R.setSize(W,H);R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;R.toneMapping=T.ACESFilmicToneMapping;
const S=new T.Scene(),cam=new T.PerspectiveCamera(52,W/H,.05,60);
const out=document.createElement('canvas');out.width=W;out.height=H;const X=out.getContext('2d');
const cv=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t};
const grime=(g,w,h,n=60,a=.05)=>{for(let i=0;i<n;i++){const x=rnd()*w,y=rnd()*h,r=20+rnd()*130;const q=g.createRadialGradient(x,y,0,x,y,r);const d=rnd()>.5?'0,0,0':'255,255,255';q.addColorStop(0,`rgba(${d},${a})`);q.addColorStop(1,`rgba(${d},0)`);g.fillStyle=q;g.fillRect(x-r,y-r,2*r,2*r)}
 g.strokeStyle='rgba(20,10,10,.28)';for(let i=0;i<n/3;i++){g.lineWidth=1+rnd()*2;g.beginPath();const x=rnd()*w,y=rnd()*h;g.moveTo(x,y);g.lineTo(x+(rnd()-.5)*50,y+(rnd()-.5)*26);g.stroke()}};
const mat=(c,o={})=>new T.MeshStandardMaterial({color:c,roughness:.72,...o});
const lm=[],edges=[],actors=[];const lineM=(w=.011)=>{const m=new LineMaterial({color:0x17100e,linewidth:w,worldUnits:true});m.resolution.set(W,H);lm.push(m);return m};const LM=lineM(),LMt=lineM(.007);
function mesh(geo,m,x,y,z,o={}){const k=new T.Mesh(geo,m);k.position.set(x,y,z);if(o.r)k.rotation.set(...o.r);k.castShadow=o.cast!==false;k.receiveShadow=true;if(o.edge!==false){const l=new LineSegments2(new LineSegmentsGeometry().fromEdgesGeometry(new T.EdgesGeometry(geo,o.ang||28)),o.thin?LMt:LM);k.add(l);edges.push(l)}k.userData.fg=!!o.fg;k.userData.occ=!!o.occ;(o.p||S).add(k);return k}
const ball=(q)=>{const g=new T.IcosahedronGeometry(q,1),p=g.attributes.position;for(let i=0;i<p.count;i++){const k=.78+.42*Math.abs(Math.sin(p.getX(i)*91+p.getY(i)*57+p.getZ(i)*133+q*400));p.setXYZ(i,p.getX(i)*k,p.getY(i)*k,p.getZ(i)*k)}g.computeVertexNormals();return g};
const box=(w,h,d,m,x,y,z,o)=>mesh(new T.BoxGeometry(w,h,d),m,x,y,z,o),cyl=(a,b,h,m,x,y,z,o)=>mesh(new T.CylinderGeometry(a,b,h,28),m,x,y,z,o);
const planks=(base,dark)=>cv(1024,1024,(g,w,h)=>{for(let i=0;i<8;i++){const x=i*128;g.fillStyle=base[i%base.length];g.fillRect(x,0,128,h);g.strokeStyle=dark;for(let j=0;j<9;j++){g.globalAlpha=.16+rnd()*.2;g.lineWidth=1.5+rnd()*2.5;const a=x+8+rnd()*112;g.beginPath();g.moveTo(a,0);g.bezierCurveTo(a+12,h*.3,a-14,h*.6,a+4,h);g.stroke()}g.globalAlpha=1;g.fillStyle='#1d120d';g.fillRect(x-3,0,6,h);const y=(i*389)%1024;g.fillRect(x,y,128,6);g.beginPath();g.arc(x+18,y+22,4,0,7);g.arc(x+110,y+22,4,0,7);g.fill()}grime(g,w,h,50,.09)});
const rep=(t,a,b)=>{t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(a,b);return t};
const sign=(w,h,tw,f,x,y,z,o)=>{const t=cv(tw,Math.round(tw*h/w),f);return box(w,h,.05,[1,1,1,1,0,1].map(q=>q?mat('#3a2a22'):mat('#fff',{map:t})),x,y,z,o)};
// luz sobre los personajes: tono={k:fuerza,sombra:'r,g,b',luz:'r,g,b',der:1 si la luz viene de la derecha}
const tono={k:0,sombra:'20,10,60',luz:'255,190,110',der:0};
const sombra=(g)=>{g.save();g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-atop';const d=tono.der,q=g.createLinearGradient(d?950:250,500,d?250:950,1150);q.addColorStop(0,`rgba(${tono.luz},${.30*tono.k})`);q.addColorStop(.3,`rgba(${tono.luz},0)`);q.addColorStop(.5,`rgba(${tono.sombra},0)`);q.addColorStop(1,`rgba(${tono.sombra},${.52*tono.k})`);g.fillStyle=q;g.fillRect(0,0,CW,CH);const v=g.createLinearGradient(0,1000,0,CH);v.addColorStop(0,`rgba(${tono.sombra},0)`);v.addColorStop(1,`rgba(${tono.sombra},${.12*tono.k})`);g.fillStyle=v;g.fillRect(0,0,CW,CH);g.restore()};
// personaje = lámina dibujada
function actor(draw){const c=document.createElement('canvas');c.width=CW;c.height=CH;const g=c.getContext('2d'),t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;
 const m=new T.Mesh(new T.PlaneGeometry(CW/500,CH/500),new T.MeshBasicMaterial({map:t,transparent:true,toneMapped:false,alphaTest:.02,side:T.DoubleSide}));m.geometry.translate(0,CH/1000-(CH-FY)/500,0);m.castShadow=true;m.customDepthMaterial=new T.MeshDepthMaterial({depthPacking:T.RGBADepthPacking,map:t,alphaTest:.5});m.renderOrder=5;S.add(m);m.userData.actor=true;actors.push(m);
 const sh=new T.Mesh(new T.PlaneGeometry(1.5,.7),new T.MeshBasicMaterial({map:cv(256,128,(q)=>{const r=q.createRadialGradient(64,64,0,64,64,62);r.addColorStop(0,'rgba(10,4,12,.75)');r.addColorStop(1,'rgba(10,4,12,0)');q.scale(2,1);q.fillStyle=r;q.fillRect(0,0,128,128)}),transparent:true,depthWrite:false,toneMapped:false}));sh.rotation.x=-PI/2;S.add(sh);
 return{m,sh,set(p,x,y,z,s=1){m.visible=sh.visible=true;draw(g,p);if(tono.k)sombra(g,t);t.needsUpdate=true;m.position.set(x,y,z);m.scale.setScalar(s);sh.position.set(x,y+.012,z);sh.scale.setScalar(s*(1-cl((p.dy||0)/500)));m.rotation.y=Math.atan2(cam.position.x-x,cam.position.z-z)},hide(){m.visible=sh.visible=false}}}
const glowTex=cv(256,256,g=>{const r=g.createRadialGradient(128,128,0,128,128,128);r.addColorStop(0,'rgba(255,255,255,1)');r.addColorStop(.35,'rgba(255,255,255,.35)');r.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=r;g.fillRect(0,0,256,256)});
const glow=new T.Sprite(new T.SpriteMaterial({map:glowTex,color:0xffc65a,blending:T.AdditiveBlending,transparent:true,depthWrite:false,toneMapped:false}));glow.renderOrder=3;S.add(glow);
const hemi=new T.HemisphereLight(0xffffff,0x554433,1);S.add(hemi);
const sun=new T.DirectionalLight(0xffffff,3);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);Object.assign(sun.shadow.camera,{left:-8,right:8,top:8,bottom:-8,near:.5,far:34});sun.shadow.bias=-.0006;sun.shadow.normalBias=.02;S.add(sun,sun.target);
const pt=new T.PointLight(0xffc46a,0,14,1.6);pt.castShadow=true;pt.shadow.mapSize.set(512,512);pt.shadow.bias=-.004;S.add(pt);

S.environment=new T.PMREMGenerator(R).fromScene(new RoomEnvironment(),.04).texture;S.environmentIntensity=.35;
// oclusión ambiental a baja resolución
const AW=360,AH=640,ao=new GTAOPass(S,cam,AW,AH),aoT=new T.WebGLRenderTarget(AW,AH),aoD=new T.WebGLRenderTarget(4,4);ao.output=GTAOPass.OUTPUT.Denoise;ao.updateGtaoMaterial({radius:.55,distanceExponent:1.2,thickness:1.2,scale:1.35,samples:12});
const aoC=document.createElement('canvas');aoC.width=AW;aoC.height=AH;const aoX=aoC.getContext('2d'),aoP=new Uint8Array(AW*AH*4);
const tmp=document.createElement('canvas');tmp.width=W/4;tmp.height=H/4;const G=tmp.getContext('2d');
const bgC=document.createElement('canvas');bgC.width=W;bgC.height=H;const bgX=bgC.getContext('2d');
const noiseC=[0,1,2,3].map(()=>{const c=document.createElement('canvas');c.width=c.height=256;const g=c.getContext('2d'),d=g.createImageData(256,256);for(let i=0;i<d.data.length;i+=4){d.data[i]=d.data[i+1]=d.data[i+2]=rnd()*255;d.data[i+3]=9}g.putImageData(d,0,0);return c});
const occM=new T.MeshBasicMaterial({colorWrite:false}); // tapa a los personajes sin pintarse
export function compose(f,t,over,grade,caps){
 for(const a of actors)if(!a.userData.fixed)a.rotation.y=Math.atan2(cam.position.x-a.position.x,cam.position.z-a.position.z);
 const vis=[];S.traverseVisible(o=>{if(o.isMesh||o.isSprite)vis.push(o)});
 const hide=l=>{l.forEach(o=>o.layers.disableAll())},show=l=>l.forEach(o=>o.layers.enable(0));
 // 1. fondo (los personajes solo proyectan sombra)
 actors.forEach(a=>{a.material.colorWrite=false;a.material.depthWrite=false});R.shadowMap.autoUpdate=true;R.shadowMap.needsUpdate=true;R.setClearAlpha(1);pt.visible=pt.intensity>0;const q=grade.dof>=4?.6:1;R.setViewport(0,0,W*q,H*q);R.setScissor(0,0,W*q,H*q);R.setScissorTest(q<1);R.render(S,cam);R.setViewport(0,0,W,H);R.setScissorTest(false);
 bgX.globalCompositeOperation='source-over';bgX.drawImage(R.domElement,0,H-H*q,W*q,H*q,0,0,W,H);
 // 2. oclusión
 const noAO=vis.filter(o=>o.userData.actor||o.isSprite||o.material.transparent||edges.includes(o));noAO.forEach(o=>o.visible=false);const bg=S.background;S.background=null;R.shadowMap.autoUpdate=false;R.shadowMap.needsUpdate=false;
 const ed=edges.filter(o=>o.visible);ed.forEach(o=>o.visible=false);ao.render(R,aoT,aoD);R.readRenderTargetPixels(aoT,0,0,AW,AH,aoP);ed.forEach(o=>o.visible=true);noAO.forEach(o=>o.visible=true);R.setRenderTarget(null);
 const id=aoX.createImageData(AW,AH);for(let y=0;y<AH;y++)for(let x=0;x<AW;x++){const i=(y*AW+x)*4,j=((AH-1-y)*AW+x)*4,v=aoP[j];id.data[i]=Math.min(255,v*.85+38);id.data[i+1]=Math.min(255,v*.92+20);id.data[i+2]=Math.min(255,v*.88+30);id.data[i+3]=255}aoX.putImageData(id,0,0);
 bgX.globalCompositeOperation='multiply';bgX.imageSmoothingQuality='high';bgX.globalAlpha=grade.ao??.85;bgX.drawImage(aoC,0,0,W,H);bgX.globalAlpha=1;
 X.globalCompositeOperation='source-over';X.globalAlpha=1;const d=grade.dof||0;if(d){const o=d*3;X.filter=`blur(${d}px)`;X.drawImage(bgC,-o,-o*H/W,W+2*o,H+2*o*H/W);X.filter='none'}else X.drawImage(bgC,0,0);
 if(grade.pre){X.save();grade.pre();X.restore()}
 // 3. personajes y muebles de primer plano, nítidos
 actors.forEach(a=>{a.material.colorWrite=true;a.material.depthWrite=true});const back=vis.filter(o=>!o.userData.actor&&!o.userData.fg&&!o.parent.userData.fg&&!o.userData.occ);const oc=vis.filter(o=>o.userData.occ).map(o=>[o,o.material]);oc.forEach(q=>q[0].material=occM);hide(back);R.setClearColor(0,0);R.setClearAlpha(0);R.render(S,cam);show(back);oc.forEach(q=>q[0].material=q[1]);S.background=bg;X.drawImage(R.domElement,0,0);
 over.forEach(o=>{X.save();o();X.restore()});
 G.filter='brightness(.8) contrast(1.7) blur(9px)';G.drawImage(out,0,0,tmp.width,tmp.height);X.globalCompositeOperation='screen';X.globalAlpha=grade.bloom??.3;X.drawImage(tmp,0,0,W,H);X.globalCompositeOperation='source-over';X.globalAlpha=1;
 const v=X.createRadialGradient(W/2,H*.47,H*.28,W/2,H*.47,H*.66);v.addColorStop(0,'rgba(8,4,18,0)');v.addColorStop(1,`rgba(8,4,18,${grade.vig??.4})`);X.fillStyle=v;X.fillRect(0,0,W,H);
 if(grade.flash>0){X.fillStyle=`rgba(255,240,200,${grade.flash})`;X.fillRect(0,0,W,H)}
 X.fillStyle=X.createPattern(noiseC[f%4],'repeat');X.fillRect(0,0,W,H);
 const c=caps.find(c=>t>=c.s-.02&&t<c.e);if(c){const s=.88+.12*cl((t-c.s+.04)/.09);X.save();X.translate(W/2,1400);X.scale(s,s);text(c.x,0,0,78,'#fff',17);X.restore()}
 return out.toDataURL('image/jpeg',.95)}
export function text(x,a,b,z,col='#fff',lw=z*.2,st='#000'){X.font=`900 ${z}px LF`;X.textAlign='center';X.lineJoin='round';X.lineWidth=lw;X.strokeStyle=st;X.strokeText(x,a,b);X.fillStyle=col;X.fillText(x,a,b)}
export function subtitles(words,end,L){words=words.map(w=>[w[0],w[1],Math.min(w[2],L[w[3]].e),w[3]]);const caps=[];let c=null;for(const w of words){let tx=w[0];if(!c||c.k!==w[3])tx=tx.replace(/^[a-zé]/,q=>q.toUpperCase());if(c&&c.k===w[3]&&!/[.!?…,:]$/.test(c.x)&&(c.x+' '+tx).length<=11){c.x+=' '+tx;c.e=w[2]}else{c={x:tx,s:w[1],e:w[2],k:w[3]};caps.push(c)}}caps.forEach((c,i)=>{const n=caps[i+1];c.e=n?Math.min(n.s,c.e+.15):end-.1});return caps}
export const blink=(t,...a)=>{let o=1;for(const b of a){const d=Math.abs(t-b);if(d<.09)o=Math.min(o,d/.09)}return o};
export const look=(px,py,pz,tx,ty,tz,fov=50,roll=0)=>{cam.position.set(px,py,pz);cam.fov=fov;cam.up.set(Math.sin(roll),Math.cos(roll),0);cam.updateProjectionMatrix();cam.lookAt(tx,ty,tz);cam.updateMatrixWorld()};
export const mixv=(a,b,k)=>a.map((v,i)=>lerp(v,b[i],k));
export const proj=(x,y,z)=>{const v=new T.Vector3(x,y,z).project(cam);return[(v.x+1)*W/2,(1-v.y)*H/2]};
export const hsh=i=>{const s=Math.sin(i*127.1+3.7)*43758.5453;return s-Math.floor(s)};
export function blob(x,y,r,fill,a=1,st='#17100e'){X.globalAlpha=a;X.beginPath();X.arc(x,y,r,0,7);X.fillStyle=fill;X.fill();if(st){X.lineWidth=Math.max(3,r*.14);X.strokeStyle=st;X.stroke()}X.globalAlpha=1}
export {T,S,R,cam,X,W,H,FPS,PI,cv,grime,rnd,mat,mesh,box,cyl,planks,rep,sign,actor,glow,hemi,sun,pt,LM,tono};
