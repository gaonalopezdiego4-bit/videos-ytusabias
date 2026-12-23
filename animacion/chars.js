// Personajes: lienzo 1200x1600, pies en (600,1540), 500px = 1 unidad
export const CW=1200,CH=1600,FX=600,FY=1540;
const K='#17100e',PI=Math.PI;
export const lerp=(a,b,t)=>a+(b-a)*t, cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
export const ease=x=>{x=cl(x);return x*x*(3-2*x)};
export const spring=t=>t<=0?0:1-Math.exp(-7*t)*Math.cos(16*t);
const mix=(a,b,t)=>{const p=h=>h[0]==='#'?[1,3,5].map(i=>parseInt(h.substr(i,2),16)):h.match(/\d+/g).map(Number);const x=p(a),y=p(b);return `rgb(${x.map((v,i)=>Math.round(lerp(v,y[i],t))).join()})`};
export function limb(c,x0,y0,x1,y1,b,w=17){const mx=(x0+x1)/2,my=(y0+y1)/2,dx=x1-x0,dy=y1-y0,l=Math.hypot(dx,dy)||1;
 c.strokeStyle=K;c.lineWidth=w;c.lineCap='round';c.lineJoin='round';c.beginPath();c.moveTo(x0,y0);c.quadraticCurveTo(mx-dy/l*b,my+dx/l*b,x1,y1);c.stroke()}
export function hand(c,x,y,p){c.fillStyle=K;c.beginPath();c.arc(x,y,17,0,7);c.fill();c.strokeStyle=K;c.lineWidth=11;c.lineCap='round';
 const a=p?.ang??PI/2;const n=p?.point?[0]:[-.55,0,.55];for(const q of n){c.beginPath();c.moveTo(x,y);const L=p?.point?52:32;c.lineTo(x+Math.cos(a+q)*L,y+Math.sin(a+q)*L);c.stroke()}
 if(p?.point){c.beginPath();c.moveTo(x,y);c.lineTo(x+Math.cos(a+1.3)*24,y+Math.sin(a+1.3)*24);c.stroke()}}
// ropa: tramo de tela sobre un brazo o pierna (misma curva que limb)
export function sleeve(c,x0,y0,x1,y1,b,fr,w,col,cuff){const mx=(x0+x1)/2,my=(y0+y1)/2,dx=x1-x0,dy=y1-y0,l=Math.hypot(dx,dy)||1,qx=mx-dy/l*b,qy=my+dx/l*b;
 const at=u=>[(1-u)*(1-u)*x0+2*u*(1-u)*qx+u*u*x1,(1-u)*(1-u)*y0+2*u*(1-u)*qy+u*u*y1];
 const run=(a,z,W,C)=>{c.strokeStyle=C;c.lineWidth=W;c.lineCap='butt';c.lineJoin='round';c.beginPath();for(let i=0;i<=14;i++)c.lineTo(...at(a+(z-a)*i/14));c.stroke()};
 const dot=(W,C)=>{c.fillStyle=C;c.beginPath();c.arc(x0,y0,W/2,0,7);c.fill()};const e=9/l;
 dot(w+22,K);run(0,fr+e,w+22,K);dot(w,col);run(0,fr,w,col);if(cuff){run(fr-22/l,fr,w,cuff);run(fr-28/l,fr-21/l,w,K)}}
function shoe(c,x,y,d){c.save();c.translate(x,y);c.scale(d||1,1);c.lineWidth=11;c.strokeStyle=K;c.lineJoin='round';c.beginPath();c.moveTo(-24,-36);c.lineTo(16,-36);c.quadraticCurveTo(26,-16,56,-12);c.quadraticCurveTo(68,2,58,12);c.lineTo(-24,12);c.closePath();c.fillStyle='#e8382f';c.fill();c.stroke();c.beginPath();c.moveTo(-24,4);c.lineTo(62,4);c.lineWidth=9;c.strokeStyle='#fff';c.stroke();c.lineWidth=6;c.beginPath();c.moveTo(8,-26);c.lineTo(20,-17);c.moveTo(-4,-26);c.lineTo(6,-12);c.stroke();c.restore()}
// ciclo de caminar/correr de lado: p.walk = fase, p.stride = zancada, p.dir = hacia dónde
export const gait=(ph,st,up)=>[Math.cos(ph)*st,Math.max(0,-Math.sin(ph))*up];
function walkLegs(c,p,h,sp,wear){const d=p.dir||1,st=p.stride||110,up=p.up??90,a=h*.62;for(const s of[-1,1]){const ph=p.walk+(s>0?PI:0),[fx,l]=gait(ph,st,up),hx=s*sp*.35,hy=-h;let x=hx*.6+d*fx,y=-l-10;let dx=x-hx,dy=y-hy,D=Math.hypot(dx,dy);const mx=2*a*.985;if(D>mx){dx*=mx/D;dy*=mx/D;x=hx+dx;y=hy+dy;D=mx}
 const q=Math.sqrt(Math.max(0,a*a-D*D/4)),kx=hx+dx/2+d*Math.abs(dy)/D*q,ky=hy+dy/2-d*dx/D*q*d*.6;c.strokeStyle=K;c.lineWidth=18;c.lineCap=c.lineJoin='round';c.beginPath();c.moveTo(hx,hy);c.quadraticCurveTo(kx,ky,(kx+x)/2+d*4,(ky+y)/2);c.lineTo(x,y);c.stroke();
 if(wear)sleeve(c,hx,hy,(hx+kx)/2+(kx-hx)*.35,(hy+ky)/2+(ky-hy)*.35,0,.95,wear.w,wear.col,wear.cuff);
 const tilt=d*(l>8?.75*Math.min(1,l/60)*(Math.cos(ph)<.3?1:-.5):0);c.save();c.translate(x,y);c.rotate(tilt);if(wear&&wear.shoe)shoe(c,0,0,d);else{c.lineWidth=20;c.beginPath();c.moveTo(0,2);c.lineTo(d*40,2);c.stroke()}c.restore()}}
export function legs(c,p,h,sp,wear){if(p.walk!=null)return walkLegs(c,p,h,sp,wear);for(const s of[-1,1]){const l=s<0?p.lift||0:p.liftR||0;limb(c,s*sp*.6+(p.hip||0),-h,s*sp,-l-8,s*(p.knee||6)+(l?s*40:0));limb(c,s*sp,-l-8,s*sp+(p.toe??s)*38,-l-6,0,19);
 if(wear){sleeve(c,s*sp*.6+(p.hip||0),-h,s*sp,-l-8,s*(p.knee||6)+(l?s*40:0),wear.fr,wear.w,wear.col,wear.cuff);if(wear.shoe)shoe(c,s*sp,-l-8,s)}}}
export function face(c,p,cx,cy,S,o={}){const fx=(p.fx||0)*S,fy=(p.fy||0)*S;c.save();c.translate(cx+fx,cy+fy);c.scale(S,S);
 const e=p.eye||{},sq=1-Math.abs(p.fx||0)/500;
 for(const s of[-1,1]){const x=s*62*sq,op=(s<0?e.l:e.r)??e.o??1;
  if(e.happy){c.strokeStyle=K;c.lineWidth=13;c.lineCap='round';c.beginPath();c.arc(x,8,26,PI*1.12,PI*1.88);c.stroke()}
  else if(e.sleep){c.strokeStyle=K;c.lineWidth=13;c.lineCap='round';c.beginPath();c.arc(x,-14,26,PI*.12,PI*.88);c.stroke()}
  else if(o.white||e.big){const R=e.big||1;c.save();c.beginPath();c.ellipse(x,0,36*R,44*R*Math.max(op,.06),0,0,7);c.fillStyle='#fffdf6';c.fill();c.lineWidth=9;c.strokeStyle=K;c.stroke();c.clip();
    c.fillStyle=K;const r=(e.big?13:17);c.beginPath();c.ellipse(x+(e.x||0)*16,(e.y||0)*18,r,r*1.25,0,0,7);c.fill();c.restore()}
  else{c.fillStyle=K;c.beginPath();c.ellipse(x+(e.x||0)*10,(e.y||0)*10,15,24*Math.max(op,.12),0,0,7);c.fill();if(op>.5){c.fillStyle='#fff';c.beginPath();c.arc(x+(e.x||0)*10+5,(e.y||0)*10-9,5,0,7);c.fill()}}
  const b=p.brow||{},by=-66-((s<0?b.l:b.r)??b.y??0),ti=(b.a||0);c.strokeStyle=K;c.lineWidth=17;c.lineCap='round';c.beginPath();c.moveTo(x-s*36,by+ti*36);c.quadraticCurveTo(x,by-(b.c??8),x+s*36,by-ti*36);c.stroke();
 }
 const m=p.mouth||{},op=m.o||0,w=(m.w||.9)*(m.k||62),my=78;c.lineWidth=11;c.strokeStyle=K;
 if(m.teeth){const h=26+op*62;c.beginPath();c.roundRect(-w*1.15,my-22,w*2.3,h+18,20);c.fillStyle='#fffdf2';c.fill();c.save();c.clip();if(op>.25){c.fillStyle='#4a0f12';c.fillRect(-200,my-2,400,h-20)}c.lineWidth=5;for(let i=-3;i<=3;i++){c.beginPath();c.moveTo(i*w*.33,my-30);c.lineTo(i*w*.33,op>.25?my-2:my+90);c.stroke();if(op>.25){c.beginPath();c.moveTo(i*w*.33,my+h-22);c.lineTo(i*w*.33,my+90);c.stroke()}}c.beginPath();c.moveTo(-200,my-2);c.lineTo(200,my-2);if(op>.25){c.moveTo(-200,my+h-22);c.lineTo(200,my+h-22)}c.stroke();c.restore();c.lineWidth=11;c.beginPath();c.roundRect(-w*1.15,my-22,w*2.3,h+18,20);c.stroke()}
 else if(op<.09){c.beginPath();c.moveTo(-w*.75,my);if(m.wavy){for(let i=0;i<=20;i++)c.lineTo(-w*.75+w*1.5*i/20,my+Math.sin(i*.75)*9)}else c.quadraticCurveTo(0+(m.smirk||0)*30,my+(m.s??.6)*46,w*.75,my-(m.smirk||0)*18);c.stroke()}
 else{const h=op*88,mp=()=>{c.beginPath();c.moveTo(-w,my-6);c.quadraticCurveTo(0,my-14-(m.s<0?18:0),w,my-6);c.bezierCurveTo(w*.95,my+h*1.25,-w*.95,my+h*1.25,-w,my-6);c.closePath()};mp();c.fillStyle='#5a1216';c.fill();c.save();c.clip();c.fillStyle='#ef6a6a';c.beginPath();c.ellipse(0,my+h*.98,w*.7,h*.42,0,0,7);c.fill();c.fillStyle='#fffdf2';c.fillRect(-w,my-24,w*2,17+h*.12);c.restore();mp();c.stroke()}
 c.restore()}
export function start(c,p){c.clearRect(0,0,CW,CH);c.save();c.translate(FX+(p.dx||0),FY-(p.dy||0));const q=p.sq||0;c.scale(1+q*.6,1-q);c.rotate(p.rot||0)}
const cp=document.createElement('canvas');cp.width=CW;cp.height=CH;const cg=cp.getContext('2d');
export function finish(c,p){c.restore();if(p.shade){cg.clearRect(0,0,CW,CH);cg.drawImage(c.canvas,0,0);c.save();c.globalCompositeOperation='multiply';const g=c.createLinearGradient(p.shade.right?CW*.72:CW*.28,0,p.shade.right?CW*.25:CW*.75,200);g.addColorStop(0,p.shade.c0);g.addColorStop(1,p.shade.c1);c.fillStyle=g;c.fillRect(0,0,CW,CH);c.globalCompositeOperation='destination-in';c.drawImage(cp,0,0);c.restore()}}
export function bulb(c,p){start(c,p);const L=p.light||0;const CD='#1f8fb8',CD2='#136584';legs(c,p,235,62,{fr:.5,w:58,col:'#dc9a2e',cuff:'#f2bd57',shoe:true});
 // brazo trasero
 const A=p.arms||{};const bk=A.back;if(bk){limb(c,-88,-400,bk.x,bk.y,bk.b??40);sleeve(c,-88,-385,bk.x,bk.y,bk.b??40,.62,44,CD,CD2);hand(c,bk.x,bk.y,bk)}
 // casquillo-cuerpo
 const g=c.createLinearGradient(-115,0,115,0);g.addColorStop(0,'#737b88');g.addColorStop(.28,'#e9eef3');g.addColorStop(.42,'#ffffff');g.addColorStop(.6,'#b3bbc6');g.addColorStop(1,'#5a6270');
 c.lineWidth=17;c.strokeStyle=K;c.lineJoin='round';
 c.beginPath();c.moveTo(-62,-250);c.quadraticCurveTo(0,-196,62,-250);c.closePath();c.fillStyle='#39343a';c.fill();c.stroke();
 c.beginPath();c.moveTo(-100,-480);for(let i=0;i<4;i++){const y=-480+i*60;c.quadraticCurveTo(-124,y+30,-100+i*3,y+58)}c.quadraticCurveTo(0,-222,92,-242);for(let i=3;i>=0;i--){const y=-480+i*60;c.quadraticCurveTo(124,y+30,100-i*1,y)}c.closePath();c.fillStyle=g;c.fill();c.stroke();
 c.lineWidth=8;for(let i=1;i<4;i++){const y=-480+i*60;c.beginPath();c.moveTo(-98,y-4);c.quadraticCurveTo(0,y+30,98,y-10);c.stroke()}
 // ropa: pantalón, camisa, cardigan y corbatín
 c.lineWidth=15;c.strokeStyle=K;c.lineJoin='round';
 c.beginPath();c.moveTo(-112,-300);c.lineTo(112,-300);c.lineTo(100,-206);c.quadraticCurveTo(0,-186,-100,-206);c.closePath();c.fillStyle='#dc9a2e';c.fill();c.stroke();
 const tor=()=>{c.beginPath();c.moveTo(-96,-432);c.quadraticCurveTo(0,-400,96,-432);c.quadraticCurveTo(132,-400,126,-262);c.quadraticCurveTo(0,-236,-126,-262);c.quadraticCurveTo(-132,-400,-96,-432);c.closePath()};
 tor();c.fillStyle='#fffaf0';c.fill();c.save();c.clip();
 if(p.noface){c.fillStyle=CD;c.fillRect(-150,-450,300,220)}else for(const q of[-1,1]){c.beginPath();c.moveTo(q*72,-450);c.quadraticCurveTo(q*52,-350,q*30,-225);c.lineTo(q*160,-225);c.lineTo(q*160,-450);c.closePath();c.fillStyle=CD;c.fill();c.lineWidth=10;c.stroke()}
 c.fillStyle='rgba(20,10,50,.22)';c.fillRect(84,-450,70,230);c.fillStyle='rgba(255,255,255,.28)';c.fillRect(-112,-410,14,130);c.fillStyle=K;for(const y of[-358,-318,-278]){c.beginPath();c.arc(0,y,6,0,7);c.fill()}
 c.restore();tor();c.lineWidth=15;c.stroke();
 // bolsillo con lápices
 c.lineWidth=8;for(const[x,k]of[[60,'#ffd23c'],[78,'#e8382f']]){c.beginPath();c.rect(x,-362,12,40);c.fillStyle=k;c.fill();c.stroke()}c.beginPath();c.roundRect(50,-332,48,46,6);c.fillStyle=CD2;c.fill();c.stroke();
 c.lineWidth=11;for(const q of[-1,1]){c.beginPath();c.moveTo(0,-412);c.lineTo(q*50,-440);c.quadraticCurveTo(q*60,-410,q*50,-382);c.closePath();c.fillStyle='#e8382f';c.fill();c.stroke()}c.beginPath();c.arc(0,-411,13,0,7);c.fillStyle='#b3211f';c.fill();c.stroke();
 // vidrio
 c.save();c.translate(0,-480);c.rotate(p.head||0);c.translate(0,480);
 const glass=()=>{c.beginPath();c.moveTo(-98,-478);c.bezierCurveTo(-104,-560,-246,-600,-246,-762);c.bezierCurveTo(-246,-900,-140,-1006,0,-1006);c.bezierCurveTo(140,-1006,246,-900,246,-762);c.bezierCurveTo(246,-600,104,-560,98,-478);c.quadraticCurveTo(0,-452,-98,-478);c.closePath()};
 if(L>.02){c.save();c.shadowColor=`rgba(255,214,90,${L})`;c.shadowBlur=130;glass();c.fillStyle='#ffd84a';c.fill();c.restore()}
 glass();let r=c.createRadialGradient(-50,-830,20,0,-760,290);r.addColorStop(0,mix('#ffffff','#fffef0',L));r.addColorStop(.55,mix('#eef1ee','#fff0a0',L));r.addColorStop(1,mix('#bcc6cf','#ffc62e',L));c.fillStyle=r;c.fill();
 c.save();c.clip(); c.globalAlpha=.55;c.strokeStyle=mix('#8b8f96','#e89a1c',L);c.lineWidth=7;c.beginPath();c.moveTo(-36,-470);c.bezierCurveTo(-60,-560,-190,-640,-170,-800);c.lineTo(-86,-900);c.moveTo(36,-470);c.bezierCurveTo(60,-560,190,-640,170,-800);c.lineTo(86,-900);c.stroke();c.globalAlpha=1;
 c.fillStyle='rgba(120,95,140,'+(.2*(1-L*.6))+')';c.beginPath();c.moveTo(260,-1010);c.bezierCurveTo(170,-900,250,-640,40,-470);c.lineTo(300,-440);c.fill();c.restore();
 c.save();if(L>.05){c.shadowColor='#ff9a00';c.shadowBlur=30*L}c.strokeStyle=mix('#4a3f3c','#f07a00',L);c.lineWidth=12;c.lineCap='round';c.beginPath();for(let i=0;i<=48;i++){const a=i/48*PI*8;c.lineTo(-86+172*i/48+Math.sin(a)*12,-900-20+Math.cos(a)*22)}c.stroke();c.restore();
 c.strokeStyle='rgba(255,255,255,.95)';c.lineCap='round';c.lineWidth=20;c.beginPath();c.arc(0,-762,206,PI*1.03,PI*1.2);c.stroke();c.beginPath();c.arc(0,-762,206,PI*1.25,PI*1.27);c.stroke();
 if(!p.noface)face(c,p,0,-760,1.12);
 glass();c.lineWidth=19;c.strokeStyle=K;c.stroke();c.restore();
 const fr=A.front;if(fr){limb(c,88,-400,fr.x,fr.y,fr.b??-40);sleeve(c,88,-385,fr.x,fr.y,fr.b??-40,.62,44,CD,CD2);hand(c,fr.x,fr.y,fr);if(p.mug)mug(c,fr.x,fr.y)}
 if(p.bucket)bucket(c,p.bucket);
 finish(c,p)}
function mug(c,x,y){c.save();c.translate(x+8,y-30);c.lineWidth=12;c.strokeStyle=K;c.beginPath();c.arc(48,0,24,-1.5,1.5);c.stroke();c.beginPath();c.moveTo(-42,-46);c.lineTo(46,-46);c.lineTo(38,48);c.lineTo(-34,48);c.closePath();c.fillStyle='#2d7dd2';c.fill();c.stroke();c.fillStyle='rgba(255,255,255,.5)';c.fillRect(-26,-32,12,60);c.fillStyle=K;c.beginPath();c.arc(-6,2,17,0,7);c.arc(20,2,17,0,7);c.fill();c.restore()}
function bucket(c,b){c.save();c.translate(b.x,b.y);c.rotate(b.r);c.lineWidth=14;c.strokeStyle=K;c.beginPath();c.moveTo(-82,-70);c.lineTo(82,-70);c.lineTo(60,80);c.lineTo(-60,80);c.closePath();const g=c.createLinearGradient(-80,0,80,0);g.addColorStop(0,'#c22f2a');g.addColorStop(.3,'#ff7a63');g.addColorStop(1,'#8d1f22');c.fillStyle=g;c.fill();c.stroke();c.beginPath();c.ellipse(0,-70,82,22,0,0,7);c.fillStyle=b.full?'#6cc7f2':'#5b1719';c.fill();c.stroke();c.restore()}
export function rice(c,x,y,r=0){c.save();c.translate(x,y);c.rotate(r);c.lineJoin='round';c.strokeStyle=K;c.lineWidth=14;c.beginPath();c.moveTo(-104,-34);c.bezierCurveTo(-96,-120,-50,-128,0,-130);c.bezierCurveTo(50,-128,96,-120,104,-34);c.closePath();c.fillStyle='#fffaf0';c.fill();c.stroke();c.lineWidth=6;c.strokeStyle='rgba(150,130,110,.6)';for(let i=0;i<22;i++){const a=(i*137.5)%180*PI/180,q=20+(i*37)%64,X=Math.cos(a)*q,Y=-40-Math.sin(a)*q;c.beginPath();c.moveTo(X,Y);c.lineTo(X+Math.cos(i)*13,Y+Math.sin(i)*9);c.stroke()}for(const[X,Y,k]of[[-40,-78,'#6fb04a'],[18,-98,'#f08a24'],[52,-62,'#6fb04a'],[-8,-58,'#f08a24']]){c.fillStyle=k;c.beginPath();c.arc(X,Y,10,0,7);c.fill()}
 c.strokeStyle=K;c.lineWidth=14;c.beginPath();c.moveTo(-116,-38);c.lineTo(116,-38);c.bezierCurveTo(108,40,56,62,0,62);c.bezierCurveTo(-56,62,-108,40,-116,-38);c.closePath();const g=c.createLinearGradient(-110,0,110,0);g.addColorStop(0,'#2473ad');g.addColorStop(.3,'#5db4ea');g.addColorStop(1,'#154a78');c.fillStyle=g;c.fill();c.stroke();c.fillStyle='#fff';for(const X of[-66,-22,22,66]){c.beginPath();c.arc(X,4-Math.abs(X)*.08,11,0,7);c.fill()}c.restore()}
export function pan(c,x,y,a){c.save();c.translate(x,y);c.rotate(a);c.strokeStyle=K;c.lineJoin='round';c.lineWidth=12;c.beginPath();c.roundRect(-14,-150,28,180,12);c.fillStyle='#8a4b28';c.fill();c.stroke();c.beginPath();c.arc(0,-240,104,0,7);const g=c.createRadialGradient(-30,-275,10,0,-240,110);g.addColorStop(0,'#7b8190');g.addColorStop(1,'#2b2d38');c.fillStyle=g;c.fill();c.lineWidth=15;c.stroke();c.lineWidth=7;c.strokeStyle='rgba(255,255,255,.35)';c.beginPath();c.arc(0,-240,74,PI,PI*1.6);c.stroke();c.fillStyle=K;c.beginPath();c.arc(0,8,19,0,7);c.fill();c.restore()}
export function candle(c,x,y,t){c.save();c.translate(x,y);c.strokeStyle=K;c.lineWidth=12;c.lineJoin='round';c.beginPath();c.ellipse(0,-14,62,18,0,0,7);c.fillStyle='#e8b545';c.fill();c.stroke();c.beginPath();c.roundRect(-20,-110,40,96,8);c.fillStyle='#fff6e0';c.fill();c.stroke();const w=Math.sin(t*21)*7;c.save();c.shadowColor='#ffb020';c.shadowBlur=70;c.beginPath();c.moveTo(0,-112);c.quadraticCurveTo(-34,-140,w,-196);c.quadraticCurveTo(34,-140,0,-112);c.fillStyle='#ffc030';c.fill();c.restore();c.fillStyle='#fff8d0';c.beginPath();c.ellipse(w*.3,-134,9,17,0,0,7);c.fill();c.restore()}
function sweat(c,p,x,y){for(let i=0;i<4;i++){const u=((p.t*2.2+i*.27)%1);c.save();c.globalAlpha=1-u;c.translate(x-(p.dir||1)*(120*u+i*14),y-90*u+110*u*u-i*26);c.rotate(-(p.dir||1)*1.1);c.beginPath();c.moveTo(0,-24);c.quadraticCurveTo(17,4,0,11);c.quadraticCurveTo(-17,4,0,-24);c.fillStyle='#8fdcff';c.fill();c.lineWidth=6;c.strokeStyle=K;c.stroke();c.restore()}}
export function flame(c,cx,cy,W,H,t,k){if(k<=0)return;const lay=[['#e8400f',1,0],['#ff8a14',.8,1.7],['#ffd23c',.58,3.1],['#fff6c0',.34,4.4]];
 lay.forEach(([col,s,ph],li)=>{const w=W*s*(.6+.4*k),h=H*s*k,b=cy+150;c.beginPath();c.moveTo(cx-w*.7,b);c.bezierCurveTo(cx-w*1.25,b-60,cx-w*1.15,cy-60,cx-w*.95,cy-h*.42+Math.sin(t*17+ph)*26);
  const n=[[-.62,.52],[-.42,.82],[-.2,.62],[.04,1.08],[.26,.66],[.5,.86],[.68,.5],[.95,.42]];
  n.forEach(([x,y],i)=>{const wob=Math.sin(t*(13+i*2.3)+ph+i*1.9),up=i%2?1:0;const X=cx+w*x+wob*18,Y=cy-h*(y+(up?.13*Math.sin(t*19+i+ph):0));c.quadraticCurveTo(cx+w*(x-.1),cy-h*(up?.45:.7),X,Y)});
  c.bezierCurveTo(cx+w*1.15,cy-60,cx+w*1.25,b-60,cx+w*.7,b);c.closePath();c.fillStyle=col;if(!li){c.save();c.shadowColor='#ff7a10';c.shadowBlur=90;c.fill();c.restore();c.lineWidth=17;c.strokeStyle='#5e1207';c.lineJoin='round';c.stroke()}c.fill()})}
export function match(c,p){start(c,p);const B=p.burnt||0,H=p.hot||0;const J=p.judge,GI=J?mix('#332c4a','#221e22',B):mix(mix('#fbf8ef','#ffd9a0',H*.6),'#77706c',B),GI2=J?mix('#6a4fa0','#3a3440',B):mix('#d9d2c4','#4f4a48',B),SW=J?84:60,SF=J?.74:.55;legs(c,p,205,44,{fr:.68,w:60,col:GI,cuff:GI2});const A=p.arms||{},hx=p.lean||0;
 if(p.fire)flame(c,hx,-760,235,520,p.t,p.fire);
 const bk=A.back;if(bk){limb(c,-54,-470,bk.x,bk.y,bk.b??40);sleeve(c,-58,-468,bk.x,bk.y,bk.b??40,SF,SW,GI,GI2);hand(c,bk.x,bk.y,bk)}
 const bod=()=>{c.beginPath();c.moveTo(-62,-200);c.quadraticCurveTo(0,-186,62,-200);c.quadraticCurveTo(64,-420,hx+54,-620);c.lineTo(hx-54,-620);c.quadraticCurveTo(-64,-420,-62,-200);c.closePath()};
 bod();const g=c.createLinearGradient(-60,0,62,0);g.addColorStop(0,'#fbe3b0');g.addColorStop(.62,'#f0c684');g.addColorStop(.63,'#cf9a58');g.addColorStop(1,'#b98145');c.fillStyle=g;c.fill();c.save();c.clip();
 c.strokeStyle='rgba(130,80,35,.55)';c.lineWidth=5;for(const[x,a,b]of[[-34,-230,-390],[-10,-330,-560],[8,-215,-300],[-40,-440,-540],[44,-260,-480]]){c.beginPath();c.moveTo(x,a);c.quadraticCurveTo(x+7,(a+b)/2,x,b);c.stroke()}
 c.beginPath();c.ellipse(-12,-300,9,15,0,0,7);c.stroke();
 if(B||H){const q=c.createLinearGradient(0,-620,0,-330);q.addColorStop(0,`rgba(28,20,18,${Math.max(B,.6*H)})`);q.addColorStop(1,'rgba(28,20,18,0)');c.fillStyle=q;c.fillRect(-90,-640,180,320)}c.restore();
 bod();c.lineWidth=17;c.strokeStyle=K;c.lineJoin='round';c.stroke();
  // traje de karate
 {const u=hx*.45,w=Math.sin((p.t||0)*3)*9;const gi=()=>{c.beginPath();c.moveTo(u-68,-522);c.lineTo(u+68,-522);c.quadraticCurveTo(92,-480,82,-345);c.lineTo(104,-182);
   const n=8;for(let i=1;i<n;i++)c.lineTo(104-208*i/n,-176+(i%2?-1:1)*26*B);c.lineTo(-104,-182);c.lineTo(-82,-345);c.quadraticCurveTo(-92,-480,u-68,-522);c.closePath()};
  gi();c.fillStyle=GI;c.fill();c.save();c.clip();c.fillStyle='rgba(60,20,70,.18)';c.beginPath();c.moveTo(50,-540);c.lineTo(38,-345);c.lineTo(56,-150);c.lineTo(140,-150);c.lineTo(140,-540);c.fill();
  if(!p.noface){c.beginPath();c.moveTo(u-40,-535);c.lineTo(u+40,-535);c.lineTo(4,-410);c.closePath();c.fillStyle='#f0c684';c.fill();c.lineCap='butt';for(const[W,C]of[[40,K],[22,GI2]]){c.lineWidth=W;c.strokeStyle=C;c.beginPath();c.moveTo(u+46,-540);c.lineTo(-44,-345);c.stroke()}for(const[W,C]of[[40,K],[22,GI2]]){c.lineWidth=W;c.strokeStyle=C;c.beginPath();c.moveTo(u-46,-540);c.lineTo(44,-345);c.lineTo(58,-150);c.stroke()}}
  if(B>.3){c.fillStyle='rgba(25,18,16,.7)';for(const[x,y,q]of[[-52,-460,20],[58,-430,15],[-60,-250,24],[24,-228,16]]){c.beginPath();c.ellipse(x,y,q,q*.75,.5,0,7);c.fill()}}c.restore();
  gi();c.lineWidth=15;c.strokeStyle=K;c.lineJoin='round';c.stroke();
  if(J){if(!p.noface){c.lineWidth=11;for(const[y,w2]of[[-430,44],[-466,38],[-500,30]]){c.beginPath();c.moveTo(u-14,y-34);c.lineTo(u+14,y-34);c.lineTo(u+w2,y+22);c.quadraticCurveTo(u+w2/2,y+38,u,y+22);c.quadraticCurveTo(u-w2/2,y+38,u-w2,y+22);c.closePath();c.fillStyle=mix('#fffdf5','#8a8482',B);c.fill();c.stroke()}}}else{
  c.fillStyle='#26222b';c.lineWidth=9;c.beginPath();c.roundRect(-90,-366,180,40,8);c.fill();c.stroke();c.fillStyle='rgba(255,255,255,.22)';c.fillRect(-78,-358,150,7);
  if(!p.noface){for(const[x,q,L]of[[-10,-24,92],[12,26,78]]){c.beginPath();c.moveTo(x-12,-340);c.lineTo(x+q-14+w,-340+L);c.lineTo(x+q+14+w,-340+L-6);c.lineTo(x+14,-340);c.closePath();c.fillStyle='#26222b';c.fill();c.stroke();c.lineWidth=9;c.strokeStyle='#f2c14e';c.beginPath();c.moveTo(x+q*.8-12+w*.8,-340+L*.8);c.lineTo(x+q*.8+13+w*.8,-340+L*.8-5);c.stroke();c.strokeStyle=K}c.beginPath();c.roundRect(-22,-372,46,52,12);c.fillStyle='#3a3442';c.fill();c.stroke()}}}
 c.save();c.translate(hx,-570);c.rotate(p.head||0);const hs=p.hs||1;c.scale(hs,hs);c.translate(0,570);
 const hd=()=>{c.beginPath();c.moveTo(0,-980);c.bezierCurveTo(130,-975,196,-850,194,-740);c.bezierCurveTo(192,-620,110,-560,0,-560);c.bezierCurveTo(-110,-560,-192,-620,-194,-740);c.bezierCurveTo(-196,-850,-130,-975,0,-980);c.closePath()};
 hd();const r=c.createRadialGradient(-70,-860,20,0,-760,260);r.addColorStop(0,mix(mix('#ff8a72','#ffb14a',H),'#6a6260',B));r.addColorStop(.45,mix(mix('#ea4335','#ff5a1c',H),'#45403f',B));r.addColorStop(1,mix(mix('#b3211f','#d42a10',H),'#292524',B));c.fillStyle=r;c.fill();
 c.save();c.clip();c.fillStyle='rgba(70,8,40,.22)';c.beginPath();c.moveTo(210,-990);c.bezierCurveTo(120,-880,190,-650,20,-560);c.lineTo(230,-540);c.fill();
 c.fillStyle=B>.5?'rgba(0,0,0,.35)':'rgba(120,10,15,.4)';for(const[x,y,s]of[[-120,-850,8],[-90,-900,6],[40,-930,8],[90,-890,6],[130,-830,8],[-150,-700,6],[140,-660,7],[10,-900,5],[-60,-600,6],[70,-600,7]]){c.beginPath();c.arc(x,y,s,0,7);c.fill()}
 if(B>.3){c.globalAlpha=B;c.strokeStyle='#120e0d';c.lineWidth=8;c.beginPath();c.moveTo(-30,-985);c.lineTo(-10,-930);c.lineTo(-44,-905);c.lineTo(-24,-870);c.moveTo(150,-860);c.lineTo(112,-838);c.lineTo(124,-806);c.stroke()}c.restore();
 c.strokeStyle=`rgba(255,255,255,${.9-.6*B})`;c.lineCap='round';c.lineWidth=18;c.beginPath();c.moveTo(-146,-800);c.quadraticCurveTo(-130,-890,-78,-932);c.stroke();
 if(!p.noface)face(c,p,0,-770,1,{white:true});
 hd();c.lineWidth=19;c.strokeStyle=K;c.stroke();if(J&&!p.calvo){c.save();if(p.wigr||p.wigy){c.translate(p.wigx||0,-860-(p.wigy||0));c.rotate(p.wigr||0);c.translate(0,860)}wig(c,B,H);c.restore()}c.restore();
 const fr=A.front;if(fr){limb(c,54,-470,fr.x,fr.y,fr.b??-40);sleeve(c,58,-468,fr.x,fr.y,fr.b??-40,SF,SW,GI,GI2);if(p.gavel!=null)gavel(c,fr.x,fr.y,p.gavel);hand(c,fr.x,fr.y,fr)}
 finish(c,p)}

export function wig(c,B,H){const W1=mix(mix('#fdfaf0','#ffd27a',H*.8),'#6f6865',B),W2=mix(mix('#cfc6b8','#f08a30',H*.8),'#3f3a38',B);const P=[];
 for(const s of[-1,1])for(let i=0;i<5;i++)P.push([s*(178+(i>2?6:0)),-820+i*62,42,s]);for(let i=0;i<=8;i++){const a=PI*(1.1+.8*i/8);P.push([Math.cos(a)*158,-868+Math.sin(a)*118,50,Math.cos(a)<0?-1:1])}
 c.lineWidth=12;c.strokeStyle=K;for(const[x,y,r]of P){c.beginPath();c.arc(x,y,r+3,0,7);c.stroke()}c.fillStyle=W1;c.beginPath();c.ellipse(0,-938,150,62,0,0,7);c.fill();for(const[x,y,r,s]of P){const g=c.createRadialGradient(x-10,y-14,4,x,y,r);g.addColorStop(0,W1);g.addColorStop(1,W2);c.fillStyle=g;c.beginPath();c.arc(x,y,r,0,7);c.fill();c.strokeStyle='rgba(60,45,50,.55)';c.lineWidth=6;c.beginPath();c.arc(x,y,r*.55,s>0?PI:0,s>0?PI*2.4:PI*1.4,s<0);c.stroke()}}
export function gavel(c,x,y,a){c.save();c.translate(x,y);c.rotate(a);c.lineWidth=11;c.strokeStyle=K;c.beginPath();c.roundRect(-11,-150,22,190,8);c.fillStyle='#b5713c';c.fill();c.stroke();c.beginPath();c.roundRect(-78,-206,156,76,14);const g=c.createLinearGradient(0,-206,0,-130);g.addColorStop(0,'#d08c50');g.addColorStop(1,'#7d4320');c.fillStyle=g;c.fill();c.stroke();for(const q of[-52,38]){c.beginPath();c.rect(q,-206,14,76);c.fillStyle='#f2c14e';c.fill();c.lineWidth=6;c.stroke()}c.fillStyle=K;c.beginPath();c.arc(0,10,19,0,7);c.fill();c.restore()}
// Doña Olla: olla a presión con pañoleta, aretes y gafas
export function olla(c,p){start(c,p);legs(c,p,215,70,{fr:.42,w:46,col:'#6b3fa0',cuff:'#8d62c4'});const A=p.arms||{},r=(o,s)=>{limb(c,s*150,-430,o.x,o.y,o.b);sleeve(c,s*150,-430,o.x,o.y,o.b,.4,50,'#8d62c4','#f2c14e');hand(c,o.x,o.y,o)};if(A.back)r(A.back,-1);c.lineJoin='round';c.strokeStyle=K;
 c.lineWidth=17;c.save();c.translate(0,-215);c.rotate(p.head||0);c.translate(0,215);
 for(const s of p.turn?[]:[-1,1]){c.beginPath();c.roundRect(s>0?205:-275,-600,70,46,18);c.fillStyle='#2b2730';c.fill();c.stroke();c.lineWidth=9;c.beginPath();c.arc(s*246,-524,20,0,7);c.strokeStyle='#f2c14e';c.stroke();c.strokeStyle=K;c.lineWidth=17}
 const b=()=>{c.beginPath();c.moveTo(-215,-690);c.lineTo(215,-690);c.lineTo(208,-330);c.quadraticCurveTo(200,-215,90,-212);c.lineTo(-90,-212);c.quadraticCurveTo(-200,-215,-208,-330);c.closePath()};b();const g=c.createLinearGradient(-215,0,215,0);g.addColorStop(0,'#8f98a5');g.addColorStop(.2,'#f3f6f9');g.addColorStop(.38,'#ffffff');g.addColorStop(.62,'#c6ced8');g.addColorStop(1,'#6f7886');c.fillStyle=g;c.fill();c.save();c.clip();
 c.fillStyle='#d8417a';c.beginPath();c.moveTo(-240,-352);c.quadraticCurveTo(0,-290,240,-352);c.lineTo(240,-200);c.lineTo(-240,-200);c.fill();c.lineWidth=13;c.beginPath();c.moveTo(-240,-352);c.quadraticCurveTo(0,-290,240,-352);c.stroke();for(const[x,y]of[[-150,-280],[-85,-245],[-20,-272],[60,-240],[130,-285]]){c.fillStyle='#ffe9a8';for(let i=0;i<5;i++){c.beginPath();c.arc(x+Math.cos(i*1.257)*12,y+Math.sin(i*1.257)*12,9,0,7);c.fill()}c.fillStyle='#e8702f';c.beginPath();c.arc(x,y,7,0,7);c.fill()}
 c.fillStyle='rgba(60,30,110,.16)';c.fillRect(140,-700,90,500);c.restore();b();c.lineWidth=19;c.stroke();if(p.turn){c.lineWidth=15;c.beginPath();c.roundRect(-176,-606,86,52,20);c.fillStyle='#2b2730';c.fill();c.stroke();c.fillStyle='rgba(255,255,255,.25)';c.fillRect(-160,-596,50,8);c.lineWidth=9;c.strokeStyle='#f2c14e';c.beginPath();c.arc(-133,-526,21,0,7);c.stroke();c.strokeStyle=K}
 const an=p.anger||0,j=an*Math.sin((p.t||0)*46)*5;c.save();c.translate(0,-690+j-an*8);c.beginPath();c.moveTo(-232,0);c.quadraticCurveTo(-200,-82,0,-92);c.quadraticCurveTo(200,-82,232,0);c.closePath();const q=c.createLinearGradient(-230,0,230,0);q.addColorStop(0,'#7d8693');q.addColorStop(.3,'#fff');q.addColorStop(1,'#77808d');c.fillStyle=q;c.fill();c.lineWidth=17;c.stroke();c.beginPath();c.roundRect(-242,-14,484,34,14);c.fillStyle='#3a3540';c.fill();c.stroke();c.beginPath();c.roundRect(-20,-140,40,54,8);c.fillStyle='#3a3540';c.fill();c.stroke();c.save();c.translate(0,-140);c.rotate(j*.05);c.beginPath();c.roundRect(-34,-52,68,54,14);c.fillStyle='#d6322c';c.fill();c.stroke();c.restore();c.restore();
 if(p.blush!==0){c.fillStyle=`rgba(230,60,80,${.25+.4*an})`;for(const s of[-1,1]){c.beginPath();c.ellipse((p.turn&&s<0?-70:s*140)+(p.fx||0),-478,30,19,0,0,7);c.fill()}}
 face(c,p,0,-560,1.02);c.save();c.translate((p.fx||0),(p.fy||0));c.lineWidth=11;c.strokeStyle='#6b3fa0';for(const s of[-1,1]){c.beginPath();c.moveTo(s*18,-575);c.quadraticCurveTo(s*70,-622,s*122,-608);c.quadraticCurveTo(s*124,-505,s*66,-508);c.quadraticCurveTo(s*22,-512,s*18,-575);c.closePath();c.fillStyle='rgba(190,230,255,.28)';c.fill();c.stroke()}c.beginPath();c.moveTo(-18,-566);c.quadraticCurveTo(0,-580,18,-566);c.stroke();c.restore();
 c.restore();if(A.front){if(p.pan!=null)pan(c,A.front.x,A.front.y,p.pan);if(p.candle)candle(c,A.front.x,A.front.y-14,p.t);r(A.front,1)}finish(c,p)}
// Microondas acusado
export function micro(c,p){start(c,p);legs(c,p,200,110,{fr:.5,w:50,col:'#f4f0e6',cuff:'#2b2730'});const A=p.arms||{},r=(o,s)=>{limb(c,s*262,-390,o.x,o.y,o.b);hand(c,o.x,o.y,o)};if(A.back)r(A.back,-1);if(A.front)r(A.front,1);c.save();c.translate(0,-200);c.rotate(p.head||0);c.translate(0,200);c.lineJoin='round';c.strokeStyle=K;c.lineWidth=19;
 const TU=!!p.turn;if(TU){ // tres cuartos: costado con rejillas a la izquierda y frente angosto a la derecha
  c.beginPath();c.moveTo(-300,-548);c.lineTo(-128,-574);c.lineTo(-128,-198);c.lineTo(-300,-228);c.closePath();const q=c.createLinearGradient(-300,0,-128,0);q.addColorStop(0,'#6f788a');q.addColorStop(1,'#a9b1bf');c.fillStyle=q;c.fill();c.stroke();c.lineWidth=11;for(let i=0;i<5;i++){c.beginPath();c.moveTo(-268,-478+i*34);c.lineTo(-170,-488+i*36);c.stroke()}c.fillStyle=K;c.beginPath();c.arc(-250,-268,15,0,7);c.fill();c.lineWidth=19;
  c.beginPath();c.moveTo(-300,-548);c.lineTo(-232,-612);c.lineTo(222,-618);c.lineTo(262,-572);c.lineTo(-128,-574);c.closePath();c.fillStyle='#fffdf6';c.fill();c.stroke();c.save();c.translate(67,0);c.scale(.72,1)}else{
 c.beginPath();c.moveTo(-262,-570);c.lineTo(-215,-626);c.lineTo(300,-626);c.lineTo(268,-570);c.closePath();c.fillStyle='#fffdf6';c.fill();c.stroke();c.beginPath();c.moveTo(268,-570);c.lineTo(300,-626);c.lineTo(300,-262);c.lineTo(268,-200);c.closePath();c.fillStyle='#8c95a5';c.fill();c.stroke()}
 c.beginPath();c.roundRect(-270,-572,540,374,26);const g=c.createLinearGradient(0,-572,0,-198);g.addColorStop(0,'#f7f5ee');g.addColorStop(1,'#c3c8d2');c.fillStyle=g;c.fill();c.stroke();
 const L=p.light??.8;c.beginPath();c.roundRect(-240,-540,356,310,30);c.fillStyle='#34303c';c.fill();c.lineWidth=12;c.stroke();c.beginPath();c.roundRect(-218,-518,312,266,22);const w=c.createRadialGradient(-62,-400,20,-62,-390,220);w.addColorStop(0,mix('#5a6a7c','#fff6cf',L));w.addColorStop(1,mix('#2c3444','#f7b84a',L));c.fillStyle=w;c.fill();c.save();c.clip();c.strokeStyle='rgba(255,255,255,.35)';c.lineWidth=22;c.beginPath();c.moveTo(-210,-330);c.lineTo(-60,-540);c.moveTo(-160,-300);c.lineTo(20,-550);c.stroke();c.restore();c.lineWidth=9;c.beginPath();c.roundRect(-218,-518,312,266,22);c.stroke();
 face(c,p,-62,-408,.92,{white:true});
 c.beginPath();c.roundRect(136,-538,112,58,8);c.fillStyle='#16211c';c.fill();c.lineWidth=9;c.stroke();c.fillStyle=p.ledc||'#5dff9a';c.font='900 40px LF';c.textAlign='center';c.fillText(p.led||'0:30',192,-494);for(let i=0;i<9;i++){c.beginPath();c.roundRect(138+(i%3)*38,-462+Math.floor(i/3)*40,30,30,6);c.fillStyle=i%4?'#5b6374':'#e9b44c';c.fill();c.lineWidth=5;c.stroke()}c.beginPath();c.roundRect(140,-330,104,44,10);c.fillStyle='#d6322c';c.fill();c.lineWidth=8;c.stroke();c.beginPath();c.roundRect(140,-276,104,34,10);c.fillStyle='#4a5264';c.fill();c.stroke();
 if(TU)c.restore();
 // gorra de preso
 if(!p.nocap){c.save();c.translate(0,-(p.capy||0))}c.save();if(p.nocap)c.globalAlpha=0;c.translate(-60,-612);c.rotate(-.06);c.beginPath();c.moveTo(-104,0);c.quadraticCurveTo(-108,-92,0,-96);c.quadraticCurveTo(108,-92,104,0);c.closePath();c.fillStyle='#fffdf6';c.fill();c.save();c.clip();c.fillStyle='#2b2730';c.fillRect(-120,-76,240,20);c.fillRect(-120,-36,240,20);c.restore();c.lineWidth=15;c.stroke();c.restore();if(!p.nocap)c.restore();
 c.restore();if(p.bowl)rice(c,p.bowl.x,p.bowl.y,p.bowl.r||0);if(p.sweat)sweat(c,p,-(p.dir||1)*290,-560);if(p.over)for(const s of[A.back,A.front])if(s)hand(c,s.x,s.y,s);finish(c,p)}
// jurado: seis utensilios en una sola lámina ancha
export function jury(c,p){c.clearRect(0,0,CW,CH);c.save();c.translate(FX,FY);c.strokeStyle=K;c.lineJoin='round';const J=[
 [-480,'#e8574a','taza'],[-290,'#fff4dc','huevo'],[-95,'#d79a55','pan'],[95,'#e23b2e','tomate'],[290,'#6fa544','aguacate'],[480,'#c9d2dc','cuchara']];
 J.forEach(([x,col,k],i)=>{const t=p.t,b=Math.abs(Math.sin(t*4+i*1.3))*14*(p.hype||.3);c.save();c.translate(x,-b);c.rotate(.04*Math.sin(t*2.4+i*2));c.lineWidth=16;const g=c.createLinearGradient(-90,0,95,0);g.addColorStop(0,mix(col,'#ffffff',.35));g.addColorStop(.5,col);g.addColorStop(1,mix(col,'#2a1030',.4));c.fillStyle=g;let y=-210;c.beginPath();
  if(k==='taza'){c.arc(82,-200,44,-1.5,1.6);c.stroke();c.beginPath();c.moveTo(-84,-300);c.lineTo(84,-300);c.lineTo(72,-60);c.quadraticCurveTo(0,-40,-72,-60);c.closePath()}
  else if(k==='huevo'){c.moveTo(0,-330);c.bezierCurveTo(74,-325,98,-190,88,-130);c.bezierCurveTo(74,-40,-74,-40,-88,-130);c.bezierCurveTo(-98,-190,-74,-325,0,-330)}
  else if(k==='pan'){c.moveTo(-84,-60);c.lineTo(-84,-220);c.bezierCurveTo(-130,-330,130,-330,84,-220);c.lineTo(84,-60);c.closePath()}
  else if(k==='tomate'){c.ellipse(0,-150,94,88,0,0,7);y=-160}
  else if(k==='aguacate'){c.moveTo(0,-340);c.bezierCurveTo(60,-335,54,-250,82,-180);c.bezierCurveTo(118,-30,-118,-30,-82,-180);c.bezierCurveTo(-54,-250,-60,-335,0,-340);y=-215}
  else{c.ellipse(0,-230,76,104,0,0,7);c.moveTo(-14,-126);c.lineTo(-14,-30);c.lineTo(14,-30);c.lineTo(14,-126);y=-235}
  c.fill();c.stroke();if(k==='tomate'){c.fillStyle='#3f8f3a';c.lineWidth=9;c.beginPath();for(let q=0;q<10;q++){const a=q/10*2*PI,r=q%2?16:46;c.lineTo(Math.cos(a)*r,-232+Math.sin(a)*r*.5)}c.closePath();c.fill();c.stroke()}if(k==='aguacate'){c.fillStyle='#e6efae';c.beginPath();c.ellipse(0,-140,54,62,0,0,7);c.fill()}
  c.strokeStyle='rgba(255,255,255,.8)';c.lineCap='round';c.lineWidth=11;c.beginPath();c.moveTo(-60,y+20);c.quadraticCurveTo(-62,y-20,-46,y-44);c.stroke();c.strokeStyle=K;
  const bl=((t*1.0+i*.77)%2.6)<.1?.08:1;face(c,{eye:{o:bl,x:p.lookx??Math.sin(t*1.7+i)*.8,big:p.wow?1.1:0},brow:{y:p.wow?-24:-4,a:i%2?.15:-.12},mouth:p.wow?{o:.55+.2*Math.sin(t*9+i),w:.6}:{s:i%3-.8,o:((t*2+i*.6)%1.7)<.45&&p.talk?.3:0,w:.55}},0,y,.72);c.restore()});c.restore()}
