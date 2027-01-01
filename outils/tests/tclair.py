exec(open('tbell.py').read().split("with sync_playwright")[0].replace('8130','8141'))
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    for sch in('light','dark'):
        g=b.new_context(viewport=dict(width=393,height=852),color_scheme=sch).new_page(); g.on('pageerror',lambda e:print('ERR',e))
        g.goto('http://127.0.0.1:8141/#six'); g.wait_for_timeout(700); R=[]
        for v in g.evaluate("[...document.querySelectorAll('#tabs a')].map(a=>a.getAttribute('href'))"):
            g.goto('http://127.0.0.1:8141/'+v); g.wait_for_timeout(150); R.append(g.evaluate("getComputedStyle(document.body).backgroundColor+getComputedStyle(document.body).color"))
        print(sch,len(R),set(R))
        g.goto('http://127.0.0.1:8141/#six'); g.wait_for_timeout(300); g.screenshot(path=f'l-{sch}1.png'); g.locator('#prev [data-fm]').last.click(); g.wait_for_timeout(200); g.screenshot(path=f'l-{sch}2.png')
from PIL import Image,ImageChops
for n in '12': print('écart clair/sombre',ImageChops.difference(Image.open(f'l-light{n}.png').convert('RGB'),Image.open(f'l-dark{n}.png').convert('RGB')).getbbox())
c=Image.new('RGB',(794,852),'grey'); [c.paste(Image.open(f'l-dark{n}.png'),(i*401,0)) for i,n in enumerate('12')]; c.save('l.png')
