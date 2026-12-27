// miniatures C17 : node miniature/mini.js A B C … -> miniature/<x>.jpg (silhouettes Natural Earth, étiquette et ficelle dessinées en code)
const fs=require('fs'),path=require('path'),{execSync}=require('child_process');const {chromium}=require(execSync('npm root -g').toString().trim()+'/playwright');
const M=process.env.MODS,ici=__dirname,R=ici+'/..';
const base=fs.readFileSync(R+'/anim/base.js','utf8').replace('W=1920,H=1080','W=1280,H=720');
const corps=fs.readFileSync(ici+'/idees.js','utf8');
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1280,height:720}});
const F={'/land10':M+'/world-atlas/land-10m.json','/papier':R+'/anim/papier.png','/page.js':null,'/f.ttf':R+'/../polices/Bricolage-800-etroit.ttf'};
await p.route('http://x.test/**',r=>{const u=new URL(r.request().url()).pathname;if(u==='/')return r.fulfill({contentType:'text/html',body:`<style>@font-face{font-family:B;font-weight:800;src:url(/f.ttf)}*{margin:0}canvas{display:block;font-family:B}</style><canvas id="c" width="1280" height="720"></canvas><script src="/m/d3-array/dist/d3-array.min.js"></script><script src="/m/d3-geo/dist/d3-geo.min.js"></script><script src="/m/topojson-client/dist/topojson-client.min.js"></script><script type="module" src="/page.js"></script>`});
if(u==='/page.js')return r.fulfill({contentType:'text/javascript',body:base+corps});const f=F[u]||(u.startsWith('/m/')?M+u.slice(2):u.startsWith('/i/')?R+'/assets'+u.slice(2):u.startsWith('/s/')?ici+u.slice(2):null);if(!f||!fs.existsSync(f)){console.log('manque',u);return r.fulfill({status:404,body:''})}r.fulfill({body:fs.readFileSync(f),contentType:/js$/.test(f)?'text/javascript':/png$/.test(f)?'image/png':/jpg$/.test(f)?'image/jpeg':/svg$/.test(f)?'image/svg+xml':/json$/.test(f)?'application/json':'font/ttf'})});
p.on('pageerror',e=>console.log('ERREUR',e.message));await p.goto('http://x.test/');await p.waitForFunction('window.pret',{timeout:15000});
for(const n of process.argv.slice(2)){await p.evaluate(n=>window.idee(n),n);await p.screenshot({path:`${ici}/${n}.png`});execSync(`convert ${ici}/${n}.png -quality 95 ${ici}/${n}.jpg`)}await b.close()})();
