// node rendu.js image <style> <t> <bouche|-> <sortie.jpg> ... | node rendu.js film <style> <i0> <i1> <sortie.mp4>
const {chromium}=require('playwright'),fs=require('fs'),{spawn}=require('child_process');
(async()=>{const a=process.argv.slice(2),b=await chromium.launch({args:['--allow-file-access-from-files','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']}),p=await b.newPage();p.on('pageerror',e=>{console.error('ERREUR',e.message);process.exitCode=1});await p.goto('file://'+__dirname+'/page_mini.html');await p.evaluate(()=>pret);
const im=async(n,t,m)=>Buffer.from((await p.evaluate(([n,t,m])=>rendre(n,t,m),[n,t,m])).split(',')[1],'base64');
if(a[0]==='image')for(let i=1;i<a.length;i+=4)fs.writeFileSync(a[i+3],await im(a[i],+a[i+1],a[i+2]==='-'?null:+a[i+2]));
if(a[0]==='film'){const f=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-r','25','-i','-','-vf','scale=1920:1080:flags=lanczos','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p','-threads','1',a[4]],{stdio:['pipe','inherit','inherit']});for(let i=+a[2];i<+a[3];i++)if(!f.stdin.write(await im(a[1],i/25,null)))await new Promise(r=>f.stdin.once('drain',r));f.stdin.end();await new Promise(r=>f.on('close',r))}
await b.close()})();
