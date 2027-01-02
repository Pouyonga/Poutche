// identité de la chaîne « La Case aux Secrets » : node rendu_mini.js image profil 0 - p.jpg banniere 0 - b.jpg (profil : recadrer le carré central)
const CHUT=t=>({f:.12,b:.05,rx:0,ry:.05,si:-.35,se:0,oeil:.98,sour:.1,bo:0,bw:.7,g:{p:[84,46],pose:'index',an:CHUT.an,dev:1},d:{p:[150,340],pose:'tient'}});CHUT.an=-.9;
const nomCh=(x,y,z,al='center')=>{C.save();C.textAlign=al;C.textBaseline='middle';C.lineJoin='round';const l=[['LA CASE',z*.62,'#fff6e0',-z*.52],['AUX SECRETS',z,'#ffc53d',z*.30]];for(const[s,q,c,d]of l){C.font=`800 ${q}px gros`;C.lineWidth=q*.24;C.strokeStyle=TR;C.strokeText(s,x,y+d);C.fillStyle=c;C.fillText(s,x,y+d)}C.restore()};
SCB.profil=()=>{const t=3;degr([0,'#e2574c'],[1,'#b8324a']);halo_(960,430,760,'#ffb35a',.75);perso('ayoko',945,600,1.66,CHUT,t,{L:1})};
SCB.banniere=()=>{const t=3;D_('cournuit',t,1.15,0,40,3);teinte('#8a7ad0',.25);halo_(960,600,1000,'#ffb35a',.5);
 perso('cliente',150,545,.66,t=>({f:.5,rx:.9,oeil:1.15,sour:.2,bo:.1,g:null,d:null}),t,{L:1});
 perso('kossi',1775,535,.66,t=>({f:-.5,rx:-.9,oeil:1.05,sour:-.4,bo:0,g:null,d:null}),t,{L:-1});
 perso('ayoko',500,552,.72,CHUT,t,{L:1});
 perso('afi',1425,548,.72,t=>({f:-.45,rx:-.9,oeil:1.25,sour:.5,bo:.25,g:{p:[-50,330],pose:'tient'},d:{p:[90,330],pose:'tient'}}),t,{L:-1,devant:()=>cahierB(10,330,.7,-.05)});
 nomCh(958,525,132);C.save();C.textAlign='center';C.textBaseline='middle';C.font='31px titre';C.lineJoin='round';C.lineWidth=10;C.strokeStyle=TR;C.strokeText('Contes africains originaux, pour les grands',958,668);C.fillStyle='#fff6e0';C.fillText('Contes africains originaux, pour les grands',958,668);C.restore();
 if(window.GUIDE){C.strokeStyle='#0f0';C.lineWidth=3;C.strokeRect(380,381,1160,317);C.strokeRect(0,381,1920,317)}};
