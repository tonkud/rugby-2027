exec(open('tbell.py').read().split("with sync_playwright")[0].replace('8130','8137'))
import copy
D=json.load(open('site/data.json')); P=copy.deepcopy(D); m=P['comps']['six']['matches']['six06']; m.update(hs=46,**{'as':48})
m['st']=dict(mt=[24,27],es=[7,6],tr=[4,5],pe=[1,2],dr=[0,0],po=[50,50],oc=[56,44],me=[419,323],fr=[6,10],df=[19,25],pl=[84,89],ml=['2/3','4/7'],to=['12/12','11/11'],bp=[12,11],pc=[11,11],cj=[1,1],cr=[0,0],src=dict(n='ESPN',u='https://www.espn.in/rugby/matchstats/_/gameId/602516/league/180659'))
P['comps']['six']['matches']['six03'].update(hs=30,**{'as':10})
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    for w,h,cs in((360,740,'dark'),(393,852,'light'),(1100,900,'light')):
        x=b.new_context(viewport=dict(width=w,height=h),color_scheme=cs); g=x.new_page(); g.on('pageerror',lambda e:print('ERR',e)); U='http://127.0.0.1:8137/'
        g.goto(U+'#six'); g.reload(); g.wait_for_timeout(600)
        print(w,'fiches',g.locator('main .m[data-m]').count(),'/',g.locator('main .m').count(),'debord',g.evaluate('document.documentElement.scrollWidth-innerWidth'))
        r=g.locator('.m[data-m="six03"]').first; r.locator('small').click(); g.wait_for_timeout(200); print(' ouverte',g.evaluate("$card=document.querySelector('#card').open"),g.inner_text('#card').replace('\n',' ')[:330],'| larg',g.evaluate("(()=>{const d=document.querySelector('#card');return [d.scrollWidth-d.clientWidth,d.clientHeight,d.scrollHeight,Math.round(d.getBoundingClientRect().top)]})()"))
        g.screenshot(path=f'fm{w}a.png'); g.click('[data-x]'); g.wait_for_timeout(100); print(' fermee',not g.evaluate("document.querySelector('#card').open"))
        if w<1000:
            r.locator('.bell').click(); g.wait_for_timeout(200); print(' cloche ouvre la fiche ?',g.evaluate("document.querySelector('#card').open"))
        g.locator('main [data-fm]').first.focus(); g.keyboard.press('Enter'); g.wait_for_timeout(150); print(' clavier',g.evaluate("document.querySelector('#card').open")); g.keyboard.press('Escape')
        for t in('planning','bleus','equipes','cc','cdm'): g.evaluate(f"location.hash='{t}'"); g.wait_for_timeout(250); print('  ',t,g.locator('main .m[data-m]').count(),'heros',g.locator('#next [data-fm]').count(),end='')
        print(); g.evaluate("location.hash='planning'"); g.wait_for_timeout(200); g.locator('#next [data-fm]').first.click(); g.wait_for_timeout(150); print(' depuis le haut',g.inner_text('#cn').replace('\n',' ')); 
        y=b.new_context(viewport=dict(width=w,height=h),color_scheme=cs); g=y.new_page(); g.on('pageerror',lambda e:print('ERR',e)); g.clock.set_fixed_time('2027-02-15T10:00:00Z'); g.route('**/data.json',lambda r:r.fulfill(body=json.dumps(P),content_type='application/json')); g.goto(U+'#six'); g.reload(); g.wait_for_timeout(600)
        g.evaluate("document.querySelectorAll('.pli').forEach(d=>d.open=true)"); g.locator('[data-fm="six06"]').first.click(); g.wait_for_timeout(200); g.screenshot(path=f'fm{w}b.png'); g.evaluate("document.querySelector('#card').scrollTop=9999"); g.screenshot(path=f'fm{w}c.png'); g.click('#cx'); g.locator('[data-fm="six03"]').first.click(); print(' sans stats:',g.inner_text('.fb .note')[:60]); g.click('#cx')
        g.evaluate("location.hash='planning'"); g.wait_for_timeout(200)
        # match retour : l'historique d'Écosse – France du tournoi inclut le résultat 2027 ?
from PIL import Image
a=[Image.open(f).convert('RGB') for f in('fm360a.png','fm393a.png','fm393b.png','fm393c.png')]; c=Image.new('RGB',(sum(i.width+8 for i in a),852),'grey'); x=0
for i in a: c.paste(i,(x,0)); x+=i.width+8
c.save('fm.png')
