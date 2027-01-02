import io
exec(open('test11.py').read().split("teams={")[0])
from PIL import ImageDraw
im=Image.new('RGB',(600,900),(60,90,120)) if 'Image' in globals() else None
from PIL import Image
im=Image.new('RGB',(600,900),(60,90,120)); d=ImageDraw.Draw(im); d.ellipse((180,140,420,420),fill=(225,190,160)); d.rectangle((120,440,480,900),fill=(30,40,60)); f=io.BytesIO(); im.save(f,'JPEG'); W=f.getvalue(); open('coach.jpg','wb').write(W); B=base64.b64encode(W).decode()
MK="const d=new DataTransfer();d.items.add(new File([Uint8Array.from(atob(b),c=>c.charCodeAt(0))],'a.jpg',{type:'image/jpeg'}));"
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    for w in(393,1100):
        g=b.new_context(viewport=dict(width=w,height=900)).new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e))); setup(g); g.route('**/_blob/**',lambda r:r.fulfill(body=W,content_type='image/jpeg'))
        g.add_init_script("localStorage.setItem('rugby-equipes',JSON.stringify(['France','Toulouse','Bayonne','Perpignan','Zimbabwe']))")
        g.goto('http://x.test/#equipes'); g.wait_for_timeout(600)
        K=lambda:[k for k in g.evaluate('Object.keys(P)') if k.startswith('coach-')]
        for t,how in(('France','drop'),('Toulouse','paste'),('Perpignan','file')):
            g.click(f'[data-eq="{t}"]'); g.wait_for_timeout(150)
            if how=='drop': g.locator('.co').dispatch_event('drop',dict(dataTransfer=g.evaluate_handle("async b=>{"+MK+"return d}",B)))
            elif how=='paste': g.evaluate("async b=>{"+MK+"document.body.dispatchEvent(new ClipboardEvent('paste',{clipboardData:d,bubbles:true,cancelable:true}))}",B)
            else:
                with g.expect_file_chooser() as fc: g.click('[data-cop]')
                fc.value.set_files('coach.jpg')
            g.wait_for_selector('.cop img',timeout=9000)
            g.wait_for_timeout(700); print(w,t,how,K(),'img',g.locator('.cop img').count(),'|',g.inner_text('.per'),'| debord',g.evaluate("Math.max(document.documentElement.scrollWidth-innerWidth,...[...document.querySelectorAll('.stf *,.co *,.per,.apr')].map(e=>e.getBoundingClientRect().right-innerWidth+15))"),g.inner_text('#toast'))
            g.screenshot(path=f'co{w}-{t}.png',full_page=True)
        g.click('[data-cop]'); g.wait_for_timeout(200); print('  ',g.inner_text('#card').replace('\n',' | ')); g.click('#cdel'); g.click('#cdel'); g.wait_for_timeout(300); print('  retrait',K()); g.click('#cx') if g.locator('#card[open]').count() else 0
        for t in('Bayonne','Zimbabwe'):
            g.click(f'[data-eq="{t}"]'); g.wait_for_timeout(150); print('  ',t,'|',g.inner_text('.per')); g.screenshot(path=f'co{w}-{t}.png',full_page=True)
        print('  erreurs',er)
def pl(f,o,h):
    a=[Image.open(x).convert('RGB') for x in f]; a=[i.crop((0,0,i.width,min(h,i.height))) for i in a]; c=Image.new('RGB',(sum(i.width+8 for i in a),max(i.height for i in a)),'grey'); x=0
    for i in a: c.paste(i,(x,0)); x+=i.width+8
    c.save(o)
pl(['co393-France.png','co393-Toulouse.png','co393-Bayonne.png','co393-Zimbabwe.png'],'pc1.png',1500); pl(['co1100-Perpignan.png'],'pc2.png',1000)
