exec(open('tbell.py').read().split("with sync_playwright")[0].replace('8130','8131'))
URL='http://127.0.0.1:8131/'
JS="""()=>{const o=[];document.querySelectorAll('.m.mb1').forEach(m=>{const b=m.querySelector('.bell svg').getBoundingClientRect();m.querySelectorAll('.ch,.a .tm>span:last-child,.s').forEach(e=>{const r=document.createRange();r.selectNodeContents(e);const q=r.getBoundingClientRect();if(q.right>b.left&&q.bottom>b.top+1&&q.top<b.bottom-1)o.push(m.innerText.slice(0,40))})});document.querySelectorAll('.m.mb1').forEach(m=>{const b=m.querySelector('.bell').getBoundingClientRect();m.querySelectorAll('.ch').forEach(e=>{const q=e.getBoundingClientRect();if(q.right>b.left&&q.bottom>b.top&&q.top<b.bottom)o.push('tactile')})});return o.length}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    for w,cs in((360,'dark'),(393,'dark'),(393,'light'),(1100,'light')):
        g=b.new_context(viewport=dict(width=w,height=900),color_scheme=cs).new_page(); g.on('pageerror',lambda e:print('ERR',e))
        for t in('planning','equipes','bleus','six','cc','top','rc','prepa','cdm'):
            g.goto(URL+'#'+t); g.reload(); g.wait_for_timeout(500)
            print(w,cs,t,'matchs',g.locator('main .m').count(),'avec chaine',g.locator('main .tv').count(),'2 lignes',g.evaluate("[...document.querySelectorAll('main .tv')].filter(e=>e.offsetHeight>45).length"),'debord',g.evaluate('document.documentElement.scrollWidth-innerWidth'),'chevauche',g.evaluate(JS))
            if t in('planning','cc'):
                if t=='planning':
                    k=g.locator('main .tv').filter(has_text='France 2').first; k.locator('.ch').first.click(); print('  detail:',k.inner_text().replace('\n',' | '),g.evaluate("document.querySelector('.tv a').href"),'focus',g.evaluate("document.activeElement.dataset.tv"))
                    k2=g.locator('main .ch').first; k2.click(); print('  ouverts',g.locator('.tv p').count()); k2.click(); print('  apres fermeture',g.locator('.tv p').count())
                    k.locator('.ch').first.click(); g.locator('main h2').first.scroll_into_view_if_needed(); g.evaluate("document.querySelector('main').scrollIntoView()")
                g.screenshot(path=f'v{w}{cs}_{t}.png')
        g.goto(URL); g.reload(); g.wait_for_timeout(400); g.click('[data-grat="1"]'); print('gratuits',g.locator('main section').first.locator('.m').count(),'sans gratuit',g.evaluate("[...document.querySelector('main section').querySelectorAll('.m')].filter(m=>!m.querySelector('.ch.g')).length"),'focus',g.evaluate("document.activeElement.innerText")); g.reload(); g.wait_for_timeout(400); print('memorise',g.get_attribute('[data-grat="1"]','aria-pressed'),g.inner_text('#next').replace('\n',' | ')[:300])
        g.evaluate("document.querySelector('main').scrollIntoView()"); g.screenshot(path=f'v{w}{cs}_grat.png')
from PIL import Image
fs=['v360dark_planning.png','v393light_planning.png','v393dark_grat.png','v393dark_cc.png']; a=[Image.open(f).convert('RGB') for f in fs]; c=Image.new('RGB',(sum(i.width+8 for i in a),900),'grey'); x=0
for i in a: c.paste(i,(x,0)); x+=i.width+8
c.save('v.png')
