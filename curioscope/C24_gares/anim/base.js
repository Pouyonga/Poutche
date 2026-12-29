const d3=window.d3,topo=window.topojson;
const w=await(await fetch('/world50')).json(),w1=await(await fetch('/world110')).json(),W=1920,H=1080;
const F=topo.feature(w,w.objects.countries).features.filter(f=>f.properties.name!=='Antarctica'),F1=topo.feature(w1,w1.objects.countries).features.filter(f=>f.properties.name!=='Antarctica');
const by=n=>F.find(f=>f.properties.name===n);
const C={mer:'#1E4A46',terre:'#DCCFAE',trait:'#8c8468',trou:'#A8402C',encre:'#17231F',jaune:'#E3B04B',papier:'#F6EEDC',vert:'#3F7D4A',bleu:'#9CCB6B',texte:'#A8402C'};
const mp=(f,t)=>({type:'Feature',properties:f.properties,geometry:{type:'MultiPolygon',coordinates:(f.geometry.type==='Polygon'?[f.geometry.coordinates]:f.geometry.coordinates).filter(t)}});
const gros=(f,n)=>mp(f,c=>c[0].length>=n);
const AFN='Algeria,Angola,Benin,Botswana,Burkina Faso,Burundi,Cabo Verde,Cameroon,Central African Rep.,Chad,Comoros,Congo,Dem. Rep. Congo,Côte d\'Ivoire,Djibouti,Egypt,Eq. Guinea,Eritrea,eSwatini,Ethiopia,Gabon,Gambia,Ghana,Guinea,Guinea-Bissau,Kenya,Lesotho,Liberia,Libya,Madagascar,Malawi,Mali,Mauritania,Morocco,Mozambique,Namibia,Niger,Nigeria,Rwanda,S. Sudan,Senegal,Sierra Leone,Somalia,Somaliland,South Africa,Sudan,Tanzania,Togo,Tunisia,Uganda,W. Sahara,Zambia,Zimbabwe'.split(',');
const af0=topo.merge(w,w.objects.countries.geometries.filter(g=>AFN.includes(g.properties.name)));
const G={gl:gros(by('Greenland'),60),af:mp({geometry:af0},c=>c[0].length>60),dz:by('Algeria'),fr:mp(by('France'),c=>c[0][0][0]>-6&&c[0][0][0]<11&&c[0][0][1]>40),mg:gros(by('Madagascar'),60),
 ak:mp(by('United States of America'),c=>c[0][0][1]>51&&c[0][0][0]<-129||c[0][0][0]>170),mx:gros(by('Mexico'),40),ru:gros(by('Russia'),40),ci:by("Côte d'Ivoire"),it:gros(by('Italy'),30),cm:by('Cameroon'),de:gros(by('Germany'),30),cd:by('Dem. Rep. Congo'),tg:by('Togo')};
const cv=document.getElementById('c'),x=cv.getContext('2d');let pap=null;{const i=new Image();i.src='/papier';try{await i.decode();pap=i}catch(e){}}
await document.fonts.load('800 40px B');await document.fonts.ready;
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
let et=function(t,X,Y,s,o={}){const a=o.a??1;if(a<=0)return;x.save();x.globalAlpha=cl(a);x.font=`800 ${s}px B`;x.fontStretch='condensed';const w=x.measureText(t).width+s*.36,h=s*1.1,k=o.z??1;x.translate(X,Y);x.rotate((o.r??-2)*Math.PI/180);x.scale(k,k);
 x.shadowColor='rgba(0,0,0,.55)';x.shadowBlur=24;x.shadowOffsetY=12;x.fillStyle=o.bg||C.papier;x.fillRect(-w/2,-h/2,w,h);x.shadowColor='transparent';x.fillStyle=o.c||C.encre;x.textAlign='center';x.textBaseline='middle';x.fillText(t,0,s*.05);x.restore()}
const pop=(t,a)=>({a:pr(t,a,.15),z:.6+.4*back(pr(t,a,.35))});
function fin(note='Carte simplifiée CurioScope',cl_){if(pap){x.save();x.globalCompositeOperation='multiply';x.drawImage(pap,0,0,W,H);x.restore()}
 if(note){x.save();x.font='800 30px B';const w_=x.measureText(note).width;x.fillStyle='rgba(30,22,18,.72)';const g_=cl_?28:W-w_-64;x.fillRect(g_,H-62,w_+36,46);x.fillStyle='#F3E6CD';x.textAlign='left';x.textBaseline='middle';x.fillText(note,g_+18,H-38);x.restore()}}
const fmt=n=>n.toLocaleString('fr-FR').replace(/\u202f/g,' ');
const g1=d3.geoMercatorRaw,g2=d3.geoEqualEarthRaw,ck=Math.cos(Math.PI/4),gp=(l,f)=>[l*ck,Math.sin(f)/ck],s2=Math.sqrt(Math.PI*(4+Math.PI));
const eck=(l,f)=>{let k=(2+Math.PI/2)*Math.sin(f),a=f/2;for(let i=0;i<12;i++){const ca=Math.cos(a);a-=(a+Math.sin(a)*(ca+2)-k)/(2*ca*(1+ca))}return [2/s2*l*(1+Math.cos(a)),2*Math.sqrt(Math.PI/(4+Math.PI))*Math.sin(a)]};
const lim=f=>cl(f,-1.05,1.466);
function mor(a,b,p,S0,S1,c0=[0,0],c1=[0,0],T=[W/2,H/2]){const raw=(l,f)=>{f=lim(f);const u=a(l,f),v=b(l,f);return [L(u[0]*S0,v[0]*S1,p)/100+0,L(u[1]*S0,v[1]*S1,p)/100]};return d3.geoProjection(raw).scale(100).translate([T[0]+L(c0[0],c1[0],p),T[1]+L(c0[1],c1[1],p)]).precision(.5)}
const ME=[0,175],SM=292; // Mercator plein cadre : 84°N en haut
const monde=(S=SM,dx=-20)=>d3.geoMercator().scale(S).translate([W/2+dx,H/2+190]).precision(.4).clipExtent([[-200,-900],[W+200,H+900]]);
const loin=(t,e)=>{};
const AF='#A8402C',AS='#2F6B3C',AFN_='#E8704F',ASN='#A6D476',NU='#0E2422',ME_='#1E4A46',PA='#E8DEC8',EN='#17231F',CR='#F6EEDC',BO='#8A5A3C',OC='#E3B04B',BR=AF,GR='#9a917c';
const alea=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
// papier déchiré à la main : bord irrégulier, tranche claire, ombre courte
const dech=(pts,j,seed)=>{const r=alea(seed),p=new Path2D();pts.forEach((a,i)=>{const b=pts[(i+1)%pts.length],n=Math.max(1,Math.round(Math.hypot(b[0]-a[0],b[1]-a[1])/22));for(let k=0;k<n;k++){const X=L(a[0],b[0],k/n)+(r()-.5)*j,Y=L(a[1],b[1],k/n)+(r()-.5)*j;i||k?p.lineTo(X,Y):p.moveTo(X,Y)}});p.closePath();return p};
const F_=(pts,c,o={})=>{const j=o.j??5,s=o.s??7;x.save();if(o.a!=null)x.globalAlpha*=o.a;const p=dech(pts,j,s);x.lineJoin='round';if(!o.plat){x.shadowColor='rgba(45,28,12,.5)';x.shadowBlur=o.o??9;x.shadowOffsetX=(o.o??9)*.45;x.shadowOffsetY=(o.o??9)*.7;x.strokeStyle=o.bord||'#F3E6CD';x.lineWidth=o.lw??4;x.stroke(dech(pts,j*1.3,s+1));x.shadowColor='transparent'}x.fillStyle=c;x.fill(p);x.restore()};
const Re=(X,Y,w,h,c,o)=>F_([[X,Y],[X+w,Y],[X+w,Y+h],[X,Y+h]],c,o);
const Ov=(X,Y,a,b,c,o={})=>F_(Array.from({length:o.n||18},(_,i)=>{const q=i/(o.n||18)*2*Math.PI;return[X+a*Math.cos(q),Y+b*Math.sin(q)]}),c,{j:3,...o});
et=(t,X,Y,s,o={})=>{const a=o.a??1;if(a<=0)return;x.save();x.globalAlpha=cl(a);x.font=`800 ${s}px B`;x.fontStretch='condensed';const w=x.measureText(t).width+s*.42,h=s*1.14,k=o.z??1;x.translate(X,Y);x.rotate((o.r??-1.5)*Math.PI/180);x.scale(k,k);F_([[-w/2,-h/2],[w/2,-h/2],[w/2,h/2],[-w/2,h/2]],o.bg||C.papier,{j:7,s:t.length*13+3,o:12,lw:3,bord:'#fff'});x.fillStyle=o.c||C.encre;x.textAlign='center';x.textBaseline='middle';x.fillText(t,0,s*.05);x.restore()};
const zoom=(z,cx,cy,f)=>{x.save();x.translate(W/2,H/2);x.scale(z,z);x.translate(-cx,-cy);f();x.restore()};
const tr=(X,Y,s,r,f)=>{x.save();x.translate(X,Y);x.rotate(r||0);x.scale(s,s);f();x.restore()};
const fleche=(P,c,lw=26)=>{const n=P.length,a=P[n-2],b=P[n-1],q=Math.atan2(b[1]-a[1],b[0]-a[0]);x.save();x.lineCap='round';x.lineJoin='round';x.shadowColor='rgba(45,28,12,.45)';x.shadowBlur=8;x.shadowOffsetY=6;for(const[C_,w]of[['#fff',lw+9],[c,lw]]){x.strokeStyle=x.fillStyle=C_;x.lineWidth=w;x.beginPath();P.forEach((p,i)=>i?x.lineTo(...p):x.moveTo(...p));x.stroke();x.beginPath();const u=lw*1.9+(w-lw)*.5;x.moveTo(b[0]+Math.cos(q)*u*1.1,b[1]+Math.sin(q)*u*1.1);x.lineTo(b[0]+Math.cos(q+2.3)*u,b[1]+Math.sin(q+2.3)*u);x.lineTo(b[0]+Math.cos(q-2.3)*u,b[1]+Math.sin(q-2.3)*u);x.closePath();x.fill();x.shadowColor='transparent'}x.restore()};
const croix=(X,Y,r,k)=>{x.save();x.strokeStyle=BR;x.lineCap='round';x.lineWidth=r*.24;const q=(a,b,c,d,p)=>{if(p>0){x.beginPath();x.moveTo(a,b);x.lineTo(L(a,c,p),L(b,d,p));x.stroke()}};q(X-r,Y-r,X+r,Y+r,cl(k*2));q(X+r,Y-r,X-r,Y+r,cl(k*2-1));x.restore()};
const nappe=(p,f,c,o={})=>{const s=Pt(p,f);x.save();if(o.dy)x.translate(0,-o.dy);x.lineJoin='round';x.shadowColor='rgba(45,28,12,.5)';x.shadowBlur=10+(o.dy||0);x.shadowOffsetY=7+(o.dy||0)*.8;x.strokeStyle='#F6EAD2';x.lineWidth=7;x.stroke(s);x.shadowColor='transparent';x.fillStyle=c;x.fill(s);x.restore()};

