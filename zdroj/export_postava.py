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
# ================= nové střihy =================
def Pp(p): return CUR[0].h.pt('pelvis',Vector(p))
def Ps(p): return CUR[0].h.pt('spine_03',Vector(p))
CUR=[None]; _item=item; _head=headitem
def item(k,fn):
    def f(g): CUR[0]=g; fn(g)
    _item(k,f)
def headitem(k,fn):
    def f(g): CUR[0]=g; fn(g)
    _head(k,f)
def sleevew(co):
    h_=fresh_h; W=np.zeros((len(co),19))
    for i,p in enumerate(co):
        s='l' if p[0]>0 else 'r'; k=4 if s=='l' else 7; a,b,c=[np.array(h_.pt(q+'_'+s,h_.h[q+'_'+s])) for q in('upperarm','lowerarm','hand')]
        t=np.dot(p-a,b-a)/np.dot(b-a,b-a); u=np.dot(p-b,c-b)/np.dot(c-b,c-b); sp=np.clip(.55-t*2.2,0,.8); f=np.clip(u*3+.5,0,1); f=f*f*(3-2*f); W[i,1]=sp; W[i,k]=(1-sp)*(1-f); W[i,k+1]=(1-sp)*f
    return W
fresh_h=h
def ballw(co): W=skirtw(co); W[:,10]*=.4; W[:,13]*=.4; W[:,0]=1-W[:,10]-W[:,13]; return W
BF.update(sleeve=sleevew,ball=ballw)
def loft(rings,mat,closed=True,thick=.004,sub=0):
    n=len(rings[0]); v=[p for r in rings for p in r]; q=[]
    for i in range(len(rings)-1):
        for j in range(n if closed else n-1): q.append((i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n))
    o=mesh(v,q,mat)
    if thick>.002: s=o.modifiers.new('so','SOLIDIFY'); s.thickness=thick
    if sub: x=o.modifiers.new('ss','SUBSURF'); x.levels=x.render_levels=sub
    return o
def sleeves(g,mat,prof,waves=0,amp=.0,n=36,hide=True,sides=('l','r')):
    """prof: [(t,r)] t 0..1 paže, 1..2 předloktí"""
    def f():
        for s in sides:
            sg=1 if s=='l' else -1; rings=[]; T_=np.linspace(prof[0][0],prof[-1][0],max(8,int((prof[-1][0]-prof[0][0])*13)))
            for t in T_:
                r=np.interp(t,[a for a,_ in prof],[b for _,b in prof]); p,d=g.arm(s,t); a=d.cross(Vector((0,1,0))).normalized(); b=d.cross(a); u=(t-prof[0][0])/(prof[-1][0]-prof[0][0]); L=[]
                if t>.75 and t<1.25: d2=g.arm(s,.5)[1].lerp(g.arm(s,1.5)[1],(t-.75)/.5).normalized(); a=d2.cross(Vector((0,1,0))).normalized(); b=d2.cross(a)
                for j in range(n): q=2*math.pi*j/n; rr=r*(1+amp*u*math.sin(q*waves)); L.append(g.h.pt('upperarm_'+s,p+(a*math.cos(q)+b*math.sin(q))*rr))
                rings.append(L if sg>0 else L[::-1])
            loft(rings,mat)
        t0,t1=prof[0][0],prof[-1][0]
        if hide:
            for s in sides:
                sg=1 if s=='l' else -1; p0,d0=g.arm(s,max(.12,t0+.06)); p1,d1=g.arm(s,t1-.10)
                g.hide.append(lambda c,sg=sg,p0=p0,d0=d0,p1=p1,d1=d1:c.x*sg>.13 and c.z<.56 and (c-p0).dot(d0)>0 and (c-p1).dot(d1)<0 and c.x*sg>.15)
    tag(f,'sleeve')
PUFF=[(.02,.050),(.14,.088),(.32,.098),(.46,.070),(.52,.052)]; PUFFL=[(.02,.050),(.14,.088),(.32,.098),(.50,.074),(.62,.049),(1.2,.043),(1.9,.034)]; BELL=[(.06,.058),(.6,.055),(1.1,.056),(1.5,.075),(1.92,.115)]; BISH=[(.05,.058),(.6,.060),(1.2,.070),(1.65,.078),(1.85,.048),(1.93,.036)]; FLUT=[(.0,.060),(.15,.085),(.34,.118)]; SHORT=[(.04,.060),(.3,.058),(.48,.060)]
def k_ne(mat): return not any(n_ in str(getattr(mat,'name',mat)) for n_ in('tulle',))
def sk2(g,mat,z0,z1,r0,r1,waves=0,amp=0,curve=1.,n=120,rows=12,bone='skirt',hilo=0,gap=0,off=.012,hide=True,thick=.004,front=None):
    """volán/kolo sukně: poloměr = pas + r"""
    h_=g.h; w=ell(h_,.125); rings=[]
    if z0==.125 and k_ne(mat): g._sk=g._sk or mat
    for i in range(rows+1):
        t=i/rows; L=[]
        for j in range(n if not gap else n+1):
            a=(-math.pi/2+gap+(2*math.pi-2*gap)*j/n) if gap else 2*math.pi*j/n; zz=z1+hilo*max(0,-math.sin(a))**1.5; z=z0+(zz-z0)*t; b=ell(h_,max(z,0.)); R=r0+(r1-r0)*t**curve; k=1+amp*t**.7*math.sin(a*waves)
            rx=(max(b[0],w[0]+R)+off)*k; ry=(max(b[1],w[1]+R)+off*1.2)*k; L.append(Pp((rx*math.cos(a),b[2]*min(1,t*2)+w[2]*(1-min(1,t*2))+ry*math.sin(a),z)))
        rings.append(L)
    o=tag(lambda:loft(rings,mat,not gap,thick),bone)
    if hide and not gap: g.hide.append(lambda c:max(z1+hilo+.05,-.36)<c.z<z0-.015 and abs(c.x)<.21)
def surf(g,x,z,off=.02):
    q=g.bvh_t.ray_cast(Vector((x,-1,z)),Vector((0,1,0))); return g.h.pt('spine_03' if z>.2 else 'pelvis',q[0]+Vector((0,-off,0))),q[1]
def ribbon(g,p,s,mat,mat2=None,bone='spine',tails=True):
    def f():
        for sg in(1,-1): squish(p+Vector((sg*s*.5,0,0)),(s,s*.38,s*.72),mat,.8,(0,-sg*.3,0))
        squish(p,(s*.34,s*.5,s*.36),mat2 or mat,.7)
        if tails:
            for sg in(1,-1): squish(p+Vector((sg*s*.28,0,-s*.85)),(s*.30,s*.14,s*1.3),mat,.4,(0,sg*.18,0))
    tag(f,bone)
def corset(g,mat,neck='straight',hem=.12,off=.008): T(g,mat,None,hem,neck,off,3)
def strapless(g,mat,hem=.12,off=.008,zt=.372):
    # korzet bez ramínek
    def keep(c): return hem<c.z<zt and abs(c.x)<.17
    tag(lambda:garment(g.h,mat,keep,[((0,0,hem),(0,0,1),lambda c:abs(c.x)<.24 and c.z<.3),((0,0,zt),(0,0,1),lambda c:abs(c.x)<.24 and c.z>.3),((.158,0,.3),(1,0,0),lambda c:c.x>.1 and c.z>.25),((-.158,0,.3),(1,0,0),lambda c:c.x<-.1 and c.z>.25)],off,3,.005)); g.hide.append(lambda c:abs(c.x)<.125 and hem+.02<c.z<zt-.03)
def strapsS(g,mat,r=.006,wide=0):
    def f():
        for sg in(1,-1):
            pts=[]; 
            for (x,z,back) in((.075,.375,0),(.078,.44,0),(.082,.50,0),(.085,.545,1),(.080,.50,2),(.074,.42,2),(.07,.36,2)):
                d=1 if back<2 else -1
                if back==1: q=Vector((sg*x,.012,.548))
                else:
                    hit=g.bvh_t.ray_cast(Vector((sg*x,-d*1,z)),Vector((0,d,0)))[0]; q=hit+Vector((0,-d*.007,.0))
                pts.append(Ps(q))
            tube(pts,r,mat)
    tag(f,'spine')
def furtrim(g,z,r,mat,extra=0.,bone='skirt',R=None):
    w=ell(g.h,.125); b=ell(g.h,max(z,0)); rx=max(b[0],w[0]+extra)+.012; ry=max(b[1],w[1]+extra)+.014
    tag(lambda:tube([Pp((rx*math.cos(a),b[2]+ry*math.sin(a),z)) for a in[2*math.pi*k/26 for k in range(26)]],r,mat,cyclic=True),bone)
def cuffs(g,mat,t=1.88,r=.036,th=.012):
    def f():
        for s in 'lr':
            p,d=g.arm(s,t); a=d.orthogonal().normalized(); b=d.cross(a); tube([g.h.pt('lowerarm_'+s,p+(a*math.cos(q)+b*math.sin(q))*r) for q in[2*math.pi*k/12 for k in range(12)]],th,mat,cyclic=True)
    tag(f,'sleeve')
def neckring(g,R,z,r,mat,tilt=.0,y=-.012):
    c=g.h.h['neck_01']; tag(lambda:tube([g.h.pt('neck_01',Vector(c)+Vector((R*math.cos(a),R*.95*math.sin(a)+y,z+tilt*math.sin(a)))) for a in[2*math.pi*k/18 for k in range(18)]],r,mat,cyclic=True),'spine')
def pocket(g,x,z,w,hh,mat,off=.014): 
    p,n=surf(g,x,z,off); tag(lambda:squish(p,(w,.012,hh),mat,.25),'spine' if z>.14 else 'skirt')
def logo(g,mat,z=.36,s=.06,off=.018,kind=0):
    p,n=surf(g,0,z,off)
    def f():
        if kind==0: squish(p,(s,.008,s),mat,1)
        if kind==1: [squish(p+Vector((sg*s*.24,0,s*.12)),(s*.62,.010,s*.62),mat,1) for sg in(1,-1)]; squish(p+Vector((0,.001,-s*.18)),(s*.62,.010,s*.62),mat,.55 if 0 else 1,(0,.785,0))
        if kind==2: 
            for i in range(5): a=math.pi/2+i*1.2566; squish(p+Vector((math.cos(a)*s*.3,0,math.sin(a)*s*.3)),(s*.52,.009,s*.24),mat,1,(0,-a,0))
            squish(p+Vector((0,-.002,0)),(s*.4,.010,s*.4),mat,1)
    tag(f,'spine')
SAT=lambda:M(m,'satin'); FA=lambda:M(m,F); KN=lambda:M(m,'knit'); GOLD=lambda c='@second':M(c,metal=1,rough=.28)
B={}
# --- svršky
B['tee_big']=lambda g:(T(g,FA(),.85,-.04,'crew',.016,7,loose=.26),logo(g,M(m2),.34,.085,.030,2))
B['tee_heart']=lambda g:(T(g,FA(),.55,.03,'crew',.012,5,loose=.06),logo(g,M(m2),.35,.075,.020,1))
B['tee_crop']=lambda g:(T(g,FA(),.5,.17,'crew',.013,5,loose=.05),)
B['sport_top']=lambda g:(T(g,FA(),None,.24,'square',.006,2),)
B['cami']=lambda g:(strapless(g,SAT(),.04,.008,.38),strapsS(g,M(m2,'satin'),.004))
B['corset']=lambda g:(strapless(g,M(m,'satin'),.07,.010,.385),tag(lambda:[tube([surf(g,sg*.022,z,.014)[0],surf(g,0,z-.012,.017)[0],surf(g,-sg*.022,z-.024,.014)[0],surf(g,-sg*.022,z-.024,.012)[0]],.0028,M(m2)) for z in(.34,.30,.26,.22,.18) for sg in(1,-1)],'spine'))
def offsh(g):
    strapless(g,FA(),.04,.009,.385); w=[]; 
    rings=[]
    for i,(z,R) in enumerate(((.415,0),(.38,.012),(.335,.032))):
        L=[]
        for j in range(96): a=2*math.pi*j/96; k=1+.05*(i/2)*math.sin(a*14); L.append(Ps(((.168+R)*k*math.cos(a),-.012+(.098+R)*k*math.sin(a),z)))
        rings.append(L)
    tag(lambda:loft(rings,FA()),'spine'); sleeves(g,FA(),[(.16,.054),(.40,.066),(.62,.082)],9,.10)
B['offshoulder']=offsh
B['puff_blouse']=lambda g:(T(g,FA(),.24,.05,'square',.009,3),sleeves(g,FA(),PUFF),tag(lambda:g.buttons(M(m2),[.36,.29,.22,.15],.014)))
B['bow_blouse']=lambda g:(T(g,SAT(),.24,.05,'crew',.009,4),sleeves(g,SAT(),BISH),ribbon(g,surf(g,0,.445,.03)[0],.062,SAT(),M(m2,'satin')))
B['ruffle_blouse']=lambda g:(T(g,FA(),.24,.05,'crew',.009,4),sleeves(g,FA(),FLUT,8,.09),neckring(g,.052,.018,.012,FA()),[tag(lambda i=i:squish(surf(g,0,.42-i*.05,.022)[0],(.075-.006*i,.03,.034),FA(),.9),'spine') for i in range(5)])
B['peplum']=lambda g:(T(g,FA(),.45,.12,'v',.009,4),sk2(g,FA(),.125,.01,.0,.075,10,.05,rows=5,hide=False),tag(lambda:g.belt(M(m2),r=.008),'pelvis'))
def vest(g):
    T(g,M(m2,F),1.85,.05,'crew',.008,4,loose=.05); tag(lambda:g.collar(M(m2,F))); T(g,M(m,'knit'),None,.0,'v',.018,6,loose=.12)
B['vest_shirt']=vest
def hoodie(g):
    T(g,M(m,'knit'),1.9,-.02,'crew',.019,7,loose=.24); pocket(g,0,.10,.17,.085,M(m,'knit'),.040); neckring(g,.066,-.006,.021,M(m,'knit'),-.02,.004)
    tag(lambda:[tube([surf(g,sg*.03,.455,.028)[0],surf(g,sg*.032,.42,.030)[0],surf(g,sg*.034,.38,.030)[0],surf(g,sg*.034,.34,.030)[0]],.0035,M(m2)) for sg in(1,-1)],'spine')
    c=Vector(g.h.h['neck_01']); tag(lambda:squish(g.h.pt('neck_01',c+Vector((0,.085,-.035))),(.20,.075,.12),M(m,'knit'),.8),'spine')
B['hoodie']=hoodie
B['sweatshirt']=lambda g:(T(g,M(m,'knit'),1.9,-.01,'crew',.018,7,loose=.2),logo(g,M(m2),.35,.10,.032,0))
B['sweater_big']=lambda g:(T(g,KN(),1.9,-.06,'crew',.022,8,loose=.3),neckring(g,.060,.0,.013,KN()),logo(g,M(m2),.34,.085,.036,1))
def xmas(g):
    T(g,KN(),1.9,-.01,'crew',.018,6,loose=.18); neckring(g,.056,.004,.012,M(m2,'knit')); cuffs(g,M(m2,'knit'),1.86,.036,.009)
    p,n=surf(g,0,.33,.030); tag(lambda:[squish(p+Vector((0,-.002*i,-.035+.032*i)),(.10-.028*i,.012,.045),M('#4f9a62'),.6) for i in range(3)]+[squish(p+Vector((x,-.012,z)),(.014,.014,.014),M('#ffd27a'),1) for x,z in((0,.052),(-.025,-.035),(.028,-.03),(0,.0),(-.012,.02))],'spine')
B['xmas_sweater']=xmas
def pyj(g):
    T(g,FA(),1.8,-.01,'crew',.016,6,loose=.2); tag(lambda:g.collar(M(m2,F))); cuffs(g,M(m2,F),1.76,.042,.006); tag(lambda:g.buttons(M(m2),[.40,.31,.22,.13],.030)); pocket(g,.06,.33,.055,.06,M(m,F),.026)
B['pj_top']=pyj
B['wrap_top']=lambda g:(T(g,SAT(),1.2,.06,'v',.010,4,loose=.03),tag(lambda:g.belt(M(m2,'satin'),z=.12,r=.010),'pelvis'))
B['halter']=lambda g:(strapless(g,M(m,'satin'),.06,.009,.375),tag(lambda:[tube([surf(g,sg*.065,.365,.012)[0],surf(g,sg*.055,.42,.012)[0],surf(g,sg*.04,.47,.012)[0],g.h.pt('neck_01',Vector(g.h.h['neck_01'])+Vector((sg*.052,-.02,.01)))],.011,M(m,'satin')) for sg in(1,-1)],'spine'))
B['tie_shirt']=lambda g:(shirt(g),tag(lambda:(squish(surf(g,0,.452,.030)[0],(.026,.018,.024),M(m3,'satin'),.6),squish(surf(g,0,.35,.026)[0],(.040,.010,.19),M(m3,'satin'),.5)),'spine'))
# --- bundy
def dlouhy(g,mt,z1,flare,belt=True,fur=False,hem=.0,puff=False):
    T(g,mt,1.8,.08,'crew',.023,6,open_=.05,thick=.006,loose=.12); sk2(g,mt,.13,z1,.012,flare,0,0,gap=.30,off=.026,hide=False,thick=.006)
    if fur: 
        neckring(g,.082,-.012,.034,M(m2,'fur'),-.02); cuffs(g,M(m2,'fur'),1.78,.044,.019)
    else: tag(lambda:g.lapels(M(m2,F)))
    if belt: tag(lambda:g.belt(M(m2),z=.13,r=.013,buckle=M('#d9b45a',metal=1,rough=.3)),'pelvis')
B['trench']=lambda g:dlouhy(g,FA(),-.34,.13); B['longcoat']=lambda g:dlouhy(g,KN(),-.40,.10,False); B['furcoat']=lambda g:dlouhy(g,M(m,'velvet'),-.30,.13,False,True); B['robe']=lambda g:dlouhy(g,M(m,'fur'),-.30,.09)
def puffer(g):
    T(g,M(m,'puffer'),1.86,.0,'crew',.034,7,open_=.02,thick=.010,loose=.26); neckring(g,.076,-.002,.027,M(m,'puffer'),-.01); tag(lambda:tube([surf(g,0,z,.055 if z<.4 else .05)[0] for z in(.46,.36,.24,.12,.02)],.005,M(m2,metal=1,rough=.3)),'spine')
B['puffer']=puffer
B['furjacket']=lambda g:(T(g,M(m,'fur'),1.8,.04,'crew',.036,7,open_=.05,thick=.010,loose=.16),neckring(g,.082,-.01,.034,M(m,'fur'),-.02))
def biker(g):
    T(g,M(m,rough=.32),1.82,.07,'crew',.021,5,open_=.05,thick=.007,loose=.1); tag(lambda:g.lapels(M(m,rough=.32))); cuffs(g,M(m2,metal=1,rough=.3),1.76,.040,.004); tag(lambda:[squish(surf(g,sg*.095,.42,.030)[0],(.012,.010,.012),GOLD(),1) for sg in(1,-1)]+[tube([surf(g,sg*.06,.19,.030)[0],surf(g,sg*.075,.185,.030)[0],surf(g,sg*.09,.18,.028)[0],surf(g,sg*.1,.175,.026)[0]],.0035,GOLD()) for sg in(1,-1)],'spine')
B['biker']=biker
def denim(g):
    T(g,M(m,'denim'),1.8,.07,'crew',.021,5,open_=.045,thick=.007,loose=.1); tag(lambda:g.collar(M(m,'denim'))); [pocket(g,sg*.085,.34,.05,.05,M(m,'denim'),.026) for sg in(1,-1)]; tag(lambda:[squish(surf(g,sg*.085,.352,.036)[0],(.009,.008,.009),GOLD(),1) for sg in(1,-1)],'spine')
B['denim']=denim
B['bolero']=lambda g:(T(g,KN(),1.5,.27,'crew',.022,5,open_=.075,thick=.007),)
B['tuxedo']=lambda g:(T(g,FA(),1.78,-.05,'crew',.021,6,open_=.045,thick=.006,loose=.2),tag(lambda:g.lapels(M(m2,'satin'))),tag(lambda:squish(surf(g,.085,.36,.026)[0],(.032,.010,.016),M(m3),.4),'spine'))
B['sport_jacket']=lambda g:(T(g,FA(),1.85,.03,'crew',.021,6,open_=.03,thick=.006,loose=.16),neckring(g,.062,.004,.016,M(m2,'knit')),cuffs(g,M(m2,'knit'),1.82,.036,.010),furtrim(g,.03,.012,M(m2,'knit'),.02,'pelvis') if 0 else None)
B['varsity']=lambda g:(T(g,FA(),.24,.05,'crew',.022,6,open_=.04,thick=.007,loose=.14),sleeves(g,M(m2,rough=.4),[(.02,.064),(.5,.064),(1.2,.056),(1.85,.040)]),cuffs(g,M(m,'knit'),1.86,.036,.010),neckring(g,.062,.004,.015,M(m,'knit')),logo(g,M(m2),.36,.0001,.030,0),tag(lambda:squish(surf(g,.075,.36,.030)[0],(.045,.010,.05),M(m3),.5),'spine'))
# --- spodky
B['flares']=lambda g:LO(g,M(m,'denim'),wide=.075,off=.007)
B['jeans']=lambda g:(LO(g,M(m,'denim'),wide=.014,off=.008),)
B['joggers']=lambda g:(LO(g,M(m,'knit'),hem=-.66,wide=.030,off=.014,smooth=4),tag(lambda:tube([surf(g,.012,.10,.026)[0],surf(g,.02,.07,.028)[0],surf(g,.018,.04,.028)[0],surf(g,.02,.0,.028)[0]],.0035,M(m2)),'pelvis'))
B['leggings']=lambda g:LO(g,M(m,F),hem=-.68,off=.004,smooth=1)
B['cargo']=lambda g:(LO(g,FA(),wide=.040,off=.012,smooth=3),)
B['culottes']=lambda g:LO(g,FA(),hem=-.42,wide=.13,off=.011)
B['hotshorts']=lambda g:(LO(g,M(m,'denim'),hem=-.13,wide=.03,off=.010),)
def dung(kr):
    def f(g):
        x=M(m,'denim'); LO(g,x,hem=-.20 if kr else -.66,wide=.05 if kr else .035,off=.016,smooth=3)
        def keep(c): return .115<c.z<.34 and abs(c.x)<.075 and c.y<0
        tag(lambda:garment(g.h,x,keep,[((0,0,.115),(0,0,1),lambda c:abs(c.x)<.24 and c.z<.25),((0,0,.34),(0,0,1),lambda c:abs(c.x)<.24 and c.z>.25)]+[((s*.075,0,0),(1,0,0),lambda c:c.y<0 and .05<c.z<.45) for s in(1,-1)],.026,2,.006)); strapsS(g,x,.011); pocket(g,0,.24,.075,.065,x,.036)
        tag(lambda:[squish(surf(g,s*.066,.33,.036)[0],(.018,.010,.018),GOLD(),1) for s in(1,-1)],'spine')
    return f
B['tutu']=lambda g:(sk2(g,M(m,F),.125,-.16,0,.07,rows=8),[sk2(g,M(m,'tulle'),.12,-.19-.02*i,.01,.17+.05*i,18+i*3,.05,.8,144,10,'ball',hide=False,thick=.0015) for i in range(3)])
B['tiered_mini']=lambda g:[sk2(g,FA(),*a,*b,w,.05,1,132,6,hide=i==0 or i==2) for i,(a,b,w) in enumerate((((.125,.02),(.0,.055),12),((.035,-.08),(.035,.10),15),((-.065,-.18),(.075,.15),18)))]
B['tiered_midi']=lambda g:[sk2(g,FA(),*a,*b,w,.045,1,132,7,hide=True) for i,(a,b,w) in enumerate((((.125,-.05),(.0,.07),10),((-.04,-.22),(.055,.12),14),((-.205,-.42),(.105,.18),18)))]
B['pencil']=lambda g:SK(g,FA(),z1=-.31,flare=.052,off=.014)
B['aline']=lambda g:(SK(g,FA(),z1=-.24,flare=.13),tag(lambda:g.buttons(M(m2),[.09,.03,-.03],.028),'pelvis'))
B['leather_skirt']=lambda g:(SK(g,M(m,rough=.28),z1=-.16,flare=.07),tag(lambda:g.buttons(M(m2,metal=1,rough=.25),[.085,.03],.024),'pelvis'))
B['sequin_skirt']=lambda g:SK(g,M(m,'sequin'),z1=-.15,flare=.062)
B['maxi']=lambda g:SK(g,FA(),z1=-.68,flare=.17,pleats=12,amp=.08,curve=1.2,rows=18)
B['hilo']=lambda g:sk2(g,FA(),.125,-.44,0,.20,9,.05,1.1,132,14,hilo=.24)
B['circle']=lambda g:(sk2(g,FA(),.125,-.26,0,.20,11,.045,.9,132,12),)
# --- šaty
def puffd(g): x=FA(); T(g,x,.24,.12,'square',.010,3); sleeves(g,x,PUFF); sk2(g,x,.125,-.27,0,.18,11,.04,.9,132,12); tag(lambda:g.belt(M(m2),r=.010),'pelvis'); ribbon(g,Pp((0,ell(g.h,.125)[2]-ell(g.h,.125)[1]-.046,.125)),.055,M(m2),bone='pelvis')
B['puffdress']=puffd
def tiered(g): x=FA(); strapless(g,x,.12,.010,.38); strapsS(g,x,.008); B['tiered_midi'](g)
B['tiered_dress']=tiered
def ball(g):
    x=SAT(); strapless(g,x,.11,.010,.388); sk2(g,x,.125,-.72,.0,.36,10,.03,.62,144,18,'ball'); [sk2(g,M(m2,'tulle'),.115,-.70+.02*i,.045,.45+.035*i,16+5*i,.02,.62,150,16,'ball',hide=False,thick=.0015) for i in range(1)]
    tag(lambda:[squish(surf(g,x_,z_,.022)[0],(.012,.010,.012),GOLD(m3),1) for x_,z_ in((0,.35),(.03,.33),(-.03,.33),(.06,.35),(-.06,.35),(0,.29),(.03,.27),(-.03,.27),(0,.22))],'spine')
B['ballgown']=ball
def princ(g):
    x=SAT(); T(g,x,.24,.12,'square',.010,3); sleeves(g,x,PUFF); sk2(g,x,.125,-.72,0,.33,9,.03,.65,144,18,'ball'); sk2(g,M(m2,'tulle'),.115,-.36,.045,.37,14,.03,.62,144,12,'ball',hide=False,thick=.0015); ribbon(g,Pp((0,ell(g.h,.125)[2]-ell(g.h,.125)[1]-.052,.125)),.075,M(m2,'satin'),bone='pelvis')
B['princess']=princ
def mermaid(g): x=M(m,'sequin'); strapless(g,x,.12,.009,.385); sk2(g,x,.125,-.40,0,.05,rows=14); sk2(g,M(m,'satin'),-.37,-.73,.048,.24,12,.07,.8,144,10); 
B['mermaid']=mermaid
def offg(g): x=SAT(); offsh_b(g,x); SK(g,x,z1=-.72,flare=.21,pleats=8,amp=.08,curve=1.3,rows=18); tag(lambda:g.belt(GOLD(),r=.007),'pelvis')
def offsh_b(g,x):
    strapless(g,x,.12,.009,.385); rings=[]
    for i,(z,R) in enumerate(((.415,0),(.375,.014),(.32,.036))):
        rings.append([Ps(((.168+R)*(1+.05*(i/2)*math.sin(a*14))*math.cos(a),-.012+(.098+R)*(1+.05*(i/2)*math.sin(a*14))*math.sin(a),z)) for a in[2*math.pi*j/96 for j in range(96)]])
    tag(lambda:loft(rings,x),'spine'); sleeves(g,x,[(.16,.054),(.38,.066),(.55,.078)],9,.10)
B['offgown']=offg
def greek(g): x=FA(); T(g,x,None,.19,'v',.010,4); sk2(g,x,.20,-.72,0,.17,16,.05,1.1,150,20); sleeves(g,M(m,'tulle'),[(.0,.066),(.4,.085),(.8,.12)],7,.08,hide=False); tag(lambda:g.belt(GOLD(),z=.195,r=.009),'spine')
B['greekgown']=greek
def vgown(g): x=M(m,'velvet'); T(g,x,1.85,.12,'v',.010,4); SK(g,x,z1=-.72,flare=.19,pleats=8,amp=.07,curve=1.5,rows=18); tag(lambda:g.belt(GOLD(),r=.008),'pelvis')
B['velvetgown']=vgown
B['sequin_mini']=lambda g:(T(g,M(m,'sequin'),1.85,.12,'crew',.011,4),SK(g,M(m,'sequin'),z1=-.16,flare=.06))
def feather(g): x=SAT(); strapless(g,x,.12,.009,.38); strapsS(g,x,.004); SK(g,x,z1=-.12,flare=.06); [sk2(g,M(m2,'fur'),-.07-.045*i,-.15-.045*i,.058+.012*i,.100+.014*i,20+i,.06,1,132,4,hide=False,thick=.010) for i in range(2)]
B['feather_mini']=feather
B['velvet_mini']=lambda g:(T(g,M(m,'velvet'),.24,.12,'square',.010,3),sleeves(g,M(m,'velvet'),PUFFL),SK(g,M(m,'velvet'),z1=-.18,flare=.08))
def wrapm(g): x=FA(); T(g,x,.24,.12,'v',.010,4); sleeves(g,x,FLUT,8,.08); sk2(g,x,.125,-.44,0,.15,9,.05,1.1,132,14,hilo=.10); tag(lambda:g.belt(x,r=.010),'pelvis'); w=ell(g.h,.125); ribbon(g,Pp((w[0]*.75,w[2]-w[1]*.75-.045,.12)),.05,x,bone='pelvis')
B['wrapdress']=wrapm
B['sheath']=lambda g:(T(g,FA(),.3,.12,'crew',.010,3),SK(g,FA(),z1=-.31,flare=.052,off=.013),tag(lambda:g.belt(M(m2),r=.009,buckle=GOLD('#d9b45a')),'pelvis'))
def shd(g): x=FA(); T(g,x,.24,.12,'crew',.010,4); sleeves(g,x,[(.03,.062),(.6,.058),(1.1,.056),(1.25,.050)]); tag(lambda:g.collar(x)); sk2(g,x,.125,-.29,0,.13,0,0); tag(lambda:g.belt(M(m2),r=.011,buckle=GOLD('#d9b45a')),'pelvis'); tag(lambda:g.buttons(M(m2),[.42,.35,.28,.21],.018)); tag(lambda:g.buttons(M(m2),[.06,-.0],.045),'pelvis')
B['shirtdress']=shd
def pinaf(g): 
    T(g,M(m2,F),1.85,.05,'crew',.008,4,loose=.04); tag(lambda:g.collar(M(m2,F))); x=FA(); T(g,x,None,.12,'square',.016,3); SK(g,x,z1=-.23,flare=.12,pleats=14,amp=.09,off=.016)
B['pinafore']=pinaf
def halt(g): B['halter'](g) if 0 else None; x=FA(); strapless(g,x,.12,.010,.385); tag(lambda:[tube([surf(g,sg*.065,.37,.013)[0],surf(g,sg*.055,.42,.013)[0],surf(g,sg*.04,.47,.013)[0],g.h.pt('neck_01',Vector(g.h.h['neck_01'])+Vector((sg*.052,-.02,.01)))],.012,x) for sg in(1,-1)],'spine'); SK(g,x,z1=-.70,flare=.19,pleats=12,amp=.08,curve=1.1,rows=18); tag(lambda:g.belt(M(m2),r=.010),'pelvis')
B['haltermaxi']=halt
def night(g): x=FA(); T(g,x,.24,.24,'square',.012,3); sleeves(g,x,PUFF); sk2(g,x,.25,-.36,.02,.17,12,.035,.9,132,14); sk2(g,M(m2,F),-.33,-.42,.155,.205,22,.05,1,150,4,hide=False); ribbon(g,surf(g,0,.385,.02)[0],.04,M(m2))
B['nightgown']=night
def onesie(ears):
    def f(g):
        x=M(m,'fur'); T(g,x,1.88,.10,'crew',.020,7,loose=.16); LO(g,x,hem=-.70,wide=.028,off=.020,smooth=5); tag(lambda:g.buttons(M(m2),[.40,.30,.20],.036)); neckring(g,.072,-.004,.028,x,-.015)
        c=Vector(g.h.h['neck_01']); tag(lambda:(squish(g.h.pt('neck_01',c+Vector((0,.095,-.04))),(.22,.09,.15),x,.8),[squish(g.h.pt('neck_01',c+Vector((sg*.055,.135,-.075))),(.045,.03,.12 if ears else .05),M(m2,'fur'),.9) for sg in(1,-1)]),'spine')
        tag(lambda:squish(Pp((0,ell(g.h,.02)[2]+ell(g.h,.02)[1]+.055,.02)),(.08,.08,.08),M(m2,'fur'),1),'pelvis')
    return f
B['onesie']=onesie(True)
def ph(g): x=SAT(); g._sk=x; strapless(g,x,.12,.010,.385); tag(lambda:[tube([surf(g,sg*.06,.37,.013)[0],surf(g,sg*.05,.42,.013)[0],surf(g,sg*.04,.47,.013)[0],g.h.pt('neck_01',Vector(g.h.h['neck_01'])+Vector((sg*.052,-.02,.01)))],.010,x) for sg in(1,-1)],'spine'); LO(g,x,wide=.085,off=.010); tag(lambda:g.belt(GOLD(),r=.009),'pelvis')
B['partysuit']=ph
def santa(g): x=M(m,'velvet'); w=M(m2,'fur'); T(g,x,1.8,.12,'crew',.012,4,loose=.04); sk2(g,x,.125,-.20,0,.14,0,0); furtrim(g,-.20,.024,w,.145); cuffs(g,w,1.76,.040,.018); neckring(g,.074,-.012,.027,w,-.02); tag(lambda:g.belt(M('#2b2228'),r=.013,buckle=GOLD('#e3bb63')),'pelvis')
B['santadress']=santa
B['tennis']=lambda g:(T(g,FA(),None,.12,'crew',.009,3),tag(lambda:g.collar(M(m2,F))),SK(g,FA(),z1=-.16,flare=.12,pleats=18,amp=.12,n=160))
B['sweatdress']=lambda g:(hoodie_b(g),)
def hoodie_b(g): x=M(m,'knit'); T(g,x,1.9,.10,'crew',.019,7,loose=.12); sk2(g,x,.13,-.17,.012,.075,0,0); pocket(g,0,.05,.17,.085,x,.050); neckring(g,.066,-.006,.021,x,-.02,.004)
def dirndl(g): T(g,M(m2,F),.24,.20,'square',.009,3); sleeves(g,M(m2,F),PUFF); strapless(g,M(m,'velvet'),.12,.014,.34); sk2(g,M(m,F),.125,-.32,0,.18,14,.045,.9,140,12); 
B['folkdress']=dirndl
B['dungarees']=dung(False); B['shortalls']=dung(True)
# --- boty
def soles(g,mat,th=.05,kind='low'):
    def f():
        from mathutils.geometry import convex_hull_2d
        for sg in(1,-1):
            P=[g.h.P[a] for a in g.h._body if g.h.V[a][0]*sg>0 and g.h.V[a][2]<-.765]; xy=[Vector((p[0],p[1])) for p in P]; H=convex_hull_2d(xy); c=sum(xy,Vector((0,0)))/len(xy); ring=[xy[i]+(xy[i]-c).normalized()*.013 for i in H]; k=len(ring); zm=min(p[2] for p in P)
            for a,b,e in((zm-.012,zm+.026,1.0),): mesh([(p.x,p.y,a) for p in ring]+[(p.x,p.y,b) for p in ring],[tuple(range(k))[::-1],tuple(range(k,2*k))]+[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)],mat,False)
    tag(f,'shoe')
def shaft(g,mat,z,off=.015,bone='VG'):
    tag(lambda:garment(g.h,mat,lambda c:c.z<z,[((0,0,z),(0,0,1),lambda c:c.z<z+.12)],off,3,.005)); g.hide.append(lambda c:c.z<z-.03)
C_={}
C_['hightops']=lambda g:(SH(g,FA(),M(m2)),shaft(g,FA(),-.66),soles(g,M(m2)),tag(lambda:[squish(g.h.pt('foot_'+s,Vector(g.h.h['foot_'+s])+Vector((sg*.035,.0,.0))),(.008,.022,.022),M(m2),1) for s,sg in(('l',1),('r',-1))],'shoe'))
C_['chunky']=lambda g:(SH(g,M(m,rough=.35),M('#1d1a20'),'boot'),soles(g,M('#1d1a20')))
C_['kneeboots']=lambda g:(SH(g,M(m,rough=.32),M(m2)),shaft(g,M(m,rough=.32),-.385,.012))
C_['furboots']=lambda g:(SH(g,M(m,'velvet'),M('#c9a98a')),shaft(g,M(m,'velvet'),-.58,.020),tag(lambda:[tube([g.h.pt('calf_'+s,Vector((sg*1,0,0))*0+Vector((g.h.h['calf_'+s][0]+(g.h.h['foot_'+s][0]-g.h.h['calf_'+s][0])*.55+.062*math.cos(a),g.h.h['calf_'+s][1]*.45+g.h.h['foot_'+s][1]*.55+.066*math.sin(a),-.575))) for a in[2*math.pi*k/14 for k in range(14)]],.020,M(m2,'fur'),cyclic=True) for s,sg in(('l',1),('r',-1))],'shoe'))
C_['rainboots']=lambda g:(SH(g,M(m,rough=.12),M(m2)),shaft(g,M(m,rough=.12),-.50,.018))
def strapf(g,mat,zoff,r=.005):
    def f():
        for s,sg in(('l',1),('r',-1)):
            c=Vector(g.h.h['foot_'+s]); tube([g.h.pt('foot_'+s,c+Vector((.041*math.cos(a),.046*math.sin(a)+.004,zoff+.016*math.sin(a)))) for a in[2*math.pi*k/14 for k in range(14)]],r,mat,cyclic=True)
    tag(f,'shoe')
C_['maryjane']=lambda g:(SH(g,M(m,rough=.18),kind='pump'),soles(g,M('#2a1a16')),strapf(g,M(m,rough=.18),-.012))
C_['sandals']=lambda g:(soles(g,M(m2)),strapf(g,M(m,rough=.4),-.008),tag(lambda:[tube([g.h.pt('foot_'+s,Vector((c.x+dx,c.y-.085,-.80+dz))) for dx,dz in((-.048,-.010),(-.040,.014),(0,.026),(.040,.014),(.048,-.010))],.008,M(m,rough=.4)) for s in 'lr' for c in[Vector(g.h.h['foot_'+s])]],'shoe'))
C_['ballet']=lambda g:(SH(g,SAT(),kind='pump'),strapf(g,M(m,'satin'),.0,.004),strapf(g,M(m,'satin'),.022,.004),strapf(g,M(m,'satin'),.044,.004))
def bunny(g):
    SH(g,M(m,'fur'),M(m2)); 
    tag(lambda:[(squish(q+Vector((sg*0+e*.022,0,.052)),(.020,.020,.066),M(m,'fur'),1,(0,e*.25,0)),squish(q+Vector((e*.020,-.030,.018)),(.008,.006,.009),M('#3a1f26'),1),squish(q+Vector((0,-.040,.006)),(.012,.008,.008),M('#f07f96'),1)) for s,sg in(('l',1),('r',-1)) for q in[g.h.pt('foot_'+s,Vector(g.h.h['foot_'+s])+Vector((0,-.085,-.028)))] for e in(1,-1)],'shoe')
C_['bunnyslippers']=bunny
C_['ankleboots']=lambda g:(SH(g,M(m,'velvet'),M(m2)),shaft(g,M(m,'velvet'),-.64,.012),soles(g,M(m2)))
C_['runners']=lambda g:(SH(g,FA(),M(m2)),soles(g,M(m2)),tag(lambda:[squish(g.h.pt('foot_'+s,Vector(g.h.h['foot_'+s])+Vector((e*.040,-.045,-.040))),(.010,.055,.012),M(m3),.8) for s in 'lr' for e in(1,-1)],'shoe'))
# --- punčochy a rukavice
def socks(z,kind=F,off=.0045): return lambda g:(tag(lambda:garment(g.h,M(m,kind),lambda c:-.80<c.z<z,[((0,0,z),(0,0,1),lambda c:c.z<z+.2)],off,1,.002)),g.hide.append(lambda c:-.79<c.z<z-.03))
C_['tights']=lambda g:LO(g,M(m,'stocking'),hem=-.80,waist=.10,off=.0032,smooth=0,thick=.0015); C_['kneesocks']=socks(-.36,'knit'); C_['anklesocks']=socks(-.64,'knit',.006)
def gloves(t0,kind='satin'):
    def f(g):
        for s,sg in(('l',1),('r',-1)):
            p,n=g.arm(s,t0); tag(lambda:garment(g.h,M(m,kind),lambda c:c.x*sg>.2 and (c-p).dot(n)>0 and c.z<.5,[(p,n,lambda c:c.x*sg>.17 and c.z<.5)],.0035,0,.002,groups=('body',),sub=0)); g.hide.append(lambda c,p=p,n=n,sg=sg:c.x*sg>.2 and (c-p).dot(n)>.02 and c.z<.5)
    return f
C_['gloves_long']=gloves(.75); C_['gloves_short']=gloves(1.72)
def mitt(g):
    for s,sg in(('l',1),('r',-1)):
        a=Vector(g.h.h['hand_'+s]); b=Vector(g.h.t['hand_'+s]); d=(b-a).normalized(); c=a+d*.062; q=(Vector((0,0,1)).rotation_difference(d)).to_euler()
        tag(lambda:(squish(g.h.pt('hand_'+s,c),(.062,.080,.135),M(m,'knit'),.9,q),squish(g.h.pt('hand_'+s,c+Vector((0,-.045,.022))),(.030,.034,.060),M(m,'knit'),1,q)),'hand_'+s); g.hide.append(lambda c,a=a,d=d,sg=sg:c.x*sg>.25 and (c-a).dot(d)>.004 and c.z<.4)
    cuffs(g,M(m2,'fur'),1.93,.030,.016)
C_['mittens']=mitt
C_['bracelets']=lambda g:tag(lambda:[tube([g.h.pt('lowerarm_'+s,p+(a*math.cos(q)+b*math.sin(q))*.031) for q in[2*math.pi*k/12 for k in range(12)]],.0042,M(c_,metal=1,rough=.25),cyclic=True) for s,t,c_ in(('l',1.80,m),('l',1.88,m2),('r',1.86,m)) for p,d in[g.arm(s,t)] for a in[d.orthogonal().normalized()] for b in[d.cross(a)]],'sleeve')
# --- na krk
def pearls(R,z,r,mt,n=26): return lambda g:tag(lambda:[squish(p,(r*2,)*3,mt(),1,n=12) for p in nk(g,n,z)],'spine')
def nk(g,n,z):
    L=[]
    for k in range(n):
        x=-.066+.132*k/(n-1); zz=z+.062*(abs(x)/.066)**2; q=g.bvh_t.ray_cast(Vector((x,-1,zz)),Vector((0,1,0)))[0]; L.append(Ps(q+Vector((0,-.016,0))))
    return L
C_['pearls']=pearls(0,.43,.0065,lambda:M(m,rough=.15)); C_['statement']=lambda g:(pearls(0,.425,.0085,lambda:M(m,rough=.12),15)(g),pearls(0,.402,.010,lambda:M(m2,rough=.12),11)(g))
C_['choker']=lambda g:(neckring(g,.052,.030,.0065,M(m,'satin'),0,-.014),tag(lambda:squish(g.h.pt('neck_01',Vector(g.h.h['neck_01'])+Vector((0,-.070,.022))),(.016,.010,.020),GOLD(),1),'spine'))
C_['bowtie']=lambda g:ribbon(g,surf(g,0,.462,.040)[0],.045,SAT(),M(m2,'satin'),tails=False)
C_['neckerchief']=lambda g:(neckring(g,.060,.006,.012,SAT(),-.02),ribbon(g,surf(g,.035,.462,.040)[0],.036,SAT(),M(m2,'satin')))
C_['lei']=lambda g:tag(lambda:[squish(p+Vector((0,-.012,0)),(.034,.028,.034),M([m,m2,m3][i%3]),.8,n=12) for i,p in enumerate(nk(g,15,.385))],'spine')
C_['longscarf']=lambda g:(scarf(g),tag(lambda:squish(g.h.pt('neck_01',Vector(g.h.h['neck_01'])+Vector((-.045,-.12,-.17))),(.062,.026,.30),M(m2,'knit'),.45),'spine'))
C_['medal']=lambda g:tag(lambda:(tube([*nk(g,9,.36)],.004,M(m)),squish(nk(g,9,.36)[4]+Vector((0,-.012,-.02)),(.045,.012,.045),GOLD(),1)),'spine')
def backp(g):
    c=Ps((0,.155,.30)); tag(lambda:(squish(c,(.24,.13,.28),M(m,F),.35),squish(c+Vector((0,.062,-.05)),(.17,.05,.13),M(m,F),.35),squish(c+Vector((0,.045,.10)),(.20,.08,.09),M(m2,F),.4)),'spine'); strapsS(g,M(m2,F),.011)
    tag(lambda:[tube([Ps((sg*.078,-.115,.36)),Ps((sg*.13,-.075,.29)),Ps((sg*.155,.0,.24)),Ps((sg*.12,.10,.22))],.010,M(m2,F)) for sg in(1,-1)],'spine')
C_['backpack']=backp
def crossb(shape):
    def f(g):
        pts=[surf(g,x,z,.020)[0] for x,z in((-.085,.49),(-.04,.40),(.02,.30),(.08,.18),(.12,.08))]; w=ell(g.h,.0); e=Pp((w[0]+.045,-.02,-.02)); tag(lambda:tube([Ps((-.09,.03,.555)),*pts,e+Vector((0,-.02,.07)),e],.0055,M(m2)),'spine')
        tag(lambda:([squish(e+Vector((.01,sg*.030,.012)),(.055,.085,.085),M(m,rough=.3),1) for sg in(1,-1)]+[squish(e+Vector((.01,0,-.026)),(.055,.085,.085),M(m,rough=.3),.9,(.785,0,0))]) if shape else squish(e+Vector((.01,0,-.01)),(.06,.15,.11),M(m,rough=.35),.3),'pelvis')
    return f
C_['heartbag']=crossb(1); C_['crossbag']=crossb(0)
for k,f in {**B,**C_}.items():
    try: item(k,f)
    except Exception as e: import traceback; print('CHYBA',k,e); traceback.print_exc(limit=-3)
# --- na hlavu
def HR(g,dx=0,dy=.010,dz=.0,rx=0,ry=0): return g.Hd()@Matrix.Translation(g.fO+Vector((dx,dy,dz)))@Matrix.Rotation(ry,4,'Y')@Matrix.Rotation(rx,4,'X')
def L_(R,prof,mt): lathe(prof,mt,cap=False).matrix_world=R
def Q_(R,p,d,mt,e=1,rot=(0,0,0),n=20): o=squish((0,0,0),d,mt,e,n=n); o.matrix_world=R@Matrix.Translation(p)@Matrix.Rotation(rot[1],4,'Y')@Matrix.Rotation(rot[0],4,'X')@Matrix.Rotation(rot[2],4,'Z')
def ringpts(R,r,z,n=28,a0=0,a1=2*math.pi,ry=1.0): return [R@Vector((r*math.cos(a),r*ry*math.sin(a),z)) for a in np.linspace(a0,a1,n)]
D_={}
def beanie(g): R=HR(g,dz=.030,rx=-.12); L_(R,[(.134,-.002),(.140,.012),(.139,.030),(.130,.040)],M(m2,'knit')); L_(R,[(.130,.028),(.126,.062),(.104,.094),(.066,.114),(.004,.122)],M(m,'knit')); Q_(R,(0,0,.142),(.062,.062,.062),M(m2,'fur'))
def bucket(g): R=HR(g,dz=.052); L_(R,[(.182,-.034),(.184,-.030),(.136,.006),(.130,.012),(.120,.066),(.112,.076),(.004,.080)],M(m,F)); L_(R,[(.1345,.010),(.136,.014),(.1315,.028),(.129,.030)],M(m2,F))
def cap_(g):
    R=HR(g,dz=.045,rx=-.05); L_(R,[(.131,-.008),(.131,.016),(.122,.050),(.092,.080),(.050,.094),(.004,.097)],M(m,F)); Q_(R,(0,0,.098),(.018,.018,.012),M(m2)); Q_(R,(0,-.150,-.004),(.19,.155,.016),M(m2,F),.9,(.10,0,0)); Q_(R,(0,-.126,.036),(.05,.016,.04),M(m2),.8,(-.25,0,0))
def tiara(g):
    R=HR(g,dy=-.010,dz=.072,rx=-.30); tube(ringpts(R,.122,0,22,math.pi*1.08,math.pi*1.92),.0045,GOLD(m))
    for i in range(9):
        a=math.pi*(1.14+.72*i/8); hh=.018+.036*(1-abs(i-4)/4.6); p=Vector((.122*math.cos(a),.122*math.sin(a),0)); tube([R@p,R@(p+Vector((0,0,hh*.4))),R@(p+Vector((0,0,hh*.8))),R@(p+Vector((0,0,hh)))],.0036,GOLD(m)); Q_(R,p+Vector((0,0,hh)),(.013,.013,.015) if i!=4 else (.020,.018,.024),M(m2,rough=.06),1,n=12)
def crown(g):
    R=HR(g,dz=.098); L_(R,[(.078,0),(.082,.004),(.082,.022),(.078,.026)],GOLD(m)); 
    for i in range(8): a=i*math.pi/4; tube([R@Vector((.08*math.cos(a+d),.08*math.sin(a+d),z)) for d,z in((-.30,.018),(-.12,.045),(0,.068),(.0,.070))],.0055,GOLD(m)); tube([R@Vector((.08*math.cos(a+d),.08*math.sin(a+d),z)) for d,z in((.30,.018),(.12,.045),(0,.068),(.0,.070))],.0055,GOLD(m)); Q_(R,(.08*math.cos(a),.08*math.sin(a),.073),(.016,.016,.016),M(m2,rough=.08),1,n=12)
def fl(R,p,s,c1,c2,n=5,out=None):
    out=(out or Vector(p)).normalized(); a=out.orthogonal().normalized(); b=out.cross(a); p=Vector(p)
    for i in range(n): t=i*2*math.pi/n; q=p+(a*math.cos(t)+b*math.sin(t))*s*.42; Q_(R,q,(s*.56,)*3,c1,1,n=10)
    Q_(R,p+out*s*.22,(s*.42,)*3,c2,1,n=10)
def fcrown(g):
    R=HR(g,dy=-.0,dz=.062,rx=-.20)
    for i in range(18): a=i*2*math.pi/18; p=(.128*math.cos(a),.128*math.sin(a),.004*(i%2)); (fl(R,p,.044 if i%2 else .036,M([m,m2,m3][i%3]),M('#ffd27a'),out=Vector((math.cos(a),math.sin(a),.35))) if i%3 else Q_(R,p,(.045,.022,.030),M('#7fb86f'),.9,(0,0,a)))
def hband(g): R=HR(g,dy=-.004,dz=.0,rx=-.10); tube([R@Vector((.132*math.cos(a),0,.128*math.sin(a)-.004)) for a in np.linspace(.12,math.pi-.12,16)],.013,M(m,'satin'))
def bband(g): hband(g); R=HR(g,dy=-.012,dz=.126,rx=-.1); [Q_(R,(sg*.040,0,.010),(.078,.030,.058),M(m,'satin'),.8,(0,-sg*.3,0)) for sg in(1,-1)]; Q_(R,(0,-.004,.006),(.026,.036,.030),M(m2,'satin'),.7)
def sband(g): R=HR(g,dy=0,dz=.044,rx=-.12); L_(R,[(.1315,-.016),(.1345,-.012),(.1345,.012),(.1315,.016)],M(m,'knit'))
def cats(g): R=HR(g,dy=-.004,dz=.0,rx=-.10); tube([R@Vector((.130*math.cos(a),0,.128*math.sin(a)-.004)) for a in np.linspace(.12,math.pi-.12,16)],.006,M(m)); [(Q_(R,(sg*.075,0,.135),(.062,.026,.085),M(m,'velvet'),.55,(0,sg*.42,0)),Q_(R,(sg*.075,-.010,.130),(.036,.016,.055),M(m2,'velvet'),.6,(0,sg*.42,0))) for sg in(1,-1)]
def muffs(g):
    R=HR(g,dy=.0,dz=-.02); tube([R@Vector((.138*math.cos(a),0,.150*math.sin(a))) for a in np.linspace(.0,math.pi,16)],.007,M(m2)); [Q_(R,(sg*.138,0,-.012),(.050,.092,.092),M(m,'fur'),.9) for sg in(1,-1)]
def santah(g):
    R=HR(g,dz=.045,rx=-.12); L_(R,[(.128,.006),(.120,.050),(.095,.10),(.06,.15),(.03,.185)],M(m,'velvet')); tube([R@Vector(p) for p in((0,0,.165),(.03,.005,.20),(.085,.01,.195),(.120,.01,.150))],.032,M(m,'velvet'),lambda t:1.1-.6*t); Q_(R,(.126,.01,.135),(.052,)*3,M(m2,'fur')); tube(ringpts(R,.130,.002,24)[:-1],.024,M(m2,'fur'),cyclic=True)
def fasc(g):
    R=HR(g,dx=.050,dy=-.030,dz=.088,rx=.28,ry=.45); L_(R,[(.066,-.002),(.070,.002),(.060,.012),(.034,.016),(.004,.018)],M(m,'satin')); [Q_(R,(.02*math.cos(a),.02*math.sin(a)+.01,.030),(.050,.016,.034),M(m2,'satin'),.9,(.5,.0,a)) for a in(0,1.05,2.1)]; [tube([R@Vector((0,.01,.02)),R@Vector((.03*i,.03,.06)),R@Vector((.055*i,.06,.085)),R@Vector((.085*i,.09,.080))],.005,M(m2,'fur'),lambda t:1.1-.9*t) for i in(-.4,.5,1.2)]
def smask(g):
    p,n=g.on(0,g.eyez+.062); R=g.Hd()@Matrix.Translation(p); Q_(R,(0,-.004,0),(.155,.030,.062),M(m,'satin'),.7,(-.30,0,0)); tube(ringpts(HR(g,dz=.030,rx=-.05),.131,0,24)[:-1],.006,M(m2,'satin'),cyclic=True); [tube([R@Vector((sg*(.034+.018*math.cos(a)),-.026+.004*math.sin(a),-.004-.010*math.sin(a))) for a in np.linspace(0,math.pi,6)],.0025,M(m2)) for sg in(1,-1)]
def stars(g):
    for i,(x,z) in enumerate(((.105,.050),(.112,.020),(.090,.078))):
        R=g.Hd()@Matrix.Translation(g.fO+Vector((x*1.10,-.062,z)))@Matrix.Rotation(.9,4,'Z')
        for k in range(5): a=math.pi/2+k*1.2566; Q_(R,(math.cos(a)*.009,0,math.sin(a)*.009),(.018,.007,.009),GOLD([m,m2,m][i]),1,(0,-a,0),n=10)
def flclip(g): R=HR(g); fl(R,(.100,-.055,.052),.062,M(m),M(m2),6,Vector((.8,-.5,.4))); Q_(R,(.120,-.030,.018),(.030,.045,.014),M('#7fb86f'),.9)
def grad(g): R=HR(g,dz=.075,rx=-.06); L_(R,[(.100,-.020),(.102,.0),(.098,.022)],M(m)); o=box((0,0,0),(.21,.21,.012),M(m),.004); o.matrix_world=R@Matrix.Translation((0,0,.028))@Matrix.Rotation(.785,4,'Z'); Q_(R,(0,0,.037),(.018,.018,.012),M(m2)); tube([R@Vector(p) for p in((0,0,.037),(.07,-.05,.037),(.110,-.075,.030),(.115,-.08,-.03))],.0035,M(m2)); Q_(R,(.115,-.08,-.048),(.018,.018,.044),M(m2),.7)
def wide(g): R=HR(g,dz=.076,rx=.10); L_(R,[(.232,-.018),(.236,-.013),(.17,.002),(.102,.004),(.099,.032),(.092,.056),(.07,.070),(.004,.076)],M(m,F)); L_(R,[(.1035,.004),(.1045,.008),(.1025,.028),(.099,.030)],M(m2,'satin')); fl(R,(.085,-.070,.022),.05,M(m3),M('#ffd27a'),6,Vector((.6,-.7,.3)))
def bandana(g): R=HR(g,dy=.004,dz=.036,rx=-.22); L_(R,[(.1335,-.010),(.132,.016),(.121,.052),(.094,.080),(.05,.096),(.004,.100)],M(m,F)); Q_(R,(0,.142,-.012),(.03,.03,.03),M(m,F)); [Q_(R,(sg*.03,.152,-.05),(.035,.016,.075),M(m,F),.7,(0,sg*.3,0)) for sg in(1,-1)]
D_.update(beanie=beanie,bucket=bucket,cap=cap_,tiara=tiara,crown=crown,flowercrown=fcrown,headband=hband,bowband=bband,sportband=sband,catears=cats,earmuffs=muffs,santahat=santah,fascinator=fasc,sleepmask=smask,starclips=stars,flowerclip=flclip,gradcap=grad,widehat=wide,bandana=bandana)
# brýle
def gl2(shape,dark=True):
    def f(g):
        H=g.Hd(); E=[]
        for sg in(1,-1):
            p,n=g.on(sg*(g.eyex+.001),g.eyez); C=p+n*.017; a=n.cross(Vector((0,0,1))).normalized(); a=a if a.x>0 else -a; b=Vector((0,0,1)); P=[]
            for t in np.linspace(0,2*math.pi,29)[:-1]:
                x,z=math.cos(t),math.sin(t)
                if shape=='round': u,v=.031*x,.031*z
                if shape=='wide': u,v=.036*math.copysign(abs(x)**.7,x),.028*math.copysign(abs(z)**.7,z)
                if shape=='heart': X=16*math.sin(t)**3; Y=13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t); u,v=.00215*X,.00215*Y+.004
                if shape=='cat': u=.034*x; v=.024*z+(.016*max(0,x*sg)**2 if z>0 else .004*max(0,x*sg))
                P.append(C+a*u+b*v)
            tube([H@q for q in P],.0034,M(m,rough=.2),cyclic=True); 
            if dark: mesh([H@q for q in P]+[H@(C+n*.005)],[(i,(i+1)%len(P),len(P)) if sg else 0 for i in range(len(P))],M(m2,'cocka',.05),True)
            o=max(P,key=lambda q:q.x*sg); E.append(min(P,key=lambda q:q.x*sg)); tube([H@o,H@(g.fO+Vector((sg*g.frx*1.04,-.03,g.eyez+.006))),H@(g.fO+Vector((sg*g.frx*1.06,0,g.eyez+.002))),H@(g.fO+Vector((sg*g.frx*1.04,.02,g.eyez-.012)))],.0024,M(m,rough=.2))
        tube([H@E[0],H@(E[0].lerp(E[1],.33)+Vector((0,-.004,.004))),H@(E[0].lerp(E[1],.66)+Vector((0,-.004,.004))),H@E[1]],.0026,M(m,rough=.2))
    return f
D_.update(sun_round=gl2('round'),sun_wide=gl2('wide'),sun_heart=gl2('heart'),sun_cat=gl2('cat'),glasses_cat=gl2('cat',False))
def hoops(g):
    for sg in(1,-1): q=HP(g,(sg*g.frx*1.10,.0,-.095)); tube([q+Vector((.004*sg,.026*math.cos(a),.026*math.sin(a))) for a in[2*math.pi*k/14 for k in range(14)]],.0032,GOLD(m),cyclic=True)
def drops(kind):
    def f(g):
        for sg in(1,-1):
            q=HP(g,(sg*g.frx*1.10,-.004,-.062)); squish(q,(.010,)*3,GOLD(m),1); tube([q,q+Vector((0,0,-.012)),q+Vector((0,0,-.02)),q+Vector((0,0,-.028))],.002,GOLD(m)); e=q+Vector((0,-.002,-.040))
            if kind=='star': [squish(e+Vector((math.cos(a)*.009,0,math.sin(a)*.009)),(.020,.008,.010),M(m2,metal=1,rough=.25),1,(0,-a,0),n=10) for a in[math.pi/2+k*1.2566 for k in range(5)]]
            if kind=='pearl': squish(e,(.024,)*3,M(m2,rough=.12),1)
            if kind=='gem': [squish(e+Vector((0,0,-.022*k)),(.016+.006*k,.010,.020+.004*k),M(m2,rough=.05),1) for k in range(3)]
            if kind=='heart': [squish(e+Vector((s_*.006,0,.004)),(.016,.010,.016),M(m2,rough=.2),1) for s_ in(1,-1)]; squish(e+Vector((0,0,-.005)),(.016,.010,.016),M(m2,rough=.2),.9,(0,.785,0))
    return f
D_.update(hoops=hoops,ear_star=drops('star'),ear_pearl=drops('pearl'),ear_gem=drops('gem'),ear_heart=drops('heart'))
for k,f in D_.items():
    try: headitem(k,f)
    except Exception as e: import traceback; print('CHYBA',k,e); traceback.print_exc(limit=-3)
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
Fb=[h.F['body'][i] for i in keep]; bits=list(HID)
HM=np.array([HID[k] for k in bits]).T; sig={}; mask=[sig.setdefault(tuple(x),len(sig)) for x in HM]
skryj={k:[s for t,s in sig.items() if t[b]] for b,k in enumerate(bits)}; print('podpisy',len(sig))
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
models['body'][1].update(bones=bones,order=lib.BN+['eye_l','eye_r','mouth'],skryj=skryj,tip=tip)
# tašky: počátek v úchopu, bez kostry
def rigid(k,fn): new(); fn(); models[k]=(grab(list(bpy.context.scene.objects),ao=.12),{})
def hb(): q=Vector((0,0,-.175)); squish(q,(.21,.085,.155),M(m,rough=.45),.28); tube([q+Vector((-.062,0,.07)),q+Vector((-.062,0,.175)),q+Vector((.062,0,.175)),q+Vector((.062,0,.07))],.0065,M(m2,metal=1,rough=.3)); squish(q+Vector((0,-.043,.025)),(.028,.012,.02),M(m2,metal=1,rough=.3),.5)
def tote(): 
    squish((0,0,-.27),(.26,.07,.25),M(m,F),.22); 
    for s in(-1,1): tube([(-.07,s*.018,-.16),(-.06,s*.012,.01),(.06,s*.012,.01),(.07,s*.018,-.16)],.006,M(m2))
    squish((0,-.036,-.27),(.09,.01,.09),M(m2),.9)
def clutch(): squish((0,0,-.05),(.19,.035,.10),M(m,'satin'),.2); squish((0,-.02,-.03),(.03,.01,.02),M(m2,metal=1,rough=.3),.6)
rigid('handbag',hb); rigid('tote',tote); rigid('clutch',clutch)
# věci do ruky
G1='#7fb86f'
def flower3(p,s,c1,c2,out=Vector((0,-.3,1))):
    out=out.normalized(); a=out.orthogonal().normalized(); b=out.cross(a)
    for i in range(6): t=i*math.pi/3; squish(p+(a*math.cos(t)+b*math.sin(t))*s*.42,(s*.56,)*3,c1,1,n=10)
    squish(p+out*s*.2,(s*.42,)*3,c2,1,n=10)
def basket():
    lathe([(.085,-.30),(.115,-.29),(.13,-.20),(.128,-.19),(.10,-.21)],M(m,'knit'),cap=True); tube([(-.125,0,-.20),(-.115,0,-.08),(-.06,0,.0),(.06,0,.0),(.115,0,-.08),(.125,0,-.20)],.009,M(m)); squish((0,0,-.195),(.23,.23,.04),M(m2,F),.9); squish((.05,-.02,-.16),(.06,)*3,M('#e0555a',rough=.25),1); squish((-.04,.03,-.16),(.055,)*3,M('#f2c14e',rough=.3),1); squish((-.01,-.06,-.15),(.05,.05,.15),M('#d99a5a'),.8,(.4,.3,0))
def bouquet():
    lathe([(.018,-.16),(.024,-.02),(.05,.05),(.085,.10)],M(m3,'satin'),cap=False)
    for i in range(11): a=i*2.4; r=.068*math.sqrt(i/11); flower3(Vector((r*math.cos(a),r*math.sin(a),.135-r*.5)),.052,M([m,m2][i%2]),M('#ffe3a1'),Vector((math.cos(a)*r*6,math.sin(a)*r*6,1)))
    for i in range(6): a=i*1.05; squish((.085*math.cos(a),.085*math.sin(a),.09),(.05,.022,.06),M(G1),.9,(0,.5,a),n=10)
    for s in(1,-1): squish((s*.02,-.03,-.05),(.035,.012,.025),M(m2,'satin'),.8)
def gift(): box((0,0,-.10),(.17,.14,.13),M(m),.008); box((0,0,-.10),(.176,.030,.135),M(m2,'satin'),.003); box((0,0,-.10),(.030,.146,.135),M(m2,'satin'),.003); [squish((s*.028,0,-.020),(.05,.022,.035),M(m2,'satin'),.8,(0,-s*.4,0)) for s in(1,-1)]
def coffee(): lathe([(.026,-.05),(.036,.05),(.036,.052),(.030,.05)],M(m2)); lathe([(.031,-.022),(.0345,-.022),(.0375,.022),(.034,.022)],M(m,F),cap=False); lathe([(.039,.05),(.039,.058),(.032,.064),(.004,.064)],M(m))
def baloon2():
    for i,(x,z,c) in enumerate(((0,.62,m),(.12,.54,m2),(-.11,.52,m3))): squish((x,0,z),(.17,.17,.20),M(c,rough=.15),1); tube([(0,0,0),(x*.3,0,z*.3),(x*.7,0,z*.55),(x,0,z-.10)],.0025,M('#fffaf5'))
def candy(): tube([(0,0,-.13),(0,0,-.03),(0,0,.05),(0,0,.085)],.0055,M('#fffaf5')); [tube([(r*math.cos(a),0,.125+r*math.sin(a)) for a in[2*math.pi*k/12 for k in range(12)]],.010,M([m,m2][i%2],rough=.2),cyclic=True) for i,r in enumerate((.046,.030,.014))]
def sportb(): squish((0,0,-.20),(.36,.17,.18),M(m,F),.45); [tube([(x,s*.05,-.13),(x*.8,s*.03,-.02),(-x*.8,s*.03,-.02) if 0 else (x*.4,s*.02,.0),(0,s*.02,.0)],.008,M(m2)) for x in(-.09,.09) for s in(1,-1)]; squish((0,-.088,-.20),(.13,.02,.07),M(m2),.5); [box((x,0,-.20),(.018,.176,.186),M(m2),.006) for x in(-.10,.10)]
def teddy(): 
    x=M(m,'fur'); squish((0,0,-.11),(.12,.10,.14),x,1); squish((0,-.01,.0),(.12,.11,.11),x,1); [squish((s*.05,0,.05),(.045,.03,.045),x,1) for s in(1,-1)]; squish((0,-.062,-.012),(.05,.03,.038),M(m2),1); [squish((s*.022,-.060,.016),(.011,.008,.012),M('#2a171c',rough=.1),1) for s in(1,-1)]; squish((0,-.078,-.004),(.014,.010,.010),M('#2a171c'),1); [squish((s*.068,-.01,-.09),(.05,.05,.085),x,1,(0,s*.5,0)) for s in(1,-1)]; [squish((s*.04,-.03,-.18),(.055,.07,.06),x,1) for s in(1,-1)]
def camera(): box((0,0,-.03),(.12,.05,.08),M(m,rough=.4),.012); cyl((0,-.024,-.03),.028,.03,M(m2,rough=.3)).rotation_euler.x=math.pi/2; squish((0,-.055,-.03),(.034,.006,.034),M('#2a2f3d',rough=.05),1); box((-.03,0,.016),(.035,.03,.018),M(m2,rough=.4),.004)
def drum(): lathe([(.045,-.07),(.050,.0),(.045,.05),(.03,.055)],M('#ffe9c0',emit=.5)); cyl((0,0,.05),.05,.012,M(m)); cyl((0,0,-.082),.05,.012,M(m)); tube([(-.03,0,.06),(-.025,0,.10),(.025,0,.10),(.03,0,.06)],.004,M(m)); [between((.048*math.cos(a),.048*math.sin(a),-.07),(.048*math.cos(a),.048*math.sin(a),.05),.0035,M(m)) for a in(0,1.57,3.14,4.71)]
def ynmat(): o=cyl((0,0,-.10),.06,.42,M(m,F)); o.rotation_euler.y=math.pi/2; o.location=(-.21,0,-.08); [lathe([(.062,0),(.064,.005),(.064,.025),(.062,.03)],M(m2),cap=False).__setattr__('matrix_world',Matrix.Translation((x,0,-.08))@Matrix.Rotation(math.pi/2,4,'Y')) for x in(-.12,.09)]
def books3(): [box((.0,.0,-.12+i*.036),(.17,.13-.006*i,.034),M(c),.004,.05*i) for i,c in enumerate((m,m2,m3))]
for k,f in dict(basket=basket,bouquet=bouquet,gift=gift,coffee=coffee,balloons=baloon2,candy=candy,sportbag=sportb,teddy=teddy,camera=camera,lantern=drum,yogamat=ynmat,books=books3).items():
    try: rigid(k,f)
    except Exception as e: import traceback; print('CHYBA',k,e); traceback.print_exc(limit=-3)
import pickle
ZAK=['body']+[k for k in models if k.startswith(('hair_','face_'))]+['tank','shorts','tee_heart','jeans','sneakers']
SKUP={'zaklad':ZAK}
hl=set(D_)|{'beret','strawhat','bow','glasses','earrings'}
rig={'handbag','tote','clutch','basket','bouquet','gift','coffee','balloons','candy','sportbag','teddy','camera','lantern','yogamat','books'}
zb=[k for k in models if k not in ZAK]
nr_=lambda k:sum(len(o['pos']) for o in models[k][0].values())
SKUP['doplnky']=[k for k in zb if k in hl|rig]; zb=[k for k in zb if k not in hl|rig]
cast=[[] for _ in range(4)]; vel=[0]*4
for k in sorted(zb,key=nr_,reverse=True): i=vel.index(min(vel)); cast[i].append(k); vel[i]+=nr_(k)
for i,c in enumerate(cast): SKUP[f'odevy{i+1}']=c
for n_,c in SKUP.items(): pack({k:models[k] for k in c},n_)
json.dump({k:n_ for n_,c in SKUP.items() for k in c},open('data/skupiny.json','w')); print('modelu',len(models),'tris',sum(len(o['idx']) for q in models.values() for o in q[0].values()))
