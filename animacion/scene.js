import * as T from 'three';
import {LineSegments2} from 'three/addons/lines/LineSegments2.js';
import {LineSegmentsGeometry} from 'three/addons/lines/LineSegmentsGeometry.js';
import {LineMaterial} from 'three/addons/lines/LineMaterial.js';
import {CW,CH,FX,FY,bulb,match,lerp,cl,ease,spring} from './chars.js';
const V=new URLSearchParams(location.search).get('v'),W=1080,H=1920,FPS=30,PI=Math.PI;
await document.fonts.load('900 70px LF');await document.fonts.ready;
const track=await(await fetch(V+'.track.json')).json();
let sd=7;const rnd=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};
const R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(W,H);R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;R.toneMapping=T.ACESFilmicToneMapping;
const S=new T.Scene(),cam=new T.PerspectiveCamera(52,W/H,.05,60);
const out=document.createElement('canvas');out.width=W;out.height=H;const X=out.getContext('2d');
const cv=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t};
const grime=(g,w,h,n=60,a=.05)=>{for(let i=0;i<n;i++){const x=rnd()*w,y=rnd()*h,r=20+rnd()*130;const q=g.createRadialGradient(x,y,0,x,y,r);const d=rnd()>.5?'0,0,0':'255,255,255';q.addColorStop(0,`rgba(${d},${a})`);q.addColorStop(1,`rgba(${d},0)`);g.fillStyle=q;g.fillRect(x-r,y-r,2*r,2*r)}
 g.strokeStyle='rgba(20,10,10,.28)';for(let i=0;i<n/3;i++){g.lineWidth=1+rnd()*2;g.beginPath();const x=rnd()*w,y=rnd()*h;g.moveTo(x,y);g.lineTo(x+(rnd()-.5)*50,y+(rnd()-.5)*26);g.stroke()}};
const mat=(c,o={})=>new T.MeshStandardMaterial({color:c,roughness:.72,...o});
const lm=[];const lineM=(w=.011)=>{const m=new LineMaterial({color:0x17100e,linewidth:w,worldUnits:true});m.resolution.set(W,H);lm.push(m);return m};const LM=lineM(),LMt=lineM(.007);
function mesh(geo,m,x,y,z,o={}){const k=new T.Mesh(geo,m);k.position.set(x,y,z);if(o.r)k.rotation.set(...o.r);k.castShadow=o.cast!==false;k.receiveShadow=true;if(o.edge!==false){const l=new LineSegments2(new LineSegmentsGeometry().fromEdgesGeometry(new T.EdgesGeometry(geo,o.ang||28)),o.thin?LMt:LM);k.add(l)}(o.p||S).add(k);return k}
const ball=(q)=>{const g=new T.IcosahedronGeometry(q,1),p=g.attributes.position;for(let i=0;i<p.count;i++){const k=.78+.42*Math.abs(Math.sin(p.getX(i)*91+p.getY(i)*57+p.getZ(i)*133+q*400));p.setXYZ(i,p.getX(i)*k,p.getY(i)*k,p.getZ(i)*k)}g.computeVertexNormals();return g};
const box=(w,h,d,m,x,y,z,o)=>mesh(new T.BoxGeometry(w,h,d),m,x,y,z,o),cyl=(a,b,h,m,x,y,z,o)=>mesh(new T.CylinderGeometry(a,b,h,28),m,x,y,z,o);
const planks=(base,dark)=>cv(1024,1024,(g,w,h)=>{for(let i=0;i<8;i++){const x=i*128;g.fillStyle=base[i%base.length];g.fillRect(x,0,128,h);g.strokeStyle=dark;for(let j=0;j<9;j++){g.globalAlpha=.16+rnd()*.2;g.lineWidth=1.5+rnd()*2.5;const a=x+8+rnd()*112;g.beginPath();g.moveTo(a,0);g.bezierCurveTo(a+12,h*.3,a-14,h*.6,a+4,h);g.stroke()}g.globalAlpha=1;g.fillStyle='#1d120d';g.fillRect(x-3,0,6,h);const y=(i*389)%1024;g.fillRect(x,y,128,6);g.beginPath();g.arc(x+18,y+22,4,0,7);g.arc(x+110,y+22,4,0,7);g.fill()}grime(g,w,h,50,.09)});
const rep=(t,a,b)=>{t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(a,b);return t};
const sign=(w,h,tw,f,x,y,z,o)=>{const t=cv(tw,Math.round(tw*h/w),f);return box(w,h,.05,[1,1,1,1,0,1].map(q=>q?mat('#3a2a22'):mat('#fff',{map:t})),x,y,z,o)};
// personaje = lámina dibujada
function actor(draw){const c=document.createElement('canvas');c.width=CW;c.height=CH;const g=c.getContext('2d'),t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;
 const m=new T.Mesh(new T.PlaneGeometry(CW/500,CH/500),new T.MeshBasicMaterial({map:t,transparent:true,toneMapped:false,alphaTest:.02,side:T.DoubleSide}));m.geometry.translate(0,CH/1000-(CH-FY)/500,0);m.castShadow=true;m.customDepthMaterial=new T.MeshDepthMaterial({depthPacking:T.RGBADepthPacking,map:t,alphaTest:.5});m.renderOrder=5;S.add(m);
 const sh=new T.Mesh(new T.PlaneGeometry(1.5,.7),new T.MeshBasicMaterial({map:cv(256,128,(q)=>{const r=q.createRadialGradient(64,64,0,64,64,62);r.addColorStop(0,'rgba(10,4,12,.75)');r.addColorStop(1,'rgba(10,4,12,0)');q.scale(2,1);q.fillStyle=r;q.fillRect(0,0,128,128)}),transparent:true,depthWrite:false,toneMapped:false}));sh.rotation.x=-PI/2;S.add(sh);
 return{m,set(p,x,y,z,s=1){m.visible=sh.visible=true;draw(g,p);t.needsUpdate=true;m.position.set(x,y,z);m.scale.setScalar(s);sh.position.set(x,y+.012,z);sh.scale.setScalar(s*(1-cl((p.dy||0)/500)));m.rotation.y=Math.atan2(cam.position.x-x,cam.position.z-z)},hide(){m.visible=sh.visible=false}}}
const B=actor(bulb),M=actor(match);
const glowTex=cv(256,256,g=>{const r=g.createRadialGradient(128,128,0,128,128,128);r.addColorStop(0,'rgba(255,255,255,1)');r.addColorStop(.35,'rgba(255,255,255,.35)');r.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=r;g.fillRect(0,0,256,256)});
const glow=new T.Sprite(new T.SpriteMaterial({map:glowTex,color:0xffc65a,blending:T.AdditiveBlending,transparent:true,depthWrite:false,toneMapped:false}));glow.renderOrder=3;S.add(glow);
const hemi=new T.HemisphereLight(0xffffff,0x554433,1);S.add(hemi);
const sun=new T.DirectionalLight(0xffffff,3);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);Object.assign(sun.shadow.camera,{left:-6,right:6,top:6,bottom:-6,near:.5,far:26});sun.shadow.bias=-.0006;sun.shadow.normalBias=.02;S.add(sun,sun.target);
const pt=new T.PointLight(0xffc46a,0,14,1.6);pt.castShadow=true;pt.shadow.mapSize.set(512,512);pt.shadow.bias=-.004;S.add(pt);
// pared lateral con ventana; side -1 izq, +1 der
function sideWall(side,m,z0,y0,ww,wh,frame){const x=side*3.05,t=.12;const zf=6,zb=-3.6;
 const seg=(za,zc,ya,yb)=>box(t,yb-ya,zc-za,m,x,(ya+yb)/2,(za+zc)/2,{edge:false});
 seg(zb,z0-ww/2,0,4.2);seg(z0+ww/2,zf,0,4.2);seg(z0-ww/2,z0+ww/2,0,y0-wh/2);seg(z0-ww/2,z0+ww/2,y0+wh/2,4.2);
 const f=mat(frame);for(const q of[-1,0,1])box(.18,wh+.14,.07,f,x-side*.03,y0,z0+q*ww/2,{thin:1});for(const q of[-1,0,1])box(.18,.07,ww+.14,f,x-side*.03,y0+q*wh/2,z0,{thin:1});box(.34,.06,ww+.3,f,x-side*.1,y0-wh/2-.05,z0)}
function shaft(side,z0,y0,ww,wh,dir,col){const L=6,x=side*2.98,pts=[],uv=[],idx=[];const d=dir.clone().normalize();const cs=[[y0+wh/2,z0-ww/2],[y0+wh/2,z0+ww/2],[y0-wh/2,z0+ww/2],[y0-wh/2,z0-ww/2]];
 cs.forEach(([y,z],i)=>{const n=cs[(i+1)%4];const a=new T.Vector3(x,y,z),b=new T.Vector3(x,n[0],n[1]);const k=pts.length/3;for(const p of[a,b,b.clone().addScaledVector(d,L),a.clone().addScaledVector(d,L)])pts.push(p.x,p.y,p.z);uv.push(0,1,1,1,1,0,0,0);idx.push(k,k+1,k+2,k,k+2,k+3)});
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(pts,3));g.setAttribute('uv',new T.Float32BufferAttribute(uv,2));g.setIndex(idx);
 const t=cv(8,256,(q)=>{const l=q.createLinearGradient(0,0,0,256);l.addColorStop(0,'rgba(255,255,255,.55)');l.addColorStop(1,'rgba(255,255,255,0)');q.fillStyle=l;q.fillRect(0,0,8,256)});
 const m=new T.Mesh(g,new T.MeshBasicMaterial({map:t,color:col,transparent:true,opacity:.3,blending:T.AdditiveBlending,side:T.DoubleSide,depthWrite:false,toneMapped:false}));m.renderOrder=4;S.add(m);return m}
let shaftM,scene={};
if(V==='bombillo'){
 const fl=rep(planks(['#8a5233','#7a4529','#945b38','#83492c'],'#3a1c0e'),2,2.4);
 mesh(new T.PlaneGeometry(6.2,9.8),mat('#fff',{map:fl,roughness:.45}),0,0,1.2,{r:[-PI/2,0,0],edge:false});
 const wt=(two)=>cv(1024,1024,(g,w,h)=>{g.fillStyle='#8c86b4';g.fillRect(0,0,w,h);g.fillStyle='#8079ab';for(let i=0;i<w;i+=128)g.fillRect(i,0,64,h);grime(g,w,h,70,.07);g.fillStyle='#4d4676';g.fillRect(0,h*.7,w,h*.3);g.strokeStyle='#1c1530';g.lineWidth=6;for(let i=0;i<w;i+=128){g.strokeRect(i+14,h*.74,100,h*.2)}g.fillStyle='#e0d3bd';g.fillRect(0,h*.68,w,h*.025);g.strokeRect(-9,h*.68,w+18,h*.025)});
 const wm=mat('#fff',{map:wt()});box(6.2,4.2,.12,wm,0,2.1,-3.6,{edge:false});sideWall(-1,mat('#8a84b2'),-1.3,2.35,1.5,1.7,'#e8dcc6');box(.12,4.2,9.6,wm,3.05,2.1,1.2,{edge:false});
 box(6.2,.1,9.8,mat('#5d5486'),0,4.25,1.2,{edge:false});for(const z of[-2.4,-.6,1.2,3])box(6.1,.24,.26,mat('#6b4128'),0,4.08,z);
 box(6,.16,.06,mat('#e0d3bd'),0,.08,-3.5);
 // corcho con ideas
 sign(1.7,1.15,1024,(g,w,h)=>{g.fillStyle='#c98f54';g.fillRect(0,0,w,h);grime(g,w,h,80,.1);const P=(x,y,a,c,f)=>{g.save();g.translate(x,y);g.rotate(a);g.fillStyle='rgba(0,0,0,.3)';g.fillRect(-88,-68,190,150);g.fillStyle=c;g.fillRect(-95,-75,190,150);g.strokeStyle='#17100e';g.lineWidth=5;g.strokeRect(-95,-75,190,150);g.lineWidth=8;g.lineCap='round';f();g.fillStyle='#e8382f';g.beginPath();g.arc(0,-66,13,0,7);g.fill();g.stroke();g.restore()};
  P(170,170,-.08,'#fff3a8',()=>{g.beginPath();g.arc(0,-5,34,2.3,7.1);g.lineTo(16,50);g.lineTo(-16,50);g.closePath();g.stroke()});P(430,150,.06,'#fdfaf0',()=>{for(let i=0;i<4;i++){g.beginPath();g.moveTo(-65,-35+i*26);g.lineTo(65-i*22,-35+i*26);g.stroke()}});P(740,190,-.05,'#b9e6ff',()=>{g.font='900 120px LF';g.fillStyle='#17100e';g.fillText('?',-36,48)});P(250,440,.07,'#ffc7d6',()=>{g.beginPath();g.moveTo(-60,40);g.lineTo(-20,-10);g.lineTo(10,15);g.lineTo(60,-40);g.stroke()});P(560,450,-.06,'#c9f2c0',()=>{g.beginPath();g.moveTo(-50,-40);g.lineTo(50,45);g.moveTo(50,-40);g.lineTo(-50,45);g.stroke()});P(850,480,.05,'#fff3a8',()=>{g.font='900 46px LF';g.fillStyle='#17100e';g.fillText('idea 1',-74,14)});
  g.strokeStyle='#d6322c';g.lineWidth=6;g.beginPath();g.moveTo(170,104);g.lineTo(430,84);g.lineTo(740,124);g.lineTo(560,384);g.lineTo(250,374);g.stroke()},.25,2.55,-3.5);
 // escritorio
 const wd=mat('#a8683c'),wd2=mat('#7d4726');box(1.9,.1,.85,wd,1.95,1.02,-2.9);for(const x of[1.1,2.8])box(.1,1,.1,wd2,x,.5,-2.6);box(.7,.75,.75,wd2,2.5,.6,-2.9);for(const y of[.42,.78]){box(.58,.28,.04,wd,2.5,y,-2.51);mesh(new T.SphereGeometry(.035,12,8),mat('#f2c14e',{metalness:.6,roughness:.3}),2.5,y,-2.47,{edge:false})}
 const bk=['#d94f3d','#2f8f83','#e9b44c','#4a6fa5','#f0e3cc','#a34a7d'];for(let i=0;i<4;i++)box(.5-.03*i,.09,.36,mat(bk[i]),2.45+(i%2)*.04,1.12+i*.09,-2.95,{r:[0,(i-1)*.12,0],thin:1});
 box(.75,.02,.5,mat('#f7f1de'),1.55,1.08,-2.8,{r:[0,.2,0],thin:1});cyl(.08,.07,.2,mat('#2d7dd2'),1.2,1.17,-3.05,{thin:1});for(let i=0;i<3;i++)cyl(.012,.012,.32,mat(bk[i]),1.18+i*.025,1.33,-3.05,{r:[0,0,-.15+i*.15],edge:false});
 // repisa
 box(1.5,.07,.34,wd,2.1,2.35,-3.38);{let x=1.42;for(let i=0;i<11;i++){const w=.06+rnd()*.06,h=.3+rnd()*.17;box(w,h,.25,mat(bk[i%6]),x+w/2,2.39+h/2,-3.38,{thin:1});x+=w+.006}}
 // cama
 box(1.7,.36,2.5,wd2,-2.1,.25,-2.3);box(1.62,.26,2.4,mat('#f0ead9'),-2.1,.54,-2.3);box(1.7,.2,1.55,mat('#d94f3d'),-2.1,.64,-1.85);box(1.72,1.25,.12,wd,-2.1,.62,-3.48);box(1.1,.2,.5,mat('#fffaf0'),-2.1,.76,-3.1,{r:[-.15,0,0]});
 // alfombra, papeles
 const rug=mesh(new T.CircleGeometry(1.5,48),mat('#fff',{map:cv(512,512,g=>{['#c8443a','#f0d9a6','#2f8f83','#f0d9a6','#c8443a'].forEach((c,i)=>{g.fillStyle=c;g.beginPath();g.arc(256,256,256-i*48,0,7);g.fill();g.lineWidth=5;g.strokeStyle='#2a1512';g.stroke()});grime(g,512,512,30,.08)})}),0,.015,-.3,{r:[-PI/2,0,0],edge:false,cast:false});
 for(let i=0;i<13;i++){const a=rnd()*7,r=1.15+rnd()*1.3;const x=cl(Math.cos(a)*r,-2.2,2.3),z=-.2+Math.sin(a)*r*.95;mesh(ball(.1+rnd()*.04),mat('#fbf6e6',{flatShading:true}),x,.09,z,{thin:1,ang:38,r:[rnd()*3,rnd()*3,0]})}
 cyl(.26,.2,.55,mat('#56607a',{metalness:.3}),1.05,.28,-2.55);for(let i=0;i<5;i++)mesh(ball(.12),mat('#fbf6e6',{flatShading:true}),.95+rnd()*.2,.58+rnd()*.1,-2.6+rnd()*.15,{thin:1,ang:38,r:[rnd()*3,rnd()*3,0]});
 // casquillo vacío del techo
 cyl(.012,.012,1.0,mat('#17100e'),-.95,3.6,-1.4,{edge:false});cyl(.07,.1,.2,mat('#2b2b33'),-.95,3.05,-1.4,{thin:1});mesh(new T.ConeGeometry(.42,.3,32,1,true),mat('#2f8f83',{side:T.DoubleSide}),-.95,3.0,-1.4,{thin:1});
 const dir=new T.Vector3(2.6,-2.3,.55);sun.position.set(0,0,0).addScaledVector(dir,-2.6).add(new T.Vector3(-.2,0,-.8));sun.target.position.copy(sun.position).add(dir);
 shaftM=shaft(-1,-1.3,2.35,1.5,1.7,dir,0x7fa4ff);
 const sky=new T.Mesh(new T.PlaneGeometry(9,7),new T.MeshBasicMaterial({map:cv(512,512,g=>{const l=g.createLinearGradient(0,0,0,512);l.addColorStop(0,'#16225a');l.addColorStop(1,'#4d6bc0');g.fillStyle=l;g.fillRect(0,0,512,512);g.fillStyle='#fff';for(let i=0;i<60;i++)g.fillRect(rnd()*512,rnd()*512,3,3)}),toneMapped:false}));sky.position.set(-6,3,-2);sky.rotation.y=PI/2;S.add(sky);
}else{
 const tile=(a,b,j,n)=>cv(1024,1024,(g,w,h)=>{const s=w/n;for(let y=0;y<n;y++)for(let x=0;x<n;x++){g.fillStyle=(x+y)%2?a:b;g.fillRect(x*s,y*s,s,s);g.fillStyle='rgba(255,255,255,.13)';g.fillRect(x*s+s*.1,y*s+s*.1,s*.5,s*.07)}grime(g,w,h,60,.07);g.strokeStyle=j;g.lineWidth=5;for(let i=0;i<=n;i++){g.beginPath();g.moveTo(i*s,0);g.lineTo(i*s,h);g.moveTo(0,i*s);g.lineTo(w,i*s);g.stroke()}});
 mesh(new T.PlaneGeometry(6.2,9.8),mat('#fff',{map:rep(tile('#f1e2c4','#b8533c','#4a2018',4),2,3),roughness:.35}),0,0,1.2,{r:[-PI/2,0,0],edge:false});
 const wt=cv(1024,1024,(g,w,h)=>{g.fillStyle='#e9c67c';g.fillRect(0,0,w,h);grime(g,w,h,70,.08);const y0=h*.42;for(let y=0;y<10;y++)for(let x=-1;x<17;x++){g.fillStyle=['#a9d8d2','#9ccfca','#b6e0da'][(x*7+y*3+30)%3];g.fillRect(x*64+(y%2)*32,y0+y*40,64,40);g.strokeStyle='rgba(30,70,72,.75)';g.lineWidth=3;g.strokeRect(x*64+(y%2)*32,y0+y*40,64,40)}g.fillStyle='#2f6f73';g.fillRect(0,y0-14,w,18);g.fillRect(0,y0+400,w,300)});
 const wm=mat('#fff',{map:wt});box(6.2,4.2,.12,wm,0,2.1,-3.6,{edge:false});sideWall(1,mat('#e9c67c'),-1.2,2.35,1.7,1.6,'#fff4dc');box(.12,4.2,9.6,mat('#e9c67c'),-3.05,2.1,1.2,{edge:false});box(6.2,.1,9.8,mat('#f6ead0'),0,4.25,1.2,{edge:false});
 const cb=mat('#2f7f82'),cb2=mat('#3a979a'),top=mat('#f4ead8',{roughness:.3}),gold=mat('#f2c14e',{metalness:.6,roughness:.3});
 for(const[x,w]of[[-.75,1.4],[2.1,1.7]]){box(w,1.0,.75,cb,x,.55,-3.15);box(w+.06,.09,.85,top,x,1.1,-3.12);const n=Math.round(w/.7);for(let i=0;i<n;i++){const q=x-w/2+(i+.5)*w/n;box(w/n-.09,.75,.04,cb2,q,.56,-2.76);mesh(new T.SphereGeometry(.035,12,8),gold,q+(i%2?-.2:.2),.72,-2.72,{edge:false})}}
 // estufa
 const st=mat('#ece7de',{roughness:.3,metalness:.2});box(1.15,1.05,.78,st,.6,.53,-3.13);box(.85,.5,.04,mat('#25262e',{roughness:.15}),.6,.45,-2.73);box(.8,.05,.06,mat('#9aa3ad',{metalness:.7,roughness:.3}),.6,.77,-2.69);for(let i=0;i<4;i++)cyl(.05,.05,.04,mat('#d94f3d'),.24+i*.24,.93,-2.72,{r:[PI/2,0,0],thin:1});for(const x of[.33,.87])cyl(.17,.17,.04,mat('#25262e'),x,1.08,-3.1,{thin:1});
 cyl(.24,.22,.32,mat('#d94f3d',{roughness:.3}),.87,1.27,-3.1);cyl(.25,.25,.04,mat('#b33a2c'),.87,1.45,-3.1);mesh(new T.SphereGeometry(.04,12,8),mat('#17100e'),.87,1.5,-3.1,{edge:false});
 mesh(new T.CylinderGeometry(.22,.62,.55,4,1),mat('#9aa3ad',{metalness:.5,roughness:.35}),.6,2.75,-3.2,{r:[0,PI/4,0]});box(.32,1.1,.3,mat('#9aa3ad',{metalness:.5,roughness:.35}),.6,3.5,-3.3);
 // nevera
 const nv=mat('#d94f3d',{roughness:.28});box(1.15,2.5,.85,nv,-2.25,1.27,-3.1);box(1.16,.03,.87,mat('#17100e'),-2.25,1.72,-3.1,{edge:false});for(const y of[1.35,2.1])box(.06,.4,.08,mat('#f4ead8',{metalness:.5}),-1.8,y,-2.63,{thin:1});sign(.34,.3,256,(g,w,h)=>{g.fillStyle='#fffbe8';g.fillRect(0,0,w,h);g.strokeStyle='#17100e';g.lineWidth=9;g.beginPath();g.arc(128,100,60,0,7);g.stroke();g.beginPath();g.moveTo(128,160);g.lineTo(128,220);g.stroke()},-2.4,2.15,-2.66,{r:[0,0,.08],thin:1});
 // letrero
 sign(1.35,.75,1024,(g,w,h)=>{g.fillStyle='#ffd23c';g.fillRect(0,0,w,h);grime(g,w,h,30,.07);g.strokeStyle='#17100e';g.lineWidth=22;g.strokeRect(24,24,w-48,h-48);g.fillStyle='#17100e';g.textAlign='center';g.font='900 122px LF';g.fillText('PROHIBIDO',w/2,190);g.font='900 78px LF';g.fillText('JUGAR CON FUEGO',w/2,310);g.fillStyle='#d6322c';g.font='900 90px LF';g.fillText('(en serio)',w/2,450)},-.75,2.62,-3.5,{r:[0,0,-.03]});
 // repisa con frascos
 box(1.5,.07,.34,mat('#a8683c'),2.1,2.35,-3.38);['#e9b44c','#d94f3d','#7fb069','#8a5233','#f0e3cc'].forEach((c,i)=>{cyl(.1,.1,.28,mat(c,{roughness:.25}),1.5+i*.29,2.53,-3.38,{thin:1});cyl(.105,.105,.06,mat('#7d4726'),1.5+i*.29,2.7,-3.38,{thin:1})});
 // extintor
 cyl(.12,.12,.5,mat('#e8382f',{roughness:.25}),2.3,1.42,-3.05);cyl(.05,.05,.1,mat('#25262e'),2.3,1.72,-3.05,{thin:1});box(.2,.04,.07,mat('#25262e'),2.35,1.79,-3.05,{thin:1});
 box(.5,.09,.32,mat('#a8683c'),1.7,1.19,-3,{thin:1});
 // caja de fósforos gigante
 const cj=cv(1024,512,(g,w,h)=>{g.fillStyle='#d6322c';g.fillRect(0,0,w,h);g.fillStyle='#ffd23c';g.fillRect(50,60,w-100,h-120);g.strokeStyle='#17100e';g.lineWidth=14;g.strokeRect(50,60,w-100,h-120);g.fillStyle='#17100e';g.textAlign='center';g.font='900 150px LF';g.fillText('FÓSFOROS',w/2,270);g.font='900 66px LF';g.fillText('muy tranquilos',w/2,370);grime(g,w,h,30,.08)});
 const c1=mat('#fff',{map:cj}),c2=mat('#5b2b20');box(1.5,.72,.5,[c2,c2,c2,c2,c1,c1],1.75,.37,-1.95,{r:[0,-.28,0]});
 const dir=new T.Vector3(-2.9,-2.5,.9);sun.position.set(0,0,0).addScaledVector(dir,-2.4).add(new T.Vector3(.1,.1,-.8));sun.target.position.copy(sun.position).add(dir);shaftM=shaft(1,-1.2,2.35,1.7,1.6,dir,0xffe0a0);
 const sky=new T.Mesh(new T.PlaneGeometry(9,7),new T.MeshBasicMaterial({color:'#bfe6ff',toneMapped:false}));sky.position.set(6,3,-2);sky.rotation.y=-PI/2;S.add(sky);
 scene.puddle=mesh(new T.CircleGeometry(.8,40),new T.MeshStandardMaterial({color:'#7cc4e8',transparent:true,opacity:.62,roughness:.05}),0,.02,.1,{r:[-PI/2,0,0],edge:false,cast:false});scene.puddle.visible=false;
}
const mo=(w,f)=>track.mouth[w]?{o:track.mouth[w].o[f],w:track.mouth[w].w[f]}:{};
const blink=(t,...a)=>{let o=1;for(const b of a){const d=Math.abs(t-b);if(d<.09)o=Math.min(o,d/.09)}return o};
const look=(px,py,pz,tx,ty,tz,fov,roll=0)=>{cam.position.set(px,py,pz);cam.fov=fov;cam.up.set(Math.sin(roll),Math.cos(roll),0);cam.updateProjectionMatrix();cam.lookAt(tx,ty,tz);cam.updateMatrixWorld()};
const L3=(a,b,k)=>a.map((v,i)=>lerp(v,b[i],k));
const proj=(x,y,z)=>{const v=new T.Vector3(x,y,z).project(cam);return[(v.x+1)*W/2,(1-v.y)*H/2]};
const px=(z=0)=>H/2/Math.tan(cam.fov*PI/360)/cam.position.distanceTo(new T.Vector3(0,1,z)); // px por unidad
let over=[],grade={};
function blob(x,y,r,fill,a=1,st='#17100e'){X.globalAlpha=a;X.beginPath();X.arc(x,y,r,0,7);X.fillStyle=fill;X.fill();if(st){X.lineWidth=Math.max(3,r*.14);X.strokeStyle=st;X.stroke()}X.globalAlpha=1}
const hsh=i=>{const s=Math.sin(i*127.1+3.7)*43758.5453;return s-Math.floor(s)};
function lightB(L){hemi.color.set(0x8fa2ff).lerp(new T.Color(0xffe2ae),L);hemi.groundColor.set(0x3a3480).lerp(new T.Color(0x6e4526),L);hemi.intensity=lerp(1.5,1.15,L);sun.color.set(0x86a8ff);sun.intensity=lerp(6.5,1.4,L);pt.color.set(0xffc05c);pt.intensity=13*L;shaftM.material.opacity=lerp(.34,.08,L);S.background=new T.Color('#0a0a1e')}
function bombillo(t,f){
 let L=0;if(t>3.75)L=Math.min(1.12,spring((t-3.75)*1.6)*1);if(t>4.6)L=1+.03*Math.sin(t*9);
 if(t>7.4){const q=[[7.45,.35],[7.52,.95],[7.62,.2],[7.7,.85],[7.8,.12],[7.88,.6],[7.95,0]];for(const[a,v]of q)if(t>=a)L=v}
 lightB(L);const m=mo('B',f),Lc=cl(L);const shade={c0:`rgba(36,42,120,${.62*(1-Lc)})`,c1:`rgba(120,140,235,${.4*(1-Lc)})`,right:true};
 let p={light:Lc,shade,sq:Math.sin(t*3.2)*.007},x=0,z=-.3,y=0;
 if(t<4.4){const k=ease(t/3.7),e=ease((t-3.75)/.65);const c=L3([.55,1.5,4.9],[.22,1.35,3.7],k),d=L3(c,[.1,1.2,3.05],e);look(...d,0,lerp(1.35,1.25,k),-.6,54,.012*Math.sin(t*.8));
  const j=t>3.75?Math.max(0,Math.sin(cl((t-3.75)/.42)*PI))*95:0;const th=ease((t-2.0)/.4)*(t<3.75),up=t>3.75?spring(t-3.75):0;
  const ant=t>3.55&&t<3.75?Math.sin((t-3.55)/.2*PI)*.07:0;
  p={...p,dy:j,sq:p.sq+ant-(j>5?.03:0)+(t>4.17?.05*Math.exp(-(t-4.17)*10):0),lift:j*.35,liftR:j*.2,rot:.02*Math.sin(t*1.6),fx:lerp(lerp(-14,30,ease((t-.9)/.4)),0,ease((t-1.7)/.3))+th*24,fy:-th*22,head:.03*Math.sin(t*1.9)-th*.06,
   eye:up>.1?{big:1.25,o:1}:{o:blink(t,.5,1.45,2.6),x:th*.7+(t>.8&&t<1.7?.8:0),y:-th},brow:up>.1?{y:-34*up,c:20}:{y:-th*16,a:.12*th,l:-th*24},
   mouth:up>.1?{o:.75*up,w:1,s:1}:{s:th?.1:.45,smirk:th*.8},
   arms:up>.1?{back:{x:-325,y:-400-215*up,b:75,ang:-PI/2-.4},front:{x:325,y:-400-215*up,b:-75,ang:-PI/2+.4}}:{back:{x:-128,y:-262,b:26},front:{x:lerp(128,150,th),y:lerp(-262,-505,th),b:lerp(-26,-150,th),ang:lerp(PI/2,-PI*.7,th),point:th>.5}}};
 }else if(t<6.4){const k=(t-4.4)/2;look(lerp(-.55,-.35,k),lerp(.75,.85,k),lerp(2.35,2.0,k),.02,1.33,-.4,50,-.05);const u=spring(t-4.62),b=Math.abs(Math.sin((t-4.5)*7))*16*(t<6.2);
  p={...p,dy:b,rot:.03*Math.sin(t*7),head:.05*Math.sin(t*7+1),fx:-14,fy:-6,eye:t>5.95?{happy:1}:{o:blink(t,5.2),big:1.1,y:-.2},brow:{y:-22-10*m.o,c:18},mouth:{...m,s:1.1,k:72},arms:{back:{x:-175,y:-318,b:70,ang:PI*.2},front:{x:lerp(140,318,u),y:lerp(-260,-640,u)+b*.4,b:-95*u-20,ang:-PI/2+.1*Math.sin(t*10),point:true}}};
 }else{const k=ease((t-6.4)/1.4),e=ease((t-7.95)/2);const c=L3(L3([.25,1.42,2.75],[.2,1.38,2.5],k),[.5,1.75,4.7],e);look(...c,0,lerp(1.38,1.15,e),-.4,52,.01*Math.sin(t));
  const q=ease((t-6.5)/.35),dn=ease((t-8.0)/.5),sg=t>9.05?spring(t-9.05):0;
  p={...p,rot:-.015*q,head:lerp(.1*q,.05,dn)+.012*Math.sin(t*2.5),fx:lerp(26*q,-6,dn),fy:lerp(-14*q,14,dn),sq:p.sq+.025*dn-(sg?.02*sg:0),eye:dn>.4?{o:sg>.3?.55:blink(t,8.45,8.65)*.95,x:t>8.7&&t<9?-.7:0,y:.1}:{o:blink(t,6.95),x:Math.sin((t-6.5)*4.2)*.9,y:-.75},brow:{y:-14+6*dn,l:-26*q*(1-dn),r:0,a:lerp(-.06,-.28,Math.max(q*.0,dn))*1,c:4},mouth:dn>.4?{s:-.55}:{...m,s:-.2,wavy:m.o<.09},
   arms:{back:sg?{x:-205,y:-400-55*sg,b:70,ang:-.9-PI/2}:{x:-128,y:-262,b:26},front:dn>.02&&!sg?{x:lerp(150,128,dn),y:lerp(-505,-262,dn),b:lerp(-150,-26,dn),ang:PI/2}:sg?{x:205,y:-400-55*sg,b:-70,ang:-PI/2+.9}:{x:lerp(318,140,q),y:lerp(-640,-560,q),b:-150,ang:-PI*.72+.25*Math.sin(t*16),point:true}}};
  if(q&&dn<.2)over.push(()=>{const[a,b]=proj(.47,2.12,-.3);const s=spring(t-6.85);if(s<=0)return;X.save();X.translate(a,b+Math.sin(t*4)*8);X.rotate(.14+.08*Math.sin(t*5));X.scale(s,s);X.font='900 190px LF';X.textAlign='center';X.lineJoin='round';X.lineWidth=34;X.strokeStyle='#17100e';X.strokeText('?',0,60);X.fillStyle='#fff';X.fillText('?',0,60);X.restore()});
 }
 B.set(p,x,y,z);B.m.castShadow=Lc<.4;M.hide();pt.position.set(x,1.65+(p.dy||0)/500,z+.55);
 glow.position.set(x,1.5+(p.dy||0)/500,z-.15);glow.scale.setScalar(5.2*(.9+.1*Math.sin(t*6)));glow.material.color.set(0xffbd4a);glow.material.opacity=.62*Lc;
 // rayos
 if(t>3.75&&t<6.4)over.push(()=>{const[a,b]=proj(x,1.53+(p.dy||0)/500,z),s=px(z),q=t<4.4?t-3.75:t-4.62;for(let i=0;i<13;i++){const an=-PI/2+(i-6)*.3+.05*Math.sin(t*3);const o=cl(q*4);const r0=s*(.68+.05*Math.sin(t*12+i*2)),r1=r0+s*.17*o*(i%2?1:.6);if(q<0)continue;X.lineCap='round';for(const[w,c]of[[26,'#17100e'],[13,'#ffe27a']]){X.lineWidth=w*s/560;X.strokeStyle=c;X.beginPath();X.moveTo(a+Math.cos(an)*r0,b+Math.sin(an)*r0);X.lineTo(a+Math.cos(an)*r1,b+Math.sin(an)*r1);X.stroke()}}});
 // chispa y humo al apagarse
 if(t>7.95)over.push(()=>{for(let i=0;i<4;i++){const q=(t-7.97-i*.16)/1.3;if(q<0||q>1)continue;const[a,b]=proj(.06*Math.sin(i*2+t*2)+.04*i,2.15+q*.55,z);blob(a,b,(14+q*46)*px(z)/620,'#a9b0d8',(1-q)*.75,'#1c1838')}});
 // polvo en la luz
 over.push(()=>{for(let i=0;i<34;i++){const[a,b]=proj(-2.4+hsh(i)*3.4+.1*Math.sin(t*.6+i),.3+((hsh(i+50)*2.6-t*.05)%2.6+2.6)%2.6,-1.6+hsh(i+90)*2);X.globalAlpha=.4*(.5+.5*Math.sin(t*1.7+i*2));X.fillStyle=Lc>.5?'#ffe9b0':'#cfdcff';X.beginPath();X.arc(a,b,2.2+hsh(i+9)*2.4,0,7);X.fill()}X.globalAlpha=1});
 grade={bloom:.32+.1*Lc,flash:t>3.75&&t<3.95?.55*(1-(t-3.75)/.2):0,vig:lerp(.5,.4,Lc)};
}
function fosforo(t,f){
 const mb=mo('B',f),mf=mo('F',f);hemi.color.set(0xfff1d6);hemi.groundColor.set(0x8a5a3c);hemi.intensity=2.3;M.m.castShadow=true;sun.color.set(0xffe3b0);sun.intensity=6;pt.intensity=0;shaftM.material.opacity=.26;S.background=new T.Color('#2a1a14');glow.material.opacity=0;scene.puddle.visible=false;grade={bloom:.32,vig:.42};
 const sh={c0:'rgba(90,30,70,.26)',c1:'rgba(255,225,170,.10)'};
 if(t<2.9){const k=ease(t/2.9);look(...L3([-.75,1.55,4.7],[-.2,1.3,3.15],k),0,lerp(1.2,1.12,k),-.6,53,-.01);
  const fl=26+16*Math.sin(t*2.6);const wk=t>2.35;
  M.set({t,shade:sh,dy:fl,sq:.008*Math.sin(t*2.6),lean:10*Math.sin(t*1.3),head:.045*Math.sin(t*1.3),eye:wk?{l:cl((t-2.35)*8)*.6,r:.001,o:1,x:-.6}:{sleep:1},brow:{y:wk?-14:-6,c:18},mouth:{s:1.1},arms:{back:{x:-235,y:-590+8*Math.sin(t*2.6),b:-95,ang:-PI/2-.2},front:{x:235,y:-590+8*Math.sin(t*2.6),b:95,ang:-PI/2+.2}}},0,0,-.3);B.hide();
  over.push(()=>{for(let i=0;i<3;i++){const q=((t*.45+i/3)%1);const[a,b]=proj(0,1.55,-.3);X.globalAlpha=.55*(1-q)*cl(t*3);X.strokeStyle='#fff8dc';X.lineWidth=7;X.beginPath();X.arc(a,b,px(-.3)*(.5+q*.6),0,7);X.stroke()}X.globalAlpha=1});
 }else if(t<4.4){const k=ease((t-2.9)/1.5);look(...L3([.95,1.5,3.1],[.75,1.5,2.75],k),-.55,1.42,-1,50,.015);
  const s=spring(t-2.9),lk=t>4.0;
  B.set({light:.22,shade:{c0:'rgba(120,60,90,.2)',c1:'rgba(255,240,200,.05)'},sq:.012*Math.sin(t*9),rot:.05*s-.02,head:.09*Math.sin(t*6)*(t<4),fx:26,eye:t>3.95?{happy:1}:{o:blink(t,3.3),x:.7},brow:{y:-20-12*mb.o,c:16},mouth:{...mb,s:1.1,k:70},mug:true,arms:{back:{x:-318-18*Math.sin(t*15),y:-590*cl(s,.6,1.1),b:75,ang:-PI/2+.35*Math.sin(t*15)},front:{x:190,y:-440,b:-75}}},-.95,0,-1.1);
  M.set({t,shade:{c0:'rgba(70,20,60,.35)',c1:'rgba(60,20,40,.2)'},noface:true,head:-.02+.02*Math.sin(t*40)*(t>4),arms:{back:{x:-105,y:-265,b:20},front:{x:105,y:-265,b:-20}}},.62,-.12,.75,1);
 }else if(t<6.95){const k=ease((t-4.4)/.6),ig=t>5.0?t-5:-1,h=ig<0?k*.75:1;const sk=ig<0?k*.008:.03*Math.exp(-ig*1.6)+.009;const sx=(hsh(f)-.5)*2*sk,sy=(hsh(f+400)-.5)*2*sk;
  const pu=ig<0?0:spring(ig*1.2);look(sx+.12,lerp(1.42,1.05,cl(pu))+sy,lerp(lerp(2.25,1.75,k),2.6,cl(pu)),sx,lerp(1.5,1.72,cl(pu))+sy,-.3,52,ig<0?0:.05*Math.sin(t*3));
  const fi=ig<0?0:cl(spring(ig*1.6),0,1.15);const D=cl(ig<0?k*.35:.35+ig*4);M.m.castShadow=ig<0;hemi.intensity=lerp(2.3,.6,D);hemi.color.lerp(new T.Color(0xff5a3a),D*.8);sun.intensity=lerp(6,.7,D);shaftM.material.opacity=.26*(1-D);
  pt.position.set(0,2.1,.35);pt.color.set(0xff6a1e);pt.intensity=(ig<0?0:34+9*Math.sin(t*23)+5*Math.sin(t*41));
  M.set({t,fire:fi,hot:h,shade:{c0:`rgba(120,10,30,${.2*(1-fi)})`,c1:'rgba(255,120,20,.1)'},hs:ig<0?1+.1*k:1.12+.05*mf.o,sq:ig<0?.05*k:-.02-.025*mf.o,rot:ig<0?0:.02*Math.sin(t*31),lean:ig<0?0:10*Math.sin(t*8),head:ig<0?.02*Math.sin(t*50)*k:.05*Math.sin(t*8+1),fy:ig<0?6:0,
   eye:ig<0?(t<4.6?{sleep:1}:{big:1.1,o:.75,r:lerp(1,.4,(Math.sin(t*38)+1)/2)}):{big:1.28,o:1},brow:ig<0?{y:8+6*k,a:-.0+.38*k*1,c:2}:{y:2,a:.62,c:0},mouth:ig<0?{s:-.5,wavy:t>4.55}:{teeth:true,o:Math.max(.1,mf.o),w:lerp(.9,mf.w,.5),k:84},
   arms:ig<0?{back:{x:-125,y:-270,b:26},front:{x:125,y:-270,b:-26}}:{back:{x:-255,y:-640+30*Math.sin(t*22),b:-90,ang:-PI/2-.3},front:{x:255,y:-640+30*Math.sin(t*22+2),b:90,ang:-PI/2+.3}}},0,0,-.3);B.hide();
  glow.position.set(0,1.75,-.5);glow.material.color.set(0xff6a1a);glow.scale.setScalar(5.6+.3*Math.sin(t*27));glow.material.opacity=.6*fi;
  if(ig<0)over.push(()=>{for(let i=0;i<8;i++){const q=((t-4.4)*2.2+i/8)%1,s=i%2?1:-1;if(t<4.65)continue;const[a,b]=proj(s*(.44+q*.42),1.55+q*.22,-.3);blob(a,b,14+q*42,'#fff4ea',(1-q)*.9)}});
  else over.push(()=>{for(let i=0;i<46;i++){const pr=.7+hsh(i)*.7,q=((t-5+hsh(i+7)*pr)/pr)%1;if(t-5<q*pr*.3)continue;const[a,b]=proj((hsh(i+20)-.5)*2.3+.18*Math.sin(t*4+i),.9+q*2.3,-.3+(hsh(i+33)-.5)*1.4);X.globalAlpha=1-q;X.fillStyle=i%3?'#ffb02e':'#fff0a0';X.save();X.translate(a,b);X.rotate(t*5+i);const r=4+hsh(i+3)*9;X.fillRect(-r/2,-r/2,r,r);X.restore()}X.globalAlpha=1});
  grade={bloom:.32+.14*fi,vig:lerp(.42,.62,D),flash:ig>=0&&ig<.16?.7*(1-ig/.16):0};
 }else{const k=ease((t-6.95)/3);look(...L3([.05,1.4,4.1],[.0,1.35,3.85],k),-.02,1.12,-.5,52,.006*Math.sin(t));
  const hit=t-7.28,wet=hit>0,B_=wet?1:0,fi=wet?0:1;const ld=ease((t-6.95)/.14),th=spring((t-7.08)*1.4)*(t>7.08);
  const bx=lerp(-185,235,cl(th,0,1.05)),by=lerp(-330,-600,cl(th));
  B.set({light:.22,shade:{c0:'rgba(120,60,90,.2)',c1:'rgba(255,240,200,.05)'},rot:lerp(-.05,.07,cl(th))*(t<8.3?1:.3),fx:26,eye:t>7.6?{o:blink(t,8.4,9.3),x:.8}:{big:1.15,x:.7},brow:t>7.6?{y:-20,a:-.22,c:14}:{y:-18},mouth:t>7.6?{s:.9,teeth:t>8.9,o:.02,w:.7}:{o:.45,w:.6},bucket:{x:bx,y:by,r:lerp(.1,1.75,cl(th,0,1.1)),full:th<.2},arms:{back:{x:bx-55,y:by+50,b:40},front:{x:bx+30,y:by+60,b:-30}}},-.72,0,-.55,.9);
  const jm=wet?Math.sin(cl(hit/.3)*PI)*40:0,ck=(t>8.95&&t<9.2)?Math.sin((t-8.95)/.25*PI):0;const sm=t>9.15;
  M.set({t,fire:fi,hot:fi,burnt:B_,shade:sh,dy:jm,sq:wet?.05*Math.exp(-hit*5)*Math.cos(hit*26)+.012*Math.sin(t*4):0,rot:wet?.05*Math.exp(-hit*3)*Math.sin(hit*24):.02*Math.sin(t*30),lean:wet?6*Math.sin(t*2):0,head:wet?.03*Math.sin(t*2.2)-.06*ck:0,fx:wet?-4:0,fy:-8*ck,
   eye:!wet?{big:1.28}:hit<.5?{big:1.2,o:blink(t,7.5)}:{o:.5+.1*Math.sin(t*2),r:t>8.9&&t<9.6?.42+.2*Math.sin(t*36):undefined,y:.2,x:t>9.3?-.8:0},brow:!wet?{a:.62,c:0}:hit<.5?{y:-26,c:16}:{y:4,a:-.04,c:2},mouth:!wet?{teeth:true,o:.6,k:84}:hit<.5?{o:.28,w:.45}:mf.o>.09?{...mf,s:.2}:{s:sm?.35:-.1,o:ck*.4,w:.5},
   arms:wet?{back:{x:-108,y:-262,b:22},front:{x:108,y:-262,b:-22}}:{back:{x:-255,y:-640,b:-90,ang:-PI/2-.3},front:{x:255,y:-640,b:90,ang:-PI/2+.3}}},.62,0,-.3,.95);
  if(!wet){pt.position.set(.62,2,.3);pt.color.set(0xff6a1e);M.m.castShadow=false;pt.intensity=20;hemi.intensity=1.1;sun.intensity=3;glow.position.set(.62,1.7,-.5);glow.scale.setScalar(4.5);glow.material.color.set(0xff6a1a);glow.material.opacity=.5}
  scene.puddle.visible=wet;scene.puddle.position.set(.62,.02,-.1);scene.puddle.scale.setScalar(Math.max(.01,ease(hit/.7)));
  over.push(()=>{const s=px(-.3)/600;
   // chorro
   const w=t-7.12;if(w>0&&w<.42){const n=22,P=[];for(let i=0;i<=n;i++){const u=i/n;if(u>w/.16||u<(w-.2)/.2)continue;P.push(proj(lerp(-.12,.55,u),lerp(1.28,1.72,u)+Math.sin(u*PI)*.34,-.35))}if(P.length>1){X.lineCap=X.lineJoin='round';for(const[q,c]of[[118,'#17100e'],[92,'#6cc7f2'],[34,'#d6f2ff']]){X.lineWidth=q*s;X.strokeStyle=c;X.beginPath();P.forEach((p,i)=>i?X.lineTo(...p):X.moveTo(...p));X.stroke()}}}
   if(wet)for(let i=0;i<30;i++){const a=hsh(i)*2*PI,v=1+hsh(i+5)*2,q=hit;const y=1.6+Math.sin(a)*v*q+1.6*q-4.9*q*q;if(y<.02||q>1)continue;const[A,Bb]=proj(.62+Math.cos(a)*v*q,y,-.2);blob(A,Bb,(9+hsh(i+9)*17)*s,'#7fd0f5')}
   // vapor
   if(wet)for(let i=0;i<9;i++){const st=i*.05+(i>5?(i-5)*.62:0),q=(hit-st)/(i>5?1.5:.95);if(q<0||q>1)continue;const[A,Bb]=proj(.62+(hsh(i+70)-.5)*(i>5?.15:.7)+.07*Math.sin(t*3+i),1.98+q*.75,-.3);blob(A,Bb,((i>5?14:30)+q*50)*s,i>5?'#8d8884':'#f4f1ec',(1-q)*.92)}
   // tos
   if(t>8.97&&t<9.75){const q=(t-8.97)/.78;const[A,Bb]=proj(.62-.18-q*.3,1.4+q*.12,-.1);blob(A,Bb,(12+q*36)*s,'#6e6966',1-q)}
   // gotas
   if(hit>.4)for(let i=0;i<4;i++){const q=((t*1.1+i*.27)%1);const[A,Bb]=proj(.62+[-.33,.34,-.12,.2][i],1.3-q*q*1.2,-.15);X.globalAlpha=cl((1-q)*4);X.fillStyle='#7fd0f5';X.strokeStyle='#17100e';X.lineWidth=4*s;X.beginPath();X.moveTo(A,Bb-20*s);X.quadraticCurveTo(A+15*s,Bb+6*s,A,Bb+11*s);X.quadraticCurveTo(A-15*s,Bb+6*s,A,Bb-20*s);X.fill();X.stroke();X.globalAlpha=1}});
  grade={bloom:.34,vig:.42};
 }
 over.push(()=>{if(t>4.4&&t<6.95)return;for(let i=0;i<26;i++){const[a,b]=proj(-.8+hsh(i)*3.4+.1*Math.sin(t*.6+i),.3+hsh(i+50)*2.6,-1.6+hsh(i+90)*2);X.globalAlpha=.4*(.5+.5*Math.sin(t*1.7+i*2));X.fillStyle='#fff6d8';X.beginPath();X.arc(a,b,2.2+hsh(i+9)*2.2,0,7);X.fill()}X.globalAlpha=1});
}
// subtítulos: 1-2 palabras
const caps=[];{let c=null;for(const w of track.words){let tx=w[0];if(!c||c.k!==w[3])tx=tx.replace(/^[a-zé]/,q=>q.toUpperCase());if(c&&c.k===w[3]&&!/[.!?…,]$/.test(c.x)&&(c.x+' '+tx).length<=11){c.x+=' '+tx;c.e=w[2]}else{c={x:tx,s:w[1],e:w[2],k:w[3]};caps.push(c)}}caps.forEach((c,i)=>{const n=caps[i+1];c.e=n?Math.min(n.s,c.e+.15):9.97})}
const tmp=document.createElement('canvas');tmp.width=W/4;tmp.height=H/4;const G=tmp.getContext('2d');
const noiseC=[0,1,2,3].map(()=>{const c=document.createElement('canvas');c.width=c.height=256;const g=c.getContext('2d'),d=g.createImageData(256,256);for(let i=0;i<d.data.length;i+=4){d.data[i]=d.data[i+1]=d.data[i+2]=rnd()*255;d.data[i+3]=13}g.putImageData(d,0,0);return c});
window.frame=(f)=>{const t=f/FPS;over=[];(V==='bombillo'?bombillo:fosforo)(t,f);
 // girar láminas a la cámara definitiva
 for(const a of[B,M])a.m.rotation.y=Math.atan2(cam.position.x-a.m.position.x,cam.position.z-a.m.position.z);
 R.render(S,cam);X.globalCompositeOperation='source-over';X.globalAlpha=1;X.drawImage(R.domElement,0,0);over.forEach(o=>{X.save();o();X.restore()});
 G.filter='brightness(.8) contrast(1.7) blur(9px)';G.drawImage(out,0,0,tmp.width,tmp.height);X.globalCompositeOperation='screen';X.globalAlpha=grade.bloom;X.drawImage(tmp,0,0,W,H);X.globalCompositeOperation='source-over';X.globalAlpha=1;
 const v=X.createRadialGradient(W/2,H*.47,H*.26,W/2,H*.47,H*.64);v.addColorStop(0,'rgba(8,4,18,0)');v.addColorStop(1,`rgba(8,4,18,${grade.vig})`);X.fillStyle=v;X.fillRect(0,0,W,H);
 if(grade.flash){X.fillStyle=`rgba(255,240,200,${grade.flash})`;X.fillRect(0,0,W,H)}
 X.fillStyle=X.createPattern(noiseC[f%4],'repeat');X.fillRect(0,0,W,H);
 const c=caps.find(c=>t>=c.s-.02&&t<c.e);if(c){const s=.88+.12*cl((t-c.s+.04)/.09);X.save();X.translate(W/2,1372);X.scale(s,s);X.font='900 78px LF';X.textAlign='center';X.lineJoin='round';X.shadowColor='rgba(0,0,0,.6)';X.shadowBlur=14;X.lineWidth=17;X.strokeStyle='#000';X.strokeText(c.x,0,0);X.shadowBlur=0;X.fillStyle='#fff';X.fillText(c.x,0,0);X.restore()}
 return out.toDataURL('image/jpeg',.95)};
window.caps=caps;window.ready=true;
