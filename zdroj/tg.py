import sys,http.server,threading,functools,os
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory='/home/claude/hra/web')); threading.Thread(target=srv.serve_forever,daemon=True).start(); U=f'http://127.0.0.1:{srv.server_port}/'
ARGS=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']
if __name__=='__main__':
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=ARGS)
        for i,a in enumerate(sys.argv[1:]):
            pg=b.new_page(viewport=dict(width=1600,height=1000)); pg.on('console',lambda m:print(m.type,m.text[:300]) if m.type in('error','warning') and 'favicon' not in m.text else None); pg.on('pageerror',lambda e:print('ERR',str(e)[:500]))
            pg.goto(U+'_g.html?'+a); 
            try: pg.wait_for_function("document.title=='ok'||document.title.startsWith('chyba')",timeout=90000)
            except Exception as e: print('timeout',a)
            print(pg.title()[:300]) if pg.title()!='ok' else None; pg.wait_for_timeout(300); pg.screenshot(path='/home/claude/hra/s_'+str(i)+'.png'); pg.close()
