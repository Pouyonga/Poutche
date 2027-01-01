const {chromium}=require('/opt/node-tools/node_modules/playwright');const fs=require('fs');const [,,mode,a,b]=process.argv;
(async()=>{const br=await chromium.launch(),p=await br.newPage({viewport:{width:1920,height:1080}});p.on('pageerror',e=>{console.error(e);process.exit(1)});
p.on("console",m=>console.log(m.text()));await p.goto('file://'+__dirname+'/page.html');await p.evaluate(()=>go());
const shot=async(t,f)=>fs.writeFileSync(f,Buffer.from((await p.evaluate(t=>{render(t);return document.getElementById('c').toDataURL('image/jpeg',.94)},t)).split(',')[1],'base64'));
if(mode=='ap'){for(const t of a.split(','))await shot(+t,`ap_${(+t).toFixed(1).padStart(5,'0')}.jpg`)}else for(let i=+a;i<+b;i+=4)await shot(i/30,`fr/${String(i).padStart(5,'0')}.jpg`);await br.close()})()
