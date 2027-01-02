# Images chiffrées de l'app : copie gardée sur le téléphone, affichée tout de suite, puis remplacée dès qu'une version plus récente est en ligne,
# même si le réseau est lent. version.json (minuscule) dit ce qui est en ligne : page et fichiers d'images.
import hashlib,json,os,re,sys
JS="""// Photos : fichiers chiffrés (AES-GCM). La clé tirée du code reste sur l'appareil ; le code n'y est pas gardé.
const PAGE='@PAGE@',FI=@FICHIERS@;
const hex=b=>[...new Uint8Array(b)].map(x=>x.toString(16).padStart(2,'0')).join(''),unhex=t=>new Uint8Array((t.match(/../g)||[]).map(x=>parseInt(x,16)));
let cle=null,ivs={},parties={},occupe=false,vuLe=0,panne=false;
const coffre=()=>caches.open('images-@APP@');
async function garde0(f){try{const r=await(await coffre()).match(f);return r?new Uint8Array(await r.arrayBuffer()):null}catch{return null}}
async function telech(f,v=''){const r=await fetch(f+(v&&'?v='+v),{cache:'no-cache'}).catch(()=>{throw{code:'net'}});if(!r.ok)throw{code:'net'};const b=new Uint8Array(await r.arrayBuffer());try{await(await coffre()).put(f,new Response(b.slice()))}catch{}return b}
async function keyOf(code){const e=await garde0(FI[0])||await telech(FI[0]),n=(code.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase().match(/[a-z]+/g)||[]).join(' ');
  return crypto.subtle.deriveBits({name:'PBKDF2',hash:'SHA-256',salt:e.slice(4,20),iterations:600000},await crypto.subtle.importKey('raw',new TextEncoder().encode(n),'PBKDF2',false,['deriveBits']),256)}
async function ouvrir(e,bits){let d;
  try{d=new Uint8Array(await crypto.subtle.decrypt({name:'AES-GCM',iv:e.slice(20,32)},await crypto.subtle.importKey('raw',bits,'AES-GCM',false,['decrypt']),e.slice(32)))}catch{throw{code:'bad'}}
  const n=new DataView(d.buffer).getUint32(0),h=JSON.parse(new TextDecoder().decode(d.subarray(4,4+n)));@PLUS@
  return Object.fromEntries(Object.entries(h).map(([id,[o,l,t]])=>[id,URL.createObjectURL(new Blob([d.subarray(4+n+o,4+n+o+l)],{type:t}))]))}
async function montreI(f,b,bits){const o=await ouvrir(b,bits),vieux=parties[f],neuf=!Object.keys(photos).length;parties[f]=o;photos=Object.assign({},...FI.map(x=>parties[x]||{}));ivs[f]=hex(b.slice(20,32));
  if(comps.length){hero();tabs();view();if(neuf)centre()}fam();if(vieux)setTimeout(()=>Object.values(vieux).forEach(u=>URL.revokeObjectURL(u)),8000)}
// D'abord les copies du téléphone, puis ce qui a changé en ligne.
async function unlock(bits){for(const f of FI){const b=ivs[f]?null:await garde0(f);if(b)await montreI(f,b,bits)}cle=bits;fam();await verifieI()}
async function verifieI(){if(occupe)return;occupe=true;vuLe=Date.now();panne=false;
  try{const r=await fetch('version.json?t='+vuLe,{cache:'no-store'});if(!r.ok)throw{code:'net'};const v=await r.json();
    // Nouvelle version de l'app elle-même : un seul rechargement par version, jamais pendant qu'une fenêtre est ouverte.
    if(v.page&&v.page!==PAGE&&store.get('@APP@-page')!==v.page&&!document.querySelector('dialog[open]')){store.set('@APP@-page',v.page);location.reload();return}
    if(cle)for(const f of FI)if(v[f]&&v[f]!==ivs[f])await montreI(f,await telech(f,v[f]),cle)}
  catch(x){if(x?.code==='bad')throw x;panne=true;if(cle&&!ivs[FI[0]])try{await montreI(FI[0],await telech(FI[0]),cle);panne=false}catch{}}
  finally{occupe=false;fam()}}
// Sans code, un bandeau en haut et la ligne du bas le proposent. Avec le code, ils disparaissent dès que les images sont là.
function fam(){const ok=!!(cle||store.get('@APP@-cle')),n=Object.keys(photos).length;$('fam').hidden=ok;$('bande').hidden=ok&&n>0;$('bandb').hidden=ok;
  $('bandt').textContent=ok?(panne?'Les photos ne se chargent pas. Vérifiez votre connexion, puis rouvrez l’app.':'Chargement des photos…'):'@MASQUE@'}
fam();
for(const i of['famb','bandb'])$(i).addEventListener('click',()=>{$('codem').textContent='';$('code').showModal();$('codei').focus()});
$('codex').addEventListener('click',()=>$('code').close());
$('codef').addEventListener('submit',async e=>{e.preventDefault();const b=$('codeo');if(b.disabled||!$('codei').value.trim())return;b.disabled=true;$('codem').textContent='Vérification…';
  try{const k=await keyOf($('codei').value);await ouvrir(await garde0(FI[0])||await telech(FI[0]),k);store.set('@APP@-cle',hex(k));$('codei').value='';$('code').close();unlock(k).catch(()=>{})}
  catch(x){$('codem').textContent=x?.code==='bad'?'Ce code ne correspond pas. Vérifiez les six mots.':'Les photos ne se chargent pas. Vérifiez votre connexion, puis réessayez.'}
  b.disabled=false});
// Même code pour le rugby et le tennis : saisi dans l'un, il sert aussi à l'autre dans le même navigateur.
{const k=store.get('@APP@-cle')||store.get('@AUTRE@-cle');if(k)store.set('@APP@-cle',k);(k?unlock(unhex(k)):verifieI()).catch(x=>{if(x?.code==='bad'){cle=null;store.set('@APP@-cle','');fam()}})}
document.addEventListener('visibilitychange',()=>{if(!document.hidden&&Date.now()-vuLe>60000)verifieI().catch(()=>{})});
"""
BANDE='<div id="bande" hidden><div class="in"><span id="bandt"></span> <button type="button" id="bandb">Entrer le code</button></div></div>\n'
CSS='#bande{background:var(--fav)}#bande .in{display:flex;align-items:center;justify-content:space-between;gap:12px;min-height:48px;padding-top:6px;padding-bottom:6px;font-weight:600;font-size:15px}#bandb{flex:none;min-height:36px;padding:0 14px;border:0;border-radius:10px;background:var(--ink);color:var(--bg);font:600 15px "Hanken Grotesk",sans-serif;cursor:pointer}#bande[hidden],#bandb[hidden]{display:none}'
def js(app,fichiers,masque,plus=''):
    s=JS
    for a,b in(('@APP@',app),('@AUTRE@','rugby' if app=='tennis' else 'tennis'),('@FICHIERS@',json.dumps(fichiers)),('@MASQUE@',masque),('@PLUS@',plus)): s=s.replace(a,b)
    return s
# Dernière étape de la fabrication : numéro de version de la page, tiré de son contenu.
def tamponne(f='site/index.html'):
    s=open(f).read(); assert s.count('@PAGE@')==1; h=hashlib.sha256(s.encode()).hexdigest()[:16]; open(f,'w').write(s.replace('@PAGE@',h)); print('version de la page',h)
def version(d='.'):
    v={'page':re.search(r"const PAGE='(\w+)'",open(f'{d}/index.html').read())[1]}
    for f in sorted(os.listdir(d)):
        if f.endswith('.enc'): v[f]=open(f'{d}/{f}','rb').read(32)[20:32].hex()
    json.dump(v,open(f'{d}/version.json','w')); print(v)
# À lancer à la racine du dépôt avant chaque envoi : python3 outils/chargement.py
if __name__=='__main__': version(sys.argv[1] if len(sys.argv)>1 else '.')
