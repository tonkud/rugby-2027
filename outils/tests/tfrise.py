exec(open('tbell.py').read().split("with sync_playwright")[0].replace('8130','8159'))
from PIL import Image
J="""()=>{const P=document.querySelector('#pitch').getBoundingClientRect(),o=[];document.querySelectorAll('.lane').forEach(l=>{const[b,i,s]=['b','i','span'].map(q=>l.querySelector(q).getBoundingClientRect());const k=l.querySelector('b').innerText+' : '+l.querySelector('span').innerText;o.push(k+([b,i,s].some(r=>r.left<P.left-1||r.right>P.right+1)?' DEPASSE':'')+(i.right>s.left&&i.left<s.right?' CHEVAUCHE':''))});return o}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    for w in(320,360,393,1100):
        g=b.new_context(viewport=dict(width=w,height=850)).new_page(); g.on('pageerror',lambda e:print('ERR',e)); g.goto('http://127.0.0.1:8159/#planning'); g.wait_for_timeout(1000); print(w,g.evaluate(J)); g.evaluate("document.querySelector('#calh').scrollIntoView()"); g.evaluate('scrollBy(0,-60)'); g.evaluate("document.querySelectorAll('main .bell').forEach((b,i)=>i%2||b.setAttribute('aria-pressed','true'))"); g.wait_for_timeout(150); g.screenshot(path=f'f{w}.png')
    g=b.new_context(viewport=dict(width=393,height=850)).new_page(); g.clock.install(time='2027-08-15T12:00:00Z'); g.goto('http://127.0.0.1:8159/#planning'); g.wait_for_timeout(1000); print('15 août, terminés :',g.evaluate("[...document.querySelectorAll('.lane.done b')].map(e=>e.innerText)")); g.locator('.lane').nth(1).click(); g.wait_for_timeout(300); print('ouvre',g.evaluate('location.hash'))
c=Image.new('RGB',(360+393+16+1100,850),'#c44'); x=0
for w in(360,393,1100): c.paste(Image.open(f'f{w}.png').convert('RGB'),(x,0)); x+=w+8
c.save('f.png')
