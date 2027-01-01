exec(open('tbell.py').read().split("with sync_playwright")[0].replace('8130','8144'))
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox']); x=b.new_context(viewport=dict(width=393,height=852),has_touch=True,is_mobile=True); g=x.new_page(); g.on('pageerror',lambda e:print('ERR',e))
    for v in('six','cdm'):
        g.goto('http://127.0.0.1:8144/#'+v); g.reload(); g.wait_for_timeout(1500); R=[]
        for n in range(8):
            for sel in('.h','.s','.a','small'):
                e=g.locator(f'main .m[data-m]:visible >> nth={n}').locator(sel).first; e.evaluate("e=>e.scrollIntoView({block:'center',behavior:'instant'})"); g.wait_for_timeout(150); q=e.bounding_box(); X,Y=q['x']+q['width']/2,q['y']+q['height']/2
                u=g.evaluate("([x,y])=>{const e=document.elementFromPoint(x,y);return e.tagName+'.'+e.className+' scroll '+scrollY}",[X,Y]); g.touchscreen.tap(X,Y); g.wait_for_timeout(450); o=g.locator('#card[open]').count(); R.append(o)
                if not o: print(v,n,sel,u,g.evaluate('scrollY'))
                else: g.locator('#card [data-x]').first.click(); g.wait_for_timeout(350)
        print(v,sum(R),'/',len(R))
