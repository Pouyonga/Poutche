// Corrige les frontières du fond Natural Earth (usage ONU) : Crimée → Ukraine, Sahara occidental coupé à 27°40' N.  node anim/frontieres.js
const fs=require('fs'),M=process.env.MODS,tc=require(M+'/topojson-client'),ts=require(M+'/topojson-server');
for(const q of ['50m','10m']){const w=JSON.parse(fs.readFileSync(`${M}/world-atlas/countries-${q}.json`)),O=w.objects.countries,g=n=>O.geometries.find(x=>x.properties.name===n);
 const ring=a=>tc.feature(w,{type:'Polygon',arcs:a}).geometry.coordinates[0];
 const ru=g('Russia'),uk=g('Ukraine'),crim=a=>{const r=ring(a),X=r.map(p=>p[0]),Y=r.map(p=>p[1]);const cx=(Math.min(...X)+Math.max(...X))/2,cy=(Math.min(...Y)+Math.max(...Y))/2;return cx>32.3&&cx<36.4&&cy>44.2&&cy<46.2&&Math.max(...X)<36.8};
 const cr=ru.arcs.filter(crim);console.log(q,'polygones de Crimée :',cr.length);
 const ukN=tc.mergeArcs(w,[uk,{type:'MultiPolygon',arcs:cr}]);ru.arcs=ru.arcs.filter(a=>!cr.includes(a));Object.assign(uk,{type:'MultiPolygon',arcs:ukN.arcs});
 const ma=g('Morocco'),ws=g('W. Sahara'),mm=tc.merge(w,[ma,ws]).coordinates.sort((a,b)=>b[0].length-a[0].length),R=mm[0][0].slice(0,-1),lat=27.6667;
 let t=0;R.forEach((p,i)=>{if(Math.hypot(p[0]+8.67,p[1]-lat)<Math.hypot(R[t][0]+8.67,R[t][1]-lat))t=i});console.log(' point triple',R[t]);
 const A=[...R.slice(t),...R.slice(0,t)];let k=-1,c;for(let i=1;i<A.length-1;i++){const a=A[i],b=A[i+1];if((a[1]-lat)*(b[1]-lat)<0&&a[0]<-12){k=i;const f=(lat-a[1])/(b[1]-a[1]);c=[a[0]+f*(b[0]-a[0]),lat]}}console.log(' côte',c);
 const L=[];for(let i=1;i<40;i++)L.push([c[0]+(A[0][0]-c[0])*i/40,c[1]+(A[0][1]-c[1])*i/40]);
 const P1=[...A.slice(0,k+1),c,...L,A[0]],P2=[c,...A.slice(k+1),A[0],...L.slice().reverse(),c],my=p=>p.reduce((s,v)=>s+v[1],0)/p.length,[N,Z]=my(P1)>my(P2)?[P1,P2]:[P2,P1];
 const fc=tc.feature(w,O);for(const f of fc.features){if(f.properties.name==='Morocco')f.geometry={type:'MultiPolygon',coordinates:[[N],...mm.slice(1)]};if(f.properties.name==='W. Sahara')f.geometry={type:'Polygon',coordinates:[Z]}}
 const T=ts.topology({countries:fc});fs.writeFileSync(`${__dirname}/monde_${q}.json`,JSON.stringify(T));console.log(' ',T.objects.countries.geometries.length,'pays,',T.arcs.length,'arcs contre',w.arcs.length)}
