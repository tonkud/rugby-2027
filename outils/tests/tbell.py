import http.server,threading,functools,json
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',8130),functools.partial(Q,directory='site')); threading.Thread(target=sv.serve_forever,daemon=True).start()
U='http://127.0.0.1:8130/'
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives import serialization as S
import base64
pub=base64.urlsafe_b64encode(ec.generate_private_key(ec.SECP256R1()).public_key().public_bytes(S.Encoding.X962,S.PublicFormat.UncompressedPoint)).decode().rstrip('=')
FAKE="""{const k='fauxsub',mk=()=>({endpoint:'http://127.0.0.1:9001/p/tel1',options:{},toJSON(){return{endpoint:this.endpoint,keys:{p256dh:'%s',auth:'AAAAAAAAAAAAAAAAAAAAAA'}}},unsubscribe:async()=>localStorage.removeItem(k)});
PushManager.prototype.subscribe=async function(o){if(o.applicationServerKey.length!==65)throw 1;localStorage.setItem(k,1);return mk()};PushManager.prototype.getSubscription=async()=>localStorage.getItem(k)?mk():null}"""%pub
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox']); x=b.new_context(viewport=dict(width=393,height=852),color_scheme='dark',permissions=['notifications']); g=x.new_page(); g.on('pageerror',lambda e:print('ERR',e)); g.on('console',lambda m:m.type=='error' and print('CONSOLE',m.text[:160])); g.add_init_script(FAKE+";Object.defineProperty(Notification,'permission',{get:()=>'granted',configurable:true})")
    g.goto(U); g.wait_for_timeout(900)
    for t in('planning','equipes','six','cc','top','rc','prepa','cdm'):
        g.evaluate(f"location.hash='{t}'"); g.wait_for_timeout(250); print(t,'matchs',g.locator('main .m').count(),'cloches',g.locator('main .bell').count(),'debord',g.evaluate('document.documentElement.scrollWidth-innerWidth'),'chevauche',g.evaluate("""[...document.querySelectorAll('main .m.mb1')].filter(m=>{const b=m.querySelector('.bell svg').getBoundingClientRect();return [...m.querySelectorAll('.a span:last-child,.s')].some(e=>{const r=document.createRange();r.selectNodeContents(e);const q=r.getBoundingClientRect();return q.right>b.left&&q.bottom>b.top+1&&q.top<b.bottom})}).length"""))
    g.evaluate("location.hash='six'"); g.wait_for_timeout(300); print('avant',g.locator('#alp').is_visible())
    for i in(0,2,4): g.locator('main .bell').nth(i).click(); g.wait_for_timeout(700); print('  toast:',g.inner_text('#toast'),g.evaluate('Notification.permission'))
    print('pressees',g.locator('main .bell[aria-pressed=true]').count(),g.inner_text('#alt')); g.evaluate("document.querySelector('main h2:nth-of-type(2)')?.scrollIntoView()"); g.evaluate("scrollBy(0,-140)"); g.screenshot(path='b1.png')
    g.reload(); g.wait_for_timeout(900); print('apres reouverture',g.locator('main .bell[aria-pressed=true]').count())
    g.locator('main .bell').nth(2).click(); g.wait_for_timeout(500); print('annulee',g.inner_text('#alt'))
    g.click('#alb'); g.wait_for_timeout(700); print('essai:',g.inner_text('#toast')); g.click('#alb'); g.wait_for_timeout(500); print('encore:',g.inner_text('#toast'))
    c=x.new_cdp_session(g); V={}
    c.on('ServiceWorker.workerRegistrationUpdated',lambda e:V.update(r=e['registrations'][0]['registrationId'])); c.send('ServiceWorker.enable'); g.wait_for_timeout(300)
    c.send('ServiceWorker.deliverPushMessage',dict(origin=U.rstrip('/'),registrationId=V['r'],data=json.dumps(dict(titre='🏉 France – Pays de Galles',texte='Coup d’envoi à 17:40, dans 1 heure. Six Nations, Stade de France',tag='six03',onglet='six')))); g.wait_for_timeout(700)
    print('notification:',g.evaluate("navigator.serviceWorker.ready.then(r=>r.getNotifications()).then(n=>n.map(x=>[x.title,x.body,x.data]))"))
    y=b.new_context(viewport=dict(width=393,height=852),color_scheme='light',permissions=[]); h=y.new_page(); h.add_init_script(FAKE+";Object.defineProperty(Notification,'permission',{get:()=>'denied'})"); h.goto(U+'#six'); h.wait_for_timeout(700); h.locator('main .bell').first.click(); h.wait_for_timeout(300); print('refusee:',h.inner_text('#toast')); h.evaluate("scrollTo(0,520)"); h.screenshot(path='b2.png')
    z=b.new_context(viewport=dict(width=393,height=852),user_agent='Mozilla/5.0 (iPhone; CPU iPhone OS 18_6 like Mac OS X)'); k=z.new_page(); k.add_init_script("delete window.PushManager"); k.goto(U+'#six'); k.wait_for_timeout(700); k.locator('main .bell').first.click(); k.wait_for_timeout(200); print('safari:',k.inner_text('#toast'))
from PIL import Image
a=[Image.open(f).convert('RGB') for f in('b1.png','b2.png')]; c=Image.new('RGB',(800,852),'grey'); c.paste(a[0],(0,0)); c.paste(a[1],(405,0)); c.save('b.png')
