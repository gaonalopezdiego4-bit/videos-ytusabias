// Prueba de 15 s: historia narrada, cámara viajera, personajes que actúan
import {T,S,R,cam,X,W,H,FPS,PI,cv,grime,rnd,mat,mesh,box,cyl,planks,rep,actor,glow,hemi,sun,pt,LM,compose,text,subtitles,blink,look,mixv,proj,hsh,blob} from './motor.js';
import {bulb,olla,micro,lerp,cl,ease,spring} from './chars.js';
// La animación está escrita en su propio reloj (0..16.8); WP[f] dice qué momento va con cada cuadro de la voz (lo calcula epprueba_sfx.py)
const TK=new URLSearchParams(location.search).get('track')||'epprueba',tr=await(await fetch(TK+'.track.json')).json(),WP=await(await fetch(TK+'.warp.json')).json(),L={b:{s:7.42,e:8.55},c:{s:8.59,e:16.34}},DUR=16.8;window.total=WP.length;
const caps=subtitles(tr.words,tr.dur,tr.L);const mo=(w,f)=>({o:tr.mouth[w]?.o[f]||0,w:tr.mouth[w]?.w[f]||.9});
const M=actor(micro),O=actor(olla),B=actor(bulb),ALL=[M,O,B];
const grp=(x=0,y=0,z=0)=>{const g=new T.Group();g.position.set(x,y,z);S.add(g);return g};
const seg=(t,a,b)=>cl((t-a)/(b-a)),E=(t,a,b)=>ease(seg(t,a,b));
const out=x=>1-Math.pow(1-cl(x),3),inn=x=>Math.pow(cl(x),2.4);
// recorrido de cámara por puntos [t, px,py,pz, tx,ty,tz, fov, roll] con curva suave
const path=(K,t)=>{if(t<=K[0][0])return K[0].slice(1);const n=K.length;if(t>=K[n-1][0])return K[n-1].slice(1);let i=0;while(t>K[i+1][0])i++;const a=K[i],b=K[i+1],h=b[0]-a[0],u=(t-a[0])/h,p=K[i-1]||a,q=K[i+2]||b;return a.slice(1).map((v,j)=>{j++;const m0=p===a?0:(b[j]-p[j])/(b[0]-p[0])*h,m1=q===b?0:(q[j]-a[j])/(q[0]-a[0])*h,u2=u*u,u3=u2*u;return(2*u3-3*u2+1)*a[j]+(u3-2*u2+u)*m0+(-2*u3+3*u2)*b[j]+(u3-u2)*m1})};
const LEJOS=TK==='ep1v4';const go=(c,sh=0,t=0)=>{if(LEJOS){const D=Math.hypot(c[0]-c[3],c[1]-c[4],c[2]-c[5]),k=1+.58*cl((4.4-D)/1.6);c=[...c];c[6]=2*Math.atan(Math.tan(c[6]*PI/360)*k)*180/PI}look(c[0]+Math.sin(t*61)*sh,c[1]+Math.sin(t*73+1)*sh,c[2],c[3]+Math.sin(t*53)*sh,c[4]+Math.sin(t*67+2)*sh,c[5],c[6],c[7]||0);}
const Mx=(c,o={})=>mat(c,{envMapIntensity:.5,...o}),emi=(c,k=1)=>new T.MeshStandardMaterial({color:c,emissive:c,emissiveIntensity:k});
const add=(c,a)=>new T.MeshBasicMaterial({color:c,transparent:true,opacity:a,blending:T.AdditiveBlending,depthWrite:false,side:T.DoubleSide,toneMapped:false});
// ---------- cielo
const sky=new T.Mesh(new T.SphereGeometry(50,32,20),new T.MeshBasicMaterial({side:T.BackSide,toneMapped:false,map:cv(2048,1024,(g,w,h)=>{const q=g.createLinearGradient(0,0,0,h*.62);q.addColorStop(0,'#070b2e');q.addColorStop(.45,'#1a2470');q.addColorStop(.8,'#5a3a96');q.addColorStop(1,'#c25a8a');g.fillStyle=q;g.fillRect(0,0,w,h);for(let i=0;i<650;i++){g.fillStyle=`rgba(255,250,225,${.3+rnd()*.7})`;g.beginPath();g.arc(rnd()*w,rnd()*h*.45,.6+rnd()*1.9,0,7);g.fill()}for(let i=0;i<26;i++){const x=rnd()*w,y=h*(.3+rnd()*.17);for(let j=0;j<9;j++){const r=20+rnd()*34,X=x+j*24-100,Y=y+(rnd()-.5)*18,z=g.createRadialGradient(X,Y,0,X,Y,r);z.addColorStop(0,'rgba(150,120,210,.28)');z.addColorStop(1,'rgba(150,120,210,0)');g.fillStyle=z;g.fillRect(X-r,Y-r,2*r,2*r)}}})}));S.add(sky);
const moon=new T.Mesh(new T.PlaneGeometry(9,9),new T.MeshBasicMaterial({transparent:true,toneMapped:false,depthWrite:false,map:cv(1024,1024,g=>{let q=g.createRadialGradient(512,512,250,512,512,512);q.addColorStop(0,'rgba(255,238,180,.75)');q.addColorStop(1,'rgba(255,225,150,0)');g.fillStyle=q;g.fillRect(0,0,1024,1024);g.beginPath();g.arc(512,512,270,0,7);g.fillStyle='#fff3c8';g.fill();g.save();g.clip();g.fillStyle='rgba(214,180,110,.5)';for(const[x,y,r]of[[420,430,62],[600,560,84],[470,640,40],[640,380,34],[360,580,28]]){g.beginPath();g.arc(x,y,r,0,7);g.fill()}g.fillStyle='rgba(120,70,120,.22)';g.beginPath();g.arc(650,560,300,0,7);g.arc(480,490,290,0,7,true);g.fill();g.restore();g.lineWidth=13;g.strokeStyle='#17100e';g.beginPath();g.arc(512,512,270,0,7);g.stroke()})}));moon.renderOrder=-1;S.add(moon);
const L2=new T.PointLight(0xffb45a,0,9,1.5),L3=new T.PointLight(0xffb45a,0,9,1.5);S.add(L2,L3);
// ---------- cocina de noche (dentro de la casa de Doña Olla)  x −3.2..3.2, z −5..0
const Kc=grp(),I={p:Kc};
const check=(a,b,n)=>cv(1024,1024,(g,w,h)=>{const s=w/n;for(let y=0;y<n;y++)for(let x=0;x<n;x++){g.fillStyle=(x+y)%2?a:b;g.fillRect(x*s,y*s,s,s)}grime(g,w,h,70,.08);g.strokeStyle='#221a2c';g.lineWidth=5;for(let i=0;i<=n;i++){g.beginPath();g.moveTo(i*s,0);g.lineTo(i*s,h);g.moveTo(0,i*s);g.lineTo(w,i*s);g.stroke()}});
const tiles=(a,l,nx,ny)=>cv(1024,1024,(g,w,h)=>{const sx=w/nx,sy=h/ny;for(let y=0;y<ny;y++)for(let x=-1;x<nx;x++){const k=a[Math.floor(rnd()*a.length)];g.fillStyle=k;g.fillRect(x*sx+(y%2)*sx/2,y*sy,sx,sy);g.strokeStyle=l;g.lineWidth=6;g.strokeRect(x*sx+(y%2)*sx/2,y*sy,sx,sy);g.fillStyle='rgba(255,255,255,.16)';g.fillRect(x*sx+(y%2)*sx/2+8,y*sy+7,sx-16,5)}grime(g,w,h,40,.06)});
box(6.4,.1,5,Mx('#fff',{map:rep(check('#e9dcc0','#b9483f',6),2,1.5),roughness:.35}),0,-.05,-2.5,I);
const wallT=Mx('#fff',{map:rep(tiles(['#4fa39a','#58b0a6','#489890','#5cb8ad'],'#1f4f52',8,14),2,1)}),wallP=Mx('#e6b85c');
box(6.4,3.2,.12,wallT,0,1.6,-5,I);box(.12,3.2,5,wallP,3.2,1.6,-2.5,I);
box(.12,3.2,1.9,wallP,-3.2,1.6,-4.05,I);box(.12,3.2,1.6,wallP,-3.2,1.6,-.8,I);box(.12,.8,1.5,wallP,-3.2,2.8,-2.35,I);box(6.4,.1,5,Mx('#d9cbb0'),0,3.25,-2.5,I);
box(2,3.2,.1,Mx('#5a3a78'),-4.6,1.6,-3.4,I);box(2,.1,3,Mx('#7a4a30'),-4.2,-.05,-2.4,I);for(const z of[-3.16,-1.54])box(.2,2.45,.12,Mx('#7a4426'),-3.2,1.2,z,I);box(.2,.12,1.75,Mx('#7a4426'),-3.2,2.42,-2.35,I);
const wt=planks(['#8a4d2b','#7c4325','#955632','#84482a'],'#2f150a'),wood=Mx('#fff',{map:rep(wt.clone(),.6,.4)}),teal=Mx('#2f7f86',{roughness:.5}),cream=Mx('#f0e3c4',{roughness:.5}),brass=mat('#e8b545',{metalness:.9,roughness:.3}),steel=mat('#b9c2cf',{metalness:.8,roughness:.3}),dark=Mx('#2a2630');
// mesón y gabinetes
box(5.2,.86,.8,teal,-.1,.46,-4.55,I);box(5.3,.1,.92,Mx('#fff',{map:rep(planks(['#c98a4e','#bd7f45','#d29558'],'#5a2e12'),1,1),roughness:.35}),-.1,.94,-4.52,I);
for(let i=0;i<5;i++){const x=-2.2+i*1.02;if(i!==1){box(.9,.62,.05,Mx('#3a959b',{roughness:.5}),x,.5,-4.13,I);cyl(.03,.03,.16,brass,x+.3,.62,-4.08,{...I,thin:1})}}
box(1,.86,.86,cream,-1.18,.46,-4.5,I);box(.76,.42,.05,dark,-1.18,.42,-4.05,I);for(const x of[-1.5,-1.29,-1.07,-.86])cyl(.05,.05,.07,dark,x,.78,-4.04,{...I,r:[PI/2,0,0],thin:1});box(.98,.04,.8,dark,-1.18,1.01,-4.5,I);cyl(.22,.2,.3,Mx('#d6473b'),-1.4,1.2,-4.6,I);cyl(.24,.24,.04,dark,-1.4,1.37,-4.6,I);
for(const x of[-2.1,1.9])for(const d of[-.36,.36]){box(.7,.8,.42,teal,x+d,2.45,-4.75,I);box(.56,.62,.03,Mx('#3a959b'),x+d,2.45,-4.52,I)}
box(1.7,.06,.32,wood,-.1,2.32,-4.8,I);['#d6473b','#f2c14e','#6fb04a','#7a56b0','#ef8a3a'].forEach((k,i)=>cyl(.09,.1,.24,Mx(k),-.72+i*.3,2.48,-4.8,{...I,thin:1}));
box(1,2.2,.8,Mx('#e2574a',{roughness:.3}),2.62,1.1,-3.7,I);box(.06,.5,.08,steel,2.2,1.5,-3.27,I);box(.96,.03,.03,dark,2.62,1.42,-3.29,{...I,edge:false});
for(let i=0;i<4;i++){const x=-.75+i*.45;cyl(.015,.015,.4,steel,x,3.02,-3.6,{...I,edge:false});cyl(.17,.13,.12,i%2?steel:brass,x,2.75,-3.6,{...I})}
cyl(.7,.7,.07,wood,2.15,.8,-1.7,I);cyl(.07,.12,.78,wood,2.15,.4,-1.7,I);for(const[x,z]of[[2.3,-.75]]){cyl(.25,.25,.06,Mx('#d6473b'),x,.5,z,I);for(const[a,b]of[[-.15,-.15],[.15,-.15],[-.15,.15],[.15,.15]])cyl(.025,.03,.5,wood,x+a,.25,z+b,{...I,thin:1})}
cyl(.2,.12,.14,Mx('#f0e3c4'),2.15,.91,-1.7,I);[['#f08a24',-.46,1.02],['#d6473b',-.33,1.02],['#6fb04a',-.4,1.07]].forEach(([k,x,y])=>mesh(new T.SphereGeometry(.085,16,12),Mx(k),x+2.55,y,-1.68,{...I,edge:false}));
const clock=box(.62,.62,.06,[1,1,1,1,0,1].map(q=>q?dark:Mx('#fff',{map:cv(256,256,g=>{g.fillStyle='#f6ecd2';g.fillRect(0,0,256,256);g.strokeStyle='#17100e';g.lineWidth=14;g.beginPath();g.arc(128,128,108,0,7);g.stroke();for(let i=0;i<12;i++){g.save();g.translate(128,128);g.rotate(i*PI/6);g.fillStyle='#17100e';g.fillRect(-4,-96,8,16);g.restore()}g.lineWidth=12;g.lineCap='round';g.beginPath();g.moveTo(128,128);g.lineTo(128,72);g.moveTo(128,128);g.lineTo(132,48);g.stroke()})})),.35,2.0,-4.9,I);
// ---------- calle
const St=grp(),A={p:St};
const stucco=k=>cv(512,512,(g,w,h)=>{g.fillStyle=k;g.fillRect(0,0,w,h);grime(g,w,h,60,.09);g.fillStyle='rgba(120,55,30,.6)';for(let i=0;i<3;i++){const x=rnd()*w,y=h*(.6+rnd()*.3);for(let j=0;j<4;j++){g.fillRect(x+(j%2)*26,y+j*13,24,11)}}});
const road=cv(1024,1024,(g,w,h)=>{g.fillStyle='#4a4560';g.fillRect(0,0,w,h);for(let i=0;i<5000;i++){g.fillStyle=rnd()>.5?'rgba(255,255,255,.07)':'rgba(0,0,0,.13)';g.fillRect(rnd()*w,rnd()*h,3,3)}grime(g,w,h,70,.1)}),walk=cv(512,512,(g,w,h)=>{g.fillStyle='#a99bb0';g.fillRect(0,0,w,h);grime(g,w,h,40,.09);g.strokeStyle='#4a3f58';g.lineWidth=7;g.strokeRect(0,0,w,h)});
box(60,.1,8,Mx('#fff',{map:rep(road,10,1.4),roughness:.55}),16,-.17,5.9,{...A,edge:false});box(60,.12,1.9,Mx('#fff',{map:rep(walk,30,1)}),16,-.07,.98,A);box(60,.14,.14,Mx('#d8cfe0'),16,-.06,1.95,A);for(let i=0;i<26;i++)box(1,.02,.12,Mx('#f2c14e'),-10+i*2,-.11,5.4,{...A,edge:false});
const roofT=cv(512,512,(g,w,h)=>{for(let y=0;y<8;y++)for(let x=0;x<10;x++){g.fillStyle=['#b4532f','#a34826','#c25f38'][Math.floor(rnd()*3)];g.beginPath();g.ellipse(x*54+27,y*64+20,27,50,0,0,7);g.fill();g.lineWidth=5;g.strokeStyle='#4a1a10';g.stroke()}});
const wins=[];
const winM=()=>new T.MeshStandardMaterial({color:'#2a3466',emissive:'#ffbf5a',emissiveIntensity:0,roughness:.25});
const win=(x,y,w,h,o)=>{const m=winM();box(w+.2,h+.2,.1,cream,x,y,.02,A);box(w,h,.06,m,x,y,.06,{...A,thin:1});box(.05,h,.05,cream,x,y,.1,{...A,edge:false});box(w,.05,.05,cream,x,y,.1,{...A,edge:false});if(o)box(w+.34,.1,.24,o,x,y-h/2-.14,.12,A);wins.push([x,m]);return m};
function house(x,w,h,k,trim,i){box(w,h,.3,Mx('#fff',{map:stucco(k)}),x,h/2,-.16,A);box(w,.5,.34,Mx(trim),x,.25,-.15,A);box(w+.3,.12,1.1,Mx('#fff',{map:rep(roofT.clone(),w/2,.6)}),x,h+.22,.05,{...A,r:[.42,0,0]});
 box(1.02,2.2,.08,Mx(trim),x-w*.24,1.12,.04,A);box(.84,2.0,.08,Mx(['#2f7f86','#d6473b','#f2c14e','#3a5fa8'][i%4]),x-w*.24,1.02,.08,A);mesh(new T.SphereGeometry(.05,12,8),brass,x-w*.24+.3,1.02,.15,{...A,edge:false});win(x+w*.2,1.55,1.05,1.05,Mx(trim));if(h>3.6){win(x-w*.22,3.0,.85,.8,Mx(trim));win(x+w*.22,3.0,.85,.8,Mx(trim))}
 for(let j=0;j<4;j++)mesh(new T.IcosahedronGeometry(.13,1),Mx(['#d8417a','#6fb04a','#ef8a3a','#4f9a45'][j]),x+w*.2-.36+j*.24,1.02,.24,{...A,edge:false})}
// casa de Doña Olla: con hueco real en ventana y puerta (puerta x −2, ventana x .9)
{const A={p:St,occ:true};const k=Mx('#fff',{map:stucco('#ef8f6a')}),z=-.06,d=.24;box(.72,4.4,d,k,-2.94,2.2,z,A);box(1.02,2.2,d,k,-2.07,3.3,z,A);box(1.66,4.4,d,k,-.73,2.2,z,A);box(1.6,1.0,d,k,.9,.5,z,A);box(1.6,1.9,d,k,.9,3.45,z,A);box(1.6,4.4,d,k,2.5,2.2,z,A);
 box(6.6,.12,1.1,Mx('#fff',{map:rep(roofT.clone(),3.2,.6)}),0,4.62,.05,{...A,r:[.42,0,0]});for(const[x,y,w,h]of[[.9,.98,1.9,.12],[.9,2.52,1.9,.12],[.05,1.75,.12,1.6],[1.75,1.75,.12,1.6],[-2.62,1.1,.12,2.3],[-1.52,1.1,.12,2.3],[-2.07,2.26,1.22,.12]])box(w,h,.16,cream,x,y,.09,A);
 box(2,.24,.34,Mx('#8a4d2b'),.9,.82,.24,A);for(let j=0;j<9;j++)mesh(new T.IcosahedronGeometry(.12+rnd()*.05,1),Mx(['#d8417a','#5fa544','#ef8a3a','#4f9a45'][j%4]),.12+j*.2,1.0+rnd()*.06,.26,{...A,edge:false})}
const doorHole=box(1,2.2,.05,emi('#ff9a3a',.9),-2.07,1.1,-.3,{...A,edge:false,cast:false});
const door=box(.96,2.12,.08,Mx('#2f7f86'),-2.07,1.08,.02,{...A,fg:true});
[[-8.4,4.6,3.4,'#5fb0a8','#2a5560'],[5.9,4.8,4.6,'#f0c04e','#8a4a2c'],[10.9,4.6,3.3,'#7aa6e0','#2c4078'],[15.9,4.9,4.6,'#e8748f','#6a2448'],[21,4.8,3.4,'#8cc06a','#2f5a35'],[26,4.8,4.6,'#ef8f6a','#6a3020']].forEach((a,i)=>house(...a,i));
const cones=[];[-5,3.4,9.2,15,20.8].forEach(x=>{cyl(.05,.08,3.9,dark,x,1.9,1.65,A);box(.7,.07,.07,dark,x+.3,3.82,1.65,A);cyl(.08,.22,.2,dark,x+.62,3.72,1.65,A);mesh(new T.SphereGeometry(.12,16,10),emi('#ffe2a0',3),x+.62,3.6,1.65,{...A,edge:false,cast:false});const c=new T.Mesh(new T.ConeGeometry(1.25,3.6,32,1,true),add('#ffb550',.13));c.position.set(x+.62,1.8,1.65);St.add(c);const p=new T.Mesh(new T.CircleGeometry(1.3,32),add('#ffab48',.3));p.rotation.x=-PI/2;p.position.set(x+.62,.01,1.65);St.add(p)});
for(const[x,k]of[[1.6,'#d6473b'],[7.9,'#4f9a45'],[13.1,'#e8b545'],[18.6,'#3a5fa8']]){cyl(.24,.2,.7,Mx(k),x,.34,.55,A);cyl(.27,.27,.08,dark,x,.72,.55,A)}
for(const[x,s]of[[5,1],[12,1.15],[18,1]]){cyl(.08,.12,1.6,wood,x,.7,1.5,A);[[0,2,.62],[-.38,1.7,.45],[.42,1.75,.48]].forEach(([a,b,r])=>mesh(new T.IcosahedronGeometry(r*s,1),Mx('#3f7a4a'),x+a,b*s,1.45,{...A,ang:50}))}
// vida de barrio: balcones, toldos, avisos, bombillitos, ropa, gato y afiches
const aviso=(x,y,w,h,bg,fg,tx)=>box(w,h,.09,[1,1,1,1,0,1].map(q=>q?dark:Mx('#fff',{map:cv(512,Math.round(512*h/w),(g,W1,H1)=>{g.fillStyle=bg;g.fillRect(0,0,W1,H1);g.strokeStyle=fg;g.lineWidth=14;g.strokeRect(16,16,W1-32,H1-32);g.fillStyle=fg;g.font=`900 ${Math.min(H1*.5,900/tx.length)}px LF`;g.textAlign='center';g.textBaseline='middle';g.fillText(tx,W1/2,H1/2+4)})})),x,y,.12,A);
aviso(4.9,2.5,1.7,.42,'#2f7f86','#fff3cf','PANADERÍA');aviso(9.95,2.45,1.5,.4,'#d6473b','#fff3cf','TIENDA');aviso(14.9,2.5,1.6,.42,'#5a3a96','#ffd23c','DROGUERÍA');
const lona=(x,y,w,a,b)=>{const m=Mx('#fff',{map:cv(512,128,(g,W1,H1)=>{for(let i=0;i<8;i++){g.fillStyle=i%2?a:b;g.fillRect(i*64,0,64,H1)}grime(g,W1,H1,14,.08)})});box(w,.06,.8,m,x,y,.42,{...A,r:[.42,0,0]});for(let i=0;i<8;i++)cyl(w/16,w/16,.05,i%2?Mx(a):Mx(b),x-w/2+w/16+i*w/8,y-.19,.79,{...A,r:[PI/2,0,0],thin:1})};
lona(6.86,2.45,1.5,'#d6473b','#fff3cf');lona(11.8,2.4,1.5,'#2f7f86','#fff3cf');lona(16.9,2.45,1.5,'#e8b545','#fff3cf');
const balcon=(x,y)=>{box(1.35,.09,.5,wood,x,y,.28,A);box(1.35,.06,.06,dark,x,y+.55,.5,A);for(let i=0;i<8;i++)cyl(.018,.018,.52,dark,x-.6+i*.171,y+.28,.5,{...A,edge:false});for(let i=0;i<5;i++)mesh(new T.IcosahedronGeometry(.13,1),Mx(['#d8417a','#4f9a45','#ef8a3a','#5fa544','#f2c14e'][i]),x-.5+i*.25,y+.17,.55,{...A,edge:false})};
balcon(4.84,2.95-.42);balcon(14.82,2.53);balcon(16.98,2.53);balcon(6.95,2.53);
for(const[x,k,q]of[[3.45,'#f2e6c8','ARROZ'],[8.55,'#f7c8d4','¡FIESTA!'],[13.3,'#cfe6f2','SE BUSCA']])aviso(x,1.35,.52,.7,k,'#8e1f28',q);
const P3=(a,b,s,n=14)=>Array.from({length:n+1},(_,i)=>{const u=i/n;return new T.Vector3(lerp(a[0],b[0],u),lerp(a[1],b[1],u)-s*4*u*(1-u),lerp(a[2],b[2],u))});
const hilo=(a,b,s,r=.014)=>{const m=new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(P3(a,b,s)),30,r,5),dark);St.add(m)};
const pos=[-5,3.4,9.2,15,20.8];for(let i=0;i<4;i++){for(const h of[3.75,3.55])hilo([pos[i],h,1.6],[pos[i+1],h,1.6],.32);const Q=P3([pos[i]+.6,3.35,.35],[pos[i+1]+.2,3.3,.35],.38,10);hilo([pos[i]+.6,3.35,.35],[pos[i+1]+.2,3.3,.35],.38,.01);Q.forEach((v,j)=>mesh(new T.SphereGeometry(.065,12,10),emi(['#ffd23c','#ff6a5a','#5fd0ff','#7de07a'][j%4],1.8),v.x,v.y-.07,v.z,{...A,edge:false,cast:false}))}
hilo([8.2,2.75,.5],[10.9,2.8,.5],.1,.012);[['#fff3cf',8.6],['#d6473b',9.05],['#3a5fa8',10.45]].forEach(([k,x])=>{box(.34,.42,.03,Mx(k),x,2.48,.5,{...A,thin:1});for(const s of[-1,1])box(.13,.15,.03,Mx(k),x+s*.21,2.6,.5,{...A,thin:1})});
for(const[x,y]of[[1.5,4.95],[6.8,5.2],[15.4,5.3]]){cyl(.02,.02,.9,dark,x,y,-.2,{...A,edge:false});for(let i=0;i<3;i++)box(.5-.12*i,.025,.025,dark,x,y+.15+i*.13,-.2,{...A,edge:false})}
// gato sobre la caneca
for(const[x]of[[7.9],[13.1]]){const n=Mx('#2a2438');mesh(new T.SphereGeometry(.17,18,14),n,x,.92,.55,A).scale.set(1,1.15,.9);mesh(new T.SphereGeometry(.13,18,14),n,x+.04,1.2,.6,A);for(const s of[-1,1]){mesh(new T.ConeGeometry(.05,.11,4),n,x+.04+s*.075,1.34,.6,{...A,thin:1});mesh(new T.SphereGeometry(.026,10,8),emi('#d8ff5a',2.5),x+.04+s*.05,1.22,.72,{...A,edge:false,cast:false})}}
// objetos que cruzan delante de la cámara
const front=[];[[3.6],[7.6],[12.2],[17]].forEach(([x])=>front.push(cyl(.09,.11,6,dark,x,2.8,4.4,{...A,occ:true})));
const cableM=new T.MeshStandardMaterial({color:'#26222b',roughness:.5});let cable=null;
function setCable(P){if(cable){S.remove(cable);cable.geometry.dispose();cable=null}if(!P)return;cable=new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(P.map(p=>new T.Vector3(...p))),90,.045,8),cableM);cable.castShadow=true;cable.userData.fg=true;S.add(cable)}
// patrulla
const Pa=grp(),PA={p:Pa};box(2.6,.55,1.1,Mx('#f4f4f6',{roughness:.3}),0,.5,0,PA);box(1.4,.5,1,Mx('#2c4a9a',{roughness:.3}),-.05,1,0,PA);box(1.1,.36,1.03,Mx('#8fc8ea',{roughness:.1}),-.05,1,0,PA);box(2.62,.16,1.12,Mx('#2c4a9a'),0,.5,0,PA);for(const x of[-.8,.8])for(const z of[-.5,.5])cyl(.27,.27,.16,dark,x,.22,z,{...PA,r:[PI/2,0,0]});const sr=box(.3,.14,.3,emi('#ff2a2a',1),-.2,1.33,0,PA),sb=box(.3,.14,.3,emi('#2a60ff',1),.12,1.33,0,PA);
// ---------- celda  (centro x 60; reja z 0; fondo z −3.4)
const Ce=grp(60,0,0),C={p:Ce};const brick=cv(1024,1024,(g,w,h)=>{for(let y=0;y<8;y++)for(let x=-1;x<4;x++){g.fillStyle=['#5e7f96','#668aa2','#57778e','#6f93a8'][Math.floor(rnd()*4)];const X=x*256+(y%2)*128;g.fillRect(X,y*128,256,128);g.strokeStyle='#26394c';g.lineWidth=9;g.strokeRect(X,y*128,256,128)}grime(g,w,h,90,.09)});
const bk=()=>Mx('#fff',{map:rep(brick.clone(),1.5,1)});box(1.75,3.4,.2,bk(),-1.63,1.7,-3.4,C);box(1.75,3.4,.2,bk(),1.63,1.7,-3.4,C);box(1.5,1.75,.2,bk(),0,.87,-3.4,C);box(1.5,.6,.2,bk(),0,3.1,-3.4,C);
for(const s of[-1,1])box(.2,3.4,8,bk(),s*2.5,1.7,.6,C);box(5.2,.1,9,Mx('#fff',{map:rep(check('#6a4a68','#5d3f5c',5),2,3),roughness:.4}),0,-.05,.9,C);box(5.2,.1,9,Mx('#3c4a62'),0,3.45,.9,{...C,cast:false});for(const x of[-.45,-.15,.15,.45])cyl(.035,.035,1.1,dark,x,2.28,-3.4,{...C,thin:1});box(1.7,.12,.34,Mx('#8fa9b8'),0,1.76,-3.35,C);
box(1.15,.12,2.4,Mx('#d8d2c0'),-1.8,.62,-1.8,C);box(1.1,.16,2.3,Mx('#ef8f4a',{roughness:.9}),-1.8,.74,-1.8,C);box(.8,.16,.42,Mx('#fffaf0'),-1.8,.88,-2.65,C);for(const z of[-2.9,-.7])for(const x of[-2.3,-1.3])cyl(.04,.04,2.5,steel,x,1.25,z,{...C,thin:1});box(1.15,.12,2.4,Mx('#d8d2c0'),-1.8,1.95,-1.8,C);box(1.1,.14,2.3,Mx('#4aa7a0'),-1.8,2.06,-1.8,C);
cyl(.24,.18,.42,Mx('#e4eaf0',{roughness:.25}),1.8,.22,-2.7,C);cyl(.27,.27,.07,Mx('#e4eaf0'),1.8,.46,-2.7,C);box(.5,.5,.2,Mx('#e4eaf0'),1.8,.72,-3.1,C);
{const m=Mx('#fff',{transparent:true,map:cv(512,256,g=>{g.strokeStyle='#f4f0e0';g.lineWidth=9;g.lineCap='round';for(let j=0;j<3;j++){for(let i=0;i<4;i++){g.beginPath();g.moveTo(40+j*150+i*26,50+rnd()*10);g.lineTo(36+j*150+i*26,150+rnd()*14);g.stroke()}g.beginPath();g.moveTo(22+j*150,130);g.lineTo(136+j*150,64);g.stroke()}})});const q=new T.Mesh(new T.PlaneGeometry(1.1,.55),m);q.position.set(1.6,1.75,-3.28);Ce.add(q)}
const shaft=new T.Mesh(new T.PlaneGeometry(1.35,4.4),add('#a8c8ff',.13));shaft.position.set(60,1.35,-1.75);shaft.rotation.x=-1.0;S.add(shaft);
const Ba=grp(60,0,0),BA={p:Ba,occ:true};for(let i=0;i<13;i++)if(i!==8&&i!==9||1)cyl(.05,.05,3.4,Mx('#46607a',{metalness:.5,roughness:.35}),-2.4+i*.4,1.7,0,BA);for(const y of[.45,2.6])box(5,.12,.14,Mx('#46607a',{metalness:.5,roughness:.35}),0,y,0,BA);
// ---------- luces por lugar
function light(k){const S1=(c,i,x,y,z,tx,ty,tz)=>{sun.color.set(c);sun.intensity=i;sun.position.set(x,y,z);sun.target.position.set(tx,ty,tz);sun.target.updateMatrixWorld()};
 if(k==='cocina'){hemi.color.set('#6f86e8');hemi.groundColor.set('#3a2350');hemi.intensity=.62;S1('#7f9cff',1.7,3,5,6,0,.8,-3.4);S.environmentIntensity=.1}
 if(k==='calle'){hemi.color.set('#7c84f0');hemi.groundColor.set('#5a2c60');hemi.intensity=.62;S1('#8ea4ff',1.25,cam.position.x-4,9,8,cam.position.x,0,0);S.environmentIntensity=.1}
 if(k==='celda'){hemi.color.set('#5f7fe0');hemi.groundColor.set('#3a2048');hemi.intensity=.75;S1('#a8c6ff',5,59.7,6,-7.4,60.1,0,-.6);S.environmentIntensity=.2}
 Kc.visible=k!=='celda';St.visible=k!=='celda';Ce.visible=k==='celda';shaft.visible=k==='celda';Ba.visible=k==='celda';Pa.visible=false}
const smear=(dx,dy,n=9)=>()=>{const c=document.createElement('canvas');c.width=W;c.height=H;c.getContext('2d').drawImage(X.canvas,0,0);for(let i=1;i<=n;i++){X.globalAlpha=1/(i+1);const u=(i/n-.5);X.drawImage(c,dx*u,dy*u)}X.globalAlpha=1};
const zoomB=(k,n=7)=>()=>{const c=document.createElement('canvas');c.width=W;c.height=H;c.getContext('2d').drawImage(X.canvas,0,0);for(let i=1;i<=n;i++){X.globalAlpha=1/(i+1);const s=1+k*i/n;X.drawImage(c,W/2-W*s/2,H*.45-H*.45*s,W*s,H*s)}X.globalAlpha=1};
const puff=(x,y,z,u,s=1,k='#e9dcf2')=>()=>{if(u<0||u>1)return;const[a,b]=proj(x,y,z),d=Math.hypot(cam.position.x-x,cam.position.z-z);blob(a,b,s*(20+70*u)*4/d,k,.85*(1-u))};
const Cm=(t)=>[1.62,.92,-4.4]; // sitio del microondas en el mesón
const X0=-2.07,RUN=t=>{const u=t-8.62;return X0+(u<.35?u*u*5:.61+(u-.35)*4.35)};const TS=11.72,XE=RUN(TS);  // fin del cable
const T1=2.62,T2=3.66,T2b=3.92,T3=8.58,T4=12.96;
// ======== planos ========
function kitchen1(t,f,ov,g){light('cocina');moon.visible=false;const u=t;setCable(null);
 // lanza el arroz y lo atrapa
 const j=seg(t,.95,1.75),air=j>0&&j<1,bY=air?-700-560*4*j*(1-j):-690,ant=E(t,.7,.95)*(1-E(t,.95,1.05)),land=t>1.75?Math.exp(-(t-1.75)*9)*Math.cos((t-1.75)*26):0,hop=Math.abs(Math.sin(t*9.4))*26*(1-seg(t,.7,.9));
 const fear=E(t,2.38,2.5);M.set({t,nocap:true,led:t<.35?'0:01':'LISTO',light:.95,dy:hop,sq:ant*.16+land*.1,rot:air?0:.06*Math.sin(t*9.4)*(1-fear),head:.05*Math.sin(t*9.4+1),lift:hop>14?20:0,arms:{back:{x:-150-60*(air?1:0),y:-690+(air?30:0)+land*30,b:-60,ang:-PI/2},front:{x:150+60*(air?1:0),y:-690+(air?30:0)+land*30,b:60,ang:-PI/2}},
  bowl:{x:0,y:bY-10+land*30,r:air?j*2*PI:0},eye:fear>.5?{big:1.25,y:-.9}:{happy:!air&&t<2.2,big:air?1.1:0,y:air?-1:-.4},brow:{y:fear>.5?26:12},mouth:fear>.5?{o:.5,w:.5}:{o:air?.55:.4,w:1}},...Cm(),.78);
 pt.color.set('#ffb04a');pt.intensity=5;pt.position.set(1.4,1.7,-3.7);L2.color.set('#ff9a3a');L2.intensity=4;L2.position.set(.6,1.8,-3.9);L3.intensity=0;
 const c=path([[0,.15,1.75,-1.5,1.4,1.35,-4.6,58,.14],[.95,1.0,1.15,-2.2,1.6,1.65,-4.5,56,.03],[1.75,1.75,1.25,-2.25,1.6,1.65,-4.5,54,-.03],[2.4,1.65,1.45,-2.05,1.62,1.45,-4.4,52,0],[2.62,1.62,1.45,-2.0,1.62,1.45,-4.4,52,0]],t);go(c,t>2.56?.03:0,t);
 // la reja cae
 Ba.visible=t>2.36;const b=seg(t,2.36,2.56);Ba.position.set(1.62,lerp(3.8,0,inn(b)),-3.35);if(b>0&&b<1)ov.push(smear(0,60));
 for(let i=0;i<5;i++){const k=(t*.8+i*.2)%1;const[a,q]=proj(1.62+Math.sin(i*3+t*3)*.12,1.72+(-bY-690)/500*.78+k*.55,-4.35);if(t<2.4)ov.push(()=>blob(a,q,18+34*k,'#fff',.5*(1-k),null))}
 g.bloom=.42;g.vig=.4;if(t<.2)g.flash=.5*(1-t/.2)}
function cell1(t,f,ov,g){light('celda');Ba.position.set(60.07,0,0);setCable(null);const u=t-T1,sh=Math.exp(-u*9)*.06,sk=Math.sin(t*44)*5;
 moon.visible=true;moon.position.set(60.3,4.2,-16);moon.scale.setScalar(.55);
 const gr=E(t,T1+.1,T1+.32);M.set({t,capy:lerp(520,0,out(seg(t,T1,T1+.22))),led:'¡AY!',ledc:'#ff6a5a',light:.7,sq:.12*Math.exp(-Math.max(0,u-.2)*8)*Math.cos(u*24)*(u>.2?1:0),head:.05*Math.sin(t*13),dx:sk,arms:{back:{x:-205,y:lerp(-690,-470,gr),b:-50,ang:-PI/2},front:{x:205,y:lerp(-690,-470,gr),b:50,ang:-PI/2}},over:1,eye:{big:1.3,x:Math.sin(t*9)*.7,y:.1},brow:{y:20,a:-.45},mouth:{wavy:true,w:.8}},60,0,-.42,1.12);
 pt.color.set('#7fb0ff');pt.intensity=3;pt.position.set(60.6,2.6,1.6);L2.color.set('#ffd9a0');L2.intensity=2.2;L2.position.set(59.6,1.2,1.4);L3.intensity=0;
 const c=path([[T1,60,.95,1.9,60,.85,-.4,52,0],[T1+.42,60.25,1.05,3.6,60,1.15,-.4,54,-.03],[3.28,60.1,1.2,3.3,60,1.5,-1,54,0],[T2b,60.05,2.0,-1.6,60.25,3.3,-9,46,0]],t);go(c,sh,t);if(u<.12)g.flash=.4*(1-u/.12);if(t>3.45)ov.push(zoomB(.1));g.bloom=.35}
function dive(t,f,ov,g){light('calle');cam.position.set(0,0,0);moon.visible=true;moon.position.set(1.6,20,-34);moon.scale.setScalar(1.15);setCable(null);Ba.visible=false;door.visible=true;door.position.set(-2.07,1.08,.02);door.rotation.set(0,0,0);wins.forEach(([x,m])=>m.emissiveIntensity=x>14?.8:0);
 const c=path([[T2,1.2,6.5,13,1.6,12.8,-16,40,0],[4.25,1.1,6.2,12,1.3,8.4,-8,46,.05],[4.72,.95,3.4,6.6,.95,2.4,-2,54,.04],[5.08,.9,1.85,1.7,.9,1.55,-4,56,0],[5.42,.8,1.6,-1.0,1.35,1.4,-4.5,56,-.03],[5.72,.7,1.55,-1.9,1.2,1.4,-4.5,56,-.05],[6.12,.75,1.35,-1.2,-2.0,1.05,-2.9,56,.03],[6.8,.3,1.2,-1.4,-1.55,1.0,-2.85,54,.02],[L.b.s-.03,-.45,1.1,-2.1,-1.7,1.05,-2.82,48,0],[L.b.s+.16,-.72,1.12,-1.98,-1.72,1.12,-2.85,56,-.08],[T3,-.86,1.1,-2.08,-1.72,1.12,-2.85,58,-.12]],t);
 const inside=c[2]<.1;if(inside)light('cocina');go(c,t>L.b.s?.022:0,t);
 // microondas zumbando con luz rara
 const pl=.5+.5*Math.sin(t*15),scared=t>6.4;M.set({t,nocap:true,led:'0:07',light:1,rot:Math.sin(t*38)*.012,dy:Math.abs(Math.sin(t*19))*7,arms:{back:{x:-330,y:-330,b:40},front:{x:335,y:-330,b:-40}},eye:{happy:!scared,big:scared?1.1:0,x:-1},mouth:{s:.9,o:.05}},...Cm(),.78);
 pt.color.set('#ff8a1e');pt.intensity=16+8*pl;pt.position.set(1.35,1.55,-3.75);L2.color.set('#7dff6a');L2.intensity=2+2*pl;L2.position.set(1.0,2.1,-4.2);glow.visible=true;glow.material.color.set('#ff9a30');glow.material.opacity=.55+.25*pl;glow.position.set(1.5,1.38,-4.55);glow.scale.setScalar(2.4+.4*pl);
 // Doña Olla entra con la vela
 const w0=5.0,w1=6.42,k=seg(t,w0,w1),x=lerp(-4.0,-1.72,k),wk=k<1,see=E(t,6.42,6.62),scr=t>L.b.s,ph=k*4.6*2*PI,m=mo('O',f),jm=see>0?Math.exp(-(t-6.42)*7)*Math.sin((t-6.42)*20)*90:0;
 const pre=E(t,7.18,L.b.s)*(1-E(t,L.b.s,L.b.s+.08));
 O.set({t,...(wk?{walk:ph,stride:74,up:46,dir:1}:{}),dy:wk?Math.abs(Math.sin(ph))*12:Math.max(0,jm),sq:pre*.17-(scr?.1*Math.exp(-(t-L.b.s)*5):0),rot:wk?.035*Math.sin(ph):0,head:wk?.03*Math.sin(ph+.6):scr?Math.sin(t*50)*.02:-.05*see,anger:scr?1:see*.5,turn:see<.5&&t<L.b.s?1:0,fx:52*(1-see)+26,arms:{back:scr?{x:-330,y:-720,b:-60,ang:-PI/2}:{x:lerp(-215-40*Math.sin(ph),-250,see),y:lerp(-300,-420,see),b:50},front:scr?{x:330,y:-740,b:60,ang:-PI/2}:{x:290,y:-440+(wk?Math.sin(ph*2)*8:-see*20),b:-40}},candle:!scr,eye:see<.5?{o:.42,x:.6}:{big:scr?1.35:1.05+.25*see,x:scr?0:.75,y:0},brow:{y:scr?10:lerp(-2,24,see),a:scr?.35:-.1*see},mouth:scr?{o:Math.max(.55,m.o*1.35),w:1.15}:see>.5?{o:.28,w:.42}:{s:-.2}},x,0,-2.85,.98);
 L3.color.set(scr?'#ff7a20':'#ffb45a');L3.intensity=scr?5:3.2;L3.position.set(x+.55,1.25,-2.3);
 if(t>4.3&&t<4.95)ov.push(zoomB(.1));if(t>5.78&&t<6.1)ov.push(smear(-120*Math.sin(seg(t,5.78,6.1)*PI),0));if(t>L.b.s-.02&&t<L.b.s+.2)ov.push(zoomB(.14));
 if(scr)ov.push(()=>{const[a,b]=[W/2,H*.44];X.strokeStyle='rgba(255,236,190,.9)';X.lineCap='round';for(let i=0;i<26;i++){const q=i/26*2*PI+hsh(i+Math.floor(t*15))*.2,r=690+hsh(i*3+Math.floor(t*15))*160;X.lineWidth=7+hsh(i)*13;X.beginPath();X.moveTo(a+Math.cos(q)*r,b+Math.sin(q)*r*1.25);X.lineTo(a+Math.cos(q)*1300,b+Math.sin(q)*1600);X.stroke()}});
 if(scr){const v=seg(t,L.b.s,L.b.s+.55);ov.push(()=>{const[a,b]=proj(-1.12,.95-.4*v*v*2.4+v*.5,-2.6);X.translate(a+v*90,b);X.rotate(v*5);X.scale(.9,.9);X.fillStyle='#fff6e0';X.strokeStyle='#17100e';X.lineWidth=11;X.beginPath();X.roundRect(-20,-60,40,110,8);X.fill();X.stroke()})}
 g.bloom=inside?.42:.34;g.vig=.42}
function chase(t,f,ov,g){light('calle');const u=t-T3;moon.visible=true;moon.scale.setScalar(.9);glow.visible=false;Ba.visible=false;
 const run=t<TS,s=t-TS;let x=RUN(Math.min(t,TS)),y=0,rot=.16,sq=0,dx=0;const zS=1.35;
 // tirón: se estira, queda en el aire y vuela hacia atrás
 const st=E(t,TS,TS+.2),back=seg(t,TS+.3,TS+.78);if(!run){x=XE+.55*out(s/.2);if(s>.3)x=lerp(XE+.55,XE-2.35,out(back));y=s<.3?.32*st:.32+1.15*4*back*(1-back)*.9-.32*back;rot=s<.3?lerp(.16,-.3,st):-.3-back*(2*PI-.3);if(back>=1){y=0;rot=.05*Math.sin(t*12)}}
 const sit=back>=1,land=sit?Math.exp(-(t-TS-.78)*10):0;sq=run?.03*Math.sin(t*50):s<.3?-.14*st:land*.28;
 const ph=(x-X0)*2*PI/1.0,sc=.98;const R1=run&&t>T3+.06;
 M.set({t,nocap:true,led:run?'FUGA':sit?'×_×':'¡UY!',ledc:run?'#5dff9a':'#ff6a5a',light:.9,...(R1?{walk:-ph,stride:150,up:120,dir:1}:sit?{lift:0}:{walk:t*30,stride:120,up:120,dir:1}),dy:run?Math.abs(Math.sin(ph))*46:0,rot,sq,sweat:run?1:0,dir:1,turn:run&&t>T3+.2?1:0,fx:sit?0:run&&t>T3+.2?22:34,arms:run?{back:{x:-330+80*Math.sin(ph),y:-430-70*Math.cos(ph),b:-50,ang:PI},front:{x:340+90*Math.sin(ph),y:-440+80*Math.cos(ph),b:50,ang:0}}:sit?{back:{x:-335,y:-250,b:40},front:{x:335,y:-250,b:-40}}:{back:{x:-300,y:-640,b:40,ang:-1.8},front:{x:400,y:-560,b:20,ang:-.3}},eye:sit?{big:1.05,x:Math.sin(t*22),y:Math.cos(t*22)}:{big:1.3,x:run?(Math.sin(t*3.2)>.3?-1:.8):.2,y:run?0:-.4},brow:{y:22,a:sit?0:-.4},mouth:sit?{wavy:true,w:.8}:{o:run?.6+.15*Math.sin(t*20):.85,w:run?.95:.8}},x,y,lerp(-.12,zS,E(t,T3+.04,T3+.34)),sc);
 // Doña Olla detrás con el sartén
 const xo=Math.min(RUN(Math.max(T3,t-.44))-.1,XE-1.15),orun=t>T3+.38&&xo<XE-1.15,po=(xo-X0)*2*PI/.86,duck=E(t,TS+.32,TS+.45)*(1-E(t,TS+.72,TS+.9));if(t>T3+.34)O.set({t,...(orun?{walk:-po,stride:118,up:90,dir:1}:{}),dy:orun?Math.abs(Math.sin(po))*38:0,rot:orun?.1:-.02,sq:duck*.42,anger:1,turn:orun?1:0,fx:orun?74:sit?-34:10,pan:orun?.35+.35*Math.sin(t*13):.1,arms:{back:{x:-280,y:-430+70*Math.cos(po)*orun,b:40},front:{x:270,y:orun?-640:-480,b:40,ang:-PI/2}},eye:orun?{o:1,x:.6}:{big:1.15,x:sit?-1:.8,y:duck?-.9:0},brow:{y:orun?-6:18,a:orun?.6:0},mouth:orun?{teeth:true,o:.35,w:.8}:{o:.35,w:.5}},xo,0,zS-.22,.98);
 // cable: ondea y se tensa
 const cx=x-.42,cy=y+.62,ten=E(t,TS-.3,TS),am=(1-ten)*.16,P=[[X0,.55,.15],[X0+.15,.5*(1-ten)*.2+.7*ten+.02,.7]],n=14;for(let i=1;i<n;i++){const k=i/n,X1=lerp(X0+.15,cx,k),lo=.05+Math.abs(Math.sin(i*1.7-t*9))*am*k*1.6;const vib=ten*Math.sin(k*PI)*Math.sin(t*95)*.05*(run?0:Math.exp(-s*4));P.push([X1,lerp(lo,lerp(.7,cy,k),ten*(back>0?1-out(back*1.6)*.95:1))+vib,zS-.02+Math.sin(i*2.1)*am*.8])}P.push([cx,cy,zS]);setCable(P);
 // puerta que sale volando
 const dv=seg(t,T3,T3+.5);door.visible=dv<1;door.position.set(lerp(-2.07,-1.5,dv),1.08+dv*1.1,lerp(.05,6.8,dv));door.rotation.set(-dv*2.2,dv*1.2,dv*.8);
 wins.forEach(([wx,m])=>m.emissiveIntensity=1.5*E(x,wx-1.2,wx-.6));
 const lamp=[-5,3.4,9.2,15].map(a=>a+.62),nr=[...lamp].sort((a,b)=>Math.abs(a-x)-Math.abs(b-x));pt.color.set('#ffae4e');pt.intensity=17;pt.position.set(nr[0],3.4,1.75);L2.color.set('#ffae4e');L2.intensity=9;L2.position.set(nr[1],3.4,1.9);L3.intensity=0;
 // sirenas al final
 Pa.visible=t>TS-.4;Pa.position.set(XE+lerp(9,.35,out(seg(t,TS+.4,TS+1.05))),0,2.7);const bl=Math.floor(t*9)%2;sr.material.emissiveIntensity=bl?6:.3;sb.material.emissiveIntensity=bl?.3:6;if(t>TS+.2){L3.color.set(bl?'#ff2a3a':'#2a5aff');L3.intensity=30*seg(t,TS+.2,TS+.5);L3.position.set(XE-.6,2.1,3.2)}
 const cx1=x;let c;const kx=RUN(Math.min(t,TS));
 const K1=[-1.9,1.2,5.4,-2.07,1.0,0,56,0],K2=[kx+.9,.75,7.3,kx-.75,1.1,1.2,52,-.05],K3=[kx+1.8,1.3,7.0,kx-.85,1.05,1.2,52,.06];
 c=mixv(K1,K2,E(t,T3+.05,T3+.75));c=mixv(c,K3,E(t,10.1,11.4));
 if(!run){const a=[XE+1.35,.72,4.1,XE+.35,1.05,1.3,48,-.12],b=[XE-1.3,1.05,6.5,XE-1.72,.9,1.3,52,.03];c=mixv(K3,a,E(t,TS,TS+.14));c=mixv(c,b,E(t,TS+.3,TS+.72));const z=E(t,TS+.95,T4+.1);c[2]-=z*1.3;c[0]-=z*.5}
 moon.position.set(c[0]*.9+3,11,-30);go(c,run?.012:(s<.35?.03:land*.07),t);light2(c[0]);
 if(run&&t>T3+.45)g.pre=smear(-34,0,7);if(!run&&s>.3&&s<.7)g.pre=smear(170*(1-Math.abs(back-.5)*1.4),0);
 for(const[bx,tt]of[[x,run?t:TS],[xo,t]])for(let i=0;i<5;i++){const a=Math.floor(tt*9)-i,ts=a/9,uu=(t-ts)/.5;if(ts>T3+.3&&ts<TS){const X1=bx===x?RUN(ts):RUN(Math.max(T3,ts-.44))-.1;if(X1<XE-1.1||bx===x)ov.push(puff(X1-.35,.12+uu*.25,zS+.05,uu,.75))}}
 if(sit){for(let i=0;i<8;i++)ov.push(puff(x+(i-3.5)*.2*(1+(t-TS-.78)*4),.08+hsh(i)*.3*(1+(t-TS-.78)*2),zS+.1,(t-TS-.78)/(.3+.25*hsh(i+9)),.8+hsh(i+4)));ov.push(()=>{for(let i=0;i<4;i++){const a=t*7+i*PI/2,[q,w]=proj(x+Math.cos(a)*.6,1.55+Math.sin(a)*.12,zS+.1);X.save();X.translate(q,w);X.rotate(a);X.beginPath();for(let j=0;j<10;j++){const r=j%2?16:38;X.lineTo(Math.cos(j*PI/5)*r,Math.sin(j*PI/5)*r)}X.closePath();X.fillStyle='#ffd23c';X.fill();X.lineWidth=9;X.lineJoin='round';X.strokeStyle='#17100e';X.stroke();X.restore()}})}
 if(u<.12)g.flash=.45*(1-u/.12);g.bloom=.42;g.vig=.42}
const light2=x=>{sun.position.set(x-4,9,8);sun.target.position.set(x,0,0);sun.target.updateMatrixWorld()};
function cell2(t,f,ov,g){light('celda');Ba.position.set(60,0,0);setCable(null);moon.visible=true;moon.position.set(60.6,4.6,-16);moon.scale.setScalar(.5);const TB=L.c.e-.72; // Bombillo se prende en "inocente"
 const on=t>TB?.75+.25*spring((t-TB)*1.3):0,fl=t>TB&&t<TB+.16&&Math.floor(t*30)%2?.3:1,Li=on*fl;
 const up=E(t,TB+.02,TB+.2),sob=Math.sin(t*7)*(1-up),jp=up?Math.exp(-(t-TB)*4)*Math.abs(Math.sin((t-TB)*11))*110:0,lk=E(t,14.35,14.6);
 M.set({t,led:up>.5?'¿YO?':'¡AY!',ledc:up>.5?'#5dff9a':'#ff6a5a',light:.55+.35*up,dy:jp,sq:.05*(1-up)+.025*sob,head:lerp(.09,-.05,Math.max(lk*.5,up))+.02*sob,rot:0,fy:lerp(18,0,up),arms:up>.5?{back:{x:-360,y:-660,b:-50,ang:-1.8},front:{x:370,y:-650,b:50,ang:-1.3}}:{back:{x:-215,y:-235+sob*6,b:80},front:{x:215,y:-235+sob*6,b:-80}},eye:up>.5?{big:1.25,x:.9}:{o:blink(t,13.7),x:lk*1.0,y:.75*(1-lk)},brow:{y:up>.5?26:6,a:up>.5?-.1:-.5},mouth:up>.5?{o:.5,w:1}:{s:-.9,w:.75}},59.47,0,-2.35,.85);
 // Bombillo llega caminando, apagado
 const b0=13.75,b1=15.35,k=seg(t,b0,b1),x=lerp(62.2,60.39,k),wk=k<1,ph=k*3.4*2*PI,an=E(t,TB-.22,TB)*(1-E(t,TB,TB+.08)),jb=t>TB?Math.exp(-(t-TB)*4.5)*Math.abs(Math.sin((t-TB)*10))*90:0;
 if(t>b0-.05)B.set({t,...(wk?{walk:ph,stride:88,up:52,dir:-1}:{}),light:Li,dy:wk?Math.abs(Math.sin(ph))*13:jb,sq:an*.14,rot:wk?-.04+.03*Math.sin(ph):0,head:wk?.03*Math.sin(ph):-.05,fx:wk?-88:-34,arms:t>TB-.05?{back:{x:-215,y:-560,b:-40,ang:-2.4},front:{x:220,y:-820,b:40,ang:-PI/2,point:true}}:{back:{x:-185+50*Math.sin(ph)*wk,y:-300,b:40},front:{x:185+50*Math.sin(ph)*wk,y:-300,b:-40}},eye:{o:blink(t,14.6),x:-.8,big:t>TB?1.1:0},brow:{y:t>TB?18:4},mouth:t>TB?{o:.5,w:1.1}:{s:.6,smirk:.5}},x,0,-2.3,.86);
 pt.color.set('#ffcf6a');pt.intensity=15*Li;pt.position.set(60.4,1.75,-1.6);L2.color.set('#7fa8ff');L2.intensity=2.6;L2.position.set(59.6,2.2,.9);L3.color.set('#ffb545');L3.intensity=10*Li;L3.position.set(60.2,2.3,1.2);glow.visible=Li>.05;glow.material.color.set('#ffc65a');glow.material.opacity=.75*Li;glow.position.set(60.39,1.42,-2.5);glow.scale.setScalar(3.2);shaft.material.opacity=.14*(1-.6*Li);
 const c=path([[T4,60.9,3.0,3.3,59.8,.9,-1.6,56,.12],[13.7,60.0,1.4,1.4,59.5,.85,-2.3,54,.03],[14.4,59.62,1.1,-.35,59.47,.8,-2.4,60,.02],[15.15,59.88,1.05,-.12,59.88,.98,-2.4,68,-.02],[TB,59.88,1.0,-.14,59.88,1.0,-2.4,69,0],[TB+.25,59.88,.85,-.16,59.88,1.06,-2.4,70,.03],[DUR,59.88,.95,-.1,59.88,1.04,-2.4,70,-.03]],t);go(c,t>TB&&t<TB+.25?.02:0,t);if(t<T4+.14)ov.push(smear(0,90*(1-(t-T4)/.14)));
 if(t>TB)ov.push(()=>{const[a,b]=proj(60.39,1.31,-2.3),r=(t-TB);X.strokeStyle='#ffe27a';X.lineCap='round';for(let i=0;i<16;i++){const q=i/16*2*PI+t*.35,p=330+20*Math.sin(t*9+i*2),e=p+60*spring(r*1.4);X.lineWidth=13;X.beginPath();X.moveTo(a+Math.cos(q)*p,b+Math.sin(q)*p);X.lineTo(a+Math.cos(q)*e,b+Math.sin(q)*e);X.stroke()}});
 if(t>TB&&t<TB+.2)g.flash=.45*(1-(t-TB)/.2);g.bloom=.36+.1*Li;g.vig=.45;g.ao=.75}
// ======== castigos ======== (t=100+u: tres de la mañana; t=200+u: las doce para siempre; el gag cae en u=1)
const cartel=(ov,n,q)=>ov.push(()=>{const s=cl(spring(q),0,1.15);if(s<=0)return;X.save();X.translate(W/2,300);X.scale(s,s);X.rotate(-.03);text('CASTIGO '+n,0,0,140,'#ffd23c',36);X.restore()});
const clock3=box(.62,.62,.06,[1,1,1,1,0,1].map(q=>q?dark:Mx('#fff',{map:cv(256,256,g=>{g.fillStyle='#f6ecd2';g.fillRect(0,0,256,256);g.strokeStyle='#17100e';g.lineWidth=14;g.beginPath();g.arc(128,128,108,0,7);g.stroke();for(let i=0;i<12;i++){g.save();g.translate(128,128);g.rotate(i*PI/6);g.fillStyle='#17100e';g.fillRect(-4,-96,8,16);g.restore()}g.lineWidth=12;g.lineCap='round';g.beginPath();g.moveTo(128,128);g.lineTo(182,128);g.moveTo(128,128);g.lineTo(128,48);g.stroke()})})),.35,2.0,-4.88,I);clock3.visible=false; // la misma pared, a las tres
function tresAM(t,f,ov,g){t-=100;clock3.visible=true;light('cocina');setCable(null);moon.visible=false;const p=Math.floor((t-1)/.3),pi=t>=1&&p<5&&(t-1)%.3<.17,al=t>1,ex=al?1:0;
 hemi.intensity*=al?.8:.34;sun.intensity*=al?.75:.25;hemi.color.lerp(new T.Color(0x6f8cff),al?.1:.6);
 M.set({t,nocap:true,led:t<1?'3:00':pi?'¡PIP!':'3:00',ledc:pi?'#ff6a5a':'#5dff9a',light:pi?1:.25,sq:pi?-.1:.03*Math.sin(t*3),dy:pi?40:0,rot:pi?(p%2?.09:-.09):0,eye:al?{big:pi?1.3:1.1}:{sleep:1},brow:{y:al?20:0},mouth:pi?{o:1,w:1.15}:{s:.4},arms:{back:{x:-335,y:pi?-600:-280,b:40,ang:-2},front:{x:335,y:pi?-600:-280,b:-40,ang:-1}}},...Cm(),.78);
 const x=lerp(-1.3,.12,cl((t+.6)/1.6)),ph=t*7,jmp=al?Math.exp(-(t-1)*1.6)*Math.abs(Math.sin((t-1)*11))*190:0;
 B.set({t,light:al?.9:.06,...(al?{lift:jmp>30?50:0}:{walk:ph,stride:62,up:70,dir:1}),dy:al?jmp:9*Math.abs(Math.sin(ph)),rot:al?.05*Math.sin(t*30):.07,sq:al?0:.05,fx:al?16:52,eye:al?{big:1.4,x:.6}:{o:.8,x:Math.sin(t*5)},brow:{y:al?28:4,a:-.2},mouth:al?{o:.8,w:.9}:{s:.4,smirk:.6},arms:al?{back:{x:-260,y:-720+30*Math.sin(t*31),b:-50,ang:-2},front:{x:260,y:-720+30*Math.sin(t*31+1),b:50,ang:-1.1}}:{back:{x:-150,y:-430+12*Math.sin(ph),b:70,ang:-PI/2},front:{x:190,y:-560,b:-60,ang:-PI/2,point:true}}},x,0,-3.0,.86);
 pt.color.set(pi?'#ff5a3a':'#ffb45a');pt.intensity=pi?26:al?5:1.5;pt.position.set(1.4,1.7,-3.6);L2.color.set('#7fa8ff');L2.intensity=1.6;L2.position.set(-.4,2.2,-1.6);L3.color.set('#ffc65a');L3.intensity=al?7:0;L3.position.set(x,1.4,-2.3);
 go([lerp(.35,.5,cl(t/3)),1.35,lerp(.1,-.35,cl(t/3)),.78,1.12,-4,58,al?.03*Math.sin(t*20):-.03],pi?.03:0,t);cartel(ov,2,t-.05);
 if(al)ov.push(()=>{for(let i=0;i<Math.min(5,p+1);i++){const[a,b]=[[860,1010],[250,470],[840,480],[250,1330],[850,1220]][i],s=cl(spring((t-1-i*.3)*1.6),0,1.2);X.save();X.translate(a,b);X.rotate((i%2?.16:-.16)+.03*Math.sin(t*25+i));X.scale(s,s);text('¡PIP!',0,0,120,'#ff5a4a',32);X.restore()}});g.bloom=.42;g.vig=al?.4:.6}
function eterno(t,f,ov,g){t-=200;clock3.visible=false;light('celda');Ba.position.set(60,0,0);setCable(null);moon.visible=true;moon.position.set(60.6,4.6,-16);moon.scale.setScalar(.5);const on=Math.floor(t*2.6)%2===0,mx=59.75;
 M.set({t,led:on?'12:00':' ',ledc:'#ff6a5a',light:.5,head:.04*Math.sin(t*2),sq:.03*Math.sin(t*2.4),eye:{o:.45,y:.3,x:.3*Math.sin(t*1.5)},brow:{y:4,a:-.45},mouth:{s:-.6,w:.6},arms:{back:{x:-215,y:-235,b:80},front:{x:215,y:-235,b:-80}}},mx,0,-2.35,.95);
 pt.color.set('#ff6a4a');pt.intensity=on?4:1;pt.position.set(mx+.3,1,-1.7);L2.color.set('#7fa8ff');L2.intensity=3.4;L2.position.set(59.4,2.2,.6);L3.intensity=0;glow.visible=false;
 const k=cl(t/3.4);go([lerp(59.7,59.95,k),lerp(.95,1.25,k),lerp(-.35,-.02,E(t,0,3.6)),mx,lerp(.72,.95,k),-2.4,56,.02],0,t);
 ov.push(()=>{const[a,b]=proj(mx,.47,-2.2),[c]=proj(mx+1,.47,-2.2),q=c-a;X.save();X.translate(a-q*.06,b);X.scale(q,q);const gr=.55+.45*E(t,.1,1.3),w=.05*Math.sin(t*2.2);X.lineJoin='round';X.beginPath();X.moveTo(-.25,-.04);X.quadraticCurveTo(0,.05,.25,-.04);X.quadraticCurveTo(.3,.3*gr,.12+w,.52*gr);X.lineTo(.03+w,.66*gr);X.lineTo(-.06+w,.53*gr);X.quadraticCurveTo(-.32,.3*gr,-.25,-.04);X.closePath();X.fillStyle='#efeae0';X.fill();X.lineWidth=.028;X.strokeStyle='#17100e';X.stroke();X.lineWidth=.012;X.strokeStyle='#a9a39a';for(const d of[-.12,-.02,.09]){X.beginPath();X.moveTo(d,.06);X.quadraticCurveTo(d+.03,.25*gr,d*.5+w,.45*gr);X.stroke()}X.restore();
  // telarañas en las esquinas
  for(const s of[-1,1]){X.save();X.translate(s<0?0:W,s<0?430:470);X.scale(s<0?1:-1,1);X.strokeStyle='rgba(235,240,255,.55)';X.lineWidth=4;for(let i=0;i<5;i++){const an=-.1+i*.4;X.beginPath();X.moveTo(0,0);X.lineTo(Math.cos(an)*300,Math.sin(an)*300);X.stroke()}for(const r1 of[90,170,250]){X.beginPath();for(let i=0;i<5;i++){const an=-.1+i*.4;i?X.quadraticCurveTo(Math.cos(an-.2)*r1*.86,Math.sin(an-.2)*r1*.86,Math.cos(an)*r1,Math.sin(an)*r1):X.moveTo(Math.cos(an)*r1,Math.sin(an)*r1)}X.stroke()}X.restore()}});
 cartel(ov,3,t-.05);if(t>1)ov.push(()=>{const s=cl(spring(t-1),0,1.15);X.save();X.translate(W/2,480);X.scale(s,s);X.rotate(.02);text('12:00',0,0,on?158:146,'#ff5a4a',36);X.restore()});g.bloom=.4;g.vig=.6}
const shot=(t,f,cp)=>(fn)=>{ALL.forEach(a=>a.hide());glow.visible=false;const ov=[],g={bloom:.35,vig:.4,dof:0,flash:0,ao:.8};fn(t,f,ov,g);sky.position.copy(cam.position);moon.lookAt(cam.position);return[ov,g,cp]};
window.frame=f=>{const t=WP[f],real=f/FPS,run=(fn,pre,cp)=>{const[ov,g]=shot(t,f)(fn);if(pre)ov.push(pre);return compose(f,real,ov,g,cp)};
 if(t>=200)return run(eterno,null,caps);if(t>=100)return run(tresAM,null,caps);
 if(t<T1)return run(kitchen1,null,caps);
 if(t<T2)return run(cell1,null,caps);
 if(t<T2b){run(cell1,null,[]);const c=document.createElement('canvas');c.width=W;c.height=H;c.getContext('2d').drawImage(X.canvas,0,0);const a=1-E(t,T2,T2b);return run(dive,()=>{X.globalAlpha=a;X.drawImage(c,0,0);X.globalAlpha=1},caps)}
 if(t<T3)return run(dive,null,caps);if(t<T4)return run(chase,null,caps);return run(cell2,null,caps)};
window.ready=true;
