from export import *
import random as R_
F='fabric'; Z='@zem'
def new(): reset('soft'); S['exp']=True; lib._m.clear()
E_=lambda c,e:M(c,emit=e)
def ground(k='planks',w=30,d=26,y=-1): box((0,-y*0-1+0,-.05),(w,d,.1),M(Z,'planks',.6),0)
def path(k,w,l,y,z=.012,mat=None): box((0,y,z/2),(w,l,z),mat or M(k,'planks',.5),.004)
def tree2(x,y,s,cs,seed=0,tr='#8a6246',z=0): tree((x,y,z),s,[M(c) for c in cs],M(tr),seed)
def bush(x,y,s,cs):
    for k in range(4): squish((x+(k-1.5)*.32*s,y+.08*(k%2),.18*s),(.55*s,.5*s,.46*s),M(cs[k%len(cs)]),.92,n=16)
def flowers(area_,n,cs,seed=1,h=.10):
    r=R_.Random(seed)
    for i in range(n):
        x,y=r.uniform(*area_[0]),r.uniform(*area_[1]); hh=h*r.uniform(.7,1.4); c=cs[i%len(cs)]; tube([(x,y,0),(x,y,hh*.4),(x,y,hh*.8),(x,y,hh)],.005,M('#6fae72'),res=1)
        for k in range(5): a=k*1.2566; squish((x+.022*math.cos(a),y+.022*math.sin(a),hh),(.032,.032,.018),M(c),1,n=8)
        squish((x,y,hh+.006),(.022,.022,.018),M('#ffd27a'),1,n=8)
def lights(p,q,n,c=('#ffe2a0',),sag=.5,r=.026,e=2.2):
    p,q=Vector(p),Vector(q); L=[p.lerp(q,t)-Vector((0,0,sag*4*t*(1-t))) for t in np.linspace(0,1,n+2)]; tube(L,.006,M('#5a4a44'),res=2)
    for i,x in enumerate(L[1:-1]): squish(x-Vector((0,0,.035)),(r*2,r*2,r*2.5),E_(c[i%len(c)],e),1,n=8)
def bunting(p,q,n,cs,sag=.4):
    p,q=Vector(p),Vector(q); L=[p.lerp(q,t)-Vector((0,0,sag*4*t*(1-t))) for t in np.linspace(0,1,n+1)]; tube(L,.006,M('#fffaf5'),res=2)
    for i in range(n): a,b=L[i].lerp(L[i+1],.1),L[i].lerp(L[i+1],.9); c=(a+b)/2-Vector((0,0,.22)); mesh([a,b,c,a+Vector((0,.008,0)),b+Vector((0,.008,0)),c+Vector((0,.008,0))],[(0,1,2),(5,4,3)],M(cs[i%len(cs)]),False)
def lamp(x,y,h=2.6,c='#ffe2a0',m_='#3f3a42',e=2.):
    cyl((x,y,0),.09,.12,M(m_)); cyl((x,y,.1),.035,h-.3,M(m_)); lathe([(.05,h-.22),(.12,h-.12),(.13,h+.10),(.10,h+.12)],E_(c,e),(x,y,0),20); lathe([(.16,h+.12),(.10,h+.20),(.01,h+.26)],M(m_),(x,y,0),20)
def bench(x,y,rz=0,c='#b98a5e'):
    def f(): [box((0,-.12+.11*i,.42),(1.3,.09,.03),M(c,'wood'),.008) for i in range(3)]; [box((0,.18,.55+.12*i),(1.3,.03,.09),M(c,'wood'),.008) for i in range(3)]; [box((s*.55,0,.21),(.05,.36,.42),M('#4a444c'),.008) for s in(-1,1)]; [box((s*.55,.17,.6),(.05,.04,.5),M('#4a444c'),.008) for s in(-1,1)]
    group(f,(x,y,0),rz)
def win(x,y,z,w,h,fr='#fffaf5',gl='#bfe0ea',cols=2,rows=2,lit=0):
    box((x,y,z),(w+.12,.10,h+.12),M(fr),.012); box((x,y-.045,z),(w,.04,h),E_(gl,lit) if lit else M(gl,rough=.08),0)
    for i in range(1,cols): box((x-w/2+w*i/cols,y-.07,z),(.035,.03,h),M(fr),0)
    for i in range(1,rows): box((x,y-.07,z-h/2+h*i/rows),(w,.03,.035),M(fr),0)
    box((x,y-.10,z-h/2-.09),(w+.26,.18,.06),M(fr),.01)
def pot(x,y,s=1,c='#e58a6a',k='monstera',seed=2): group(lambda:pl_(c,1.1,k,seed),(x,y,0),0,s)
def pl_(c,h,k,seed):
    plant(M(c),M('#6fae72'),M('#4f8f5a'),h,k,seed)
    for o in bpy.context.scene.objects:
        for d in o.modifiers:
            if d.type=='SUBSURF': d.levels=d.render_levels=1
def chair(x,y,rz,c='#fffaf5',seat='#f59bb0',b=True):
    def f(): 
        [between((a*.18,q*.18,0),(a*.17,q*.17,.44),.014,M(c)) for a in(-1,1) for q in(-1,1)]; squish((0,0,.46),(.42,.42,.07),M(seat,F),.4,n=16); [between((a*.17,.17,.44),(a*.17,.20,.92),.014,M(c)) for a in(-1,1)]; tube([(-.17,.20,.90),(-.08,.22,.97),(.08,.22,.97),(.17,.20,.90)],.016,M(c)); box((0,.20,.72),(.32,.015,.10),M(c),.006)
    group(f,(x,y,0),rz)
def cafe(x,y,c='#8fd0c4'):
    cyl((x,y,0),.20,.03,M('#4a444c')); cyl((x,y,.02),.025,.70,M('#4a444c')); cyl((x,y,.70),.36,.035,M('#fffaf5',rough=.3)); squish((x+.1,y,.775),(.08,.08,.08),M(c),.8,n=12); squish((x-.1,y-.06,.765),(.13,.13,.05),M('#e8b07a'),1,n=12); vase((x,y+.1,.735),M('#f59bb0'),.42,M('#ffd27a'),M('#6fae72'))
def speaker(x,y,s=1,z=0): box((x,y,z+.55*s),(.62*s,.5*s,1.1*s),M('#26232c',rough=.5),.03); [cyl((x,y-.24*s,z+q*s),r*s,.03,M('#4a4654',rough=.4)).__setattr__('rotation_euler',(math.pi/2,0,0)) for q,r in((.36,.22),(.82,.13))]; [cyl((x,y-.265*s,z+q*s),r*s,.02,M('#17151b')).__setattr__('rotation_euler',(math.pi/2,0,0)) for q,r in((.36,.10),(.82,.06))]
def truss(p,q,c='#b9bcc8'):
    p,q=Vector(p),Vector(q); d=(q-p); n=max(3,int(d.length/.35)); u=d.normalized(); a=u.orthogonal().normalized()*.11; b=u.cross(a).normalized()*.11; C=[a+b,a-b,-a-b,-a+b]
    for c_ in C: between(p+c_,q+c_,.016,M(c,metal=1,rough=.35))
    for i in range(n): t0,t1=i/n,(i+1)/n; [between(p+d*t0+C[k],p+d*t1+C[(k+1)%4],.008,M(c,metal=1,rough=.35)) for k in range(4)]
def spotl(x,y,z,c): lathe([(.05,.12),(.09,.08),(.10,-.08),(.095,-.08)],M('#26232c'),(x,y,z),16); cyl((x,y,z-.075),.085,.01,E_(c,2.2),n=16)
def skyl(y,h0,h1,cs,lit,seed=1,w=26,n=26,zz=0,e=1.6):
    r=R_.Random(seed)
    for i in range(n):
        x=-w/2+w*i/n; h=r.uniform(h0,h1); q=w/n*r.uniform(.8,1.1); box((x,y+r.uniform(0,2),zz+h/2),(q,.8,h),M(cs[i%len(cs)]),0)
        if lit:
            for k in range(int(h*2.2)): box((x+r.uniform(-.35,.35)*q,y-.44+0,zz+r.uniform(.3,h-.2)),(.11,.02,.15),E_(r.choice(lit),e),0)
def curtain2(x,y,z0,z1,w,c,k='velvet',n=5): curtain(x,y,z0,z1,w,M(c,k),n)
def chandelier(x,y,z,s=1,c='#e3bb63',n=8):
    g_=M(c,metal=1,rough=.25); tube([(x,y,z+.9*s),(x,y,z+.6*s),(x,y,z+.4*s),(x,y,z+.2*s)],.012*s,g_); squish((x,y,z+.12*s),(.18*s,.18*s,.26*s),g_,1,n=14)
    for R,zz,m in((.55,0,n),(.30,.24,n//2)):
        for i in range(m):
            a=2*math.pi*i/m; p=Vector((x+R*s*math.cos(a),y+R*s*math.sin(a),z+zz*s)); tube([(x,y,z+(zz+.10)*s),Vector((x,y,z+(zz-.08)*s)).lerp(p,.5),p-Vector((0,0,.06*s)),p],.012*s,g_); cyl(tuple(p),.035*s,.02*s,g_,n=10); squish(p+Vector((0,0,.07*s)),(.045*s,.045*s,.10*s),E_('#fff0c8',2.4),1,n=8); squish(p-Vector((0,0,.08*s)),(.028*s,.028*s,.07*s),M('#eaf4fa',metal=1,rough=.06),1,n=8)
def balloons(x,y,z,cs,n=7,s=1,seed=1):
    r=R_.Random(seed)
    for i in range(n): squish((x+r.uniform(-.32,.32)*s,y+r.uniform(-.15,.15)*s,z+r.uniform(-.35,.35)*s),(.30*s,.30*s,.36*s),M(cs[i%len(cs)],rough=.14),1,n=16)
def rose(x,y,z,s,c): 
    for k in range(5): a=k*1.2566; squish((x+.35*s*math.cos(a),y-.15*s,z+.35*s*math.sin(a)),(s*.62,s*.5,s*.62),M(c),1,n=8)
    squish((x,y-.35*s,z),(s*.6,s*.5,s*.6),M(c),1,n=8)
MI={}
def skola():
    ground(); path('@cesta',2.6,9,-1.2,.01)
    box((0,5.0,2.6),(12,.5,5.2),M('@zed','planks',.9),0); box((0,4.9,5.25),(12.4,.8,.22),M('#fffaf5'),.03); box((0,4.72,.35),(12,.1,.7),M('#e9dccb'),.01)
    for i,x in enumerate((-4.6,-3.1,-1.95,1.95,3.1,4.6)): win(x,4.7,1.75,.85,1.35,cols=2,rows=3); win(x,4.7,3.75,.85,1.25,cols=2,rows=2)
    win(0,4.7,3.85,1.6,1.3,cols=4,rows=2); box((0,4.55,1.25),(2.3,.4,2.5),M('#fffaf5'),.02); [box((s*.42,4.33,1.08),(.80,.05,2.1),M('#8a5a3c','wood'),.01) for s in(-1,1)]; [box((s*.42,4.29,1.45),(.5,.03,.9),M('#bfe0ea',rough=.08),0) for s in(-1,1)]
    [lathe([(.17,0),(.17,.08),(.13,.12),(.12,2.45),(.16,2.5),(.17,2.58)],M('#fffaf5'),(s*1.35,3.75,.30),24) for s in(-1,1)]; box((0,4.0,2.98),(3.4,1.2,.20),M('#fffaf5'),.02); mesh([(-1.8,3.42,3.08),(1.8,3.42,3.08),(0,3.42,3.75),(-1.8,4.6,3.08),(1.8,4.6,3.08),(0,4.6,3.75)],[(0,1,2),(1,4,5,2),(0,2,5,3)],M('#fffaf5'),False); cyl((0,3.40,3.34),.16,.03,M('#ffd27a')).rotation_euler.x=math.pi/2
    [box((0,3.55-.22*i,.27-.09*i),(3.6+.2*i,1.2,.09),M('#e9dccb'),.008) for i in range(3)]
    for x,s,q in((-3.3,1.55,0),(3.5,1.6,3),(-5.4,1.7,1),(5.6,1.7,2)): tree2(x,2.6,s,('#7fb868','#98cc7e','#6aa65c'),q)
    for s in(-1,1): bush(s*2.35,3.7,.9,('#6fae5e','#86c06f')); bush(s*4.4,3.6,1.1,('#6fae5e','#86c06f')); bench(s*3.0,1.4,-s*.5); lamp(s*2.15,2.7)
    bunting((-2.15,2.7,2.5),(2.15,2.7,2.5),14,('#c43a66','#ffd27a','#4f7fc0','#fffaf5'),.35); flowers(((-3.4,-1.8),(2.9,3.4)),16,('#f59bb0','#fffaf5','#ffd27a')); flowers(((1.8,3.4),(2.9,3.4)),16,('#f59bb0','#fffaf5','#ffd27a'),3)
    group(lambda:([box((.0,.0,.03+i*.06),(.34,.25,.055),M(c),.006,.1*i) for i,c in enumerate(('#c43a66','#ffd27a','#4f7fc0'))],squish((0,0,.245),(.12,.12,.12),M('#e0555a',rough=.25),1)),(-2.3,.6,0))
MI['skola']=skola
def maturita():
    ground(); W='#f7e6dc'; box((0,5,3),(13,.3,6),M('@zed','planks',.9),0); g_=M('#e3bb63',metal=1,rough=.3)
    for i,x in enumerate((-4.6,-2.3,0,2.3,4.6)):
        lathe([(.20,0),(.20,.12),(.15,.18),(.14,3.4),(.20,3.55),(.22,3.7)],M('#fffaf5',rough=.35),(x+1.15,4.65,0),24); 
        if x: box((x,4.80,1.75),(1.35,.06,2.6),M('#2b3566',rough=.12),0); tube([(x-.70,4.74,3.05),(x-.5,4.74,3.45),(x,4.74,3.65),(x+.5,4.74,3.45),(x+.70,4.74,3.05)],.05,g_); [curtain2(x+s*.55,4.66,.02,3.35,.34,'@latka',n=3) for s in(-1,1)]
    box((0,4.6,3.95),(13,.5,.35),M('#fffaf5'),.03); box((0,4.45,3.80),(13,.1,.06),g_,0); [curtain2(x,3.9,0,3.7,.85,'@latka',n=5) for x in(-.9,0,.9)]
    # stříbrný nápis z balónků a oblouk
    for i in range(34): a=math.pi*i/33; r=1.75+.10*(i%2); squish((r*math.cos(a),3.3+.12*(i%3),.15+r*1.25*math.sin(a)),(.30+.08*(i%3),)*3,M(['#e3bb63','#fffaf5','#f3c9d2','#d9a441'][i%4],rough=.12,metal=.0),1,n=14)
    chandelier(-2.4,1.8,3.0,1.0); chandelier(2.4,1.8,3.0,1.0); chandelier(0,2.6,3.55,1.15)
    for s in(-1,1): balloons(s*3.1,2.4,1.9,('#e3bb63','#fffaf5','#f3c9d2'),7,1.1,s+3); tube([(s*3.1,2.4,1.5),(s*3.1,2.4,1),(s*3.1,2.4,.5),(s*3.1,2.4,0)],.006,M('#fffaf5')); lathe([(.24,0),(.18,.1),(.12,.8),(.22,.95),(.20,.96)],M('#fffaf5',rough=.3),(s*2.35,3.1,0),20); [rose(s*2.35+.16*math.cos(k),3.1+.12*math.sin(k),1.05+.08*(k%3),.16,['#f3a9ba','#fffaf5','#d4557a'][k%3]) for k in range(9)]
    lights((-6,3.6,4.0),(6,3.6,4.0),34,sag=.6); lights((-6,2.0,4.4),(6,2.0,4.4),34,sag=.8)
MI['maturita']=maturita
def vecirek():
    ground(); box((0,4.6,2.6),(13,.3,5.4),M('#2a1f45',rough=.6),0); cs=['#ff5fa2','#7a5cff','#35d0ff','#ffb03a','#ff5fa2','#5affc8']; r=R_.Random(2)
    for i in range(16):
        for j in range(6): box((-3.75+i*.5,4.40,.55+j*.5),(.44,.06,.44),E_(cs[int((i+j*1.5)//2)%6],r.choice((.25,.45,.8,1.3))),.03)
    box((0,3.4,.55),(2.3,.7,1.1),M('#fffaf5',rough=.3),.04); [box((-.95+i*.38,3.04,.55),(.30,.03,.85),E_(cs[i%6],.9),.02) for i in range(6)]; [cyl((s*.55,3.4,1.10),.24,.04,M('#26232c')) for s in(-1,1)]; [cyl((s*.55,3.4,1.14),.09,.01,E_('#ff5fa2',1)) for s in(-1,1)]; box((0,3.4,1.14),(.32,.4,.07),M('#4a4654'),.01)
    for s in(-1,1): speaker(s*2.0,3.5,1.25); speaker(s*2.0,3.5,.95,1.38); speaker(s*3.4,3.2,1.1); [tube([(s*(2.9+.35*k),2.6,0),(s*(2.9+.35*k),2.6,1),(s*(2.9+.35*k),2.6,2),(s*(2.9+.35*k),2.6,3.1)],.03,E_(cs[k+1],1.6)) for k in range(3)]; balloons(s*3.4,1.9,2.7,('#ff5fa2','#7a5cff','#35d0ff','#ffd27a'),7,1.0,s+5)
    truss((-4.5,2.4,3.6),(4.5,2.4,3.6)); [spotl(x,2.4,3.42,cs[i%6]) for i,x in enumerate((-3.4,-2.2,-1.1,1.1,2.2,3.4))]
    tube([(0,2.0,4.6),(0,2,4.2),(0,2,3.8),(0,2,3.55)],.008,M('#cfd3da')); n=22
    for i in range(1,n//2):
        for j in range(n): a=-math.pi/2+math.pi*i/(n//2); b=2*math.pi*j/n; o=box((0,0,0),(.42*math.cos(a)*math.pi/n*1.75,.012,.115),M('#e4ebf5',metal=1,rough=.05),0); o.matrix_world=Matrix.Translation((.42*math.cos(a)*math.cos(b),2+.42*math.cos(a)*math.sin(b),3.2+.42*math.sin(a)))@Vector((math.cos(a)*math.cos(b),math.cos(a)*math.sin(b),math.sin(a))).to_track_quat('Y','Z').to_matrix().to_4x4()
MI['vecirek']=vecirek
def piknik():
    ground(w=44,d=40); path('@cesta',2.2,9,-1.2,.01); [squish((x,y,-.6),(w,7,h),M(c),1,n=24) for x,y,w,h,c in((-6,10,14,5.0,'#9fd383'),(6,11,15,5.6,'#8cc674'),(0,13,18,6.4,'#b4dd96'))]
    for x,y,s,q in((-3.6,3.6,1.7,0),(3.8,3.9,1.8,3),(-5.6,2.4,1.5,1),(5.6,2.2,1.5,2),(-1.9,6.4,1.3,4),(2.0,6.8,1.3,5)): tree2(x,y,s,('#7cc06a','#97d383','#6bb05c'),q)
    def bl(): box((0,0,.012),(1.7,1.3,.022),M('@deka','planks'),.006,.2); group(lambda:(lathe([(.16,0),(.21,.02),(.24,.2),(.235,.21)],M('#c99556','knit'),cap=True),tube([(-.23,0,.2),(-.2,0,.38),(0,0,.5),(.2,0,.38),(.23,0,.2)],.014,M('#b98246')),squish((0,0,.21),(.44,.44,.08),M('#fff6ea',F),.9)),(.35,.25,.02)); cyl((-.35,.15,.03),.16,.015,M('#fffaf5')); [squish((-.35+.05*math.cos(a),.15+.05*math.sin(a),.07),(.07,)*3,M('#e0555a',rough=.2),1,n=10) for a in(0,2,4)]; squish((-.15,-.25,.09),(.36,.16,.13),M('#e2ab66'),.8,n=16); lathe([(.05,0),(.055,.2),(.02,.26),(.02,.32)],M('#f2c14e',rough=.1),(.0,.35,.03),16); pillow((.55,-.3,.12),.34,M('#f59bb0',F),-1.2)
    group(bl,(-2.75,1.1,0),.15); 
    for s in(-1,1): between((s*2.1,2.7,0),(s*2.1,2.7,2.7),.03,M('#fffaf5')); 
    bunting((-2.1,2.7,2.65),(2.1,2.7,2.65),15,('#f59bb0','#ffd27a','#8fd0c4','#fffaf5','#b9a5e8'),.4); bunting((-2.1,2.7,2.65),(-3.6,3.6,2.2),6,('#ffd27a','#f59bb0','#8fd0c4'),.2); bunting((2.1,2.7,2.65),(3.8,3.9,2.2),6,('#ffd27a','#f59bb0','#8fd0c4'),.2)
    for a,sd in((((-4.4,-1.4),(-.4,4.2)),1),(((1.4,4.4),(-.4,4.2)),2)): flowers(a,42,('#fffaf5','#ffd27a','#f59bb0','#b9a5e8','#ff8f7a'),sd,.12)
    group(lambda:([between((a*.45,b*.05,0),(a*.35,b*.35,.72),.025,M('#fffaf5')) for a in(-1,1) for b in(-1,1)],box((0,0,.74),(1.2,.7,.05),M('#c99556','wood'),.01),lathe([(.13,0),(.15,.3),(.14,.31)],M('#eaf6fa',rough=.1),(-.3,0,.77),20),squish((-.3,0,.92),(.25,.25,.24),M('#ffe07a',rough=.1),.5,n=14),[cyl((.1+.14*i,-.1,.77),.04,.11,M(['#f59bb0','#8fd0c4','#ffd27a'][i])) for i in range(3)],squish((.25,.15,.86),(.30,.30,.16),M('#fff6ea'),.5),squish((.25,.15,.97),(.10,.10,.09),M('#e0555a',rough=.2),1)),(2.8,1.5,0),-.35)
MI['piknik']=piknik
def pohovor():
    ground(); box((0,4.5,.35),(13,.2,.7),M('#fffaf5'),0); box((0,4.5,4.2),(13,.2,.9),M('#fffaf5'),0); [box((x,4.5,2.2),(.10,.16,3.4),M('#5b6472'),0) for x in np.arange(-6,6.1,1.5)]; box((0,4.5,2.25),(13,.10,.07),M('#5b6472'),0)
    skyl(12,2,7.5,('#a9c0d8','#bccfe2','#93afca'),None,3,30,24,-1); skyl(16,5,10,('#cddcea','#c0d2e4'),None,5,36,18,-1)
    for s in(-1,1): box((s*5.3,2,2.3),(.2,5.4,4.8),M('@zed','planks',.9),0); pot(s*2.75,3.6,1.25,'#fffaf5','monstera',s+4); pot(s*4.6,2.2,1.3,'#8fae93','palm',s+6)
    def desk(): box((0,0,.74),(1.7,.75,.05),M('#c99a66','wood'),.01); [box((s*.75,0,.36),(.05,.65,.72),M('#fffaf5'),.01) for s in(-1,1)]; box((.1,.12,1.08),(.68,.03,.42),M('#26232c'),.01); box((.1,.102,1.08),(.63,.01,.37),E_('#9fd0f0',.7),0); [box((-.12+.11*i,.095,.98+.03*i),(.07,.01,.1+.06*i),M(['#f59bb0','#ffd27a','#8fd0c4','#4f7fc0'][i]),0) for i in range(4)]; box((.1,.14,.82),(.08,.05,.14),M('#4a4654'),0); box((.05,-.15,.775),(.45,.15,.02),M('#fffaf5'),.004); cyl((-.6,-.05,.765),.045,.10,M('#c43a66')); books((.62,.05,.765),['#4f7fc0','#ffd27a','#fffaf5'],.2)
    group(desk,(-3.0,1.6,0),.35); group(desk,(3.0,1.6,0),-.35)
    def oc(): [tube([(0,0,.08),(.12*math.cos(a),.12*math.sin(a),.08),(.24*math.cos(a),.24*math.sin(a),.06),(.28*math.cos(a),.28*math.sin(a),.04)],.018,M('#4a4654')) for a in np.arange(0,6.2,1.2566)]; cyl((0,0,.06),.03,.36,M('#4a4654')); squish((0,0,.46),(.50,.50,.11),M('#4f7fc0',F),.45,n=18); squish((0,.22,.84),(.46,.10,.62),M('#4f7fc0',F),.45,(.12,0,0),n=18)
    group(oc,(-2.6,.75,0),2.6); group(oc,(2.6,.75,0),-2.6)
    box((0,4.2,1.9),(2.6,.08,1.5),M('#fffaf5'),.02); [between((s*1.1,4.2,0),(s*1.1,4.2,1.2),.025,M('#5b6472')) for s in(-1,1)]; [box((-.85+.34*i,4.14,1.45+.09*i),(.22,.02,.35+.18*i),M(['#8fd0c4','#ffd27a','#f59bb0','#4f7fc0','#c43a66'][i]),0) for i in range(5)]; tube([(-.9,4.12,1.9),(-.3,4.12,2.05),(.2,4.12,2.2),(.75,4.12,2.55)],.018,M('#c43a66'))
    [box((x,2.2,4.3),(.12,3.2,.06),E_('#fff6e4',1.3),0) for x in(-2.6,0,2.6)]
MI['pohovor']=pohovor
def podzim():
    ground(w=44,d=40); path('@cesta',2.4,12,-.2,.01); O=('#e0803a','#f0a93f','#d9603a'); Y=('#f2c14e','#eeb03c','#f6d27a'); Rr=('#c94a3a','#db6a42','#b83c38')
    for x,y,s,q,c in((-3.2,3.2,1.8,0,O),(3.3,3.4,1.9,3,Y),(-5.2,2.2,1.6,1,Rr),(5.2,2.0,1.6,2,O),(-1.7,6.0,1.6,4,Y),(1.8,6.3,1.6,5,Rr),(-4.4,6.4,1.9,6,O),(4.4,6.6,1.9,7,Y),(0,8.4,2.0,8,O),(-6.8,5,2,9,Y),(6.8,5,2,10,Rr)): tree2(x,y,s,c,q)
    r=R_.Random(4); L=[M(c) for c in O+Y+Rr]
    for i in range(230):
        x,y=r.uniform(-5,5),r.uniform(-3,5)
        if abs(x)<.8 and y<2.8 and r.random()<.75: continue
        o=squish((x,y,.018),(r.uniform(.07,.13),.055,.010),L[i%9],.9,(r.uniform(-.3,.3),r.uniform(-.3,.3),r.uniform(0,6)),n=8)
    for s in(-1,1): lamp(s*1.95,2.6); bench(s*2.8,1.2,-s*.45); 
    def pump(x,y,s,c):
        for k in range(8): a=k*math.pi/4; squish((x+.13*s*math.cos(a),y+.13*s*math.sin(a),.17*s),(.24*s,.24*s,.32*s),M(c),1,n=10)
        tube([(x,y,.30*s),(x,y,.36*s),(x+.03*s,y,.40*s),(x+.06*s,y,.42*s)],.022*s,M('#7a8a4a'))
    for x,y,s,c in((-2.1,.35,1.1,'#e8873a'),(-2.5,.10,.8,'#f0a93f'),(2.15,.3,1.0,'#e8873a'),(2.55,.55,.75,'#d96a3a'),(-1.75,3.1,.8,'#f0a93f'),(1.7,3.2,.9,'#e8873a')): pump(x,y,s,c)
    [squish((x,8,-.8),(12,7,h),M(c),1,n=22) for x,h,c in((-7,5,'#d9a45a'),(7,5.6,'#cf8f4a'))]; lights((-1.95,2.6,2.6),(1.95,2.6,2.6),14,sag=.35)
MI['podzim']=podzim
def rande():
    ground(); 
    for k,(x,c,h) in enumerate(((-4.3,'#f3cbb0',5.6),(-1.45,'#f7dfc2',5.0),(1.45,'#eeb9b0',5.4),(4.3,'#d8dcc0',5.0))): box((x,4.8,h/2),(2.82,.6,h),M(c,rough=.9),0); box((x,4.6,h),(2.95,.9,.14),M('#fffaf5'),.02); [win(x+s*.65,4.45,3.65,.62,1.05,lit=.55,gl='#ffd9a0') for s in(-1,1)]; [box((x+s*.65,4.3,3.02),(.75,.2,.14),M('#9a6a48','wood'),.01) for s in(-1,1)]; [squish((x+s*.65+d,4.24,3.14),(.18,.16,.16),M(['#f07f96','#6fae72','#ffd27a'][q]),1,n=10) for s in(-1,1) for q,d in enumerate((-.22,0,.22))]
    for x,c in((-1.45,'#c43a66'),(1.45,'#3f7f76'),(-4.3,'#d9a441'),(4.3,'#6a5aa8')):
        box((x,4.45,1.15),(2.3,.1,2.1),M('#6a4632','wood'),.01); box((x-.45,4.38,1.35),(1.2,.05,1.4),E_('#ffd9a0',.75),0); box((x+.75,4.38,1.05),(.62,.05,1.95),M('#8a5a3c','wood'),.01); box((x+.75,4.34,1.45),(.42,.03,.9),E_('#ffd9a0',.75),0)
        v=[];f=[]
        for i in range(12): 
            a0,a1=x-1.2+.2*i,x-1+.2*i; mesh([(a0,4.4,2.62),(a1,4.4,2.62),(a1,3.55,2.22),(a0,3.55,2.22),(a1,3.55,2.08),(a0,3.55,2.08)],[(0,3,2,1),(3,5,4,2)],M(c if i%2 else '#fffaf5'),False)
    for s in(-1,1): cafe(s*2.45,2.35); chair(s*2.0,2.25,-s*1.4 if 0 else (1.4 if s>0 else -1.4),'#4a444c','#f59bb0'); chair(s*2.95,2.5,(-1.5 if s>0 else 1.5),'#4a444c','#f59bb0'); lamp(s*1.75,3.2,2.7,e=2.6); cafe(s*3.7,1.2,'#f59bb0'); chair(s*3.3,1.0,(1.3 if s>0 else -1.3),'#4a444c','#8fd0c4'); [pot(s*1.5,4.0,.62,'#e58a6a','snake',3)]
    for y,z in((3.2,3.5),(1.9,3.8),(.6,4.1)): lights((-4.4,y,z),(4.4,y,z),26,('#ffe2a0','#ffd0a0'),.55,.032,2.6)
MI['rande']=rande
def koncert():
    ground(); cs=['#ff4f7a','#7a5cff','#35c8ff','#ffb03a']; box((0,4.4,.45),(9,3.2,.9),M('#2b2733'),.02); box((0,2.78,.45),(9,.05,.84),M('#3b3547'),0); [box((x,2.74,.45),(.7,.03,.12),E_(cs[i%4],1.4),0) for i,x in enumerate(np.arange(-3.9,4,1.1))]
    box((0,5.8,3.0),(7.6,.2,4.0),M('#17151f'),0); r=R_.Random(3)
    for i in range(25):
        h=.35+2.6*abs(math.sin(i*.62)*math.cos(i*.21)); box((-3.45+i*.2875,5.66,1.25+h/2),(.20,.05,h),E_(cs[int(i/6.3)],1.5),0)
    for s in(-1,1): truss((s*4.1,3.6,0),(s*4.1,3.6,5.0)); [speaker(s*3.5,3.4,1.0,.9+1.08*k) for k in range(3)]; speaker(s*2.75,2.1,1.0); 
    truss((-4.1,3.6,5.0),(4.1,3.6,5.0)); [spotl(x,3.6,4.8,cs[i%4]) for i,x in enumerate(np.arange(-3.4,3.5,.85))]
    def drums(): [cyl((x,y,z),r_,h_,M(c,rough=.25)).__setattr__('rotation_euler',(rx,0,0)) for x,y,z,r_,h_,c,rx in((0,.0,.36,.34,.4,'#c43a66',1.57),(-.45,.1,.45,.2,.2,'#c43a66',.2),(.45,.1,.45,.22,.25,'#c43a66',.1),(-.2,.0,.80,.16,.16,'#c43a66',.3),(.2,.0,.80,.16,.16,'#c43a66',.3))]; [cyl((x,.1,1.15),.24,.012,M('#e3bb63',metal=1,rough=.25)) for x in(-.75,.75)]; [between((x,.1,0),(x,.1,1.15),.012,M('#b9bcc8')) for x in(-.75,.75)]
    group(drums,(0,4.7,.9)); 
    def gt(c): squish((0,0,.55),(.34,.07,.30),M(c,rough=.2),.9); squish((0,0,.82),(.27,.07,.26),M(c,rough=.2),.9); box((0,0,1.25),(.05,.03,.75),M('#c99556'),.004); box((0,0,1.68),(.08,.03,.16),M('#26232c'),.006); between((-.15,.1,0),(0,.02,.45),.012,M('#26232c')); between((.15,.1,0),(0,.02,.45),.012,M('#26232c'))
    group(lambda:gt('#ffb03a'),(-1.7,3.7,.9)); group(lambda:gt('#35c8ff'),(1.7,3.7,.9)); between((0,3.2,.9),(0,3.2,2.2),.014,M('#b9bcc8')); squish((0,3.16,2.24),(.07,.07,.10),M('#26232c'),1)
    for s in(-1,1): tree2(s*5.6,2.5,1.7,('#2f5a4a','#3b6e58'),s+2)
MI['koncert']=koncert
def trhy():
    ground(w=44,d=40); path('@cesta',2.3,10,-1,.01); sn=M('#f6fafd',rough=.9)
    def st(c,g_):
        [between((a*1.0,b*.5,0),(a*1.0,b*.5,2.0),.045,M('#7a5236','wood')) for a in(-1,1) for b in(-1,1)]; box((0,-.45,.5),(2.1,.12,1.0),M('#8a5f40','wood'),.01); box((0,-.30,1.02),(2.2,.55,.06),M('#a5744e','wood'),.01); box((0,.5,1.2),(2.0,.05,2.0),M('#6a4632','wood'),0)
        for i in range(10): a0,a1=-1.25+.25*i,-1+.25*i; mesh([(a0,.65,2.55),(a1,.65,2.55),(a1,-.85,2.0),(a0,-.85,2.0),(a1,-.85,1.84),(a0,-.85,1.84)],[(0,3,2,1),(3,5,4,2)],M(c if i%2 else '#fffaf5'),False)
        squish((0,.0,2.40),(2.5,1.2,.18),sn,.6,(-.36,0,0),n=20); lights((-1.2,-.86,1.86),(1.2,-.86,1.86),11,('#ffe2a0','#ff8f7a','#8fe0a0'),.12,.024,2.6)
        for i in range(8): x=-.85+.24*i; [squish((x,-.25,1.12),(.15,.15,.15),M(g_[i%len(g_)],rough=.2),1,n=10),box((x,-.30,1.12),(.14,.14,.14),M(g_[i%len(g_)]),.01),lathe([(.05,0),(.06,.12),(.03,.16)],M(g_[i%len(g_)]),(x,-.3,1.05),12)][i%3]
        [squish((-.7+.35*i,.3,1.72),(.12,.12,.14),E_('#ffd9a0',1.6),1,n=10) for i in range(5)]
    group(lambda:st('#c43a46',('#c43a46','#ffd27a','#4f9a62','#fffaf5')),(-3.0,2.6,0),.42); group(lambda:st('#3f8a5a',('#e58a6a','#ffd27a','#8a5a3c','#c43a46')),(3.0,2.6,0),-.42); group(lambda:st('#4f7fc0',('#f59bb0','#fffaf5')),(-5.0,.4,0),.9); group(lambda:st('#c43a46',('#ffd27a','#c43a46')),(5.0,.4,0),-.9)
    # strom
    cyl((0,4.6,0),.20,.5,M('#7a5236')); r=R_.Random(5)
    for i in range(7): z=.45+i*.55; q=1.65*(1-i/7.6); lathe([(q,0),(q*.96,.06),(q*.42,.72),(.02,.82)],M(['#2f7a52','#38875c'][i%2]),(0,4.6,z),26,wob=lambda b,z_:1+.07*math.sin(b*9)); lathe([(q*.99,-.035),(q*1.045,.0),(q*1.045,.05),(q*.94,.13)],sn,(0,4.6,z),52,cap=False,wob=lambda b,z_:1+.07*math.sin(b*9))
    for i in range(90): t=r.random(); z=.6+t*3.8; q=1.70*(1-(z-.45)/4.4)+.12; a=r.uniform(-math.pi,0); squish((q*math.cos(a),4.6+q*math.sin(a),z),(.10,)*3 if i%3 else (.13,)*3,E_(['#ffe2a0','#ffb0a0'][i%2],2.2) if i%3 else M(['#c43a46','#e3bb63','#4f7fc0'][i//3%3],rough=.12,metal=.3),1,n=8)
    [squish((.13*math.cos(a),4.45,4.72+.13*math.sin(a)),(.24,.07,.12),E_('#ffe07a',2.4),1,(0,-a,0),n=10) for a in[math.pi/2+k*1.2566 for k in range(5)]]
    for x,y,c in((-.9,3.2,'#c43a46'),(-.4,3.0,'#ffd27a'),(.5,3.05,'#4f7fc0'),(1.0,3.3,'#4f9a62')): box((x,y,.16),(.36,.32,.32),M(c),.01,x); box((x,y,.16),(.37,.07,.33),M('#fffaf5'),.004,x); box((x,y,.16),(.07,.33,.33),M('#fffaf5'),.004,x)
    for s in(-1,1): 
        q=s*1.95; squish((q,1.9,.24),(.58,)*3,sn,1); squish((q,1.9,.68),(.42,)*3,sn,1); squish((q,1.9,1.02),(.31,)*3,sn,1); squish((q,1.72,1.02),(.05,.20,.05),M('#f0903a'),1,n=10); [squish((q+e*.06,1.76,1.07),(.03,)*3,M('#26232c'),1,n=8) for e in(-1,1)]; tube([(q+.14*math.cos(a),1.9+.14*math.sin(a),.88) for a in np.linspace(0,6.28,13)[:-1]],.035,M('#c43a46' if s<0 else '#4f7fc0','knit'),cyclic=True); cyl((q,1.9,1.14),.2,.02,M('#26232c')); cyl((q,1.9,1.15),.13,.18,M('#26232c')); lamp(s*1.45,3.0,2.5,e=2.8)
    [squish((r.uniform(-7,7),r.uniform(3,8),-.05),(r.uniform(1.5,3),r.uniform(1,2),r.uniform(.4,.9)),sn,1,n=16) for _ in range(14)]; [squish((x,11,-.8),(13,7,5),sn,1,n=22) for x in(-7,7)]
    for x,y,s_,q in((-5.8,4.4,1,0),(5.8,4.4,1.1,1),(-3.2,6.6,1.2,2),(3.4,6.8,1.2,3)): [lathe([(.75*s_*(1-i/4.6),0),(.05,.85*s_)],M('#3b7a5c'),(x,y,.4+i*.5*s_),16) for i in range(4)]; [lathe([(.70*s_*(1-i/4.6),.10),(.05,.88*s_)],sn,(x,y,.4+i*.5*s_),16) for i in range(4)]
    for y,z in((2.6,3.3),(1.0,3.7)): lights((-4.6,y,z),(4.6,y,z),30,('#ffe2a0','#ff9f8a','#9fe0ff','#a0f0b0'),.5,.030,2.8)
MI['trhy']=trhy
def sport():
    ground(); box((0,4.5,2.5),(13,.2,5),M('@zed','planks',.9),0); box((0,4.38,1.65),(7.6,.04,2.7),M('#d5e6ee',metal=1,rough=.10),0); [box((x,4.35,1.65),(.05,.06,2.75),M('#fffaf5'),0) for x in np.arange(-3.8,3.9,1.52)]; tube([(-3.7,4.2,1.0),(-1,4.2,1.0),(1,4.2,1.0),(3.7,4.2,1.0)],.03,M('#c99556','wood')); box((0,4.36,3.55),(13,.05,.35),M('@pruh'),0); [box((x,4.34,3.55),(.5,.05,.06),E_('#fffaf5',1),0) for x in np.arange(-5.5,5.6,1.1)]
    for x,y,s,c in((-2.2,1.5,.62,'#f59bb0'),(-2.9,2.2,.74,'#8fd0c4'),(2.7,1.7,.70,'#b9a5e8'),(3.5,2.5,.62,'#ffd27a')): squish((x,y,s/2),(s,s,s),M(c,rough=.3),1)
    def db(c): [cyl((s*.13,0,0),.075,.08,M(c)).__setattr__('rotation_euler',(0,math.pi/2*s,0)) for s in(-1,1)]; tube([(-.13,0,0),(-.05,0,0),(.05,0,0),(.13,0,0)],.02,M('#cfd3da',metal=1,rough=.3))
    for s in(-1,1):
        X=s*2.7; [box((X,3.7,.35+.4*k),(1.5,.35,.05),M('#4a4654'),.01) for k in range(3)]; [box((X+e*.72,3.7,.6),(.05,.35,1.2),M('#4a4654'),.01) for e in(-1,1)]; [group(lambda c=c:db(c),(X-.45+.45*i,3.65,.45+.4*k)) for k in range(3) for i,c in enumerate(('#f59bb0','#8fd0c4','#ffd27a'))]
        [cyl((s*(2.0+.0*i),3.3,0),.08,.62,M(c,F)) for i,c in enumerate(('#b9a5e8',))]; [cyl((s*(1.78),3.4,0),.08,.62,M('#ff9d86',F))]; box((s*2.9,.4,.012),(.7,1.7,.02),M('#8fd0c4' if s<0 else '#f59bb0',F),.008,s*.15); pot(s*4.6,3.6,1.3,'#fffaf5','palm',s+3)
    [box((x,1.6,4.6),(.10,4,.06),E_('#fff6e4',1.4),0) for x in(-3,-1,1,3)]
    def hoop(): tube([(0,.7*math.cos(a)*.6,.45+.45*math.sin(a)) for a in np.linspace(0,6.28,19)[:-1]],.022,M('#ff8f7a'),cyclic=True)
    group(hoop,(3.7,1.2,0),.4)
MI['sport']=sport
def pyzamo():
    ground(); box((0,4.3,2.4),(13,.2,4.8),M('@zed','planks',.9),0); box((0,4.18,.55),(13,.04,1.1),M('#fffaf5'),.01); box((0,4.16,1.12),(13,.08,.06),M('#fffaf5'),.01)
    box((0,4.17,2.75),(1.7,.06,1.7),M('#26305c',rough=.2),0); squish((.35,4.1,3.05),(.42,.05,.42),E_('#fff0c0',1.6),1); squish((.48,4.07,3.12),(.36,.05,.36),M('#26305c',rough=.4),1); [squish((x,4.12,z),(.045,.03,.045),E_('#fffaf5',2),1,n=8) for x,z in((-.5,3.2),(-.2,2.9),(-.6,2.6),(.1,2.35),(.5,2.4),(-.3,2.2))]; win_=[box((0,4.12,2.75),(.05,.05,1.7),M('#fffaf5'),0),box((0,4.12,2.75),(1.7,.05,.05),M('#fffaf5'),0)]; [curtain2(s*1.15,4.05,1.6,3.85,.5,'@latka',F,5) for s in(-1,1)]
    def tee_():
        P=[(.85,.75),(-.85,.75),(-.85,-.75),(.85,-.75)]; [between((x,y,0),(-x*.12,-y*.12,2.35),.025,M('#c99556','wood')) for x,y in P]; T_=Vector((0,0,2.05))
        for i in range(3): a,b=P[i-1+1-1] if 0 else P[i],P[(i+1)%4]; 
        mesh([(.8,.7,0),(-.8,.7,0),(0,0,2.1)],[(0,1,2),(2,1,0)],M('#fff6ea',F),False); [mesh([(s*.8,.7,0),(s*.8,-.7,0),(0,0,2.1)],[(0,1,2),(2,1,0)],M('#fff6ea',F),False) for s in(-1,1)]; [mesh([(s*.8,-.71,0),(s*.32,-.71,0),(0,-.02,2.1)],[(0,1,2),(2,1,0)],M('#fff6ea',F),False) for s in(-1,1)]; lights((-.8,-.72,.1),(0,0,2.1),7,sag=-.02,e=2.4); lights((.8,-.72,.1),(0,0,2.1),7,sag=-.02,e=2.4); [pillow((x,.1,.18),.42,M(c,F),-.9,x) for x,c in((-.3,'#f59bb0'),(.25,'#b9a5e8'))]
    group(tee_,(-2.9,2.4,0),.35)
    def bd(): box((0,0,.28),(1.6,2.0,.3),M('#fffaf5'),.03); squish((0,0,.52),(1.65,2.02,.30),M('#cdbfec',F),.2); squish((0,.95,.85),(1.7,.16,1.1),M('#f59bb0',F),.35); [pillow((s*.38,.68,.80),.52,M('#fffaf5',F),-.5) for s in(-1,1)]; squish((0,-.35,.62),(1.75,1.2,.20),M('#ffd9e0','fur'),.25)
    group(bd,(3.0,2.7,0),-.45); 
    for x,y,s,c in((-1.9,1.2,.5,'#ffd27a'),(-2.4,.8,.45,'#8fd0c4'),(2.0,1.0,.5,'#f59bb0'),(2.5,.7,.42,'#ffd27a'),(-1.6,3.2,.5,'#b9a5e8'),(1.5,3.3,.5,'#8fd0c4')): squish((x,y,s*.28),(s,s,s*.5),M(c,F),.6,(.1,.1,x),n=18)
    lights((-5,3.9,4.1),(5,3.9,4.1),34,('#ffe2a0',),.5,.03,2.6); lights((-5,2.2,4.3),(5,2.2,4.3),34,('#ffd0dc','#ffe2a0'),.7,.03,2.4)
    group(lambda:(cyl((0,0,0),.26,.36,M('#fffaf5')),lathe([(.12,0),(.17,.2),(.165,.2)],M('#d6455a'),(0,0,.36),18),[squish((.09*math.cos(i*2.4)*(i/14)**.5*1.4,.09*math.sin(i*2.4)*(i/14)**.5*1.4,.57+.03*(i%3)),(.07,)*3,M('#fff3cf'),1,n=8) for i in range(14)]),(1.7,1.9,0))
    [squish(p,d,M('#c99a78','fur'),1,n=16) for p,d in(((-1.55,2.2,.24),(.40,.34,.46)),((-1.55,2.16,.60),(.34,.32,.32)),((-1.68,2.16,.75),(.12,.08,.12)),((-1.42,2.16,.75),(.12,.08,.12)),((-1.72,2.0,.10),(.17,.28,.17)),((-1.38,2.0,.10),(.17,.28,.17)))]; squish((-1.55,2.01,.56),(.14,.08,.11),M('#fff0dc'),1,n=12); [squish((-1.55+e*.06,2.01,.65),(.03,)*3,M('#2a171c'),1,n=8) for e in(-1,1)]
MI['pyzamo']=pyzamo
def svatba():
    ground(w=44,d=40); path(None,1.9,9,-1,.012,M('#fffaf5',rough=.8)); cs=('#fffaf5','#f8c9d2','#f3a9ba','#fbe3c8'); r=R_.Random(7)
    for s in(-1,1): between((s*1.5,3.4,0),(s*1.5,3.4,2.5),.05,M('#fffaf5')); curtain2(s*1.35,3.45,0,2.55,.5,'#fffaf5',F,4)
    for i in range(64): t=i/63; a=math.pi*t; x,z=1.5*math.cos(a)*(1 if .12<t<.88 else 1),1.55+1.35*math.sin(a); rose(x+r.uniform(-.12,.12),3.3+r.uniform(-.1,.1),z+r.uniform(-.12,.12),r.uniform(.15,.26),cs[i%4])
    for i in range(40): a=math.pi*r.random(); squish((1.5*math.cos(a)+r.uniform(-.2,.2),3.42,1.55+1.35*math.sin(a)+r.uniform(-.2,.2)),(.20,.06,.10),M('#8fbf86'),1,(0,r.uniform(0,3),0),n=8)
    [rose(s*1.5+r.uniform(-.2,.2),3.25,.12+.16*k,.2,cs[k%4]) for s in(-1,1) for k in range(5)]
    for s in(-1,1):
        for i in range(3):
            y=2.3-.0-i*.95 if 0 else 2.4-i*.1; 
        for i,(x,y) in enumerate(((2.9,2.5),(3.45,2.5),(4.0,2.5),(3.1,1.6),(3.65,1.6))): chair(s*x,y,-s*.5 if 0 else (2.4 if s>0 else -2.4),'#fffaf5','#f8c9d2')
        for y in(-.3,.9,2.1): lathe([(.10,0),(.05,.05),(.04,.55),(.09,.62),(.08,.63)],M('#e3bb63',metal=1,rough=.3),(s*1.22,y,0),14); [rose(s*1.22+.08*math.cos(k*1.6),y+.06*math.sin(k*1.6),.70+.05*(k%2),.13,cs[k%4]) for k in range(5)]
        lamp(s*2.2,3.6,2.5,e=1.6,m_='#fffaf5'); tree2(s*4.4,4.4,1.9,('#8cc47c','#a8d696','#f8c9d2'),s+2); tree2(s*6.4,2.6,1.7,('#8cc47c','#a8d696'),s+5); bush(s*2.6,4.6,1.2,('#8cc47c','#f8c9d2')); bush(s*4.4,3.3,1.0,('#8cc47c','#fffaf5'))
    [squish((r.uniform(-.95,.95),r.uniform(-4,2.8),.018),(.055,.04,.008),M(cs[i%3+1]),1,(0,0,r.uniform(0,6)),n=8) for i in range(120)]; lights((-4.4,4.0,3.4),(4.4,4.0,3.4),26,sag=.5); lights((-4.4,1.8,3.8),(4.4,1.8,3.8),26,sag=.6)
    [squish((x,12,-.8),(14,7,5.5),M(c),1,n=22) for x,c in((-7,'#a6d592'),(7,'#94c882'))]
MI['svatba']=svatba
def pariz():
    ground(); c=M('#a58a72',metal=.0,rough=.6); X,Y=-.0,13; H=9.2
    def pr(z): return 1.75*math.exp(-z*.46)+.10
    zs=[0,.8,1.6,2.4,3.4,4.6,6,7.4,H]
    for a in(-1,1):
        for b in(-1,1):
            for i in range(len(zs)-1): between((X+a*pr(zs[i]),Y+b*pr(zs[i]),zs[i]),(X+a*pr(zs[i+1]),Y+b*pr(zs[i+1]),zs[i+1]),.11-.008*i,c)
    for i in range(len(zs)-1):
        for f in(-1,1):
            p0,p1=pr(zs[i]),pr(zs[i+1])
            for u in(-1,1): between((X+u*p0,Y-p0,zs[i]),(X-u*p1,Y-p1,zs[i+1]),.030,c); between((X-p0,Y+u*p0,zs[i]),(X-p1,Y-u*p1,zs[i+1]),.030,c); between((X+p0,Y+u*p0,zs[i]),(X+p1,Y-u*p1,zs[i+1]),.030,c)
    [box((X,Y,z),(2*pr(z)+.4,2*pr(z)+.4,.18),c,.02) for z in(1.6,3.4,7.4)]; tube([(X+1.25*math.cos(a),Y-1.65,.05+1.25*math.sin(a)) for a in np.linspace(0,math.pi,12)],.07,c); between((X,Y,H),(X,Y,H+.9),.04,c)
    for k,(x,cc,h) in enumerate(((-6.2,'#efe2cc',5.2),(-4.0,'#f5ead8',4.8),(4.0,'#f0e0cc',5.0),(6.2,'#f6ecdc',5.4))): box((x,5.4,h/2),(2.2,1,h),M(cc,rough=.9),0); mesh([(x-1.15,4.85,h),(x+1.15,4.85,h),(x+.95,5.4,h+.9),(x-.95,5.4,h+.9)],[(0,1,2,3)],M('#7f8a9a'),False); box((x,4.88,h),(2.3,.2,.1),M('#fffaf5'),.01); [win(x+s*.52,4.86,z,.5,.95,lit=.0) for s in(-1,1) for z in(2.6,4.0)]; [tube([(x+s*.52-.34,4.62,z-.55),(x+s*.52-.1,4.60,z-.55),(x+s*.52+.1,4.60,z-.55),(x+s*.52+.34,4.62,z-.55)],.012,M('#3f3a42')) for s in(-1,1) for z in(2.6,4.0)]; box((x,4.84,1.05),(1.9,.08,1.7),M('#8a4a56','wood'),.01); box((x,4.79,1.15),(1.5,.04,1.2),E_('#ffe2b8',.5),0); [mesh([(x-1.0+.2*i,4.8,2.0),(x-.8+.2*i,4.8,2.0),(x-.8+.2*i,4.15,1.72),(x-1.0+.2*i,4.15,1.72)],[(0,3,2,1)],M('#c43a46' if i%2 else '#fffaf5'),False) for i in range(10)]
    b=M('#efe4d2'); box((0,4.4,.14),(6,.28,.28),b,.02); box((0,4.4,.92),(6,.30,.12),b,.02); [lathe([(.05,0),(.09,.14),(.05,.34),(.08,.52),(.05,.55)],b,(x,4.4,.28),12) for x in np.arange(-2.8,2.9,.35)]; [box((s*2.95,4.4,.55),(.32,.36,1.1),b,.02) for s in(-1,1)]; [squish((s*2.95,4.4,1.3),(.42,.42,.42),M('#8cc47c'),1,n=14) for s in(-1,1)]
    for s in(-1,1): lamp(s*1.9,3.5,2.9,e=2.0); cafe(s*2.7,2.2,'#c43a46'); chair(s*2.25,2.1,(1.4 if s>0 else -1.4),'#3f3a42','#c43a46'); chair(s*3.2,2.4,(-1.5 if s>0 else 1.5),'#3f3a42','#c43a46'); tree2(s*4.9,3.0,1.5,('#8cb87c','#a3cb90'),s+3); pot(s*3.9,3.6,.8,'#e58a6a','snake',4); bush(s*1.2,6.5,1.3,('#7fb06e','#98c486'))
MI['pariz']=pariz
def plaz():
    ground(w=46,d=16,y=0); box((0,16,-.06),(60,18,.1),M('@more','planks',.12),0); [squish((x,7.2+.15*math.sin(x),-.02),(3.4,.35,.10),M('#fffaf5'),1,n=16) for x in np.arange(-15,16,2.6)]; [squish((x,y,.0),(1.6,.10,.05),M('#e4fbfb'),1,n=10) for x,y in((-6,9),(3,10),(8,9.5),(-2,12),(-9,12),(6,13))]
    [squish((x,30,-.5),(12,5,h),M('#8fc4a4'),1,n=20) for x,h in((-14,5),(13,6.5))]
    def palm(s,q):
        P=[(0,0,0),(.10*s*q,0,.9*s),(.30*s*q,0,1.8*s),(.62*s*q,0,2.7*s)]; tube(P,.10*s,M('#b98a5e'),lambda t:1-.4*t); T_=Vector(P[-1]); [leafmesh(1.35*s,.34*s,M(['#5fb06a','#7cc67c'][i%2]),T_,i*.785,.55,.95,n=6) for i in range(8)]; [squish(T_+Vector((.1*math.cos(a),.1*math.sin(a),-.12)),(.17*s,)*3,M('#7a5236'),1,n=10) for a in(0,2,4)]
        for o in bpy.context.scene.objects:
            for d in o.modifiers:
                if d.type=='SUBSURF': d.levels=d.render_levels=1
    group(lambda:palm(1.25,1),(-3.6,3.6,0)); group(lambda:palm(1.35,-1),(3.8,4.0,0)); group(lambda:palm(1.0,-1),(-5.8,2.0,0),.4)
    def umb(c): between((0,0,0),(.12,0,2.0),.028,M('#fffaf5')); [mesh([(.12,0,2.25),(.12+1.05*math.cos(a),1.05*math.sin(a),1.82),(.12+1.05*math.cos(a+.3927),1.05*math.sin(a+.3927),1.82),],[(0,1,2),(2,1,0)],M(c if i%2 else '#fffaf5'),False) for i,a in enumerate(np.arange(0,6.28,.3927))]
    def lounge(c): [box((0,-.75+.19*i,.32),(.66,.15,.035),M('#e2b57f','wood'),.006) for i in range(6)]; box((0,.55,.52),(.66,.70,.04),M('#e2b57f','wood'),.006).rotation_euler.x=.62; [box((s*.30,0,.16),(.05,1.5,.05),M('#e2b57f'),.006) for s in(-1,1)]; [box((s*.30,y,.08),(.05,.05,.18),M('#e2b57f'),0) for s in(-1,1) for y in(-.7,.5)]; squish((0,-.2,.38),(.58,1.2,.07),M(c,F),.2,n=18); 
    for s,c,c2 in((-1,'#f07f96','#8fd0c4'),(1,'#3fa0c0','#ffd27a')): group(lambda:umb(c),(s*2.75,2.2,0)); group(lambda:lounge(c2),(s*2.3,1.8,0),s*.5); group(lambda:lounge(c),(s*3.3,1.6,0),s*.5)
    def surf_(c,d): o=squish((0,0,1.0),(.46,.07,1.95),M(c,rough=.2),.95,n=26); squish((0,-.022,1.0),(.10,.055,1.7),M(d,rough=.2),.95,n=16)
    group(lambda:surf_('#ff8f7a','#fffaf5'),(-1.75,4.0,-.1),.2); group(lambda:surf_('#8fd0c4','#ffd27a'),(1.75,4.1,-.1),-.2); group(lambda:surf_('#b9a5e8','#fffaf5'),(2.3,4.3,-.1),-.1)
    squish((-1.8,.9,.17),(.36,)*3,M('#fffaf5'),1); [squish((-1.8+.03*math.cos(a),.9+.03*math.sin(a),.17),(.37,.13,.37),M(cc),1,(0,0,a),n=16) for a,cc in((0,'#f07f96'),(1.05,'#ffd27a'),(2.1,'#3fa0c0'))]; 
    def cst(): cyl((0,0,0),.36,.22,M('#f0d9a8')); [cyl((.26*math.cos(a),.26*math.sin(a),.12),.12,.30,M('#f0d9a8')) for a in(0,1.57,3.14,4.71)]; [lathe([(.13,0),(.01,.18)],M('#e6ca92'),(.26*math.cos(a),.26*math.sin(a),.42),14) for a in(0,1.57,3.14,4.71)]; cyl((0,0,.2),.17,.34,M('#f0d9a8')); lathe([(.19,0),(.01,.24)],M('#f07f96'),(0,0,.54),16)
    group(cst,(2.0,.7,0)); [lathe([(.06,0),(.075,.12),(.07,.12)],M('#8fd0c4'),(1.5,.55,0),14)]; lights((-3.1,3.6,3.2),(3.1,4.0,3.2),18,('#ffe2a0','#ffb0a0','#a0e0ff'),.4,.045,1.4)
MI['plaz']=plaz
# --- studia (úrovně)
def shop(k):
    def rack(cs,n=11,L=(.62,.85,.7,.5),mt='#f2c27a',metal=0):
        met=M(mt,metal=metal,rough=.35)
        for s in(-1,1): between((s*.75,0,0),(s*.75,0,1.6),.016,met); between((s*.75,-.22,.02),(s*.75,.22,.02),.016,met)
        between((-.75,0,1.6),(.75,0,1.6),.016,met); between((-.75,0,.2),(.75,0,.2),.012,met)
        for i in range(n):
            x=-.62+i*1.24/max(1,n-1); l=L[i%4]; v=[];f=[]
            for (ww,z,d) in [(.05,0,.012),(.2,-.05,.03),(.215,-.12,.035),(.17,-.3,.03),(.2,-l*.8,.035),(.21,-l,.036)]: v+=[(x+d*math.cos(a),ww*math.sin(a),1.5+z) for a in[2*math.pi*j/14 for j in range(14)]]
            for r in range(5):
                for j in range(14): f.append((r*14+j,r*14+(j+1)%14,r*14+14+(j+1)%14,r*14+14+j))
            mesh(v,f,M(cs[i%len(cs)],F)); tube([(x,0,1.6),(x,0,1.57),(x,0,1.54),(x,0,1.5)],.004,met)
    def mirror(fr,metal=0,w=.86,h=2.0): box((0,0,h/2+.02),(w,.05,h),M(fr,metal=metal,rough=.35),.05); box((0,-.03,h/2+.02),(w-.10,.02,h-.1),M('#e4eef0',metal=1,rough=.10),.004)
    def mann(c,sk=True): cyl((0,0,0),.17,.03,M('#e3bb63',metal=1,rough=.3)); cyl((0,0,.02),.018,.85,M('#e3bb63',metal=1,rough=.3)); lathe([(.10,.80),(.155,.90),(.115,1.08),(.16,1.28),(.15,1.38),(.05,1.44),(.045,1.52),(.01,1.54)],M(c,F),(0,0,0),28); sk and lathe([(.120,1.06),(.20,.92),(.32,.55),(.315,.55)],M('#fff6ea',F),(0,0,0),40,cap=False,wob=lambda b,z:1+.05*math.sin(b*11))
    def sew(): box((0,0,.72),(1.1,.5,.05),M('#c99a66','wood'),.01); legs(1.1,.5,.7,M('#4a4654'),.02,.06,.02); box((-.1,.05,.775),(.42,.17,.05),M('#fffaf5'),.02); box((.08,.05,.90),(.10,.14,.24),M('#f59bb0'),.03); box((-.10,.05,1.00),(.42,.13,.10),M('#f59bb0'),.04); between((-.27,.05,.96),(-.27,.05,.80),.010,M('#cfd3da',metal=1,rough=.3)); cyl((.145,.05,.95),.07,.03,M('#e3bb63')).rotation_euler.y=1.57; [cyl((.34+.08*(i%2),-.05+.09*(i//2),.745),.028,.08,M(c)) for i,c in enumerate(('#c43a66','#4f7fc0','#ffd27a','#3f9a80'))]
    def f():
        yb=2.0
        if k==1:
            box((1,yb+.05,1.7),(12,.1,3.6),M('@zed','planks',.95),0); box((1,-1.5,-.03),(12,8,.06),M(Z,'planks',.9),0)
            [box((-2.5,yb-.05,.15+.27*i),(2.3,.06,.25),M(['#c9ccd2','#bfc3ca'][i%2],metal=.3,rough=.5),.02) for i in range(10)]; box((-2.5,yb-.03,2.85),(2.6,.12,.25),M('#8a8f98'),.02)
            [box((x,.0+y,.06),(.13,1.25,.05),M('#c79a68','wood'),.006) for y in(0,) for x in np.arange(-.60,.61,.171)]; [box((0,y,.02),(1.3,.12,.05),M('#b98a5a','wood'),.004) for y in(-.5,0,.5)]
            tube([(.75,yb-.35,1.95),(1.3,yb-.35,1.86),(2.1,yb-.35,1.86),(2.9,yb-.35,1.95)],.008,M('#fffaf5')); 
            for i,(x,c) in enumerate(((1.05,'#c9b8a4'),(1.5,'#9aa7b8'),(2.0,'#c99a86'),(2.5,'#a8b09a'))): curtain(x,yb-.35,1.15-.12*(i%2),1.86,.32,M(c,F),3); [box((x+s*.12,yb-.36,1.88),(.02,.03,.07),M('#e2b57f'),0) for s in(-1,1)]
            group(lambda:mirror('#8a6a50',0,.62,1.5),(-1.05,1.55,0),.25)
            for i,(x,y,z,s,r) in enumerate(((3.1,1.1,0,.55,.2),(3.6,1.3,0,.42,-.3),(3.15,1.15,.55,.38,.5),(-1.75,1.4,0,.4,.3),(1.0,1.5,0,.45,-.1))): box((x,y,z+s/2),(s,s*.85,s),M(['#c79a68','#d2a878'][i%2],rough=.95),.008,r); box((x,y,z+s+.001),(s*.2,s*.85,.004),M('#efe0c4'),0,r)
            [tube([(1.75+.0*i+.28*math.cos(a),1.35+.28*math.sin(a),.10+.19*i) for a in np.linspace(0,6.28,17)[:-1]],.095,M('#3a383d',rough=.9),cyclic=True) for i in range(2)]; [lathe([(.10,0),(.10,.2),(.095,.2)],M(c),(2.3+.24*i,.95,0),16) for i,c in enumerate(('#f59bb0','#8fd0c4'))]; [lathe([(.092,.17),(.004,.171)],M(c),(2.3+.24*i,.95,0),16) for i,c in enumerate(('#e0708a','#6fb8aa'))]
            tube([(0,.6,3.6),(0,.6,3.2),(0,.6,2.9),(0,.6,2.75)],.008,M('#3a383d')); cyl((0,.6,2.68),.035,.08,M('#3a383d')); squish((0,.6,2.62),(.13,.13,.17),E_('#ffe2a0',2.6),1,n=14); box((.55,yb-.03,1.9),(.62,.03,.44),M('#fff3d8'),.0,.0); [box((.55+.1*(i-1),yb-.05,1.98-.1*i),(.36,.01,.035),M('#c43a66'),0) for i in range(3)]
        if k==2:
            box((1,yb+.05,1.7),(12,.1,3.6),M('@zed','planks',.95),0); box((1,-1.5,-.03),(12,8,.06),M(Z,'planks',.6),0); box((1,yb-.015,.08),(12,.03,.16),M('#fffaf5'),.004); box((1,yb-.01,1.12),(12,.03,.05),M('#fffaf5'),.004)
            cyl((0,0,0),.66,.09,M('#e2b57f','wood')); cyl((0,0,.09),.58,.02,M('#f59bb0',F)); group(lambda:rack(('#8fd0c4','#ffd27a','#f59bb0','#b9a5e8'),7,mt='#8a8f98'),(1.75,1.5,0)); group(lambda:mirror('#fffaf5',0,.76,1.8),(-1.2,1.55,0),.22); group(sew,(3.1,1.1,0),-.3); group(lambda:pl_('#ffd27a',.9,'snake',4),(-2.2,1.3,0)); group(lambda:lamp_floor(M('#e8bd6c'),M('#fff3e0'),e=1),(.75,1.6,0)); bunting((-3.4,yb-.1,2.9),(4.4,yb-.1,2.9),18,('#f59bb0','#ffd27a','#8fd0c4','#b9a5e8'),.25)
            frame((.45,yb-.04,1.85),.5,.62,M('#e2b57f'),M('#fff3d8'),['#f59bb0','#8fd0c4','#ffd27a'],0); rug((2.6,2.0),M('#fff3e2',F),M('#8fd0c4',F),True); box((-3.2,yb-.04,1.95),(1.1,.08,1.3),M('#fffaf5'),.02); box((-3.2,yb-.09,1.95),(.96,.03,1.16),E_('#cfe8f5',.9),0); box((-3.2,yb-.11,1.95),(.04,.03,1.16),M('#fffaf5'),0)
        if k==4:
            box((1,yb+.05,2.0),(12,.1,4.2),M('@zed','planks',.9),0); box((1,-1.5,-.03),(12,8,.06),M(Z,'planks',.35),0); w_=M('#fffaf5',rough=.5); box((1,yb-.02,.12),(12,.05,.24),w_,.006); box((1,yb-.03,3.55),(12,.12,.14),w_,.01)
            for x in(-3.1,-1.7): box((x,yb-.02,1.75),(1.05,.05,2.5),E_('#d8ecf6',1.0),0); tube([(x-.55,yb-.05,.45),(x-.55,yb-.05,2.4),(x-.35,yb-.05,3.0),(x,yb-.05,3.2),(x+.35,yb-.05,3.0),(x+.55,yb-.05,2.4),(x+.55,yb-.05,.45)],.045,w_); [box((x+dx,yb-.06,1.8),(.03,.03,2.6),w_,0) for dx in(-.18,.18)]; [box((x,yb-.06,z),(1.05,.03,.03),w_,0) for z in(1.1,1.8,2.5)]
            [box((x,yb-.02,1.95),(1.1,.03,2.5),w_,.01) for x in(.35,1.65,2.95,4.25)]; [box((x,yb-.035,1.95),(1.0,.03,2.4),M('@zed','planks',.9),.004) for x in(.35,1.65,2.95,4.25)]
            cyl((0,0,0),.80,.10,w_,n=60); cyl((0,0,.10),.72,.06,M('#e3bb63',metal=1,rough=.3),n=60); cyl((0,0,.10),.70,.07,M('#f8dfe3',F),n=60); group(lambda:rack(('#f59bb0','#fffaf5','#8fd0c4','#e3bb63','#b9a5e8','#c43a66'),14,mt='#e3bb63',metal=1),(1.65,1.35,0)); group(lambda:rack(('#4f7fc0','#ffd27a','#fffaf5','#3f9a80'),14,mt='#e3bb63',metal=1),(3.35,1.3,0),-.2); group(lambda:mirror('#e3bb63',1,1.0,2.25),(-1.0,1.6,0),.2); group(lambda:mann('#f3c9d2'),(-1.95,1.05,0),.3); group(lambda:mann('#8fd0c4',False),(-2.6,.75,0),.4); group(sew,(2.6,.3,0),-.9)
            for z in(.55,.95,1.35): box((.55,1.80,z),(.95,.28,.035),M('#e2b57f','wood'),.006); [squish((.22+.2*i,1.76,z+.07),(.14,.20,.10),M(['#c43a66','#ffd27a','#4f7fc0','#3f9a80'][(i+int(z*5))%4],rough=.3),.7,n=12) for i in range(4)]
            chandelier(.0,.5,2.75,.9); rug((3.0,2.4),M('#fff3e2',F),M('#e3bb63',F),True); group(lambda:pl_('#fffaf5',1.3,'monstera',3),(-3.4,1.2,0)); [rose(-1.0+.0,1.5,.0,.001,'#f59bb0')]; vase((.55,1.78,1.37),M('#f59bb0'),.8,M('#fffaf5'),M('#6fae72'))
        if k==5:
            box((1,yb+.05,2.4),(12,.1,5),M('@zed','planks',.7),0); box((1,-1.5,-.03),(12,8,.06),M(Z,'planks',.12),0); g_=M('#e3bb63',metal=1,rough=.22); w_=M('#fffaf5',rough=.3)
            for x in(-3.6,-2.05,-.5,1.05,2.6,4.15): lathe([(.17,0),(.17,.10),(.12,.16),(.105,3.0),(.16,3.12),(.18,3.25)],w_,(x,yb-.12,0),26); lathe([(.135,.16),(.14,.19),(.12,.22)],g_,(x,yb-.12,0),26,cap=False); lathe([(.12,2.93),(.15,2.98),(.12,3.02)],g_,(x,yb-.12,0),26,cap=False)
            box((1,yb-.12,3.36),(12,.42,.24),w_,.02); box((1,yb-.34,3.30),(12,.03,.04),g_,0); [curtain2(x,yb-.06,.0,3.2,1.2,'@latka',n=6) for x in(-2.8,1.85,3.4)]; 
            for x in(-1.27,.28): box((x,yb-.02,1.7),(1.15,.05,2.8),M('#e4eef0',metal=1,rough=.07),0); tube([(x-.58,yb-.05,.3),(x-.58,yb-.05,2.7),(x-.4,yb-.05,3.05),(x,yb-.05,3.15),(x+.4,yb-.05,3.05),(x+.58,yb-.05,2.7),(x+.58,yb-.05,.3)],.035,g_)
            for r_,z,h_ in((1.05,0,.10),(.88,.10,.08)): cyl((0,0,z),r_,h_,w_,n=72); lathe([(r_+.004,z+h_-.03),(r_+.012,z+h_-.015),(r_+.004,z+h_)],g_,n=72,cap=False)
            cyl((0,0,.14),.78,.02 if 0 else .045,M('#c43a66','velvet'),n=64); [squish((1.02*math.cos(a),1.02*math.sin(a),.06),(.05,)*3,E_('#ffe2a0',2.4),1,n=8) for a in np.arange(0,6.28,.262)]
            chandelier(0,.6,2.95,1.35,n=10); group(lambda:mann('#c43a66'),(-2.0,.95,0),.3); group(lambda:mann('#238a70'),(-2.75,.75,0),.4); group(lambda:mann('#5a3f9a'),(2.05,1.0,0),-.3); group(lambda:mann('#e3bb63'),(2.85,.8,0),-.4)
            lathe([(.55,0),(.58,.05),(.56,.36),(.45,.44),(.01,.44)],M('#f3a9ba','velvet'),(3.4,-.1,0),36); lathe([(.24,.4),(.20,.75),(.23,.9),(.01,.92)],M('#f3a9ba','velvet'),(3.4,-.1,0),30); [rose(3.4+.16*math.cos(i*1.05),-.1+.16*math.sin(i*1.05),.98+.05*(i%2),.17,['#fffaf5','#c43a66','#f3a9ba'][i%3]) for i in range(7)]
            for x in(-3.5,1.15): lathe([(.20,0),(.14,.08),(.11,.7),(.20,.84),(.18,.85)],w_,(x,1.15,0),22); [rose(x+.17*math.cos(i*.9),1.15+.14*math.sin(i*.9),.95+.07*(i%3),.17,['#fffaf5','#f3a9ba','#c43a66'][i%3]) for i in range(11)]
    return f
def jemne(L=.4):
    for o in list(bpy.context.scene.objects):
        if o.type!='MESH' or max(o.dimensions)<3 or len(o.data.vertices)>8: continue
        for d in list(o.modifiers): o.modifiers.remove(d)
        bm=bmesh.new(); bm.from_mesh(o.data); LL=max(L,max(o.dimensions)/40)
        for _ in range(7):
            e=[x for x in bm.edges if x.calc_length()>LL]
            if not e: break
            bmesh.ops.subdivide_edges(bm,edges=e,cuts=1,use_grid_fill=True)
        bm.to_mesh(o.data); bm.free()
        for p in o.data.polygons: p.use_smooth=False
def udelej(k,f,pref):
    new(); f(); bpy.context.view_layer.update(); jemne(); pack({pref+k:(grab(list(bpy.context.scene.objects),ao=.55),{})},pref+k)
if __name__=='__main__':
    chci=sys.argv[1:]
    for k,f in MI.items():
        if not chci or k in chci:
            try: udelej(k,f,'misto_')
            except Exception as e: import traceback; print('CHYBA',k,e); traceback.print_exc(limit=-3)
    for k in(1,2,4,5):
        if not chci or f's{k}' in chci:
            try: udelej(str(k),shop(k),'studio_')
            except Exception as e: import traceback; print('CHYBA',k,e); traceback.print_exc(limit=-3)
