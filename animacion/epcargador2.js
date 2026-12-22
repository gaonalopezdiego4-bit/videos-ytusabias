// "El Cargador", versión 2: cuatro lugares, persecuciones y doble traición. Ver epcargador.js para la primera.
import {T,S,R,cam,X,W,H,FPS,PI,cv,grime,rnd,mat,mesh as mesh0,box as box0,cyl as cyl0,planks,rep,actor,glow,hemi,sun,pt,compose,text,subtitles,blink,look,mixv,proj,hsh,blob} from './motor.js';
import {lerp,cl,ease,spring} from './chars.js';
import {phone,charger,bank,tablet,heart} from './chars2.js';
const tr=await(await fetch('epcargador2.track.json')).json(),L=tr.L,DUR=tr.dur;window.total=Math.round(DUR*FPS);
const caps=subtitles(tr.words,DUR,L),mo=(w,f)=>({o:tr.mouth[w]?.o[f]||0,w:tr.mouth[w]?.w[f]||.9});
const wd=(k,x,d)=>{const w=tr.words.find(w=>w[3]===k&&w[0].toLowerCase().includes(x));return w?w[1]:L[k].s+d};
const P=actor(phone),C=actor(charger),B=actor(bank),D=actor(tablet),ALL=[P,C,B,D];
const seg=(t,a,b)=>cl((t-a)/(b-a)),E=(t,a,b)=>ease(seg(t,a,b));
// gira alrededor del centro del cuerpo sin salirse de su lienzo; y = altura de los pies si estuviera de pie
for(const a of ALL){const st=a.set;a.set=(p,x,y,z,k)=>{const r=p.rot||0;if(Math.abs(Math.sin(r))>.25||p.spin){const h=470;p.dx=(p.dx||0)-h*Math.sin(r);if(p.spin)p.dy=(p.dy||0)+h*(1-Math.cos(r));else x+=2*h*Math.sin(r)/1000}st(p,x,y,z,k)}}
const Mx=(c,o={})=>mat(c,{envMapIntensity:.5,...o}),emi=(c,k=1)=>new T.MeshStandardMaterial({color:c,emissive:c,emissiveIntensity:k});
const add=(c,a)=>new T.MeshBasicMaterial({color:c,transparent:true,opacity:a,blending:T.AdditiveBlending,depthWrite:false,side:T.DoubleSide,toneMapped:false});
const grp=(x=0)=>{const g=new T.Group();g.position.set(x,0,0);S.add(g);return g};
const Me=grp(),Sa=grp(40),Di=grp(90);let G0=Me;
const box=(w,h,d,m,x,y,z,o={})=>box0(w,h,d,m,x,y,z,{p:G0,...o}),cyl=(a,b,h,m,x,y,z,o={})=>cyl0(a,b,h,m,x,y,z,{p:G0,...o}),mesh=(g,m,x,y,z,o={})=>mesh0(g,m,x,y,z,{p:G0,...o});
// ---------- cuarto
const wall=cv(1024,1024,(g,w,h)=>{g.fillStyle='#4a5f9a';g.fillRect(0,0,w,h);for(let i=0;i<16;i++){g.fillStyle=i%2?'#53699f':'#435790';g.fillRect(i*64,0,64,h)}for(let y=0;y<8;y++)for(let x=0;x<8;x++){const a=x*128+64,b=y*128+64+(x%2)*64;g.fillStyle='#e8c98a';g.globalAlpha=.75;for(let k=0;k<4;k++){g.beginPath();g.ellipse(a+Math.cos(k*PI/2)*13,b+Math.sin(k*PI/2)*13,10,7,k*PI/2,0,7);g.fill()}g.globalAlpha=1}grime(g,w,h,70,.06)});
box(14,8,.15,Mx('#fff',{map:rep(wall,2.4,1.4)}),0,2.6,-2.6);
const wood=(a,b)=>Mx('#fff',{map:rep(planks(['#9a5a30','#8d5029','#a56336','#935428'],'#3d1b0c'),a,b),roughness:.35,envMapIntensity:1});
const top=box(7.4,.22,4.2,wood(1.6,.9),0,-.11,-.45);box(7.1,3,.3,wood(1.4,.7),0,-1.8,1.35);for(const s of[-1,1])box(3.3,1.1,.1,wood(.8,.3),s*1.72,-.95,1.54),mesh(new T.SphereGeometry(.13,20,14),mat('#e8b545',{metalness:.9,roughness:.25}),s*1.72,-.95,1.7);
// mantelito tejido
{const m=new T.Mesh(new T.CircleGeometry(1.75,64),Mx('#fff',{transparent:true,map:cv(1024,1024,g=>{g.translate(512,512);g.fillStyle='#f6ead2';for(let i=0;i<24;i++){g.beginPath();g.arc(Math.cos(i/24*2*PI)*440,Math.sin(i/24*2*PI)*440,64,0,7);g.fill()}g.beginPath();g.arc(0,0,445,0,7);g.fill();g.strokeStyle='#c79a72';g.lineWidth=9;for(const r of[430,350,250,140]){g.beginPath();g.arc(0,0,r,0,7);g.stroke()}for(let i=0;i<24;i++){g.save();g.rotate(i/24*2*PI);g.beginPath();g.ellipse(300,0,38,20,0,0,7);g.stroke();g.restore()}})}));m.rotation.x=-PI/2;m.scale.set(1.25,.85,1);m.position.set(0,.008,-.5);m.receiveShadow=true;Me.add(m)}
// tomacorriente en la pared
box(.72,1.35,.08,Mx('#f4efe2',{roughness:.3}),.4,2.6,-2.48);for(const y of[2.86,2.24]){for(const s of[-1,1])box(.07,.24,.03,Mx('#2a2630'),  .4+s*.13,y+.05,-2.42,{edge:false});cyl(.05,.05,.03,Mx('#2a2630'),  .4,y-.15,-2.42,{r:[PI/2,0,0],edge:false})}
// ventana con lluvia (izquierda)
const skyT=(d)=>cv(512,640,(g,w,h)=>{const q=g.createLinearGradient(0,0,0,h);d?(q.addColorStop(0,'#6cc4f4'),q.addColorStop(1,'#ffe9b0')):(q.addColorStop(0,'#0c1238'),q.addColorStop(1,'#3b3f86'));g.fillStyle=q;g.fillRect(0,0,w,h);if(d){g.fillStyle='#fff';for(const[x,y]of[[120,150],[350,250]])for(const[a,b,r]of[[0,0,46],[50,8,36],[-46,10,32]]){g.beginPath();g.arc(x+a,y+b,r,0,7);g.fill()}}else{g.fillStyle='#fff3c8';g.beginPath();g.arc(350,150,58,0,7);g.fill();g.fillStyle='rgba(60,66,130,.85)';for(const[a,b,r]of[[300,190,50],[360,205,60],[430,190,46]]){g.beginPath();g.arc(a,b,r,0,7);g.fill()}}g.fillStyle=d?'#7fa85e':'#1a1c48';for(let i=0;i<7;i++)g.fillRect(i*76,h-90-hsh(i)*110,66,300);if(!d){g.fillStyle='#ffd36a';for(let i=0;i<26;i++)if(hsh(i+40)>.4)g.fillRect(12+(i%13)*39,h-90+Math.floor(i/13)*42,12,16)}});
const nT=skyT(0),dT=skyT(1),wm=new T.MeshBasicMaterial({map:nT,toneMapped:false});const wn=new T.Mesh(new T.PlaneGeometry(1.9,2.4),wm);wn.position.set(-1.75,3.0,-2.5);Me.add(wn);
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
const out=x=>1-Math.pow(1-cl(x),3);

// ---------- sala gigante vista desde el piso  (x 40)  mesa de noche en x 47, tapa a 4.6
G0=Sa;box(34,.2,16,Mx('#fff',{map:rep(planks(['#b5733f','#a86837','#c07d47','#ad6d3b'],'#4a230f'),5,2.4),roughness:.4}),2,-.1,-2);
const wall2=cv(1024,1024,(g,w,h)=>{g.fillStyle='#2f8b86';g.fillRect(0,0,w,h);for(let y=0;y<8;y++)for(let x=0;x<8;x++){g.save();g.translate(x*128+64,y*128+64+(x%2)*64);g.rotate(PI/4);g.fillStyle=(x+y)%2?'#3b9c95':'#277872';g.fillRect(-40,-40,80,80);g.strokeStyle='#e8c98a';g.lineWidth=4;g.strokeRect(-26,-26,52,52);g.restore()}grime(g,w,h,60,.06)});
box(34,16,.2,Mx('#fff',{map:rep(wall2,5,2.4)}),2,8,-6);box(34,.9,.25,Mx('#f4efe2'),2,.45,-5.85);
// sofá
const sf=Mx('#d9582f',{roughness:.95}),sfd=Mx('#c14a26',{roughness:.95});box(8.4,1.2,3.6,sfd,0,1.15,-3.6);for(const s of[-1,1]){box(3.9,.7,3.5,sf,s*2,2.0,-3.5);box(3.9,2.8,.9,sf,s*2,3.6,-5);cyl(.62,.62,3.7,sf,s*4.3,2.9,-3.5,{r:[PI/2,0,0]});box(1.2,2.4,3.6,sfd,s*4.3,1.7,-3.55);cyl(.16,.1,.6,Mx('#4a230f'),s*3.9,.3,-2.2)}
box(1.7,1.5,.55,Mx('#f2c14e',{roughness:.95}),-2.6,3.0,-4.2,{r:[-.25,.2,.3]});box(1.6,1.4,.5,Mx('#2f7f86',{roughness:.95}),2.7,3.0,-4.2,{r:[-.25,-.2,-.25]});
// cosas perdidas en el piso
const lint=mesh(new T.IcosahedronGeometry(.42,1),Mx('#9a93a8',{roughness:1}),0,.4,-1.6);
const coin=cyl(.36,.36,.07,mat('#e8b545',{metalness:.9,roughness:.3}),2.4,.36,-1.9,{r:[PI/2-.15,0,.3]});box(2.6,.16,.16,Mx('#f2b632'),4.4,.09,-.1,{r:[0,.35,0]});for(const[x,z,s]of[[.9,-.1,.16],[1.4,-1.9,.12],[3.4,.35,.2],[5.2,-1.8,.17],[3.0,-1.75,.1]])mesh(new T.DodecahedronGeometry(s,0),Mx('#c98a3e'),x,s*.7,z);
const sock=mesh(new T.CapsuleGeometry(.34,1.3,8,18),Mx('#f4efe2',{roughness:1}),5.0,.33,-3.2,{r:[0,.5,PI/2]});box(4.2,3.4,.14,[1,1,1,1,0,1].map(q=>q?Mx('#7a4426'):Mx('#fff',{map:cv(512,420,(g,w,h)=>{g.fillStyle='#ffd98a';g.fillRect(0,0,w,h);g.fillStyle='#ef7f4a';g.beginPath();g.arc(256,230,90,0,7);g.fill();g.fillStyle='#3a6ea5';g.fillRect(0,230,w,200);g.fillStyle='#2b4f7c';g.beginPath();g.moveTo(0,260);g.lineTo(150,130);g.lineTo(300,260);g.closePath();g.fill()})})),0,8,-5.85);
// mesa de noche por fuera
const nw=Mx('#fff',{map:rep(planks(['#9a5a30','#8d5029','#a56336','#935428'],'#3d1b0c'),.8,1),roughness:.4});box(4.2,4.0,2.6,nw,7.4,2.5,-3.7);box(4.7,.24,3.0,nw,7.4,4.6,-3.65);for(const s of[-1,1])box(.3,.6,.3,nw,7.4+s*1.8,.3,-2.7);for(const y of[1.6,3.3]){box(3.6,1.4,.12,Mx('#a86a3a'),7.4,y,-2.36);mesh(new T.SphereGeometry(.17,20,14),mat('#e8b545',{metalness:.9,roughness:.25}),7.4,y,-2.15)}
const rope=cyl(.055,.055,4.7,Mx('#f6f4ee',{roughness:.4}),6.1,2.5,-2.02),plugG=grp(0);S.remove(plugG);Sa.add(plugG);{const o={p:plugG};box0(.2,.26,.12,Mx('#f6f4ee'),0,.13,0,o);box0(.12,.14,.07,mat('#c9ced8',{metalness:.8,roughness:.3}),0,-.07,0,o);cyl0(.05,.05,7,Mx('#f6f4ee'),0,3.76,0,o)}
// ---------- discoteca (x 90)
G0=Di;const tl=[];for(let x=0;x<8;x++)for(let z=0;z<6;z++){const m=emi('#ff4a9a',.6);tl.push([m,x,z]);box(.98,.12,.98,m,x-3.5,-.06,z-3.6,{cast:false,thin:1})}
box(16,9,.2,Mx('#2a1450'),0,4,-5);for(let i=0;i<9;i++)box(.5,7,.3,Mx(i%2?'#3d1d70':'#34185f'),-4.4+i*1.1,3.4,-4.85);
for(const s of[-1,1]){box(1.3,2.7,1,Mx('#1c1626'),s*2.05,1.35,-4,{});for(const[y,r]of[[.75,.45],[1.8,.34],[2.4,.17]]){cyl(r,r,.1,Mx('#4a4262'),s*2.05,y,-3.48,{r:[PI/2,0,0]});cyl(r*.45,r*.45,.14,emi('#5fe0ff',.8),s*2.05,y,-3.46,{r:[PI/2,0,0]})}}
const ball=mesh(new T.SphereGeometry(.55,18,12),mat('#e8ecff',{metalness:.95,roughness:.18,flatShading:true,emissive:'#8a7ab8',emissiveIntensity:.35}),0,3.35,-2.6,{ang:8,thin:1});cyl(.02,.02,2,Mx('#17100e'),0,4.8,-2.6,{edge:false});
const beams=['#ff4aa8','#4ae0ff','#ffd23c','#8a5aff'].map((k,i)=>{const g=new T.ConeGeometry(.75,6,24,1,true);g.translate(0,-3,0);const m=new T.Mesh(g,add(k,.2));m.position.set(-2.4+i*1.6,5.2,-3.1);Di.add(m);return m});
const neon=new T.Mesh(new T.PlaneGeometry(2.9,1.0),new T.MeshBasicMaterial({transparent:true,toneMapped:false,map:cv(870,300,g=>{g.font='900 190px LF';g.textAlign='center';g.lineJoin='round';g.shadowColor='#ff3a9a';g.shadowBlur=36;g.lineWidth=20;g.strokeStyle='#ff3a9a';g.strokeText('VOLTIO',435,215);g.shadowBlur=0;g.fillStyle='#ffe9f4';g.fillText('VOLTIO',435,215)})}));neon.position.set(0,2.35,-4.6);Di.add(neon);
const dl=new T.PointLight(0xff5ab0,0,14,1.3);dl.position.set(90,3.4,.6);S.add(dl);
// ---------- luz por lugar
const setL=k=>{const d=k==='dia',sa=k==='sala',di=k==='disco';Me.visible=!sa&&!di;Sa.visible=sa;Di.visible=di;wm.map=d?dT:nT;S.environmentIntensity=d?.4:di?.25:.16;hemi.color.set(d?'#fff2dc':di?'#b06aff':sa?'#8fa0ff':'#7d8cf0');hemi.groundColor.set(d?'#b98a6a':di?'#ff4aa0':sa?'#5a3048':'#3a2350');hemi.intensity=d?1.35:di?1.1:sa?1.0:.8;
 sun.color.set(d?'#ffe2a8':di?'#ff9ad8':sa?'#ffcf96':'#8ea4ff');sun.intensity=d?4.2:di?1.4:sa?2.6:1.5;const o=sa?cam.position.x:di?90:0;sun.position.set(o-4,8,6);sun.target.position.set(o+.4,.3,-1.5);sun.target.updateMatrixWorld();lamp.intensity=d||sa||di?0:13;shM.emissiveIntensity=d?.12:.95;glow.visible=!d&&!sa&&!di;glow.position.set(Lx,2.0,Lz+.1);glow.scale.setScalar(4.2);glow.material.color.set('#ffb04a');glow.material.opacity=.45;dl.intensity=di?22:0;pt.intensity=0;const s=d?'7:00':'2:00';if(s!==ckS){ckS=s;clockTxt(s)}};
const rain=t=>{X.save();const[a,b]=proj(-2.65,4.15,-2.48),[c,d]=proj(-.85,1.85,-2.48);X.beginPath();X.rect(a,b,c-a,d-b);X.clip();X.strokeStyle='rgba(190,215,255,.6)';X.lineWidth=3;for(let i=0;i<42;i++){const x=a+hsh(i)*(c-a),y=b+((hsh(i+9)+t*(1.6+hsh(i+3)))%1.1)*(d-b);X.beginPath();X.moveTo(x,y);X.lineTo(x-6,y+34);X.stroke()}X.restore()};
// ---------- cámara y efectos
const shot=(t,a,b,k,sh=0)=>{const c=mixv(a,b,k);look(c[0]+.05*Math.sin(t*2.1)+Math.sin(t*61)*sh,c[1]+.035*Math.sin(t*2.9)+Math.sin(t*73)*sh,c[2],c[3]+.03*Math.sin(t*1.7+1),c[4]+.02*Math.sin(t*2.3),c[5],c[6]||46,(c[7]||0)+.01*Math.sin(t*1.9))};
const lagr=(ov,t,x,y,z,dx,n=6,len=.75)=>ov.push(()=>{const[c]=proj(x+1,y,z),[d]=proj(x,y,z),k=(c-d)*.04;for(const s of[-1,1])for(let i=0;i<n;i++){const u=(t*1.3+i/n+(s>0?.13:0))%1,[a,b]=proj(x+s*(dx+u*.3),y+.12*u-u*u*len,z);X.beginPath();X.moveTo(a,b-k*1.7);X.quadraticCurveTo(a+k*1.5,b+k*.5,a,b+k);X.quadraticCurveTo(a-k*1.5,b+k*.5,a,b-k*1.7);X.fillStyle='#8fdcff';X.fill();X.lineWidth=k*.4;X.strokeStyle='#17100e';X.stroke()}});
const pop=(ov,t,s0,s,x,y,z,col,r=0,e=9)=>{if(t<s0||t>e+s0)return;ov.push(()=>{const k=cl(spring((t-s0)*1.3),0,1.14);X.translate(x,y);X.rotate(r+.015*Math.sin(t*9));X.scale(k,k);text(s,0,0,z,col,z*.27)})};
const dust=(ov,t,t0,x,y,z,n=9,s=1,k='#f0e0cc')=>{const u=(t-t0)/.55;if(u<0||u>1)return;ov.push(()=>{for(let i=0;i<n;i++){const an=PI*i/(n-1),[a,b]=proj(x+Math.cos(an)*(.25+u*.9)*s,y+Math.sin(an)*(.05+u*.4)*s,z);blob(a,b,(22+58*u)*s,k,.85*(1-u))}})};
const lines=(ov,dir,t,a=.55)=>ov.push(()=>{X.strokeStyle='#fff';X.lineCap='round';for(let i=0;i<16;i++){const y=260+hsh(i)*1500,u=(hsh(i+7)+t*(3+2*hsh(i+3)))%1,x=dir>0?W*(1.25-1.5*u):W*(-.25+1.5*u);X.globalAlpha=a*(.4+.6*hsh(i+2));X.lineWidth=5+7*hsh(i+5);X.beginPath();X.moveTo(x,y);X.lineTo(x+dir*(130+160*hsh(i+1)),y);X.stroke()}X.globalAlpha=1});
const smear=(dx,dy,n=8)=>()=>{const c=document.createElement('canvas');c.width=W;c.height=H;c.getContext('2d').drawImage(X.canvas,0,0);for(let i=1;i<=n;i++){X.globalAlpha=1/(i+1);const u=i/n-.5;X.drawImage(c,dx*u,dy*u)}X.globalAlpha=1};
const sparks=(ov,t,t0,x,y,z)=>{const u=(t-t0)/.5;if(u<0||u>1)return;ov.push(()=>{const[a,b]=proj(x,y,z);X.lineCap='round';for(let i=0;i<16;i++){const an=i/16*2*PI+.2,r=50+u*(260+90*(i%2));X.globalAlpha=1-u;for(const[w,co]of[[22,'#17100e'],[11,i%2?'#ffe27a':'#7fe0ff']]){X.lineWidth=w;X.strokeStyle=co;X.beginPath();X.moveTo(a+Math.cos(an)*r,b+Math.sin(an)*r);X.lineTo(a+Math.cos(an)*(r+80),b+Math.sin(an)*(r+80));X.stroke()}}X.globalAlpha=1})};
const hearts=(ov,t,x,y,n=9,q=1)=>ov.push(()=>{for(let i=0;i<n;i++){const u=(t*.45+hsh(i))%1,[a,c]=proj(x+(hsh(i+4)-.5)*2.2+.12*Math.sin(t*2+i),y+u*1.5,-.7);X.globalAlpha=Math.sin(u*PI)*q;heart(X,a,c,18+hsh(i+8)*24)}X.globalAlpha=1});
const run=(t,v=11,st=95)=>({walk:t*v,stride:st,up:75});
// ---------- tiempos
const MI=wd('a','mi',1.3)-.1,CU=wd('a','cuando',2)-.05,TR=lerp(CU,L.a.e,.55),TE=wd('b','te',1.4)-.05,SU=wd('e','te',1)-.05,VE=wd('e','veinte',2)-.05,NO=wd('f','no',1.6)-.05,TU=L.g.s+(wd('g','tú',2)>L.g.s+1?wd('g','tú',2)-L.g.s:1.9)-.08,NE=wd('g','necesitas',2.3)+.55,UN=L.g.e+.12,OFF=L.h.e,DAY=L.i.e+.12,CH=wd('j','chao',1)-.05,TQ=wd('m','termina',1.2)-.1,PE=L.m.e+.02;
const g2=tr.words.filter(w=>w[3]==='g'&&/^tú$/i.test(w[0]));const TU2=g2.length>1?g2[1][1]-.1:TU;
window.cuts={MI,CU,TR,TE,SU,VE,NO,TU2,NE,UN,OFF,DAY,CH,TQ,PE};
const CX=.62,PX=-.5,PZ=-.7,plugIn=(o={})=>({x:-(CX-PX)*500+186,y:-232,a:PI,sag:40,k:-90,...o}),plugOut=(x,y,a=-PI/2)=>({x,y,a,sag:60,k:-60});
window.frame=f=>{const t=f/FPS,ov=[];let g={bloom:.34,vig:.4,dof:0,ao:.8};ALL.forEach(a=>a.hide());const mP=mo('C',f),mG=mo('G',f),mT=mo('T',f),sb=Math.sin(t*18),any=(m,o)=>m.o>.08?m:o;let night=false;
 if(t<CU){ // sofá: feliz, se descarga de golpe y se cae
  plugG.visible=rope.visible=false;const k=E(t,0,MI),fa=seg(t,MI,CU),bat=t<.35?1:Math.max(.01,1-seg(t,.35,1.05)*.99),sc=E(t,.95,1.15);
  if(t<MI)shot(t,[38.9,4.6,4.4,39.9,3.35,-2],[40.3,3.6,2.9,40.1,3.3,-2],k,sc*.02);else shot(t,[40.9,3.4,3.2,40.4,3.0,-1.6,48,.05],[41.2,1.3,3.7,41,.75,-1.5,48,-.06],Math.pow(fa,1.6),fa>.86?.06:0);
  setL('sala');const y=2.42+1.1*Math.sin(Math.min(1,fa*1.25)*PI)*.8*(fa<.8?1:0);const yy=fa<=0?2.36:Math.max(-.1,2.36+3.1*fa-5.6*fa*fa);
  if(t<MI)P.set({t,bat,low:bat<.2,dy:t<.95?18*Math.abs(Math.sin(t*12)):60*Math.sin(seg(t,.95,1.2)*PI),rot:t<.95?.1*Math.sin(t*12):-.05+.03*sb,fx:-10,eye:t<.6?{happy:1}:{big:1.1+.35*sc,o:1,y:-.9*(1-sc)},brow:{y:-10-20*sc,a:-.4*sc},mouth:t<.6?{s:1,o:.4,w:.9}:{o:.3+.6*sc,w:.6,s:-.3},arms:{back:{x:-250,y:-560-60*Math.sin(t*12)*(1-sc)-60*sc,b:-50,ang:-PI/2},front:{x:270,y:-560+60*Math.sin(t*12)*(1-sc)-60*sc,b:50,ang:-PI/2}}},40.05,2.36,-2.1,1);
  else P.set({t,spin:1,bat:.01,low:1,rot:fa*(2*PI+1.45),eye:{big:1.3},brow:{y:-20,a:-.5},mouth:{o:.95,w:.8},arms:{back:{x:-270,y:-640+40*sb,b:-40,ang:-PI/2},front:{x:270,y:-640-40*sb,b:40,ang:-PI/2}}},40.1+1.1*fa,yy,-2.1+.75*fa,1);
  ov.push(()=>{if(t>=MI)return;const[a,b]=proj(40.05,4.45,-2.1);X.translate(a,b);const s=1+.25*(1-seg(t,1.0,1.25))*(t>1?1:0);X.scale(s,s);text(Math.round(bat*100)+'%',0,0,128,bat>.5?'#4cd964':bat>.2?'#ffd23c':'#ff4a3a',34)});if(t>=MI&&fa<.85)ov.push(smear(0,70));dust(ov,t,CU-.12,41.2,.05,-1.3,9,1.2);
 }else if(t<L.b.s-.1){
  if(t<TR){ // desierto
   const k=seg(t,CU,TR),x=lerp(41.3,44.0,k),pu=.5+.5*Math.sin((t-CU)*13);shot(t,[x-.6,.95,3.1,x+.2,.95,-1.3,50,.04],[x-.3,1.25,3.3,x+.45,.95,-1.3,50,-.03],k);setL('sala');lint.position.set(4.2-4.2*k,.42+.3*Math.abs(Math.sin(k*9)),-2.3);lint.rotation.z=9*k;
   P.set({t,bat:.01,low:1,on:.85+.15*(Math.floor(t*9)%2),rot:1.08+.07*Math.sin(t*13),sq:.07*pu,head:-.3-.08*pu,fx:20,sweat:1,eye:{o:.6,x:.8,y:-.3},brow:{a:-.5,y:-6},mouth:{o:.5+.2*pu,w:.6,s:-.5},arms:{back:{x:-150-90*pu,y:-700+160*pu,b:50,ang:-1.2},front:{x:240,y:-560-190*pu,b:-40,ang:-.6}}},x-.5,.12,-1.3,1);dust(ov,t,CU-.12,41.3,.05,-1.3,9,1.2);for(let i=0;i<5;i++)dust(ov,t,CU+i*.24,x-1.05,.05,-1.25,5,.45);
   g.pre=()=>{const[a,b]=proj(x+1.2,4.2,-5.7);const q=X.createRadialGradient(a,b,10,a,b,620);q.addColorStop(0,'rgba(255,236,150,.95)');q.addColorStop(.16,'rgba(255,214,110,.75)');q.addColorStop(1,'rgba(255,170,70,0)');X.fillStyle=q;X.fillRect(0,0,W,H)};
  }else{ // trepa por el cable
   const k=seg(t,TR,L.b.s-.1),y=.5+3.2*k+.12*Math.sin(t*15);shot(t,[45.1,y+.6,2.4,46.1,y+.85,-2,48,-.08],[47,y+1.2,2.5,46.2,y+.8,-2,48,.08],k);setL('sala');plugG.visible=false;const q=Math.sin(t*15);
   P.set({t,bat:.01,low:1,rot:.12*q,fy:-8,sweat:1,eye:{o:.8,y:-1,big:1.1},brow:{a:-.4,y:-10},mouth:{o:.35,w:.7,teeth:1,k:60},lift:60+50*q,liftR:60-50*q,arms:{back:{x:-20,y:-900-90*q,b:-90,ang:-PI/2},front:{x:20,y:-900+90*q,b:90,ang:-PI/2}},over:1},46.1,y,-1.85,1)}
  pop(ov,t,CU+.05,'1%',W*.5,400,190,'#ff4a3a',-.05,TR-CU-.05);plugG.visible=false;rope.visible=true;
 }else if(t<L.c.s-.05){ // mi amor / te extrañé
  night=true;const k=E(t,L.b.s-.1,TE);
  if(t<TE){shot(t,[-1.7,1.5,4.6,-1.1,.95,-1,47,.05],[.3,1.4,4.6,.05,.95,-1,47,-.02],k);setL('noche');const u=out(seg(t,L.b.s-.1,TE-.25)),x=lerp(-2.6,PX,u);
   P.set({t,bat:.01,low:1,rot:lerp(.5,-.12,u)+.03*sb,dy:120*Math.sin(cl(u*1.6)*PI)*(1-u),sq:.16*u,fx:30,sweat:1,eye:{big:1.1,x:.8,y:-.3},brow:{a:-.55,y:-10},mouth:any(mP,{s:.5}),arms:{back:{x:-220,y:-560+14*sb,b:-50,ang:-PI/2},front:{x:320,y:-520,b:-50,ang:-.4}},rose:{x:320,y:-560,r:.3}},x,0,PZ,1);if(u<.98)dust(ov,t,L.b.s+.15,x-.4,.05,PZ,6,.7);
   C.set({t,rot:.04,fx:44*lerp(1,-1,E(t,L.b.s+.35,L.b.s+.6)),eye:{big:1.1,x:-.7,o:blink(t,L.b.s+.9)},brow:{l:-16,a:.3},mouth:{s:-.5,w:.6},arms:{back:{x:-70,y:-300,b:-90,ang:.2},front:{x:70,y:-290,b:90,ang:PI-.2}},over:1,plug:plugOut(330,-60+12*sb,0)},CX+.1,0,-.75,1)}
  else{const q=E(t,TE,L.c.s);shot(t,[2.0,1.7,4.0,.08,.95,-1,47,.06],[1.3,1.3,4.1,.1,.95,-1,47,-.03],q);setL('noche');const h=Math.abs(Math.sin(t*9))*40;
   P.set({t,bat:.01,low:1,dy:h,rot:.12+.06*Math.sin(t*9),fx:36,eye:{o:.9,x:.8,happy:0,big:1.1},brow:{a:-.5,y:-14},mouth:any(mP,{s:.9,o:.2}),arms:{back:{x:-260,y:-500,b:-40,ang:PI},front:{x:330,y:-560,b:-50,ang:-.4}},rose:{x:330,y:-600,r:.35}},lerp(PX,PX+.1,q),0,PZ,1);
   C.set({t,rot:.08,fx:-30,head:-.05,eye:{o:.6,x:-.8},brow:{a:.35,l:-18},mouth:{s:-.6,w:.5},arms:{back:{x:-90,y:-300,b:-90,ang:.2},front:{x:240,y:-300+20*Math.sin(t*10),b:-60}},plug:plugOut(330,-60+20*sb,0)},CX+.12,0,-.75,1)}
 }else if(t<L.d.s-.04){ // lo huele, dándole la vuelta
  night=true;const k=seg(t,L.c.s-.05,L.d.s-.04),an=lerp(0,PI*1.15,E(t,L.c.s,L.d.s-.1)),x=PX+.2+.95*Math.cos(an),z=-.55+.75*Math.sin(an),sn=Math.abs(Math.sin(t*15));shot(t,[.9,1.5,4.9,.0,.95,-.6,46,.04],[-1.5,1.35,4.7,-.45,.95,-.6,46,-.05],k);setL('noche');
  P.set({t,bat:.02,low:1,fx:lerp(36,-40,E(t,L.c.s+.3,L.d.s-.3)),rot:-.04+.02*sb,sq:.05,sweat:1,eye:{big:1.25,x:lerp(.9,-.9,k)},brow:{y:-20,a:-.3},mouth:{wavy:true,w:.6},arms:{back:{x:-205,y:-640,b:-50,ang:-PI/2},front:{x:205,y:-640,b:50,ang:-PI/2}}},PX+.1,0,PZ,1);
  const di=-1;C.set({t,...run(t,9,55),dir:di,dy:18*sn,rot:-.14*sn-.05,fx:-46,fy:-6,head:-.08*sn,eye:{o:.42,x:-.9},brow:{a:.5,y:2},mouth:any(mG,{s:-.3,w:.35,o:.12}),arms:{back:{x:-260,y:-330,b:40,ang:PI},front:{x:170,y:-280,b:-60}},plug:plugOut(330,-40+20*sb,0)},x,0,z,1);
  pop(ov,t,L.c.s-.02,'¡SNIF!',W*.72,420,120,'#fff',.1,.55);pop(ov,t,L.c.s+.6,'¡SNIF!',W*.3,520,135,'#ffd23c',-.1,.7);
 }else if(t<L.e.s-.05){ // es una amiga
  night=true;const k=E(t,L.d.s,L.e.s);shot(t,[-2.0,1.2,3.6,-.2,.98,-.8,47,-.07],[-1.2,1.5,3.9,-.05,.98,-.8,47,.04],k);setL('noche');const j=Math.sin(seg(t,L.d.s,L.d.s+.35)*PI);
  P.set({t,bat:.02,low:1,dy:150*j,rot:-.1+.05*Math.sin(t*16),fx:34+10*Math.sin(t*16),sweat:1,eye:{big:1.2,x:.6},brow:{y:-22,a:-.4},mouth:any(mP,{s:.8,teeth:1,o:.25,k:70}),arms:{back:{x:-280,y:-500+110*Math.sin(t*16),b:-40,ang:-PI/2},front:{x:280,y:-500-110*Math.sin(t*16),b:40,ang:-PI/2}}},PX-.1-.15*k,0,PZ,1);
  C.set({t,rot:-.06,fx:-46,sq:.02*sb,eye:{o:.7,x:-.9},brow:{a:.6,y:0},mouth:{s:-.8,w:.6},arms:{back:{x:-215,y:-240,b:70,ang:.2},front:{x:215,y:-240,b:-70,ang:PI-.2}},over:1,plug:plugOut(340,-40+16*sb,0)},CX+.08,0,-.72,1);dust(ov,t,L.d.s+.34,PX-.15,.05,PZ,6,.6);
 }else if(t<VE){
  night=true;if(t<SU){ // persecución por la mesa
   const k=seg(t,L.e.s-.05,SU),x=lerp(.9,-1.5,k),r=t*15;shot(t,[x+.5,1.3,4.4,x+.2,.95,-.7,48,.06],[x-.6,1.4,4.5,x-.05,.95,-.7,48,-.05],k,.02);setL('noche');
   P.set({t,bat:.02,low:1,...run(t,17,120),dir:-1,dy:40*Math.abs(Math.sin(r)),rot:-.16,fx:30,sweat:1,eye:{big:1.3,x:.9},brow:{y:-24,a:-.4},mouth:{o:.7,w:.8},arms:{back:{x:-250,y:-680+50*sb,b:-40,ang:-PI/2},front:{x:250,y:-680-50*sb,b:40,ang:-PI/2}}},x-.5,0,-.8,1);
   C.set({t,...run(t+.1,17,110),dir:-1,dy:36*Math.abs(Math.sin(r+1)),rot:-.2,fx:-48,eye:{big:1.15,x:-.9},brow:{a:.7,y:2},mouth:any(mG,{teeth:1,o:.4,k:74}),arms:{back:{x:-390,y:-480+50*Math.sin(t*20),b:30,ang:PI,point:true},front:{x:190,y:-560+60*Math.sin(t*20),b:-90,ang:-2}},plug:plugOut(420,-200+70*Math.sin(t*14),0)},x+.72,0,-.7,1);lines(ov,-1,t,.4);for(let i=0;i<4;i++)dust(ov,t,L.e.s+i*.24,x+1.2,.05,-.6,5,.5)}
  else{const k=E(t,SU,VE);shot(t,[.6,1.9,3.7,-.75,1.0,-.8,47,.08],[-.1,1.2,3.5,-.7,.98,-.8,47,-.04],k,.012);setL('noche');const p=.5+.5*Math.sin(t*20);
   P.set({t,bat:.02,low:1,rot:-.2-.06*p,sq:.08,fx:34,sweat:1,eye:{big:1.3,x:.9},brow:{y:-24,a:-.45},mouth:{o:.4,w:.5,s:-.4},arms:{back:{x:-240,y:-280,b:50},front:{x:230,y:-600,b:60,ang:-PI/2}}},-1.35-.05*p,0,PZ,1);
   C.set({t,rot:-.16-.05*p,dy:24*p,fx:-46,eye:{big:1.15,x:-.9},brow:{a:.7,y:2},mouth:any(mG,{teeth:1,o:.4,k:74}),arms:{back:{x:-330-70*p,y:-500,b:30,ang:PI,point:true},front:{x:215,y:-260,b:-70,ang:PI-.2}},plug:plugOut(360,-100+60*Math.sin(t*14),0)},-.2,0,-.65,1)}
 }else if(t<L.g.s-.3){ // discoteca
  const bt=t*2*PI*1.65,bo=Math.abs(Math.sin(bt/2)),f2=t>NO;tl.forEach(([m,x,z])=>{const q=Math.floor(t*3.3)+x*3+z*5,c=['#ff3f98','#38c8ff','#ffc93c','#8a4dff'][q%4];m.color.set(c);m.emissive.set(c);m.emissiveIntensity=.45});beams.forEach((b,i)=>{b.rotation.z=.6*Math.sin(t*2.2+i*1.7);b.rotation.x=.25*Math.sin(t*1.7+i)});ball.rotation.y=t*2;
  if(!f2){const k=seg(t,VE,NO),a=lerp(-.55,.55,k);shot(t,[90+4.9*Math.sin(a),1.9,-.8+4.9*Math.cos(a),90,1.05,-.9,48,.07],[90+4.9*Math.sin(a),1.3,-.8+4.9*Math.cos(a),90,1.15,-.9,48,-.05],k);setL('disco');const sw=Math.sin(bt/2),fl=Math.cos(t*4.4);
   P.set({t,bat:.21,...run(0,0,0),walk:bt/2,stride:70,up:60,dir:1,dy:44*bo,rot:.14*sw,head:.12*Math.sin(bt),fx:20*sw,eye:{happy:1},brow:{y:-16},mouth:{s:1,o:.5,w:1},arms:{back:{x:-270,y:-500-200*Math.max(0,sw),b:-50,ang:-PI/2},front:{x:270,y:-520-180*Math.max(0,-sw),b:50,ang:-PI/2,point:true}}},89.5+.12*fl,0,-.9,1);
   B.set({t,dy:44*Math.abs(Math.cos(bt/2)),rot:-.16*sw,head:.1*sw,fx:-24*sw,eye:{o:.5,x:-.7},brow:{y:-14},arms:{back:{x:-240,y:-560+130*sw,b:-50,ang:-PI/2},front:{x:240,y:-560-130*sw,b:50,ang:-PI/2}}},90.55+.12*fl,0,-.9,1);pop(ov,t,VE+.02,'ANOCHE…',W/2,390,140,'#ff5aa0',-.04,1.5)}
  else{const k=seg(t,NO,L.g.s-.3),a=lerp(.5,-.35,E(t,NO,L.g.s-.3));shot(t,[90+4.1*Math.sin(a),1.0,-.8+4.1*Math.cos(a),90,.98,-.9,48,-.08],[90+4.5*Math.sin(a),1.7,-.8+4.5*Math.cos(a),90,1.05,-.9,48,.06],k);setL('disco');const di=Math.sin(bt/4),de=.35+.2*di;
   P.set({t,bat:.21,rot:.24+.12*di,dy:20*bo,fx:36,eye:{o:.5,x:.8,y:.3},brow:{y:-16,r:-14},mouth:{s:1,smirk:.7,k:64},lift:60*Math.max(0,di),arms:{back:{x:-250,y:-700,b:-50,ang:-PI/2},front:{x:300,y:-360,b:-50,ang:0}}},89.52,0,-.85,1);
   B.set({t,rot:de,head:.1,fx:-30,liftR:90*Math.max(0,di),eye:{happy:1},brow:{y:-18},arms:{back:{x:-280,y:-520,b:50,ang:PI},front:{x:250,y:-640,b:40,ang:-1}}},90.4,0,-.92,1);pop(ov,t,NO+.25,'SÍ SINTIÓ',W/2,400,150,'#ffd23c',.04,3)}
  hearts(ov,t,90,.9,10);ov.push(()=>{X.fillStyle='#140a26';for(let i=0;i<6;i++){const x=90+i*180,y=1850-46*Math.abs(Math.sin(bt/2+i*1.1)),w=120+30*(i%2);X.beginPath();X.roundRect(x-w/2,y-(i%3)*34,w,420,i%2?34:60);X.fill();if(i%2){X.fillRect(x-34,y-(i%3)*34-52,14,60);X.fillRect(x+20,y-(i%3)*34-52,14,60)}}});g.bloom=.5;g.vig=.3;
 }else if(t<L.h.s-.08){
  night=true;if(t<UN){
   if(t<TU2){ // jalan el cable
    const k=E(t,L.g.s-.3,TU2),pu=Math.sin(t*7),sl=lerp(0,.35,k);shot(t,[-1.3,1.5,5.2,.2,.95,-1,47,-.05],[.9,1.25,5.0,.36,.95,-1,47,.05],k);setL('noche');
    P.set({t,bat:.03,low:1,rot:-.2-.05*pu,dx:0,fx:34,sweat:1,eye:{big:1.25,x:.8},brow:{a:-.5,y:-16},mouth:{teeth:1,o:.35,k:72,s:-.5},arms:{back:{x:60,y:-250,b:70,ang:0},front:{x:300,y:-240,b:-40,ang:0}},over:1},PX-.12+sl+.1*pu,0,PZ,1);
    C.set({t,rot:.22+.06*pu,fx:lerp(40,-30,E(t,L.g.s+.1,L.g.s+.4)),head:-.06,eye:{big:1.1,x:-.4,o:.85},brow:{a:-.6,y:-12},mouth:any(mG,{wavy:true}),arms:{back:{x:-290,y:-270,b:40,ang:PI},front:{x:-60,y:-300,b:110,ang:PI}},over:1,plug:plugIn({x:-520,y:-225,sag:-50,k:-120})},CX+.12+sl+.12*pu,0,-.72,1);lagr(ov,t,CX+.2+sl+.12*pu,1.0,-.7,.2,6,.85);dust(ov,t,L.g.s+.3,PX+.1,.05,PZ,6,.6);dust(ov,t,L.g.s+.9,PX+.2,.05,PZ,6,.6)}
   else if(t<NE){ // tú me necesitas
    const k=E(t,TU2,NE);shot(t,[2.5,1.7,3.7,.3,1.02,-.9,47,.07],[1.1,1.25,4.3,.2,1.0,-.9,47,-.03],k);setL('noche');hemi.intensity*=.8;
    C.set({t,rot:.05*Math.sin(t*5),dy:14*Math.abs(Math.sin(t*10)),fx:-28,head:.03*sb,eye:{big:1.2,x:-.5,o:.95},brow:{a:-.65,y:-16},mouth:any(mG,{wavy:true}),arms:{back:{x:-330+30*Math.sin(t*10),y:-440,b:40,ang:PI,point:true},front:{x:60,y:-290,b:100,ang:PI-.2}},over:1,plug:plugIn({x:-600})},.72,0,-.7,1);
    P.set({t,bat:.03,low:1,rot:-.08,sq:.1,fx:36,eye:{big:1.3,x:.9},brow:{a:-.6,y:-18},mouth:{wavy:true,w:.6},arms:{back:{x:-190,y:-300,b:50},front:{x:190,y:-300,b:-50}}},-.52,0,-.85,1);lagr(ov,t,.68,1.0,-.65,.2,8,.95)}
   else{ // último jalón
    const k=E(t,NE,UN);shot(t,[-.2,.8,5.1,.12,.9,-.9,47,.05],[.1,.7,4.8,.12,.88,-.9,47,-.08],k,.02*k);setL('noche');const pu=Math.sin(t*16);
    P.set({t,bat:.02,low:1,rot:-.28*k+.03*pu,fx:36,sweat:1,eye:{big:1.35,x:.9},brow:{a:-.6,y:-20},mouth:{teeth:1,o:.5,k:80},arms:{back:{x:80,y:-250,b:70,ang:0},front:{x:320,y:-240,b:-40,ang:0}},over:1},PX-.05-.12*k,0,PZ,1);
    C.set({t,rot:.34*k+.03*pu,fx:-34,eye:{sleep:0,o:.12},brow:{a:.5,y:2},mouth:any(mG,{teeth:1,o:.5,k:80}),arms:{back:{x:-300,y:-260,b:40,ang:PI},front:{x:-70,y:-300,b:110,ang:PI}},over:1,plug:plugIn({x:-560,y:-225,sag:-90,k:-130})},CX+.12+.12*k,0,-.72,1);lagr(ov,t,CX+.25,.98,-.7,.2,7,.9)}
  }else{ // ¡pum!
   const u=t-UN,k=out(seg(t,UN,L.h.s-.1));shot(t,[.1,1.2,4.7,.1,.95,-.9,48,0],[-.4,1.5,6.2,-.15,.95,-.9,50,-.05],k,u<.25?.06:0);setL('noche');
   P.set({t,bat:.01,low:1,...run(t,20,90),dir:-1,rot:-.35+.15*Math.sin(t*22),dy:50*Math.sin(cl(u/.35)*PI),fx:30,eye:{big:1.35,x:.8},brow:{y:-24,a:-.5},mouth:{o:.9,w:.8},arms:{back:{x:-270,y:-620+70*sb,b:-40,ang:-PI/2},front:{x:290,y:-560-70*sb,b:40,ang:-.6}}},lerp(PX,-1.35,k),0,PZ,1);
   C.set({t,spin:1,rot:lerp(.3,2*PI,cl(k*1.02)),fx:-20,eye:{big:1.2},brow:{y:-20,a:-.4},mouth:{o:.6,w:.6,s:-.4},arms:{back:{x:-270,y:-560,b:-40,ang:PI},front:{x:270,y:-560,b:40}}},lerp(CX,1.15,k),.55*Math.sin(cl(u/.5)*PI),-.9,1);sparks(ov,t,UN,.05,.47,-.6);if(u<.12)g.flash=.6*(1-u/.12);dust(ov,t,UN+.05,.05,.3,-.6,9,1)}
 }else if(t<L.i.s-.05){
  const FA=OFF+.12;if(t<FA){ // en el borde
   night=true;const k=seg(t,L.h.s-.08,FA),q=Math.sin(t*20);shot(t,[-3.3,1.1,3.4,-2.2,.95,-.8,48,.09],[-3.0,1.6,3.5,-2.35,.95,-.8,48,-.1],k,.02);setL('noche');const of=t>OFF-.02;
   P.set({t,bat:of?0:.01,low:1,on:of?.0:(Math.floor(t*10)%3?1:.6),rot:-.22-.3*k+.08*q,fx:34,lift:70+50*q,eye:{big:1.35,x:.8},brow:{a:-.6,y:-22},mouth:any(mP,{o:.6,w:.8}),arms:{back:{x:-290,y:-560+170*q,b:-40,ang:-PI*.7},front:{x:300,y:-560-170*q,b:40,ang:-.6}}},-2.3-.25*k,0,PZ,1);
   C.set({t,...run(t,16,100),dir:-1,rot:-.12,fx:-44,eye:{big:1.2,x:-.9},brow:{a:-.6,y:-18},mouth:{o:.6,w:.7},arms:{back:{x:-380,y:-430,b:30,ang:PI},front:{x:-250,y:-540,b:60,ang:PI}},over:1},lerp(1.0,-.9,k),0,-.9,1)}
  else{ // cae en cámara lenta
   const k=seg(t,FA,L.i.s-.12),y=lerp(4.7,-.2,Math.pow(k,1.35));shot(t,[45.6,y+1.6,2.6,45.0,y+.95,-1.6,50,.1],[44.2,y+.7,2.9,44.9,y+.75,-1.6,50,-.1],k,k>.97?.08:0);setL('sala');plugG.visible=false;rope.visible=true;P.set({t,spin:1,on:0,bat:0,rot:-.5-(2*PI-1.0+.03)*k-.1,arms:{back:{x:-250,y:-700,b:-30,ang:-PI/2},front:{x:250,y:-700,b:30,ang:-PI/2}}},45,y,-1.6,1);if(k<.93)ov.push(smear(0,60));dust(ov,t,L.i.s-.14,45,.05,-1.4,11,1.4)}
 }else if(t<DAY){ // once minutos: le baja el cable
  const k=seg(t,L.i.s-.05,DAY),on=wd('i','once',1.3),hit=on+.1,c=E(t,on-.05,on+.1);if(t<on-.1)shot(t,[43.7,.7,2.8,44.9,.7,-1.6,50,-.07],[44.4,1.2,3.2,45,.95,-1.6,50,.04],E(t,L.i.s,on),t<L.i.s+.12?.05:0);else shot(t,[46.4,2.3,2.5,45,.75,-1.6,48,.08],[45.8,1.5,2.8,45,.75,-1.6,48,-.03],E(t,on-.1,DAY));setL('sala');rope.visible=false;const w=E(t,on+.12,on+.3);
  P.set({t,spin:1,on:w,bat:w>.5?lerp(.02,.4,seg(t,on+.3,DAY)):0,low:w<.9,rot:-PI/2-.02,dy:w>0?30*Math.sin(w*PI):0,eye:{big:1+.3*w,x:0},brow:{y:-14*w},mouth:{o:.4*w,w:.7,s:1},arms:{back:{x:-250,y:-560-60*w*Math.sin(t*20),b:-30,ang:-PI/2},front:{x:240,y:-660,b:30,ang:-PI/2}}},45,-.62,-1.6,1);
  plugG.visible=true;const py=lerp(4.2,.62,Math.pow(seg(t,L.i.s,hit),.7));plugG.position.set(5.0+.3*Math.sin(t*5)*(1-w),py,-1.45);plugG.rotation.z=.12*Math.sin(t*5)*(1-w);sparks(ov,t,hit,45,.5,-1.4);dust(ov,t,L.i.s-.14,45,.05,-1.4,11,1.4);
  ov.push(()=>{X.translate(W/2,400);X.rotate(-.03);X.scale(1+.15*Math.sin(seg(t,on,on+.25)*PI),1+.15*Math.sin(seg(t,on,on+.25)*PI));const m=Math.min(11,Math.floor(seg(t,L.i.s,on+.1)*11.99));text('2:'+String(m).padStart(2,'0'),0,0,190,m===11?'#ffd23c':'#ff5040',50)});
 }else if(t<L.k.s-.12){ // mañana: abrazo… y chao
  if(t<CH){const k=E(t,DAY,CH),b=Math.abs(Math.sin(t*9))*36,s=Math.sin(t*9),lt=E(t,L.j.s,L.j.s+.25);shot(t,[1.5,2.1,3.9,.05,.95,-.8,46,.07],[-.5,1.35,4.4,.05,.95,-.8,46,-.03],k);setL('dia');
   P.set({t,bat:1,rot:.1*(1-lt)+.05*s*(1-lt)-.08*lt,dy:b*(1-lt),head:.05,fx:lerp(34,-40,lt),eye:lt>.5?{o:.7,x:-.9}:{happy:1},brow:{y:-14},mouth:any(mP,{s:1,o:.35,w:.95}),arms:{back:{x:-250,y:lerp(-300,-620,lt)+30*s*lt,b:lerp(60,-40,lt),ang:lt>.5?-PI/2:PI/2},front:{x:lerp(330,230,lt),y:-322,b:-40,ang:lt>.5?PI/2:0}}},lerp(-.3,-.5,lt),0,-.72,1);
   C.set({t,rot:(-.08+.05*s)*(1-lt),dy:b*(1-lt),fx:-34,eye:lt>.5?{big:1.1,x:-.9}:{happy:1},brow:{y:-12,a:-.4*lt},mouth:{s:1-1.4*lt,o:.3*(1-lt),w:.9},arms:{back:{x:-290,y:-440,b:60,ang:PI},front:{x:262,y:-262,b:-34}},plug:lt>.3?plugOut(-300,-60,PI):{...plugIn(),x:-240,y:-215}},.56,0,-.78,1);hearts(ov,t,.1,1.2,8,1-lt);if(t<DAY+.2)g.flash=.7*(1-(t-DAY)/.2)}
  else{const k=seg(t,CH,L.k.s-.12),x=lerp(-.5,-4.2,Math.pow(k,1.3));shot(t,[Math.max(-1.5,x)+.6,1.3,4.7,Math.max(-1.6,x)+.1,.95,-.8,48,-.06],[-.1,1.35,4.4,.35,.95,-.8,47,.02],E(t,CH+.42,L.k.s-.12));setL('dia');
   P.set({t,bat:1,...run(t,19,130),dir:-1,dy:46*Math.abs(Math.sin(t*19)),rot:-.22,fx:-46,eye:{happy:1},brow:{y:-14},mouth:any(mP,{s:1,o:.4}),arms:{back:{x:-280,y:-480+70*sb,b:-40},front:{x:260,y:-700+50*sb,b:40,ang:-PI/2}}},x,0,-.6,1);
   C.set({t,rot:-.05,fx:-40,sq:.05,eye:{big:1.2,x:-.9},brow:{a:-.6,y:-14},mouth:{wavy:true,w:.6},arms:{back:{x:-350,y:-470+14*sb,b:30,ang:PI},front:{x:190,y:-300,b:-50}},plug:plugOut(-330,-50,PI)},.5,0,-.78,1);if(k<.7)lines(ov,-1,t,.6);for(let i=0;i<4;i++)dust(ov,t,CH+i*.12,-.6-i*.5,.05,-.5,6,.6);lagr(ov,t,.46,1.0,-.7,.2,5,.8)}
 }else if(t<L.m.s-.1){ // el otro
  if(t<L.l.s-.08){const k=E(t,L.k.s-.12,L.l.s-.08),e=cl(spring((t-L.k.s+.14)*1.4),0,1.08);shot(t,[-.6,1.4,4.3,.7,.98,-.9,47,-.06],[.2,1.3,4.0,.85,.98,-.9,47,.05],k);setL('dia');
   D.set({t,rot:-.3+.04*Math.sin(t*8),fx:-46,eye:{o:.7,x:-.9},brow:{y:-16,l:-14},mouth:any(mT,{s:.7,smirk:.7}),arms:{back:{x:-200,y:-600,b:70,ang:-1.2},front:{x:240,y:-300,b:-50}}},lerp(3.0,1.72,e),0,-1.0,1);
   C.set({t,rot:.03*Math.sin(t*6),fx:lerp(-40,44,E(t,L.k.s+.25,L.k.s+.5)),eye:{big:1.25,x:lerp(-.8,.9,E(t,L.k.s+.25,L.k.s+.5))},brow:{a:-.4,y:-16},mouth:{wavy:true,w:.5},arms:{back:{x:-90,y:-460,b:60,ang:-1.2},front:{x:110,y:-460,b:80,ang:-1.8}},over:1,plug:plugOut(-330,-50,PI)},.35,0,-.72,1);if(t<L.k.s+.45)lagr(ov,t,.35,1.0,-.65,.2,5,.8)}
  else{const k=E(t,L.l.s-.08,L.m.s-.1);shot(t,[2.3,1.6,4.0,.95,1.0,-.9,48,.08],[1.0,1.3,4.4,.78,1.0,-.9,48,-.03],k);setL('dia');const wv=Math.sin(t*9);
   C.set({t,rot:.1+.06*wv,dy:26*Math.abs(wv),fx:42,head:.06,eye:{o:.45,x:.9},brow:{y:-16,r:-14},mouth:any(mG,{s:1,smirk:.7}),arms:{back:{x:-215,y:-250,b:70,ang:.2},front:{x:330,y:-470+50*wv,b:-50,ang:-.8}},plug:plugOut(-330,-60+20*wv,PI)},.2,0,-.72,1);
   D.set({t,...run(t,12,80),dir:-1,dy:20*Math.abs(wv),rot:-.08,fx:-44,eye:{o:.6,x:-.9},brow:{y:-18},mouth:{s:1,o:.3,w:.8},arms:{back:{x:-350,y:-540,b:50,ang:-2.4},front:{x:250,y:-300,b:-50}},rose:{x:-350,y:-580,r:-.3}},lerp(1.9,1.25,k),0,-.95,1);hearts(ov,t,.7,1.3,8)}
 }else{ // remate
  const b=Math.abs(Math.sin(t*8))*34,s=Math.sin(t*8),lk=t>TQ,e=E(t,TQ-.02,TQ+.2);if(t<TQ)shot(t,[-.8,1.5,4.3,.55,1.05,-.9,47,-.05],[.9,1.8,4.6,.5,1.1,-.9,47,.04],E(t,L.m.s-.1,TQ));else if(t<PE)shot(t,[-2.2,1.2,4.5,.05,1.1,-.8,52,-.06],[-1.0,1.6,5.0,.12,1.15,-.8,52,.03],E(t,TQ,PE));else shot(t,[.6,1.9,6.2,.22,1.25,-.8,50,.04],[.3,1.6,5.8,.22,1.25,-.8,50,-.02],E(t,PE,DUR));setL('dia');
  C.set({t,rot:.06*s*(1-e)-.03*e,dy:b*(1-e),fx:lerp(36,-44,e),eye:lk?{big:1.35,x:-.95}:{happy:1},brow:{y:-14-12*e,a:-.4*e},mouth:lk?{o:.35,w:.4,s:-.3}:{s:1,o:.35,w:.9},arms:{back:{x:-215,y:lk?-560:-260,b:lk?-50:50,ang:lk?-PI/2:PI/2},front:{x:290,y:-300,b:-40,ang:0}},plug:plugOut(-330,-60,PI)},.45,0,-.72,.96);
  D.set({t,rot:-.06+.06*s*(1-e),dy:b*(1-e),fx:-40,eye:lk?{big:1.2,x:-.9}:{happy:1},brow:{y:-16},mouth:lk?{teeth:1,o:.3,k:66}:{s:1,o:.3,w:.9},arms:{back:{x:-300,y:-420,b:50,ang:PI},front:{x:250,y:-300,b:-40}}},1.28,0,-.92,.96);
  if(lk){const r=cl(spring((t-TQ)*1.2),0,1.1),sh=t>PE;P.set({t,bat:.01,low:1,on:.85+.15*(Math.floor(t*8)%2),rot:sh?-.06+.05*sb:.1,dy:sh?26*Math.abs(Math.sin(t*14)):0,fx:36,sweat:1,eye:{big:1.4,x:.9},brow:{y:-26,a:sh?.4:-.4},mouth:sh?{o:.7,w:.8,s:-.6}:{o:.6,w:.45},arms:{back:{x:-250,y:-560+40*sb,b:-50,ang:-PI/2},front:{x:320,y:-500,b:-40,ang:0,point:true}}},lerp(-2.6,-.92,r),0,-.7,.96);dust(ov,t,TQ+.12,-1,.05,-.6,7,.7)}else hearts(ov,t,.7,1.3,9);
  if(t<PE){const u=L.m.s-.05;pop(ov,t,u,'TERMINAN',W/2,330,128,'#fff',-.025);pop(ov,t,u+.12,'CADA 8 DÍAS',W/2,470,128,'#ffd23c',-.025)}else{pop(ov,t,PE,'¿QUIÉN ES',W/2,330,140,'#fff',-.025);pop(ov,t,PE+.08,'PEOR?',W/2,490,170,'#ff5a4a',-.025)}g.bloom=.4;g.vig=.25}
 if(night)g.pre=()=>rain(t);
 return compose(f,t,ov,g,caps)};
window.ready=true;
