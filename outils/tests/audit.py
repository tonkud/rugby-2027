exec(open('tbell.py').read().split("with sync_playwright")[0].replace('8130','8133'))
import copy
URL='http://127.0.0.1:8133/'; D=json.load(open('site/data.json'))
def page(b,now=None,data=None,**k):
    x=b.new_context(viewport=dict(width=393,height=852),color_scheme='dark',**k); g=x.new_page(); g.errs=[]; g.on('pageerror',lambda e:g.errs.append(str(e)[:120]))
    if now: g.clock.set_fixed_time(now)
    if data is not None: g.route('**/data.json',lambda r:r.fulfill(body=data if isinstance(data,str) else json.dumps(data),content_type='application/json'))
    return x,g
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    print('== hors ligne'); x,g=page(b); g.goto(URL); g.wait_for_timeout(3500); print('en cache',g.evaluate("caches.open('rugby-1').then(c=>c.keys()).then(k=>k.map(x=>x.url.split('/').pop()||'page'))")); x.set_offline(True)
    try: g.reload(timeout=5000); g.wait_for_timeout(800); print('recharge ok',g.locator('main .m').count(),'|',g.inner_text('#toast'),'| cles photos',g.evaluate("fetch('photos.enc').then(r=>r.arrayBuffer()).then(b=>b.byteLength)"),'police',g.evaluate("document.fonts.check('600 16px \"Hanken Grotesk\"')"),g.inner_text('#stat'))
    except Exception as e: print('ECHEC hors ligne:',str(e).split('\n')[0][:110])
    print('== donnees abimees')
    def t(n,f):
        d=copy.deepcopy(D); r=f(d); x,g=page(b,data=r if isinstance(r,str) else d); g.goto(URL); g.wait_for_timeout(700); n1=g.locator('main .m').count(); g.evaluate("location.hash='cc'"); g.wait_for_timeout(300)
        print(f'{n:34}','planning',n1,'cc',g.locator('main .m').count(),'|',g.inner_text('#next')[:70].replace('\n',' '),'|',g.errs[:2]); x.close()
    t('temoin',lambda d:None)
    t('json tronque',lambda d:json.dumps(D)[:20000])
    t('bleus absent',lambda d:d.pop('bleus') and None)
    t('status absent',lambda d:d.pop('status') and None)
    t('tables=null',lambda d:d['comps']['cc'].update(tables=None))
    t('score en texte',lambda d:d['comps']['cc']['matches']['cc25'].update(hs='24',**{'as':'17'}))
    t('horaire invalide',lambda d:d['comps']['cc']['matches']['cc25'].update(t='bientot'))
    t('tv en texte',lambda d:d['comps']['cc'].update(tv='beIN Sports'))
    t('short absent',lambda d:d['comps']['cc'].pop('short') and None)
    print('== bonne version puis fichier abime')
    x,g=page(b); g.goto(URL); g.wait_for_timeout(700); g.route('**/data.json',lambda r:r.fulfill(body='{"comps":',content_type='application/json')); g.reload(); g.wait_for_timeout(700); print('matchs',g.locator('main .m').count(),g.inner_text('#toast'),g.errs); x.close()
    print('== autres dates')
    for now in('2027-01-08T20:30:00Z','2027-01-12T10:00:00Z','2027-02-07T09:00:00Z','2027-04-20T09:00:00Z','2027-07-01T09:00:00Z','2027-10-09T09:00:00Z','2027-12-01T09:00:00Z','2028-01-02T09:00:00Z'):
        x,g=page(b,now=now); g.goto(URL); g.wait_for_timeout(600); o=[now[:10],g.inner_text('#next').replace('\n',' ')[:60],'attente',g.evaluate("[...document.querySelectorAll('main .s')].filter(e=>e.innerText=='En attente').length")]
        o.append(g.inner_text('#stat'))
        for c in('six','cc','top','rc','cdm','bleus'):
            g.evaluate(f"location.hash='{c}'"); g.wait_for_timeout(250)
            o.append((c,g.evaluate("document.documentElement.scrollHeight"),'1er a venir',g.evaluate("(()=>{const e=document.querySelector('main .bell, main .tv');return e?Math.round(e.getBoundingClientRect().top+scrollY):null})()")))
        print(*o,g.errs[:1]); x.close()
