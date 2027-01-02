import io
exec(open('test11.py').read().split("teams={")[0])
from PIL import ImageDraw
def img(w,h,c,t):
    im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((0,0,w-1,h-1),h//5,fill=c); d.text((w//4,h//3),t,fill='white',font_size=h//3); f=io.BytesIO(); im.save(f,'PNG'); return f.getvalue()
W=img(900,300,(20,60,140,255),'TOURNOI')
# App : logos dans un paquet chiffré d'essai
import json,os,hashlib,secrets
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
salt=secrets.token_bytes(16); iv=secrets.token_bytes(12); k=hashlib.pbkdf2_hmac('sha256',b'un deux trois',salt,600000); H={};B=b''
for c in('six','cc','top','rc','cdm'): H['comp-'+c]=[len(B),len(W),'image/png']; B+=W
h=json.dumps(H).encode(); E=b'R27P'+salt+iv+AESGCM(k).encrypt(iv,len(h).to_bytes(4,'big')+h+B,None)
src=open('tbell.py').read().split("with sync_playwright")[0].replace('8130','8153'); exec(src)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox']); g=b.new_context(viewport=dict(width=393,height=850),service_workers='block').new_page(); g.on('pageerror',lambda e:print('ERR',e)); g.route('**/photos.enc',lambda r:r.fulfill(body=E))
    g.goto('http://127.0.0.1:8153/#six'); g.wait_for_timeout(900); print('app sans code : zones',g.locator('.lz').count(),'images',g.locator('.lg').count(),g.inner_text('main h2 >> nth=0'))
    g.click('#famb'); g.fill('#codei','un deux trois'); g.click('#codeo'); g.wait_for_timeout(2500); print('app avec code : zones',g.locator('.lz').count(),'titre',g.locator('main .lg').count(),'onglets',g.locator('nav .lg').count(),'debord',g.evaluate('document.documentElement.scrollWidth-innerWidth')); g.evaluate('scrollTo(0,0)'); g.wait_for_timeout(200); g.screenshot(path='lo-app.png'); g.click('#famb'); g.wait_for_timeout(300); print('masquees',g.locator('.lg').count())
c=Image.new('RGB',(393*3+16,850),'grey')
for i,f in enumerate(('lo393-0.png','lo393-1.png','lo-app.png')): c.paste(Image.open(f).convert('RGB'),(i*401,0))
c.save('lo.png')
