// « Le cahier de Lomé », mise en scène complète. Un plan = pn(début en secondes, dessin(u depuis le début, t), sans vignette ?)
const pn=(T,f,v)=>PLB.push([T,f,v]);const M_=(k,w,n)=>mo(k,w.toLowerCase(),n);
const rire=t=>.35+.35*Math.abs(Math.sin(t*9)),parleN=(t,a,b)=>t>a&&t<b?.15+.4*Math.abs(Math.sin(t*11)*Math.sin(t*4.3+1)):0;
const Z=(u,a,b,d)=>lerp(a,b,ss(0,d,u));
const gros=(n,t,u,E,x=960,y=430,z=1.35,o={})=>zoomer(entree(u),960,500,()=>perso(n,x,y,z,E,t,o));
const serre=(c=14,y=250)=>()=>cahierB(c,y,.72,-.06),TENIR={g:{p:[52,270],pose:'tient'},d:{p:[-30,330],pose:'tient'}},JOINT={g:{p:[-34,390],pose:'plat'},d:{p:[46,404],pose:'plat'}},HANCHE={g:{p:[-150,345],pose:'poing'},d:{p:[150,345],pose:'poing'}};
const bulleN=(s,x,y,k,c='#ffc53d',z=170)=>{if(k>0)pos(x,y,Math.max(.01,geste_(cl(k))),-.06,()=>txt(s,0,0,z,c,TR,.12))};
const foule=(t,seul)=>{if(!seul)debout('voisine',-60+((t*58)%2200),830,.27,t=>({f:.6,b:.3}),t,{pas:1,dessus:()=>{}});debout('oncle2',2050-((t*50+300)%2300),845,.28,t=>({f:-.6,b:-.3}),t,{pas:1});debout('cliente',520,800,.25,t=>({f:-.3+.2*Math.sin(t),bo:parleN(t,0,999)*.8,g:{p:[-250,210+20*Math.sin(t*3)],pose:'paume'}}),t)};
const feuMaison=(t,k=1)=>{flam(t,[[590,735,150,300*k,1],[1334,735,150,320*k,5],[960,945,250,470*k,9]]);flam(t,[[640,205,300,210*k,13],[960,200,340,290*k,17],[1290,205,280,230*k,21]]);halo_(960,600,900,'#ff8a30',.30+.08*br(t*7))};
const fumee=(t,n=6)=>{for(let i=0;i<n;i++){const u=(t*.12+i/n)%1;C.globalAlpha=.34*Math.sin(u*Math.PI);rondP(700+i*100+Math.sin(t+i)*60-u*160,220-u*420,70+u*130,'#3a1638')}C.globalAlpha=1};
