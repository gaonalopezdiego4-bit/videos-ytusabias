// Los poderes del barrio: al usarlos se sale del dibujo (2D) y se entra a otra dimensión, modelada en 3D.
// hoja(): el mundo dibujado hecho de fichas que se rompen o se arman · Celular 3D con alas de "modo avión" · tunel()
import {T,S,R,cam,X,W,H,PI,cv,hsh,look,text,hemi,sun,pt,tono} from './motor.js';
import {lerp,cl,ease,spring} from './chars.js';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
export const O=200; // la dimensión vive lejos del barrio
export const D=new T.Group();D.position.set(O,0,0);D.visible=false;S.add(D);
export const phy=(c,o={})=>new T.MeshPhysicalMaterial({color:c,roughness:.28,metalness:.1,clearcoat:.7,clearcoatRoughness:.15,envMapIntensity:1.5,...o});
export const neo=(c,k=2)=>new T.MeshStandardMaterial({color:'#000',emissive:c,emissiveIntensity:k});
export const M=(g,m,x=0,y=0,z=0,p=D,r)=>{const k=new T.Mesh(g,m);k.position.set(x,y,z);if(r)k.rotation.set(...r);p.add(k);return k};
export const ext=(f,d,b=.012,seg=4)=>{const s=new T.Shape();f(s);const g=new T.ExtrudeGeometry(s,{depth:d,bevelEnabled:true,bevelSize:b,bevelThickness:b,bevelSegments:seg,curveSegments:18});g.translate(0,0,-d/2);return g};
export const tubo=(pts,r,n=24)=>new T.TubeGeometry(new T.CatmullRomCurve3(pts.map(p=>new T.Vector3(...p))),n,r,14);
// ---------- túnel
const tm=new T.ShaderMaterial({side:T.BackSide,fog:false,toneMapped:false,uniforms:{ca:{value:new T.Color()},cb:{value:new T.Color()},cc:{value:new T.Color()},cf:{value:new T.Color()},tem:{value:0},t:{value:0},mal:{value:0},v:{value:0}},vertexShader:'varying vec3 p;varying float d;void main(){p=position;vec4 q=modelViewMatrix*vec4(position,1.);d=-q.z;gl_Position=projectionMatrix*q;}',
 fragmentShader:`varying vec3 p;varying float d;uniform float t,mal,v,tem;uniform vec3 ca,cb,cc,cf;
 float h(vec2 q){return fract(sin(dot(q,vec2(127.1,311.7)))*43758.5);}
 float n(vec2 q){vec2 i=floor(q),f=fract(q);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
 float fb(vec2 q){float s=0.,a=.5;for(int i=0;i<5;i++){s+=a*n(q);q=q*2.03+7.1;a*=.5;}return s;}
 void main(){float a=atan(p.y,p.x),z=p.z+v;vec2 c=vec2(cos(a+z*.09),sin(a+z*.09))*2.2;float w=fb(c+vec2(z*.16,-z*.11)+fb(c*1.4+t*.3)*1.6);
 vec3 A=mix(vec3(.05,.02,.20),vec3(.16,.0,.03),mal),B=mix(vec3(.42,.08,.85),vec3(.85,.08,.10),mal),C=mix(vec3(.05,.75,1.),vec3(1.,.45,.08),mal);
 A=mix(A,ca,tem);B=mix(B,cb,tem);C=mix(C,cc,tem);vec3 k=mix(A,B,smoothstep(.25,.7,w));k+=C*pow(smoothstep(.45,.85,w),2.)*1.1;
 float g=abs(fract((a/6.28318+z*.02)*12.)-.5);k+=C*.5*smoothstep(.03,.0,g)*(.5+.5*sin(z*1.2));
 float s=step(.986,h(floor(vec2(a*34.,z*2.6))));k+=s*vec3(1.);
 float far=smoothstep(8.,42.,d);k=mix(k,mix(mix(vec3(.75,.93,1.),vec3(1.,.55,.35),mal),cf,tem),far*far);gl_FragColor=vec4(k,1.);}`});
const tun=M(new T.CylinderGeometry(6,6,110,72,1,true),tm);tun.geometry.rotateX(PI/2);const fin=[-1,1].map(q=>M(new T.CircleGeometry(6.2,48),new T.MeshBasicMaterial({color:'#dff4ff',toneMapped:false,fog:false,side:T.DoubleSide}),0,0,q*46));
// ---------- bloques metálicos, aros y rayas de velocidad
const NB=190,blo=new T.InstancedMesh(new RoundedBoxGeometry(1,1,1,3,.12),phy('#fff',{metalness:.75,roughness:.22}),NB);D.add(blo);blo.frustumCulled=false;for(let i=0;i<NB;i++)blo.setColorAt(i,new T.Color(['#5a2fd0','#2b1f86','#1f8fd6','#c02a9a','#352a70'][i%5]));
const NS=130,ray=new T.InstancedMesh(new T.CapsuleGeometry(.014,1,3,6).rotateX(PI/2),new T.MeshBasicMaterial({color:'#d8f6ff',transparent:true,opacity:.85,toneMapped:false}),NS);D.add(ray);ray.frustumCulled=false;
const aros=Array.from({length:7},(_,i)=>M(new T.TorusGeometry(3.5,.075,14,90),neo(['#ff3fb4','#2fd6ff','#8a5aff'][i%3],1.5)));
// ---------- iconos que flotan
const ico=[];{const K=(p,...r)=>{const g=new T.Group();D.add(g);p(g);ico.push(g)};
 const cor=s=>{s.moveTo(0,-.30);s.bezierCurveTo(-.55,.08,-.27,.42,0,.16);s.bezierCurveTo(.27,.42,.55,.08,0,-.30)};
 const bur=s=>{s.moveTo(-.3,-.12);s.lineTo(-.2,-.12);s.lineTo(-.26,-.32);s.lineTo(-.02,-.14);s.lineTo(.3,-.14);s.quadraticCurveTo(.4,-.14,.4,-.04);s.lineTo(.4,.2);s.quadraticCurveTo(.4,.3,.3,.3);s.lineTo(-.3,.3);s.quadraticCurveTo(-.4,.3,-.4,.2);s.lineTo(-.4,-.04);s.quadraticCurveTo(-.4,-.12,-.3,-.12)};
 const ra=s=>{[[.08,.42],[-.2,-.04],[-.02,-.04],[-.09,-.42],[.2,.08],[.02,.08]].forEach(([x,y],i)=>i?s.lineTo(x,y):s.moveTo(x,y));s.closePath()};
 for(let r=0;r<2;r++){K(g=>M(ext(cor,.14,.05,6),phy('#ff2f5c'),0,0,0,g));
 K(g=>{M(ext(bur,.14,.04,6),phy('#27c964'),0,0,0,g);for(const x of[-.18,0,.18])M(new T.SphereGeometry(.052,16,12),phy('#fff'),x,.09,.13,g)});
 K(g=>M(ext(ra,.12,.03),phy('#ffc21a',{emissive:'#ff9a00',emissiveIntensity:.35}),0,0,0,g));
 K(g=>{for(const q of[.16,.29,.42])M(new T.TorusGeometry(q,.045,12,30,PI/2),phy('#35b8ff'),0,-.2,0,g,[0,0,PI/4]);M(new T.SphereGeometry(.07,18,14),phy('#35b8ff'),0,-.18,0,g)});
 K(g=>{for(const x of[-.16,.18]){M(new T.SphereGeometry(.12,20,16),phy('#ff8a1f'),x,-.24,0,g).scale.set(1.2,.85,.8);M(new T.CylinderGeometry(.028,.028,.55,12),phy('#ff8a1f'),x+.11,.02,0,g)}M(new RoundedBoxGeometry(.4,.11,.07,3,.02),phy('#ff8a1f'),.12,.28,0,g)})}}
// ---------- Celular en 3D
export const C=new T.Group();const Cu=new T.Group();D.add(C);C.add(Cu);
const cue=phy('#23273a',{metalness:.85,roughness:.22,clearcoat:1}),cuero=phy('#7a3b22',{roughness:.42,clearcoat:.45}),cuero2=phy('#4a1f0e',{roughness:.45,clearcoat:.35}),oro=phy('#ffc13a',{metalness:1,roughness:.16}),jean=phy('#2f3f74',{roughness:.8,clearcoat:0}),negro=phy('#17131a',{roughness:.3}),blanco=phy('#fffdf6',{roughness:.18}),pelo=phy('#2c1810',{roughness:.36,clearcoat:.6}),rojo=phy('#e8382f');
M(new RoundedBoxGeometry(.72,1.22,.2,8,.095),cue,0,0,0,Cu);
const sc=document.createElement('canvas');sc.width=512;sc.height=940;const sg=sc.getContext('2d'),sT=new T.CanvasTexture(sc);sT.colorSpace=T.SRGBColorSpace;sT.anisotropy=8;let sk='';
const pan=(bat)=>{const b=Math.round(bat*100),k=b+'';if(k===sk)return;sk=k;const lo=b<20,q=sg.createLinearGradient(0,0,0,940);q.addColorStop(0,lo?'#ffb49c':'#7fdcff');q.addColorStop(1,lo?'#d8402f':'#1c6fe0');sg.fillStyle=q;sg.fillRect(0,0,512,940);sg.fillStyle='rgba(255,255,255,.28)';sg.beginPath();sg.moveTo(0,330);sg.lineTo(230,0);sg.lineTo(330,0);sg.lineTo(0,480);sg.fill();sg.fillStyle='#17131a';sg.font='900 62px LF';sg.textAlign='right';sg.fillText(b+'%',318,86);sg.beginPath();sg.roundRect(334,38,132,58,14);sg.fill();sg.fillRect(468,54,10,26);sg.fillStyle='#fff';sg.beginPath();sg.roundRect(341,45,118,44,9);sg.fill();sg.fillStyle=lo?'#ff2a1f':'#2fc951';sg.beginPath();sg.roundRect(345,49,110*Math.max(.07,bat),36,7);sg.fill();sT.needsUpdate=true};
{const s=new T.Shape(),w=.305,h=.555,r=.07;s.moveTo(-w+r,-h);s.lineTo(w-r,-h);s.quadraticCurveTo(w,-h,w,-h+r);s.lineTo(w,h-r);s.quadraticCurveTo(w,h,w-r,h);s.lineTo(-w+r,h);s.quadraticCurveTo(-w,h,-w,h-r);s.lineTo(-w,-h+r);s.quadraticCurveTo(-w,-h,-w+r,-h);const g=new T.ShapeGeometry(s,12),p=g.attributes.position,u=g.attributes.uv;for(let i=0;i<p.count;i++)u.setXY(i,p.getX(i)/(2*w)+.5,p.getY(i)/(2*h)+.5);M(g,new T.MeshPhysicalMaterial({color:'#000',emissive:'#fff',emissiveMap:sT,emissiveIntensity:.92,roughness:.12,clearcoat:.5,envMapIntensity:.25}),0,0,.103,Cu)}
// chaqueta, camisa y cadena
{const s=new T.Shape();M(ext(s=>{s.moveTo(-.33,-.585);s.lineTo(-.36,-.12);s.lineTo(.36,-.12);s.lineTo(.33,-.585);s.closePath()},.1,.03),cuero,0,0,-.09,Cu);
 for(const q of[-1,1]){M(ext(s=>{s.moveTo(q*.37,-.6);s.lineTo(q*.385,-.13);s.lineTo(q*.19,-.10);s.lineTo(q*.05,-.6);s.closePath()},.04,.036),cuero,0,0,.13,Cu);M(ext(s=>{s.moveTo(q*.19,-.09);s.lineTo(q*.27,-.33);s.lineTo(q*.16,-.32);s.lineTo(q*.07,-.52);s.closePath()},.03,.014),cuero2,0,0,.185,Cu);M(new RoundedBoxGeometry(.09,.47,.3,4,.03),cuero,q*.365,-.36,.0,Cu)}
 M(ext(s=>{s.moveTo(-.16,-.58);s.lineTo(-.19,-.17);s.lineTo(0,-.42);s.lineTo(.19,-.17);s.lineTo(.16,-.58);s.closePath()},.03,.008),blanco,0,0,.12,Cu);
 M(tubo([[-.15,-.16,.17],[-.08,-.30,.19],[0,-.35,.2],[.08,-.30,.19],[.15,-.16,.17]],.013),oro,0,0,0,Cu);M(new T.CylinderGeometry(.042,.042,.018,28).rotateX(PI/2),oro,0,-.375,.205,Cu)}
// espalda: cámaras y avión dorado
M(new RoundedBoxGeometry(.26,.28,.05,5,.05),negro,-.17,.4,-.115,Cu);for(const[x,y]of[[-.22,.46],[-.12,.46],[-.17,.35]])M(new T.CylinderGeometry(.045,.045,.03,28).rotateX(PI/2),phy('#3a4a8a',{metalness:.6,roughness:.05}),x,y,-.145,Cu);
const avion=s=>{[[0,.3],[.045,.22],[.045,.09],[.3,-.06],[.3,-.12],[.045,-.05],[.035,-.2],[.1,-.26],[.1,-.3],[0,-.27],[-.1,-.3],[-.1,-.26],[-.035,-.2],[-.045,-.05],[-.3,-.12],[-.3,-.06],[-.045,.09],[-.045,.22]].forEach(([x,y],i)=>i?s.lineTo(x,y):s.moveTo(x,y));s.closePath()};
{const a=M(ext(avion,.02,.008),oro,0,-.34,-.185,Cu);a.scale.setScalar(.6)}
// cara
const ojo=[-1,1].map(q=>{const g=new T.Group();g.position.set(q*.117,.135,.115);Cu.add(g);M(new T.SphereGeometry(1,32,24),blanco,0,0,0,g).scale.set(.082,.1,.055);const pu=M(new T.SphereGeometry(1,24,18),negro,0,0,.046,g);pu.scale.set(.038,.047,.018);M(new T.SphereGeometry(.013,12,10),new T.MeshBasicMaterial({color:'#fff',toneMapped:false}),.014,.02,.066,g);return{g,pu}});
const ceja=[-1,1].map(q=>M(new T.CapsuleGeometry(.021,.12,8,16).rotateZ(PI/2),pelo,q*.12,.29,.135,Cu));
M(ext(s=>{s.moveTo(0,.012);s.bezierCurveTo(-.05,.05,-.1,.025,-.15,.055);s.bezierCurveTo(-.125,-.03,-.045,-.035,0,-.012);s.bezierCurveTo(.045,-.035,.125,-.03,.15,.055);s.bezierCurveTo(.1,.025,.05,.05,0,.012)},.03,.016,6),pelo,0,.035,.135,Cu);
const boca=new T.Group();boca.position.set(0,-.035,.112);Cu.add(boca);{const f=(w,h)=>s=>{s.moveTo(-w,0);s.lineTo(w,0);s.quadraticCurveTo(w*.9,-h,0,-h);s.quadraticCurveTo(-w*.9,-h,-w,0)};M(ext(f(.1,.1),.01,.008),phy('#5c0d1c'),0,0,0,boca);M(ext(f(.082,.026),.012,.006),blanco,0,-.004,.012,boca);M(new T.SphereGeometry(1,20,14),phy('#ff6a7c'),0,-.078,.01,boca).scale.set(.05,.026,.014)}
// copete
{const s=s=>{s.moveTo(-.29,0);s.bezierCurveTo(-.39,.2,-.12,.31,.04,.21);s.bezierCurveTo(.14,.31,.39,.23,.31,0);s.bezierCurveTo(.18,-.07,-.06,-.07,-.29,0)};M(ext(s,.12,.055,8),pelo,0,.6,.0,Cu);for(let i=0;i<5;i++)M(tubo([[-.22+i*.1,.62,.12],[-.2+i*.1,.75,.13],[-.1+i*.1,.8,.1],[.02+i*.06,.76,.05]],.02,18),phy('#5a3524',{roughness:.3}),0,0,0,Cu)}
// brazos y piernas (se redibujan en cada cuadro)
const ext4=['bi','bd','pi','pd'].map(k=>{const a=k[0]==='b',g={t:M(new T.BufferGeometry(),a?cuero:jean,0,0,0,Cu),m:M(new T.BufferGeometry(),negro,0,0,0,Cu)};g.f=new T.Group();Cu.add(g.f);if(a){M(new T.TorusGeometry(.062,.022,10,26).rotateX(PI/2),phy('#c98a4a'),0,-.02,0,g.f);const p=M(new RoundedBoxGeometry(.15,.15,.13,5,.05),blanco,0,.08,0,g.f);for(let i=0;i<4;i++)M(new T.CapsuleGeometry(.02,.05,6,12),blanco,-.054+i*.036,.145,.045,g.f,[PI/2.4,0,0]);M(new T.CapsuleGeometry(.022,.05,6,12),blanco,.085,.09,.03,g.f,[0,0,-.7])}else{M(new RoundedBoxGeometry(.14,.1,.27,5,.045),rojo,0,.03,.055,g.f);M(new RoundedBoxGeometry(.15,.035,.29,4,.015),blanco,0,.08,.055,g.f)}return g});
const V3=a=>new T.Vector3(...a),miembro=(g,a,b,c,r,corte)=>{const cu=new T.QuadraticBezierCurve3(V3(a),V3(b),V3(c));g.t.geometry.dispose();g.m.geometry.dispose();const pa=(u,v)=>new T.CatmullRomCurve3([0,.33,.66,1].map(i=>cu.getPoint(lerp(u,v,i))));g.t.geometry=new T.TubeGeometry(pa(0,corte),16,r,16);g.m.geometry=new T.TubeGeometry(pa(corte-.02,1),12,r*.55,12);g.f.position.set(...c);const d=cu.getTangent(1).normalize();g.f.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),d)};
// alas de luz con turbinas
const alas=[-1,1].map(q=>{const p=new T.Group();p.position.set(q*.2,.1,-.17);Cu.add(p);const s=new T.Group();p.add(s);const pts=[[0,.26],[.55,.2],[1.75,-.42],[1.82,-.62],[1.5,-.56],[.75,-.3],[0,-.3]].map(([x,y])=>[q*x,y]);
 const vi=new T.MeshPhysicalMaterial({color:'#0a5cff',emissive:'#0a7bff',emissiveIntensity:.55,transparent:true,opacity:.62,roughness:.1,clearcoat:1,side:T.DoubleSide});M(ext(h=>{pts.forEach(([x,y],i)=>i?h.lineTo(x,y):h.moveTo(x,y));h.closePath()},.03,.012),vi,0,0,0,s);
 const bo=neo('#7ff0ff',3.4);for(let i=0;i<pts.length;i++){const a=pts[i],b=pts[(i+1)%pts.length];M(tubo([[a[0],a[1],0],[(a[0]+b[0])/2,(a[1]+b[1])/2,0],[b[0],b[1],0]],.018,4),bo,0,0,0,s)}for(const u of[.45,.85,1.25])M(tubo([[q*u,.16-.46*(u-.3)*.9,.03],[q*u*1.02,-.05-.28*u,.03],[q*u*1.03,-.24-.2*u,.03]],.009,4),bo,0,0,0,s);
 const tb=new T.Group();tb.position.set(q*.72,-.12,.07);s.add(tb);M(new T.CylinderGeometry(.12,.095,.42,28),phy('#e8ecf6',{metalness:.7}),0,0,0,tb);M(new T.TorusGeometry(.115,.026,12,30).rotateX(PI/2),oro,0,.21,0,tb);M(new T.CylinderGeometry(.085,.085,.02,24),neo('#2fd6ff',2.5),0,.205,0,tb);
 const fu=[['#38c8ff',.11,1.25,.5],['#e8fbff',.055,.75,.95]].map(([k,r,l,o])=>{const g=new T.ConeGeometry(r,l,20,1,true);g.translate(0,-l/2,0);g.scale(1,1,1);g.rotateZ(PI);g.translate(0,-l,0);g.rotateZ(0);return M(g,new T.MeshBasicMaterial({color:k,transparent:true,opacity:o,blending:T.AdditiveBlending,depthWrite:false,side:T.DoubleSide,toneMapped:false}),0,-.2,0,tb)});return{p,s,q,fu,vi,bo}});
// p: x,y,z,rx,ry,rz, poder 0..1, bat 0..1, miedo 0..1, mira [x,y], brazo 0..1 (estirado al frente)
export function celular3(t,p){C.visible=true;C.position.set(p.x||0,p.y||0,p.z||0);C.rotation.set(0,p.ry||0,0);Cu.rotation.set(p.rx||0,0,p.rz||0);C.scale.setScalar(p.s||1);pan(p.bat??1);const mi=p.miedo||0,m=p.mira||[0,0];
 ojo.forEach(({g,pu},i)=>{const b=(t*.9)%2.3<.09?.1:1;g.scale.set(1+.22*mi,(1+.28*mi)*b,1);pu.position.set(m[0]*.03,m[1]*.035,.046);pu.scale.set(lerp(.038,.024,mi),lerp(.047,.03,mi),.018)});ceja.forEach((c,i)=>{const q=i?1:-1;c.position.y=.29+.05*mi+.012*Math.sin(t*6);c.rotation.z=q*(mi>.5?-.45:.16)});boca.scale.set(lerp(1.15,.75,mi),lerp(.95+.15*Math.sin(t*7),1.5,mi),1);
 const k=p.brazo??1,w=.03*Math.sin(t*13),a=mi>.5;
 miembro(ext4[1],[.36,-.16,0],[.62,.12+w,.1],a?[.72,.42+3*w,.1]:[lerp(.62,.42,k),lerp(-.2,.98,k)+w,lerp(.2,.16,k)],.082,.7);
 miembro(ext4[0],[-.36,-.16,0],[-.62,-.3,-.04],a?[-.72,.42-3*w,.1]:[lerp(-.6,-.5,k),lerp(-.3,-.64,k),lerp(.2,.12,k)],.082,.7);
 for(const q of[-1,1])miembro(ext4[q<0?2:3],[q*.15,-.58,0],[q*.19,-.8,.05*q],[q*(.17+.03*Math.sin(t*11+q)),-1.06+(q>0?.13*k:0),-.1-.1*k*(q>0?1:0)+.05*Math.sin(t*9+q*2)],.085,.72);
 const po=p.poder||0;alas.forEach(({p:g,s,q,fu,vi,bo},i)=>{g.visible=po>.01;const e=spring(po*1.05);s.scale.set(Math.max(.02,e),Math.max(.02,Math.min(1.05,po*2)),1);s.rotation.y=q*(1-cl(po*1.4))*1.3+q*.10*Math.sin(t*8);s.rotation.z=-q*.03*Math.sin(t*5);fu.forEach((f,j)=>{f.scale.set(1,(.75+.25*Math.sin(t*47+i+j*2))*cl(po*1.5),1)});const fal=p.falla?(Math.sin(t*61)>0?1:.15):1;vi.opacity=.62*fal;bo.emissiveIntensity=3.4*fal})}
// ---------- hoja: el dibujo 2D hecho de fichas (HS de alto; llena la pantalla a la distancia DH con fov 50)
export const HS=6.4,WS=3.6,DH=HS/2/Math.tan(25*PI/180);const NX=9,NY=16,hoT=new T.CanvasTexture(document.createElement('canvas')),hoM=new T.MeshBasicMaterial({map:null,toneMapped:false,fog:false}),laM=phy('#6a3cff',{metalness:.5,emissive:'#4a1fd0',emissiveIntensity:.5});
const HO=new T.Group();D.add(HO);const fic=[];{const w=WS/NX,h=HS/NY,bg=new T.BoxGeometry(w,h,.1);for(let i=0;i<NX;i++)for(let j=0;j<NY;j++){const g=new T.Group(),q=new T.PlaneGeometry(w,h),u=q.attributes.uv;for(let k=0;k<4;k++)u.setXY(k,(i+u.getX(k))/NX,(j+u.getY(k))/NY);M(q,hoM,0,0,.051,g);M(bg,laM,0,0,0,g);HO.add(g);fic.push({g,x:(i+.5)*w-WS/2,y:(j+.5)*h-HS/2,n:i*31+j*7})}}
const texs=new Map();export function hoja(cn,k,o={}){HO.visible=!!cn;if(!cn)return;let x=texs.get(cn);if(!x){x=new T.CanvasTexture(cn);x.colorSpace=T.SRGBColorSpace;x.generateMipmaps=true;x.minFilter=T.LinearMipmapLinearFilter;x.anisotropy=8;texs.set(cn,x)}if(hoM.map!==x){hoM.map=x;hoM.needsUpdate=true}HO.position.set(0,0,o.z||0);HO.rotation.y=o.ry||0;
 fic.forEach(({g,x,y,n})=>{const r=Math.hypot(x,y),a=Math.atan2(y,x)+(hsh(n)-.5)*.6,d=cl(k*1.5-r*.09),e=o.arma?d*d:1-Math.pow(1-d,2.2);g.position.set(x+Math.cos(a)*e*(3.2+2.2*hsh(n+1)),y+Math.sin(a)*e*(3.6+2*hsh(n+2)),e*(o.arma?-1:1)*(1+8*hsh(n+3)));g.rotation.set(e*7*(hsh(n+4)-.5),e*8*(hsh(n+5)-.5),e*5*(hsh(n+6)-.5));g.visible=!(o.corta&&d>=1)})}
// ---------- escenario en movimiento: v = metros recorridos
const mx=new T.Matrix4(),qx=new T.Quaternion(),ex=new T.Euler(),mod=(a,n)=>((a%n)+n)%n;
const luz=[['#ff3fb4',3,1.5,2.5],['#2fd6ff',-3,.5,1.5]].map(([k,x,y,z])=>{const l=new T.PointLight(k,0,14,1.2);l.position.set(O+x,y,z);S.add(l);return l});
// tema de otro personaje: {a,b,c,f: colores del túnel (0-1), aro:[3], niebla, luz1, luz2, geo, mat, cols, ico}
let TE=null,geo0=blo.geometry,mat0=blo.material;const col0=['#5a2fd0','#2b1f86','#1f8fd6','#c02a9a','#352a70'];
const ponTema=q=>{if(TE===q)return;(TE?.ico||[]).forEach(g=>g.visible=false);TE=q;ico.forEach(g=>g.visible=!q);(q?.ico||[]).forEach(g=>g.visible=true);const U=tm.uniforms;U.tem.value=q?1:0;if(q){U.ca.value.setRGB(...q.a);U.cb.value.setRGB(...q.b);U.cc.value.setRGB(...q.c);U.cf.value.setRGB(...q.f)}blo.geometry=q?.geo||geo0;blo.material=q?.mat||mat0;const c=q?.cols||col0;for(let i=0;i<NB;i++)blo.setColorAt(i,new T.Color(c[i%c.length]));blo.instanceColor.needsUpdate=true};
export function tunel(t,v,mal=0,tema=null){D.visible=true;ponTema(tema);tm.uniforms.t.value=t;tm.uniforms.v.value=v;tm.uniforms.mal.value=mal;fin.forEach(m=>m.material.color.set(TE?TE.niebla:mal>.5?'#ffd9a0':'#dff4ff'));
 for(let i=0;i<NB;i++){const a=hsh(i)*2*PI+.05*t,r=4.3+1.3*hsh(i+9),z=mod(hsh(i+3)*70-v,70)-35,s=.35+1.0*hsh(i+5);ex.set(0,0,a);qx.setFromEuler(ex);mx.compose(new T.Vector3(Math.cos(a)*r,Math.sin(a)*r,z),qx,new T.Vector3(s*(.8+.5*Math.sin(t*4+i)),s,s*(1+1.5*hsh(i+6))));blo.setMatrixAt(i,mx)}blo.instanceMatrix.needsUpdate=true;
 for(let i=0;i<NS;i++){const a=hsh(i+50)*2*PI,r=1.3+2.6*hsh(i+59),z=mod(hsh(i+53)*60-v*1.7,60)-30;qx.identity();mx.compose(new T.Vector3(Math.cos(a)*r,Math.sin(a)*r,z),qx,new T.Vector3(1,1,.6+2.2*hsh(i+55)));ray.setMatrixAt(i,mx)}ray.instanceMatrix.needsUpdate=true;
 aros.forEach((m,i)=>{m.position.z=mod(i*10-v,70)-35;m.rotation.z=t*2;m.material.emissive.set(TE?TE.aro[i%3]:mal>.5?['#ff2a2a','#ff8a1f'][i%2]:['#ff3fb4','#2fd6ff','#8a5aff'][i%3])});
 (TE?.ico||ico).forEach((g,i)=>{const a=i*2.4+t*.35,r=2.0+.75*hsh(i+20);g.position.set(Math.cos(a)*r,Math.sin(a)*r*1.15,mod(i*3.7-v*.55,34)-17);g.rotation.set(.5*Math.sin(t*2+i),t*1.6+i,.3*Math.sin(t*1.7+i));g.scale.setScalar(1.25)})}
export const fuera=()=>{D.visible=false;luz.forEach(l=>l.intensity=0);S.fog=null};
// ---------- imagen final de la dimensión. e = 0 junto a la costura con el dibujo, 1 = efectos plenos
const b1=document.createElement('canvas');b1.width=W/4;b1.height=H/4;const B1=b1.getContext('2d'),b2=document.createElement('canvas');b2.width=W;b2.height=H;const B2=b2.getContext('2d');const niebla=new T.Fog('#8fd4ff',10,40);
export function pinta(e,vel,over,mal=0){const ei=S.environmentIntensity;S.environmentIntensity=.75;niebla.color.set(mal>.5?'#ff9a6a':'#9fdcff');S.fog=niebla;hemi.color.set('#b8c8ff');hemi.groundColor.set(mal>.5?'#ff3a2a':'#c02ab0');hemi.intensity=1.0;sun.color.set('#fff4e0');sun.intensity=2.6;sun.position.set(O+2.5,4,6);sun.target.position.set(O,0,0);sun.target.updateMatrixWorld();pt.intensity=0;luz[0].color.set(mal>.5?'#ff3a1f':'#ff3fb4');luz.forEach(l=>l.intensity=26);if(TE){niebla.color.set(TE.niebla);hemi.groundColor.set(TE.luz1);luz[0].color.set(TE.luz1);luz[1].color.set(TE.luz2)}else luz[1].color.set('#2fd6ff');
 R.setRenderTarget(null);R.setClearColor(0,1);R.setClearAlpha(1);R.shadowMap.autoUpdate=false;R.render(S,cam);R.shadowMap.autoUpdate=true;S.environmentIntensity=ei;
 X.globalCompositeOperation='source-over';X.globalAlpha=1;X.filter='none';X.drawImage(R.domElement,0,0);
 if(e>0&&vel>0){B2.globalCompositeOperation='source-over';B2.clearRect(0,0,W,H);B2.drawImage(X.canvas,0,0);const q=B2.createRadialGradient(W/2,H/2,H*.17,W/2,H/2,H*.5);q.addColorStop(0,'rgba(0,0,0,0)');q.addColorStop(1,'rgba(0,0,0,1)');B2.globalCompositeOperation='destination-in';B2.fillStyle=q;B2.fillRect(0,0,W,H);for(let i=1;i<=14;i++){const s=1+i*.011*vel;X.globalAlpha=e*.42/(i*.35+1);X.drawImage(b2,W/2-W/2*s,H/2-H/2*s,W*s,H*s)}X.globalAlpha=1}
 B1.filter='brightness(.75) contrast(1.8) blur(8px)';B1.drawImage(X.canvas,0,0,W/4,H/4);X.globalCompositeOperation='screen';X.globalAlpha=.34*e;X.drawImage(b1,0,0,W,H);X.globalCompositeOperation='source-over';X.globalAlpha=1;
 const v=X.createRadialGradient(W/2,H/2,H*.3,W/2,H/2,H*.65);v.addColorStop(0,'rgba(10,2,30,0)');v.addColorStop(1,`rgba(10,2,30,${.45*e})`);X.fillStyle=v;X.fillRect(0,0,W,H);over.forEach(o=>{X.save();o();X.restore()});return X.canvas.toDataURL('image/jpeg',.95)}
