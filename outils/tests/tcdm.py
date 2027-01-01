exec(open('tbell.py').read().split("with sync_playwright")[0].replace('8130','8138'))
import copy
U='http://127.0.0.1:8138/'; D=json.load(open('site/data.json'))
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox']); g=b.new_context(viewport=dict(width=393,height=852),color_scheme='dark').new_page(); g.on('pageerror',lambda e:print('ERR',e))
    g.goto(U+'#cdm'); g.reload(); g.wait_for_timeout(600); g.evaluate("document.querySelectorAll('.pli').forEach(d=>d.open=true)")
    print('coupe du monde : fiches',g.evaluate("new Set([...document.querySelectorAll('main .m[data-m]')].map(e=>e.dataset.m)).size"),'sans fiche',g.evaluate("[...document.querySelectorAll('main>div .m:not([data-m])')].length"),'debord',g.evaluate('document.documentElement.scrollWidth-innerWidth'))
    R={}
    for k,m in D['comps']['cdm']['matches'].items():
        if not m['r'].startswith('Poule'): continue
        g.locator(f'main [data-fm="{k}"]').last.click(); t=g.inner_text('.fb').replace('\n',' '); n=g.locator('.du li').count(); big=g.evaluate("(()=>{const d=document.querySelector('#card');return d.scrollWidth-d.clientWidth})()"); R.setdefault(n,[]).append(m['h']+'–'+m['a']); 
        if big or 'undefined' in t or 'NaN' in t: print('PROBLEME',k,t[:120],big)
        if k in('cdm01','cdm04','cdm11','cdm22','cdm30'): print('  ',m['h'],m['a'],'|',t[:190])
        if k=='cdm04': g.screenshot(path='c1.png')
        if k=='cdm01': g.screenshot(path='c2.png')
        g.click('[data-x]')
    for n in sorted(R): print(n,'confrontations :',len(R[n]),R[n] if n<4 else '')
    g.goto(U+'#six'); g.reload(); g.wait_for_timeout(600); print('lien',g.inner_text('[data-prev]'),'matchs 2026',g.locator('#prev .m[data-m]').count(),'cloches/chaines',g.locator('#prev .bell,#prev .tv').count())
    for i in range(1,16):
        g.locator(f'#prev [data-fm="s26-{i}"]').click(); n=g.locator('.du li').count(); l=g.locator('.st tbody tr').count(); first=g.inner_text('.du li small >> nth=0')
        if n!=5 or l<14 or '2026' in first: print('PROBLEME 2026',i,n,l,first)
        if i==15: g.screenshot(path='c3.png')
        g.click('[data-x]')
    print('15 fiches 2026 : 5 confrontations antérieures et statistiques')
    g.evaluate("document.querySelectorAll('#prev .t2')[0].scrollIntoView()"); g.screenshot(path='c4.png')
    # phase finale : affiche connue ensuite, avec et sans historique
    E=copy.deepcopy(D); M=E['comps']['cdm']['matches']; M['cdm39'].update(h='France',a='Irlande'); M['cdm40'].update(h='Afrique du Sud',a='Samoa'); M['cdm41'].update(h='Argentine',a='États-Unis',hx=[dict(d='2018-02-10',h='Argentine',hs=30,a='États-Unis',**{'as':20},c='Test-match')])
    g=b.new_context(viewport=dict(width=393,height=852)).new_page(); g.on('pageerror',lambda e:print('ERR',e)); g.route('**/data.json',lambda r:r.fulfill(body=json.dumps(E),content_type='application/json')); g.goto(U+'#cdm'); g.wait_for_timeout(600); g.evaluate("document.querySelectorAll('.pli').forEach(d=>d.open=true)")
    for k in('cdm39','cdm40','cdm41'): g.locator(f'main [data-fm="{k}"]').last.click(); print('  8e',g.inner_text('.fb').replace('\n',' ')[:120]); g.click('[data-x]')
from PIL import Image
a=[Image.open(f).convert('RGB') for f in('c1.png','c2.png','c3.png','c4.png')]; c=Image.new('RGB',(sum(i.width+8 for i in a),852),'grey'); x=0
for i in a: c.paste(i,(x,0)); x+=i.width+8
c.save('c.png')
