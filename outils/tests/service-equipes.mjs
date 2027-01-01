import http from 'node:http';import crypto from 'node:crypto';import {createRequire} from 'node:module';const ece=createRequire(import.meta.url)('http_ece');
const now=Date.now(),iso=m=>new Date(now+m*6e4).toISOString().replace(/:\d\d\.\d+Z/,'Z');
const D={comps:{six:{short:'Six Nations',tv:['France 2'],tables:[{rows:[{t:'Zimbabwe'}]}],matches:{b1:{t:iso(59),h:'France',a:'Pays de Galles',v:'Stade de France'},b2:{t:iso(200),h:'France',a:'Italie'},b3:{t:iso(300),h:'Irlande',a:'Italie'},b4:{d:'2027-09-04',h:'France',a:'Écosse'},b5:{t:iso(-5000),h:'France',a:'Japon',hs:3,as:0}}}}};
const ecdh=crypto.createECDH('prime256v1');ecdh.generateKeys();const auth=crypto.randomBytes(16);let recus=[],mode=201,cle;
http.createServer((q,r)=>{let b=[];q.on('data',x=>b.push(x));q.on('end',()=>{if(q.url.startsWith('/data')){r.end(JSON.stringify(D));return}
  const body=Buffer.concat(b);let txt;try{txt=JSON.parse(ece.decrypt(body,{version:'aes128gcm',privateKey:ecdh,authSecret:auth}).toString())}catch(e){txt='DECHIFFREMENT '+e.message}
  const [,t,k]=q.headers.authorization.match(/^vapid t=(.+), k=(.+)$/),[h,p,s]=t.split('.'),raw=Buffer.from(k,'base64url'),key=crypto.createPublicKey({key:{kty:'EC',crv:'P-256',x:raw.subarray(1,33).toString('base64url'),y:raw.subarray(33).toString('base64url')},format:'jwk'});
  recus.push({url:q.url,txt,sig:crypto.verify('sha256',Buffer.from(h+'.'+p),{key,dsaEncoding:'ieee-p1363'},Buffer.from(s,'base64url')),jwt:JSON.parse(Buffer.from(p,'base64url')),ttl:q.headers.ttl});r.statusCode=mode;r.end()})}).listen(9001);
const U='http://127.0.0.1:8790',tel=n=>({endpoint:'http://127.0.0.1:9001/p/'+n,keys:{p256dh:ecdh.getPublicKey().toString('base64url'),auth:auth.toString('base64url')}});
const P=async(p,b,o='https://tonkud.github.io')=>{const r=await fetch(U+p,{method:'POST',headers:{origin:o,'content-type':'application/json'},body:JSON.stringify(b)});return[r.status,await r.json()]};
const tic=async()=>{const r=await fetch(U+'/cdn-cgi/handler/scheduled');await r.text();return r.status};
const ok=(n,c,x)=>console.log(c?'ok ':'ECHEC',n,c?'':JSON.stringify(x));

const E=(n,e,on=true)=>P('/equipe',{tel:tel(n),equipe:e,on}),B=(n,m,on)=>P('/cloche',{tel:tel(n),match:m,on}),j=l=>[...l].sort().join();let x;
x=await E(1,'France');ok('suivre la France',x[0]===200&&j(x[1].matchs)==='b1,b2,b4'&&j(x[1].equipes)==='France',x);
x=await E(1,'Atlantide');ok('equipe inconnue',x[0]===404,x);x=await E(1,'Zimbabwe');ok('equipe sans match',x[0]===200&&x[1].equipes.length===2&&x[1].matchs.length===3,x);await E(1,'Zimbabwe',false);
x=await B(1,'b2',false);ok('un match decoche',j(x[1].matchs)==='b1,b4'&&j(x[1].equipes)==='France',x);x=await P('/mes-cloches',{tel:tel(1)});ok('garde apres reouverture',j(x[1].matchs)==='b1,b4',x);
x=await B(1,'b2',true);ok('recoche',j(x[1].matchs)==='b1,b2,b4',x);await B(1,'b2',false);x=await E(1,'Italie');ok('deux equipes',j(x[1].matchs)==='b1,b2,b3,b4',x);
await E(2,'France');await B(2,'b1',false);await E(3,'Pays de Galles');await B(4,'b2',true);await E(4,'France');await E(5,'Irlande');
x=await P('/equipe',{tel:tel(6),equipe:'France',on:true},'https://autre.fr');ok('autre origine refusee',x[0]===403,x);x=await P('/equipe',{tel:{...tel(6),keys:{}},equipe:'France',on:true});ok('cles invalides',x[0]===400,x);
recus=[];await tic();ok('alerte : 1, 3 et 4 seulement',j(recus.map(r=>r.url))==='/p/1,/p/3,/p/4'&&recus.every(r=>r.sig&&r.txt.tag==='b1'),recus.map(r=>[r.url,r.txt]));console.log(recus[0]?.txt?.texte);
recus=[];await tic();ok('pas de doublon',recus.length===0,recus.length);
x=await E(4,'France',false);ok('coche seule gardee',j(x[1].matchs)==='b2'&&!x[1].equipes.length,x);
x=await P('/essai',{tel:tel(3)});ok('essai avec equipe seule',x[1].ok,x);
await E(3,'Pays de Galles',false);x=await P('/essai',{tel:tel(3)});ok('telephone oublie',x[0]===404,x);
await B(5,'b3',false);x=await P('/mes-cloches',{tel:tel(5)});ok('equipe suivie sans match',j(x[1].equipes)==='Irlande'&&!x[1].matchs.length,x);x=await B(5,'b3',true);ok('remise',j(x[1].matchs)==='b3',x);
mode=410;await P('/essai',{tel:tel(5)});x=await P('/mes-cloches',{tel:tel(5)});ok('expire efface',!x[1].equipes.length&&!x[1].matchs.length,x);
process.exit()
