// identité « La Cour aux Secrets » : node film/rendu_mini.js image profil 0 - p.jpg (recadrer le carré central) ; image banniere 0 - b.jpg
const CHUTP=t=>({f:.12,b:.05,ry:.05,si:-.35,oeil:.98,sour:.15,bw:.7,g:{p:[84,46],pose:'index',an:-.9,dev:1},d:{p:[150,345],pose:'poing'}});
SCB.profil=()=>{const t=3;degr([0,'#ffb547'],[1,'#f0803c']);halo_(960,430,760,'#fff0b0',.75);perso('philo',945,575,1.55,CHUTP,t,{L:1,...PH()})};
SCB.banniere=()=>{const t=3;D_('portail',t,1.12,0,20,3);halo_(960,560,900,'#fff3c0',.55);
 perso('afi',70,560,.62,t=>({f:.5,rx:.9,oeil:1.15,sour:.3,g:null,d:null}),t,{L:1});
 perso('firmin',262,540,.64,t=>({f:.35,rx:.9,si:1,oeil:1.1,sour:-.4,...JOINT}),t,{L:1});
 perso('ayoko',1850,560,.62,t=>({f:-.5,rx:-.9,si:-.9,sour:-.4,g:null,d:null}),t,{L:-1});
 perso('basile',1660,560,.64,t=>({f:-.4,rx:-.9,si:1,sour:.2,...JOINT}),t,{L:-1});
 perso('philo',497,556,.70,CHUTP,t,{L:1,...PH()});
 perso('sena',1425,566,.70,t=>({f:-.45,rx:-.9,si:.6,oeil:1.25,sour:.3,bo:.25,g:{p:[-40,210],pose:'plat'}}),t,{L:-1});
 C.save();C.textAlign='center';C.textBaseline='middle';C.lineJoin='round';for(const[s,q,c,y]of[['LA COUR',84,'#fff6e0',452],['AUX SECRETS',132,'#ffd24a',562]]){C.font=`800 ${q}px gros`;C.lineWidth=q*.24;C.strokeStyle=TR;C.strokeText(s,958,y);C.fillStyle=c;C.fillText(s,958,y)}C.font='34px titre';C.lineWidth=12;C.strokeText('Derrière chaque porte, une histoire',958,668);C.fillStyle='#fff6e0';C.fillText('Derrière chaque porte, une histoire',958,668);C.restore()};
