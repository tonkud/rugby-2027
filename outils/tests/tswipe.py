import http.server,threading,functools
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',8125),functools.partial(Q,directory='site')); threading.Thread(target=sv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox']); x=b.new_context(viewport=dict(width=393,height=852),has_touch=True,is_mobile=True,device_scale_factor=2); g=x.new_page(); g.on('pageerror',lambda e:print('ERR',e)); c=x.new_cdp_session(g)
    def sw(x0,y0,x1,y1,n=8,ms=16,end=True):
        T=lambda k,X=None,Y=None:c.send('Input.dispatchTouchEvent',dict(type=k,touchPoints=[] if X is None else [dict(x=X,y=Y)]))
        T('touchStart',x0,y0)
        for i in range(1,n+1): T('touchMove',x0+(x1-x0)*i/n,y0+(y1-y0)*i/n); g.wait_for_timeout(ms)
        if end: T('touchEnd'); g.wait_for_timeout(600)
    st=lambda:g.evaluate("[location.hash,document.querySelector('#tabs [aria-current]').textContent,document.querySelector('#main').style.transform,document.documentElement.scrollWidth-innerWidth,Math.round(scrollY)]")
    g.goto('http://127.0.0.1:8125/'); g.wait_for_timeout(600)
    sw(200,500,340,505); print('droite au debut',st())
    for i in range(9): sw(330,500,90,510); print('gauche',st())
    for i in range(2): sw(90,500,330,495); print('droite',st())
    sw(330,500,290,500,n=6,ms=60); print('trop court',st())
    sw(200,700,190,300); print('vertical',st())
    sw(330,160 if False else 500,200,760); print('diagonale',st())
    sw(10,500,250,500); print('bord gauche',st())
    y=g.evaluate("document.querySelector('nav').getBoundingClientRect().top+20"); sw(330,y,90,y); print('sur les onglets',st())
    g.evaluate("location.hash='bleus'"); g.wait_for_timeout(300); g.locator('[data-p]').first.tap(); g.wait_for_timeout(200); sw(330,400,90,400); print('fiche ouverte',st(),g.evaluate("document.querySelector('#card').open")); g.tap('#cx')
    sw(330,500,150,500,end=False); g.screenshot(path='sw.png'); print('en cours',st())
