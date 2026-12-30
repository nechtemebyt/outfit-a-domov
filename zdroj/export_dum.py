from export import *
models={}
def new(): reset('soft'); S['exp']=True; lib._m.clear()
def it(k,fn,ao=.5,floor=True): 
    new(); fn(); models[k]=(grab(list(bpy.context.scene.objects),ao=ao,floor=floor),{}); print(k,sum(len(o['idx']) for o in models[k][0].values()),flush=True)
m,m2,m3,w='@main','@second','@accent','@wood'; F='fabric'
WD=lambda:M(w,'wood',.5)
for k in('mid','round','tuft','corner'): it('sofa_'+k,lambda:sofa(k,M(m,F),WD(),M(m2,F),M(m3,F),2.2))
it('chair_round',lambda:(armchair(M(m,F),WD()),pillow((0,.08,.66),.34,M(m2,F),-.35)))
def ch2(): legs(.78,.76,.18,WD(),.022); box((0,0,.29),(.76,.78,.2),M(m,F),.05); squish((0,-.05,.43),(.58,.66,.16),M(m,F),.25); box((0,.31,.62),(.76,.16,.62),M(m,F),.06); [box((s*.33,-.02,.46),(.12,.74,.30),M(m,F),.05) for s in(-1,1)]; pillow((0,.13,.66),.34,M(m2,F),-.3)
def ch3(): lathe([(.2,0),(.38,.05),(.46,.2),(.45,.36),(.38,.44),(.2,.46),(.01,.44)],M(m,'knit'),cap=False); squish((0,.22,.42),(.72,.46,.52),M(m,'knit'),.8,(-.25,0,0)); pillow((0,-.02,.53),.30,M(m2,F),-1.1)
it('chair_box',ch2); it('chair_bag',ch3)
def deco(z): vase((.13,.1,z),M(m2,rough=.3),.75,M(m3),M('#5f9a62')); t=books((-.16,-.05,z),[m3,m2],lay=True)
it('table_round',lambda:(table_round(WD(),WD(),.44,.38),deco(.38)))
def tb2(): cyl((0,0,0),.40,.05,M(m,rough=.35)); cyl((0,0,.05),.09,.27,M(m,rough=.35)); cyl((0,0,.32),.46,.05,M(m,rough=.35)); deco(.37)
def tb3(): box((0,0,.36),(.95,.55,.045),WD(),.02); box((0,0,.14),(.83,.44,.03),WD(),.01); legs(.95,.55,.35,WD(),.022,.07,.0); deco(.383)
it('table_drum',tb2); it('table_box',tb3)
it('rug_round',lambda:rug((2.7,2.7),M(m,F),M(m2,F),True)); it('rug_box',lambda:rug((2.9,2.0),M(m,F),M(m2,F)))
def rg3(): 
    for i in range(7): box((-1.23+i*.41,0,.009),(.412,1.95,.018),M(m if i%2 else m2,F),.004)
it('rug_stripe',rg3)
it('lamp_floor',lambda:lamp_floor(M(m2,metal=1,rough=.35),M(m),e=1)); it('lamp_arc',lambda:lamp_arc(M(m2,metal=1,rough=.35),M(m,rough=.4),e=1))
def lp3():
    for a in range(3): t=a*2.09; tube([(math.cos(t)*.26,math.sin(t)*.26,0),(math.cos(t)*.18,math.sin(t)*.18,.45),(math.cos(t)*.09,math.sin(t)*.09,.9),(0,0,1.28)],.014,WD())
    lathe([(.24,1.22),(.20,1.56)],M(m),cap=False); lathe([(.05,1.28),(.05,1.4)],M('#ffcf8a',emit=3))
it('lamp_tripod',lp3)
BC=['@b1','@b2','@b3','@b4']
it('shelf_tall',lambda:shelf(1.25,1.9,WD(),BC,seed=4),.35); it('shelf_low',lambda:(shelf(1.35,.86,M(m,rough=.5),BC,seed=6),vase((.35,-.02,.875),M('@b1'),.8,M('@b2'),M('#5f9a62')),books((-.3,-.02,.875),['@b3','@b2'])),.35)
def sh3():
    for i,z in enumerate((.95,1.35,1.75)): 
        box((0,.03,z),(1.2-.15*i,.24,.035),WD(),.01); rnd=random.Random(i); x=-.5+.07*i
        for q in range(7+i%2): bw=rnd.uniform(.028,.05); bh=rnd.uniform(.17,.25); box((x,.03,z+.018+bh/2),(bw-.002,.17,bh),M(BC[rnd.randrange(4)]),.004); x+=bw
        squish((.30-.05*i,.03,z+.09),(.14,.14,.14),M(BC[i]),1)
    box((0,0,.22),(1.2,.34,.40),M(m,rough=.5),.02); box((0,-.172,.22),(.008,.01,.36),WD(),0); [squish((s*.05,-.185,.24),(.025,.025,.025),WD(),1) for s in(-1,1)]
it('shelf_wall',sh3,.35)
g1,g2='#6fae72','#4f8f5a'
def pl(kind,h,seed): 
    plant(M(m,rough=.5),M(g1),M(g2),h,kind,seed)
    for o in bpy.context.scene.objects:
        for d in o.modifiers:
            if d.type=='SUBSURF': d.levels=d.render_levels=1
it('plant_monstera',lambda:pl('monstera',1.35,2),.3); it('plant_snake',lambda:pl('snake',1.05,4),.3); it('plant_palm',lambda:pl('palm',1.0,5),.3)
def pics(a):
    def f():
        for i,(x,z,W_,H_) in enumerate(a): frame((x,-.02,z),W_,H_,WD(),M(BC[(i+3)%4]),[BC[i%4],BC[(i+1)%4],BC[(i+2)%4]],i%3)
    return f
it('pics_three',pics([(-.62,0,.6,.8),(.08,.16,.5,.5),(.62,-.07,.42,.6)]),.12,False); it('pics_big',pics([(0,0,1.35,.85)]),.12,False); it('pics_grid',pics([(-.62,.24,.42,.42),(-.62,-.24,.42,.42),(-.12,0,.46,.90),(.38,.24,.42,.42),(.38,-.24,.42,.42)]),.12,False)
it('pend_dome',lambda:pendant((0,0,-.75),M(m,rough=.35),M('#6b5a50'),r=.29,top=0),.3,False)
def pd2(): tube([(0,0,-.5),(0,0,-.3),(0,0,-.1),(0,0,0)],.006,M('#6b5a50')); squish((0,0,-.72),(.52,.52,.46),M(m,emit=.35),1)
def pd3():
    tube([(0,0,-.45),(0,0,-.3),(0,0,-.1),(0,0,0)],.008,M(m2,metal=1,rough=.3))
    for i in range(5): a=i*1.2566; p=Vector((math.cos(a)*.34,math.sin(a)*.34,-.52)); tube([(0,0,-.42),p*.5+Vector((0,0,-.28)),p+Vector((0,0,-.03)),p],.008,M(m2,metal=1,rough=.3)); squish(p+Vector((0,0,.06)),(.13,.13,.13),M(m,emit=.5),1)
it('pend_ball',pd2,.3,False); it('pend_flower',pd3,.3,False)
def curt():
    for s in(-1,1): curtain(s*1.13,0,.03,2.5,.46,M(m,F),n=6)
    between((-1.42,0,2.52),(1.42,0,2.52),.014,M(m2,metal=1,rough=.35)); [squish((s*1.43,0,2.52),(.05,.05,.05),M(m2,metal=1,rough=.35),1) for s in(-1,1)]
it('curtain_long',curt,.2,False)
def cur2(): lathe; box((0,.02,2.5),(2.15,.08,.12),M(m2),.02); [box((0,.02,2.38-.13*i),(2.05,.05+.02*(i%2),.135),M(m,F),.02) for i in range(4)]
def cur3(): curt(); v=box((0,-.02,2.47),(2.75,.12,.26),M(m2,F),.04)
it('curtain_roman',cur2,.2,False); it('curtain_valance',cur3,.2,False)
# ložnice
def bed(kind):
    def f():
        W_,L_=1.65,2.05
        if kind=='wood': legs(W_,L_,.2,WD(),.035,.08,0); box((0,0,.25),(W_,L_,.14),WD(),.03); box((0,L_/2,.6),(W_+.04,.07,.85),WD(),.03)
        if kind=='soft': box((0,0,.22),(W_+.06,L_+.04,.32),M(m,F),.07); box((0,L_/2+.02,.66),(W_+.14,.16,1.0),M(m,F),.07); [squish((x,L_/2-.075,z),(.03,.02,.03),M(m2),1) for x in(-.6,-.3,0,.3,.6) for z in(.75,.98)]
        if kind=='canopy':
            box((0,0,.24),(W_,L_,.14),M(w,rough=.5),.03); 
            for sx in(-1,1):
                for sy in(-1,1): between((sx*W_/2,sy*L_/2,0),(sx*W_/2,sy*L_/2,2.0),.025,M(w,rough=.5)); squish((sx*W_/2,sy*L_/2,2.03),(.08,.08,.08),M(w,rough=.5),1)
                between((sx*W_/2,-L_/2,1.97),(sx*W_/2,L_/2,1.97),.018,M(w,rough=.5)); between((-W_/2,sx*L_/2,1.97),(W_/2,sx*L_/2,1.97),.018,M(w,rough=.5)); curtain(sx*(W_/2-.17),L_/2,.05,1.97,.34,M(m3,F),n=5)
            squish((0,L_/2,.66),(W_,.09,.8),M(m,F),.3)
        squish((0,-.0,.42),(W_-.05,L_-.06,.26),M('#fffaf3',F),.16); squish((0,-.32,.52),(W_+.10,L_-.62,.16),M(m,F),.18); squish((0,.40,.575),(W_+.08,.34,.12),M('#fffaf3',F),.25)
        for s in(-1,1): squish((s*.39,.74,.63),(.62,.40,.20),M('#fffaf3',F),.5,(.30,0,0))
        squish((-.02,.50,.70),(.40,.20,.32),M(m2,F),.55,(-.42,0,.1)); squish((0,-.62,.565),(W_+.14,.52,.13),M(m2,'knit'),.2)
    return f
it('bed_wood',bed('wood')); it('bed_soft',bed('soft')); it('bed_canopy',bed('canopy'))
def tl(z): lathe([(.07,0),(.08,.03),(.05,.10),(.02,.16),(.015,.2)],M(m2,rough=.4),(0,0,z)); lathe([(.14,.18),(.09,.34)],M('#fff1d6',emit=.6),(0,0,z),cap=False)
it('night_box',lambda:(legs(.48,.40,.16,WD(),.018),box((0,0,.33),(.48,.40,.34),M(m,rough=.5),.02),box((0,-.205,.41),(.42,.02,.13),WD(),.006),box((0,-.205,.25),(.42,.02,.13),WD(),.006),tl(.5))); it('night_round',lambda:(cyl((0,0,.46),.25,.03,WD()),legs(.4,.4,.46,WD(),.014,.05,.03),cyl((0,0,.2),.19,.02,WD()),tl(.49))); it('night_stool',lambda:(squish((0,0,.23),(.46,.46,.46),M(m,F),.5),cyl((0,0,.46),.22,.02,WD()),tl(.48)))
def ward(k):
    def f():
        box((0,0,1.02),(1.35,.56,1.92),M(m,rough=.55),.025); box((0,0,.04),(1.27,.5,.08),WD(),.005)
        for s in(-1,1): box((s*.335,-.287,1.04),(.645,.02,1.80),M(m2 if k else m,rough=.55),.01); tube([(s*.05,-.31,.95),(s*.05,-.33,1.0),(s*.05,-.33,1.12),(s*.05,-.31,1.17)],.008,M(w,rough=.4))
        if k==1: [box((s*.335,-.30,1.45),(.50,.012,.80),M('#dfeaf0',metal=1,rough=.08),.004) for s in(-1,1)]
        if k==0: [box((s*.335,-.299,z),(.50,.01,h),M(m2,rough=.55),.01) for s in(-1,1) for z,h in((1.5,.68),(.62,.76))]
    return f
def wopen():
    m_=WD(); [box((s*.66,0,.95),(.04,.5,1.9),m_,.006) for s in(-1,1)]; box((0,0,1.89),(1.36,.5,.04),m_,.006); box((0,0,.32),(1.3,.5,.04),m_,.006); box((0,0,.04),(1.3,.5,.05),m_,.006); between((-.64,0,1.72),(.64,0,1.72),.014,M('#d9b45a',metal=1,rough=.3))
    for i in range(9):
        x=-.5+i*.125; L=[.85,.6,1.0,.7][i%4]; v=[];f=[]
        for (ww,z,d) in [(.05,0,.012),(.19,-.05,.03),(.2,-.12,.035),(.16,-.3,.03),(.19,-L*.8,.035),(.2,-L,.036)]: v+=[(x+d*math.cos(a),ww*math.sin(a),1.62+z) for a in[2*math.pi*j/12 for j in range(12)]]
        for r in range(5):
            for j in range(12): f.append((r*12+j,r*12+(j+1)%12,r*12+12+(j+1)%12,r*12+12+j))
        mesh(v,f,M(BC[i%4],F)); tube([(x,0,1.72),(x,0,1.69),(x,0,1.66),(x,0,1.62)],.004,M('#d9b45a',metal=1,rough=.3))
    for i in range(3): squish((-.4+i*.4,0,.44),(.30,.36,.18),M(BC[(i+1)%4]),.3)
it('ward_panel',ward(0)); it('ward_mirror',ward(1)); it('ward_open',wopen,.35)
def van(k):
    def f():
        legs(1.05,.44,.72,WD(),.02,.06,.02); box((0,0,.68),(1.05,.44,.13),M(m,rough=.5),.025); box((0,-.225,.68),(.4,.012,.09),M(m2,rough=.5),.006); squish((0,-.24,.68),(.03,.02,.03),M('#d9b45a',metal=1,rough=.3),1)
        mr=M('#dfeaf0',metal=1,rough=.06)
        if k==0: o=cyl((0,.17,1.2),.36,.03,M(w,rough=.4)); o.rotation_euler.x=math.pi/2; o=cyl((0,.145,1.2),.32,.012,mr); o.rotation_euler.x=math.pi/2
        if k==1:
            box((0,.17,1.17),(.86,.04,.78),M(m2,rough=.5),.03); box((0,.145,1.17),(.70,.012,.62),mr,.0); [squish((sx*.39,.135,z),(.055,.04,.055),M('#fff0cc',emit=1.6),1) for sx in(-1,1) for z in(.9,1.08,1.26,1.44)]
        if k==2:
            squish((0,.17,1.2),(.72,.05,.95),M(w,rough=.4),.8); squish((0,.150,1.2),(.62,.03,.85),mr,.8)
        vase((-.38,.05,.745),M(m2,rough=.3),.55,M(m3),M('#5f9a62')); [cyl((.24+.09*i,.03*(i%2),.745),.025,.07+.03*i,M([m3,m2,'#d9b45a'][i],rough=.3)) for i in range(3)]
        squish((0,-.55,.44),(.44,.44,.14),M(m3,F),.5); legs(.42,.42,.40,WD(),.014,.05,.03) 
        for o in list(bpy.context.scene.objects)[-4:]: o.location.y-=.55
    return f
for i,k in enumerate(('round','lights','oval')): it('van_'+k,van(i))
# místnost ------------------------------------------------------------------
W_,D_,H_=5.4,4.3,2.7; x0=-W_/2; yb=D_/2
def shell():
    bw=(1.45,1.9,.1,2.35); lw=(-.1,1.3,.85,2.3); T=M('#fffaf5',rough=.5)
    wall('x',yb,W_+.12,H_,M('@wall',rough=.9),bw,x0=x0-.12); wall('y',x0,D_,H_,M('@wall2',rough=.9),lw,x0=-yb); wall('y',x0,4,H_,M('@wall2',rough=.9),None,x0=-yb-4); box((W_/2+.06,-1,H_/2),(.12,D_+6,H_),M('@wall',rough=.9),0)
    box((0,-1.95,-.03),(W_,D_+4,.06),M('@floor','planks',.45),0); box((0,-2,H_+.03),(W_+.3,D_+4.2,.06),M('#fffaf5',rough=.9),0)
    window('x',yb,*bw,T,cols=2,rows=1); window('y',x0,*lw,T)
    box(((x0+.5)/2,yb-.015,.07),(.5-x0,.03,.14),T,.004); box(((2.4+2.7)/2,yb-.015,.07),(.3,.03,.14),T,.004); box((x0+.015,-2,.07),(.03,D_+4,.14),T,.004); box((W_/2-.015,-2,.07),(.03,D_+4,.14),T,.004)
def jemne(L=.32):
    for o in list(bpy.context.scene.objects):
        if o.type!='MESH' or max(o.dimensions)<1.2: continue
        for d in list(o.modifiers): o.modifiers.remove(d)
        bm=bmesh.new(); bm.from_mesh(o.data)
        for _ in range(6):
            e=[x for x in bm.edges if x.calc_length()>L]
            if not e: break
            bmesh.ops.subdivide_edges(bm,edges=e,cuts=1,use_grid_fill=True)
        bm.to_mesh(o.data); bm.free()
        for p in o.data.polygons: p.use_smooth=False
new(); shell(); bpy.context.view_layer.update(); jemne(); models['shell']=(grab(list(bpy.context.scene.objects),ao=.55),{})
def tr(s):
    def f(): tree((0,0,0),1.0,[M('#8cc48a'),M('#a5d39c'),M('#79b67d')],M('#9a7250'),s)
    return f
it('tree0',tr(0),.4,False); it('tree1',tr(3),.4,False)
def crate():
    for i,(x,y,z,s,r) in enumerate(((0,0,0,.5,.2),(.5,.12,0,.4,-.3),(.06,.02,.5,.36,.5))): box((x,y,z+s/2),(s,s*.85,s),M('#d2a878' if i%2 else '#c79a68',rough=.9),.008,r); box((x,y,z+s+.001),(s*.2,s*.85,.004),M('#efe0c4'),0,r)
it('crate',crate)
# scéna přehlídky a šatny
def stage():
    for r,q in((2.6,'#ffd9b0'),(2.1,'#fff0dc'),(1.6,'#bfe3dc')): tube([(r*math.cos(a),-.12*(2.6-r)*2+.2,1.0+r*math.sin(a)) for a in[math.pi*k/22 for k in range(-6,29)]],.23,M(q,rough=.6))
    for (x,y,z,s) in((-3.6,-.6,2.7,1),(3.7,-.4,2.4,1.2),(-3.0,-.2,.5,1.1),(3.1,-1,.4,1)):
        for k in range(4): squish((x+(k-1.5)*.36*s,y,z+(.12 if k in(1,2) else 0)),(.62*s,.5*s,.52*s),M('#ffffff',rough=.8),1)
it('stage',stage,.4,False)
def ball(): squish((0,0,0),(.36,.36,.43),M(m,rough=.25),1); tube([(0,0,-.2),(.03,0,-.5),(-.03,0,-.8),(0,0,-1.1)],.004,M('#ffffff'))
it('balloon',ball,.2,False)
def pod(): cyl((0,0,0),.46,1.0,M('#fffaf5',rough=.35),n=48)
def ring(): cyl((0,0,0),.475,.05,M(m,rough=.35),n=48)
it('podium',pod,.2,False); it('ring',ring,.05,False)
def dress():
    T=M('#fffaf5',rough=.5); box((1.0,1.985,.09),(12,.03,.18),T,.004); box((1.0,1.985,.62),(12,.03,.9),M('#d5e8e0',rough=.9),.004); box((1.0,1.97,1.09),(12,.05,.05),T,.006); box((1,2.05,1.7),(12,.1,3.6),M('#fbe6ea',rough=.9),0); box((1,-1.5,-.03),(12,8,.06),M('#f3d6c6','planks',.5),0)
    cyl((0,0,0),.72,.10,T); cyl((0,0,.1),.64,.03,M('#ffc7a8',F))
    group(lambda:(box((0,0,1.02),(.86,.05,2.0),M('#f2c27a',rough=.4),.06),box((0,-.03,1.02),(.76,.02,1.9),M('#e4eef0',metal=1,rough=.12),.004)),(-1.25,1.55,0),.22)
    met=M('#f2c27a',rough=.4)
    def rack():
        for s in(-1,1): between((s*.75,0,0),(s*.75,0,1.6),.016,met); between((s*.75,-.22,.02),(s*.75,.22,.02),.016,met)
        between((-.75,0,1.6),(.75,0,1.6),.016,met); between((-.75,0,.2),(.75,0,.2),.012,met); cs=['#8fd0c4','#ffd27a','#f59bb0','#b9a5e8','#fff6ea']
        for i in range(11):
            x=-.62+i*.124; L=[.62,.85,.7,.5][i%4]; v=[];f=[]
            for (ww,z,d) in [(.05,0,.012),(.2,-.05,.03),(.215,-.12,.035),(.17,-.3,.03),(.2,-L*.8,.035),(.21,-L,.036)]: v+=[(x+d*math.cos(a),ww*math.sin(a),1.5+z) for a in[2*math.pi*j/14 for j in range(14)]]
            for r in range(5):
                for j in range(14): f.append((r*14+j,r*14+(j+1)%14,r*14+14+(j+1)%14,r*14+14+j))
            mesh(v,f,M(cs[i%5],F))
    group(rack,(1.75,1.45,0)); 
    for i,(x,z) in enumerate(((.35,1.95),(1.05,2.05))): frame((x,1.96,z),.52,.66,met,M('#b9a5e8'),['#8fd0c4','#ffd27a','#f59bb0'][i:]+['#8fd0c4'],i)
    group(lambda:(squish((0,0,.24),(.62,.62,.42),M('#8fd0c4',F),.45),books((0,0,.45),['#8fd0c4','#ffd27a'])),(1.0,.55,0)); group(lambda:plant(M('#f59bb0'),M(g1),M(g2),1.15),(3.05,1.1,0))
    group(lambda:plant(M('#ffd27a'),M(g1),M(g2),.8,'snake'),(-2.3,1.3,0))
it('dressroom',lambda:(dress(),bpy.context.view_layer.update(),jemne(.4)),.5,False)
pack(models,'dum')
