// Ficha de los personajes 3D: node render.js epgente 0,1,...
import {T,S,X,W,H,PI,mesh,mat,hemi,sun,glow,pt,compose,look} from './motor.js';
import {persona,paso,rimU,rimK} from './gente3d.js';
const R=persona('rosalba'),E=persona('eliecer');mesh(new T.PlaneGeometry(20,20),mat('#c98a5a'),0,0,0,{r:[-PI/2,0,0],edge:false});mesh(new T.PlaneGeometry(20,10),mat('#2f6f78'),0,5,-2,{edge:false});
S.background=new T.Color('#2f6f78');S.environmentIntensity=.35;hemi.intensity=.7;sun.intensity=3;sun.position.set(-4,6,6);glow.visible=false;window.total=6;
window.frame=f=>{const t=f*.37+.5;look(0,1.15,6.0,0,.98,0,40);
 const pa=paso(t*1.1,.42);
 const P=[[()=>({x:-.5}),()=>({x:.5})],[()=>({x:-.5,ry:.6,cab:[0,.2,0],abre:.5,ceja:1,ojos:1.1,manos:[[-.3,.6,.05],[.30,1.25,.25,0,.1]]}),()=>({x:.5,ry:-.6,ojos:1.1,pena:1,manos:[[-.2,1.05,.3,0,.2],[.2,1.0,.32,0,.2]],abre:.4,son:-1})],
 [()=>({x:-.5,ry:PI/2,...pa,lean:.12,manos:[[-.22,.68,.2*pa.bal],[.22,.68,-.2*pa.bal]]}),()=>({x:.5,ry:-PI/2,...pa,lean:.12,manos:[[-.25,.68,.2*pa.bal],[.25,.68,-.2*pa.bal]]})],
 [()=>({x:-.5,unpie:1,negros:1,enojo:.8,son:1,cab:[0,0,.25],pies:[[0,0,0],[0,0,0]]}),()=>({x:.5,cy:-.28,lean:.55,cab:[-.3,0,0],pies:[[-.14,0,.08],[.14,0,-.05]],manos:[[-.2,.35,.35,0,.7],[.2,.35,.35,0,.7]]})],
 [()=>({x:-.5,par:.0,son:1}),()=>({x:.5,ry:PI})],[()=>({x:-.5,ry:PI}),()=>({x:.5,abre:1,ancho:.8,ceja:1.3,ojos:1.25,pupila:.6,manos:[[-.3,1.45,.1,0,0],[.3,1.45,.1,0,0]]})]][f];
 R.pon(P[0],t);E.pon(P[1],t);return compose(f,t,[],{bloom:.25,vig:.2,ao:.8},[])};window.ready=true;
