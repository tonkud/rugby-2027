# Ajoute la cloche au site. ALERTES = adresse du service (vide : pas de cloche).
import os,shutil
ALERTES=os.environ.get('ALERTES') or (open('alertes-url.txt').read().strip() if os.path.exists('alertes-url.txt') else '')
def applique():
    if not ALERTES: print('alertes: pas d’adresse, cloches masquées'); return
    s=open('site/index.html').read()
    def r(a,b):
        nonlocal s
        assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
    r('return `<div class="m"${lf}>${m.h?','return `<div class="m${cloche(m)?\' mb1\':\'\'}"${lf}>${m.h?')
    r("${info.length?`<small>${esc(info.join(' · '))}${fi?' · <u>Fiche</u>':''}</small>`:''}${chaines(m)}</div>`}","${info.length?`<small>${esc(info.join(' · '))}${fi?' · <u>Fiche</u>':''}</small>`:''}${cloche(m)}${chaines(m)}</div>`}")
    r("const played=m=>","""const ALERTES='%s';
// Cloche : affiche connue et match dans plus d'une heure. Sans horaire, elle se cale dessus dès qu'il est annoncé.
const mes=new Set();
const cloche=m=>{if(!m.h||!m.a||played(m)||at(m)-Date.now()<61*6e4)return'';const on=mes.has(m.id);return`<button type="button" class="bell" data-bell="${esc(m.id)}" aria-pressed="${on}" aria-label="Me prévenir une heure avant ${esc(m.h)} – ${esc(m.a)}${m.t?'':', horaire à venir'}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3a6 6 0 0 0-6 6v4.2L4.4 16.6h15.2L18 13.2V9a6 6 0 0 0-6-6Z"/><path class="bt" d="M9.8 19.4a2.3 2.3 0 0 0 4.4 0"/></svg></button>`};
const played=m=>"""%ALERTES)
    r('<p id="fam">','<p id="alp" hidden><span id="alt"></span> <button type="button" id="alb" class="lk">Recevoir une alerte d’essai</button></p>\n<p id="fam">')
    r('</style>\n</head>',""".m{position:relative}.m.mb1{grid-template-rows:auto auto}.mb1 .tv{margin-top:9px}.m.mb1 small{padding-inline:40px}#toast{bottom:calc(16px + env(safe-area-inset-bottom,0px))!important}.bell{position:absolute;grid-column:1/-1;grid-row:1/2;right:-8px;bottom:-9px;width:44px;height:44px;display:grid;place-items:center;padding:0;border:0;background:none;color:var(--soft);cursor:pointer}.m:has(small) .bell{grid-row:2/3}.bell svg{width:21px;height:21px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linejoin:round;stroke-linecap:round}.bell[aria-pressed=true]{color:light-dark(#17693f,var(--sun))}.bell[aria-pressed=true] path{fill:currentColor}.bell[aria-pressed=true] .bt{fill:none}.bell:disabled{opacity:.45}.bell:focus-visible{outline:3px solid var(--sun);outline-offset:-6px}</style>\\n</head>""".replace('\\n','\n'))
    r("load().catch(()=>{clearTimeout(timer)","""// Alertes : l'iPhone donne une adresse d'envoi ; le service la garde avec les matchs cochés.
let cleS=null;const alOK=()=>'serviceWorker'in navigator&&'PushManager'in window&&'Notification'in window;
const api=async(p,b)=>{const r=await fetch(ALERTES+p,b?{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify(b)}:undefined),j=await r.json().catch(()=>({}));if(!r.ok)throw{code:r.status,texte:j.erreur};return j};
const abo=async()=>alOK()?(await navigator.serviceWorker.getRegistration())?.pushManager.getSubscription():null;
function peint(){document.querySelectorAll('[data-bell]').forEach(b=>b.setAttribute('aria-pressed',mes.has(b.dataset.bell)));
  const n=comps.length?[...mes].filter(id=>comps.some(c=>c.list.some(m=>m.id===id&&cloche(m)))).length:mes.size;$('alp').hidden=!n;$('alt').textContent=n>1?`Alertes activées pour ${n} matchs, une heure avant.`:'Alerte activée pour un match, une heure avant.'}
const fixe=l=>{mes.clear();l.forEach(x=>mes.add(x));store.set('rugby-cloches',JSON.stringify([...mes]));peint()};
const prendsCle=async()=>cleS||(cleS=(await api('/cle')).cle);
async function abonne(){
  const k=await prendsCle(),reg=await navigator.serviceWorker.ready,u=Uint8Array.from(atob(k.replace(/-/g,'+').replace(/_/g,'/')),c=>c.charCodeAt(0));let s=await reg.pushManager.getSubscription();
  if(s&&s.options?.applicationServerKey&&hex(s.options.applicationServerKey)!==hex(u)){await s.unsubscribe();s=null}
  return s||reg.pushManager.subscribe({userVisibleOnly:true,applicationServerKey:u})}
async function bascule(b){const id=b.dataset.bell,on=!mes.has(id);
  if(!alOK())return say(/iPhone|iPad/.test(navigator.userAgent)?'Les alertes marchent dans l’app de l’écran d’accueil : dans Safari, touchez Partager, puis « Sur l’écran d’accueil ».':'Ce navigateur ne permet pas les alertes.');
  if(on){const p=Notification.permission==='default'?await Notification.requestPermission():Notification.permission;
    if(p!=='granted')return say('Les notifications sont bloquées. Autorisez-les dans Réglages, Notifications, Rugby 2027.')}
  b.disabled=true;
  try{const s=(on?await abonne():await abo());if(!s)return fixe([]);fixe((await api('/cloche',{tel:s.toJSON(),match:id,on})).matchs);say(on&&comps.some(c=>c.list.some(m=>m.id===id&&!m.t))?'C’est noté. L’alerte se calera sur l’horaire dès qu’il sera annoncé.':'')}
  catch(e){say(e?.code===409?'Ce match commence dans moins d’une heure.':'L’alerte n’a pas pu être enregistrée. Vérifiez votre connexion, puis réessayez.')}
  finally{b.disabled=false}}
document.addEventListener('click',e=>{const b=e.target.closest?.('[data-bell]');if(b)bascule(b)});
$('alb').addEventListener('click',async()=>{const b=$('alb');b.disabled=true;
  try{const s=await abo(),r=s&&await api('/essai',{tel:s.toJSON()});say(r?.ok?'Alerte d’essai envoyée. Elle arrive dans quelques secondes.':'L’alerte d’essai n’est pas partie. Réessayez dans un moment.')}
  catch(e){say(e?.code===429?'Patientez 20 secondes entre deux essais.':'L’alerte d’essai n’est pas partie. Vérifiez votre connexion.')}
  b.disabled=false});
if(alOK()){try{JSON.parse(store.get('rugby-cloches')||'[]').forEach(x=>mes.add(x))}catch{}
  navigator.serviceWorker.register('sw.js').catch(()=>{});
  navigator.serviceWorker.addEventListener('message',e=>{if(e.data?.onglet&&comps.some(c=>c.id===e.data.onglet))location.hash=e.data.onglet});
  prendsCle().catch(()=>{});
  // Le service fait foi : on resynchronise les cloches à l'ouverture.
  abo().then(async s=>{if(!s)return mes.size&&fixe([]);fixe((await api('/mes-cloches',{tel:s.toJSON()})).matchs)}).catch(()=>{})}
load().finally(()=>{if(comps.length)peint()}).catch(()=>{clearTimeout(timer)""")
    open('site/index.html','w').write(s); shutil.copy('sw.js','site/sw.js'); print('alertes:',ALERTES,len(s))
