// rendu par morceau : node rendu.js <numéro> <nb morceaux> ; un encodeur ffmpeg par morceau, sans images sur le disque
const{chromium}=require('/opt/node-tools/node_modules/playwright'),{spawn}=require('child_process');const[,,i,n]=process.argv.map(Number),DUR=393.4,F=Math.round(DUR*30),a=Math.floor(F*i/n),b=Math.floor(F*(i+1)/n);
(async()=>{const br=await chromium.launch(),p=await br.newPage();p.on('pageerror',e=>{console.error(e);process.exit(1)});await p.goto('file://'+__dirname+'/page.html');await p.evaluate(()=>go());
const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-threads','1','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',`seg/s${i}.mp4`],{stdio:['pipe','inherit','inherit']});
for(let f=a;f<b;f++){const d=await p.evaluate(t=>{render(t);return document.getElementById('c').toDataURL('image/jpeg',.94)},f/30);if(!ff.stdin.write(Buffer.from(d.split(',')[1],'base64')))await new Promise(r=>ff.stdin.once('drain',r))}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await br.close()})()
