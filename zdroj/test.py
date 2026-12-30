import sys; sys.path.insert(0,'/home/claude/hra')
from t import *
import json
def run(name,vp,mobile):
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=ARGS); c=b.new_context(viewport=vp,has_touch=mobile,is_mobile=mobile); pg=c.new_page()
        pg.on('console',lambda m:print(m.type,m.text[:300]) if m.type=='error' and 'favicon' not in m.text and 'ERR_' not in m.text else None); pg.on('pageerror',lambda e:print('ERR',str(e)[:600]))
        fonts=''.join(open(f'/home/claude/koncepty/fonts/node_modules/@fontsource/nunito/{w}.css').read().replace('url(./','url(/__f/') for w in(600,700,800,900))
        c.route('**/css2*',lambda r:r.fulfill(body=fonts,content_type='text/css')); c.route('**/__f/**',lambda r:r.fulfill(path='/home/claude/koncepty/fonts/node_modules/@fontsource/nunito/'+r.request.url.split('__f/')[1])); c.route('**/fonts.gstatic.com/**',lambda r:r.abort())
        pg.goto(U+'index.html'); pg.wait_for_selector('#hrat',timeout=90000); n=[0]
        def shot(k): pg.wait_for_timeout(500); pg.screenshot(path=f'/home/claude/hra/g_{name}_{n[0]:02d}_{k}.png'); n[0]+=1
        ov=lambda k:print(k,pg.evaluate("""()=>[...document.querySelectorAll('#ui *')].filter(e=>{const r=e.getBoundingClientRect(),s=getComputedStyle(e);if(!r.width||s.pointerEvents==='x')return 0;const p=e.closest('.zalozky,.mrizka,.karty,.novinky');if(p&&p!==e)return 0;return r.right>innerWidth+2||r.left<-2||r.bottom>innerHeight+2||(e.scrollWidth>e.clientWidth+3&&s.overflowX==='visible'&&e.clientWidth>0)}).slice(0,4).map(e=>e.tagName+'.'+e.className+' '+e.textContent.slice(0,30))"""))
        shot('uvod'); pg.click('#hrat'); pg.wait_for_selector('.zak'); shot('zakazky'); ov('zakazky'); pg.click('.zak >> nth=0'); pg.wait_for_timeout(1500); shot('satna'); ov('satna')
        def cl(t): pg.locator('.vec',has_text=t).first.click(); pg.wait_for_timeout(120)
        def tab(t): pg.locator('.zalozky button',has_text=t).click(); pg.wait_for_timeout(150)
        cl('Bílá košile'); tab('Spodky'); cl('Kostkovaná sukně'); tab('Boty'); cl('Mokasíny s podkolenkami'); tab('Bundy'); cl('Modré sako'); pg.wait_for_timeout(2500); shot('oblecena'); tab('Doplňky'); cl('Hnědá kabelka'); pg.wait_for_timeout(1200); shot('doplnky'); print('btn',pg.inner_text('#dal'),pg.is_disabled('#dal'))
        tab('Bundy'); cl('Modré sako') if pg.is_disabled('#dal') else None
        pg.click('#dal'); pg.wait_for_timeout(2500); shot('molo'); pg.click('#preskoc'); pg.wait_for_selector('.vysl'); pg.wait_for_timeout(2200); shot('vysledky'); ov('vysl'); print(pg.inner_text('.vysl').replace('\n',' '),'|',pg.inner_text('.odm').replace('\n',' '))
        pg.click('#domu'); pg.wait_for_timeout(900); shot('domov'); ov('domov')
        pg.evaluate("__hra.S.hvezdy=40;__hra.S.celkem=9;__hra.domov()"); pg.wait_for_timeout(300)
        pg.locator('.plus[aria-label*="Pohovka"]').click(); pg.wait_for_timeout(2200); shot('pohovka'); ov('pohovka'); pg.locator('.vyber .vec >> nth=1').click(); pg.wait_for_timeout(500); shot('pohovka2'); pg.click('#koupit'); pg.wait_for_timeout(700); shot('koupeno')
        for i in range(11):
            pg.locator('.plus:not(.hot)').first.evaluate('e=>e.click()'); pg.wait_for_timeout(80); pg.locator('#koupit').click(); pg.wait_for_timeout(150)
        pg.wait_for_timeout(3500); shot('obyvak_hotovy'); pg.click('#jinam'); pg.wait_for_timeout(900); shot('loznice'); pg.click('#nast'); shot('nastaveni'); ov('nast'); pg.click('#zx'); pg.click('#ja'); pg.wait_for_timeout(1500); shot('moje'); ov('moje')
        print('uloz',pg.evaluate("Object.keys(JSON.parse(localStorage.getItem('outfit-a-domov-1')).pokoje.obyvak).length")); pg.reload(); pg.wait_for_selector('#hrat',timeout=90000); print('po obnoveni',pg.inner_text('#hrat'))
        b.close()
if 'd' in sys.argv[1]: run('d',dict(width=1440,height=900),False)
if 'm' in sys.argv[1]: run('m',dict(width=390,height=844),True)
if 'l' in sys.argv[1]: run('l',dict(width=844,height=390),True)
