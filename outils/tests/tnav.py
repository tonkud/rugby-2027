# Barre du haut dans l'app, avec les vrais logos (code famille) puis sans code.
import json,subprocess,time
from playwright.sync_api import sync_playwright
code=json.load(open('code.json'))['code']; srv=subprocess.Popen(['python3','-m','http.server','8179','-d','site'],stdout=-3,stderr=-3); time.sleep(1)
J="[...document.querySelectorAll('nav a')].map(a=>[a.textContent.trim()||a.getAttribute('aria-label')+'*',a.offsetWidth,a.offsetHeight])"
try:
  with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    for w in(360,393,1100):
        g=b.new_context(viewport=dict(width=w,height=600),device_scale_factor=2,service_workers='block').new_page(); g.on('pageerror',lambda e:print('ERR',e))
        g.goto('http://127.0.0.1:8179/#planning'); g.wait_for_timeout(900); print(w,'sans code',g.evaluate(J)); g.click('#famb'); g.fill('#codei',code); g.click('#codeo'); g.wait_for_selector('nav a.lo1',timeout=20000); g.wait_for_timeout(500)
        print(w,'avec code',g.evaluate(J),'nav',g.evaluate("[document.querySelector('nav').offsetHeight,document.querySelector('nav div').scrollWidth,document.documentElement.scrollWidth-innerWidth]")); g.screenshot(path=f'nav{w}-a.png')
        g.evaluate("location.hash='cc'"); g.wait_for_timeout(500); g.screenshot(path=f'nav{w}-b.png'); g.evaluate("location.hash='cdm'"); g.wait_for_timeout(500); g.screenshot(path=f'nav{w}-c.png'); g.evaluate("location.hash='equipes'"); g.wait_for_timeout(400); g.screenshot(path=f'nav{w}-d.png'); g.evaluate("location.hash='bleus'"); g.wait_for_timeout(400); g.evaluate('scrollTo(0,0)'); g.wait_for_timeout(200); g.screenshot(path=f'nav{w}-e.png'); g.evaluate("location.hash='planning'"); g.wait_for_timeout(400); g.evaluate('scrollTo(0,0)'); g.wait_for_timeout(200); g.screenshot(path=f'nav{w}-f.png'); g.evaluate('scrollTo(0,1e6)'); g.wait_for_timeout(300); g.screenshot(path=f'nav{w}-g.png')
finally: srv.kill()
from PIL import Image
I=[Image.open(f'nav{w}-{x}.png').convert('RGB').crop((0,0,2*w,520)) for w in(393,1100) for x in 'abc']
c=Image.new('RGB',(2200,3*530+3*530),'grey')
for i in range(3): c.paste(I[i],(0 if i<2 else 0,0) if i==0 else ((800,0) if i==1 else (0,530)))
for i in range(3): c.paste(I[3+i],(0,1060+i*530))
c.save('pn.png')
