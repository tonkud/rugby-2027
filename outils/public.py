# Fabrique la version lecture seule : pub/index.html (page) et pub/data.json (données).
import json,re,sys,glob
s=open('index.html').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
def cut(a,b,new=''):
    global s
    i=s.index(a); j=s.index(b,i); assert s.count(a)==1; s=s[:i]+new+s[j:]
r("<title>Saison rugby 2027</title>","<title>Rugby 2027</title>")
s=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="Suivi du rugby masculin en 2027, en lecture seule : matchs, résultats et classements du Six Nations, de la Champions Cup, du Top 14, du Rugby Championship et de la Coupe du monde, avec les compositions et les statistiques du XV de France. La page s’ouvre sur les prochains matchs et une frise de l’année dessinée comme un terrain, puis un onglet par compétition.">',s,count=1)
s,n=re.subn(r"const TASK='trig_\w+',SRV='Claude Code Remote',WAIT","const WAIT",s); assert n==1
r("relevés par Claude dans la presse et sur les sites officiels, du jeudi au lundi à 23h37, ou quand vous touchez « Tout mettre à jour ».","relevés dans la presse et sur les sites officiels à intervalles réguliers.")
cut("$('go').addEventListener('click'","function fail(t)")
cut("(async()=>{assets=await window.claude","try{run=JSON.parse")
cut("try{run=JSON.parse","(async()=>{\n  db=await")
cut("(async()=>{\n  db=await","setInterval(()=>{if(comps.length&&document","""// Lecture seule : les données viennent de data.json, relu quand on revient sur la page.
// Chaque bonne version est gardée sur le téléphone : elle s'affiche tout de suite, et sert si le réseau ou le fichier est en panne.
let got=0,raw='';
const sain=j=>!!j&&['six','cc','top','rc','prepa','cdm'].every(k=>{const c=j.comps?.[k];return c&&c.name&&c.short&&Array.isArray(c.tables)&&c.tables.every(t=>Array.isArray(t?.rows))&&Object.keys(c.matches||{}).length})&&Object.keys(j.bleus?.players||{}).length>0&&Number.isFinite(Date.parse(j.status?.checkedAt));
function montre(t){const j=JSON.parse(t);if(!sain(j))throw Error('données incomplètes');raw=t;clearTimeout(timer);bl=j.bleus;status=j.status;take(Object.entries(j.comps).map(([id,d])=>({id,data:()=>d})))}
async function load(){
  const debut=!comps.length;
  if(debut){const v=store.get('rugby-data');if(v)try{montre(v)}catch{store.set('rugby-data','')}}
  try{const r=await fetch('data.json',{cache:'no-cache',signal:AbortSignal.timeout?.(15000)});if(!r.ok)throw Error(r.status);const t=await r.text();if(t!==raw){montre(t);store.set('rugby-data',t)}got=Date.now()}
  catch(e){if(!comps.length)throw e;if(debut)say(navigator.onLine?'Mise à jour indisponible : voici les dernières données enregistrées.':'Pas de connexion : voici les dernières données enregistrées.')}}
load().catch(()=>{clearTimeout(timer);fail('Les matchs ne se chargent pas. Vérifiez votre connexion, puis rouvrez la page.')});
document.addEventListener('visibilitychange',()=>{if(!document.hidden&&Date.now()-got>300000)load().catch(()=>{})});
""")
for l in [x for x in s.split('\n') if re.search(r"\bTASK\b|\bSRV\b",x)]: print('reste:',l[:160])
open('pub/index.html','w').write(s)
def docs(f): return {d['id']:d['data'] for d in map(json.loads,(l for l in open(f) if l.strip()))}
if len(sys.argv)>2:
    c,m=docs(sys.argv[1]),docs(sys.argv[2])
    json.dump({'comps':c,'bleus':m['bleus'],'status':m['status']},open('pub/data.json','w'),ensure_ascii=False,separators=(',',':'))
    print('data',sorted(c),len(m['bleus']['players']),m['status'])
print(len(s),[w for w in('trig_','Stéphane','fire_trigger','callTool') if w in s])
