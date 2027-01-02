exec(open('tbell.py').read().split("with sync_playwright")[0].replace('8130','8146'))
W='https://rugby-alertes.tonkud.workers.dev'; U='http://127.0.0.1:8146/'
D=json.load(open('site/data.json'))['comps']; ML={k:m for c in D.values() for k,m in c['matches'].items() if m.get('h') and 'hs' not in m}
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    for w in(360,393):
        x=b.new_context(viewport=dict(width=w,height=852),permissions=['notifications']); g=x.new_page(); g.on('pageerror',lambda e:print('ERR',e)); g.add_init_script(FAKE+";Object.defineProperty(Notification,'permission',{get:()=>'granted',configurable:true})")
        M,Q=set(),set()
        def api(r):
            H={'access-control-allow-origin':'*','access-control-allow-headers':'content-type'}
            if r.request.method=='OPTIONS': return r.fulfill(status=204,headers=H)
            q=r.request.url.replace(W,''); d=json.loads(r.request.post_data) if r.request.post_data else {}
            if q=='/cloche': (M.add if d['on'] else M.discard)(d['match'])
            if q=='/equipe':
                (Q.add if d['on'] else Q.discard)(d['equipe'])
                for k,m in ML.items():
                    if d['equipe'] in(m['h'],m['a']): (M.add if d['on'] else M.discard)(k)
            r.fulfill(headers=H,content_type='application/json',body=json.dumps({'cle':pub} if q=='/cle' else {'matchs':sorted(M),'equipes':sorted(Q)}))
        x.route(W+'/**',api); dbg=lambda:g.evaluate("Math.max(document.documentElement.scrollWidth-innerWidth,...[...document.querySelectorAll('.stf *,.co *,.per,.apr')].map(e=>e.getBoundingClientRect().right-innerWidth+15))")
        g.goto(U+'#equipes'); g.wait_for_timeout(1200); print(w,'onglet',g.inner_text('nav [aria-current]'),g.locator('[data-eq]').all_inner_texts(),'matchs',g.locator('main .m').count(),'debord',dbg()); g.screenshot(path=f'e{w}-1.png')
        g.click('[data-eq="Toulouse"]'); g.wait_for_timeout(200); print('  Toulouse',g.inner_text('.ks').replace('\n',' ')[:230],'| debord',dbg(),'|',[h for h in g.locator('main h2').all_inner_texts()]); g.screenshot(path=f'e{w}-2.png',full_page=True)
        g.click('[data-suivi]'); g.wait_for_timeout(500); print('  suivi:',g.inner_text('.sv'),'|',g.inner_text('#toast')[:90],'| cloches',g.locator('main .bell[aria-pressed=true]').count(),'/',g.locator('main .bell').count(),'|',g.inner_text('#alt'))
        g.click('[data-eq="France"]'); g.wait_for_timeout(200); print('  France',g.inner_text('main').count('undefined'),g.locator('.ks').nth(1).inner_text().replace('\n',' '),'| debord',dbg()); g.screenshot(path=f'e{w}-3.png',full_page=True)
        g.click('[data-choix]'); g.wait_for_timeout(300); print('  choix',g.inner_text('#chc'),g.locator('.ct').count(),g.locator('.chl h4').all_inner_texts(),'debord',g.evaluate("(()=>{const d=document.querySelector('#choix');return d.scrollWidth-d.clientWidth})()")); g.screenshot(path=f'e{w}-4.png')
        g.click('[data-fam=clubs]'); print('  clubs',g.locator('.ct').count(),g.locator('.chl h4').all_inner_texts()); g.click('[data-fav="Leinster"]'); g.click('[data-fav="Toulouse"]'); g.wait_for_timeout(500); g.screenshot(path=f'e{w}-5.png'); print('  ',g.inner_text('#chc'),'| suivies',Q); g.click('[data-fini]'); g.wait_for_timeout(300); print('  apres',g.locator('[data-eq]').all_inner_texts(),'surlignes cc',end=' ')
        g.evaluate("location.hash='cc'"); g.wait_for_timeout(300); print(set(g.locator('main .f').all_inner_texts())); g.reload(); g.wait_for_timeout(900); print('  apres reouverture',set(g.locator('main .f').all_inner_texts()))
        # toutes les equipes : rien de casse
        g.evaluate("location.hash='equipes'"); g.wait_for_timeout(200); R=[]
        for fa in('nations','clubs'):
            g.click('[data-choix]'); g.click(f'[data-fam={fa}]')
            for i in range(g.locator('.ct').count()):
                e=g.locator('.ct').nth(i)
                if e.get_attribute('aria-pressed')=='false': e.click()
            g.click('[data-fini]'); g.wait_for_timeout(250)
        N=g.locator('[data-eq]').count(); k=dbg()
        for i in range(1,N):
            g.locator('[data-eq]').nth(i).click(); t=g.inner_text('main'); n=g.locator('[data-eq]').nth(i).get_attribute('data-eq')
            if 'undefined' in t or 'NaN' in t or dbg()>0 or '[object' in t: print('PROBLEME',n,dbg())
            R.append((n,g.locator('main .m').count()))
            if n in('Bayonne','Zimbabwe','Sale') and w==393: g.screenshot(path=f'e-{n}.png',full_page=True)
        print('  equipes',N-1,'debord toutes',k,'sans match',[n for n,c in R if c==0])
        g.click('[data-choix]')
        g.evaluate("localStorage.setItem('rugby-equipes','[]')"); g.reload(); g.wait_for_timeout(700); print('  aucune:',g.inner_text('main').replace('\n',' ')[:160]); g.evaluate("localStorage.setItem('rugby-equipes','{abime')"); g.reload(); g.wait_for_timeout(700); print('  abime:',g.locator('[data-eq]').all_inner_texts())
from PIL import Image
def planche(f,o,h=1750):
    a=[Image.open(x).convert('RGB') for x in f]; a=[i.crop((0,0,i.width,min(h,i.height))) for i in a]; c=Image.new('RGB',(sum(i.width+8 for i in a),max(i.height for i in a)),'grey'); x=0
    for i in a: c.paste(i,(x,0)); x+=i.width+8
    c.save(o)
planche(['e393-1.png','e393-2.png','e393-3.png'],'p1.png',2300); planche(['e393-4.png','e393-5.png','e-Bayonne.png','e-Sale.png'],'p2.png',1100)
