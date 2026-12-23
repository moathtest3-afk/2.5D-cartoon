import http from 'http';import fs from 'fs';import path from 'path';import {createRequire} from 'module';import {spawn} from 'child_process';
const require=createRequire('/opt/node22/lib/node_modules/');let pw;try{pw=require('playwright')}catch{pw=(await import('playwright')).default}
const root=process.cwd();const mime={js:'text/javascript',html:'text/html',json:'application/json',woff2:'font/woff2'};
const srv=http.createServer((q,r)=>{let p=decodeURIComponent(q.url.split('?')[0]);p=p.startsWith('/node_modules')?root+p:root+'/web'+(p=='/'?'/index.html':p);fs.readFile(p,(e,d)=>{if(e){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':mime[p.split('.').pop()]||'application/octet-stream'});r.end(d)})}).listen(0);
const [mode,...a]=process.argv.slice(2);const s=mode=='stills'?(process.env.S||.4):1;
const br=await pw.chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const pg=await br.newPage();pg.on('console',m=>{const t=m.text();if(!/GPU stall|swiftshader|404/i.test(t))console.log('>',t.slice(0,300))});pg.on('pageerror',e=>console.log('ERR',e.message,(e.stack||'').slice(0,400)));
await pg.goto(`http://localhost:${srv.address().port}/?s=${s}${process.env.CLEAN?'&clean=1':''}`);await pg.waitForFunction('window.ready',null,{timeout:120000});
const get=async(t,q)=>Buffer.from((await pg.evaluate(([t,q])=>grab(t,q),[t,q])).split(',')[1],'base64');
if(mode=='stills'){const dir=a[1];fs.mkdirSync(dir,{recursive:true});for(const t of a[0].split(',')){const t0=Date.now();fs.writeFileSync(`${dir}/${String((+t).toFixed(2)).padStart(6,'0')}.jpg`,await get(+t,.9));if(process.env.T)console.log(t,Date.now()-t0,'ms')}}
else if(mode=='caps'){fs.mkdirSync(a[2],{recursive:true});for(let f=+a[0];f<+a[1];f++){const d=await pg.evaluate(t=>capOnly(t),f/30+.001);fs.writeFileSync(`${a[2]}/${String(f).padStart(5,'0')}.png`,Buffer.from(d.split(',')[1],'base64'))}}
else{const [f0,f1,out]=[+a[0],+a[1],a[2]];fs.mkdirSync(out,{recursive:true});const t0=Date.now();let n=0;for(let f=f0;f<f1;f++){const p=`${out}/${String(f).padStart(5,'0')}.jpg`;if(fs.existsSync(p)&&fs.statSync(p).size>1000)continue;const b=await get(f/30+.001,.95);fs.writeFileSync(p+'.t',b);fs.renameSync(p+'.t',p);n++;if(n%50==0)console.log(f,((Date.now()-t0)/n).toFixed(0)+'ms/f')}}
await br.close();srv.close();
