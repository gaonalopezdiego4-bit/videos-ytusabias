// Llave (hijo de 38 años) y Cerradura (la mamá). Mismo lienzo que chars.js: pies en (600,1540)
import {start,finish,legs,limb,hand,sleeve,face} from './chars.js';
const K='#17100e',PI=Math.PI;
const oro=(c,x0,x1)=>{const g=c.createLinearGradient(x0,0,x1,0);g.addColorStop(0,'#ffe08a');g.addColorStop(.45,'#f0b63c');g.addColorStop(1,'#b8781f');return g};
const bronce=(c,x0,x1)=>{const g=c.createLinearGradient(x0,0,x1,0);g.addColorStop(0,'#f3cf9a');g.addColorStop(.5,'#cf9552');g.addColorStop(1,'#8f5a2c');return g};
const pinta=(c,col,w=13)=>{c.fillStyle=col;c.fill();c.lineWidth=w;c.strokeStyle=K;c.stroke()};
// p.capucha: llega tapado y parece un muchacho. Sin capucha: calvo, bigote, ojeras y corbata floja
export function llave(c,p){start(c,p);c.lineJoin='round';const A=p.arms||{},H=p.capucha;
 legs(c,p,200,62,{fr:H?.95:.8,w:62,col:H?'#33405e':'#5a4a3c',cuff:H?'#33405e':'#7a6650',shoe:H});
 if(!H&&p.walk==null)for(const s of[-1,1]){c.beginPath();c.ellipse(s*88,-10,54,21,0,0,7);pinta(c,'#3b2a22',10)}
 const tela=H?'#3f6fb5':'#a9d3ea',br=(o,s)=>{limb(c,s*96,-560,o.x,o.y,o.b||0);sleeve(c,s*96,-560,o.x,o.y,o.b||0,H?.85:.5,52,tela,H?'#2f5690':'#fff');hand(c,o.x,o.y,o)};
 // morral
 c.beginPath();c.roundRect(-172,-590,110,280,36);pinta(c,H?'#c8452f':'#8a3326');
 if(A.back)br(A.back,-1);
 // dientes de la llave: la barriga que se le sale de la camisa
 c.beginPath();c.moveTo(50,-405);c.lineTo(168,-405);c.lineTo(168,-345);c.lineTo(118,-345);c.lineTo(118,-315);c.lineTo(188,-315);c.lineTo(188,-245);c.lineTo(50,-245);c.closePath();pinta(c,oro(c,40,190));
 c.beginPath();c.roundRect(-84,-430,168,250,20);pinta(c,oro(c,-84,84));c.lineWidth=7;c.strokeStyle='rgba(120,70,10,.55)';c.beginPath();c.moveTo(-26,-400);c.lineTo(-26,-200);c.stroke();
 // cinturón y camisa
 c.beginPath();c.roundRect(-92,-225,184,40,10);pinta(c,H?'#33405e':'#5a4a3c',11);
 c.beginPath();c.moveTo(-104,-610);c.lineTo(104,-610);c.lineTo(H?118:112,H?-300:-378);c.quadraticCurveTo(0,H?-280:-350,H?-118:-108,H?-300:-392);c.closePath();pinta(c,tela);
 if(H){c.lineWidth=8;c.strokeStyle='#e9eef7';for(const s of[-1,1]){c.beginPath();c.moveTo(s*30,-590);c.quadraticCurveTo(s*38,-540,s*28,-490);c.stroke()}c.beginPath();c.roundRect(-66,-430,132,80,22);c.lineWidth=9;c.strokeStyle='#2f5690';c.stroke()}
 else{c.lineWidth=7;c.strokeStyle='#5f93b3';c.beginPath();c.moveTo(0,-600);c.lineTo(0,-370);c.stroke();c.save();c.translate(0,-598);c.rotate(.12+(p.corb||0));c.beginPath();c.moveTo(-22,0);c.lineTo(22,0);c.lineTo(14,38);c.lineTo(34,170);c.lineTo(0,212);c.lineTo(-34,170);c.lineTo(-14,38);c.closePath();pinta(c,'#c8352c',10);c.restore();c.fillStyle='#fff';c.strokeStyle=K;c.lineWidth=9;for(const s of[-1,1]){c.beginPath();c.moveTo(0,-600);c.lineTo(s*78,-624);c.lineTo(s*58,-560);c.closePath();c.fill();c.stroke()}
  c.fillStyle='rgba(150,70,20,.55)';c.beginPath();c.ellipse(-58,-450,17,12,.4,0,7);c.fill()}
 c.lineWidth=20;c.strokeStyle=H?'#8f2c1e':'#5f2218';c.beginPath();c.moveTo(-70,-600);c.quadraticCurveTo(-92,-500,-84,-400);c.stroke();
 // cabeza: el ojo redondo de la llave, con argolla y llavero
 c.save();c.translate(0,-800);c.rotate(p.head||0);
 if(H){c.beginPath();c.moveTo(-150,190);c.quadraticCurveTo(-270,60,-228,-90);c.quadraticCurveTo(-160,-262,0,-262);c.quadraticCurveTo(160,-262,228,-90);c.quadraticCurveTo(270,60,150,190);c.closePath();pinta(c,'#3f6fb5')}
 else{c.save();c.translate(0,-238);c.beginPath();c.arc(0,-26,52,0,7);c.lineWidth=28;c.strokeStyle=K;c.stroke();c.lineWidth=12;c.strokeStyle='#cfd6de';c.stroke();c.restore();c.beginPath();c.roundRect(-52,-236,104,60,20);pinta(c,oro(c,-52,52))}
 c.beginPath();c.arc(0,0,H?186:200,0,7);pinta(c,H?'#2a2348':oro(c,-200,200),15);
 if(H){c.save();c.beginPath();c.arc(0,0,180,0,7);c.clip();c.fillStyle='rgba(12,8,34,.72)';c.fillRect(-200,-200,400,400);c.restore()}
 else{c.fillStyle='rgba(255,255,255,.6)';c.beginPath();c.ellipse(-88,-124,40,17,-.6,0,7);c.fill();
  // pelo solo a los lados y tres pelos arriba
  for(const s of[-1,1]){c.beginPath();c.moveTo(s*166,-108);c.quadraticCurveTo(s*236,-78,s*222,-6);c.quadraticCurveTo(s*226,46,s*184,66);c.quadraticCurveTo(s*196,-20,s*166,-108);c.closePath();pinta(c,'#3b2a22',10)}
  c.lineWidth=9;c.strokeStyle='#3b2a22';c.lineCap='round';for(const q of[-1,0,1]){c.beginPath();c.moveTo(q*22,-186);c.quadraticCurveTo(q*40+18,-214,q*58+26,-196);c.stroke()}
  // ojeras y cachetes
  c.lineWidth=7;c.strokeStyle='rgba(130,70,20,.7)';for(const s of[-1,1]){c.beginPath();c.arc(s*68+(p.fx||0),-12,52,PI*.24,PI*.76);c.stroke()}c.fillStyle='rgba(235,110,80,.35)';for(const s of[-1,1]){c.beginPath();c.arc(s*128,66,25,0,7);c.fill()}}
 if(!H){c.save();c.translate(50,-262);c.rotate(-.75+(p.llavero||0));c.lineWidth=9;c.strokeStyle=K;c.beginPath();c.moveTo(0,0);c.lineTo(0,78);c.stroke();c.translate(0,48);c.scale(1.25,1.25);c.beginPath();c.moveTo(0,112);c.bezierCurveTo(-74,58,-46,8,0,34);c.bezierCurveTo(46,8,74,58,0,112);pinta(c,'#ff5a7a',9);c.fillStyle='#fff';c.font='900 21px LF';c.textAlign='center';c.fillText('MAMÁ',0,66);c.restore()}
 face(c,{...p,eye:{big:H?1.05:1,...p.eye},mouth:{...p.mouth}},0,-26,1.08,{white:1});
 if(!H){c.save();c.translate((p.fx||0)*1.08,34);c.beginPath();c.moveTo(0,-6);c.bezierCurveTo(-26,-30,-78,-20,-88,18);c.bezierCurveTo(-56,14,-26,24,0,14);c.bezierCurveTo(26,24,56,14,88,18);c.bezierCurveTo(78,-20,26,-30,0,-6);pinta(c,'#3b2a22',7);c.restore()}
 c.restore();if(A.front)br(A.front,1);finish(c,p)}
// Cerradura: placa de bronce, el hueco de la llave es la boca. Levantadora, moña y chancla
export function cerradura(c,p){start(c,p);c.lineJoin='round';const A=p.arms||{},o=p.mouth?.o||0;
 legs(c,p,150,70,{fr:.5,w:50,col:'#e9b8c9',cuff:'#fff'});for(const s of[-1,1])if(p.walk==null){c.beginPath();c.ellipse(s*88,-10,56,22,0,0,7);pinta(c,'#5fb7c9',10)}
 const br=(q,s)=>{limb(c,s*188,-500,q.x,q.y,q.b||0);sleeve(c,s*188,-500,q.x,q.y,q.b||0,.6,70,'#e86a94','#ffd9e6');if(q.chancla){c.save();c.translate(q.x,q.y);c.rotate(q.r??.3);c.beginPath();c.roundRect(-34,-160,68,180,34);pinta(c,'#5fb7c9',11);c.lineWidth=13;c.strokeStyle='#f2c14e';c.beginPath();c.moveTo(-24,-70);c.quadraticCurveTo(0,-128,24,-70);c.stroke();c.restore()}hand(c,q.x,q.y,q)};
 if(A.back)br(A.back,-1);
 // moña
 c.beginPath();c.arc(0,-1010,74,0,7);pinta(c,'#6f6a78');c.lineWidth=7;c.strokeStyle='#a9a4b4';c.beginPath();c.arc(0,-1010,44,.4,4.6);c.stroke();c.beginPath();c.moveTo(-190,-830);c.quadraticCurveTo(-170,-985,0,-985);c.quadraticCurveTo(170,-985,190,-830);c.closePath();pinta(c,'#6f6a78');
 // placa
 c.beginPath();c.roundRect(-206,-930,412,800,96);pinta(c,bronce(c,-206,206),15);c.beginPath();c.roundRect(-176,-900,352,740,72);c.lineWidth=7;c.strokeStyle='rgba(90,50,15,.5)';c.stroke();
 c.save();c.translate(0,-878);c.beginPath();c.arc(0,0,22,0,7);pinta(c,'#e9c48c',8);c.rotate(.6);c.beginPath();c.moveTo(-14,0);c.lineTo(14,0);c.lineWidth=7;c.stroke();c.restore();
 // levantadora
 c.beginPath();c.moveTo(-216,-520);c.lineTo(216,-520);c.lineTo(236,-128);c.quadraticCurveTo(0,-96,-236,-128);c.closePath();pinta(c,'#e86a94');c.save();c.clip();c.fillStyle='#ffc2d6';for(let i=0;i<14;i++){const x=-200+(i*137)%410,y=-480+(i*83)%340;for(let k=0;k<5;k++){c.beginPath();c.arc(x+Math.cos(k*1.257)*13,y+Math.sin(k*1.257)*13,9,0,7);c.fill()}}c.restore();
 c.beginPath();c.moveTo(-120,-522);c.lineTo(6,-330);c.lineTo(126,-522);c.closePath();pinta(c,bronce(c,-120,120),12);c.lineWidth=26;c.strokeStyle=K;c.beginPath();c.moveTo(-228,-316);c.lineTo(228,-316);c.stroke();c.lineWidth=12;c.strokeStyle='#ffd9e6';c.stroke();c.beginPath();c.ellipse(-40,-316,34,20,.5,0,7);pinta(c,'#ffd9e6',9);c.beginPath();c.ellipse(26,-316,34,20,-.5,0,7);pinta(c,'#ffd9e6',9);
 // cara; boca = hueco de la llave
 c.fillStyle='rgba(225,90,60,.35)';for(const s of[-1,1]){c.beginPath();c.arc(s*138,-648,28,0,7);c.fill()}
 c.save();c.beginPath();c.rect(-300,-960,600,300);c.clip();face(c,{...p,mouth:{o:0,w:.01}},0,-744,1.12,{white:1});c.restore();
 c.save();c.translate((p.fx||0),-640);const w=1+.25*o,h=.62+.75*o;c.scale(w,h);c.beginPath();c.arc(0,0,38,PI*.72,PI*2.28);c.lineTo(38,86);c.lineTo(-38,86);c.closePath();c.fillStyle='#2a0d10';c.fill();c.lineWidth=11;c.strokeStyle=K;c.stroke();c.restore();
 if(p.gafas!==0){c.lineWidth=9;c.strokeStyle='#7a2f4a';for(const s of[-1,1]){c.beginPath();c.ellipse(s*70+(p.fx||0),-736,60,52,0,0,7);c.stroke()}c.beginPath();c.moveTo(-10,-742);c.lineTo(10,-742);c.stroke()}
 if(A.front)br(A.front,1);finish(c,p)}
