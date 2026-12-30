import sys; sys.path.insert(0,'/home/claude/koncepty')
from lib import *
pi=math.pi
HER=dict(hair='#6b3f28',eye='#4b7f9f')
if len(sys.argv)>1 and sys.argv[1]=='5': HER['hair']='#3a221a'
A_=dict(hair='#241815',skin='#a8704e',eye='#5a3a22',lip='#9c4148'); B_=dict(hair='#d9a45e',eye='#5b8a4a'); C_=dict(hair='#a8442a',eye='#4a7f59')
C={
1:dict(style='soft',fl=('#c89a6a','#b98757'),wall='#f3e4cf',wall2='#8fb8b0',trim='#ffffff',sofa=('mid','#e08a5a'),lg='#8a5a36',rug=('#f6ead8','#3f7f86'),acc=['#3f7f86','#f2b84b','#e08a5a','#f6ead8','#7a9a5a'],arm='#3f7f86',metal='#d9a441',cur='#fbf4e6',
  you=('campus',['#fbf6ee','#2f4f78','#b8433f','#26365a','#5b2f22','#8a5230'],'bag'),riv=[('knit',['#f0b63c','#5f86b8',0,0,'#f7f4ee','#c26a4a'],'wave',dict(girl=A_,hair=('bob',.1,dict(wave=.004)))),('tee',['#ffffff','#4a5f88','#3a6fb0',0,'#e0574a'],'hip',dict(girl=C_,hair=('pony',.3),teek='stripes',ts=9))]),
2:dict(style='soft',fl=('#f6d9cf','#f2cabf'),wall='#fbe6ea',wall2='#cfe6e2',trim='#ffffff',sofa=('round','#f59bb0'),lg='#e8b98a',rug=('#fff6ea','#ffc7a8'),acc=['#8fd0c4','#ffd27a','#f59bb0','#b9a5e8','#fff6ea'],arm='#8fd0c4',metal='#f2c27a',cur='#fff9f2',
  you=('sundress',['#fff3e2','#f07f96','#f07f96',0,'#ffffff','#f2c27a'],'wave'),riv=[('jump',['#8fcfc0',0,'#ffd27a',0,'#ffffff'],'hip',dict(girl=B_,hair=('bun',0))),('knit',['#c3b0ee','#fff1dc',0,0,'#ffffff','#ffd27a'],'stand',dict(girl=A_,hair=('fringe',.22)))]),
3:dict(style='pbr',fl=('#a87a50','#94683f'),wall='#ece8e1',wall2='#8d9a86',trim='#f7f5f0',sofa=('mid','#cfc6b8'),lg='#6b4a30',rug=('#e6dfd2','#b9a78e'),acc=['#6f7f68','#c08457','#2f3a3f','#d8cbb6','#a0563c'],arm='#b86f45',metal='#26231f',cur='#f4f0e8',
  you=('suit',['#f7f3ea','#6f7f68',0,0,'#3a2a22','#8a5230'],'hip'),riv=[('suit',['#23252b','#c9b79c',0,0,'#23252b','#23252b'],'stand',dict(girl=A_,hair=('bob',.12,dict(wave=.004)))),('campus',['#f7f3ea','#30343d','#6b6f78','#30343d','#23252b','#7a3a2c'],'bag',dict(girl=B_,hair=('long',.22)))]),
4:dict(style='toon',fl=('#e8a55c','#df9749'),wall='#5cc4c0',wall2='#ffd35c',trim='#fff8ea',sofa=('corner','#ff6b57'),lg='#8a4b2c',rug=('#fff4dc','#3b57c4'),acc=['#3b57c4','#ff6b57','#ffd35c','#fff4dc','#8b4fc9'],arm='#8b4fc9',metal='#ffc531',cur='#fff4dc',
  you=('rock',['#ffd35c','#ff5a6e','#3b4fb8',0,'#5a3a8a',0],'hip'),riv=[('tee',['#ffffff','#3b57c4','#ff6b57',0,'#ffd35c'],'wave',dict(girl=dict(A_,hair='#4a2c50'),hair=('bob',.1,dict(wave=.004)),teek='stripes',ts=9)),('rock',['#ffffff','#26a69a','#ff8a3c',0,'#8a3a2c',0],'stand',dict(girl=dict(C_,hair='#e8622e'),hair=('pony',.3)))]),
5:dict(style='pbr',fl=('#4a2f22','#3b241a'),wall='#1f3b3a',wall2='#16302f',trim='#2a4a48',sofa=('tuft','#a83a52'),lg='#c9973f',rug=('#d9c4a0','#7a2438'),acc=['#c9973f','#a83a52','#e8dcc4','#2f6b63','#5a2a3f'],arm='#c9973f',metal='#d9a441',cur='#7a2438',
  you=('gown',['#0f7a5f','satin','#e8c46a'],'hip'),riv=[('cocktail',['#c9a24a','sequin','#e8c46a','#1a1418'],'stand',dict(girl=A_,hair=('bun',0))),('gown',['#a3203c','velvet','#e8c46a'],'stand',dict(girl=B_,hair=('long',.3,dict(wave=.03))))]),
6:dict(style='clay',fl=('#d98e54','#cc8048'),wall='#f4d8a8',wall2='#9cc07a',trim='#fff4e0',sofa=('round','#4f9a94'),lg='#a8623a',rug=('#fbe9cc','#e0683f'),acc=['#e0683f','#f2b134','#4f9a94','#fbe9cc','#c9556b'],arm='#f2b134',metal='#e0683f',cur='#fff4e0',
  you=('coat',['#fbe9cc','#d9693a','#4a5a78',0,'#7a4426','#8a5230'],'bag'),riv=[('knit',['#5f9a5a','#c98a4a',0,0,'#fff4e0','#e0683f','turtle'],'wave',dict(girl=A_,hair=('bun',0,dict(vol=1.25)))),('coat',['#f2b134','#4f7f9a','#7a4a5a',0,'#5a3324','#c9556b'],'stand',dict(girl=C_,hair=('fringe',.16)))]),
}
def prop(n):   # proporce postavy podle stylu
    return {1:dict(head=1.22,eyes=.9,warp=(1.24,.002,.002,.08)),2:dict(head=1.62,legs=.74,eyes=.9,blush=.6,warp=(1.42,.004,.004,.14)),3:dict(head=1.06,eyes=.45,blush=.2),4:dict(head=1.24,legs=1.05,eyes=1.0,blush=.3,warp=(1.32,.003,.003,.12)),5:dict(head=1.06,legs=1.13,eyes=.8,blush=.25,warp=(1.12,.0,.0,.08),lip='#b32c3e'),6:dict(head=1.55,legs=.78,eyes=.9,blush=.55,warp=(1.38,.003,.004,.1))}[n]
def person(n,spec,extra=None):
    k,c,pose=spec[:3]; kw=dict(spec[3]) if len(spec)>3 else dict(girl=dict(HER),hair=('long',.3,dict(wave=.016)))
    kw['girl']={**prop(n),**kw.get('girl',{})}
    if n==5 and 'lip' in kw['girl'] and len(spec)<=3: kw['girl']['lip']='#b32c3e'
    if extra: kw.update(extra)
    outfit(k,c,pose,**kw)
def hanger_rack(c,cols):
    m=M(c['metal'],metal=1 if S['style']=='pbr' else 0,rough=.3)
    for s in(-1,1): between((s*.75,0,0),(s*.75,0,1.6),.016,m); between((s*.75,-.22,.02),(s*.75,.22,.02),.016,m)
    between((-.75,0,1.6),(.75,0,1.6),.016,m); between((-.75,0,.2),(.75,0,.2),.012,m)
    for i,q in enumerate(cols*3):
        if i>10: break
        x=-.62+i*.124; mm=M(q,'fabric'); L=[.62,.85,.7,.5][i%4]; tube([(x,0,1.6),(x,.0,1.56),(x,.0,1.53),(x,0,1.5)],.004,m); 
        v=[];f=[]; pr=[(.05,0,.012),(.2,-.05,.03),(.215,-.12,.035),(.17,-.3,.03),(.2,-L*.8,.035),(.21,-L,.036)]
        for (w,z,d) in pr: v+=[(x+d*math.cos(a)*1.0,w*math.sin(a),1.5+z) for a in[2*pi*j/16 for j in range(16)]]
        for r in range(5):
            for j in range(16): f.append((r*16+j,r*16+(j+1)%16,r*16+16+(j+1)%16,r*16+16+j))
        o=mesh(v,f,mm); s=o.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=1
def scene_dress(n):
    c=C[n]; W=lambda k,**q:M(c[k],**q); wood=M(c['lg'],'wood',.5)
    night=n==5
    if n==5: floor=M('#2a1a16','planks',.2,col2='#22140f')
    else: floor=M(c['fl'][0],'planks',.45,col2=c['fl'][1])
    box((0,0,-.05),(12,9,.1),floor,0,noink=True); wall('x',2.0,12,3.4,W('wall'),win=(-2.55,1.5,.55,2.5) if n in(1,2,3,4,6) else None,x0=-6)
    box((0,1.985,.09),(12,.03,.18),W('trim'),.004)
    if n in(1,2,4,6): # lambriny / pruh
        box((1.6,1.985,.62),(6.6,.03,.9),W('wall2'),.004); box((1.6,1.97,1.09),(6.6,.05,.05),W('trim'),.006)
    if n!=5: 
        window('x',2.0,-2.55,1.5,.55,2.5,W('trim')); 
        for s in(-1,1): curtain(-2.55+s*.95,1.88,.05,2.68,.5,W('cur',kind='fabric'))
        between((-3.7,1.88,2.7),(-1.4,1.88,2.7),.015,M(c['metal'],metal=n==3)); box((-2.5,6,1),(9,.1,8),M('#cfe8f2' if n!=4 else '#aee6f5',emit=1.1),0,noink=True); 
        for i,x in enumerate((-4.2,-2.9,-1.6)): tree((x,4.2,-.6),1.5,[M('#7fb061'),M('#94c274')],M('#7a5236'),i)
    else:
        for x in(-3.6,-2.2,2.6,4.0): curtain(x,1.85,.0,3.3,1.3,W('cur',kind='velvet'),n=8)
    group(lambda:hanger_rack(c,[q for q in c['acc']]+[c['you'][1][0]]),(1.55 if n!=5 else 1.6,1.45,0))
    # pódium
    cyl((0,0,0),.72,.10,M(c['trim'] if n!=5 else '#14100f',rough=.35),n=80); cyl((0,0,.1),.64,.03,M(c['rug'][1],'fabric'),n=80)
    # zrcadlo
    def mir(): 
        box((0,0,1.02),(.86,.05,2.0),M(c['metal'],metal=n in(3,5),rough=.25),.03 if n!=2 else .2); o=box((0,-.03,1.02),(.76,.02,1.9),M('#dfeaf0',metal=1,rough=.03) if S['style']!='toon' else M('#d5f1f5'),.004)
    group(mir,(-1.15,1.6,0),.22)
    group(lambda:plant(M(c['acc'][2]),M('#4f8a4f' if n!=2 else '#7cc4a0'),M('#3c7040' if n!=2 else '#62b08c'),1.15),(2.95,1.2,0) if n!=5 else (2.9,1.1,0))
    group(lambda:(squish((0,0,.24),(.62,.62,.42),M(c['arm'],'velvet' if n in(3,5) else 'fabric'),.45),books((0,0,.45),c['acc'][:2])),(.95,.55,0))
    for i,(x,z) in enumerate(((.55,1.95),(1.25,2.05))): 
        if n!=5: frame((x,1.96,z),.52,.66,wood,M(c['acc'][3]),c['acc'][i:]+c['acc'][:i],i)
    pendant((.0,.6,2.65),M(c['acc'][1] if n!=3 else '#26231f',metal=n==5,rough=.35),M('#2a2420'),e=1.5 if n!=5 else 3,top=3.6,r=.3)
    group(lambda:person(n,c['you']),(0,-.02,.14),0)
    if n==5:
        world('#4a3a40',.5); area((-.3,-.6,3.2),(-.3,2,1.4),170,2.4,'#ffc48a'); spot((-2,-4,3.6),(0,0,1),700,26,'#ffe6c4'); spot((2.6,-1.4,3.4),(0,0,1.1),500,30,'#ff9fb8'); area((1.6,-1,3.2),(1.6,1.5,1),120,1.5,'#ffc98a'); area((-2.5,1,3),(-1.5,2,1),70,1,'#ff9a6a'); area((0,-4,1.5),(0,0,1),40,2)
    elif n==4:
        world('#ffffff',.45); sun((56,-8,-22),2.7,.5,'#fff6e0')
    else:
        world('#fff6ec' if n!=3 else '#eef2f5',.55 if n!=3 else .45); sun((58,8,160),3.2 if n!=2 else 2,2 if n==3 else 5,'#ffe2b8'); area((-2.6,-3.4,3.4),(0,0,1),190,2.2,'#fff1de'); area((3.6,-2,3),(1,1,1),110,2,'#ffe3c8')
        if n==3: area((-2.5,1.7,1.6),(0,0,1),60,1.4,'#f0f6ff')
    zc={2:.88,6:.88}.get(n,.98); d={2:5.0,6:5.0}.get(n,5.6)
    cam((.64,-d,zc+.36),(.64,0,zc+(.04 if n not in(2,6) else .0)),47,fstop=2.8 if n in(3,5) else (2.0 if n==6 else None),focus=(0,0,1)); 
def building(c,n):
    m=M(c['wall']); t=M(c['trim']); g=M('#bfe0ea' if n!=4 else '#8fe0f2',rough=.1)
    box((0,5,2.4),(11,.6,5),m,0); 
    for i in range(6):
        for j in range(2):
            x=-4.4+i*1.76; z=1.2+j*1.9
            if j==0 and i in(2,3): continue
            box((x,4.68,z),(1.0,.1,1.3),t,.02); box((x,4.64,z),(.84,.08,1.14),g,.0); box((x,4.6,z),(.04,.06,1.14),t,0); box((x,4.6,z+.1),(.84,.06,.04),t,0)
    box((0,4.5,1.15),(2.2,.5,2.5),t,.03); box((0,4.24,1.05),(1.5,.06,2.1),M(c['lg'],'wood'),.01); box((0,4.2,1.05),(.03,.06,2.1),t,0); box((0,4.3,2.62),(2.8,1.0,.16),M(c['acc'][0]),.03); box((0,4.9,4.95),(11.3,.9,.2),t,.03)
    for s in(-1,1): cyl((s*1.05,4.0,0),.11,2.55,t)
def scene_vote(n):
    c=C[n]; T=M(c['trim'])
    if n in(1,4,3,6):
        gr=M({1:'#e9d3b4',4:'#ffe19a',3:'#cfc8bc',6:'#e8c08a'}[n],rough=.8); box((0,0,-.05),(30,24,.1),M({1:'#8fbf6a',4:'#74cf7e',3:'#8d9f70',6:'#a9b85a'}[n],rough=.9),0,noink=True); box((0,1,-.02),(7,8,.06),gr,.02)
        if n!=3 or True: building(dict(c,wall={1:'#e9b48a',3:'#d9d2c6',4:'#ff9f6b',6:'#e8a05a'}[n]),n)
        lf=[M(x) for x in {1:('#7fb061','#94c274'),3:('#6f8f52','#86a566'),4:('#3fb86a','#6fd07a'),6:('#e0683f','#f2b134','#d9853a')}[n]]
        for i,(x,y) in enumerate(((-4.4,2.6),(4.5,2.7),(-5.8,1),(5.9,1.2))): tree((x,y,0),1.55,lf,M('#7a5236'),i)
        for s in(-1,1):
            for k in range(4): squish((s*(2.9+k*.62),3.2,.25),(.75,.6,.6),lf[k%2],.9)
        for s in(-1,1): 
            between((s*2.75,1.6,0),(s*2.75,1.6,3.0),.03,M(c['acc'][0]))
        # praporky
        for k in range(17):
            t=k/16; x=-2.75+5.5*t; z=3.0-.5*4*t*(1-t); mesh([(x-.12,1.6,z),(x+.12,1.6,z),(x,1.6,z-.26)],[(0,1,2)],M(c['acc'][k%len(c['acc'])]),False)
        tube([(-2.75+5.5*t/8,1.6,3.0-2*(t/8)*(1-t/8)) for t in range(9)],.008,T)
        if n==4: world('#7fd3f5',.55); sun((54,-8,-20),2.7,.5,'#fff6e0')
        else: world({1:'#a9d8f0',3:'#b9d3e6',6:'#ffdba8'}[n],.8); sun((50,-10,-32),{1:3.6,3:3.4,6:3.2}[n],3,'#ffe9c4'); area((3,-5,3),(0,0,1),160,3)
    elif n==2:
        box((0,0,-.05),(30,24,.1),M('#f9c9cf'),0,noink=True); box((0,4.2,4),(30,.2,12),M('#fbdfe3'),0)
        for i,(r,q) in enumerate(((2.6,'#ffd9b0'),(2.1,'#fff0dc'),(1.6,'#bfe3dc'))): 
            tube([(r*math.cos(a),3.6-.12*i,1.0+r*math.sin(a)) for a in[pi*k/16 for k in range(-3,20)]],.23,M(q),noink=True)
        for i,(x,y,z,s) in enumerate(((-3.6,2.6,2.7,1),(3.7,2.8,2.4,1.2),(-3.0,3,.5,1.1),(3.1,2.2,.4,1))):
            for k in range(4): squish((x+(k-1.5)*.36*s,y,z+(.12 if k in(1,2) else 0)),(.62*s,.5*s,.52*s),M('#ffffff'),1)
        for i in range(8): x=-3.4+i*.98+(.1 if i%2 else 0); z=2.1+.75*((i*37)%5)/4; y=2.0; (squish((x,y,z),(.36,.36,.43),M(c['acc'][i%4],rough=.25),1),tube([(x,y,z-.2),(x+.03,y,z-.5),(x-.03,y,z-.8),(x,y,z-1.1)],.004,T)) if abs(x)>1.9 else None
        world('#fff0ee',.75); area((-3,-5,5),(0,0,1),420,3.5,'#fff2e4'); area((4,-3,3),(0,0,1),170,3,'#ffe0e8')
    else:
        box((0,0,-.05),(30,24,.1),M('#120c10',rough=.12),0,noink=True); 
        for x in range(-6,7): curtain(x*1.05,3.2,0,5.5,1.05,M('#7a1c30','velvet'),n=5)
        box((0,-3,.0),(1.7,9,.03),M('#a3203c','velvet'),.0)
        for s in(-1,1):
            for k in range(3): x=s*(1.75+k*.9); y=.6+k*.7; cyl((x,y,0),.12,.03,G_('#d9a441')); between((x,y,0),(x,y,.95),.02,G_('#d9a441')); squish((x,y,1.0),(.09,.09,.09),G_('#d9a441'),1)
            for k in range(2): x0,y0=s*(1.75+k*.9),.6+k*.7; x1,y1=x0+s*.9,y0+.7; tube([(x0,y0,.9),(x0*.65+x1*.35,y0*.65+y1*.35,.62),(x0*.35+x1*.65,y0*.35+y1*.65,.62),(x1,y1,.9)],.025,M('#7a1c30','velvet'))
        rnd=random.Random(4)
        for i in range(46): x=rnd.uniform(-5,5); z=rnd.uniform(2.3,4.6); y=rnd.uniform(1.5,2.9); squish((x,y,z),(.05,.05,.05),M(rnd.choice(['#ffd58a','#ffb36a','#fff0cc']),emit=9),1,n=12)
        world('#4a2a3a',.55); area((0,-2,5.4),(0,3.2,2),420,4,'#ff9a8a'); spot((-3,-5,5),(0,0,1),1300,24,'#ffe8c8'); spot((3,-5,5),(0,0,1),1000,24,'#ffd0d8'); spot((-3,2.6,5),(0,0,1.2),800,40,'#ff8fa0'); spot((3,2.6,5),(0,0,1.2),800,40,'#ffc070'); area((0,-6,2),(0,0,1),70,3)
    pc=[M(c['acc'][1] if n!=5 else '#d9a441',metal=n==5,rough=.3),M(c['acc'][0]),M(c['acc'][2])]
    X=.98; 
    for (x,h),m in zip(((0,.42),(-X,.26),(X,.15)),pc): cyl((x,.1,0),.46,h,M(c['trim'] if n!=5 else '#1d1518',rough=.3),n=72); cyl((x,.1,h-.09),.475,.05,m,n=72)
    group(lambda:person(n,c['you']),(0,.05,.435)); group(lambda:person(n,c['riv'][0]),(-X,.05,.275),.12); group(lambda:person(n,c['riv'][1]),(X,.05,.165),-.12)
    zc={2:1.12,6:1.12}.get(n,1.2); cam((0,-7.2,1.55),(0,0,zc),{2:50,6:50}.get(n,48),fstop=2.4 if n in(3,5,6) else None,focus=(0,0,1.2))
def scene_home(n):
    c=C[n]; T=M(c['trim']); wood=M(c['lg'],'wood',.45); W,D,H=5.4,4.3,2.7; x0=-W/2; yb=D/2
    met=M(c['metal'],metal=n in(3,5),rough=.3); g1,g2=M('#4f8a4f' if n!=2 else '#7cc4a0'),M('#3c7040' if n!=2 else '#62b08c')
    open_=n in(1,2,4,6)
    if open_: box((0,0,-.11),(W+.24,D+.24,.2),T if n!=1 else M('#d9c0a0'),.03,noink=False)
    fl=box((0,0,-.005),(W,D,.03),M(c['fl'][0],'planks',.38 if n!=5 else .22,col2=c['fl'][1]),0,noink=True)
    if not open_: box((0,-4,-.006),(W,4,.03),M(c['fl'][0],'planks',.38 if n!=5 else .22,col2=c['fl'][1]),0,noink=True); wall('y',x0,4,H,M(c['wall2']),None,x0=-yb-4); box((W/2+.06,-1,H/2),(.12,D+6,H),M(c['wall']),0); box((x0+.015,-4,.07),(.03,4,.14),T,.004)
    lw=(.35,1.5,.75,2.25); bw=(1.45,1.7,.85,2.3)
    if n==5: bw=(1.2,2.4,.5,2.45); lw=None
    if n==3: bw=(1.45,1.9,.1,2.35); lw=(-.1,1.3,.85,2.3)
    wall('x',yb,W+.12,H,M(c['wall']),bw,x0=x0-.12); wall('y',x0,D,H,M(c['wall2']),lw,x0=-yb)
    window('x',yb,*bw,T if n!=5 else met,cols=2 if n!=5 else 3,rows=2 if n not in(3,5) else 1)
    if lw: window('y',x0,*lw,T)
    if open_: box((-.06,yb+.06,H+.03),(W+.14,.16,.06),T,.01); box((x0-.06,0,H+.03),(.16,D+.02,.06),T,.01)
    box((0,yb-.015,.07),(W,.03,.14),T,.004); box((x0+.015,0,.07),(.03,D,.14),T,.004)
    for s in(-1,1): curtain(bw[0]+s*(bw[1]/2+.18),yb-.1,.03,2.5,.42,M(c['cur'],'velvet' if n==5 else 'fabric'),n=6)
    between((bw[0]-bw[1]/2-.45,yb-.1,2.52),(bw[0]+bw[1]/2+.45,yb-.1,2.52),.014,met)
    # sedačka vlevo u zadní stěny
    sx=-.75; p1,p2=M(c['acc'][1],'fabric'),M(c['acc'][3],'fabric' if n!=1 else 'stripes',col2=c['acc'][0],scale=8)
    sk='velvet' if n==5 else 'fabric'
    group(lambda:sofa(c['sofa'][0],M(c['sofa'][1],sk),wood if n!=5 else met,p1,p2,2.2),(sx,1.45,0))
    rug((2.9,2.0),M(c['rug'][0],'fabric'),M(c['rug'][1],'fabric'),round_=n in(2,6),loc=(sx+.25,.2,.012))
    group(lambda:table_round(wood if n!=5 else M('#1c1a1a',rough=.1),wood if n!=5 else met,.44,.38),(sx+.2,.2,.03)); vase((sx+.32,.3,.41),M(c['acc'][0],rough=.3),.8,M(c['acc'][2] if n!=1 else '#f59bb0'),g2); z=books((sx+.02,.1,.41),[c['acc'][4],c['acc'][1]]); lathe([(.03,0),(.04,.01),(.042,.07),(.036,.07),(.034,.02)],T,(sx+.02,.1,z),n=24)
    group(lambda:armchair(M(c['arm'],sk),wood if n!=5 else met),(1.55,.35,.0),-.95)
    pillow((1.6,.38,.72),.34,M(c['acc'][3],'fabric'),-.3,-.95)
    group(lambda:shelf(1.25,1.95 if n!=2 else 1.55,wood,c['acc'],back=None,seed=n+2),(x0+.18,-1.15,0),pi/2)
    if n==5: group(lambda:lamp_arc(met,M('#1c1a1a',metal=1,rough=.3),e=2.4),(-2.35,1.55,0),-.35)
    else: group(lambda:lamp_floor(met,M(c['cur'] if n!=4 else '#ffd35c',alpha=1),e=.7 if n!=6 else 1.2),(.68,1.72,0) if n!=4 else (.7,1.75,0))
    group(lambda:plant(M(c['acc'][2] if n!=5 else '#c9973f'),g1,g2,1.35),(2.25,1.55,0)); group(lambda:plant(M(c['acc'][0]),g1,g2,.6,'snake',4),(-2.3,1.75,0)) if n!=5 else None
    ys=yb-.02
    for i,(x,z,w,h) in enumerate(((-1.55,1.62,.6,.8),(-.82,1.78,.5,.5),(-.28,1.55,.42,.6))): frame((x,ys,z),w,h,wood if n!=5 else met,M(c['acc'][3]),c['acc'][i:]+c['acc'][:i],i)
    pendant((sx+.2,.2,2.0 if n not in(3,5) else 1.95),M(c['acc'][1] if n not in(3,5) else c['metal'],metal=n in(3,5),rough=.3),met,e=.6 if n!=5 else 2,r=.27,top=2.7 if open_ else 2.85)
    # levá zeď: polička se zelení + obraz
    if lw: vase((x0+.02+.03,lw[0]+.35,lw[2]-.0),M(c['acc'][1]),.6,M(c['acc'][2]),g2)
    if n in(1,2,4,6):
        casual=('tee',[c['acc'][1],c['acc'][0],c['acc'][3],0,'#ffffff'],'wave',dict(girl=dict(HER),hair=('long',.3,dict(wave=.016)))); group(lambda:person(n,casual),(-1.25,-.95,.02),.35)
    if n==1:
        box((0,0,-.3),(60,60,.2),M('#93c46e',rough=.95),0,noink=True)
        for i,(x,y,s) in enumerate(((3.9,3.4,1.5),(-4.2,3.6,1.7),(1.2,4.6,1.7),(-1.5,4.9,1.4),(-4.6,.2,1.3))): tree((x,y,-.2),s,[M('#7fb061'),M('#94c274')],M('#7a5236'),i)
        for i in range(5): box((3.4+.5*(i%2)*.2,-1.6+i*.75,-.18),(.6,.5,.05),M('#d9cdb8'),.03)
        for i in range(12): squish((3.0+.1*(i%3),-1.9+i*.36,-.12),(.3,.3,.3),M(['#7fb061','#e8748a','#94c274','#f2b84b'][i%4]),1)
        world('#bfe3f5',.75); sun((46,16,28),3.6,3,'#ffe6bd'); area((3,-4,5),(0,0,.5),150,3); cam((4.75,-7.1,5.1),(.12,.0,.42),40)
    elif n==2:
        box((0,0,-.4),(60,60,.2),M('#d7efe9'),0,noink=True); world('#ffe9e6',.5); sun((42,18,30),2.5,8,'#ffe9d2'); area((4,-5,6),(0,0,.5),200,4,'#ffe6ee'); cam((9,-9,8.1),(.15,.12,.30),50,ortho=9.3)
    elif n==4:
        box((0,0,-.4),(60,60,.2),M('#8b6fe0'),0,noink=True); world('#ffffff',.5); sun((44,18,32),3.0,.5,'#fff3d8'); cam((5.0,-6.8,4.7),(.1,.0,.42),40)
    elif n==6:
        box((0,0,-.4),(60,60,.2),M('#f0b878'),0,noink=True); world('#ffe9c8',.6); sun((50,22,34),3.6,4,'#ffd9a0'); area((3,-5,4),(0,0,.5),140,3); cam((5.6,-7.4,5.2),(.1,-.05,.36),47,fstop=.35,focus=(-.1,.6,.6))
    elif n==3:
        box((.6,0,H+.03),(W+2,D+8,.06),M('#f7f5f0'),0); box((0,9,1),(30,.1,14),M('#d9ebf5',emit=1.6),0); box((-12,0,1),(.1,30,14),M('#d9ebf5',emit=1.6),0); box((0,0,-.15),(60,60,.1),M('#8d9f70'),0)
        for i,(x,y) in enumerate(((.4,5.2),(2.6,5.6),(3.6,4.8),(-4.9,.3),(-5.2,-1.2))): tree((x,y,-.5),1.6,[M('#7f9f5a'),M('#9ab872')],M('#6b4a30'),i)
        world('#eef4fa',.5); sun((52,4,146),6,1.2,'#ffdfb0'); area((1.45,2.0,1.3),(0,-1,.6),75,1.7,'#f2f7ff'); area((-2.6,-.1,1.6),(0,0,.6),50,1.2,'#f2f7ff'); area((1.5,-3.6,2.3),(-.5,1,.8),70,2.4,'#fff1e0'); cam((2.35,-3.7,1.5),(-.55,1.0,.80),25)
    else:
        box((.6,0,H+.13),(W+2,D+8,.06),M('#1a2a2a'),0)
        rnd=random.Random(9); box((0,16,2),(60,.1,30),M('#22264a',emit=.35),0)
        for i in range(26): x=-8+i*.8; h=rnd.uniform(1,4.6); y=rnd.uniform(9,14); box((x,y,h/2-1.5),(.9,.8,h+3),M('#141830',rough=.8),0); [box((x+rnd.uniform(-.35,.35),y-.42,rnd.uniform(-.5,h-.2)),(.09,.02,.13),M(rnd.choice(['#ffcf7a','#ffb060','#ffe6b0','#ff8f9a']),emit=6),0) for k in range(9)]
        world('#5a4a50',.6); area((-.3,.2,2.6),(-.3,.3,0),90,2.6,'#ffc48a'); area((-1,-2,2.4),(-2.7,-1,1.2),45,1.2,'#ffc48a'); area((1.2,2.0,1.6),(0,-1,.6),50,2,'#8f9ae8'); area((1.8,-3.8,2.4),(-.5,1,.8),45,2,'#ffc890'); point((-1.8,-1.0,1.4),14,.2,'#ffb870'); point((2.2,1.2,.5),8,.2,'#ff9a60'); cam((2.35,-3.7,1.45),(-.45,1.0,.80),25,fstop=4,focus=(-.5,1.2,.7))

SOF=['mid','round','tuft','corner']
def scene_t(n,k):
    c=C[n]; i=int(k[1:]); before=0
    if k[0]=='s':
        cols=[c['sofa'][1],c['acc'][0],c['acc'][1],c['acc'][4]]; kinds=[c['sofa'][0]]+[x for x in SOF if x!=c['sofa'][0]]
        sofa(kinds[i],M(cols[i],'velvet' if n==5 else 'fabric'),M(c['lg'],'wood',.5),M(c['acc'][3],'fabric'),M(c['acc'][(i+1)%4],'fabric')); fit(list(bpy.context.scene.objects),(.45,-1,.42),1.2,asp=1.2); a=1.6
    else:
        g=Girl(pose='stand',**{**prop(n),'head':1}); 
        if i==4 and n==5: g.heels()
        g.solve(); q=c['you'][1]; ac=c['acc']; F='fabric'
        if i==0: j=M(q[1] if n in(1,3,4,6) else ac[0],F); g.top(j,1.75,-.03,'crew',.018,6,open_=.045,thick=.006,loose=.2); g.lapels(M([x*.8 for x in lin(q[1] if n in(1,3,4,6) else ac[0])],F))
        if i==1: g.top(M(ac[1],'knit'),1.92,.02,'turtle',.016,6,loose=.12)
        if i==2: m=M(ac[2] if n!=5 else '#0f7a5f','dots' if n!=5 else 'satin',col2='#fffaf0',scale=26); g.top(m,.35 if n!=5 else None,.12,'v',.009,3); g.skirt(m,z1=-.30 if n!=5 else -.6,flare=.17,pleats=12,amp=.09); g.belt(M(ac[3]),r=.011)
        if i==3: g.lower(M(ac[0] if n not in(4,) else '#3b57c4',F),wide=.05)
        if i==4: g.shoes(M(ac[2] if n!=5 else '#e8c46a',metal=n==5,rough=.3),M('#ffffff') if n!=5 else None,'low' if n in(1,2,3) else 'boot' if n!=5 else 'pump')
        if i==5: g.pose='bag'; squish((0,0,0),(.26,.1,.2),M(ac[4],rough=.4),.28); tube([(-.08,0,.09),(-.08,0,.24),(.08,0,.24),(.08,0,.09)],.008,G_('#d9b45a')); squish((0,-.05,.03),(.034,.014,.026),G_('#d9b45a'),.5)
        fit(list(bpy.context.scene.objects),(.25,-1,.12) if i<4 else (.6,-1,.5),1.12)
    world('#ffffff',.42 if n!=4 else .5); area((-2,-4,4),(0,0,.8),120 if n!=4 else 200,3); area((3,-2,2),(0,0,.8),35,2)
if __name__=='__main__':
    n=int(sys.argv[1]); what=sys.argv[2]; q=float(sys.argv[3]) if len(sys.argv)>3 else 1
    V={4:dict(view='Standard',look='None',exp=-.38)}.get(n,dict(look='AgX - Medium High Contrast' if n in(3,5) else 'AgX - High Contrast',exp={1:.25,2:.3,3:.3,4:0,5:.7,6:.15}[n]))
    if what=='thumbs':
        for k in (['s0','s1','s2','s3'] if len(sys.argv)>4 else ['s0','s1','s2','s3','o0','o1','o2','o3','o4','o5']):
            reset(C[n]['style'],.006 if k[0]=='s' else .004); scene_t(n,k); render(f'/home/claude/koncepty/out/{n}_{k}.png',400 if k[0]=='s' else 300,260 if k[0]=='s' else 300,24,True,**V)
    else:
        reset(C[n]['style'],{4:.008 if what=='home' else .0055}.get(n,.004)); S['gl']=n not in(5,3); globals()['scene_'+what](n)
        render(f'/home/claude/koncepty/out/{n}_{what}.png',int(1600*q),int(1000*q),int(64*q) if q>=1 else 24,**V)
