const d3=window.d3,topo=window.topojson;
const w=await(await fetch('/world50')).json(),w1=await(await fetch('/world110')).json(),W=1920,H=1080;
const F=topo.feature(w,w.objects.countries).features.filter(f=>f.properties.name!=='Antarctica'),F1=topo.feature(w1,w1.objects.countries).features.filter(f=>f.properties.name!=='Antarctica');
const by=n=>F.find(f=>f.properties.name===n);
const C={mer:'#17B3C1',terre:'#FFF0CC',trait:'#C49A5A',trou:'#FF3D1F',encre:'#0E1B3D',jaune:'#FFD23F',papier:'#FFF9EA',vert:'#0F9D74',bleu:'#2B4BB3',texte:'#D92A0F'};
const mp=(f,t)=>({type:'Feature',properties:f.properties,geometry:{type:'MultiPolygon',coordinates:(f.geometry.type==='Polygon'?[f.geometry.coordinates]:f.geometry.coordinates).filter(t)}});
const gros=(f,n)=>mp(f,c=>c[0].length>=n);
const AFN='Algeria,Angola,Benin,Botswana,Burkina Faso,Burundi,Cabo Verde,Cameroon,Central African Rep.,Chad,Comoros,Congo,Dem. Rep. Congo,Côte d\'Ivoire,Djibouti,Egypt,Eq. Guinea,Eritrea,eSwatini,Ethiopia,Gabon,Gambia,Ghana,Guinea,Guinea-Bissau,Kenya,Lesotho,Liberia,Libya,Madagascar,Malawi,Mali,Mauritania,Morocco,Mozambique,Namibia,Niger,Nigeria,Rwanda,S. Sudan,Senegal,Sierra Leone,Somalia,Somaliland,South Africa,Sudan,Tanzania,Togo,Tunisia,Uganda,W. Sahara,Zambia,Zimbabwe'.split(',');
const af0=topo.merge(w,w.objects.countries.geometries.filter(g=>AFN.includes(g.properties.name)));
const G={gl:gros(by('Greenland'),60),af:mp({geometry:af0},c=>c[0].length>60),dz:by('Algeria'),fr:mp(by('France'),c=>c[0][0][0]>-6&&c[0][0][0]<11&&c[0][0][1]>40),mg:gros(by('Madagascar'),60),
 ak:mp(by('United States of America'),c=>c[0][0][1]>51&&c[0][0][0]<-129||c[0][0][0]>170),mx:gros(by('Mexico'),40),ru:gros(by('Russia'),40),ci:by("Côte d'Ivoire"),it:gros(by('Italy'),30),cm:by('Cameroon'),de:gros(by('Germany'),30),cd:by('Dem. Rep. Congo'),tg:by('Togo')};
G.gb=mp(gros(by('United Kingdom'),30),c=>!(c[0][0][0]<-5.4&&c[0][0][1]<55.4)); // sans l'Irlande du Nord

const cv=document.getElementById('c'),x=cv.getContext('2d');let pap=null;{const i=new Image();i.src='/papier';try{await i.decode();pap=i}catch(e){}}
await document.fonts.load('800 40px B');await document.fonts.load('600 40px P');await document.fonts.ready;
const cl=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),io=p=>(p=cl(p),p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2),eo=p=>1-Math.pow(1-cl(p),3),pr=(t,a,d)=>cl((t-a)/d),L=(a,b,p)=>a+(b-a)*p;
const back=p=>{p=cl(p);const c=1.7;return 1+(c+1)*Math.pow(p-1,3)+c*Math.pow(p-1,2)};
const merc=(S,c,t=[W/2,H/2])=>d3.geoMercator().scale(S).center(c).translate(t).clipExtent([[-200,-900],[W+200,H+900]]).precision(.4);
const Pt=(p,f)=>new Path2D(d3.geoPath(p)(f)||'');
const cache={};
function fond(c=C.mer){x.globalAlpha=1;x.fillStyle=c;x.fillRect(0,0,W,H)}
function carte(p,key,o={}){ // couche fixe mise en cache
 const dessin=q=>{q.fillStyle=o.mer||C.mer;q.fillRect(0,0,W,H);q.lineJoin='round';for(const f of o.leger?F1:F){const s=new Path2D(d3.geoPath(p)(f)||'');q.fillStyle=C.terre;q.fill(s);q.strokeStyle=C.trait;q.lineWidth=o.lw||1.6;q.stroke(s)}};
 if(!key)return dessin(x);
 if(!cache[key]){const c=document.createElement('canvas');c.width=W;c.height=H;dessin(c.getContext('2d'));cache[key]=c}x.drawImage(cache[key],0,0)}
function pays(p,f,c,lw=5){const s=Pt(p,f);x.lineJoin='round';x.strokeStyle='#fff';x.lineWidth=lw;x.stroke(s);x.fillStyle=c;x.fill(s)}
function trou(p,f,a=1){const s=Pt(p,f);x.save();x.globalAlpha=a;x.fillStyle=C.trou;x.fill(s);x.save();x.clip(s);x.translate(16,26);x.strokeStyle='#5a0a00';x.lineWidth=46;x.filter='blur(14px)';x.globalAlpha=.6*a;x.stroke(s);x.restore();x.strokeStyle='#fff';x.lineWidth=8;x.lineJoin='round';x.stroke(s);x.restore()}
function piece(s,c,lev=1,a=1){x.save();x.globalAlpha=a;x.lineJoin='round';x.shadowColor='rgba(6,16,36,.6)';x.shadowBlur=14+30*lev;x.shadowOffsetX=6+14*lev;x.shadowOffsetY=8+26*lev;x.fillStyle='#fff';x.strokeStyle='#fff';x.lineWidth=11;x.stroke(s);x.shadowColor='transparent';x.fillStyle=c;x.fill(s);x.restore()}
function vrai(f,S,X,Y){const c=d3.geoCentroid(f),p=d3.geoAzimuthalEqualArea().rotate([-c[0],-c[1]]).scale(S).translate([X,Y]).precision(.2),g=d3.geoPath(p);const b=g.bounds(f);p.translate([X-((b[0][0]+b[1][0])/2-X),Y-((b[0][1]+b[1][1])/2-Y)]);return {s:Pt(p,f),a:g.area(f),b:g.bounds(f)}}
function dep(f,to){const c=d3.geoCentroid(f),a=d3.geoRotation([-c[0],-c[1]]),b=d3.geoRotation([-to[0],-to[1]]);return {type:'Feature',geometry:{type:'MultiPolygon',coordinates:f.geometry.coordinates.map(P=>P.map(r=>r.map(q=>b.invert(a(q)))))}}}
function et(t,X,Y,s,o={}){const a=o.a??1;if(a<=0)return;x.save();x.globalAlpha=cl(a);x.font=`800 ${s}px B`;x.fontStretch='condensed';const w=x.measureText(t).width+s*.36,h=s*1.1,k=o.z??1;x.translate(X,Y);x.rotate((o.r??-2)*Math.PI/180);x.scale(k,k);
 x.shadowColor='rgba(0,0,0,.55)';x.shadowBlur=24;x.shadowOffsetY=12;x.fillStyle=o.bg||C.papier;x.fillRect(-w/2,-h/2,w,h);x.shadowColor='transparent';x.fillStyle=o.c||C.encre;x.textAlign='center';x.textBaseline='middle';x.fillText(t,0,s*.05);x.restore()}
const pop=(t,a)=>({a:pr(t,a,.15),z:.6+.4*back(pr(t,a,.35))});
function fin(note='Carte simplifiée CurioScope'){if(pap){x.save();x.globalCompositeOperation='multiply';x.drawImage(pap,0,0,W,H);x.restore()}
 if(note){x.save();x.font='800 24px B';x.fillStyle='rgba(14,27,61,.75)';x.textAlign='right';x.fillText(note,W-36,H-26);x.restore()}}

// --- images (tableaux CC0)
const I={};await Promise.all(['noble','ciel','champi','ecureuil','maisons','foyer','cascade','bourse','secours'].map(async n=>{const i=new Image();i.src='/i/p_'+n+'.jpg';await i.decode();I[n]=i}));
const BL='#1F3FBF',RO='#E1261C';
const rnd=i=>{const v=Math.sin(i*127.1+3.7)*43758.5;return v-Math.floor(v)};
function rr(X,Y,w,h,r=0){const p=new Path2D();p.roundRect(X,Y,w,h,r);return p}
function ombre(b=26,y=14){x.shadowColor='rgba(6,16,36,.55)';x.shadowBlur=b;x.shadowOffsetY=y;x.shadowOffsetX=y*.4}
const police=s=>{x.font=`800 ${s}px B`;x.fontStretch='condensed'};
// étiquette bicolore : seg=[[texte,couleur],…]
function et2(seg,X,Y,s,o={}){const a=o.a??1;if(a<=0)return;x.save();x.globalAlpha=cl(a);police(s);const ws=seg.map(q=>x.measureText(q[0]).width),w=ws.reduce((a,b)=>a+b,0)+s*.4,h=s*1.12,k=o.z??1;x.translate(X,Y);x.rotate((o.r??-1.5)*Math.PI/180);x.scale(k,k);ombre();x.fillStyle=o.bg||C.papier;x.fillRect(-w/2,-h/2,w,h);x.shadowColor='transparent';x.textAlign='left';x.textBaseline='middle';let u=-w/2+s*.2;seg.forEach((q,i)=>{x.fillStyle=q[1];x.fillText(q[0],u,s*.05);u+=ws[i]});x.restore()}
function drapeauGB(X,Y,w,h){x.save();x.translate(X,Y);x.scale(w/60,h/30);x.beginPath();x.rect(0,0,60,30);x.clip();x.fillStyle='#012169';x.fillRect(0,0,60,30);const l=(c,e,...p)=>{x.strokeStyle=c;x.lineWidth=e;x.beginPath();for(const q of p){x.moveTo(q[0],q[1]);x.lineTo(q[2],q[3])}x.stroke()};
 l('#fff',6,[0,0,60,30],[60,0,0,30]);x.save();x.clip(new Path2D('M30,15h30v15zv15h-30zh-30v-15zv-15h30z'));l('#D8122B',4,[0,0,60,30],[60,0,0,30]);x.restore();l('#fff',10,[30,0,30,30],[0,15,60,15]);l('#D8122B',6,[30,0,30,30],[0,15,60,15]);x.restore()}
const BU=new Path2D('M225 70H1695Q1830 70 1830 205V720Q1830 855 1695 855H705L450 1050L495 855H225Q90 855 90 720V205Q90 70 225 70Z');
// k : 0 = drapeau britannique intact, 1 = déchiré comme sur la miniature, 2 = tout français
function bulle(k,z=1){fond(C.jaune);x.save();x.translate(W/2,H/2);x.scale(z,z);x.translate(-W/2,-H/2);x.save();ombre(46,26);x.fillStyle='#fff';x.strokeStyle='#fff';x.lineWidth=30;x.lineJoin='round';x.stroke(BU);x.fill(BU);x.restore();x.save();x.clip(BU);
 x.fillStyle=BL;x.fillRect(0,0,675,H);x.fillStyle='#fff';x.fillRect(675,0,585,H);x.fillStyle=RO;x.fillRect(1260,0,700,H);
 const dy=k<1?L(1150,0,k):L(0,-950,k-1),P=[[2100,90],[1515,285],[1050,450],[570,555],[-150,780]],ln=(m,g)=>{const p=new Path2D();p.moveTo(-200,-1400);p.lineTo(2150,-1400);for(let i=0;i<P.length-1;i++)for(let j=0;j<16;j++){const q=j/16,n=(rnd(i*16+j+m*99)-.5)*g;p.lineTo(L(P[i][0],P[i+1][0],q)+n*.3,L(P[i][1],P[i+1][1],q)+dy+n+(m?20+rnd(i*7+j)*16:0))}p.lineTo(-200,P[4][1]+dy);p.closePath();return p};
 x.save();ombre(34,22);x.fillStyle='#fff';x.fill(ln(1,26));x.restore();x.save();x.clip(ln(0,22));drapeauGB(90,70,1740,785);x.restore();x.restore();x.restore()}
function compte(t,rev,X,Y){const s=rev-.12-t;if(s>0&&s<2.6){const n=Math.min(3,Math.ceil(s/.867)),f=(s/.867)%1;x.save();x.translate(X,Y);x.beginPath();x.arc(0,0,112,0,7);x.fillStyle=C.encre;x.fill();x.strokeStyle=C.jaune;x.lineWidth=17;x.beginPath();x.arc(0,0,98,-Math.PI/2,-Math.PI/2+2*Math.PI*f);x.stroke();x.fillStyle='#fff';police(140);x.textAlign='center';x.textBaseline='middle';x.fillText(n,0,10);x.restore()}}
function fiche(im,mot,tr,X,Y,o={}){const w=520,h=640,z=o.z??1,a=o.a??1;if(a<=0)return;x.save();x.globalAlpha=cl(a);x.translate(X,Y);x.rotate((o.r||0)*Math.PI/180);x.scale(z*Math.max(.02,o.sx??1),z);x.save();ombre(36,20);x.fillStyle=o.bg||C.papier;x.fill(rr(-w/2,-h/2,w,h,8));x.restore();
 const i=I[im[0]],pw=w-44,ph=372,sc=Math.max(pw/i.width,ph/i.height)*(im[3]||1),sw=pw/sc,sh=ph/sc,sx=cl(im[1]*i.width-sw/2,0,i.width-sw),sy=cl(im[2]*i.height-sh/2,0,i.height-sh);x.drawImage(i,sx,sy,sw,sh,-w/2+22,-h/2+22,pw,ph);
 x.fillStyle=o.c||C.encre;x.textAlign='center';x.textBaseline='middle';let s=132;police(s);while(x.measureText(mot).width>w-50){s-=4;police(s)}x.fillText(mot,0,150);x.font='600 46px P';x.fillText(tr,0,252);x.restore()}
function jeu(t,D,e,titre,F,k,fd){fond(fd);const X=[400,960,1520],r=[-1.6,1,-.8];F.forEach((f,i)=>{const at=[e.a,e.b,e.c][i]-.12,p=pr(t,at,.28),en=back(pr(t,.1+i*.12,.35));if(p<.5){if(en>0){x.save();x.translate(X[i],L(1500,540,en));x.rotate(r[i]*Math.PI/180);x.scale(Math.max(.02,1-2*p),1);ombre(36,20);x.fillStyle=C.encre;x.fill(rr(-260,-320,520,640,8));x.shadowColor='transparent';x.strokeStyle=C.jaune;x.lineWidth=10;x.stroke(rr(-232,-292,464,584,6));x.fillStyle=C.jaune;police(420);x.textAlign='center';x.textBaseline='middle';x.fillText('?',0,20);x.restore()}return}const v=t>e.rev?eo(pr(t,e.rev,.35)):0,q=2*p-1;const c=i===k;
  fiche(f[0],f[1],f[2],X[i],540-(c?22*v:0),{sx:q,r:r[i],z:c?1+.07*v:1-.05*v,bg:t>e.rev?(c?C.bleu:C.jaune):C.papier,c:t>e.rev&&c?'#fff':C.encre})});
 if(t>e.rev)et('L’INTRUS !',X[k],165,120,{bg:C.trou,c:'#fff',...pop(t,e.rev+.05)});else{et(titre,960,130,96,{...pop(t,.1),a:t<e.q?pop(t,.1).a:0});if(t>=e.q)et('OÙ EST L’INTRUS ?',960,130,110,{bg:C.encre,c:'#fff',...pop(t,e.q)})}
 compte(t,e.rev,960,955);fin(null)}
// lettres mobiles : lien[i] = lettre d'origine de la i-ième lettre d'arrivée (-1 : nouvelle)
function lettres(t,A0,B0,lien,at,o={}){const s=o.s||178,g=s*1.02,Y=o.y||520,xa=i=>W/2+(i-(A0.length-1)/2)*g,xb=i=>W/2+(i-(B0.length-1)/2)*g;
 const tu=(ch,X,Y,r,bg,c,a=1)=>{if(ch===' '||a<=0)return;x.save();x.globalAlpha=a;x.translate(X,Y);x.rotate(r);x.save();ombre(20,11);x.fillStyle=bg;x.fill(rr(-s*.46,-s*.6,s*.92,s*1.2,8));x.restore();x.fillStyle=c;police(s);x.textAlign='center';x.textBaseline='middle';x.fillText(ch,0,s*.06);x.restore()};
 const k=t-at;[...A0].forEach((ch,i)=>{const j=lien.indexOf(i),ap=back(pr(t,.05+i*.035,.25));if(j<0){const q=Math.max(0,k-.1-i*.03),y=Y+(q>0?1900*q*q-260*q:0);if(y<H+200)tu(ch,xa(i),L(-200,y,ap),(rnd(i)-.5)*.1+q*2*(rnd(i+9)-.5),C.papier,C.encre);return}
  const m=io(pr(k,.35,.6)),n=m>.5?B0[j]:ch,ch2=n!==ch;tu(n,L(xa(i),xb(j),m),L(-200,Y-70*Math.sin(Math.PI*m),ap),(rnd(i)-.5)*.1*(1-m),k>.6?(ch2?C.trou:C.bleu):C.papier,k>.6?'#fff':C.encre)});
 [...B0].forEach((ch,j)=>{if(lien[j]>=0)return;const q=back(pr(k,.75+j*.04,.3));if(q>0)tu(ch,xb(j),L(-200,Y,q),0,C.trou,'#fff')})}
const manche=(S=2300,c=[-3.5,50.4])=>merc(S,c);
const terres=(p,cle)=>{carte(p,cle);pays(p,G.fr,C.jaune,4);pays(p,G.gb,C.papier,4)};
const arc=(a,b,k,h=150)=>[L(a[0],b[0],k),L(a[1],b[1],k)-h*Math.sin(Math.PI*k)];
const MOTS='the be to of and a in that have I it for not on with he as you do at this but his by from they we say her she or an will my one all would there their what so up out if about who get which go me when make can like time no just him know take people into year your good some could them see other than then now look only come its over think also back after use two how our work first well way even new want because any these give day most us'.split(' ');
const FR4=['just','people','use','because'];
function grille(t,o){fond(o.fd||C.mer);const cw=184,chh=101;MOTS.forEach((m,i)=>{const X=46+cw*(i%10)+cw/2-6,Y=34+chh*Math.floor(i/10)+chh/2-4,p=o.vite?1:back(pr(t,.1+i*.017,.25));if(p<=0)return;const f=FR4.includes(m)&&t>o.quatre,v=o.vus&&o.vus[m]!==undefined&&t>o.vus[m];x.save();x.globalAlpha=(o.quatre<t||o.vus)&&!f&&!v?(o.vus?.5:.42):1;x.translate(X,Y);const z=p*(f?L(1,1.28,back(pr(t,o.quatre+FR4.indexOf(m)*.12,.3))):v?1.3:1);x.scale(z,z);x.rotate((rnd(i)-.5)*.05);x.save();ombre(12,6);x.fillStyle=f?C.trou:v?C.bleu:C.papier;x.fillRect(-82,-41,164,82);x.restore();x.fillStyle=f||v?'#fff':C.encre;police(m.length>6?46:56);x.textAlign='center';x.textBaseline='middle';x.fillText(m,0,3);x.restore()});x.globalAlpha=1}
const A={
 ouverture(t,D,e){const k=io(pr(t,e.d,.8));bulle(k,L(1.0,1.05,t/D));const s=1-pr(t,e.d,.25);[['BUDGET',470,300,-4,0],['TICKET',1430,330,3,e.b],['TENNIS',960,610,-2,e.c]].forEach(q=>{const p=q[4]===0?{a:1,z:L(1.25,1,eo(pr(t,.1,.25)))}:pop(t,q[4]);const g=pr(t,e.d,.5);et(q[0],q[1],q[2]+1200*g*g,210,{r:q[3]+30*g,...p})});if(t>e.d+.75)et('ANGLAIS ?',690,690,210,{r:-3,bg:C.papier,c:C.texte,...pop(t,e.d+.75)});fin(null)},
 question(t,D,e){bulle(1+.06*Math.sin(t*1.2),L(1.03,1.1,t/D));et2([['MADE IN ',C.encre],['FRANCE',C.texte]],860,700,230,{r:-3,...pop(t,e.p)});fin(null)},
 jeu1:(t,D,e)=>jeu(t,D,e,'MANCHE 1',[[['noble',.23,.5,1.7],'MONEY','l’argent'],[['ciel',.45,.45],'SKY','le ciel'],[['champi',.2,.8,2.1],'MUSHROOM','le champignon']],1,C.mer),
 jeu2:(t,D,e)=>jeu(t,D,e,'MANCHE 2',[[['ecureuil',.22,.42,1.25],'SQUIRREL','l’écureuil'],[['maisons',.62,.4,1.6],'HOUSE','la maison'],[['foyer',.55,.6,1.5],'CURFEW','le couvre-feu']],1,C.vert),
 jeu3:(t,D,e)=>jeu(t,D,e,'MANCHE 3 : UN PIÈGE !',[[['cascade',.4,.45,1.4],'WATER','l’eau'],[['bourse',.5,.5,1.3],'MORTGAGE','le crédit immobilier'],[['secours',.42,.4,1.5],'MAYDAY','l’appel au secours']],0,'#7A3FF2'),
 mousseron(t,D,e){fond(C.vert);lettres(t,'MOUSSERON','MUSHROOM',[0,2,3,-1,6,7,-1,8],e.m-.35);et(t<e.m?'EN FRANÇAIS':'EN ANGLAIS',960,210,80,{bg:t<e.m?C.jaune:C.bleu,c:t<e.m?C.encre:'#fff',...pop(t,t<e.m?.1:e.m)});if(t>e.f)et('TU L’ENTENDS ?',960,860,120,{...pop(t,e.f)});fin(null)},
 couvrefeu(t,D,e){fond('#0E1B3D');lettres(t,'COUVRE-FEU','CURFEW',[0,2,4,7,8,9],e.m-.35);et(t<e.m?'EN FRANÇAIS':'EN ANGLAIS',960,210,80,{bg:t<e.m?C.jaune:C.bleu,c:t<e.m?C.encre:'#fff',...pop(t,t<e.m?.1:e.m)});fin(null)},
 mortgage(t,D,e){fond('#5B1B3A');const c=back(pr(t,e.c,.35)),d=130*c;for(const [m,X,at,bg,q]of[['MORT',540,e.m,C.trou,'#fff'],['GAGE',1390,e.g,C.jaune,C.encre]]){const s=t>at;et(m,L(X<900?668:1250,X,c),500,s?300:300,{r:c*(X<900?-4:4),bg:s?bg:C.papier,c:s?q:C.encre,z:s?1+.12*(1-pr(t,at,.3)):1})}if(t>e.x)et('UN GAGE… MORT !',960,860,130,{...pop(t,e.x)});fin(null)},
 mayday(t,D,e){fond();lettres(t,'M’AIDER','MAYDAY',[0,2,3,4,5,6],e.m,{s:235});et(t<e.m?'EN FRANÇAIS':'À LA RADIO',960,200,80,{bg:t<e.m?C.jaune:C.bleu,c:t<e.m?C.encre:'#fff',...pop(t,t<e.m?.1:e.m)});fin(null)},
 retour(t,D,e){const p=manche();terres(p,'ma');const F0=p([2.4,47]),E0=p([-1.4,53.1]);et('FRANCE',F0[0],F0[1]+190,58,{r:0});et('ANGLETERRE',E0[0]-10,E0[1]-230,58,{r:0});
  [['DESPORT','SPORT',e.a,e.a2],['ÉTIQUETTE','TICKET',e.b,e.b2],['BOUGETTE','BUDGET',e.c,e.c2]].forEach(([a,b,at,bk],i)=>{if(t<at)return;const n=[[400,270],[400,490],[400,710]][i];const go=io(pr(t,at+.75,.9)),re=io(pr(t,bk-.75,.85)),pa=io(pr(t,bk+1.1,.6));let P=arc(F0,E0,go);if(re>0)P=arc(E0,F0,re,-150);if(pa>0)P=[L(P[0],n[0],pa),L(P[1],n[1],pa)];const an=go>.55;et(an?b:a,P[0],P[1],L(130,120,pa),{r:-3,bg:re>=1?C.jaune:an?C.bleu:C.jaune,c:an&&re<1?'#fff':C.encre,...(go>0?{z:1}:pop(t,at))})});fin()},
 invasion(t,D,e){const z=io(pr(t,0,D)),p=manche(L(5200,6400,z),[.55,50.2]);terres(p);const a=p([1.55,50.2]),b=p([.34,50.8]),h=p([.57,50.9]),n=p([-.1,48.95]);et('NORMANDIE',n[0],n[1],84,{r:-2,bg:C.trou,c:'#fff',...pop(t,.15)});
  const k=io(pr(t,e.tr,1.5));x.save();x.strokeStyle=C.trou;x.lineWidth=16;x.lineCap='round';x.setLineDash([4,30]);x.beginPath();for(let i=0;i<=50*k;i++){const q=arc(a,b,i/50,70);i?x.lineTo(...q):x.moveTo(...q)}x.stroke();x.restore();for(let i=0;i<4;i++){const q=cl(k*1.25-i*.08)*.72,P=arc(a,b,q,70);if(t>e.tr-.3)bateau(P[0]+i*105-60,P[1]+20+(i%2)*62)}
  if(t>e.ha){x.beginPath();x.arc(h[0],h[1],20,0,7);x.fillStyle=C.jaune;x.fill();x.lineWidth=8;x.strokeStyle=C.encre;x.stroke();et('HASTINGS, 1066',h[0]+90,h[1]-250,130,{bg:C.jaune,...pop(t,e.ha)})}fin()},
 gw(t,D,e){fond('#2B4BB3');if(t<e.p){const f=io(pr(t,e.f,.5)),c=Math.abs(Math.cos(Math.PI*f));x.save();x.translate(960,500);x.scale(Math.max(.02,c),1);et(f<.5?'GU…':'W…',0,0,420,{r:-3,bg:f<.5?C.jaune:C.papier,c:C.texte});x.restore();et(f<.5?'NOUS':'LES NORMANDS',960,870,96,{...pop(t,f<.5?.1:e.f+.25)});fin(null);return}
  [['GU','ERRE','W','AR',e.a,e.a2],['G','ARANTIE','W','ARRANTY',e.b,e.b2],['G','ARDE-ROBE','W','ARDROBE',e.c,e.c2],['GU','ILLAUME','W','ILLIAM',e.d,e.d2]].forEach(([g,r,w,s,t1,t2],i)=>{const Y=165+i*245;et2([[g,C.texte],[r,C.encre]],500,Y,150,{bg:C.jaune,...pop(t,t1)});if(t>t2-.1){x.save();x.globalAlpha=pr(t,t2-.1,.15);x.strokeStyle='#fff';x.lineWidth=14;x.lineCap='round';x.beginPath();x.moveTo(925,Y);x.lineTo(1010,Y);x.moveTo(985,Y-26);x.lineTo(1012,Y);x.lineTo(985,Y+26);x.stroke();x.restore()}et2([[w,C.texte],[s,C.encre]],1410,Y,i===3?190:150,{...pop(t,t2)})});fin(null)},
 cent(t,D,e){grille(t,{quatre:e.r});if(t>e.q&&t<e.r){et('COMBIEN DE MOTS FRANÇAIS ?',960,430,140,{bg:C.encre,c:'#fff',...pop(t,e.q)});compte(t,e.r,960,690)}if(t>e.r+.35)et('4 SUR 100',1400,900,210,{bg:C.jaune,...pop(t,e.r+.35)});fin(null)},
 cent2(t,D,e){grille(t,{quatre:99,vite:1,vus:{the:e.a,and:e.b,you:e.c,I:e.d}});fin(null)},
 avant(t,D,e){frise(t,e,0)},
 deluge(t,D,e){frise(t,e,1)},
 cartons(t,D,e){fond('#C98A3B');for(const [X,m,bg,c]of[[480,'AVANT : FRANÇAIS',C.jaune,C.encre],[1440,'APRÈS : ANGLAIS',C.bleu,'#fff']]){x.save();ombre(36,20);x.fillStyle=C.papier;x.fill(rr(X-400,170,800,840,8));x.restore();et(m,X,150,84,{bg,c,r:0})}
  [['JUSTICE','JUSTICE',e.a],['GOUVERNEMENT','GOVERNMENT',e.b],['MONNAIE','MONEY',e.c],['PARLEMENT','PARLIAMENT',e.d]].forEach(([f,g,at],i)=>{const k=io(pr(t,at-.35,.6)),Y=310+i*180,P=arc([480,Y],[1440,Y],k,60);et(k<.5?f:g,P[0],P[1],110,{r:-1.5+i*.8,bg:k<.5?C.jaune:C.bleu,c:k<.5?C.encre:'#fff',...(k>0?{z:1}:pop(t,.2+i*.15))})});fin(null)},
 conclusion(t,D,e){const p=manche(2350,[5.2,52.3]);terres(p,'co');const E0=p([-1.4,52.8]),F0=p([1.6,48.2]);const M='justice,court,crime,table,fruit,forest,money,palace,city,music,colour,beauty,dinner,art,paper,village,chair,language,question,reason'.split(',');
  const bg=eo(pr(t,e.b,D-e.b-.3));if(bg>0){const s=Pt(p,G.gb),b=d3.geoPath(p).bounds(G.gb),w=(b[1][0]-b[0][0])/3;x.save();x.clip(s);x.globalAlpha=bg;[BL,'#fff',RO].forEach((c,i)=>{x.fillStyle=c;x.fillRect(b[0][0]+i*w,0,w+1,H)});x.restore();x.strokeStyle='#fff';x.lineWidth=7;x.stroke(s)}
  M.forEach((m,i)=>{const k=pr(t,e.b+.1+i*.12,1.1);if(k<=0||k>=1)return;const a=[F0[0]+(rnd(i)-.5)*420,F0[1]+(rnd(i+5)-.5)*150],b=[E0[0]+(rnd(i+11)-.5)*170,E0[1]+(rnd(i+23)-.5)*330],P=arc(a,b,io(k),90);et(m,P[0],P[1],62,{bg:C.jaune,r:(rnd(i)-.5)*12,a:Math.min(1,k*6,(1-k)*6)})});
  et('1066 : LA PORTE',1440,270,130,{...pop(t,e.a)});et('VERS 1400 : LES MOTS',1420,470,120,{bg:C.jaune,...pop(t,e.b)});fin()},
};
function frise(t,e,d){fond();const X=a=>L(150,1780,(a-1000)/500),Y=830;x.save();x.strokeStyle=C.encre;x.lineWidth=12;x.lineCap='round';x.beginPath();x.moveTo(90,Y);x.lineTo(1830,Y);x.stroke();for(const a of[1066,1400]){x.lineWidth=8;x.beginPath();x.moveTo(X(a),Y-24);x.lineTo(X(a),Y+24);x.stroke()}x.restore();
 const pap1=(xc,yc,i,c)=>{x.save();x.translate(xc,yc);x.rotate((rnd(i)-.5)*.5);ombre(10,6);x.fillStyle=c;x.fillRect(-46,-20,92,40);x.shadowColor='transparent';x.fillStyle='rgba(14,27,61,.55)';x.fillRect(-32,-5,50+14*rnd(i),10);x.restore()};
 const tas=(xc,n,at,du,larg)=>{for(let i=0;i<n;i++){const q=pr(t,at+du*i/n,.55);if(q<=0)continue;const r=Math.floor(i/larg),c=i%larg;pap1(xc+(c-(larg-1)/2)*66+(rnd(i+3)-.5)*26,L(-80,Y-32-r*31-rnd(i)*8,q*q),i,i%4?C.jaune:C.papier)}};
 tas(X(1022),4,d?-9:e.a,.8,2);if(d||t>e.b)tas(X(1112),5,d?-9:e.b,.8,3);if(d)tas(X(1400),190,e.c,2.6,11);
 et('1066',X(1066),Y+95,92,{r:0,bg:C.trou,c:'#fff'});et('GUILLAUME',X(1066),Y+185,56,{r:0});if(d)et('VERS 1400',X(1400),Y+100,110,{r:0,bg:C.jaune,...pop(t,e.d)});else{et('AVANT : UNE POIGNÉE',700,270,130,{...pop(t,e.a+.2)});if(t>e.b)et('JUSTE APRÈS : PRESQUE PAREIL !',1060,480,130,{bg:C.jaune,...pop(t,e.b+.3)})}
 fin('Schéma, pas à l’échelle. D’après l’Oxford English Dictionary')}
function bateau(X,Y){x.save();x.translate(X,Y);x.shadowColor='rgba(0,0,0,.5)';x.shadowBlur=14;x.shadowOffsetY=8;x.fillStyle='#7a3b12';x.beginPath();x.moveTo(-60,-10);x.quadraticCurveTo(0,22,60,-10);x.lineTo(44,26);x.lineTo(-44,26);x.closePath();x.fill();x.fillStyle='#fff';x.fillRect(-38,-86,76,62);x.fillStyle=RO;x.fillRect(-38,-86,19,62);x.fillRect(0,-86,19,62);x.restore()}
window.dessine=(n,t,D,e)=>{x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;A[n](t,D,e)};window.noms=Object.keys(A);window.pret=1;
