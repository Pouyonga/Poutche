PLB.sort((a,b)=>a[0]-b[0]);
SCB.film=t=>{tGlob=t;let i=PLB.length-1;while(i&&t<PLB[i][0])i--;const p=PLB[i];C.save();p[1](t-p[0],t);C.restore();C.globalAlpha=1;if(!p[2])vign('#2a0f3c',.40)};
window.DEBUTS=()=>PLB.map(p=>p[0]);
