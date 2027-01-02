# Fabrique le site autonome (GitHub Pages) dans site/, à partir de pub/.
import os,shutil,json,glob,io
from PIL import Image
os.makedirs('site',exist_ok=True)
s=open('pub/index.html').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
ff=''
for fam,d,ws in(('Hanken Grotesk','hanken-grotesk',(400,600,700)),):
    for w in ws:
        n=f'{d}-{w}.woff2'; f='polices/'+n; shutil.copy(f,'site/'+n)
        ff+=f"@font-face{{font-family:'{fam}';font-weight:{w};font-display:swap;src:url({n}) format('woff2')}}\n"
i=s.index('<link rel="stylesheet" href="https://fonts.googleapis'); j=s.index('\n',i)
s=s[:i]+'''<meta name="robots" content="noindex,nofollow">
<meta name="theme-color" content="#17693f">
<meta name="color-scheme" content="light">
<meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="Rugby 2027">
<link rel="apple-touch-icon" href="ballon-180.png"><link rel="icon" href="ballon-192.png"><link rel="manifest" href="manifest.webmanifest">
<style>
'''+ff+'''/* Plein écran sur iPhone : le vert passe sous l'heure. iOS 26 floute environ 40 % de plus que la zone
   réservée : titre et onglets commencent donc après. Vaut 0 dans un navigateur ordinaire. */
:root{--top:calc(env(safe-area-inset-top,0px)*1.45)}
body::before{content:"";position:fixed;inset:0 0 auto;height:var(--top);background:var(--g1);z-index:9}
body>header{padding-top:max(12px,var(--top))}@media(max-width:600px){body>header .top h1{font-size:clamp(28px,7.8vw,33px)}}body>nav{top:var(--top)!important}#prev{scroll-margin-top:calc(52px + var(--top))!important}footer{padding-bottom:calc(34px + env(safe-area-inset-bottom,0px))!important}
</style>'''+s[j:]
# App toujours en clair, quel que soit le réglage clair/sombre du téléphone.
r(':root{color-scheme:light dark;',':root{color-scheme:light;')
r(':root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}\n','')
r('content="width=device-width,initial-scale=1"','content="width=device-width,initial-scale=1,viewport-fit=cover"')
r("const y=document.querySelector('header').offsetHeight;","const y=document.querySelector('header').offsetHeight-parseFloat(getComputedStyle(document.querySelector('nav')).top||0);")
open('site/index.html','w').write(s); shutil.copy('pub/data.json','site/data.json')
json.dump(dict(name='Saison rugby 2027',short_name='Rugby 2027',lang='fr',start_url='./',scope='./',display='standalone',background_color='#17693f',theme_color='#17693f',icons=[dict(src=f'ballon-{n}.png',sizes=f'{n}x{n}',type='image/png') for n in(192,512)]),open('site/manifest.webmanifest','w'),ensure_ascii=False,indent=1)
open('site/.nojekyll','w').close()
open('site/README.md','w').write('# Rugby 2027\n\nCalendrier, résultats et classements du rugby masculin en 2027, en lecture seule. `data.json` est actualisé automatiquement.\n\nDrapeaux : flag-icons (MIT). Police : Hanken Grotesk (SIL OFL).\n')
if os.path.exists('icone-source.jpg'):
    im=Image.open('icone-source.jpg').convert('RGB'); k=im.width/1590
    im=im.crop([round(v*k) for v in(500,1070,1200,1770)])
    for n in(180,192,512): im.resize((n,n),Image.LANCZOS).save(f'site/ballon-{n}.png',optimize=True)
print(sorted(os.listdir('site')),len(s),[w for w in('googleapis','trig_','Stéphane') if w in s])
# --- Photos et écussons chiffrés, ouverts avec le code famille ---
s=open('site/index.html').read()
i=s.index("const pic=id=>"); j=s.index('\n',i); s=s[:i]+"const pic=id=>photos[id]||'';"+s[j:]
r('<p>Tous les horaires sont à l’heure de Paris.</p>','<p>Tous les horaires sont à l’heure de Paris.</p>\n<p id="fam"><span id="famt">Photos, écussons et logos : réservés aux proches.</span> <button type="button" id="famb" class="lk">Entrer le code</button></p>')
r('<dialog id="card"','''<dialog id="code" aria-labelledby="codeh"><form id="codef"><h3 id="codeh">Code famille</h3><p>Il affiche les photos des joueurs, les écussons et les logos des tournois. À saisir une seule fois sur ce téléphone.</p><label for="codei">Les six mots, séparés par des espaces</label><textarea id="codei" rows="2" autocapitalize="none" autocorrect="off" autocomplete="off" spellcheck="false"></textarea><p id="codem" role="alert"></p><div class="act"><button id="codeo">Afficher les photos</button><button type="button" id="codex">Annuler</button></div></form></dialog>
<dialog id="card"''')
r('</style></head>' if '</style></head>' in s else '</head>',"<style>#code form{padding:22px 20px 20px}#code p{margin-top:8px}#code label{display:block;margin-top:16px;font-weight:600}#code textarea{width:100%;margin-top:6px;padding:10px 12px;font:600 18px/1.4 \"Hanken Grotesk\",sans-serif;border:2px solid var(--ink);border-radius:10px;background:var(--bg);color:var(--ink);resize:none}#code .act{padding:16px 0 0}#codem{min-height:1.5em;font-weight:600}#codeo{background:var(--ink)!important;color:var(--bg)!important}#codeo:disabled{opacity:.6}</style>\n</head>")
r("load().catch(()=>{clearTimeout(timer)","""// Photos : photos.enc est chiffré (AES-GCM). La clé tirée du code reste sur l'appareil ; le code n'y est pas gardé.
const hex=b=>[...new Uint8Array(b)].map(x=>x.toString(16).padStart(2,'0')).join(''),unhex=t=>new Uint8Array((t.match(/../g)||[]).map(x=>parseInt(x,16)));
let enc=null;
async function pack(){if(enc)return enc;const r=await fetch('photos.enc',{cache:'no-cache'});if(!r.ok)throw{code:'net'};return enc=new Uint8Array(await r.arrayBuffer())}
async function keyOf(code){const e=await pack(),n=(code.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase().match(/[a-z]+/g)||[]).join(' ');
  return crypto.subtle.deriveBits({name:'PBKDF2',hash:'SHA-256',salt:e.slice(4,20),iterations:600000},await crypto.subtle.importKey('raw',new TextEncoder().encode(n),'PBKDF2',false,['deriveBits']),256)}
async function unlock(bits){const e=await pack();let d;
  try{d=new Uint8Array(await crypto.subtle.decrypt({name:'AES-GCM',iv:e.slice(20,32)},await crypto.subtle.importKey('raw',bits,'AES-GCM',false,['decrypt']),e.slice(32)))}catch{throw{code:'bad'}}
  const n=new DataView(d.buffer).getUint32(0),h=JSON.parse(new TextDecoder().decode(d.subarray(4,4+n)));
  photos=Object.fromEntries(Object.entries(h).map(([id,[o,l,t]])=>[id,URL.createObjectURL(new Blob([d.subarray(4+n+o,4+n+o+l)],{type:t}))]));
  enc=null;fam();if(comps.length){hero();tabs();view();document.querySelector('nav [aria-current]')?.scrollIntoView({block:'nearest',inline:'nearest'})}}
function fam(){const on=Object.keys(photos).length>0;$('famt').textContent=on?'Photos, écussons et logos affichés.':'Photos, écussons et logos : réservés aux proches.';$('famb').textContent=on?'Les masquer sur ce téléphone':'Entrer le code'}
$('famb').addEventListener('click',()=>{if(Object.keys(photos).length){store.set('rugby-cle','');Object.values(photos).forEach(u=>URL.revokeObjectURL(u));photos={};fam();hero();tabs();view()}else{$('codem').textContent='';$('code').showModal();$('codei').focus()}});
$('codex').addEventListener('click',()=>$('code').close());
$('codef').addEventListener('submit',async e=>{e.preventDefault();const b=$('codeo');if(b.disabled||!$('codei').value.trim())return;b.disabled=true;$('codem').textContent='Vérification…';
  try{const k=await keyOf($('codei').value);await unlock(k);store.set('rugby-cle',hex(k));$('codei').value='';$('code').close()}
  catch(x){$('codem').textContent=x?.code==='bad'?'Ce code ne correspond pas. Vérifiez les six mots.':'Les photos ne se chargent pas. Vérifiez votre connexion, puis réessayez.'}
  b.disabled=false});
{const k=store.get('rugby-cle');if(k)unlock(unhex(k)).catch(x=>{if(x?.code==='bad')store.set('rugby-cle','')})}
load().catch(()=>{clearTimeout(timer)""")
# Site seulement : sous le titre, la date de mise à jour et rien d'autre.
r("`Dernière vérification le ${fS.format(d).replace(/^1 /,\"1er \")} à ${fH.format(d)}. ${status.text||''}`","`Mise à jour le ${fS.format(d).replace(/^1 /,\"1er \")} à ${fH.format(d)}`")
open('site/index.html','w').write(s); print('photos: code ajouté',len(s))
import alertes; alertes.applique()
