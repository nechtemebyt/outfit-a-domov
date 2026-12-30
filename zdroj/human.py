import bpy, json, numpy as np, os
from mathutils import Matrix, Vector
D='/tmp/assets/makehuman/makehuman/data/'; R='/tmp/assets/mpfb2/src/mpfb/data/rigs/standard/'
_c={}
def base():
    if 'b' in _c: return _c['b']
    V=[];F={};g=None
    for l in open(D+'3dobjs/base.obj'):
        if l.startswith('v '): V.append([float(x) for x in l.split()[1:4]])
        elif l.startswith('g '): g=l.split()[1]
        elif l.startswith('f '): F.setdefault(g,[]).append([int(p.split('/')[0])-1 for p in l.split()[1:]])
    _c['b']=(np.array(V),F); return _c['b']
def tgt(p):
    if p in _c: return _c[p]
    o=np.zeros_like(base()[0])
    for l in open(D+'targets/'+p+'.target'):
        s=l.split()
        if len(s)==4 and s[0][0]!='#': o[int(s[0])]=[float(x) for x in s[1:]]
    _c[p]=o; return o
class Human:
    def __init__(s, morph=None, head=1.15, legs=1.0, warp=None):
        V,F=base(); s.F=F; V=V.copy()
        m={'macrodetails/caucasian-female-young':1.0,'macrodetails/universal-female-young-averagemuscle-averageweight':.55,
           'macrodetails/universal-female-young-averagemuscle-minweight':.45,
           'macrodetails/proportions/female-young-averagemuscle-averageweight-idealproportions':.7}
        m.update(morph or {})
        for k,w in m.items(): V+=w*tgt(k)
        V=np.stack([V[:,0],-V[:,2],V[:,1]],1)*.1
        if warp:
            es,down,out,chin=warp
            ec=[V[sorted({a for f in F['helper-%s-eye'%q] for a in f})].mean(0) for q in 'lr']
            D=np.zeros_like(V)
            for e,sg in zip(ec,(1,-1)):
                d=np.linalg.norm((V-e)*[1,.8,1.1],axis=1); t=np.clip((.105-d)/.087,0,1); w=(t*t*(3-2*t)/(1+np.exp(-V[:,0]*sg/.007)))[:,None]; D+=w*((V-e)*[es-1,(es-1)*.8,(es-1)*1.12]+np.array([sg*out,-.002,-down]))
            V=V+D; mz=ec[0][2]-.062; w=np.exp(-((V[:,2]-(mz-.028))/.03)**2)*(V[:,2]>.575)*(V[:,1]<-.02); V[:,0]*=1-chin*w
            lt=np.linalg.norm(tgt('mouth/mouth-upperlip-volume-incr'),axis=1); lm=V[lt>lt.max()*.3].mean(0)
            q=(V-lm)*[1,.6,1.5]; m=np.exp(-(np.linalg.norm(q,axis=1)/.032)**2)*(V[:,1]<-.03); V[:,2]+=m*(.30+1.05*(es-1))*np.maximum(0,np.abs(V[:,0])-.004)*1.25; V[:,1]+=m*np.abs(V[:,0])*.12
        s.rest0=V.copy()
        rig=json.load(open(R+'rig.game_engine.json')); W=json.load(open(R+'weights.game_engine.json'))['weights']
        s.names=list(rig); s.par={n:rig[n]['parent'] for n in s.names}
        def cube(n): 
            i=sorted({a for f in F[n] for a in f}); return V[i].mean(0)
        def pos(e):
            if e['strategy']=='CUBE': return cube(e['cube_name'])
            if 'vertex_indices' in e: return V[e['vertex_indices']].mean(0)
            if 'vertex_index' in e: return V[e['vertex_index']]
            return np.array(e['default_position'])
        s.h={n:pos(rig[n]['head']) for n in s.names}; s.t={n:pos(rig[n]['tail']) for n in s.names}
        s.W=np.zeros((len(V),len(s.names)))
        for j,n in enumerate(s.names):
            for i,w in W.get(n,[]): s.W[i,j]=w
        t=s.W.sum(1); s.un=t<1e-6; s.W[t>0]/=t[t>0][:,None]
        ground=V[sorted({a for f in F['body'] for a in f})][:,2].min()
        s.V=V; s.ground=ground; s.head=head; s.legs=legs
        s.pose={}
    def rot(s,b,axis,deg): 
        M=Matrix.Rotation(np.radians(deg),4,axis); s.pose[b]=M@s.pose.get(b,Matrix()) ; return s
    def solve(s):
        G={}
        order=[];
        def add(n):
            if n in order: return
            if s.par[n]: add(s.par[n])
            order.append(n)
        for n in s.names: add(n)
        for n in order:
            h=Vector(s.h[n]); L=s.pose.get(n,Matrix())
            if n=='head': L=L@Matrix.Scale(s.head,4)
            if n in('thigh_l','thigh_r') and s.legs!=1: L=L@Matrix.Scale(s.legs,4,(0,0,1))
            l=Matrix.Translation(h)@L@Matrix.Translation(-h)
            G[n]=(G[s.par[n]] if s.par[n] else Matrix())@l
        s.G=G
        A=np.stack([np.array(G[n]) for n in s.names]); 
        H=np.c_[s.V,np.ones(len(s.V))]
        P=np.einsum('vj,jab,vb->va',s.W,A,H)[:,:3].copy()
        bi=np.array(sorted({a for f in s.F['body'] for a in f}))
        for i in np.where(s.un)[0]:
            pass
        s.off=float(-P[bi][:,2].min()); P[:,2]+=s.off; s.P=P
        return s
    def pt(s,bone,p):   # rest-space point -> posed
        v=s.G[bone]@Vector(p); return Vector((v.x,v.y,v.z+0)) if False else v+Vector((0,0,s.dz))
    @property
    def dz(s):
        return s.off
    def mesh(s,name,groups,mat,keep=None,off=0,sub=1,fn=None,coll=None):
        fs=[f for g in groups for f in s.F[g]]
        if keep: fs=[f for f in fs if keep(s.V[f].mean(0))]
        ids=sorted({a for f in fs for a in f}); mp={a:i for i,a in enumerate(ids)}
        P=s.P[ids].copy()
        if fn: P=fn(P,s.V[ids])
        me=bpy.data.meshes.new(name); me.from_pydata(P.tolist(),[],[[mp[a] for a in f] for f in fs]); me.update()
        if off:
            n=np.array([v.normal for v in me.vertices]); 
            for v,k in zip(me.vertices,n): v.co=v.co+Vector(k*off)
        for p in me.polygons: p.use_smooth=True
        o=bpy.data.objects.new(name,me); (coll or bpy.context.scene.collection).objects.link(o)
        if mat: me.materials.append(mat)
        if sub: 
            md=o.modifiers.new('s','SUBSURF'); md.levels=md.render_levels=sub
        o['ids']=ids
        return o
