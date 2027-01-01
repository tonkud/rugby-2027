exec(open('tbell.py').read().split("with sync_playwright")[0].replace('8130','8142'))
W='https://rugby-alertes.tonkud.workers.dev'
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox']); M=[]
    for w in(360,393):
        x=b.new_context(viewport=dict(width=w,height=852),permissions=['notifications']); g=x.new_page(); g.on('pageerror',lambda e:print('ERR',e)); g.add_init_script(FAKE+";Object.defineProperty(Notification,'permission',{get:()=>'granted',configurable:true})")
        def api(r):
            H={'access-control-allow-origin':'*','access-control-allow-headers':'content-type'}
            if r.request.method=='OPTIONS': return r.fulfill(status=204,headers=H)
            q=r.request.url.replace(W,''); d=json.loads(r.request.post_data) if r.request.post_data else {}
            if q=='/cloche': (M.append if d['on'] else M.remove)(d['match'])
            r.fulfill(headers=H,content_type='application/json',body=json.dumps({'cle':pub} if q=='/cle' else {'matchs':M}))
        x.route(W+'/**',api)
        g.goto('http://127.0.0.1:8142/#prepa'); g.wait_for_timeout(900)
        for t in('planning','equipes','six','cc','top','rc','prepa','cdm'):
            g.evaluate(f"location.hash='{t}'"); g.wait_for_timeout(200); print(w,t,'matchs',g.locator('main .m').count(),'cloches',g.locator('main .bell').count(),'debord',g.evaluate('document.documentElement.scrollWidth-innerWidth'))
        g.evaluate("location.hash='prepa'"); g.wait_for_timeout(300); g.evaluate("document.querySelectorAll('main .pli').forEach(d=>d.open=true)")
        # texte et cloche ne se touchent pas
        print('  chevauche',g.evaluate("""[...document.querySelectorAll('main .m.mb1')].filter(m=>{const b=m.querySelector('.bell svg').getBoundingClientRect();const r=document.createRange();r.selectNodeContents(m.querySelector('small'));return [...r.getClientRects()].some(q=>q.right>b.left&&q.bottom>b.top+1&&q.top<b.bottom)}).length"""))
        B=g.locator('[data-bell=pr2]:visible').first; print('  ',B.get_attribute('aria-label')); B.click(); g.wait_for_timeout(500); print('  toast:',g.inner_text('#toast'),'| coche',B.get_attribute('aria-pressed'),'|',g.inner_text('#alt')); g.screenshot(path=f'h{w}.png'); B.click(); g.wait_for_timeout(300)
        g.evaluate("location.hash='rc'"); g.wait_for_timeout(300); g.screenshot(path=f'hr{w}.png',full_page=True)
from PIL import Image
a=[Image.open(f).convert('RGB').crop((0,0,393,1500)) for f in('h393.png','hr393.png')]; c=Image.new('RGB',(800,1500),'grey'); c.paste(a[0],(0,0)); c.paste(a[1],(405,0)); c.save('h.png')
