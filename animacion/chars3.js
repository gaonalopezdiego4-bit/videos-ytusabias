// Mascotas de la "Batalla de Aura" (mismo lienzo que chars.js: 1200x1600, pies en 600,1540, 500 px = 1 unidad)
// Vistas: frente (sentada, patas delanteras libres), lado (camina o corre, mira a la derecha; flip la voltea) y rosca (dormida).
import {start,finish,lerp,cl} from './chars.js';
const K='#17100e',PI=Math.PI,sn=Math.sin;
export const RAZAS={
 toby:{e:'perro',c:'#dc9a50',d:'#b87534',o:'#8a5528',b:'#fbe6c4',parche:'#a5662f',collar:'#d8262f',placa:'TOBY'},
 pelusa:{e:'gato',c:'#9aa0b4',d:'#747a92',o:'#9aa0b4',b:'#d9dce8',ojo:'#8fd06a',rayas:'#6b7088'},
 pancho:{e:'gato',c:'#2b2a36',d:'#17161f',o:'#2b2a36',b:'#ffffff',ojo:'#a6e06a',corbatin:'#d8262f'},
 capuchino:{e:'perro',c:'#efcf9e',d:'#cba36c',o:'#c48a4e',b:'#fff6e2',collar:'#3a78d8'},
 seus:{e:'perro',c:'#4a4a58',d:'#30303c',o:'#26262f',b:'#d8d4cc',collar:'#8a4ae0'},
 leo:{e:'perro',pom:1,c:'#f2a04e',d:'#d67c2c',o:'#c9702a',b:'#ffe6c0',collar:'#3a78d8'},
 // comodín: cambiar colores (y raza) cuando se sepa quién es
 retador:{e:'perro',c:'#fff3e0',d:'#d8c3a8',o:'#6a4632',b:'#ffffff',parche:'#6a4632',collar:'#f2b632'},
 nahual:{e:'gato',c:'#1d1630',d:'#0d0918',o:'#1d1630',b:'#2f2450',ojo:'#ff4030',nahual:1}};
const st=(c,w=17)=>{c.strokeStyle=K;c.lineWidth=w;c.lineJoin='round';c.lineCap='round';c.stroke()};
const el=(c,x,y,a,b,f,w=17,r=0)=>{c.beginPath();c.ellipse(x,y,a,b,r,0,7);c.fillStyle=f;c.fill();if(w)st(c,w)};
const gr=(c,x0,y0,x1,y1,a,b)=>{const g=c.createLinearGradient(x0,y0,x1,y1);g.addColorStop(0,a);g.addColorStop(1,b);return g};
// bola de pelo: elipse con mechones
function pelo(c,x,y,a,b,n,f,t=0,w=18){c.beginPath();for(let i=0;i<=n;i++){const u=i/n*2*PI-PI/2,q=(i-.5)/n*2*PI-PI/2,k=1.2+.03*sn(t*5+i);const X=x+Math.cos(u)*a,Y=y+sn(u)*b;if(i)c.quadraticCurveTo(x+Math.cos(q)*a*k,y+sn(q)*b*k,X,Y);else c.moveTo(X,Y)}c.closePath();c.fillStyle=f;c.fill();st(c,w)}
// pata gruesa con codo: de (x0,y0) a (x1,y1), b = cuánto se dobla
function pata(c,x0,y0,x1,y1,b,col,w=66,garra='#fff',dedos=1){const dx=x1-x0,dy=y1-y0,l=Math.hypot(dx,dy)||1,qx=(x0+x1)/2-dy/l*b,qy=(y0+y1)/2+dx/l*b;c.lineCap='round';c.lineJoin='round';
 for(const[W,C]of[[w+32,K],[w,col]]){c.strokeStyle=C;c.lineWidth=W;c.beginPath();c.moveTo(x0,y0);c.quadraticCurveTo(qx,qy,x1,y1);c.stroke()}
 c.strokeStyle=col;c.lineWidth=w-14;c.beginPath();c.moveTo(x0,y0);c.lineTo(x0*.72,y0-(y1>y0?18:-14));c.stroke();
 if(dedos){const a=Math.atan2(y1-qy,x1-qx);c.save();c.translate(x1,y1);c.rotate(a);el(c,6,0,44,42,garra,15);c.lineWidth=8;for(const s of[-13,13]){c.beginPath();c.moveTo(24,s);c.lineTo(45,s*1.15);c.stroke()}c.restore()}}
function cola(c,x,y,t,r,k=1){if(r.pom){pelo(c,x+92+sn(t)*16*k,y-150,78,92,9,gr(c,0,y-240,0,y-60,'#ffd9a0',r.c),t);return}const w=sn(t)*46*k;const p=()=>{c.beginPath();c.moveTo(x,y);if(r.e==='gato')c.bezierCurveTo(x+150,y+10,x+110+w,y-190,x+165+w*1.5,y-270);else c.bezierCurveTo(x+70,y-10,x+95+w*.6,y-80,x+86+w*1.4,y-170)};c.lineCap='round';p();c.strokeStyle=K;c.lineWidth=r.e==='gato'?66:74;c.stroke();p();c.strokeStyle=r.e==='gato'?r.c:r.o;c.lineWidth=r.e==='gato'?34:42;c.stroke()}
function capa(c,t,v,w0=130,y0=-430){const s=sn(t*7)*26*v,q=sn(t*7+1.3)*34*v;c.beginPath();c.moveTo(-w0,y0);c.bezierCurveTo(-w0-90-60*v,y0+140,-230-120*v+s,-120-90*v,-250-150*v+q,-14-120*v);c.quadraticCurveTo(-110,-40-30*v+s,0,-22);c.quadraticCurveTo(110,-40-30*v-s,250+150*v+s,-14-120*v);c.bezierCurveTo(230+120*v-q,-120-90*v,w0+90+60*v,y0+140,w0,y0);c.closePath();c.fillStyle=gr(c,0,y0,0,0,'#e2303a','#8d1220');c.fill();st(c,18);c.strokeStyle='rgba(60,0,10,.45)';c.lineWidth=10;for(const u of[-1,1]){c.beginPath();c.moveTo(u*150,y0+110);c.quadraticCurveTo(u*190,-190,u*(196+60*v)+s*.5,-70-40*v);c.stroke()}}
function cadenas(c,t){for(const[r,n]of[[112,13],[156,17]]){const sw=sn(t*6+r)*7;for(let i=0;i<=n;i++){const a=PI*i/n,x=Math.cos(a)*r*1.0+sw*sn(a),y=-430+sn(a)*r*.98;c.save();c.translate(x,y);c.rotate(a+PI/2);el(c,0,0,17,12,i%2?'#ffd968':'#eeb02e',8);c.restore()}}
 // hueso de oro
 const sw=sn(t*6+1)*9;c.save();c.translate(sw,-252);c.rotate(sw*.012);c.beginPath();c.roundRect(-46,-13,92,26,8);c.fillStyle='#ffcf45';c.fill();st(c,11);for(const u of[-1,1])for(const v of[-1,1])el(c,u*50,v*14,19,17,'#ffcf45',11);c.fillStyle='#ffcf45';c.fillRect(-48,-9,96,18);c.strokeStyle='#fff6c8';c.lineWidth=7;c.beginPath();c.moveTo(-34,-4);c.lineTo(14,-4);c.stroke();c.restore()}
function gafas(c,x=0,k=1){c.fillStyle='#15131c';for(const s of[-1,1]){c.beginPath();c.moveTo(x+s*10,-22);c.lineTo(x+s*118*k,-34);c.quadraticCurveTo(x+s*126*k,34,x+s*70*k,40);c.quadraticCurveTo(x+s*20,38,x+s*10,-22);c.closePath();c.fill();st(c,12)}c.beginPath();c.moveTo(x-16,-18);c.lineTo(x+16,-18);st(c,18);c.strokeStyle='rgba(255,255,255,.75)';c.lineWidth=9;for(const s of[-1,1]){c.beginPath();c.moveTo(x+s*64*k-18,14);c.lineTo(x+s*64*k+12,-20);c.stroke()}}
// cabeza centrada en 0,0; radio cercano a 165
export function cabeza(c,p,r){const g=r.e==='gato',fx=p.fx||0,fy=p.fy||0,m=p.mouth||{o:0,w:1},ab=p.ojos??1,su=p.susto||0,or=p.oreja||0;
 // orejas
 if(r.pom){for(const s of[-1,1]){c.save();c.translate(s*96,-132);c.rotate(s*(.2+or*.4)+sn((p.t||0)*6+s)*.04);c.beginPath();c.moveTo(-46,40);c.quadraticCurveTo(-16,-92,s*8,-92);c.quadraticCurveTo(30,-84,48,40);c.closePath();c.fillStyle=r.o;c.fill();st(c,17);c.beginPath();c.moveTo(-20,24);c.lineTo(s*5,-54);c.lineTo(24,24);c.closePath();c.fillStyle='#f4a0a0';c.fill();c.restore()}pelo(c,0,10,196,170,15,gr(c,0,-180,0,190,r.c,r.d),p.t||0,19)}
 if(g)for(const s of[-1,1]){c.save();c.translate(s*104,-108);c.rotate(s*(.16+or*.5));c.beginPath();c.moveTo(-62,34);c.lineTo(s*24,-128);c.lineTo(66,34);c.closePath();c.fillStyle=r.c;c.fill();st(c,18);c.beginPath();c.moveTo(-30,22);c.lineTo(s*17,-74);c.lineTo(34,22);c.closePath();c.fillStyle=r.nahual?'#5a2a60':'#f4a0b0';c.fill();c.restore()}
 c.beginPath();c.moveTo(-160,20);c.bezierCurveTo(-176,-128,-92,-176,0,-176);c.bezierCurveTo(92,-176,176,-128,160,20);c.bezierCurveTo(152,112,80,g?128:142,0,g?128:142);c.bezierCurveTo(-80,g?128:142,-152,112,-160,20);c.closePath();if(r.pom){c.save();c.scale(.86,.86);c.fillStyle='#ffc27a';c.fill();c.restore()}else{c.fillStyle=gr(c,-150,-170,120,130,r.c,r.d);c.fill();st(c,19)}
 c.save();c.clip();if(r.parche){el(c,-72+fx,-34+fy,72,78,r.parche,0)}
 if(r.rayas){c.strokeStyle=r.rayas;c.lineWidth=20;c.lineCap='round';for(const x of[-40,0,40]){c.beginPath();c.moveTo(x+fx*.5,-182);c.lineTo(x*.8+fx*.5,-118-(x?0:14));c.stroke()}}
 if(r.corbatin){c.fillStyle='#fff';c.beginPath();c.moveTo(fx,-50);c.quadraticCurveTo(-100+fx,40,-90+fx,150);c.lineTo(90+fx,150);c.quadraticCurveTo(100+fx,40,fx,-50);c.fill()}c.restore();
 c.save();c.translate(fx,fy);
 // ojos
 const ey=-34;if(p.gafas!==1){for(const s of[-1,1]){const a=(p.unOjo!=null)?(s===p.unOjoLado?p.unOjo:0):ab,x=s*68,h=(g?46:44)*(1+su*.35);
   if(a<.12){c.beginPath();c.arc(x,ey-8,34,.35,PI-.35);st(c,13)}else{c.save();if(r.nahual){c.shadowColor='#ff3020';c.shadowBlur=50}el(c,x,ey,g?44:38+su*8,h*a,g?r.ojo:'#fff',14);c.restore();c.save();c.beginPath();c.ellipse(x,ey,g?44:38+su*8,h*a,0,0,7);c.clip();const lx=(p.lx||0)*16,ly=(p.ly||0)*14;if(g)el(c,x+lx,ey+ly,lerp(11,24,p.pup??.3),40,K,0);else el(c,x+lx,ey+ly,su?15:23,su?15:26,K,0);el(c,x+lx+9,ey+ly-14,8,8,'#fff',0);if(p.parpado){c.fillStyle=r.d;c.fillRect(x-60,ey-60,120,60*p.parpado*1.6)}c.restore()}
   if(p.ceja!=null&&!(p.unOjo!=null)){c.beginPath();const b=p.ceja;c.moveTo(x-s*34,ey-62-su*18+(b>0?b*22:0));c.lineTo(x+s*36,ey-66-su*18-(b>0?b*12:b*22));st(c,15)}
   if(p.lagrima){const v=(p.lagrima+(s>0?.4:0))%1;el(c,x+s*18,ey+40+v*110,12,17,'#8fdcff',8)}}}
 // hocico
 if(g){el(c,0,58,64,44,r.corbatin?'#fff':r.b,0);c.beginPath();c.moveTo(-20,30);c.quadraticCurveTo(0,20,20,30);c.quadraticCurveTo(14,52,0,54);c.quadraticCurveTo(-14,52,-20,30);c.closePath();c.fillStyle=r.nahual?'#ff6a5a':'#ff8aa0';c.fill();st(c,9);
  c.strokeStyle=r.corbatin||r.nahual?'#fff':K;c.lineWidth=7;for(const s of[-1,1])for(const k of[-1,0,1]){c.beginPath();c.moveTo(s*70,58+k*14);c.quadraticCurveTo(s*140,48+k*24,s*(200+sn((p.t||0)*3+k)*5),40+k*38);c.stroke()}
  if(m.o>.08){el(c,0,84+m.o*14,26*(m.w||1),10+38*m.o,'#5a1420',11);if(r.nahual||p.colmillos){c.fillStyle='#fff';for(const s of[-1,1]){c.beginPath();c.moveTo(s*20-7,72);c.lineTo(s*20+7,72);c.lineTo(s*18,96);c.fill()}}}else{c.beginPath();c.moveTo(-36,68);c.quadraticCurveTo(-18,86,0,56);c.quadraticCurveTo(18,86,36,68);st(c,10)}}
 else{el(c,0,66,96,70,r.b,13);el(c,0,22,42,29,'#1b1418',9);el(c,-12,12,13,8,'rgba(255,255,255,.75)',0);
  if(m.o>.08){c.beginPath();c.moveTo(-54*(m.w||1),66);c.quadraticCurveTo(0,86,54*(m.w||1),66);c.quadraticCurveTo(46*(m.w||1),80+92*m.o,0,84+96*m.o);c.quadraticCurveTo(-46*(m.w||1),80+92*m.o,-54*(m.w||1),66);c.closePath();c.fillStyle='#6a1522';c.fill();c.save();c.clip();el(c,0,92+82*m.o,34,26,'#ff7a90',0);c.restore();c.closePath();st(c,11)}
  else if(p.triste){c.beginPath();c.arc(0,110,36,PI+.4,-.4);st(c,11)}else{c.beginPath();c.moveTo(0,50);c.lineTo(0,70);c.moveTo(-50,72);c.quadraticCurveTo(-24,102,0,72);c.quadraticCurveTo(24,102,50,72);st(c,11);if(p.lengua){c.beginPath();c.moveTo(-6,90);c.quadraticCurveTo(-8,150+sn((p.t||0)*9)*8,18,152+sn((p.t||0)*9)*8);c.quadraticCurveTo(44,146,40,86);c.closePath();c.fillStyle='#ff7a90';c.fill();st(c,10)}}
  c.fillStyle='rgba(255,110,90,.35)';for(const s of[-1,1])el(c,s*122,40,25,15,'rgba(255,110,90,.35)',0)}
 if(p.gafas>0){c.save();c.translate(0,ey-(1-p.gafas)*120);c.rotate(p.gafasR||0);gafas(c);c.restore()}
 c.restore();
 // orejas caídas del perro, por delante
 if(!g&&!r.pom)for(const s of[-1,1]){const a=s*(.12+or)+sn((p.t||0)*5+s)*.03;c.save();c.translate(s*132,-112);c.rotate(-a);c.beginPath();c.moveTo(-s*34,-26);c.bezierCurveTo(s*30,-60,s*96,0,s*88,110);c.bezierCurveTo(s*84,196,s*18,204,-s*4,140);c.bezierCurveTo(-s*20,80,-s*10,40,-s*34,-26);c.closePath();c.fillStyle=gr(c,0,-40,0,200,r.o,r.e&&r.d);c.fill();st(c,18);c.restore()}
 if(p.barba){c.fillStyle='#fff';c.beginPath();c.moveTo(-100,70);for(let i=0;i<=8;i++)c.quadraticCurveTo(-100+i*25-12,150+sn(i/8*PI)*p.barba*110,-100+i*25,120+sn(i/8*PI)*p.barba*70);c.lineTo(100,70);c.quadraticCurveTo(0,130,-100,70);c.closePath();c.fill();st(c,12)}}
function collar(c,r,y,w){if(r.collar){c.beginPath();c.roundRect(-w,y,2*w,34,16);c.fillStyle=r.collar;c.fill();st(c,14);if(!r.placa)el(c,0,y+44,20,20,'#ffcf45',10);else{c.beginPath();c.roundRect(-44,y+24,88,36,9);c.fillStyle='#ffcf45';c.fill();st(c,10);c.fillStyle=K;c.font='900 27px LF';c.textAlign='center';c.fillText(r.placa,0,y+52)}}
 if(r.corbatin){c.fillStyle=r.corbatin;for(const s of[-1,1]){c.beginPath();c.moveTo(0,y+20);c.lineTo(s*88,y-22);c.lineTo(s*88,y+66);c.closePath();c.fill();st(c,14)}el(c,0,y+22,22,24,r.corbatin,13)}}
function frente(c,p,r){const g=r.e==='gato',A=p.patas||{},t=p.t||0,br=sn(t*3.2)*5;
 cola(c,g?110:120,-84,t*(p.menea??4),r);if(p.capa)capa(c,t,p.viento??.25);
 for(const s of[-1,1]){el(c,s*138,-92,98,86,gr(c,0,-180,0,0,r.c,r.d),18);el(c,s*150,-24,82,34,r.corbatin||!g?'#fff':r.b,16);c.lineWidth=8;for(const k of[-1,1]){c.beginPath();c.moveTo(s*(190)+k*12,-16);c.lineTo(s*(198)+k*13,-2);c.stroke()}}
 c.beginPath();c.moveTo(-108,-450);c.bezierCurveTo(-150,-330,-178-br,-190,-150,-38);c.quadraticCurveTo(0,-4,150,-38);c.bezierCurveTo(178+br,-190,150,-330,108,-450);c.closePath();c.fillStyle=gr(c,-150,-400,150,-60,r.c,r.d);c.fill();st(c,19);el(c,0,-196,88,156,r.b,0);
 if(r.corbatin){c.fillStyle=K;for(const y of[-270,-200,-130]){c.beginPath();c.arc(0,y,9,0,7);c.fill()}}
 const L=A.l||{x:-86,y:-42,b:14},R=A.r||{x:86,y:-42,b:-14},pt=o=>pata(c,o.x<0?-112:112,-372,o.x,o.y,o.b||0,o===L?r.c:r.c,62,r.e==='gato'&&!r.corbatin?r.b:'#fff');
 if(!L.over)pata(c,-112,-372,L.x,L.y,L.b||0,r.c,62,r.b);if(!R.over)pata(c,112,-372,R.x,R.y,R.b||0,r.c,62,r.b);
 if(r.pom)pelo(c,0,-392,150,118,13,gr(c,0,-520,0,-280,r.b,'#ffc98a'),t);else collar(c,r,-468,112);if(p.cadenas)cadenas(c,t);
 c.save();c.translate((p.hx||0),(g?-566:-594)+(p.hy||0)-br*.6);c.rotate(p.head||0);cabeza(c,p,r);if(p.sobreCabeza)p.sobreCabeza(c);c.restore();
 if(L.over)pata(c,-112,-372,L.x,L.y,L.b||0,r.c,62,r.b);if(R.over)pata(c,112,-372,R.x,R.y,R.b||0,r.c,62,r.b);
 if(p.extra)p.extra(c)}
// perfil: paso = fase del ciclo; corre = 0 camina, 1 galopa
function lado(c,p,r){const g=r.e==='gato',t=p.t||0,k=p.corre||0,f=p.paso||0,bob=-Math.abs(sn(f))*(10+34*k),H=g?200:215;c.save();if(p.flip)c.scale(-1,1);c.translate(0,bob);c.rotate(k*sn(f)*.07);
 // cola
 {const w=sn(t*6)*26,q=()=>{c.beginPath();c.moveTo(-226,-H-70);if(g)c.bezierCurveTo(-330,-H-60,-330+w,-H-230,-410+w*1.4,-H-250+k*90);else c.bezierCurveTo(-280,-H-90,-310+w,-H-140,-296+w*1.6,-H-220+k*60)};c.lineCap='round';q();c.strokeStyle=K;c.lineWidth=70;c.stroke();q();c.strokeStyle=g?r.c:r.o;c.lineWidth=38;c.stroke()}
 const leg=(x,ph,back,col)=>{const s=sn(f+ph),q=Math.cos(f+ph),a=lerp(46,150,k)*s,u=Math.max(0,q)*lerp(34,90,k);pata(c,x,-H,x+a,-26-u-bob,(back?-1:1)*(14+30*k)-u*.35*(back?-1:1),col,58,g&&!r.corbatin?r.b:'#fff')};
 const P=k>.5?[0,.5,PI*.9,PI*1.05]:[0,PI,PI*1.5,PI*.5];leg(-165,P[1],1,r.d);leg(165,P[3],0,r.d);
 if(p.capa){const v=.35+.65*k,s1=sn(t*9)*30*v,s2=sn(t*9+1.4)*40*v;c.beginPath();c.moveTo(150,-H-172);c.bezierCurveTo(0,-H-215,-230-120*v,-H-190+s1,-330-190*v,-H-110+s2);c.quadraticCurveTo(-300-120*v,-H-20+s1,-280-140*v,-H+60+s2-60*k);c.bezierCurveTo(-150,-H-10,20,-H-30,170,-H-70);c.closePath();c.fillStyle=gr(c,0,-H-190,0,-H+60,'#e2303a','#8d1220')}
 const cp=p.capa?new Path2D():0;
 if(r.pom){pelo(c,-250,-H-190,80,86,9,gr(c,0,-H-280,0,-H-100,'#ffd9a0',r.c),t);pelo(c,0,-H-50,232,128,17,gr(c,0,-H-190,0,-H+70,r.c,r.d),t,19);pelo(c,130,-H-70,112,118,11,gr(c,0,-H-190,0,-H+60,r.b,'#ffc98a'),t,14)}
 c.save();c.beginPath();c.moveTo(-230,-H-20);c.bezierCurveTo(-262,-H-150,-130,-H-170,0,-H-150);c.bezierCurveTo(120,-H-170,232,-H-170,236,-H-60);c.bezierCurveTo(240,-H+58,150,-H+72,40,-H+48);c.bezierCurveTo(-80,-H+38,-210,-H+90,-230,-H-20);c.closePath();if(!r.pom){c.fillStyle=gr(c,0,-H-160,0,-H+70,r.c,r.d);c.fill();st(c,19)}c.clip();if(!r.pom)el(c,60,-H+76,200,58,r.b,0);if(r.rayas){c.strokeStyle=r.rayas;c.lineWidth=22;for(const x of[-150,-80,-10]){c.beginPath();c.moveTo(x,-H-180);c.lineTo(x-10,-H-92);c.stroke()}}if(r.parche)el(c,-90,-H-90,80,62,r.parche,0);c.restore();
 if(p.capa){const v=.35+.65*k,s1=sn(t*9)*30*v,s2=sn(t*9+1.4)*40*v;c.beginPath();c.moveTo(190,-H-150);c.bezierCurveTo(20,-H-215,-200-120*v,-H-200+s1,-300-170*v,-H-120+s2);c.quadraticCurveTo(-270-120*v,-H-30+s1,-250-120*v,-H+40+s2-70*k);c.bezierCurveTo(-120,-H-20,40,-H-40,190,-H-80);c.closePath();c.fillStyle=gr(c,0,-H-190,0,-H+60,'#e2303a','#8d1220');c.fill();st(c,18)}
 leg(-150,P[0],1,r.c);leg(180,P[2],0,r.c);
 c.save();c.translate(232,-H-190+(p.hy||0)-bob*.35);c.rotate((p.head||0)+sn(f*2)*.03);c.scale(.9,.9);
 if(!r.pom&&(r.collar||r.corbatin)){c.save();c.translate(-36,130);c.rotate(-.35);c.beginPath();c.roundRect(-90,-16,170,34,16);c.fillStyle=r.collar||r.corbatin;c.fill();st(c,14);el(c,70,28,19,19,'#ffcf45',10);c.restore()}
 cabeza(c,{...p,fx:(p.fx||0)+12,t},r);c.restore();if(p.extra)p.extra(c);c.restore()}
// enroscada: duerme; unOjo 0..1 abre un solo ojo
function rosca(c,p,r){const t=p.t||0,b=sn(t*1.9)*(p.quieta?0:1),h=1+b*.028;if(p.flip)c.scale(-1,1);
 c.save();c.scale(1,h);c.beginPath();c.moveTo(-250,-30);c.bezierCurveTo(-310,-250,-120,-350,60,-330);c.bezierCurveTo(280,-310,350,-120,300,-30);c.quadraticCurveTo(20,16,-250,-30);c.closePath();c.fillStyle=gr(c,0,-330,0,0,r.c,r.d);c.fill();st(c,19);c.save();c.clip();if(r.rayas){c.strokeStyle=r.rayas;c.lineWidth=26;c.lineCap='round';for(const x of[20,100,180]){c.beginPath();c.moveTo(x,-360);c.quadraticCurveTo(x+46,-280,x+40,-200);c.stroke()}}c.restore();c.restore();
 // cola que rodea
 {const q=()=>{c.beginPath();c.moveTo(285,-80);c.bezierCurveTo(330,20,60,4,-60,-32+sn(t*2.3)*8)};c.lineCap='round';q();c.strokeStyle=K;c.lineWidth=82;c.stroke();q();c.strokeStyle=r.c;c.lineWidth=48;c.stroke();c.save();q();c.setLineDash([26,60]);c.strokeStyle=r.rayas||r.d;c.lineWidth=46;c.lineCap='butt';c.stroke();c.restore()}
 c.save();c.translate(-170,-168+b*5+(p.hy||0));c.rotate(-.1+(p.head||0));c.scale(.94,.94);cabeza(c,{ojos:0,...p,t},r);c.restore();
 for(const x of[-236,-128]){el(c,x,-24,54,31,r.b,15)}}
export const mascota=n=>(c,p)=>{start(c,p);({frente,lado,rosca}[p.vista||'frente'])(c,p,p.raza||RAZAS[n]);finish(c,p)};
