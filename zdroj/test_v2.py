import sys; sys.path.insert(0,'/home/claude/hra')
from tg import *
import json
def stranka(p,vp,mobile):
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=ARGS); c=b.new_context(viewport=vp,has_touch=mobile,is_mobile=mobile); pg=c.new_page()
    pg.on('console',lambda m:print(m.type,m.text[:400]) if m.type=='error' and 'favicon' not in m.text and 'ERR_' not in m.text and '404' not in m.text else None); pg.on('pageerror',lambda e:print('ERR',str(e)[:600],(e.stack or '')[:300]))
    fonts=''.join(open(f'/home/claude/koncepty/fonts/node_modules/@fontsource/nunito/{w}.css').read().replace('url(./','url(/__f/') for w in(600,700,800,900))
    c.route('**/css2*',lambda r:r.fulfill(body=fonts,content_type='text/css')); c.route('**/__f/**',lambda r:r.fulfill(path='/home/claude/koncepty/fonts/node_modules/@fontsource/nunito/'+r.request.url.split('__f/')[1])); c.route('**/fonts.gstatic.com/**',lambda r:r.abort())
    return b,pg
def run(name,vp,mobile):
    with sync_playwright() as p:
        b,pg=stranka(p,vp,mobile); pg.goto(U+'index.html'); pg.wait_for_selector('#hrat',timeout=120000); n=[0]
        def shot(k): pg.wait_for_timeout(700); pg.screenshot(path=f'/home/claude/hra/v_{name}_{n[0]:02d}_{k}.png'); n[0]+=1
        ov=lambda k:print(k,pg.evaluate("""()=>[...document.querySelectorAll('#ui *')].filter(e=>{const r=e.getBoundingClientRect(),s=getComputedStyle(e);if(!r.width)return 0;const p=e.closest('.zalozky,.mrizka,.karty,.zaklist');if(p&&p!==e)return 0;return r.right>innerWidth+2||r.left<-2||r.bottom>innerHeight+2||(e.scrollWidth>e.clientWidth+3&&s.overflowX==='visible'&&e.clientWidth>0)}).slice(0,5).map(e=>e.tagName+'.'+e.className+' '+e.textContent.slice(0,30))"""))
        shot('uvod'); pg.click('#hrat'); pg.wait_for_selector('.zak'); shot('zakazky'); ov('zakazky'); pg.wait_for_function('__hra.hotove',timeout=180000); pg.click('#zx'); pg.wait_for_timeout(1500); shot('studio'); ov('studio'); pg.click('#zak'); pg.click('.zak >> nth=0'); pg.wait_for_timeout(4000); shot('satna'); ov('satna')
        for i in range(12):
            pg.click('#kostka')
            if pg.locator('.prani .ano').count()==3: break
        print('prani',pg.locator('.prani .ano').count(),pg.inner_text('.prani').replace('\n',' / ')); pg.wait_for_timeout(2500); shot('oblecena'); pg.locator('.zalozky button').nth(1).click(); pg.wait_for_timeout(2500); shot('zalozka')
        pg.click('#dal'); pg.wait_for_selector('#preskoc',timeout=60000); pg.wait_for_timeout(2500); shot('molo'); ov('molo'); pg.click('#preskoc'); pg.wait_for_selector('.vysl'); pg.wait_for_timeout(2500); shot('vysledky'); ov('vysl'); print(pg.inner_text('.vysl').replace('\n',' '),'|',pg.inner_text('.odm').replace('\n',' '))
        pg.click('#dalsi'); pg.wait_for_selector('.balicek'); pg.wait_for_timeout(1500); shot('darek'); ov('darek'); pg.click('.balicek >> nth=1'); pg.wait_for_selector('#vyl',timeout=20000); pg.wait_for_timeout(600); shot('studio2'); print('po',pg.evaluate("[__hra.S.mince,__hra.S.fanousci,Object.keys(__hra.S.darky)]"))
        pg.evaluate("__hra.S.mince=9000;__hra.S.fanousci=700;__hra.studio()"); pg.eval_on_selector('#vyl','e=>e.click()'); shot('vylepsit'); ov('vylepsit'); pg.click('#kup'); pg.wait_for_function('__hra.S.uroven==1',timeout=30000); pg.wait_for_timeout(5000); shot('kramek')
        for u in (2,3,4): pg.evaluate("__hra.S.mince=9000;__hra.studio()"); pg.eval_on_selector('#vyl','e=>e.click()'); pg.click('#kup'); pg.wait_for_function(f'__hra.S.uroven=={u}',timeout=30000); pg.wait_for_timeout(5000); shot('uroven%d'%u)
        pg.evaluate("__hra.S.mince=5000"); pg.click('#dom'); pg.wait_for_timeout(1200); shot('domov'); ov('domov')
        for i in range(12): pg.locator('.plus:not(.hot)').first.evaluate('e=>e.click()'); pg.wait_for_timeout(80); pg.locator('#koupit').click(); pg.wait_for_timeout(150)
        pg.wait_for_timeout(3500); shot('obyvak'); print('mince',pg.evaluate('__hra.S.mince')); pg.click('#stud'); pg.click('#ja'); pg.wait_for_timeout(1500); shot('moje'); ov('moje'); pg.locator('.zalozky button').nth(1).click(); pg.wait_for_timeout(1500); shot('moje2')
        pg.click('#dal'); pg.click('#nast'); shot('nastaveni'); ov('nast'); pg.reload(); pg.wait_for_selector('#hrat',timeout=90000); print('po obnoveni',pg.inner_text('#hrat'),pg.evaluate('__hra.S.uroven')); b.close()
if __name__=='__main__':
    if 'd' in sys.argv[1]: run('d',dict(width=1440,height=900),False)
    if 'm' in sys.argv[1]: run('m',dict(width=390,height=844),True)
    if 'l' in sys.argv[1]: run('l',dict(width=844,height=390),True)
