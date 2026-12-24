// Personajes de "El reemplazo": el celular nuevo y los cinco de antes (mismo lienzo que chars.js)
import {start,finish,limb,hand,sleeve,legs,face,lerp,cl} from './chars.js';
const K='#17100e',PI=Math.PI;
// el copete de la familia, apoyado en (x,y) y de ancho w; k = cuánto ha salido (0 a 1.2)
export const copete=(c,x,y,w,k=1)=>{if(k<=.02)return;c.save();c.translate(x,y);c.scale(w/290*(.5+.5*Math.min(k,1)),w/290*k);c.translate(0,778);c.lineJoin='round';c.fillStyle='#2a1a14';c.strokeStyle=K;c.lineWidth=16;c.beginPath();c.moveTo(-140,-778);c.bezierCurveTo(-190,-880,-60,-930,20,-880);c.bezierCurveTo(70,-930,190,-890,150,-778);c.bezierCurveTo(90,-822,-30,-822,-140,-778);c.closePath();c.fill();c.stroke();c.strokeStyle='#6b4636';c.lineWidth=9;c.lineCap='round';c.beginPath();c.moveTo(-104,-820);c.quadraticCurveTo(-60,-880,10,-852);c.moveTo(40,-848);c.quadraticCurveTo(90,-880,122,-826);c.stroke();c.restore()};
const bigote=(c,x,y,k)=>{c.save();c.translate(x,y);c.scale(k,k);c.fillStyle=K;c.beginPath();c.moveTo(0,-6);c.bezierCurveTo(-24,-24,-52,-12,-72,-22);c.bezierCurveTo(-60,10,-22,12,0,4);c.bezierCurveTo(22,12,60,10,72,-22);c.bezierCurveTo(52,-12,24,-24,0,-6);c.fill();c.restore()};
// curita en la pantalla del Celular
export const curita=(c)=>{c.save();c.translate(92,-640);c.rotate(-.6);c.lineJoin='round';c.strokeStyle=K;c.lineWidth=8;c.fillStyle='#f0b98a';c.beginPath();c.roundRect(-52,-17,104,34,17);c.fill();c.stroke();c.fillStyle='#ffe2c4';c.fillRect(-17,-13,34,26);c.fillStyle='#b9774a';for(const x of[-36,-28,28,36])for(const y of[-5,5]){c.beginPath();c.arc(x,y,2.6,0,7);c.fill()}c.restore()};
// Nuevo: delgado, marco de titanio, chaqueta plateada, gafas en la frente y tenis blancos. cop = copete heredado
export function nuevo(c,p){start(c,p);const A=p.arms||{},JK='#dfe6f2',JD='#8fa0bd',on=p.on??1;legs(c,p,190,70,{fr:.5,w:48,col:'#f4f6fb',cuff:'#26d0c4'});
 const arm=(o,s)=>{limb(c,s*150,-420,o.x,o.y,o.b);sleeve(c,s*150,-420,o.x,o.y,o.b,.7,56,JK,'#26d0c4');hand(c,o.x,o.y,o)};if(A.back)arm(A.back,-1);if(A.front&&!p.over)arm(A.front,1);
 c.save();c.translate(0,-180);c.rotate(p.head||0);c.translate(0,180);c.lineJoin='round';c.strokeStyle=K;c.lineWidth=19;
 c.beginPath();c.roundRect(-172,-850,344,670,72);const g=c.createLinearGradient(-172,-850,172,-180);for(const[a,k]of[[0,'#ffffff'],[.3,'#ffd7a0'],[.5,'#fff6e4'],[.72,'#d79a4a'],[1,'#fff0d0']])g.addColorStop(a,k);c.fillStyle=g;c.fill();c.stroke();
 c.beginPath();c.roundRect(-150,-828,300,626,54);const q=c.createLinearGradient(-150,-828,150,-202);if(p.low){q.addColorStop(0,'#ffc8ae');q.addColorStop(1,'#e2604e')}else{q.addColorStop(0,'#7df3e6');q.addColorStop(.5,'#8f9bff');q.addColorStop(1,'#ff7ad0')}c.fillStyle=on>.1?q:'#12131c';c.fill();c.lineWidth=9;c.stroke();
 c.save();c.clip();for(const s of[-1,1]){c.fillStyle=JK;c.lineWidth=13;c.beginPath();c.moveTo(s*160,-190);c.lineTo(s*160,-430);c.lineTo(s*84,-430);c.lineTo(s*14,-196);c.closePath();c.fill();c.stroke();c.strokeStyle=JD;c.lineWidth=9;for(let i=0;i<4;i++){c.beginPath();c.moveTo(s*160,-390+i*52);c.lineTo(s*(66-i*13),-376+i*52);c.stroke()}c.strokeStyle=K}
 c.fillStyle='#17181f';c.beginPath();c.moveTo(-70,-430);c.lineTo(70,-430);c.lineTo(8,-200);c.lineTo(-8,-200);c.closePath();c.globalCompositeOperation='destination-over';c.fill();c.globalCompositeOperation='source-over';c.strokeStyle='rgba(255,255,255,.6)';c.lineWidth=26;const u=((p.t||0)*.55)%1.6;c.beginPath();c.moveTo(-330+520*u,-190);c.lineTo(-130+520*u,-840);c.stroke();c.restore();
 // isla de la cámara y batería
 c.fillStyle=K;c.beginPath();c.roundRect(-34,-812,68,22,11);c.fill();const b=p.bat??1;c.lineWidth=7;c.fillStyle='#fff';c.beginPath();c.roundRect(54,-786,62,32,8);c.fill();c.stroke();c.fillStyle=b<.2?'#ff3b30':'#4cd964';c.fillRect(60,-780,50*Math.max(.1,b),20);
 if(on>.05){face(c,p,0,-580,.94,{white:true});if(p.cop>.05)bigote(c,(p.fx||0)*.94,-538+(p.fy||0)*.94,Math.min(1.1,p.cop))}
 // gafas en la frente
 if(!p.sinGafas){c.save();c.translate((p.fx||0)*.5,-722);c.lineWidth=11;c.strokeStyle=K;for(const s of[-1,1]){c.beginPath();c.roundRect(s*58-48,-24,96,50,20);const z=c.createLinearGradient(0,-24,0,26);z.addColorStop(0,'#3a2a78');z.addColorStop(1,'#ff5fb0');c.fillStyle=z;c.fill();c.stroke();c.strokeStyle='#fff';c.lineWidth=6;c.beginPath();c.moveTo(s*58-26,8);c.lineTo(s*58-8,-12);c.stroke();c.strokeStyle=K;c.lineWidth=11}c.beginPath();c.moveTo(-12,-4);c.lineTo(12,-4);c.stroke();c.restore()}
 copete(c,0,-838,290,p.cop||0);c.restore();if(A.front&&p.over)arm(A.front,1);finish(c,p)}
// Los de antes: mod 0 (con botón) a 4 (ladrillo con antena)
const MOD=[{w:300,h:560,c:['#f7f7fa','#b9bccb'],s:[-118,-690,236,360]},{w:310,h:520,c:['#3a3350','#1d1830'],s:[-120,-655,240,230]},{w:270,h:500,c:['#f07aa6','#b03a6c'],s:[-104,-640,208,230]},{w:260,h:540,c:['#5a78b8','#2b4380'],s:[-100,-672,200,220]},{w:280,h:600,c:['#6b6a5e','#3c3b33'],s:[-104,-700,208,190]}];
export function antiguo(c,p){start(c,p);const M=MOD[p.mod],A=p.arms||{},top=-180-M.h;legs(c,p,190,62,{fr:.0001,w:1,col:M.c[1]});
 const arm=(o,s)=>{limb(c,s*(M.w/2-14),-400,o.x,o.y,o.b);hand(c,o.x,o.y,o)};if(A.back)arm(A.back,-1);if(A.front)arm(A.front,1);c.lineJoin='round';c.strokeStyle=K;
 if(p.mod===4){c.lineWidth=13;c.fillStyle='#2b2a25';c.beginPath();c.roundRect(76,top-150,34,190,14);c.fill();c.stroke()}
 c.lineWidth=18;c.beginPath();c.roundRect(-M.w/2,top,M.w,M.h,p.mod===4?26:54);const g=c.createLinearGradient(-150,0,150,0);g.addColorStop(0,M.c[0]);g.addColorStop(1,M.c[1]);c.fillStyle=g;c.fill();c.stroke();
 const[sx,sy,sw,sh]=M.s;c.lineWidth=11;c.beginPath();c.roundRect(sx,sy,sw,sh,p.mod>2?14:20);const q=c.createLinearGradient(0,sy,0,sy+sh);if(p.mod>2){q.addColorStop(0,'#c9e08a');q.addColorStop(1,'#8fb04e')}else{q.addColorStop(0,'#cfeaff');q.addColorStop(1,'#7fb0e0')}c.fillStyle=q;c.fill();c.stroke();
 const tecla=(x,y,w,h)=>{c.lineWidth=6;c.fillStyle=p.mod===1?'#d9d4ea':'#fff6e0';c.beginPath();c.roundRect(x-w/2,y-h/2,w,h,9);c.fill();c.stroke()};
 if(p.mod===0){c.lineWidth=9;c.fillStyle='#eceef5';c.beginPath();c.arc(0,-262,38,0,7);c.fill();c.stroke()}
 else if(p.mod===1)for(let j=0;j<4;j++)for(let i=0;i<7;i++)tecla(-102+i*34,-378+j*42,26,30);
 else{const y0=sy+sh+48;for(let j=0;j<4;j++)for(let i=0;i<3;i++)tecla(-62+i*62,y0+j*46,46,32)}
 face(c,p,0,sy+sh*.44,p.mod===0?.82:.72,{white:true});bigote(c,(p.fx||0)*.75,sy+sh*.44+34,.72);copete(c,p.mod===4?-20:0,top+14,M.w*.93,p.cop??1);finish(c,p)}
// mano gigante del dueño (manga de piyama), en píxeles de pantalla: cierra k 0..1 sobre lo que haya en (x,y)
export const manota=(X,x,y,s,rot,k,antes)=>{X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);X.lineJoin=X.lineCap='round';X.strokeStyle=K;const SK='#e9ae82';
 if(antes){X.lineWidth=16;X.fillStyle='#4a7fd0';X.beginPath();X.moveTo(-150,-420);X.lineTo(-170,-2600);X.lineTo(170,-2600);X.lineTo(150,-420);X.closePath();X.fill();X.stroke();X.fillStyle='#fff';for(let i=0;i<9;i++){X.beginPath();X.arc((i%2?60:-60),-520-i*150,24,0,7);X.fill()}X.fillStyle='#f4efe2';X.beginPath();X.roundRect(-176,-470,352,90,30);X.fill();X.stroke();X.fillStyle=SK;X.beginPath();X.moveTo(-118,-390);X.bezierCurveTo(-210,-250,-210,-120,-130,-60);X.lineTo(130,-60);X.bezierCurveTo(210,-120,210,-250,118,-390);X.closePath();X.fill();X.stroke()}
 else{for(let i=0;i<4;i++){X.save();X.translate(-120+i*78,-120+(i===0||i===3?-14:0));X.rotate(lerp((i-1.5)*-.22,0,k));const L=lerp(250,190,k);X.lineWidth=15;X.fillStyle=SK;X.beginPath();X.roundRect(-38,0,76,L,38);X.fill();X.stroke();X.fillStyle='#ffd9bd';X.lineWidth=8;X.beginPath();X.roundRect(-22,L-62,44,46,18);X.fill();X.stroke();X.restore()}}
 X.restore()};
