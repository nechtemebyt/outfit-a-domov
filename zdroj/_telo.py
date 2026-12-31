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
