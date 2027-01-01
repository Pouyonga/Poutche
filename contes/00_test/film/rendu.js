// node rendu.js planche <sortie.png>            | node rendu.js image <plan> <u> <sortie> [...]  (aperçus)
// node rendu.js film <debut> <fin> <sortie.mp4>  (images [debut, fin[ du film, à 25 i/s)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),{spawn}=require('child_process');
(async()=>{const a=process.argv.slice(2),b=await chromium.launch({args:['--allow-file-access-from-files']}),p=await b.newPage({viewport:{width:1920,height:1080}});
p.on('pageerror',e=>{console.error('ERREUR',e.message);process.exitCode=1});p.on('console',m=>console.log(m.text()));
await p.goto('file://'+path.join(__dirname,'page.html'));await p.evaluate(()=>document.fonts.ready.then(()=>Promise.all([...document.fonts].map(f=>f.load()))));
const ecrire=async(f,js,arg)=>fs.writeFileSync(f,Buffer.from((await p.evaluate(js,arg)).split(',')[1],'base64'));
if(a[0]==='planche')await ecrire(a[1],()=>planche());
if(a[0]==='fn')for(let i=1;i<a.length;i+=2)await ecrire(a[i+1],n=>window[n](),a[i]);
if(a[0]==='image')for(let i=1;i<a.length;i+=3)await ecrire(a[i+2],([n,u])=>apercu(n,u),[a[i],+a[i+1]]);
if(a[0]==='temps'){for(let i=1;i<a.length;i+=2)await ecrire(a[i+1],t=>instant(t),+a[i])}
if(a[0]==='film'){const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-r','25','-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p','-threads','1',a[3]],{stdio:['pipe','inherit','inherit']});
 for(let i=+a[1];i<+a[2];i++){const d=await p.evaluate(t=>instant(t,1),i/25);if(!ff.stdin.write(Buffer.from(d.split(',')[1],'base64')))await new Promise(r=>ff.stdin.once('drain',r))}
 ff.stdin.end();await new Promise(r=>ff.on('close',r))}
await b.close()})();
