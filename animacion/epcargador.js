// "El Cargador": telenovela sobre una mesa de noche. Planos abiertos.
import {T,S,R,cam,X,W,H,FPS,PI,cv,grime,rnd,mat,mesh,box,cyl,planks,rep,actor,glow,hemi,sun,pt,compose,text,subtitles,blink,look,mixv,proj,hsh,blob} from './motor.js';
import {lerp,cl,ease,spring} from './chars.js';
import {phone,charger,bank,heart} from './chars2.js';
const tr=await(await fetch('epcargador.track.json')).json(),L=tr.L,DUR=tr.dur;window.total=Math.round(DUR*FPS);
const caps=subtitles(tr.words,DUR,L),mo=(w,f)=>({o:tr.mouth[w]?.o[f]||0,w:tr.mouth[w]?.w[f]||.9});
const wd=(k,x,d)=>{const w=tr.words.find(w=>w[3]===k&&w[0].toLowerCase().includes(x));return w?w[1]:L[k].s+d};
const CU=wd('a','cuando',1.6)-.05,BA=wd('c','bater',2.8)-.1,BZ=L.c.e+.12,UN=L.e.e+.95,FIN=L.f.e,MAN=wd('g','mañana',1)-.1;
const P=actor(phone),C=actor(charger),B=actor(bank),ALL=[P,C,B];
const PS=P.set;P.set=(p,x,y,z,k)=>{const q=Math.sin(p.rot||0);if(Math.abs(q)>.25){p.dx=(p.dx||0)-420*q;x+=.84*q}PS(p,x,y,z,k)};
const seg=(t,a,b)=>cl((t-a)/(b-a)),E=(t,a,b)=>ease(seg(t,a,b));
const Mx=(c,o={})=>mat(c,{envMapIntensity:.5,...o}),emi=(c,k=1)=>new T.MeshStandardMaterial({color:c,emissive:c,emissiveIntensity:k});
// ---------- cuarto
const wall=cv(1024,1024,(g,w,h)=>{g.fillStyle='#4a5f9a';g.fillRect(0,0,w,h);for(let i=0;i<16;i++){g.fillStyle=i%2?'#53699f':'#435790';g.fillRect(i*64,0,64,h)}for(let y=0;y<8;y++)for(let x=0;x<8;x++){const a=x*128+64,b=y*128+64+(x%2)*64;g.fillStyle='#e8c98a';g.globalAlpha=.75;for(let k=0;k<4;k++){g.beginPath();g.ellipse(a+Math.cos(k*PI/2)*13,b+Math.sin(k*PI/2)*13,10,7,k*PI/2,0,7);g.fill()}g.globalAlpha=1}grime(g,w,h,70,.06)});
box(14,8,.15,Mx('#fff',{map:rep(wall,2.4,1.4)}),0,2.6,-2.6);
const wood=(a,b)=>Mx('#fff',{map:rep(planks(['#9a5a30','#8d5029','#a56336','#935428'],'#3d1b0c'),a,b),roughness:.35,envMapIntensity:1});
const top=box(7.4,.22,4.2,wood(1.6,.9),0,-.11,-.45);box(7.1,3,.3,wood(1.4,.7),0,-1.8,1.35);for(const s of[-1,1])box(3.3,1.1,.1,wood(.8,.3),s*1.72,-.95,1.54),mesh(new T.SphereGeometry(.13,20,14),mat('#e8b545',{metalness:.9,roughness:.25}),s*1.72,-.95,1.7);
// mantelito tejido
{const m=new T.Mesh(new T.CircleGeometry(1.75,64),Mx('#fff',{transparent:true,map:cv(1024,1024,g=>{g.translate(512,512);g.fillStyle='#f6ead2';for(let i=0;i<24;i++){g.beginPath();g.arc(Math.cos(i/24*2*PI)*440,Math.sin(i/24*2*PI)*440,64,0,7);g.fill()}g.beginPath();g.arc(0,0,445,0,7);g.fill();g.strokeStyle='#c79a72';g.lineWidth=9;for(const r of[430,350,250,140]){g.beginPath();g.arc(0,0,r,0,7);g.stroke()}for(let i=0;i<24;i++){g.save();g.rotate(i/24*2*PI);g.beginPath();g.ellipse(300,0,38,20,0,0,7);g.stroke();g.restore()}})}));m.rotation.x=-PI/2;m.scale.set(1.25,.85,1);m.position.set(0,.008,-.5);m.receiveShadow=true;S.add(m)}
// tomacorriente en la pared
box(.72,1.35,.08,Mx('#f4efe2',{roughness:.3}),.4,2.6,-2.48);for(const y of[2.86,2.24]){for(const s of[-1,1])box(.07,.24,.03,Mx('#2a2630'),  .4+s*.13,y+.05,-2.42,{edge:false});cyl(.05,.05,.03,Mx('#2a2630'),  .4,y-.15,-2.42,{r:[PI/2,0,0],edge:false})}
// ventana con lluvia (izquierda)
const skyT=(d)=>cv(512,640,(g,w,h)=>{const q=g.createLinearGradient(0,0,0,h);d?(q.addColorStop(0,'#6cc4f4'),q.addColorStop(1,'#ffe9b0')):(q.addColorStop(0,'#0c1238'),q.addColorStop(1,'#3b3f86'));g.fillStyle=q;g.fillRect(0,0,w,h);if(d){g.fillStyle='#fff';for(const[x,y]of[[120,150],[350,250]])for(const[a,b,r]of[[0,0,46],[50,8,36],[-46,10,32]]){g.beginPath();g.arc(x+a,y+b,r,0,7);g.fill()}}else{g.fillStyle='#fff3c8';g.beginPath();g.arc(350,150,58,0,7);g.fill();g.fillStyle='rgba(60,66,130,.85)';for(const[a,b,r]of[[300,190,50],[360,205,60],[430,190,46]]){g.beginPath();g.arc(a,b,r,0,7);g.fill()}}g.fillStyle=d?'#7fa85e':'#1a1c48';for(let i=0;i<7;i++)g.fillRect(i*76,h-90-hsh(i)*110,66,300);if(!d){g.fillStyle='#ffd36a';for(let i=0;i<26;i++)if(hsh(i+40)>.4)g.fillRect(12+(i%13)*39,h-90+Math.floor(i/13)*42,12,16)}});
const nT=skyT(0),dT=skyT(1),wm=new T.MeshBasicMaterial({map:nT,toneMapped:false});const wn=new T.Mesh(new T.PlaneGeometry(1.9,2.4),wm);wn.position.set(-1.75,3.0,-2.5);S.add(wn);
for(const[w,h,x,y]of[[2.2,.16,0,1.27],[2.4,.2,0,-1.3],[.16,2.5,-1.02,0],[.16,2.5,1.02,0],[.08,2.4,0,0],[1.95,.08,0,.1]])box(w,h,.16,Mx('#f4efe2'),-1.75+x,3.0+y,-2.44);
for(const s of[-1,1])for(let i=0;i<4;i++)cyl(.13,.16,3.2,Mx('#a8283f',{roughness:.9}),-1.75+s*(1.12+i*.2),2.85,-2.28,{edge:i===3||i===0});cyl(.05,.05,4,mat('#e8b545',{metalness:.9,roughness:.3}),-1.75,4.5,-2.25,{r:[0,0,PI/2]});
// lámpara
const Lx=1.72,Lz=-1.75;cyl(.42,.5,.14,mat('#e8b545',{metalness:.9,roughness:.3}),Lx,.07,Lz);cyl(.07,.07,1.5,mat('#e8b545',{metalness:.9,roughness:.3}),Lx,.85,Lz);const shM=new T.MeshStandardMaterial({color:'#ffdf9a',emissive:'#ffb84a',emissiveIntensity:.9,roughness:.8,side:T.DoubleSide});const pan=mesh(new T.CylinderGeometry(.52,.88,1.05,36,1,true),shM,Lx,2.05,Lz);pan.castShadow=false;
const lamp=new T.PointLight(0xffb45a,0,10,1.4);lamp.position.set(Lx-.2,1.75,Lz+.4);S.add(lamp);
// despertador, libros, vaso y portarretrato
const ck=cv(512,256,()=>{}),ckG=ck.image.getContext('2d');const clockTxt=s=>{ckG.fillStyle='#140d10';ckG.fillRect(0,0,512,256);ckG.fillStyle='#ff5040';ckG.font='900 170px LF';ckG.textAlign='center';ckG.fillText(s,256,190);ck.needsUpdate=true};let ckS='';
box(1.15,.62,.45,[0,0,0,0,1,0].map(q=>q?new T.MeshBasicMaterial({map:ck,toneMapped:false}):Mx('#d6473b',{roughness:.35})),-1.3,.31,-1.85,{r:[0,.15,0]});
['#2f7f86','#e0a93c','#8e3f7a'].forEach((k,i)=>{box(1.25-i*.1,.2,.85,Mx(k),2.75,.1+i*.2,-.2,{r:[0,-.2+i*.13,0]});});
cyl(.3,.25,.85,mat('#bfe4f4',{transparent:true,opacity:.35,roughness:.05}),-3.0,.43,-.35);cyl(.27,.24,.5,mat('#7cc4ea',{transparent:true,opacity:.5,roughness:.05}),-3.0,.27,-.35,{edge:false});
// ---------- luz: noche / recuerdo / mañana
const setL=k=>{const d=k==='dia',r=k==='rosa';wm.map=d?dT:nT;hemi.color.set(d?'#fff2dc':r?'#ff8ac8':'#7d8cf0');hemi.groundColor.set(d?'#b98a6a':r?'#7a1f60':'#3a2350');hemi.intensity=d?1.35:r?1.1:.75;sun.color.set(d?'#ffe2a8':r?'#ff7ab8':'#8ea4ff');sun.intensity=d?4.2:r?1.6:1.5;sun.position.set(-4,6,5);sun.target.position.set(.4,.3,-1);sun.target.updateMatrixWorld();lamp.intensity=d?0:r?6:13;shM.emissiveIntensity=d?.12:.95;S.environmentIntensity=d?.4:.16;glow.visible=!d;glow.position.set(Lx,2.0,Lz+.1);glow.scale.setScalar(4.2);glow.material.color.set(r?'#ff6aa8':'#ffb04a');glow.material.opacity=.45;pt.intensity=0;const s=d?'7:00':r?'1:45':'2:00';if(s!==ckS){ckS=s;clockTxt(s)}};
const rain=(ov,t,k=1)=>ov.push(()=>{const[a,b]=proj(-2.65,4.15,-2.48),[c,d]=proj(-.85,1.85,-2.48);X.beginPath();X.rect(a,b,c-a,d-b);X.clip();X.strokeStyle='rgba(190,215,255,.6)';X.lineWidth=3;for(let i=0;i<42;i++){const x=a+hsh(i)*(c-a),y=b+((hsh(i+9)+t*(1.6+hsh(i+3)))%1.1)*(d-b);X.beginPath();X.moveTo(x,y);X.lineTo(x-6,y+34*k);X.stroke()}});
// tapa la lluvia sobre los actores: se dibuja antes que ellos
const cam2=(t,a,b,k,sh=0)=>{const c=mixv(a,b,k);look(c[0]+.03*Math.sin(t*1.7)+Math.sin(t*61)*sh,c[1]+.02*Math.sin(t*2.3)+Math.sin(t*73)*sh,c[2],c[3],c[4],c[5],c[6],c[7]+.006*Math.sin(t*1.3))};
const lagr=(ov,t,x,y,z,dx,n=6,len=.75)=>ov.push(()=>{const[c]=proj(x+1,y,z),[d]=proj(x,y,z),k=(c-d)*.04;for(const s of[-1,1])for(let i=0;i<n;i++){const u=(t*1.15+i/n+(s>0?.13:0))%1,[a,b]=proj(x+s*(dx+u*.16),y-u*u*len,z);X.beginPath();X.moveTo(a,b-k*1.7);X.quadraticCurveTo(a+k*1.5,b+k*.5,a,b+k);X.quadraticCurveTo(a-k*1.5,b+k*.5,a,b-k*1.7);X.fillStyle='#8fdcff';X.fill();X.lineWidth=k*.4;X.strokeStyle='#17100e';X.stroke()}});
const foco=(ov,x,y,z,r,a)=>ov.push(()=>{const[p,q]=proj(x,y,z),g=X.createRadialGradient(p,q,r*.55,p,q,r);g.addColorStop(0,'rgba(6,4,20,0)');g.addColorStop(1,`rgba(6,4,20,${a})`);X.fillStyle=g;X.fillRect(0,0,W,H)});
const CX=.62,CZ=-.75,PX=-.5,PZ=-.7; // sitios de la pareja
const plugIn=(o={})=>({x:-(CX-PX)*500+186,y:-232,a:PI,sag:40,k:-90,...o}),plugOut=(x,y,a=-PI/2)=>({x,y,a,sag:60,k:-60});
window.frame=f=>{const t=f/FPS,ov=[],pre=[];let g={bloom:.34,vig:.42,dof:0,ao:.8},lab=null;ALL.forEach(a=>a.hide());setL('noche');
 const flash=[CU,BZ,UN].reduce((m,q)=>Math.max(m,t>q&&t<q+.3?(1-(t-q)/.3)*(Math.floor((t-q)*22)%2?.35:.75):0),0);g.flash=flash*.8;
 const mP=mo('C',f),mG=mo('G',f),sb=Math.sin(t*18);
 if(t<CU){ // 100 %: lo ignora
  const k=E(t,0,CU);cam2(t,[.1,1.75,5.3,.05,1.0,-1,46,0],[-.1,1.6,4.9,-.05,.98,-1,46,-.01],k);const ph=t*8.2,x=lerp(-.35,-1.75,seg(t,.1,CU+.3));
  P.set({t,bat:1,walk:ph,stride:86,up:60,dir:-1,dy:16*Math.abs(Math.sin(ph)),rot:-.05,head:.05*Math.sin(ph),fx:-52,eye:{happy:Math.sin(t*3)>.2,o:.8,x:-.8},brow:{y:-14},mouth:{s:1,o:.25,w:.9},arms:{back:{x:-250+40*Math.sin(ph),y:-560,b:-60,ang:-PI/2},front:{x:215-60*Math.sin(ph),y:-300,b:-40}}},x,0,-.6,1);
  C.set({t,sq:.01*Math.sin(t*4),rot:-.04,fx:-52,eye:{big:1.1,x:-.9,o:blink(t,1.1)},brow:{a:-.4,y:-6},mouth:{s:-.5,w:.6},arms:{back:{x:-330,y:-560+26*Math.sin(t*10),b:40,ang:-PI*.7+.25*Math.sin(t*10)},front:{x:170,y:-250,b:-60}},plug:plugOut(300,-120,0)},1.15,0,-.9,1);
  ov.push(()=>{const[a,b]=proj(x,1.95,-.6);const s=cl(spring(t*1.2),0,1.1);X.translate(a,b);X.scale(s,s);text('100%',0,0,92,'#4cd964',24)});
 }else if(t<L.c.s-.12){ // 1 %: vuelve arrastrándose
  const q=t-CU,k=E(t,CU,L.b.e);cam2(t,[-.35,1.35,4.7,-.3,.85,-1,47,.02],[-.05,1.3,4.35,.02,.86,-1,45,0],k,q<.3?.02:0);const cr=(t-CU)*5.2,pull=.5+.5*Math.sin(cr),up=E(t,L.b.e-.55,L.b.e),x=lerp(-1.95,-1.12,cl(k*1.2))*(1-up)+PX*up,stand=lerp(1.02,.0,up);
  P.set({t,bat:.01,low:1,on:.9+.1*(Math.floor(t*7)%2),rot:stand,dx:0,dy:lerp(10,0,up)+8*pull*(1-up),sq:.05*pull,head:-.35*stand,fx:26,eye:{o:lerp(.55,.95,up),x:.8,y:-.2},brow:{a:-.5,y:-6},mouth:{s:-.5,...(mP.o>.1?mP:{wavy:true})},arms:{back:{x:-210+50*pull,y:-250,b:50},front:{x:250+90*pull,y:-520-60*pull,b:-40,ang:-.4}},rose:up>.05&&up<1.01?{x:250+90*pull,y:-560-60*pull,r:.3}:null},x,.02+.16*stand,PZ,1);
  C.set({t,fx:34,head:.03,sq:.008*Math.sin(t*3),eye:{o:.55,x:lerp(.8,-.7,E(t,L.b.s+.9,L.b.s+1.2))},brow:{a:.2,l:-14,y:-2},mouth:{s:-.4,smirk:-.4},arms:{back:{x:-70,y:-300,b:-90,ang:.2},front:{x:70,y:-290,b:90,ang:PI-.2}},over:1,plug:plugOut(330,-60,0)},CX,0,CZ,1);
  ov.push(()=>{const[a,b]=proj(x+.45*(1-up),1.3+.65*up,PZ);const s=cl(spring(q*1.2),0,1.1)*(1+.06*Math.sin(t*12));X.translate(a,b-60);X.scale(s,s);text('1%',0,0,120,'#ff4a3a',30)});
 }else if(t<BA){ // ¡Mentira!
  const q=t-L.c.s,k=E(t,L.c.s,BA);cam2(t,[.2,1.35,4.4,.06,.95,-1,46,.02],[.25,1.4,4.0,.08,.98,-1,46,-.02],k,q<.25&&q>0?.02:0);const tw=spring((q+.05)*1.1);
  P.set({t,bat:.02,low:1,fx:36,dx:-24*tw+3*sb,sq:.04,rot:-.05*tw,eye:{big:1.2,x:.9},brow:{y:-22,a:-.3},mouth:{o:.35,w:.5},arms:{back:{x:-230,y:-300,b:50},front:{x:230,y:-420,b:-50}}},PX,0,PZ,1);
  C.set({t,rot:.03*tw+.02*Math.sin(t*5),dy:40*Math.max(0,Math.sin(cl(q/.3)*PI)),fx:lerp(40,-44,cl(tw)),head:-.05+.03*Math.sin(t*6),eye:{big:1.05,x:-.8,o:blink(t,L.c.s+1.3)},brow:{a:.6,y:-4},mouth:{...mG,s:-.6,k:72},arms:{back:{x:-400,y:-470-10*Math.sin(t*14),b:30,ang:PI,point:true},front:{x:190,y:-480,b:-120,ang:-2.4}},plug:plugIn({x:-(CX-PX)*500+162})},CX,0,CZ,1);
 }else if(t<BZ){ // el recuerdo
  setL('rosa');const q=t-BA;cam2(t,[-.1,1.35,4.3,0,.95,-1,46,-.03],[.1,1.3,3.9,0,.95,-1,46,.03],cl(q/2));const sw=Math.sin(t*3.2);
  P.set({t,bat:.21,rot:.05*sw,head:.05*sw,fx:40,eye:{o:.5,x:.8},brow:{y:-16,r:-14},mouth:{s:1,smirk:.7,k:60},arms:{back:{x:-210,y:-300,b:60},front:{x:330,y:-450,b:-50,ang:0}}},-.42,0,-.75,1);
  B.set({t,rot:.05*sw,head:-.06*sw,fx:-34,eye:{o:.45,x:-.8},brow:{y:-14},arms:{back:{x:-300,y:-560,b:50,ang:-2},front:{x:232,y:-300,b:-40}}},.45,0,-.8,1);
  ov.push(()=>{for(let i=0;i<12;i++){const u=(q*.55+hsh(i))%1;heart(X,hsh(i+4)*W+40*Math.sin(t*2+i),H*.86-u*H*.75,(22+hsh(i+8)*34)*Math.sin(Math.min(1,u*4)*PI/2),i%3?'#ff4a7a':'#ffa0c0');}
   // marco de recuerdo
   X.globalAlpha=1;const e=X.createRadialGradient(W/2,H*.5,H*.3,W/2,H*.5,H*.56);e.addColorStop(0,'rgba(255,225,240,0)');e.addColorStop(1,'rgba(255,225,240,.95)');X.fillStyle=e;X.fillRect(0,0,W,H);const s=cl(spring(q*1.2),0,1.1);X.save();X.translate(W/2,400);X.rotate(-.04);X.scale(s,s);text('ANOCHE…',0,0,130,'#ff4a7a',34);X.restore()});g.vig=0;
 }else if(t<L.e.s-.12){ // de rodillas
  const q=t-L.d.s,k=E(t,BZ,L.e.s),kn=E(t,L.d.s-.12,L.d.s+.08);cam2(t,[-.35,1.3,4.1,-.05,.85,-1,46,-.02],[-.2,1.15,3.7,0,.85,-1,46,.02],k,q>0&&q<.2?.03:0);const v=wd('d','veinte',2);const v2=E(t,v-.1,v+.1);
  P.set({t,bat:.03,low:1,sq:kn*.17+.02*sb,dy:-30*kn,rot:.07+.03*Math.sin(t*9),head:.05*Math.sin(t*9),fx:36,sweat:1,eye:{big:1.2,x:.8,y:-.3},brow:{a:-.55,y:-14},mouth:{...mP,s:-.5,k:72},arms:v2>.5?{back:{x:-235,y:-600,b:-60,ang:-PI/2},front:{x:245,y:-640,b:60,ang:-PI/2}}:{back:{x:40,y:-420+14*sb,b:-120,ang:-.9},front:{x:215,y:-430+14*sb,b:90,ang:-1.6}},over:1},PX,0,PZ,1);
  C.set({t,rot:.05,fx:46,head:-.09,eye:{sleep:0,o:.35,x:.8},brow:{a:.1,y:-14},mouth:{s:-.7,w:.6},arms:{back:{x:-80,y:-300,b:-90,ang:.2},front:{x:80,y:-290,b:90,ang:PI-.2}},over:1,plug:plugIn({x:-(CX-PX)*500+175})},CX,0,CZ,1);
  if(v2>0)ov.push(()=>{const s=cl(spring((t-v)*1.2),0,1.12);X.translate(W*.37,430);X.rotate(-.06);X.scale(s,s);text('¿SOLO 20%?',0,0,100,'#ff4a3a',28)});
 }else if(t<UN+.55){ // "tú me necesitas" y se desconecta en cámara lenta
  const q=t-L.e.s,k=E(t,L.e.s,L.e.e),z=E(t,L.e.e+.1,UN),pu=E(t,UN-.8,UN),go=E(t,UN,UN+.5);cam2(t,mixv([.3,1.4,4.5,.08,.95,-1,46,.01],[.3,1.35,4.0,.1,.98,-1,46,0],k),[.05,1.0,3.9,.05,.75,-1,46,.03],z,t>UN&&t<UN+.2?.03:0);hemi.intensity*=lerp(1,.6,k);
  const nec=wd('e','necesitas',2.4),tn=E(t,nec-.5,nec-.2);
  P.set({t,bat:.03,low:1,sq:.1,fx:38,rot:.03,eye:{big:1.25,x:.8,o:blink(t,L.e.s+1.2)},brow:{a:-.55,y:-16},mouth:{wavy:true,w:.6,o:pu>.3?.5:0},arms:{back:{x:-210,y:-300,b:50},front:{x:lerp(210,330,pu),y:lerp(-330,-300,pu),b:-40,ang:0}}},PX-.05*pu,0,PZ,1);
  const px=lerp(-(CX-PX)*500+172,-250,go);C.set({t,rot:lerp(.04,-.02,tn)+.08*pu,fx:lerp(40,-38,tn),head:lerp(-.09,.02,tn)+.02*sb,sq:.015*sb,eye:{big:1.15,o:.9*blink(t,L.e.s+.7,nec+.5),x:lerp(.8,-.7,tn),y:lerp(-.4,.2,tn)},brow:{a:-.55,y:-14},mouth:{s:-.8,...(mG.o>.1?mG:{wavy:true}),k:66},arms:{back:pu>.02?{x:lerp(-230,px+80,pu),y:lerp(-420,-236-go*90,pu),b:30,ang:PI}:{x:-140,y:-470,b:80,ang:-1.3},front:{x:70+130*tn,y:-300-190*tn,b:90,ang:PI-.2+1.2*tn}},over:1,plug:{...plugIn(),x:px,y:-232-go*150,a:PI+go*.6,sag:lerp(60,-60,pu)+90*go}},CX+.14*pu,0,CZ,1);
  lagr(ov,t,CX+.14*pu+(lerp(40,-38,tn))/500,.98,CZ+.05,.2,6,.8);foco(ov,.1,.85,-.7,1150,.72);
  if(t>UN)ov.push(()=>{const[a,b]=proj(PX+.4,.47,-.6),u=(t-UN)/.55;for(let i=0;i<14;i++){const an=i/14*2*PI,r=40+u*260;X.globalAlpha=1-u;for(const[w,co]of[[20,'#17100e'],[10,i%2?'#ffe27a':'#7fe0ff']]){X.lineWidth=w;X.strokeStyle=co;X.lineCap='round';X.beginPath();X.moveTo(a+Math.cos(an)*r,b+Math.sin(an)*r);X.lineTo(a+Math.cos(an)*(r+70),b+Math.sin(an)*(r+70));X.stroke()}}});
 }else if(t<MAN){ // ¡no me dejes! … se apaga
  const q=t-L.f.s,k=E(t,UN+.55,FIN),of=t>FIN,u=t-FIN,fall=of?Math.pow(cl((u-.3)/.32),2):0,bz=of&&u>.62?Math.exp(-(u-.62)*9):0;cam2(t,mixv([-.25,1.5,4.7,-.05,.9,-1,47,-.02],[-.3,1.35,4.2,-.05,.88,-1,46,.02],k),[-.35,1.55,4.9,-.1,.75,-1,46,0],E(t,FIN,MAN),bz*.05);
  const wx=lerp(CX+.14,2.0,seg(t,UN+.55,FIN+.2)),ph=(wx-CX)*2*PI/.62;
  P.set({t,bat:of?0:.01,low:1,on:of?(u<.12?.5:0):(Math.floor(t*11)%3?1:.45),rot:lerp(.12+.04*sb*(of?0:1),1.5,fall),dy:0,sq:of?0:.03*sb+.05,fx:40,eye:{big:1.3,x:.9},brow:{a:-.55,y:-18},mouth:{...mP,s:-.6,k:78},arms:{back:{x:lerp(-240,-200,fall),y:-560+16*sb*(of?0:1),b:-50,ang:-PI/2},front:{x:380,y:-560+20*sb*(of?0:1),b:-40,ang:-.2}}},PX+.1-.72*fall,.02+.38*fall,PZ,1);
  if(wx<1.98||of)C.set({t,walk:u>.2?null:ph,stride:58,up:40,dir:1,dy:u>.2?0:10*Math.abs(Math.sin(ph)),rot:.06,fx:u>.75?-46:56,head:.1,eye:u>.75?{big:1.15,x:-.95}:{o:.4,x:.8,y:.3},brow:{a:-.5,y:-10},mouth:{s:-.8,w:.6},arms:{back:{x:-190,y:-300,b:60},front:{x:110,y:-470,b:100,ang:-2}},plug:plugOut(-330,-30+8*sb,PI)},wx,0,CZ-.05,1);
  foco(ov,PX+.1+.25*fall,.6-.2*fall,-.7,of?1000:1250,of?.85:.55);
  if(bz>0)for(let i=0;i<8;i++)ov.push(()=>{const v=(u-.62)/.5;if(v<1){const[a,b]=proj(PX+.7+(i-3.5)*.22*(1+v),.08+v*.2,-.55);blob(a,b,18+50*v,'#e9dcf2',.8*(1-v))}});
  if(of&&u>.75)ov.push(()=>{const[a,b]=proj(-1.75,3.0,-2.4);});
 }else{ // mañana vuelven
  setL('dia');const q=t-MAN,k=E(t,MAN,L.h.s),n=t>L.h.s-.15,s=Math.sin(t*3.4),lk=t>L.h.e-.3;cam2(t,[.25,1.45,3.9,.05,.9,-1,45,.02],[.15,1.7,5.2,.2,1.08,-1,47,0],E(t,MAN+.4,L.h.s+1.2));const b=Math.abs(Math.sin(t*4.2))*14;
  P.set({t,bat:1,rot:.09+.03*s,dy:b,head:.06,fx:34,eye:lk?{big:1.25,x:.95,y:-.1}:{happy:1},brow:{y:-14},mouth:lk?{s:-.2,o:.3,w:.4}:{s:1,o:.35,w:.95},arms:{back:{x:-215,y:-300,b:60},front:{x:330,y:-322,b:-40,ang:0}}},-.3,0,-.72,1);
  C.set({t,rot:-.08+.03*s,dy:b,head:-.06,fx:-34,eye:{happy:1},brow:{y:-12},mouth:{s:1,o:.3,w:.9},arms:{back:{x:-290,y:-470,b:60,ang:PI},front:{x:262,y:-262,b:-34}},plug:{...plugIn(),x:-.86*500+190,y:-215}},.56,0,-.78,1);
  if(lk){const e=spring((t-L.h.e+.3)*.9);B.set({t,rot:-.12,fx:-40,eye:{o:.55,x:-.9,r:.08},brow:{y:-16,l:-18},arms:{front:{x:232,y:-300,b:-40},back:{x:-260,y:-620+18*Math.sin(t*16),b:-40,ang:-PI/2}}},lerp(2.9,1.2,cl(e,0,1.05)),0,-1.05,.92)}
  ov.push(()=>{for(let i=0;i<9;i++){const u=(q*.4+hsh(i))%1,[a,c]=proj(.1+(hsh(i+4)-.5)*2.2+.1*Math.sin(t*2+i),1.35+u*1.5,-.7);X.globalAlpha=Math.sin(u*PI);heart(X,a,c,(16+hsh(i+8)*22))}X.globalAlpha=1;
   if(n){const e=cl(spring(t-L.h.s+.1),0,1.12);X.save();X.translate(W/2,330);X.scale(e,e);X.rotate(-.025);text('TERMINAN',0,0,128,'#fff',34);text('CADA 8 DÍAS',0,138,128,'#ffd23c',34);X.restore()}});g.bloom=.4;g.vig=.25;if(q<.25)g.flash=.8*(1-q/.25);
 }
 if(!(t>=BA&&t<BZ)&&t<MAN){const r=[];rain(r,t);g.pre=()=>r.forEach(o=>{X.save();o();X.restore()})}
 return compose(f,t,ov,g,caps)};
window.ready=true;
