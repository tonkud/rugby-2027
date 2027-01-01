import http from 'node:http';import crypto from 'node:crypto';import {createRequire} from 'node:module';const ece=createRequire(import.meta.url)('http_ece');
const now=Date.now(),iso=m=>new Date(now+m*6e4).toISOString().replace(/:\d\d\.\d+Z/,'Z');
const D={comps:{six:{short:'Six Nations',tv:['France 2','beIN Sports','Canal+?'],matches:{a1:{t:iso(62),h:'France',a:'Pays de Galles',v:'Stade de France'},a2:{t:iso(200),h:'Irlande',a:'Italie'},a3:{t:iso(20),h:'X',a:'Y'},a4:{d:'2027-09-01',h:'France',a:'Fidji',v:'Stade de France'},a5:{d:'2026-12-20',h:'France',a:'Japon'},a6:{d:'2027-09-02',x:'Affiches à déterminer'}}}}};
const ecdh=crypto.createECDH('prime256v1');ecdh.generateKeys();const auth=crypto.randomBytes(16);let recus=[],mode=201,cle;
http.createServer((q,r)=>{let b=[];q.on('data',x=>b.push(x));q.on('end',()=>{if(q.url.startsWith('/data')){r.end(JSON.stringify(D));return}
  const body=Buffer.concat(b);let txt;try{txt=JSON.parse(ece.decrypt(body,{version:'aes128gcm',privateKey:ecdh,authSecret:auth}).toString())}catch(e){txt='DECHIFFREMENT '+e.message}
  const [,t,k]=q.headers.authorization.match(/^vapid t=(.+), k=(.+)$/),[h,p,s]=t.split('.'),raw=Buffer.from(k,'base64url'),key=crypto.createPublicKey({key:{kty:'EC',crv:'P-256',x:raw.subarray(1,33).toString('base64url'),y:raw.subarray(33).toString('base64url')},format:'jwk'});
  recus.push({url:q.url,txt,sig:crypto.verify('sha256',Buffer.from(h+'.'+p),{key,dsaEncoding:'ieee-p1363'},Buffer.from(s,'base64url')),jwt:JSON.parse(Buffer.from(p,'base64url')),ttl:q.headers.ttl});r.statusCode=mode;r.end()})}).listen(9001);
const U='http://127.0.0.1:8790',tel=n=>({endpoint:'http://127.0.0.1:9001/p/'+n,keys:{p256dh:ecdh.getPublicKey().toString('base64url'),auth:auth.toString('base64url')}});
const P=async(p,b,o='https://tonkud.github.io')=>{const r=await fetch(U+p,{method:'POST',headers:{origin:o,'content-type':'application/json'},body:JSON.stringify(b)});return[r.status,await r.json()]};
const tic=async()=>{const r=await fetch(U+'/cdn-cgi/handler/scheduled');await r.text();return r.status};
const ok=(n,c,x)=>console.log(c?'ok ':'ECHEC',n,c?'':JSON.stringify(x));
cle=(await(await fetch(U+'/cle')).json()).cle;ok('cle',Buffer.from(cle,'base64url').length===65,cle);
let x;x=await P('/cloche',{tel:tel(1),match:'a1',on:true},'https://autre.fr');ok('autre origine refusee',x[0]===403,x);
x=await P('/cloche',{tel:{...tel(1),endpoint:'https://evil.example/x'},match:'a1',on:true});ok('adresse inconnue refusee',x[0]===400,x);
x=await P('/cloche',{tel:tel(1),match:'a1',on:true});ok('cloche a1',x[0]===200&&x[1].matchs[0]==='a1',x);
x=await P('/cloche',{tel:tel(1),match:'a2',on:true});ok('cloche a2',x[1].matchs.length===2,x);
x=await P('/cloche',{tel:tel(1),match:'a3',on:true});ok('trop tard',x[0]===409,x);
x=await P('/cloche',{tel:tel(1),match:'a4',on:true});ok('sans horaire acceptee',x[0]===200&&x[1].matchs.includes('a4'),x);x=await P('/cloche',{tel:tel(1),match:'a5',on:true});ok('sans horaire, passe',x[0]===409,x);x=await P('/cloche',{tel:tel(1),match:'a6',on:true});ok('emplacement refuse',x[0]===404,x);
x=await P('/mes-cloches',{tel:tel(1)});ok('liste',x[1].matchs.length===3,x);x=await P('/mes-cloches',{tel:tel(9)});ok('liste vide',x[1].matchs.length===0,x);
x=await P('/essai',{tel:tel(1)});ok('essai',x[1].ok&&recus[0]?.txt.tag==='essai'&&recus[0].sig&&recus[0].jwt.aud==='http://127.0.0.1:9001',[x,recus]);x=await P('/essai',{tel:tel(1)});ok('essai trop rapproche',x[0]===429,x);
for(let i=2;i<=46;i++)await P('/cloche',{tel:tel(i),match:'a1',on:true});
recus=[];await tic();ok('pas encore (61 min)',recus.length===0,recus.length);
console.log('attente…');while(Date.parse(D.comps.six.matches.a1.t)-Date.now()>60.4*6e4)await new Promise(r=>setTimeout(r,1000));
recus=[];mode=500;await tic();ok('panne : 40 essais, rien de marque',recus.length===40,recus.length);recus=[];mode=201;
await tic();const n1=recus.length;await tic();ok('40 puis 6',n1===40&&recus.length===46&&new Set(recus.map(r=>r.url)).size===46,[n1,recus.length]);console.log(recus[0].txt);ok('tout dechiffre et signe',recus.every(r=>r.sig&&r.txt.titre),0);
recus=[];await tic();ok('pas de doublon',recus.length===0,recus.length);
ok('aucune alerte sans horaire',!recus.some(r=>r.txt.tag==='a4'),0);
D.comps.six.matches.a4.t=iso((Date.now()-now)/6e4+59);console.log('horaire annonce, attente du cache 5 min');await new Promise(r=>setTimeout(r,302e3));recus=[];await tic();ok('alerte calee sur le nouvel horaire',recus.length===1&&recus[0].txt.tag==='a4',recus.map(r=>r.txt));console.log(recus[0]?.txt);recus=[];await tic();ok('une seule fois',recus.length===0,0);x=await P('/cloche',{tel:tel(1),match:'a4',on:false});
x=await P('/cloche',{tel:tel(1),match:'a2',on:false});ok('annuler',x[1].matchs.join()==='a1',x);x=await P('/cloche',{tel:tel(1),match:'a1',on:false});x=await P('/essai',{tel:tel(1)});ok('telephone oublie',x[0]===404,x);
await new Promise(r=>setTimeout(r,100));mode=410;x=await P('/essai',{tel:tel(2)});x=await P('/mes-cloches',{tel:tel(2)});ok('abonnement expire efface',x[1].matchs.length===0,x);
process.exit()
