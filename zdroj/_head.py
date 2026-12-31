from export import *
def new(style='soft'):
    reset('soft'); S['exp']=True; lib._m.clear()
G0=dict(head=1.62,legs=.74,eyes=.9,blush=.5,pose='bind')
NEED={}
def fresh(face='usmev'):
    g=Girl(face=face,**G0); g.h.V; g.solve()
    for s in 'lr':pass
    return g
def tag(fn,bone=None):
    b=set(bpy.context.scene.objects); r=fn()
    for o in bpy.context.scene.objects:
        if o not in b and 'bone' not in o: o['bone']=('VG' if len(o.vertex_groups)>2 else bone or 'spine')
    return r
new(); g=fresh(); h=g.h; W0=lib.bonew(h); fcen=np.array([h.V[f].mean(0) for f in h.F['body']])
ZN=float(h.pt('neck_01',h.h['neck_01']).z); zs=float(h.pt('spine_03',(0,0,.40)).z); zp=float(h.pt('pelvis',(0,0,.12)).z); zk=float(h.pt('calf_l',h.h['calf_l']).z)
def hairw(co): 
    W=np.zeros((len(co),19)); t=np.clip((co[:,2]-(ZN-.16))/.20,0,1); t=t*t*(3-2*t); W[:,3]=t; W[:,1]=1-t; return W
def skirtw(co):
    W=np.zeros((len(co),19)); t=np.clip((zp-.06-co[:,2])/(zp-zk),0,1); k=.62*t; s=1/(1+np.exp(-co[:,0]/.05)); W[:,0]=1-k; W[:,10]=k*s; W[:,13]=k*(1-s); return W
def shoew(co): W=np.zeros((len(co),19)); W[:,12]=co[:,0]>0; W[:,15]=co[:,0]<=0; return W
BF.update(hair=hairw,skirt=skirtw,shoe=shoew)
models={}; HID={}
def item(k,fn,occ=None):
    new(); g=fresh(); g.hide=[]; g._sk=None; g._belt=False; fn(g)
    if g._sk and not g._belt: tag(lambda:g.belt(g._sk,r=.0085),'pelvis')
    HID[k]=[bool(any(f(Vector(c)) for f in g.hide)) for c in fcen]
    models[k]=(grab(list(bpy.context.scene.objects),skin=True,ao=.16),{}); print(k,sum(len(o['idx']) for o in models[k][0].values()),flush=True)
m,m2,m3='@main','@second','@accent'
T=lambda g,*a,**q:tag(lambda:g.top(*a,**q));
LO=lambda g,*a,**q:tag(lambda:g.lower(*a,**q)); 
def SK(g,mat,**q): g._sk=getattr(g,'_sk',None) or mat; return tag(lambda:g.skirt(mat,n=q.pop('n',120),rows=q.pop('rows',14),**q),'skirt')
A={}
A['tee']=lambda g:T(g,M(m,F),.55,.03,'crew',.012,5,loose=.06)
A['sweater']=lambda g:T(g,M(m,'knit'),1.9,.01,'crew',.016,6,loose=.14)
A['turtle']=lambda g:T(g,M(m,'knit'),1.88,.03,'turtle',.012,5,loose=.06)
A['blouse']=lambda g:T(g,M(m,'satin'),1.75,.05,'v',.009,4,loose=.05)
def shirt(g): T(g,M(m,F),1.85,.05,'crew',.009,4,loose=.05); tag(lambda:g.collar(M(m,F))); tag(lambda:g.buttons(M(m2),[.40,.33,.26,.19],.014))
A['shirt']=shirt
A['tank']=lambda g:T(g,M(m,F),None,.05,'square',.008,3)
def jk(g,hem,loose,mt,col=False,btn=True):
    T(g,mt,1.75,hem,'crew',.021,6,open_=.045,thick=.006,loose=loose); 
    tag(lambda:g.lapels(M(m2,F)))
A['blazer']=lambda g:jk(g,-.03,.2,M(m,F)); A['cropjacket']=lambda g:jk(g,.06,.10,M(m,rough=.4)); A['coat']=lambda g:(jk(g,-.09,.32,M(m,'knit')))
A['cardigan']=lambda g:(T(g,M(m,'knit'),1.85,-.02,'crew',.021,6,open_=.05,thick=.007,loose=.16),tag(lambda:g.buttons(M(m2),[.0],.0)) if 0 else None)
A['wide']=lambda g:LO(g,M(m,F),wide=.05,off=.009); A['slim']=lambda g:LO(g,M(m,F),wide=.008,off=.008); A['shorts']=lambda g:LO(g,M(m,F),hem=-.20,wide=.05,off=.011)
A['pleat']=lambda g:SK(g,M(m,'plain'),z1=-.19,flare=.11,pleats=16,amp=.12,n=160); A['mini']=lambda g:SK(g,M(m,F),z1=-.17,flare=.07); A['midi']=lambda g:SK(g,M(m,F),z1=-.42,flare=.15,pleats=10,amp=.09)
def sund(g): x=M(m,F); T(g,x,.35,.12,'v',.010,3); SK(g,x,z1=-.31,flare=.17,pleats=12,amp=.09); tag(lambda:g.belt(M(m2),r=.011),'pelvis')
def gown(g): x=M(m,'satin'); T(g,x,None,.12,'square',.008); SK(g,x,z1=-.70,flare=.20,pleats=9,amp=.08,curve=1.5,rows=18); tag(lambda:g.belt(M(m2,metal=1,rough=.3),r=.008),'pelvis')
def slip(g): x=M(m,'satin'); T(g,x,None,.12,'v',.008); SK(g,x,z1=-.25,flare=.07); tag(lambda:g.belt(M(m2,'satin'),r=.009),'pelvis')
def swd(g): x=M(m,'knit'); T(g,x,1.88,.12,'turtle',.013,5); SK(g,x,z1=-.18,flare=.06,off=.014); tag(lambda:g.belt(M(m2),r=.011,buckle=M('#d9b45a',metal=1,rough=.3)),'pelvis')
A['sundress']=sund; A['gown']=gown; A['slip']=slip; A['knitdress']=swd
def jump(g): x=M(m,F); T(g,x,None,.12,'v',.010); LO(g,x,wide=.05,off=.010); tag(lambda:g.belt(M(m2),r=.012,buckle=M('#d9b45a',metal=1,rough=.3)),'pelvis')
A['jumpsuit']=jump
SH=lambda g,*a,**q:tag(lambda:g.shoes(*a,**q),'shoe')
A['sneakers']=lambda g:SH(g,M(m),M('#ffffff')); A['loafers']=lambda g:SH(g,M(m,rough=.25),M('#2a1a16'),sock=M(m2,'knit')); A['boots']=lambda g:SH(g,M(m,rough=.4),M('#2a1a16'),'boot'); A['flats']=lambda g:SH(g,M(m,'satin'),kind='pump')
for k,f in A.items(): item(k,f)
# doplňky na hlavu -------------------------------------------------
def headitem(k,fn):
    new(); g=fresh(); g.body(); b=set(bpy.context.scene.objects); fn(g); ob=[o for o in bpy.context.scene.objects if o not in b]
    for o in ob:
        if 'bone' not in o: o['bone']='head'
    HID[k]=[False]*len(fcen); models[k]=(grab(ob,skin=True,ao=.12),{}); print(k,flush=True)
def HP(g,v): return g.Hd()@(g.fO+Vector(v))
def beret(g):
    R=g.Hd()@Matrix.Translation(g.fO+Vector((.018,.012,.088)))@Matrix.Rotation(-.22,4,'Y')@Matrix.Rotation(-.12,4,'X')
    o=lathe([(.082,-.012),(.098,0),(.118,.016),(.118,.032),(.095,.050),(.05,.060),(.004,.062)],M(m,'knit'),cap=False); o.matrix_world=R; o=squish((0,0,0),(.012,.012,.03),M(m),1); o.matrix_world=R@Matrix.Translation((0,0,.068))
def straw(g):
    R=g.Hd()@Matrix.Translation(g.fO+Vector((0,.010,.078)))@Matrix.Rotation(.10,4,'X')
    lathe([(.175,-.010),(.178,-.006),(.14,.000),(.101,.004),(.098,.03),(.092,.058),(.07,.074),(.004,.080)],M(m,'knit'),cap=False).matrix_world=R; lathe([(.1025,.004),(.1035,.008),(.1015,.026),(.0985,.028)],M(m2,'satin'),cap=False).matrix_world=R
def bow(g):
    R=g.Hd()@Matrix.Translation(g.fO+Vector((.062,-.02,.088)))@Matrix.Rotation(.55,4,'Y')
    for sg in(1,-1): o=squish((0,0,0),(.055,.022,.042),M(m,'satin'),.8); o.matrix_world=R@Matrix.Translation((sg*.030,0,0))@Matrix.Rotation(sg*-.25,4,'Y')
    o=squish((0,0,0),(.02,.028,.022),M(m2,'satin'),.7); o.matrix_world=R
def glasses(g):
    for sg in(1,-1):
        p,n=g.on(sg*(g.eyex+.001),g.eyez); C=p+n*.013; a=n.cross(Vector((0,0,1))).normalized(); b=a.cross(n); r=.0275; H=g.Hd(); tube([H@(C+a*r*math.cos(t)+b*r*math.sin(t)) for t in np.linspace(0,2*math.pi,15)[:-1]],.0024,M(m,rough=.25),cyclic=True)
        e=H@(C+a*r*(1 if (a.x>0)==(sg>0) else -1)); tube([e,H@(g.fO+Vector((sg*g.frx*1.03,-.03,g.eyez+.004))),H@(g.fO+Vector((sg*g.frx*1.05,0,g.eyez))),H@(g.fO+Vector((sg*g.frx*1.03,.02,g.eyez-.012)))],.002,M(m,rough=.25))
        if sg>0: L0=H@(C+a*r*(-1 if a.x>0 else 1))
        else: tube([L0,L0.lerp(H@(C+a*r*(1 if a.x>0 else -1)),.33)+Vector((0,-.004,.004)),L0.lerp(H@(C+a*r*(1 if a.x>0 else -1)),.66)+Vector((0,-.004,.004)),H@(C+a*r*(1 if a.x>0 else -1))],.0022,M(m,rough=.25))
def ear(g):
    for sg in(1,-1):
        q=HP(g,(sg*g.frx*1.10,.0,-.062)); squish(q,(.013,.013,.013),M(m,metal=1,rough=.25),1); squish(q+Vector((0,0,-.024)),(.018,.010,.026),M(m,metal=1,rough=.25),1)
for k,f in dict(beret=beret,strawhat=straw,bow=bow,glasses=glasses,earrings=ear).items(): headitem(k,f)
def neck(g): tag(lambda:g.necklace(M(m,metal=1,rough=.25),z=.435,pend=M(m2,rough=.2)),'spine')
item('necklace',neck)
def scarf(g):
    def f():
        c=g.h.pt('neck_01',g.h.h['neck_01']); n=16
        for k,(R,z) in enumerate(((.078,.000),(.074,.026))): tube([c+Vector((R*math.cos(a),R*.95*math.sin(a)-.012,z-.012+.006*math.sin(a*3+k))) for a in[2*math.pi*i/n for i in range(n)]],.026,M(m,'knit'),cyclic=True)
        o=squish(c+Vector((.045,-.115,-.11)),(.062,.026,.20),M(m,'knit'),.45); o=squish(c+Vector((.045,-.112,-.205)),(.064,.028,.022),M(m2,'knit'),.5)
    tag(f,'spine')
item('scarf',scarf)
