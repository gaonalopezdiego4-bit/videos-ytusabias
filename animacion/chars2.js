// Personajes de "El Cargador" (mismo lienzo que chars.js: 1200x1600, pies en 600,1540, 500 px = 1 unidad)
import {start,finish,limb,hand,sleeve,legs,face,lerp,cl} from './chars.js';
const K='#17100e',PI=Math.PI;
export const heart=(c,x,y,r,f='#ff4a6a',lw=.16)=>{c.save();c.translate(x,y);c.scale(r,r);c.beginPath();c.moveTo(0,.85);c.bezierCurveTo(-1.5,-.2,-.75,-1.15,0,-.42);c.bezierCurveTo(.75,-1.15,1.5,-.2,0,.85);c.closePath();c.fillStyle=f;c.fill();if(lw){c.lineWidth=lw;c.strokeStyle=K;c.lineJoin='round';c.stroke()}c.restore()};
function rose(c,x,y,a){c.save();c.translate(x,y);c.rotate(a);c.lineCap='round';c.strokeStyle=K;c.lineWidth=17;c.beginPath();c.moveTo(0,60);c.lineTo(0,-70);c.stroke();c.strokeStyle='#4f9a45';c.lineWidth=8;c.stroke();c.fillStyle='#d6213c';c.strokeStyle=K;c.lineWidth=10;c.beginPath();c.arc(0,-96,34,0,7);c.fill();c.stroke();c.lineWidth=6;c.beginPath();c.arc(0,-98,17,.3,5);c.stroke();c.restore()}
// Celular: galán de telenovela con chaqueta-funda, bigote y copete. bat 0..1, on 0..1
export function phone(c,p){start(c,p);const on=p.on??1,A=p.arms||{},JK='#7a3b22',JD='#54240f';legs(c,p,190,70,{fr:.5,w:50,col:'#2f3a5c',cuff:'#4a5a86'});
 const arm=(o,s)=>{limb(c,s*150,-420,o.x,o.y,o.b);sleeve(c,s*150,-420,o.x,o.y,o.b,.68,50,JK,'#c98a4a');hand(c,o.x,o.y,o)};if(A.back)arm(A.back,-1);if(A.front&&!p.over)arm(A.front,1);
 c.save();c.translate(0,-180);c.rotate(p.head||0);c.translate(0,180);c.lineJoin='round';c.strokeStyle=K;c.lineWidth=19;
 c.beginPath();c.roundRect(-178,-790,356,610,58);const g=c.createLinearGradient(-178,0,178,0);g.addColorStop(0,'#4a4f63');g.addColorStop(.5,'#2b2f40');g.addColorStop(1,'#1b1d2a');c.fillStyle=g;c.fill();c.stroke();
 c.beginPath();c.roundRect(-150,-760,300,552,36);const q=c.createLinearGradient(0,-760,0,-210);const L=on;const m=(a,b)=>`rgb(${a.map((v,i)=>Math.round(lerp(v,b[i],L))).join()})`;q.addColorStop(0,m([22,24,34],p.low?[255,196,170]:[190,236,255]));q.addColorStop(1,m([12,13,20],p.low?[226,110,96]:[84,164,232]));c.fillStyle=q;c.fill();c.lineWidth=10;c.stroke();
 c.save();c.clip();
 // solapas de cuero y camisa abierta
 c.lineWidth=13;c.fillStyle='#fff6e6';c.beginPath();c.moveTo(-80,-200);c.lineTo(-96,-392);c.lineTo(0,-262);c.lineTo(96,-392);c.lineTo(80,-200);c.closePath();c.fill();c.stroke();
 for(const s of[-1,1]){c.fillStyle=JK;c.beginPath();c.moveTo(s*160,-190);c.lineTo(s*160,-420);c.lineTo(s*92,-420);c.lineTo(s*22,-196);c.closePath();c.fill();c.stroke();c.fillStyle=JD;c.beginPath();c.moveTo(s*92,-420);c.lineTo(s*122,-306);c.lineTo(s*74,-318);c.lineTo(s*36,-236);c.closePath();c.fill();c.lineWidth=9;c.stroke();c.lineWidth=13}
 if(on>.2){c.strokeStyle='rgba(255,255,255,.4)';c.lineWidth=24;c.beginPath();c.moveTo(-160,-520);c.lineTo(-20,-780);c.stroke()}c.restore();
 // cadena de oro
 c.strokeStyle=K;c.lineWidth=15;c.beginPath();c.moveTo(-62,-388);c.quadraticCurveTo(0,-268,62,-388);c.stroke();c.strokeStyle='#f2c14e';c.lineWidth=8;c.stroke();c.strokeStyle=K;c.fillStyle='#f2c14e';c.lineWidth=7;c.beginPath();c.arc(0,-318,14,0,7);c.fill();c.stroke();
 // batería
 const b=p.bat??1,co=b<.2?'#ff3b30':'#4cd964';c.globalAlpha=on>.05?1:.25;c.lineWidth=8;c.strokeStyle=K;c.fillStyle='#fff';c.beginPath();c.roundRect(20,-742,82,38,9);c.fill();c.stroke();c.fillStyle=K;c.fillRect(104,-732,9,18);c.fillStyle=on>.05?co:'#444';c.fillRect(26,-736,70*Math.max(.09,b),26);c.fillStyle=K;c.font='900 40px LF';c.textAlign='right';c.fillText(Math.round(b*100)+'%',8,-708);c.globalAlpha=1;
 if(on>.05){const fp={...p,mouth:p.mouth};face(c,fp,0,-548,.94,{white:true});
  // bigotito
  c.save();c.translate((p.fx||0)*.94,-506+(p.fy||0)*.94);c.fillStyle=K;c.beginPath();c.moveTo(0,-6);c.bezierCurveTo(-24,-24,-52,-12,-72,-22);c.bezierCurveTo(-60,10,-22,12,0,4);c.bezierCurveTo(22,12,60,10,72,-22);c.bezierCurveTo(52,-12,24,-24,0,-6);c.fill();c.restore()}
 else{c.strokeStyle='#c9d2e8';c.lineWidth=13;c.lineCap='round';for(const s of[-1,1]){c.beginPath();c.moveTo(s*58-20,-580);c.lineTo(s*58+20,-540);c.moveTo(s*58+20,-580);c.lineTo(s*58-20,-540);c.stroke()}c.beginPath();c.arc(0,-440,34,-2.6,-.5);c.stroke()}
 // copete (p.cop: lo estira para el ¡plop!)
 c.save();c.translate(0,-790);c.scale(1,p.cop??1);c.translate(0,790);c.fillStyle='#2a1a14';c.strokeStyle=K;c.lineWidth=16;c.beginPath();c.moveTo(-140,-778);c.bezierCurveTo(-190,-880,-60,-930,20,-880);c.bezierCurveTo(70,-930,190,-890,150,-778);c.bezierCurveTo(90,-822,-30,-822,-140,-778);c.closePath();c.fill();c.stroke();c.strokeStyle='#6b4636';c.lineWidth=9;c.lineCap='round';c.beginPath();c.moveTo(-104,-820);c.quadraticCurveTo(-60,-880,10,-852);c.moveTo(40,-848);c.quadraticCurveTo(90,-880,122,-826);c.stroke();c.restore();
 c.restore();if(A.front&&p.over)arm(A.front,1);if(p.rose)rose(c,p.rose.x,p.rose.y,p.rose.r||0);finish(c,p)}
// Cargador: cubo blanco con clavijas doradas, chal rojo y cable con conector (p.plug = punta del cable)
export function charger(c,p){start(c,p);const A=p.arms||{},SH='#c2233f',SD='#8d1430';
 const pl=p.plug;if(pl){const w=(W,C)=>{c.strokeStyle=C;c.lineWidth=W;c.lineCap='round';c.beginPath();const g=pl.x<0?-1:1;c.moveTo(g*150,-230);c.bezierCurveTo(g*(pl.o||300),-60+(pl.sag||0),pl.x-g*(pl.k??-120),pl.y+110+(pl.sag||0),pl.x,pl.y);c.stroke()};w(40,K);w(22,'#f6f4ee')}
 legs(c,p,190,78,{fr:.4,w:44,col:'#f4f0e6',cuff:SH});
 const arm=(o,s)=>{limb(c,s*182,-340,o.x,o.y,o.b);sleeve(c,s*182,-340,o.x,o.y,o.b,.5,48,SH,'#f2c14e');hand(c,o.x,o.y,o)};if(A.back)arm(A.back,-1);if(A.front&&!p.over)arm(A.front,1);
 c.save();c.translate(0,-180);c.rotate(p.head||0);c.translate(0,180);c.lineJoin='round';c.strokeStyle=K;
 for(const s of[-1,1]){c.lineWidth=16;c.beginPath();c.roundRect(s*92-26,-712,52,130,14);const g=c.createLinearGradient(s*92-26,0,s*92+26,0);g.addColorStop(0,'#fff0b0');g.addColorStop(.5,'#e8b545');g.addColorStop(1,'#a8761c');c.fillStyle=g;c.fill();c.stroke();c.fillStyle=K;c.beginPath();c.arc(s*92,-680,8,0,7);c.fill()}
 c.lineWidth=19;c.beginPath();c.roundRect(-212,-606,424,426,74);const g=c.createLinearGradient(-200,-600,200,-190);g.addColorStop(0,'#ffffff');g.addColorStop(.6,'#ece8f0');g.addColorStop(1,'#b9b4c8');c.fillStyle=g;c.fill();c.stroke();
 c.strokeStyle='#fff';c.lineWidth=16;c.lineCap='round';c.beginPath();c.moveTo(-176,-470);c.quadraticCurveTo(-178,-566,-110,-572);c.stroke();c.strokeStyle=K;
 // rayito y chal
 c.lineWidth=17;c.fillStyle=SH;c.beginPath();c.moveTo(-222,-336);c.quadraticCurveTo(0,-250,222,-336);c.lineTo(218,-262);c.quadraticCurveTo(90,-196,22,-206);c.lineTo(-22,-206);c.quadraticCurveTo(-90,-196,-218,-262);c.closePath();c.fill();c.stroke();c.fillStyle='#f2c14e';c.lineWidth=9;c.beginPath();for(const[x,y]of[[8,-286],[-24,-232],[-2,-232],[-10,-192],[26,-248],[4,-248]])c.lineTo(x,y);c.closePath();c.fill();c.stroke();
 c.strokeStyle=SD;c.lineWidth=8;for(const s of[-1,1]){c.beginPath();c.moveTo(s*190,-304);c.quadraticCurveTo(s*120,-262,s*52,-256);c.stroke()}c.strokeStyle=K;
 face(c,p,0,-468,.96,{white:true});c.fillStyle='rgba(255,110,130,.45)';for(const s of[-1,1]){c.beginPath();c.ellipse(s*128+(p.fx||0),-410,30,17,0,0,7);c.fill()}
 c.restore();if(A.front&&p.over)arm(A.front,1);
 if(pl&&!pl.hide){c.save();c.translate(pl.x,pl.y);c.rotate(pl.a??-PI/2);c.lineJoin='round';c.strokeStyle=K;c.lineWidth=13;c.fillStyle='#f6f4ee';c.beginPath();c.roundRect(-20,-29,62,58,12);c.fill();c.stroke();c.fillStyle='#c9ced8';c.beginPath();c.roundRect(42,-18,34,36,6);c.fill();c.stroke();c.restore()}
 finish(c,p)}
// Batería portátil: la otra
export function bank(c,p){start(c,p);const A=p.arms||{};legs(c,p,180,74,{fr:.0001,w:1,col:'#d6213c'});const arm=(o,s)=>{limb(c,s*150,-380,o.x,o.y,o.b);sleeve(c,s*150,-380,o.x,o.y,o.b,.75,42,'#7a1fa0','#f2c14e');hand(c,o.x,o.y,o)};if(A.back)arm(A.back,-1);if(A.front)arm(A.front,1);
 c.save();c.translate(0,-180);c.rotate(p.head||0);c.translate(0,180);c.lineJoin='round';c.strokeStyle=K;c.lineWidth=19;c.beginPath();c.roundRect(-168,-690,336,520,70);const g=c.createLinearGradient(-168,0,168,0);g.addColorStop(0,'#5a4a80');g.addColorStop(.45,'#2f2748');g.addColorStop(1,'#1a1430');c.fillStyle=g;c.fill();c.stroke();c.strokeStyle='rgba(255,255,255,.35)';c.lineWidth=16;c.lineCap='round';c.beginPath();c.moveTo(-132,-420);c.lineTo(-132,-610);c.stroke();c.strokeStyle=K;
 for(let i=0;i<4;i++){c.fillStyle='#6fe0ff';c.lineWidth=7;c.beginPath();c.arc(-60+i*40,-250,13,0,7);c.fill();c.stroke()}
 face(c,{...p,mouth:null,brow:p.brow},0,-520,.95,{white:true});
 // pestañas, labios y flor
 c.lineWidth=10;for(const s of[-1,1])for(const k of[0,1,2]){c.beginPath();const x=s*(66+k*17)+(p.fx||0);c.moveTo(x,-566+k*9);c.lineTo(x+s*15,-596+k*10);c.stroke()}
 c.save();c.translate((p.fx||0),-410);c.fillStyle='#e8224a';c.lineWidth=9;c.beginPath();c.moveTo(-50,0);c.quadraticCurveTo(-22,-34,0,-14);c.quadraticCurveTo(22,-34,50,0);c.quadraticCurveTo(0,46,-50,0);c.closePath();c.fill();c.stroke();c.lineWidth=6;c.beginPath();c.moveTo(-40,0);c.quadraticCurveTo(0,12,40,0);c.stroke();c.restore();
 for(let i=0;i<5;i++){const a=i/5*2*PI;c.fillStyle='#ff5a8a';c.lineWidth=8;c.beginPath();c.arc(116+Math.cos(a)*26,-672+Math.sin(a)*26,20,0,7);c.fill();c.stroke()}c.fillStyle='#f2c14e';c.beginPath();c.arc(116,-672,15,0,7);c.fill();c.stroke();c.restore();finish(c,p)}
// Tablet: el otro. Bata de seda, bigote fino y peinado engominado
export function tablet(c,p){start(c,p);const A=p.arms||{},RB='#1f7a6d',RD='#12574d';legs(c,p,180,96,{fr:.55,w:46,col:'#2a2436',cuff:'#463d5a'});
 const arm=(o,s)=>{limb(c,s*205,-420,o.x,o.y,o.b);sleeve(c,s*205,-420,o.x,o.y,o.b,.68,54,RB,'#f2c14e');hand(c,o.x,o.y,o)};if(A.back)arm(A.back,-1);if(A.front&&!p.over)arm(A.front,1);
 c.save();c.translate(0,-180);c.rotate(p.head||0);c.translate(0,180);c.lineJoin='round';c.strokeStyle=K;c.lineWidth=19;
 c.beginPath();c.roundRect(-236,-800,472,625,54);const g=c.createLinearGradient(-236,0,236,0);g.addColorStop(0,'#f0dcc0');g.addColorStop(1,'#a98c66');c.fillStyle=g;c.fill();c.stroke();
 c.beginPath();c.roundRect(-204,-768,408,562,30);const q=c.createLinearGradient(0,-768,0,-206);q.addColorStop(0,'#ffe2f0');q.addColorStop(1,'#b98af0');c.fillStyle=q;c.fill();c.lineWidth=10;c.stroke();
 c.save();c.clip();c.lineWidth=13;for(const s of[-1,1]){c.fillStyle=RB;c.beginPath();c.moveTo(s*214,-190);c.lineTo(s*214,-440);c.lineTo(s*130,-440);c.lineTo(s*10,-190);c.closePath();c.fill();c.stroke();c.fillStyle='#f2c14e';c.beginPath();c.moveTo(s*130,-440);c.lineTo(s*168,-440);c.lineTo(s*52,-190);c.lineTo(s*10,-190);c.closePath();c.fill();c.lineWidth=9;c.stroke();c.lineWidth=13}
 c.strokeStyle='rgba(255,255,255,.45)';c.lineWidth=28;c.beginPath();c.moveTo(-214,-520);c.lineTo(-40,-790);c.stroke();c.restore();
 face(c,p,0,-585,.98,{white:true});c.save();c.translate((p.fx||0),-541);c.strokeStyle=K;c.lineWidth=10;c.lineCap='round';for(const s of[-1,1]){c.beginPath();c.moveTo(s*8,0);c.quadraticCurveTo(s*50,-4,s*66,-24);c.stroke()}c.restore();
 c.fillStyle='#e9e2d4';c.strokeStyle=K;c.lineWidth=16;c.beginPath();c.moveTo(-214,-786);c.bezierCurveTo(-190,-890,40,-920,214,-790);c.bezierCurveTo(90,-836,-60,-836,-214,-786);c.closePath();c.fill();c.stroke();c.strokeStyle='#b3a994';c.lineWidth=8;c.beginPath();c.moveTo(-130,-822);c.quadraticCurveTo(0,-872,130,-826);c.stroke();
 c.restore();if(A.front&&p.over)arm(A.front,1);if(p.rose)rose(c,p.rose.x,p.rose.y,p.rose.r||0);finish(c,p)}
