import sys,json,base64,gzip,os; sys.path.insert(0,'/home/claude/koncepty')
from lib import *
import lib
OUT='/home/claude/hra/data'; os.makedirs(OUT,exist_ok=True)
F='fabric'
DIRS=[]; 
for i in range(18):
    z=1-(i+.5)/18; r=math.sqrt(1-z*z); a=i*2.39996; DIRS.append((r*math.cos(a),r*math.sin(a),z))
def grab(objs,occ=None,skin=False,floor=False,ao=.35):
    """-> {matspec:{pos,nrm,ao,(si,sw),idx}} v souřadnicích three.js"""
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); parts={}; TV=[];TF=[]
    rows=[]
    for o in objs:
        if o.type not in('MESH','CURVE'): continue
        e=o.evaluated_get(dg); me=e.to_mesh(preserve_all_data_layers=True,depsgraph=dg); me.calc_loop_triangles()
        nl=len(me.loops); 
        if not nl: continue
        co=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); MW=np.array(o.matrix_world); co=co@MW[:3,:3].T+MW[:3,3]
        cn=np.empty(nl*3); me.corner_normals.foreach_get('vector',cn); cn=cn.reshape(-1,3)@np.linalg.inv(MW[:3,:3]); cn/=np.linalg.norm(cn,axis=1)[:,None]+1e-9
        vi=np.empty(nl,int); me.loops.foreach_get('vertex_index',vi); t=np.empty(len(me.loop_triangles)*3,int); me.loop_triangles.foreach_get('loops',t); mi=np.empty(len(me.loop_triangles),int); me.loop_triangles.foreach_get('material_index',mi)
        if np.linalg.det(MW[:3,:3])<0: t=t.reshape(-1,3)[:,::-1].ravel()
        W=None
        if skin:
            W=np.zeros((len(co),19)); b=o.get('bone')
            if b=='VG':
                nm=[g.name for g in o.vertex_groups]; gi=[(lib.BN+['eye_l','eye_r','mouth']).index(x) if x in lib.BN else -1 for x in nm]
                for i,v in enumerate(me.vertices):
                    for g in v.groups:
                        if gi[g.group]>=0: W[i,gi[g.group]]+=g.weight
            elif callable(BF.get(b)): W=BF[b](co)
            else: W[:,(lib.BN+['eye_l','eye_r','mouth']).index(b)]=1
            W[W.sum(1)<1e-5,0]=1
        bl=None
        if 'tint' in me.attributes and o.get('bl'):
            c=np.empty(len(co)*4); me.attributes['tint'].data.foreach_get('color',c); c=c.reshape(-1,4)[:,:3]; s=np.array(lin('#e9ae8a')); d=np.array(lin('#f0706e'))-s; bl=np.clip(((c-s)@d)/(d@d),0,1)
        if bl is None and skin and any(d.type=='SOLIDIFY' for d in o.modifiers):
            from mathutils.kdtree import KDTree
            bm=bmesh.new(); bm.from_mesh(o.data); be=[e for e in bm.edges if e.is_boundary]
            if be:
                pts=[p for e in be for p in (e.verts[0].co.copy(),(e.verts[0].co+e.verts[1].co)/2)]; kd=KDTree(len(pts)); [kd.insert(o.matrix_world@p,i) for i,p in enumerate(pts)]; kd.balance(); bl=np.array([max(0,1-kd.find(tuple(x))[2]/.034) for x in co])
            bm.free()
        base_=len(TV); TV+=[tuple(x) for x in co]; TF+=[tuple(int(q)+base_ for q in vi[x]) for x in t.reshape(-1,3)]
        for m in set(mi):
            mt=o.material_slots[m].material if o.material_slots else None; key=mt['spec'] if mt else '{}'
            L=t.reshape(-1,3)[mi==m].ravel(); rows.append((key,co[vi[L]],cn[L],W[vi[L]] if skin else None,bl[vi[L]] if bl is not None else np.zeros(len(L))))
        e.to_mesh_clear()
    if occ: 
        b0=len(TV); TV+=occ[0]; TF+=[tuple(q+b0 for q in f) for f in occ[1]]
    if floor: b0=len(TV); TV+=[(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0)]; TF+=[(b0,b0+1,b0+2),(b0,b0+2,b0+3)]
    bv=BVHTree.FromPolygons(TV,TF,all_triangles=True); out={}
    for key in dict.fromkeys(r[0] for r in rows):
        R=[r for r in rows if r[0]==key]; P=np.concatenate([r[1] for r in R]); N=np.concatenate([r[2] for r in R]); B=np.concatenate([r[4] for r in R])
        K=np.c_[np.round(P*20000),np.round(N*40)].astype(np.int32); _,fi,inv=np.unique(K,axis=0,return_index=True,return_inverse=True); inv=inv.ravel()
        # pořadí podle prvního výskytu kvůli kompresi
        od=np.argsort(fi); rk=np.empty_like(od); rk[od]=np.arange(len(od)); fi=fi[od]; inv=rk[inv]
        P,N,B=P[fi],N[fi],B[fi]; A=np.ones(len(P)); enc=np.zeros(len(P),bool)
        for i in range(len(P)):
            n=Vector(N[i]); p=Vector(P[i])+n*.004; a=n.orthogonal().normalized(); b=n.cross(a); h=0
            far=0
            for d in DIRS:
                hit=bv.ray_cast(p,a*d[0]+b*d[1]+n*d[2],1.5 if skin else ao)
                if hit[0] is not None:
                    far+=1
                    if hit[3]<ao: h+=1-.6*hit[3]/ao
            A[i]=1-h/len(DIRS); enc[i]=far==len(DIRS)
        inv=inv.reshape(-1,3)
        if skin:
            keep=~enc[inv].all(1); inv=inv[keep]
            if not len(inv): continue
            us=np.unique(inv); rm=np.zeros(len(P),int); rm[us]=np.arange(len(us)); inv=rm[inv]; fi=fi[us]; P,N,B,A=P[us],N[us],B[us],A[us]
        o=dict(pos=np.stack([P[:,0],P[:,2],-P[:,1]],1),nrm=np.stack([N[:,0],N[:,2],-N[:,1]],1),ao=A,bl=B if B.max()>.01 else None,idx=inv.reshape(-1,3))
        if skin:
            W=np.concatenate([r[3] for r in R])[fi]; si=np.argsort(-W,1)[:,:4]; sw=np.take_along_axis(W,si,1); sw/=sw.sum(1)[:,None]; o['si']=si; o['sw']=sw
        out[key]=o
    return out
def pack(models,fn,quiet=False):
    """models:{id:{'parts':{key:arrays},'meta':..}}"""
    buf=bytearray(); man={}
    def put(a):
        while len(buf)%4: buf.append(0)
        off=len(buf); buf.extend(a.tobytes()); return off
    def d16(rows):   # rozdíly + zvlášť dolní a horní bajty
        o=b''
        for a in rows:
            a=a.astype(np.int64); d=np.diff(a,prepend=0)&0xffff; o+=(d&255).astype('u1').tobytes()+(d>>8).astype('u1').tobytes()
        return np.frombuffer(o,'u1')
    def d8(rows): return np.concatenate([(np.diff(a.astype(np.int64),prepend=0)&255).astype('u1') for a in rows])
    tot=0
    for k,(parts,meta) in models.items():
        L=[]
        for key,o in parts.items():
            P=o['pos']; Q=8191; lo=P.min(0); sp=max((P.max(0)-lo).max(),1e-4); q=np.round((P-lo)/sp*Q).astype(np.int64); n=len(P); assert n<65536; tot+=len(o['idx'])
            e=dict(m=json.loads(key),n=n,lo=[round(float(x),5) for x in lo],sp=round(float(sp)/Q,9),p=put(d16([q[:,0],q[:,1],q[:,2]])),
                   nr=put(d8((np.round(o['nrm']*30)*4).astype(np.int64).T)),a=put(d8([np.round(np.clip(o['ao'],0,1)*31)*8])),i=put(d16([o['idx'].ravel()])),t=int(o['idx'].size))
            if o['bl'] is not None: e['b']=put(np.round(o['bl']*255).astype('u1'))
            if 'si' in o: e['si']=put(d8(o['si'].T)); e['sw']=put(d8((np.clip(np.round(o['sw']*255),0,255)).T))
            if 'fm' in o: e['fm']=put(o['fm'].astype('<u4'))
            L.append(e)
        man[k]=dict(parts=L,**meta)
    z=gzip.compress(bytes(buf),9); 
    open(f'{OUT}/{fn}.js','w').write(f'// 3D modely (vygenerováno v Blenderu skriptem zdroj/export.py)\nexport const manifest={json.dumps(man,separators=(",",":"),ensure_ascii=False)};\nexport const data="{base64.b64encode(z).decode()}";\n')
    print(fn,'tris',tot,'raw',len(buf),'gz',len(z))
BF={}
