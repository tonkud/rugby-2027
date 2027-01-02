import json
exec(open('test11.py').read().split("teams={")[0]); W=open('img/comp-six.png','rb').read()
J="""()=>{const P=document.querySelector('#pitch').getBoundingClientRect();return [...document.querySelectorAll('.lane')].map(l=>{const R=document.createRange();R.selectNodeContents(l.querySelector('b'));const r=[R.getBoundingClientRect(),...['i','span'].map(q=>l.querySelector(q).getBoundingClientRect())],X=(a,b)=>a.right>b.left+1&&a.left<b.right-1&&a.bottom>b.top+1&&a.top<b.bottom-1;return [l.querySelectorAll('.lg').length,Math.round(l.offsetHeight)]+(r.some(x=>x.left<P.left-1||x.right>P.right+1)?' DEPASSE':'')+(X(r[0],r[1])||X(r[0],r[2])||X(r[1],r[2])?' TOUCHE':'')})}"""
exec(open('tbell.py').read().split("with sync_playwright")[0].replace('8130','8161')); C=json.load(open('code.json'))['code']
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    for w in(320,360,393,1100):
        g=b.new_context(viewport=dict(width=w,height=850)).new_page(); g.on('pageerror',lambda e:print('ERR',e)); g.goto('http://127.0.0.1:8161/'); g.wait_for_timeout(900); a=g.evaluate(J); g.click('#famb'); g.fill('#codei',C); g.click('#codeo'); g.wait_for_timeout(2500); print('app',w,'sans code',a,'avec',g.evaluate(J),'debord',g.evaluate('document.documentElement.scrollWidth-innerWidth')); g.evaluate("document.querySelector('#calh').scrollIntoView();scrollBy(0,-62)"); g.wait_for_timeout(150); g.screenshot(path=f'f{w}.png')
    g=b.new_context(viewport=dict(width=393,height=850),color_scheme='dark').new_page(); g.on('pageerror',lambda e:print('ERR',e)); setup(g); g.route('**/_blob/**',lambda r:r.fulfill(body=W,content_type='image/png')); g.goto('http://x.test/#six'); g.wait_for_timeout(500)
    dt=g.evaluate_handle("async b=>{const d=new DataTransfer();d.items.add(new File([Uint8Array.from(atob(b),c=>c.charCodeAt(0))],'a.png',{type:'image/png'}));return d}",base64.b64encode(W).decode()); g.locator('.lt').dispatch_event('drop',dict(dataTransfer=dt)); g.wait_for_timeout(600)
    g.evaluate("location.hash='bleus'"); g.wait_for_timeout(300); dt=g.evaluate_handle("async b=>{const d=new DataTransfer();d.items.add(new File([Uint8Array.from(atob(b),c=>c.charCodeAt(0))],'a.png',{type:'image/png'}));return d}",base64.b64encode(W).decode()); g.locator('.lt').dispatch_event('drop',dict(dataTransfer=dt)); g.wait_for_timeout(600); g.evaluate("location.hash='planning'"); g.wait_for_timeout(300); print('page Claude, 2 logos déposés',g.evaluate(J)); g.evaluate("document.querySelector('#calh').scrollIntoView();scrollBy(0,-62)"); g.screenshot(path='fc.png')
c=Image.new('RGB',(360+393+1100+24,850),'#c44'); x=0
for f in('f360.png','fc.png','f1100.png'): i=Image.open(f).convert('RGB'); c.paste(i,(x,0)); x+=i.width+8
c.save('f.png')
