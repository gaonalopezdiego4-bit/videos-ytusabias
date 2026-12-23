// Ficha para revisar los modelos 3D: node render.js eptorno 0,1,... carpeta (cuadro = personaje*2 + espalda)
import {X,look,FPS} from './motor.js';
import {O,tunel,pinta,hoja} from './poder3d.js';
import {cast,escondeTodos} from './poderes3d.js';
const N=Object.keys(cast);window.total=N.length*4;
window.frame=f=>{const k=N[Math.floor(f/4)],m=f%4,t=1.3+f*.37;escondeTodos();hoja(null);tunel(t,t*20,0,m===0?cast[k].tema:cast[k].tema);cast[k].pose(t,{poder:m<1?0:1,ry:m===3?2.5:m===2?-.5:.1});const d=m<1?3.1:5;look(O+(m===2?1.5:0),m===2?-1:.1,d,O,.05,0,50);return pinta(m<1?.2:.7,m<1?0:.7,[])};
window.ready=true;
