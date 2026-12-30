import json,os,sys
B=json.load(open('blobs.json')) if os.path.exists('blobs.json') and '--local' not in sys.argv else None
def im(k): return B[k] if B else f'/home/claude/koncepty/web/{k}'
S={
1:dict(n='Sousedství',fam='Nunito',hf='Nunito',hw=900,css='Nunito:wght@600;700;800;900',pn='#ffffff',ink='#2b2a33',mut='#5f5d6b',br='0',r=24,ri=16,bt='#2f6f76',bi='#ffffff',ac='#ffe2a8',it='#f3efe8',sel='#2f6f76',sh='0 10px 30px rgba(60,40,20,.18)',th='První den na vysoké',tags=['Chytré','Pohodlné','Do 600 mincí'],
  items=['Modré sako','Rolák','Puntíkaté šaty','Široké kalhoty','Tenisky','Kabelka'],sc=['4,8','4,3','3,9'],names=['Ty','Bára','Sofie'],sofa=['Skandi','Oblouk','Knoflík','Roh'],rw='Zelená kabelka'),
2:dict(n='Domeček pro panenky',fam='Baloo 2',hf='Baloo 2',hw=800,css='Baloo+2:wght@500;600;700;800',pn='#fffdfb',ink='#5a3346',mut='#83596b',br='0',r=36,ri=24,bt='#c43a66',bi='#ffffff',ac='#ffe0a6',it='#fdeef0',sel='#c43a66',sh='0 12px 28px rgba(200,110,130,.25)',th='Brunch s kamarádkami',tags=['Roztomilé','Jarní barvy','Něco s puntíky'],
  items=['Mátový kabátek','Vanilkový rolák','Puntíkaté šaty','Mátové kalhoty','Růžové botky','Bílá kabelka'],sc=['4,9','4,4','4,1'],names=['Ty','Nela','Sofie'],sofa=['Obláček','Mátová','Vanilka','Bílý roh'],rw='Bílá kabelka'),
3:dict(n='Katalog',fam='Instrument Sans',hf='Instrument Sans',hw=700,css='Instrument+Sans:wght@500;600;700',pn='rgba(255,255,255,.96)',ink='#23211d',mut='#625e56',br='0',r=12,ri=8,bt='#23211d',bi='#ffffff',ac='#e6e0d3',it='#f3f1ec',sel='#a0563c',sh='0 8px 30px rgba(30,25,15,.16)',th='Pracovní pohovor',tags=['Formální','Klidné barvy','Do 900 mincí'],
  items=['Šalvějové sako','Karamelový rolák','Puntíkaté šaty','Šalvějové kalhoty','Tmavé tenisky','Kožená kabelka'],sc=['4,7','4,5','4,2'],names=['Ty','Tereza','Klára'],sofa=['Len','Šalvěj','Koňak','Terakota'],rw='Kožená kabelka'),
4:dict(n='Komiks',fam='Fredoka',hf='Lilita One',hw=400,css='Fredoka:wght@500;600;700&family=Lilita+One',pn='#ffffff',ink='#2b1b2e',mut='#5d4a63',br='3px solid #2b1b2e',r=18,ri=12,bt='#ffd21f',bi='#2b1b2e',ac='#ffd21f',it='#fff1d6',sel='#e0344c',sh='6px 6px 0 #2b1b2e',th='Koncert pod širákem',tags=['Odvážné','Výrazné barvy','Boty na skákání'],
  items=['Růžová bunda','Korálový rolák','Žluté puntíky','Modré kalhoty','Žluté kozačky','Fialová kabelka'],sc=['4,9','4,2','4,0'],names=['Ty','Viky','Zoe'],sofa=['Korálový roh','Modrá','Bublina','Fialová'],rw='Fialová kabelka'),
5:dict(n='Premiéra',fam='Jost',hf='Playfair Display',hw=700,css='Jost:wght@400;500;600&family=Playfair+Display:wght@600;700',pn='rgba(24,14,16,.92)',ink='#f7ead2',mut='#cdb996',br='1px solid #8a6a35',r=4,ri=3,bt='#e3bb63',bi='#21130f',ac='#4a2a1c',it='#33211f',sel='#e3bb63',sh='0 14px 40px rgba(0,0,0,.45)',th='Filmová premiéra',tags=['Večerní','Satén nebo samet','Zlaté doplňky'],
  items=['Zlatý kabátek','Rubínový rolák','Smaragdová róba','Zlaté kalhoty','Zlaté lodičky','Švestková kabelka'],sc=['4,8','4,6','4,4'],names=['Ty','Isabela','Rozálie'],sofa=['Rubín','Zlatá','Oblouk','Švestka'],rw='Švestková kabelka'),
6:dict(n='Plastelína',fam='Fredoka',hf='Fredoka',hw=700,css='Fredoka:wght@500;600;700',pn='#fff6e6',ink='#4a2a1c',mut='#7a5240',br='0',r=32,ri=22,bt='#b5431b',bi='#ffffff',ac='#ffd98c',it='#f7e4c6',sel='#b5431b',sh='0 6px 0 #dcb98c, 0 16px 26px rgba(120,60,20,.2)',th='Podzimní procházka',tags=['Teplé','Barvy listí','Pevné boty'],
  items=['Rezavý kabát','Hořčicový rolák','Puntíkaté šaty','Oranžové kalhoty','Zelené kozačky','Malinová kabelka'],sc=['4,8','4,5','4,1'],names=['Ty','Amálie','Justýna'],sofa=['Oblouk','Mrkev','Hořčice','Malina'],rw='Malinová kabelka')}
P=['320','180','450','260','210','390']; SP=['640','780','820','1 150']
def ic(d,c,s=22,f='none'): return f'<svg aria-hidden="true" width="{s}" height="{s}" viewBox="0 0 24 24" fill="{f}" stroke="{c}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{d}</svg>'
STAR='<path d="M12 3l2.7 5.7 6.3.8-4.6 4.3 1.2 6.2L12 17l-5.6 3 1.2-6.2L3 9.500l6.300-.8z"></path>'; COIN='<circle cx="12" cy="12" r="8.500"></circle><path d="M12 8v8M9.500 10h5M9.500 14h5"></path>'; LOCK='<rect x="5" y="11" width="14" height="9" rx="2"></rect><path d="M8 11V8a4 4 0 0 1 8 0v3"></path>'; CHK='<path d="M5 12.500l4.500 4.500L19 7.500"></path>'; ARR='<path d="M5 12h14M13 6l6 6-6 6"></path>'; BACK='<path d="M15 5l-7 7 7 7"></path>'
def pan(s,x): return f'background: {s["pn"]}; border: {s["br"]}; border-radius: {s["r"]}px; box-shadow: {s["sh"]}; {x}'
def h(s,t,z,tag='h1',x=''): return f'<{tag} style="margin: 0; font-family: \'{s["hf"]}\', sans-serif; font-weight: {s["hw"]}; font-size: {z}px; line-height: 1.12; color: {s["ink"]}; {x}">{t}</{tag}>'
def btn(s,t,i=ARR,x=''): return f'<button type="button" style="display: flex; align-items: center; justify-content: center; gap: 10px; height: 58px; padding: 0 28px; border: {s["br"] if s["br"]!="0" else "none"}; border-radius: {max(4,s["r"]-4)}px; background: {s["bt"]}; color: {s["bi"]}; font-family: inherit; font-size: 20px; font-weight: 700; white-space: nowrap; {x}">{t}{ic(i,s["bi"])}</button>'
def money(s): return f'''<div style="position: absolute; top: 28px; right: 32px; display: flex; gap: 12px">
<div style="{pan(s,'display: flex; align-items: center; gap: 8px; height: 52px; padding: 0 20px; font-size: 20px; font-weight: 700')}">{ic(COIN,s["sel"])}<span>1 240</span></div>
<div style="{pan(s,'display: flex; align-items: center; gap: 8px; height: 52px; padding: 0 20px; font-size: 20px; font-weight: 700')}">{ic(STAR,s["sel"])}<span>38</span></div>
</div>'''
def back(s,l): return f'<button type="button" aria-label="{l}" style="{pan(s,"display: flex; align-items: center; justify-content: center; width: 56px; height: 56px; padding: 0; flex: none")}">{ic(BACK,s["ink"],26)}</button>'
def dress(n):
    s=S[n]; cats=['Vše','Svršky','Šaty','Boty','Doplňky']; on={1:[0],2:[2],3:[0,3],4:[0],5:[2],6:[0]}[n]
    cat=''.join(f'<button type="button" style="flex: 1 1 auto; height: 46px; padding: 0 12px; border: none; border-radius: {s["ri"]}px; background: {s["bt"] if i==0 else s["it"]}; color: {s["bi"] if i==0 else s["ink"]}; font-family: inherit; font-size: 17px; font-weight: 600">{c}</button>' for i,c in enumerate(cats))
    cards=''
    for i in range(6):
        a=i in on; lk=i==4 and n!=4 or (n==4 and i==5)
        cards+=f'''<button type="button" style="position: relative; display: flex; flex-direction: column; align-items: center; gap: 4px; padding: 10px 8px 12px; border: 3px solid {s["sel"] if a else "transparent"}; border-radius: {s["ri"]}px; background: {s["it"]}; color: {s["ink"]}; font-family: inherit">
<img src="{im(f"{n}_o{i}.webp")}" alt="" style="width: 146px; height: 158px; object-fit: contain{'; opacity: .5' if lk else ''}">
<span style="font-size: 16px; font-weight: 600; line-height: 1.2">{s["items"][i]}</span>
<span style="display: flex; align-items: center; gap: 5px; font-size: 15px; font-weight: 600; color: {s["mut"]}">{ic(LOCK if lk else CHK if a else COIN,s["mut"],16)}{'Od 40 hvězd' if lk else 'Oblečeno' if a else P[i]}</span>
</button>
'''
    tags=''.join(f'<span style="padding: 6px 14px; border-radius: {s["ri"]}px; background: {s["ac"]}; font-size: 16px; font-weight: 600">{t}</span>' for t in s['tags'])
    return f'''<div style="position: absolute; top: 28px; left: 32px; display: flex; gap: 12px; align-items: flex-start">{back(s,'Zpět domů')}
<div style="{pan(s,'padding: 14px 24px 18px; display: flex; flex-direction: column; gap: 10px')}">{h(s,s["th"],30)}<div style="display: flex; gap: 8px">{tags}</div></div></div>
{money(s)}
<section style="{pan(s,'position: absolute; top: 104px; right: 32px; bottom: 32px; width: 536px; box-sizing: border-box; padding: 24px; display: flex; flex-direction: column; gap: 16px')}">
<div style="display: flex; gap: 8px">{cat}</div>
<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 12px">{cards}</div>
<div style="margin-top: auto; display: flex; flex-direction: column; gap: 14px">
<div style="display: flex; align-items: center; justify-content: space-between; font-size: 18px; font-weight: 600"><span>Jak to sedí k tématu</span><span style="display: flex; gap: 3px">{''.join(ic(STAR,s["sel"],24,s["sel"] if i<4 else "none") for i in range(5))}</span></div>
{btn(s,'Jít na přehlídku')}</div>
</section>'''
def vote(n):
    s=S[n]; o=[1,0,2]; chips=''
    for x,i in zip(CH[n],o): chips+=f'<div style="{pan(s,f"position: absolute; left: {x-98}px; top: 800px; width: 196px; box-sizing: border-box; padding: 9px 12px; display: flex; align-items: center; justify-content: space-between; font-size: 19px; font-weight: 700"+("; outline: 3px solid "+s["sel"] if i==0 else ""))}"><span>{i+1}. {s["names"][i]}</span><span style="display: flex; align-items: center; gap: 4px">{ic(STAR,s["sel"],19,s["sel"])}{s["sc"][i]}</span></div>'
    q=float(s['sc'][0].replace(',','.'))*20; v=[('Téma',q+2),('Barvy',q),('Doplňky',q+2),('Originalita',q-4)]
    bars=''.join(f'<div style="display: flex; flex-direction: column; gap: 6px"><div style="display: flex; justify-content: space-between; font-size: 17px; font-weight: 600"><span>{a}</span><span>{f'{b/20:.1f}'.replace('.',',')}</span></div><div style="height: 10px; border-radius: {min(5,s["ri"])}px; background: {s["it"]}"><div style="width: {b:.0f}%; height: 10px; border-radius: {min(5,s["ri"])}px; background: {s["sel"]}"></div></div></div>' for a,b in v)
    return f'''<section style="{pan(s,'position: absolute; top: 28px; left: 32px; width: 306px; box-sizing: border-box; padding: 24px; display: flex; flex-direction: column; gap: 18px')}">
<div style="display: flex; flex-direction: column; gap: 6px"><span style="font-size: 17px; font-weight: 600; color: {s["mut"]}">{s["th"]}</span>{h(s,'1. místo!',40)}</div>{bars}</section>
{money(s)}
<section style="{pan(s,'position: absolute; top: 104px; right: 32px; width: 306px; box-sizing: border-box; padding: 24px; display: flex; flex-direction: column; gap: 14px')}">
{h(s,'Tvoje odměna',26,'h2')}
<div style="display: flex; align-items: center; gap: 10px; font-size: 19px; font-weight: 600">{ic(COIN,s["sel"],26)}+250 mincí</div>
<div style="display: flex; align-items: center; gap: 10px; font-size: 19px; font-weight: 600">{ic(STAR,s["sel"],26)}+5 hvězd</div>
<div style="display: flex; flex-direction: column; align-items: center; gap: 4px; padding: 10px; border-radius: {s["ri"]}px; background: {s["it"]}"><img src="{im(f"{n}_o5.webp")}" alt="" style="width: 118px; height: 118px; object-fit: contain"><span style="font-size: 17px; font-weight: 600; text-align: center">Nově: {s["rw"]}</span></div>
{btn(s,'Zařizovat domov',ARR,'padding: 0 12px; font-size: 18px')}</section>
{chips}'''
CH={k:([445,720,995]) for k in S}
def home(n):
    s=S[n]; cards=''
    for i in range(4):
        a=i==0; lk=i==3
        cards+=f'''<button type="button" style="position: relative; flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; align-items: center; gap: 2px; padding: 8px 8px 10px; border: 3px solid {s["sel"] if a else "transparent"}; border-radius: {s["ri"]}px; background: {s["it"]}; color: {s["ink"]}; font-family: inherit">
<img src="{im(f"{n}_s{i}.webp")}" alt="" style="width: 172px; height: 104px; object-fit: contain{'; opacity: .5' if lk else ''}">
<span style="font-size: 17px; font-weight: 600">{s["sofa"][i]}</span><span style="display: flex; align-items: center; gap: 5px; font-size: 15px; font-weight: 600; color: {s["mut"]}">{ic(LOCK if lk else COIN,s["mut"],16)}{'Od 60 hvězd' if lk else SP[i]}</span></button>
'''
    return f'''<div style="position: absolute; top: 28px; left: 32px; display: flex; gap: 12px; align-items: flex-start">{back(s,'Zpět na mapu domu')}
<div style="{pan(s,'padding: 14px 24px 18px; display: flex; flex-direction: column; gap: 8px; width: 250px')}">{h(s,'Obývák',28)}<div style="height: 10px; border-radius: {min(5,s["ri"])}px; background: {s["it"]}"><div style="width: 78%; height: 10px; border-radius: {min(5,s["ri"])}px; background: {s["sel"]}"></div></div><span style="font-size: 16px; font-weight: 600; color: {s["mut"]}">7 z 9 kousků, pak ložnice</span></div></div>
{money(s)}
<section style="{pan(s,'position: absolute; left: 50%; margin-left: -580px; bottom: 28px; width: 1160px; box-sizing: border-box; padding: 18px 20px; display: flex; align-items: center; gap: 20px')}">
<div style="width: 178px; flex: none; display: flex; flex-direction: column; gap: 14px">{h(s,'Vyber pohovku',25,'h2')}{btn(s,'Koupit',CHK,'padding: 0 16px; height: 52px')}</div>
<div style="flex: 1 1 0; min-width: 0; display: flex; gap: 12px">{cards}</div></section>'''
FN={1:'Main',2:'Domecek',3:'Katalog',4:'Komiks',5:'Premiera',6:'Plastelina'}; WN={'dress':('Satnik','Šatník'),'vote':('Vysledky','Výsledky'),'home':('Domov','Domov')}
boards={};order=[];notes={}
os.makedirs('site/project',exist_ok=True)
for n in S:
    y=(n-1)*1420; notes[f't{n}']=dict(x=0,y=y-290,text=f'{n}. {S[n]["n"]}',kind='title1',maxW=4480)
    for k,w in enumerate(('dress','vote','home')):
        f=FN[n] if (n==1 and k==0) else (('Sousedstvi' if n==1 else FN[n])+'-'+WN[w][0]); f+='.dc.html'; s=S[n]; t=f'{n}. {s["n"]}: {WN[w][1]}'
        boards[f]=dict(x=k*1520,y=y,w=1440,h=900,title=t); order.append(f)
        alt={'dress':'Postava v outfitu na podiu v šatně','vote':'Tři soutěžící na stupních vítězů','home':'Zařízený obývací pokoj'}[w]
        open('site/project/'+f,'w').write(f'''<!doctype html>
<html lang="cs">
<head>
<meta charset="utf-8">
<title>{t}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family={s["css"].replace('&','&amp;')}&amp;display=swap">
<style>
body{{margin:0}}
a{{color:{s["sel"]}}}a:hover{{color:{s["ink"]}}}
</style>
</helmet>
<div style="position: relative; width: 1440px; height: 900px; overflow: hidden; font-family: '{s["fam"]}', sans-serif; color: {s["ink"]}">
<img src="{im(f"{n}_{w}.webp")}" alt="{alt}" style="position: absolute; inset: 0; width: 1440px; height: 900px; object-fit: cover">
{dict(dress=dress,vote=vote,home=home)[w](n)}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":900}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
''')
# KOLO2
for f in boards: boards[f]['page']='kolo1'
for k in notes: notes[k]['page']='kolo1'
S[2]=dict(S[2],names=['Ty','Nela','Sofie']); s=S[2]
def page(f,t,body,x,y,w=1440,hh=900):
    boards[f]=dict(x=x,y=y,w=w,h=hh,title=t,page='kolo2'); order.append(f)
    open('site/project/'+f,'w').write(f"""<!doctype html>
<html lang="cs">
<head>
<meta charset="utf-8">
<title>{t}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family={s['css']}&amp;display=swap">
<style>
body{{margin:0}}
</style>
</helmet>
{body}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{hh}}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
""")
FC=[('A','Jemný','jemny','Menší hlava, decentní oči'),('B','Velké oči','oci','Barevné oči a řasy'),('C','Knoflík','knoflik','Jednoduché tečky'),('D','Úsměv','usmev','Tmavé oči, otevřená pusa')]
cards=''.join(f'<div style="display: flex; flex-direction: column; gap: 16px"><img src="{im(f"f_{k}.webp")}" alt="Obličej {a}: {t}" style="width: 100%; aspect-ratio: 1 / 1; object-fit: cover; border-radius: 32px"><div style="display: flex; flex-direction: column; gap: 2px; padding: 0 8px"><h2 style="margin: 0; font-size: 34px; line-height: 1.15; font-weight: 700">{a}. {t}</h2><span style="font-size: 21px; color: {s["mut"]}">{d}</span></div></div>' for a,t,k,d in FC)
page('Obliceje.dc.html','Obličeje na výběr',f'<div style="width: 2240px; height: 800px; box-sizing: border-box; padding: 48px 56px; background: #fffdfb; color: {s["ink"]}; font-family: \'Baloo 2\', sans-serif; display: flex; flex-direction: column; gap: 24px"><h1 style="margin: 0; font-size: 48px; line-height: 1.1; font-weight: 800">Který obličej?</h1><div style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 28px">{cards}</div></div>',0,0,2240,800)
for k,w in enumerate(('dress','vote','home')):
    page(f'Kolo2-{WN[w][0]}.dc.html',f'Domeček, nová verze: {WN[w][1]}',f"""<div style="position: relative; width: 1440px; height: 900px; overflow: hidden; font-family: 'Baloo 2', sans-serif; color: {s['ink']}">
<img src="{im(f'v2_{w}.webp')}" alt="{WN[w][1]} v nové verzi stylu Domeček" style="position: absolute; inset: 0; width: 1440px; height: 900px; object-fit: cover">
{dict(dress=dress,vote=vote,home=home)[w](2)}
</div>""",k*1520,1220)
notes['k2']=dict(x=0,y=-290,text='Domeček: nové obličeje',kind='title1',maxW=2240,page='kolo2')
json.dump(dict(v=3,createdOnFiles=dict(v=1,at='2026-12-30T15:45:00Z'),title='Oblékací hra: 6 grafických stylů',launch=dict(view='canvas',page='kolo2'),pages=[dict(id='kolo2',name='Domeček, nová verze'),dict(id='kolo1',name='Všech 6 stylů')],boards=boards,order=order,notes=notes,designSystems=[]),open('site/project/canvas.json','w'),ensure_ascii=False,indent=1)
