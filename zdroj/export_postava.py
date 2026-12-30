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
    new(); g=fresh(); g.hide=[]; fn(g)
    HID[k]=[bool(any(f(Vector(c)) for f in g.hide)) for c in fcen]
    models[k]=(grab(list(bpy.context.scene.objects),skin=True,ao=.16),{}); print(k,sum(len(o['idx']) for o in models[k][0].values()),flush=True)
m,m2,m3='@main','@second','@accent'
T=lambda g,*a,**q:tag(lambda:g.top(*a,**q)); LO=lambda g,*a,**q:tag(lambda:g.lower(*a,**q)); SK=lambda g,*a,**q:tag(lambda:g.skirt(*a,n=q.pop('n',120),rows=q.pop('rows',14),**q),'skirt')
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
# vlasy ---------------------------------------------------------------
def hairs(k,kind,L,**q):
    new(); g=fresh(); 
    b=set(bpy.context.scene.objects); g.hairc='#808080'; g.body(); body=[o for o in bpy.context.scene.objects if o not in b]; b2=set(bpy.context.scene.objects); g.hair(kind,L,n=q.pop('n',56),**q)
    ob=[o for o in bpy.context.scene.objects if o not in b2]
    for o in ob: o['bone']='hair'
    # skrýt hlavu pro AO: přidat jako okluzi
    p=grab(ob+[],skin=True,ao=.10); 
    models['hair_'+k]=(p,{}); print('hair',k,sum(len(o['idx']) for o in p.values()),flush=True)
_t=lib.tube
def tube2(pts,r,mat,taper=None,flat=1,tilt=0,res=8,cyclic=False,noink=False): return _t(pts,r*(1.32 if r<.013 and r>.009 else 1),mat,taper,flat,tilt,res,cyclic,noink)
lib.tube=tube2
hairs('long','long',.30,wave=.016); hairs('wavy','long',.24,wave=.034,vol=1.2); hairs('bob','bob',.10,wave=.004); hairs('fringe','fringe',.24); hairs('pony','pony',.30); hairs('short','bob',.045,wave=.002)
lib.tube=_t
# hlavy ------------------------------------------------------------------
for f in('usmev','knoflik'):
    new(); g=fresh(f); g.hide=[lambda c:c.z>-.6]; g.skin='#e9ae8a'; g.brow='@brow'; g.body(); ob=[o for o in bpy.context.scene.objects if not o.name.startswith('body')]
    for o in ob:
        if 'bone' not in o: o['bone']='head'
        if o.name.startswith('head'): o['bl']=1
    piv={'eye_l':HP(g,(g.eyex,-.08,g.eyez)),'eye_r':HP(g,(-g.eyex,-.08,g.eyez)),'mouth':HP(g,(0,-.09,g.mz))}
    models['face_'+f]=(grab(ob,skin=True,ao=.06),{}); PIV=piv; print(f,flush=True)
# tělo ---------------------------------------------------------------------
new(); g=fresh(); keep=[i for i,c in enumerate(fcen) if not(c[2]>.605 or(c[2]>.535 and c[1]<-.05) or(c[2]>.56 and c[1]<-.02 and abs(c[0])>.035))]
Fb=[h.F['body'][i] for i in keep]; bits=list(HID); 
mask=np.zeros(len(fcen),dtype=np.uint32)
for b,k in enumerate(bits): mask|=np.array(HID[k],dtype=np.uint32)<<np.uint32(b)
ids=sorted({a for f in Fb for a in f}); mp={a:i for i,a in enumerate(ids)}; P=g.h.P[ids]; me=bpy.data.meshes.new('b'); me.from_pydata(P.tolist(),[],[[mp[a] for a in f] for f in Fb]); me.update()
nr=np.array([v.normal for v in me.vertices]); tri=[];fm=[]
for i,f in zip(keep,Fb):
    q=[mp[a] for a in f]
    for a in range(1,len(q)-1): tri.append((q[0],q[a],q[a+1])); fm.append(mask[i])
W=np.zeros((len(ids),19)); W[:,:16]=lib.bonew(h)[ids]; W[W.sum(1)<1e-5,0]=1; si=np.argsort(-W,1)[:,:4]; sw=np.take_along_axis(W,si,1); sw/=sw.sum(1)[:,None]
bv=BVHTree.FromPolygons([tuple(x) for x in P],[[mp[a] for a in f] for f in Fb]); A_=np.ones(len(ids))
for i in range(len(ids)):
    n=Vector(nr[i]); p=Vector(P[i])+n*.004; a=n.orthogonal().normalized(); b=n.cross(a); q=0
    for d in DIRS:
        hit=bv.ray_cast(p,a*d[0]+b*d[1]+n*d[2],.1); q+=(1-.6*hit[3]/.1) if hit[0] is not None else 0
    A_[i]=1-q/18
spec=json.dumps(dict(c='@skin',k='skin',r=.5,m=0,e=0)); models['body']=({spec:dict(pos=np.stack([P[:,0],P[:,2],-P[:,1]],1),nrm=np.stack([nr[:,0],nr[:,2],-nr[:,1]],1),ao=A_,bl=None,idx=np.array(tri),si=si,sw=sw,fm=np.array(fm))},{})
J=lambda n:(lambda v:[round(v.x,4),round(v.z,4),round(-v.y,4)])(g.h.pt(n,g.h.h[n]))
bones=dict(pelvis=J('pelvis'),spine=J('spine_01'),neck=J('neck_01'),head=J('head'))
for s in 'lr': bones.update({'arm_'+s:J('upperarm_'+s),'fore_'+s:J('lowerarm_'+s),'hand_'+s:J('hand_'+s),'thigh_'+s:J('thigh_'+s),'calf_'+s:J('calf_'+s),'foot_'+s:J('foot_'+s)})
for k,v in PIV.items(): bones[k]=[round(v.x,4),round(v.z,4),round(-v.y,4)]
tip={s:(lambda v:[round(v.x,4),round(v.z,4),round(-v.y,4)])(g.h.pt('hand_'+s,g.h.t['hand_'+s])) for s in 'lr'}
models['body'][1].update(bones=bones,order=lib.BN+['eye_l','eye_r','mouth'],bits=bits,tip=tip)
# tašky: počátek v úchopu, bez kostry
def rigid(k,fn): new(); fn(); models[k]=(grab(list(bpy.context.scene.objects),ao=.12),{})
def hb(): q=Vector((0,0,-.175)); squish(q,(.21,.085,.155),M(m,rough=.45),.28); tube([q+Vector((-.062,0,.07)),q+Vector((-.062,0,.175)),q+Vector((.062,0,.175)),q+Vector((.062,0,.07))],.0065,M(m2,metal=1,rough=.3)); squish(q+Vector((0,-.043,.025)),(.028,.012,.02),M(m2,metal=1,rough=.3),.5)
def tote(): 
    squish((0,0,-.27),(.26,.07,.25),M(m,F),.22); 
    for s in(-1,1): tube([(-.07,s*.018,-.16),(-.06,s*.012,.01),(.06,s*.012,.01),(.07,s*.018,-.16)],.006,M(m2))
    squish((0,-.036,-.27),(.09,.01,.09),M(m2),.9)
def clutch(): squish((0,0,-.05),(.19,.035,.10),M(m,'satin'),.2); squish((0,-.02,-.03),(.03,.01,.02),M(m2,metal=1,rough=.3),.6)
rigid('handbag',hb); rigid('tote',tote); rigid('clutch',clutch)
assert len(bits)<=32,len(bits)
pack(models,'postava')
