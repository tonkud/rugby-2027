import io
exec(open('test11.py').read().split("teams={")[0])
from PIL import ImageDraw
def img(w,h,c,t):
    im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((0,0,w-1,h-1),h//5,fill=c); d.text((w//4,h//3),t,fill='white',font_size=h//3); f=io.BytesIO(); im.save(f,'PNG'); return f.getvalue()
W=img(900,300,(20,60,140,255),'TOURNOI')
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    for w in(393,1100):
        g=b.new_context(viewport=dict(width=w,height=850)).new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e))); setup(g); g.route('**/_blob/**',lambda r:r.fulfill(body=W,content_type='image/png'))
        dt=lambda:g.evaluate_handle("async b=>{const d=new DataTransfer();d.items.add(new File([Uint8Array.from(atob(b),c=>c.charCodeAt(0))],'a.png',{type:'image/png'}));return d}",base64.b64encode(W).decode())
        for t in('bleus','six','cc','top','rc','cdm'):
            g.goto('http://x.test/#'+t); g.wait_for_timeout(450); z=g.locator('.lz').count(); v=g.inner_text('.lt').replace('\n',' ')
            if t=='bleus': g.screenshot(path=f'lo{w}-0.png')
            if t in('bleus','six','cc','rc'): g.locator('.lt').dispatch_event('drop',dict(dataTransfer=dt()))
            elif t=='top':
                with g.expect_file_chooser() as fc: g.click('.lz')
                open('logo.png','wb').write(W); fc.value.set_files('logo.png')
            else: g.evaluate("async b=>{const d=new DataTransfer();d.items.add(new File([Uint8Array.from(atob(b),c=>c.charCodeAt(0))],'a.png',{type:'image/png'}));document.body.dispatchEvent(new ClipboardEvent('paste',{clipboardData:d,bubbles:true,cancelable:true}))}",base64.b64encode(W).decode())
            g.wait_for_timeout(700); t=='bleus' and (g.evaluate('scrollTo(0,0)'),g.screenshot(path=f'lo{w}-b.png'),print('  joueurs',g.locator('.sq tr[data-row]').count())); print(w,t,z,v,'| titre img',g.locator('.lz img').count(),'onglets img',g.locator('nav .lg').count(),'debord',g.evaluate('document.documentElement.scrollWidth-innerWidth'),'toast',g.inner_text('#toast'))
        print('  base',g.evaluate('Object.keys(P)'),er); g.screenshot(path=f'lo{w}-1.png')
        g.click('.lz'); g.wait_for_timeout(200); print('  ',g.inner_text('#card').replace('\n',' | ')); g.click('#cdel'); g.click('#cdel'); g.wait_for_timeout(300); print('  retrait',g.evaluate('Object.keys(P)'),g.locator('nav .lg').count(),g.inner_text('#card').replace('\n',' | ')); g.click('#cx')
        g.goto('http://x.test/#cc'); g.wait_for_timeout(400); g.locator('tr[data-club="Toulouse"]').first.dispatch_event('drop',dict(dataTransfer=dt())); g.wait_for_timeout(500); print('  ecusson club toujours ok','club-toulouse' in g.evaluate('Object.keys(P)'),er)
# App : logos dans un paquet chiffré d'essai
import json,os,hashlib,secrets
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
salt=secrets.token_bytes(16); iv=secrets.token_bytes(12); k=hashlib.pbkdf2_hmac('sha256',b'un deux trois',salt,600000); H={};B=b''
for c in('bleus','six','cc','top','rc','cdm'): H['comp-'+c]=[len(B),len(W),'image/png']; B+=W
h=json.dumps(H).encode(); E=b'R27P'+salt+iv+AESGCM(k).encrypt(iv,len(h).to_bytes(4,'big')+h+B,None)
src=open('tbell.py').read().split("with sync_playwright")[0].replace('8130','8153'); exec(src)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox']); g=b.new_context(viewport=dict(width=393,height=850),service_workers='block').new_page(); g.on('pageerror',lambda e:print('ERR',e)); g.route('**/photos.enc',lambda r:r.fulfill(body=E))
    g.goto('http://127.0.0.1'+':8153/#bleus'); g.wait_for_timeout(900); print('app sans code : zones',g.locator('.lz').count(),'images',g.locator('.lg').count(),g.inner_text('main h2 >> nth=0'))
    g.click('#famb'); g.fill('#codei','un deux trois'); g.click('#codeo'); g.wait_for_timeout(2500); print('app avec code : zones',g.locator('.lz').count(),'titre',g.locator('main .lg').count(),'onglets',g.locator('nav .lg').count(),'debord',g.evaluate('document.documentElement.scrollWidth-innerWidth')); g.evaluate('scrollTo(0,0)'); g.wait_for_timeout(200); g.screenshot(path='lo-app.png')
c=Image.new('RGB',(393*3+16,850),'grey')
for i,f in enumerate(('lo393-0.png','lo393-b.png','lo-app.png')): c.paste(Image.open(f).convert('RGB'),(i*401,0))
c.save('lo.png')
