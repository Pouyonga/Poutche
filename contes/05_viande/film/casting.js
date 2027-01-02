const LU_=(t,l)=>{};
SCB.cast=t=>{C.fillStyle='#ffe3b3';C.fillRect(0,0,W,H);C.fillStyle='#e6a06c';C.fillRect(0,900,W,200);['dodji','basile','firmin','sena','philo','tonton','cate'].forEach((n,i)=>debout(n,150+i*270,1030,.62,t=>({f:[.4,-.3,.2,.3,-.3,.4,-.4][i],sour:.3}),t))};
SCB.cast2=t=>{C.fillStyle='#bfe3ea';C.fillRect(0,0,W,H);['bouchere','tantine','zem','philoJ','petitF','basileJ'].forEach((n,i)=>debout(n,170+i*315,1030,.62,t=>({f:[.4,-.3,.2,.3,-.3,.4][i],sour:.5}),t))};
SCB.tetes=t=>{C.fillStyle='#ffe3b3';C.fillRect(0,0,W,H);['philo','sena','firmin','basile'].forEach((n,i)=>perso(n,250+i*475,420,1.05,t=>({f:[-.3,.3,-.5,.15][i],g:{p:[-60,290],pose:'plat'},d:{p:[250,120],pose:'index'},bo:.3}),t))};
SCB.dos=t=>{C.fillStyle='#ffe3b3';C.fillRect(0,0,W,H);['philo','sena','firmin','basile'].forEach((n,i)=>perso(n,250+i*475,420,1.05,t=>({f:-1+.55*i,dos:i>1?1:0,si:-1,sour:-1}),t))};
for(const n of['courb','courbn','marcheb','lagune'])SCB['d_'+n]=t=>D_(n,t,1);
