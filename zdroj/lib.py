import bpy, bmesh, math, random, numpy as np
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree
from human import Human, base, tgt
import warnings; warnings.filterwarnings('ignore')
S={'style':'soft','ink':.0035}
def lin(h):
    if not isinstance(h,str): return tuple(h[:3])
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c)
def reset(style,ink=.0035):
    bpy.ops.wm.read_factory_settings(use_empty=True); S['style']=style; S['ink']=ink; _m.clear()
_m={}
def M(col,kind='plain',rough=.6,metal=0,emit=0,col2=None,scale=1,alpha=1):
    key=(str(col),kind,rough,metal,emit,str(col2),scale,alpha)
    if key in _m: return _m[key]
    if S.get('exp'):
        m=bpy.data.materials.new('x'); m['spec']=__import__('json').dumps(dict(c=col if isinstance(col,str) else '#%02x%02x%02x'%tuple(round(255*(12.92*x if x<=.0031308 else 1.055*x**(1/2.4)-.055)) for x in [min(1,max(0,q)) for q in col]),k=kind,r=rough,m=metal,e=emit)); m.use_nodes=True
        if isinstance(col,str) and col[0]=='#': m.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(*lin(col),1)
        _m[key]=m; return m
    m=bpy.data.materials.new(kind); m.use_nodes=True; nt=m.node_tree; N=nt.nodes; L=nt.links
    p=N['Principled BSDF']; c=lin(col); st=S['style']
    cs=None
    p.inputs['Base Color'].default_value=(*c,1); p.inputs['Roughness'].default_value=rough; p.inputs['Metallic'].default_value=metal
    if emit: p.inputs['Emission Color'].default_value=(*c,1); p.inputs['Emission Strength'].default_value=emit
    if alpha<1: p.inputs['Alpha'].default_value=alpha
    tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); L.new(tc.outputs['Object'],mp.inputs[0]); mp.inputs['Scale'].default_value=(scale,)*3
    c2=lin(col2) if col2 else tuple(x*.72 for x in c)
    def mix(fac):
        mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=(*c,1); mx.inputs[7].default_value=(*c2,1); L.new(fac,mx.inputs[0]); L.new(mx.outputs[2],p.inputs['Base Color']); return mx.outputs[2]
    def ramp(o,a,b,hard=False):
        r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=a; r.color_ramp.elements[1].position=b; L.new(o,r.inputs[0])
        if hard: r.color_ramp.interpolation='CONSTANT'
        return r.outputs[0]
    bump=None
    if kind=='planks':
        b=N.new('ShaderNodeTexBrick'); L.new(mp.outputs[0],b.inputs[0]); b.inputs['Color1'].default_value=(*c,1); b.inputs['Color2'].default_value=(*c2,1); b.inputs['Mortar'].default_value=(*[x*.45 for x in c],1)
        b.inputs['Scale'].default_value=1; b.inputs['Brick Width'].default_value=1.5; b.inputs['Row Height'].default_value=.16; b.inputs['Mortar Size'].default_value=.004 if st!='toon' else .006
        n=N.new('ShaderNodeTexNoise'); mp2=N.new('ShaderNodeMapping'); mp2.inputs['Scale'].default_value=(1.5,28,1); L.new(tc.outputs['Object'],mp2.inputs[0]); L.new(mp2.outputs[0],n.inputs[0]); n.inputs['Detail'].default_value=6
        mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value={'pbr':.55,'soft':.2,'toon':0,'clay':.1}[st]; L.new(b.outputs[0],mx.inputs[6]); L.new(ramp(n.outputs[0],.2,.75),mx.inputs[7]); L.new(mx.outputs[2],p.inputs['Base Color']); cs=mx.outputs[2]
    elif kind=='wood':
        n=N.new('ShaderNodeTexNoise'); mp.inputs['Scale'].default_value=(3,3,40) if scale==1 else (3,40,40); L.new(mp.outputs[0],n.inputs[0]); n.inputs['Detail'].default_value=5
        if st!='toon': cs=mix(ramp(n.outputs[0],.35,.7))
    elif kind=='fabric':
        w=N.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value=260; L.new(tc.outputs['Object'],w.inputs[0]); bump=(w.outputs[0],.25,.002)
        p.inputs['Sheen Weight'].default_value=.35; p.inputs['Roughness'].default_value=.9
    elif kind=='knit':
        w=N.new('ShaderNodeTexWave'); w.inputs['Scale'].default_value=60; w.bands_direction='X'; L.new(tc.outputs['Object'],w.inputs[0]); w.inputs['Distortion'].default_value=1.5; bump=(w.outputs[1],.55,.004); p.inputs['Roughness'].default_value=.95
        p.inputs['Sheen Weight'].default_value=.3
    elif kind=='plaid':
        a=N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['UV'],a.inputs[0]); outs=[]
        for k in (0,1):
            f=N.new('ShaderNodeMath'); f.operation='MULTIPLY'; f.inputs[1].default_value=scale*(1 if k else 1); L.new(a.outputs[k],f.inputs[0])
            g=N.new('ShaderNodeMath'); g.operation='FRACT'; L.new(f.outputs[0],g.inputs[0]); outs.append(ramp(g.outputs[0],.0,.62,True))
        ad=N.new('ShaderNodeMath'); ad.operation='ADD'; L.new(outs[0],ad.inputs[0]); L.new(outs[1],ad.inputs[1]); h=N.new('ShaderNodeMath'); h.operation='MULTIPLY'; h.inputs[1].default_value=.5; L.new(ad.outputs[0],h.inputs[0]); cs=mix(h.outputs[0])
    elif kind in('stripes','tiles','dots'):
        if kind=='stripes':
            w=N.new('ShaderNodeTexWave'); w.inputs['Scale'].default_value=scale; w.bands_direction='X'; L.new(tc.outputs['Object'],w.inputs[0]); cs=mix(ramp(w.outputs[1],.5,.52))
        elif kind=='tiles':
            w=N.new('ShaderNodeTexChecker'); w.inputs['Scale'].default_value=scale; L.new(tc.outputs['Object'],w.inputs[0]); cs=mix(w.outputs[1])
        else:
            w=N.new('ShaderNodeTexVoronoi'); w.inputs['Scale'].default_value=scale; w.inputs['Randomness'].default_value=.35; L.new(tc.outputs['Object'],w.inputs[0]); cs=mix(ramp(w.outputs[0],.22,.24)); 
    elif kind=='satin':
        p.inputs['Roughness'].default_value=.28; p.inputs['Sheen Weight'].default_value=.3; p.inputs['Anisotropic'].default_value=.5
    elif kind=='velvet': p.inputs['Sheen Weight'].default_value=1; p.inputs['Sheen Roughness'].default_value=.35; p.inputs['Roughness'].default_value=.75; p.inputs['Sheen Tint'].default_value=(*[min(1,x*2+.15) for x in c],1)
    elif kind=='sequin':
        w=N.new('ShaderNodeTexVoronoi'); w.inputs['Scale'].default_value=170; L.new(tc.outputs['Object'],w.inputs[0]); nm=N.new('ShaderNodeBump'); nm.inputs['Strength'].default_value=.9; nm.inputs['Distance'].default_value=.01; L.new(w.outputs[1],nm.inputs['Height']); L.new(nm.outputs[0],p.inputs['Normal']); p.inputs['Metallic'].default_value=.75; p.inputs['Roughness'].default_value=.25
    elif kind=='skin':
        at=N.new('ShaderNodeVertexColor'); at.layer_name='tint'; L.new(at.outputs[0],p.inputs['Base Color']); cs=at.outputs[0]
        p.inputs['Subsurface Weight'].default_value=.25; p.inputs['Subsurface Radius'].default_value=(.02,.008,.005); p.inputs['Subsurface Scale'].default_value=.6
        p.inputs['Roughness'].default_value=.48
    elif kind=='hair':
        p.inputs['Roughness'].default_value=.38; p.inputs['Specular IOR Level'].default_value=.6
        n=N.new('ShaderNodeObjectInfo'); 
    if st=='clay' and kind not in('glass',) and not emit:
        n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=14; n.inputs['Detail'].default_value=3; L.new(tc.outputs['Object'],n.inputs[0]); bump=(n.outputs[0],.55,.02)
        p.inputs['Roughness'].default_value=.62; p.inputs['Subsurface Weight'].default_value=.2; p.inputs['Subsurface Radius'].default_value=(.03,.02,.02); p.inputs['Subsurface Scale'].default_value=.5; p.inputs['Metallic'].default_value=0
    if st=='soft' and kind not in('skin','satin','hair','sequin') and not metal: p.inputs['Roughness'].default_value=max(rough,.7)
    if bump and st!='toon':
        nm=N.new('ShaderNodeBump'); nm.inputs['Strength'].default_value=bump[1]; nm.inputs['Distance'].default_value=bump[2]; L.new(bump[0],nm.inputs['Height']); L.new(nm.outputs[0],p.inputs['Normal'])
    if st=='toon' and not emit and alpha==1:
        t=N.new('ShaderNodeBsdfToon'); t.inputs['Size'].default_value=.62; t.inputs['Smooth'].default_value=.06; e=N.new('ShaderNodeEmission'); e.inputs[1].default_value=.52 if kind=='skin' else .36; ad=N.new('ShaderNodeAddShader')
        for q in (t.inputs[0],e.inputs[0]):
            if cs: L.new(cs,q)
            else: q.default_value=(*c,1)
        L.new(t.outputs[0],ad.inputs[0]); L.new(e.outputs[0],ad.inputs[1]); L.new(ad.outputs[0],N['Material Output'].inputs[0])
    _m[key]=m; return m
def ink():
    if 'ink' in _m: return _m['ink']
    m=bpy.data.materials.new('ink'); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; N.clear()
    o=N.new('ShaderNodeOutputMaterial'); e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=(*lin('#2b1b2e'),1); t=N.new('ShaderNodeBsdfTransparent'); g=N.new('ShaderNodeNewGeometry'); lp=N.new('ShaderNodeLightPath'); mx=N.new('ShaderNodeMixShader')
    a=N.new('ShaderNodeMath'); a.operation='SUBTRACT'; a.inputs[0].default_value=1; L.new(g.outputs['Backfacing'],a.inputs[1]); b=N.new('ShaderNodeMath'); b.operation='MULTIPLY'; L.new(a.outputs[0],b.inputs[0]); L.new(lp.outputs['Is Camera Ray'],b.inputs[1])
    L.new(b.outputs[0],mx.inputs[0]); L.new(t.outputs[0],mx.inputs[1]); L.new(e.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],o.inputs[0]); _m['ink']=m; return m
def outline_all():
    for o in list(bpy.context.scene.objects):
        if o.type=='CURVE' or o.type=='FONT':
            bpy.context.view_layer.objects.active=o; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.ops.object.convert(target='MESH')
        if o.type!='MESH' or o.get('noink'): continue
        n=len(o.data.materials) or 1
        o.data.materials.append(ink()); md=o.modifiers.new('ink','SOLIDIFY'); md.thickness=-(o.get('ink') or S['ink']); md.offset=-1; md.use_flip_normals=True; md.use_rim=False; md.material_offset=n
        if 'ik' in o.vertex_groups: md.vertex_group='ik'; md.thickness_vertex_group=.3
        sc=o.matrix_world.to_scale() if False else o.scale; md.thickness/= max(.01,(abs(sc.x)+abs(sc.y)+abs(sc.z))/3)
def link(o,mat=None,smooth=True,noink=False):
    bpy.context.scene.collection.objects.link(o)
    if mat and hasattr(o.data,'materials'): o.data.materials.append(mat)
    if smooth and o.type=='MESH':
        for p in o.data.polygons: p.use_smooth=True
    if noink: o['noink']=1
    return o
def mesh(v,f,mat,smooth=True,name='m',noink=False):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(x) for x in v],[],f); me.update(); return link(bpy.data.objects.new(name,me),mat,smooth,noink)
def box(loc,dim,mat,bev=.01,rz=0,noink=False,seg=3):
    x,y,z=[d/2 for d in dim]; v=[(a*x,b*y,c*z) for a in(-1,1) for b in(-1,1) for c in(-1,1)]
    o=mesh(v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],mat,False,'box',noink); o.location=loc; o.rotation_euler.z=rz
    if S['style']=='clay': bev=max(bev,min(.035,min(dim)*.35))
    if S['style'] in('soft','toon'): bev=max(bev,min(.015,min(dim)*.3))
    if bev:
        b=o.modifiers.new('b','BEVEL'); b.width=min(bev,min(dim)*.49); b.segments=seg
        for p in o.data.polygons: p.use_smooth=True
        w=o.modifiers.new('wn','WEIGHTED_NORMAL')
    return o
def squish(loc,dim,mat,e=.35,rot=(0,0,0),n=40,ez=None):
    if S.get('exp'): n=min(n,26 if max(dim)>.2 else 16)
    ez=ez or e; f=lambda w,m:math.copysign(abs(w)**m,w); v=[];q=[]
    for i in range(n//2+1):
        a=-math.pi/2+math.pi*i/(n//2)
        for j in range(n):
            b=2*math.pi*j/n; v.append((dim[0]/2*f(math.cos(a),ez)*f(math.cos(b),e),dim[1]/2*f(math.cos(a),ez)*f(math.sin(b),e),dim[2]/2*f(math.sin(a),ez)))
    for i in range(n//2):
        for j in range(n): q.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
    o=mesh(v,q,mat); o.location=loc; o.rotation_euler=rot; return o
def lathe(prof,mat,loc=(0,0,0),n=48,cap=True,wob=None,**k):
    if S.get('exp'): n=min(n,36)
    v=[];q=[]
    for r,z in prof:
        for j in range(n):
            b=2*math.pi*j/n; rr=r*(wob(b,z) if wob else 1); v.append((rr*math.cos(b),rr*math.sin(b),z))
    for i in range(len(prof)-1):
        for j in range(n): q.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
    if cap: q.append(tuple(range(n))[::-1]); q.append(tuple(range((len(prof)-1)*n,len(prof)*n)))
    o=mesh(v,q,mat,**k); o.location=loc; return o
def cyl(loc,r,h,mat,r2=None,n=40,**k): 
    r2=r if r2 is None else r2; b=min(.006,r*.3,h*.3); return lathe([(r-b,0),(r,b),(r2,h-b),(r2-b if r2>b else r2,h)],mat,loc,n,**k)
def tube(pts,r,mat,taper=None,flat=1,tilt=0,res=8,cyclic=False,noink=False):
    c=bpy.data.curves.new('t','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=3; c.resolution_u=res
    if S.get('exp'): c.bevel_resolution=1 if r<.02 else 2; c.resolution_u=min(res,3)
    c.use_fill_caps=True
    s=c.splines.new('NURBS'); s.points.add(len(pts)-1); s.use_endpoint_u=True; s.order_u=4; s.use_cyclic_u=cyclic
    for i,p in enumerate(pts): s.points[i].co=(*p,1); s.points[i].radius=taper(i/(len(pts)-1)) if taper else 1
    o=bpy.data.objects.new('t',c); link(o,mat); 
    if noink: o['noink']=1
    return o
def between(a,b,r,mat):return tube([Vector(a).lerp(Vector(b),t) for t in(0,.33,.66,1)],r,mat)
def group(fn,loc=(0,0,0),rz=0,s=1):
    before=set(bpy.context.scene.objects); r=fn(); T=Matrix.Translation(loc)@Matrix.Rotation(rz,4,'Z')@Matrix.Scale(s,4)
    for o in bpy.context.scene.objects:
        if o not in before and not o.parent: o.matrix_world=T@o.matrix_basis
    return r
# ------------------------------------------------ postava
MORPHS={'eyes/l-eye-scale-incr':.9,'eyes/r-eye-scale-incr':.9,'nose/nose-scale-horiz-decr':.5,'nose/nose-scale-vert-decr':.3,'nose/nose-volume-decr':.4,'nose/nose-point-up':.3,
 'mouth/mouth-upperlip-volume-incr':.35,'mouth/mouth-lowerlip-volume-incr':.35,'head/head-oval':.4,'chin/chin-width-decr':.3,'head/head-age-decr':.2,
 'expression/units/caucasian/mouth-corner-puller':.85,'macrodetails/universal-female-young-averagemuscle-averageweight':.3,'macrodetails/universal-female-young-averagemuscle-minweight':.7,'mouth/mouth-scale-horiz-incr':.25,'torso/torso-scale-horiz-decr':.25,'eyes/l-eye-height2-incr':.25,'eyes/r-eye-height2-incr':.25}
def ell(h,z):
    b=h._body; V=h.V[b]; m=(abs(V[:,2]-z)<.02)&(abs(V[:,0])<.21); v=V[m]; return (v[:,0].max(),(v[:,1].max()-v[:,1].min())/2,(v[:,1].max()+v[:,1].min())/2)
BN=['pelvis','spine','neck','head','arm_l','fore_l','hand_l','arm_r','fore_r','hand_r','thigh_l','calf_l','foot_l','thigh_r','calf_r','foot_r']
def bonew(h):
    if hasattr(h,'_bw'): return h._bw
    m={'pelvis':0,'Root':0,'spine_01':1,'spine_02':1,'spine_03':1,'clavicle_l':1,'clavicle_r':1,'neck_01':2,'head':3}
    for s,k in(('l',4),('r',7)): m['upperarm_'+s]=k; m['lowerarm_'+s]=k+1
    for s,k in(('l',10),('r',13)): m['thigh_'+s]=k; m['calf_'+s]=k+1; m['foot_'+s]=k+2; m['ball_'+s]=k+2
    w=np.zeros((len(h.V),16))
    for j,n in enumerate(h.names): w[:,m.get(n,6 if n.endswith('_l') else 9)]+=h.W[:,j]
    h._bw=w; return w
def vgroups(o,wv):
    for q,n in enumerate(BN):
        vg=o.vertex_groups.new(name=n)
        for i,w in enumerate(wv):
            if w[q]>.004: vg.add([i],float(w[q]),'REPLACE')
def garment(h,mat,keep,cuts=(),off=.008,smooth=3,thick=.004,groups=('helper-tights',),fn=None,sub=1,noink=False):
    fs=[f for g in groups for f in h.F[g]]; ids=sorted({a for f in fs for a in f}); mp={a:i for i,a in enumerate(ids)}
    bm=bmesh.new(); L=bm.verts.layers.float_vector.new('pose'); vs=[]
    WL=[bm.verts.layers.float.new('w%d'%q) for q in range(len(BN))] if S.get('exp') else []; WW=bonew(h) if WL else None
    for a in ids:
        v=bm.verts.new(h.V[a]); v[L]=Vector(h.P[a]); vs.append(v)
        for q,y in enumerate(WL): v[y]=WW[a,q]
    for f in fs:
        try: bm.faces.new([vs[mp[a]] for a in f])
        except ValueError: pass
    for co,no,flt in cuts:
        fc=[f for f in bm.faces if flt(f.calc_center_median())]; g=set(fc)
        for f in fc: g.update(f.edges); g.update(f.verts)
        bmesh.ops.bisect_plane(bm,geom=list(g),plane_co=co,plane_no=no,dist=.0008)
    bmesh.ops.delete(bm,geom=[f for f in bm.faces if not keep(f.calc_center_median())],context='FACES')
    bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS')
    rest=[v.co.copy() for v in bm.verts]
    for v in bm.verts: v.co=v[L]
    bm.normal_update()
    for v,r in zip(bm.verts,rest):
        v.co=v.co+v.normal*off
        if fn: v.co=fn(v.co,r)
    wv=[[v[y] for y in WL] for v in bm.verts]
    me=bpy.data.meshes.new('g'); bm.to_mesh(me); bm.free(); o=link(bpy.data.objects.new('g',me),mat,noink=noink)
    if WL: vgroups(o,wv)
    if smooth: s=o.modifiers.new('sm','SMOOTH'); s.factor=.5; s.iterations=smooth
    if thick: s=o.modifiers.new('so','SOLIDIFY'); s.thickness=thick; s.offset=1
    s=o.modifiers.new('ss','SUBSURF'); s.levels=s.render_levels=sub; return o
class Girl:
    def __init__(g,skin='#e9ae8a',hair='#5a3626',eye='#4b7f8f',lip='#c9626a',head=1.15,legs=1.0,pose='stand',morph=None,eyes=1.0,blush=.35,brow=None,warp=None,face=None):
        g.face=face
        m=dict(MORPHS); m['eyes/l-eye-scale-incr']=m['eyes/r-eye-scale-incr']=.9*eyes; m.update(morph or {})
        if S['style']=='toon': m['expression/units/caucasian/mouth-corner-puller']=.4
        if head>1.4: m.update({'nose/nose-scale-horiz-decr':.9,'nose/nose-scale-vert-decr':.9,'nose/nose-volume-decr':.8,'nose/nose-scale-depth-decr':.7,'head/head-round':.3,'chin/chin-height-decr':.6,'mouth/mouth-scale-horiz-decr':.25,'mouth/mouth-scale-horiz-incr':0,'mouth/mouth-trans-up':.2})
        h=g.h=Human(m,head,legs,warp); g.hairc=hair; g.skin=skin; g.eye=eye
        P={'stand':[('upperarm_l','Y',26),('upperarm_r','Y',-30),('lowerarm_l','Y',4),('thigh_l','Y',5),('thigh_r','Y',-3),('head','Y',4)],
           'hip':[('upperarm_l','Y',-4),('upperarm_l','X',14),('lowerarm_l','Y',92),('lowerarm_l','Z',-8),('upperarm_r','Y',-30),('thigh_l','Y',2),('thigh_r','Y',-4),('head','Y',-6),('spine_02','Y',3),('pelvis','Y',-2)],
           'wave':[('upperarm_l','Y',28),('upperarm_r','Y',18),('lowerarm_r','Y',86),('lowerarm_r','X',-10),('thigh_l','Y',4),('thigh_r','Y',-3),('head','Y',5)],
           'bag':[('upperarm_l','Y',26),('upperarm_r','Y',-24),('lowerarm_r','X',-95),('lowerarm_r','Y',8),('thigh_l','Y',5),('thigh_r','Y',-2),('head','Y',-5)],
           'bind':[],'walk':[('upperarm_l','Y',26),('upperarm_l','X',16),('upperarm_r','Y',-28),('upperarm_r','X',-16),('thigh_l','X',-9),('thigh_r','X',7),('foot_r','X',5),('thigh_l','Y',6),('thigh_r','Y',-6),('head','Y',3)]}[pose]
        for b,a,d in P: h.rot(b,a,d)
        AIM={'stand':(((.30,.04,-1),(.16,-.18,-1)),((-.30,.04,-1),(-.16,-.18,-1))),'hip':(((.92,.2,-1),(-.62,-.5,-.62)),((-.30,.04,-1),(-.14,-.2,-1))),
          'wave':(((.32,.04,-1),(.16,-.2,-1)),((-.85,-.1,-.62),(-.32,-.25,1))),'bag':(((.30,.05,-1),(.14,-.2,-1)),((-.32,.02,-1),(.08,-1,.28))),
          'walk':(((.28,-.22,-1),(.14,-.5,-1)),((-.28,.3,-1),(-.18,.08,-1)))}.get(pose,())
        for s,(u,w) in zip('lr',AIM):
            H_=h.h; a,b,c=[Vector(H_[k+'_'+s]) for k in('upperarm','lowerarm','hand')]
            U=(b-a).rotation_difference(Vector(u)).to_matrix().to_4x4(); h.pose['upperarm_'+s]=U
            h.pose['lowerarm_'+s]=(c-b).rotation_difference(U.inverted()@Vector(w)).to_matrix().to_4x4()
        g.pose=pose
        for s in 'lr':
            for f in('index','middle','ring','pinky'):
                for k in('01','02','03'): h.rot(f'{f}_{k}_{s}','Y',9 if s=='l' else -9)
        h._body=np.array(sorted({a for f in h.F['body'] for a in f})); g.lip=lip; g.blush=blush; g.brow=brow; g.hide=[]
    def solve(g): g.h.solve(); return g
    def heels(g,d=26):
        for s in 'lr': g.h.rot('foot_'+s,'X',d); g.h.rot('ball_'+s,'X',-d)
        g.heel=True
    def Hd(g): return Matrix.Translation((0,0,g.h.off))@g.h.G['head']
    def body(g):
        h=g.h
        if g.face: g.hide.append(lambda c:c.z>.605 or (c.z>.535 and c.y<-.05) or (c.z>.56 and c.y<-.02 and abs(c.x)>.035))
        def keep(c): return not any(f(c) for f in g.hide)
        fs=[f for f in h.F['body'] if keep(Vector(h.V[f].mean(0)))]; ids=sorted({a for f in fs for a in f}); mp={a:i for i,a in enumerate(ids)}
        o=mesh(h.P[ids],[[mp[a] for a in f] for f in fs],M(g.skin,'skin'),name='body')
        c=np.tile(np.array(lin(g.skin)),(len(ids),1)); V=h.V[ids]
        lm=np.linalg.norm(tgt('mouth/mouth-upperlip-volume-incr')[ids],axis=1)+np.linalg.norm(tgt('mouth/mouth-lowerlip-volume-incr')[ids],axis=1); lm=np.clip(lm/max(lm.max(),1e-3)*3.2-.45,0,1)[:,None]
        ec=[np.mean(h.V[sorted({a for f in h.F[f'helper-{s}-eye'] for a in f})],0) for s in 'lr']
        for e in ec:
            q=e+np.array([.012*np.sign(e[0]),-.0,-.034]); d=np.linalg.norm((V-q)*[1,.6,1.25],axis=1); w=np.exp(-(d/.02)**2)[:,None]*g.blush; c=c*(1-w)+w*np.array(lin('#e8706c'))
            d=np.linalg.norm((V-(e+np.array([0,-.01,.012])))*[1,1,1.3],axis=1); w=np.exp(-(d/.014)**2)[:,None]*.28; c=c*(1-w)+w*np.array(lin('#a8604e'))
        c=c*(1-lm)+lm*np.array(lin(g.lip))
        a=o.data.color_attributes.new('tint','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.c_[c,np.ones(len(c))].ravel())
        vg=o.vertex_groups.new(name='ik'); fz=(V[:,1]<-.045)&(V[:,2]>.585); vg.add([int(i) for i in np.where(~fz)[0]],1,'REPLACE'); vg.add([int(i) for i in np.where(fz)[0]],.0,'REPLACE')
        s=o.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=2
        if g.face: return g.newface()
        H=g.Hd(); 
        for e,sd in zip(ec,'lr'):
            r=np.linalg.norm(h.V[sorted({a for f in h.F[f'helper-{sd}-eye'] for a in f})]-e,axis=1).max()*.985
            A=[0,6,12,13,18,24,30,31.5,34,45,70,110,180]; mats=[M('#120c10',rough=.05),M(g.eye,rough=.05),M([x*.45 for x in lin(g.eye)],rough=.05),M('#fbf8f4',rough=.08)]
            v=[];q=[];mi=[];n=40
            for ang in A:
                t=math.radians(ang*1.12 if ang<60 else ang)
                for j in range(n): b=2*math.pi*j/n; v.append((r*math.sin(t)*math.cos(b),-r*math.cos(t),r*math.sin(t)*math.sin(b)))
            for i in range(len(A)-1):
                k=0 if A[i]<13 else 1 if A[i]<30 else 2 if A[i]<34 else 3
                for j in range(n): q.append((i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n)); mi.append(k)
            eo=mesh(v,q,mats[0],noink=True)
            for m in mats[1:]: eo.data.materials.append(m)
            for p,k in zip(eo.data.polygons,mi): p.material_index=k
            eo.matrix_world=H@Matrix.Translation(e)@Matrix.Rotation(math.radians(-2 if sd=='l' else 2),4,'Z')
            hl=squish((0,0,0),(.0052,.002,.0062),M('#ffffff',emit=1.6),1); hl['noink']=1; hl.matrix_world=H@Matrix.Translation(Vector(e)+Vector((-.0042,-r*1.0,.0048)))
            la=[h.F[f'helper-{sd}-eyelashes-{k}'] for k in(1,2)]; fs=la[0]+la[1]; ii=sorted({a for f in fs for a in f}); mm={a:i for i,a in enumerate(ii)}
            lo=mesh(h.P[ii],[[mm[a] for a in f] for f in la[1]],M('#1c1114'),noink=True); sm=lo.modifiers.new('x','SOLIDIFY'); sm.thickness=.0014
        bv=BVHTree.FromPolygons([tuple(x) for x in h.V],h.F['body']); bc=M(g.brow or [x*.6 for x in lin(g.hairc)],'plain',.8)
        for e,sgn in zip(ec,(1,-1)):
            pts=[]
            for t in(0,.2,.45,.7,.9,1):
                x=e[0]+sgn*(-.017+.041*t); z=e[2]+.0215*(1+(h.head>1.4)*.55)+.0075*math.sin(t*2.3)-.006*max(0,t-.7)/.3; hit=bv.ray_cast(Vector((x,-1,z)),Vector((0,1,0)))[0]; pts.append(H@(hit+Vector((0,-.0008,0))))
            tube(pts,.0031,bc,lambda t:[.6,1,1,.85,.5,.15][round(t*5)]*(1.35 if h.head>1.4 else 1.1),noink=True)
        g.bv=bv; return g
    def newface(g):
        h=g.h; H=g.Hd(); V=h.V[h._body]; hd=V[V[:,2]>.70]; top=hd[:,2].max(); k=g.face
        P={'oci':dict(w=1.24,chin=.142,e=(.0175,.0225),ex=.040,ez=-.032,kind='iris',lash=1,mouth=(.013,.0065),nose=.0055,brow=.0026),
           'knoflik':dict(w=1.30,chin=.134,e=(.0090,.0125),ex=.041,ez=-.038,kind='dot',lash=0,mouth=(.012,.007),nose=.0065,brow=.0022),
           'jemny':dict(w=1.17,chin=.150,e=(.0155,.0165),ex=.0365,ez=-.031,kind='iris',lash=1,mouth=(.015,.0055),nose=.0062,brow=.0026),
           'usmev':dict(w=1.28,chin=.136,e=(.0145,.0190),ex=.042,ez=-.036,kind='dot',lash=1,mouth=(.015,.011),nose=.0055,brow=.0026,open=1)}[k]
        cy=(hd[:,1].max()+hd[:,1].min())/2+.004; cz=top-.098; rx=hd[:,0].max()*P['w']; ry=.094; n=72; v=[];q=[]
        for i in range(n//2+1):
            a=-math.pi/2+math.pi*i/(n//2); s=math.sin(a); c=math.cos(a)
            zz=s*(.097 if s>0 else P['chin']*.92); c2=c**(1 if s>0 else .80); ch=1+(.07*math.exp(-((s+.42)/.28)**2)); 
            for j in range(n): b=2*math.pi*j/n; fy=1-(.16*max(0,-s)**1.5 if math.sin(b)>0 else .06*max(0,-s)); v.append((rx*c2*math.cos(b)*ch,ry*c2*math.sin(b)*fy,zz))
        for i in range(n//2):
            for j in range(n): q.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
        O=Vector((0,cy,cz)); W=[Vector(p)+O for p in v]; bv=BVHTree.FromPolygons([tuple(p) for p in W],q); o=mesh([H@p for p in W],q,M(g.skin,'skin'),name='head')
        def on(x,z): hit=bv.ray_cast(O+Vector((x,-1,z)),Vector((0,1,0))); return hit[0],hit[1] if hit[1].y<0 else -hit[1]
        col=np.tile(np.array(lin(g.skin)),(len(W),1)); A=np.array([tuple(p-O) for p in W])
        for sg in(1,-1):
            d=np.linalg.norm((A-[sg*(P['ex']+.010),0,P['ez']-.030])*[1,0,1.35],axis=1); w=(np.exp(-(d/.0155)**2)*(A[:,1]<0))[:,None]*.5; col=col*(1-w)+w*np.array(lin('#f0706e'))
        at=o.data.color_attributes.new('tint','FLOAT_COLOR','POINT'); at.data.foreach_set('color',np.c_[col,np.ones(len(col))].ravel())
        def disc(x,z,a,b,mat,lift=.0,th=.35,emit=0):
            p,nn=on(x,z); bn='mouth' if z<ez-.02 else 'eye_l' if x>0 else 'eye_r'; e=squish((0,0,0),(2*a,2*a*th,2*b),mat,1,n=48); R=(-nn).to_track_quat('Y','Z').to_matrix().to_4x4(); e.matrix_world=H@Matrix.Translation(p+nn*lift)@R; e['noink']=1; e['bone']=bn; return e
        dk=M('#2a171c',rough=.12); a,b=P['e']; ex,ez=P['ex'],P['ez']; ln=M('#3a1f26',rough=.6)
        for sg in(1,-1):
            x=sg*ex
            if P['kind']=='iris':
                disc(x,ez,a,b,M('#fffdfb',rough=.15),0,.22); xi=x-sg*.0012
                disc(xi,ez-.0008,a*.80,b*.82,M([t*.5 for t in lin(g.eye)],rough=.1),.0021,.2); disc(xi,ez-.0022,a*.70,b*.70,M(g.eye,rough=.1),.0029,.2); disc(xi,ez-.0002,a*.40,b*.45,dk,.0040,.2); t0=.0056
            else: disc(x,ez,a,b,dk,0,.45); t0=.45*a+.0004
            wt=M('#ffffff',emit=1.5); disc(x-a*.28,ez+b*.36,a*.26,b*.24,wt,t0,.2); disc(x+a*.26,ez-b*.34,a*.12,b*.11,wt,t0,.2)
            if P['lash']:
                pts=[]
                for t in np.linspace(0,1,9): an=math.radians(158-136*t); p,nn=on(x+sg*a*1.06*-math.cos(an) if 0 else x+sg*(-a*1.06*math.cos(math.radians(22+136*t))),ez+b*1.04*math.sin(math.radians(22+136*t))); pts.append(H@(p+nn*.0024))
                tube(pts,.0021,ln,lambda t:.35+1.0*t if t<.8 else 1.15,noink=True)['bone']='eye_l' if sg>0 else 'eye_r'
                p,nn=on(x+sg*a*1.0,ez+b*.42); p2,n2=on(x+sg*a*1.42,ez+b*.86); tube([H@(p+nn*.002),H@(p.lerp(p2,.4)+nn*.003),H@(p.lerp(p2,.75)+nn*.003),H@(p2+n2*.003)],.0019,ln,lambda t:1-.8*t,noink=True)['bone']='eye_l' if sg>0 else 'eye_r'
            pts=[]
            for t in np.linspace(0,1,6): p,nn=on(sg*(ex-.0125+.026*t),ez+b+.0105+.0045*math.sin(t*2.7)); pts.append(H@(p+nn*.0006))
            tube(pts,P['brow'],M(g.brow or [t*.6 for t in lin(g.hairc)],rough=.8),lambda t:.6+.55*math.sin(math.pi*min(1,t+.12)),noink=True)
            e=squish((0,0,0),(.020,.030,.040),M(g.skin),1,n=28); e.matrix_world=H@Matrix.Translation(O+Vector((sg*rx*1.02,.006,-.036)))
        nz=ez-b-.0035 if P['kind']=='iris' else ez-.013
        p,nn=on(0,nz); e=squish((0,0,0),(P['nose']*2.1,P['nose']*1.7,P['nose']*1.5),M([t*f for t,f in zip(lin(g.skin),(1,.84,.78))],rough=.5),1,n=28); e.matrix_world=H@Matrix.Translation(p); e['noink']=1
        mw,md=P['mouth']; mz=nz-.0205; lip=M(g.lip,rough=.5)
        if P.get('open'):
            vs=[]; N=24
            for i in range(N): an=math.pi*i/(N-1); p,nn=on(-mw*math.cos(an),mz-md*math.sin(an)); vs.append(H@(p+nn*.0006))
            mesh(vs,[tuple(range(N))],M('#8e2f3c',rough=.6),False,noink=True)['bone']='mouth'; disc(0,mz-md*.72,mw*.42,md*.24,M('#f08a8a',rough=.5),.0004,.12)
            tube([H@(on(-mw*1.08+2.16*mw*t,mz+.0003)[0]+Vector((0,-.0008,0))) for t in np.linspace(0,1,7)],.0012,ln,noink=True)['bone']='mouth'
        else: tube([H@(on(-mw+2*mw*t,mz+md*((2*t-1)**2)-md*.5)[0]+Vector((0,-.0004,0))) for t in np.linspace(0,1,9)],.0023,lip,lambda t:.45+.75*math.sin(math.pi*t),noink=True)
        g.bv=bv; g.fO=O; g.frx=rx; g.eyez=ez; g.eyex=ex; g.on=on; g.mz=mz; g.blushw=col; return g
    def hair(g,kind='long',length=.34,wave=.012,vol=1.0,n=92,seed=1,part=-.018):
        h=g.h; H=g.Hd(); rnd=random.Random(seed); V=h.V[h._body]; hd=V[V[:,2]>.70]; top=hd[:,2].max()
        cy=(hd[:,1].max()+hd[:,1].min())/2+.012; cz=top-.098; rx=hd[:,0].max()*(1.0 if not g.face else {'jemny':1.10}.get(g.face,1.18)); ry=.098; rz=.101
        mats=[M([min(1,x*k) for x in lin(g.hairc)],'hair') for k in(.78,.95,1.12,1.3)]; C=Vector((0,cy,cz))
        def E(d,s=1): return C+Vector((d.x*rx,d.y*ry,d.z*rz))*s
        # čepice z vlasů
        fs=[f for f in h.F['body'] if (lambda c:c[2]>.655 and (c[1]>-.052+max(0,(.728-c[2]))*1.1 or c[2]>.758) and not(abs(c[0])>.066 and c[2]<.70 and c[1]<.0))(h.V[f].mean(0))]
        ii=sorted({a for f in fs for a in f}); mm={a:i for i,a in enumerate(ii)}; cap=mesh([H@Vector(h.V[a]) for a in ii],[[mm[a] for a in f] for f in fs],mats[0])
        s=cap.modifiers.new('d','DISPLACE'); s.strength=.006; s.mid_level=0; s=cap.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=1
        up=kind in('bun','pony'); 
        def lock(p,r,tp,m,flat=None):
            o=tube([H@q for q in p],r,m,tp,res=6); o.visible_shadow=S['style']!='toon'
        def curtainbangs():
            if g.face:
                for sg in(1,-1):
                    for i in range(17):
                        u=i/16; p=[]; a=Vector((part/rx+sg*.05,-.35-.42*(1-u),.9)).normalized(); b=Vector((sg*(.50+.52*u),-1.0+.42*u,.40-.42*u)).normalized(); e=Vector((sg*(1.0+.04*u),-.62+.2*u,-.25-.3*u)).normalized()
                        for k in range(5): t=k/4; p.append(E(a.slerp(b,t),1.085+.05*math.sin(t*2.6)))
                        for k in range(1,5): t=k/4; p.append(E(b.slerp(e,t),1.105+.03*math.sin(t*3)))
                        lock(p,.0098,lambda t:(.4+t*2) if t<.35 else max(.08,1.1-((t-.35)/.65)**2.2),mats[rnd.randrange(4)])
        if up:
            B=Vector((0,.72,.62 if kind=='bun' else .35)).normalized(); 
            for i in range(n):
                a=2*math.pi*i/n; hl=[Vector((math.sin(a)*.98,-math.cos(a)*.93,.36 if math.cos(a)>.6 else (.16 if math.cos(a)>.25 else (.05 if math.cos(a)>-.1 else -.45))))]; d0=hl[0].normalized(); p=[]
                for k in range(7):
                    t=k/6; d=d0.slerp(B,t) if d0.angle(B)<3 else d0; p.append(E(d,.985+.06*min(1,t*3)+.03*math.sin(t*3.1)*vol+rnd.uniform(-.006,.006)))
                lock(p,.0105,lambda t:.3+1.1*math.sin(math.pi*min(1,t*.75+.05)),mats[rnd.randrange(4)])
            bp=E(B,1.28 if kind=='bun' else 1.1)
            if g.face:
                v=[];q=[];nn=36
                for i in range(nn//2+1):
                    aa=-math.pi/2+math.pi*i/(nn//2)
                    for j in range(nn): b=2*math.pi*j/nn; v.append(Vector((math.cos(aa)*math.cos(b),math.cos(aa)*math.sin(b),math.sin(aa))))
                for i in range(nn//2):
                    for j in range(nn):
                        f=(i*nn+j,i*nn+(j+1)%nn,(i+1)*nn+(j+1)%nn,(i+1)*nn+j); c=sum((v[k] for k in f),Vector())/4
                        if c.y>.02-.95*max(0,c.z) and c.z>-.62: q.append(f)
                us=sorted({k for f in q for k in f}); mp={k:i for i,k in enumerate(us)}; mesh([H@E(v[k],1.035) for k in us],[[mp[k] for k in f] for f in q],mats[1])
            if kind=='bun':
                for i in range(26):
                    ax=Vector((rnd.gauss(0,1),rnd.gauss(0,1),rnd.gauss(0,1))).normalized(); u=ax.orthogonal().normalized(); w=ax.cross(u); R=.043*vol; a0=rnd.random()*6
                    lock([bp+(u*math.cos(a0+t*.62)+w*math.sin(a0+t*.62))*R+ax*.012*rnd.uniform(-1,1) for t in range(8)],.012,lambda t:.4+.8*math.sin(math.pi*t),mats[rnd.randrange(4)])
            else:
                for i in range(34):
                    a=rnd.random()*6.28; q=rnd.random()**.5*.032*vol; p=[bp+Vector((0,-.02,0))]; ph=rnd.random()*6
                    for k in range(1,9):
                        t=k/8; sp=q*(1.5*math.sin(math.pi*min(1,t*.8+.15))); p.append(bp+Vector((math.cos(a)*sp+wave*math.sin(ph+t*7),.055*math.sin(t*1.9)+math.sin(a)*sp,-length*t+.035*math.sin(t*3))))
                    lock(p,.0125,lambda t:1.05*(1-t**3)+.05,mats[rnd.randrange(4)])
                lathe([(.022,-.01),(.026,0),(.022,.01)],M(g.lip),H@bp)
            curtainbangs()
            if g.face: return g
            for sg in(-1,1):
                lock([E(Vector((sg*.75,-.62,.45)).normalized(),1.05),E(Vector((sg*.98,-.55,-.1)).normalized(),1.09),E(Vector((sg*.98,-.55,-.55)).normalized(),1.1),E(Vector((sg*.86,-.6,-1.0)).normalized(),1.2)],.0055,lambda t:1-.8*t,mats[2])
            return g
        fr=kind=='fringe' or kind=='bob'
        for i in range(n*2):
            sg=1 if i%2 else -1; u=(i//2+rnd.random()*.6)/n; phi=math.radians((52+128*u) if not g.face else (70+110*u)) if not fr else math.radians(58+122*u)
            y0=-.72+1.0*u; rt=Vector((part/rx,y0,.95)); rt=rt.normalized(); tg=Vector((sg*math.sin(phi),-math.cos(phi),-.18)).normalized(); lay=1.055+.05*rnd.random()*vol; p=[]
            for k in range(6):
                t=k/5; p.append(E(rt.slerp(tg,t),lay+.055*vol*math.sin(t*2.6)))
            q=p[-1]; ln=length*(rnd.uniform(.86,1.05)); ph=rnd.random()*6.28; m=7; fwd=max(0,-tg.y)
            for k in range(1,m+1):
                t=k/m; z=q.z-ln*t; out=.012*vol*math.sin(t*2.6)
                if z<.50: out+=min(.05,(.50-z)*.5)*(1 if abs(tg.x)>.35 else .3)
                w=wave*math.sin(ph*.25+t*9+i*.05)*t; curl=-.03*max(0,t-.75)*4 if kind=='bob' else 0
                yy=q.y+(.018*vol*math.sin(t*2) if tg.y>0 else -.004*t)+w*.6
                if z<.52 and tg.y<-.05: yy=min(yy,-.055-min(.06,(.52-z)*.42))
                if z<.52 and tg.y>=-.05: yy=max(yy,.04+min(.045,(.52-z)*.35))
                p.append(Vector((q.x+math.copysign(1,q.x)*out+w+curl*math.copysign(1,q.x),yy,z)))
            lock(p,.0098,lambda t:(.35+t*2.2 if t<.3 else 1.0)*(1 if t<.72 else max(.06,1-((t-.72)/.28)**1.6)),mats[rnd.randrange(4)])
        if not fr: curtainbangs()
        if fr:
            for i in range(26):
                x=-1+2*i/25; p=[]; a=Vector((part/rx*.4,-.45,.95)).normalized(); b=Vector((x*.74,-1.0,.17+.05*abs(x))).normalized()
                for k in range(6): t=k/5; p.append(E(a.slerp(b,t),1.075+.05*math.sin(t*2.4)))
                lock(p,.0092,lambda t:(.5+t) if t<.6 else 1.1-(t-.6)*1.6,mats[rnd.randrange(4)])
        return g
    # oblečení --------------------------------------------------
    def arm(g,s,t):
        a,b,c=[Vector(g.h.h[k+'_'+s]) for k in('upperarm','lowerarm','hand')]; return (a.lerp(b,t),(b-a).normalized()) if t<=1 else (b.lerp(c,t-1),(c-b).normalized())
    def top(g,mat,sleeve=1.9,hem=.04,neck='crew',off=.01,smooth=4,open_=0,thick=.004,loose=0,noink=False):
        cuts=[((0,0,hem),(0,0,1),lambda c:abs(c.x)<.24 and c.z<.3)]; A={}
        for s,sg in(('l',1),('r',-1)):
            if sleeve is not None:
                p,n=g.arm(s,sleeve); A[sg]=(p,n); cuts.append((p,n,lambda c,sg=sg:c.x*sg>.12 and c.z<.56 and (c.x*sg>.17)))
            else: cuts.append(((sg*.128,0,.4),(1,0,0),lambda c,sg=sg:c.x*sg>.05 and c.z>.22))
        nz={'crew':.532,'turtle':.60,'v':.52,'scoop':.44,'square':.41,'straight':.385}[neck]
        if open_: nz=.512
        if neck in('crew','turtle'): cuts.append(((0,-.06,nz),(0,-.35 if neck=='crew' else 0,1),lambda c:abs(c.x)<.13 and c.z>.4))
        if neck=='v':
            for sg in(1,-1): cuts.append(((0,0,.36),(sg*1,0,-.42),lambda c,sg=sg:c.y<0 and c.x*sg>-.01 and c.z>.2 and abs(c.x)<.12))
            cuts.append(((0,.0,.51),(0,0,1),lambda c:abs(c.x)<.12 and c.z>.4))
        if neck in('scoop','square','straight'): cuts.append(((0,0,nz),(0,.0,1),lambda c:c.z>.3 and abs(c.x)<.2)); cuts+= [((sg*.088,0,0),(1,0,0),lambda c:c.z>.3 and abs(c.x)<.16) for sg in(1,-1)]
        if open_: cuts+=[((sg*open_,0,0),(1,0,0),lambda c:c.y<.0 and abs(c.x)<.1) for sg in(1,-1)]
        def keep(c):
            sg=1 if c.x>0 else -1; ax=abs(c.x)
            if c.z<hem and ax<.25: return False
            if sleeve is not None and ax>.17 and (c-A[sg][0]).dot(A[sg][1])>0: return False
            if sleeve is None and ax>.128: return False
            if neck in('crew','turtle') and ax<.13 and (c-Vector((0,-.06,nz))).dot(Vector((0,-.35 if neck=='crew' else 0,1)))>0: return False
            if neck=='v' and ax<.12 and (c.z>.51 or (c.y<0 and c.z>.36 and ax*1<(c.z-.36)*.42)): return False
            if neck in('scoop','square','straight') and ax<.2 and c.z>nz and (neck=='straight' or ax<.088 or ax>.128): return False
            if open_ and c.y<0 and ax<open_: return False
            return True
        def fn(p,r):
            if loose and abs(r.x)<.25 and r.z<.33: 
                c=Vector((g.waist.x,g.waist.y,p.z)); d=p-c; t=min(1,(.33-r.z)/.25); return c+d*(1+loose*t)
            return p
        g.hide.append(lambda c:abs(c.x)<.13 and hem+.02<c.z<(.33 if neck=='v' else .36 if neck in('scoop','square','straight') or open_ else .47) and not(open_ and c.y<0 and abs(c.x)<open_+.02))
        return garment(g.h,mat,keep,cuts,off,smooth,thick,fn=fn,noink=noink)
    @property
    def waist(g): return g.h.pt('pelvis',(0,ell(g.h,.12)[2],.12))
    def lower(g,mat,hem=-.72,waist=.125,off=.007,wide=0,smooth=2,thick=.003):
        h=g.h; cuts=[((0,0,hem),(0,0,1),lambda c:c.z<hem+.2),((0,0,waist),(0,0,1),lambda c:c.z<.3 and abs(c.x)<.24 and c.z>0)]
        def keep(c): return hem<c.z<waist and not(abs(c.x)>.25 and c.z>.0)
        J={sg:[(h.h[k+s],h.pt(k+s,h.h[k+s])) for k in('thigh_','calf_','foot_')] for s,sg in(('l',1),('r',-1))}
        def fn(p,r):
            if wide and r.z<-.06:
                a,b,c=J[1 if r.x>0 else -1]; 
                q=a[1].lerp(b[1],(a[0][2]-r.z)/(a[0][2]-b[0][2])) if r.z>b[0][2] else b[1].lerp(c[1],min(1.1,(b[0][2]-r.z)/(b[0][2]-c[0][2])))
                d=p-q; d.z=0; t=(-.06-r.z)/.66; sgn=1 if r.x>0 else -1; ln=max(d.length,1e-4)
                e=d/ln*(wide*t); 
                if e.x*sgn<0: e.x*=.45
                return p+e
            return p
        g.hide.append(lambda c:hem+.03<c.z<waist-.02 and not abs(c.x)>.25)
        return garment(h,mat,keep,cuts,off,smooth,thick,fn=fn)
    def skirt(g,mat,z0=.125,z1=-.2,flare=.1,pleats=0,amp=.05,off=.012,n=192,rows=22,curve=1.0,thick=True):
        h=g.h; v=[];q=[];uv=[]; 
        for i in range(rows+1):
            t=i/rows; z=z0+(z1-z0)*t; w=ell(h,z0); b=ell(h,max(z,-.0)); 
            for j in range(n):
                a=2*math.pi*j/n; ph=(a*pleats/(2*math.pi))%1 if pleats else 0; k=1+amp*(t**.6)*((abs(ph-.5)*2-.5)) if pleats else 1
                rx=(max(b[0],w[0]+flare*t**curve)+off)*k; ry=(max(b[1],w[1]+flare*t**curve)+off*1.2)*k
                p=h.pt('pelvis',(rx*math.cos(a),w[2]*(1-min(1,t*2))+b[2]*min(1,t*2)+ry*math.sin(a),z)); v.append(p); 
        for i in range(rows):
            for j in range(n): q.append((i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n)); uv.append([(j/n*(pleats or 16),i/rows*4),(j/n*(pleats or 16),(i+1)/rows*4),((j+1)/n*(pleats or 16),(i+1)/rows*4),((j+1)/n*(pleats or 16),i/rows*4)])
        o=mesh(v,q,mat); ul=o.data.uv_layers.new(); ul.data.foreach_set('uv',[x for f in uv for c in f for x in c])
        s=o.modifiers.new('so','SOLIDIFY'); s.thickness=.004; g.hide.append(lambda c:max(z1+(.05 if S.get('exp') else .12),-.36 if S.get('exp') else -.12)<c.z<z0-.015 and abs(c.x)<.21); return o
    def belt(g,mat,z=.125,r=.012,buckle=None):
        if S.get('exp'):
            g._belt=True; w=ell(g.h,z); n=72; hh=max(.013,min(.024,r*1.7)); R=[]
            for dz,o in((-hh,.012),(-hh*.92,.0215),(-hh*.6,.0245),(hh*.6,.0245),(hh*.92,.0215),(hh,.012)): R.append([g.h.pt('pelvis',((w[0]+o)*math.cos(a),w[2]+(w[1]+o*1.15)*math.sin(a),z+dz)) for a in[2*math.pi*k/n for k in range(n)]])
            mesh([p for r_ in R for p in r_],[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(5) for j in range(n)],mat)
            if buckle: p=g.h.pt('pelvis',(0,w[2]-w[1]-.031,z)); box(p,(.044,.012,hh*2.15),buckle,.004); box(p+Vector((0,-.004,0)),(.026,.010,hh*1.15),mat,.003)
            return
        w=ell(g.h,z); n=40; tube([g.h.pt('pelvis',((w[0]+.007)*math.cos(a),w[2]+(w[1]+.009)*math.sin(a),z)) for a in[2*math.pi*k/n for k in range(n)]],r,mat,cyclic=True)
        if buckle: p=g.h.pt('pelvis',(0,w[2]-w[1]-.034,z)); box(p,(.035,.01,.03),buckle,.004)
    def shoes(g,mat,sole=None,kind='low',sock=None):
        h=g.h; hl=getattr(g,'heel',False)
        for s,sg in(('l',1),('r',-1)):
            b=[a for a in h._body if h.V[a][0]*sg>0 and h.V[a][2]<(-.765 if kind!='pump' else -.784)]; P=h.P[b]; bm=bmesh.new()
            for p in P: bm.verts.new(p)
            r=bmesh.ops.convex_hull(bm,input=bm.verts); bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS'); me=bpy.data.meshes.new('sh'); bm.to_mesh(me); bm.free()
            o=link(bpy.data.objects.new('sh',me),mat); rm=o.modifiers.new('r','REMESH'); rm.mode='VOXEL'; rm.voxel_size=.005; sm=o.modifiers.new('sm','SMOOTH'); sm.iterations=8; d=o.modifiers.new('d','DISPLACE'); d.strength=.009 if kind!='pump' else .004; d.mid_level=0
            for p in o.data.polygons: p.use_smooth=True
            rm.use_smooth_shade=True
            if sole and not hl:
                bm=bmesh.new(); xy=[Vector((p[0],p[1])) for p in P]; from mathutils.geometry import convex_hull_2d; H=convex_hull_2d(xy); c=sum(xy,Vector((0,0)))/len(xy); ring=[xy[i] for i in H]; ring=[p+(p-c).normalized()*.011 for p in ring]; m=len(ring); zm=P[:,2].min()
                mesh([(p.x,p.y,zm-.012) for p in ring]+[(p.x,p.y,zm+.014) for p in ring],[tuple(range(m))[::-1],tuple(range(m,2*m))]+[(i,(i+1)%m,m+(i+1)%m,m+i) for i in range(m)],sole,False)
            if hl:
                k=h.pt('foot_'+s,Vector(h.h['foot_'+s])+Vector((0,.022,-.055))); cyl((k.x,k.y,0),.007,k.z,sole or mat,.02,n=20)
        g.hide.append(lambda c:c.z<(-.772 if kind!='pump' else -.80))
        if kind=='boot': garment(h,mat,lambda c:c.z<-.52,[((0,0,-.52),(0,0,1),lambda c:c.z<-.4)],.013,3,.004); g.hide.append(lambda c:c.z<-.54)
        if sock: garment(h,sock,lambda c:-.785<c.z<-.44,[((0,0,-.44),(0,0,1),lambda c:c.z<-.3)],.004,1,.003); g.hide.append(lambda c:c.z<-.46)
        return g
    def collar(g,mat,w=.034):
        for sg in(1,-1):
            pts=[]; 
            T=lambda p:g.h.pt('spine_03',p)
            a=[(0,.065,.525),(sg*.05,.04,.525),(sg*.066,-.005,.515),(sg*.052,-.05,.495),(sg*.012,-.083,.468)]; b=[(0,.088,.50),(sg*.07,.062,.497),(sg*.098,.0,.478),(sg*.085,-.075,.452),(sg*.04,-.112,.425)]
            v=[T(p) for p in a]+[T(p) for p in b]; f=[(i,i+1,i+6,i+5) if sg>0 else (i,i+5,i+6,i+1) for i in range(4)]; o=mesh(v,f,mat); s=o.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=2; s=o.modifiers.new('t','SOLIDIFY'); s.thickness=.005
    def lapels(g,mat):
        for sg in(1,-1):
            pts=[(sg*.045,.505),(sg*.052,.45),(sg*.045,.38),(sg*.032,.30),(sg*.024,.22)]; ou=[(sg*.075,.50),(sg*.105,.42),(sg*.092,.37),(sg*.062,.29),(sg*.026,.215)]; v=[]
            for row in(pts,ou):
                for x,z in row:
                    q=g.bvh_t.ray_cast(Vector((x,-1,z)),Vector((0,1,0)))[0] or Vector((x,-.06,z)); v.append(g.h.pt('spine_03',q+Vector((0,-.026,0))))
            f=[(i,i+1,i+6,i+5) if sg<0 else (i,i+5,i+6,i+1) for i in range(4)]; o=mesh(v,f,mat); s=o.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=2; s.subdivision_type='SIMPLE' if False else 'CATMULL_CLARK'; s=o.modifiers.new('t','SOLIDIFY'); s.thickness=.005
    @property
    def bvh_t(g):
        if not hasattr(g,'_bt'): g._bt=BVHTree.FromPolygons([tuple(x) for x in g.h.V],g.h.F['body'])
        return g._bt
    def buttons(g,mat,zs,off=.02,x=0):
        for z in zs:
            q=g.bvh_t.ray_cast(Vector((x,-1,z)),Vector((0,1,0)))[0]; squish(g.h.pt('spine_03' if z>.24 else 'spine_01',q+Vector((0,-off,0))),(.014,.006,.014),mat,1)
    def bag(g,mat,mat2,side='r',size=.24,strap=True):
        if g.pose=='wave': side='l'
        h=g.h; p=h.pt('hand_'+side,h.t['hand_'+side]); sg=1 if side=='l' else -1
        if g.pose=='bag' and side=='r':
            c=h.pt('lowerarm_r',Vector(h.h['lowerarm_r']).lerp(Vector(h.h['hand_r']),.55)); q=c+Vector((-.01,0,-size*.5-.115)); squish(q,(size,.09,size*.75),mat,.28); tube([q+Vector((-size*.3,0,size*.34)),q+Vector((-size*.3,0,size*.34+.13)),q+Vector((size*.3,0,size*.34+.13)),q+Vector((size*.3,0,size*.34))],.007,mat2); squish(q+Vector((0,-.046,.03)),(.03,.012,.022),mat2,.5); return
        q=p+Vector((sg*.02,0,-size*.62)); squish(q,(size*.4,size,size*.8),mat,.28); tube([q+Vector((0,-size*.28,size*.36)),q+Vector((0,-size*.25,size*.7)),q+Vector((0,size*.25,size*.7)),q+Vector((0,size*.28,size*.36))],.007,mat2)
    def earrings(g,mat,r=.008,drop=0):
        for sg in(1,-1):
            q=g.Hd()@Vector((sg*.0745,-.018,.683)); 
            squish(q,(r*2,r*2,r*2),mat,1)
            if drop: tube([q,q+Vector((0,0,-drop*.5)),q+Vector((0,0,-drop*.7)),q+Vector((0,0,-drop))],.003,mat); squish(q+Vector((0,0,-drop)),(r*2.2,r*1.4,r*3),mat,1)
    def necklace(g,mat,r=.003,z=.45,pend=None):
        pts=[]
        for k in range(9):
            x=-.062+.0155*k; zz=z+.055*(abs(x)/.062)**2; q=g.bvh_t.ray_cast(Vector((x,-1,zz)),Vector((0,1,0)))[0]; pts.append(g.h.pt('spine_03',q+Vector((0,-.003,0))))
        tube(pts,r,mat)
        if pend: squish(pts[4]+Vector((0,-.003,-.012)),(.014,.008,.02),pend,1)
# ------------------------------------------------ scéna
def cam(loc,look,lens=50,ortho=None,fstop=None,focus=None):
    c=bpy.data.cameras.new('c'); o=link(bpy.data.objects.new('c',c)); o.location=loc; o.rotation_euler=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); c.lens=lens
    if ortho: c.type='ORTHO'; c.ortho_scale=ortho
    if fstop: c.dof.use_dof=True; c.dof.aperture_fstop=fstop; c.dof.focus_distance=(Vector(focus or look)-Vector(loc)).length
    bpy.context.scene.camera=o; return o
def world(col,s=1,top=None):
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=(*lin(col),1); b.inputs[1].default_value=s
def area(loc,look,e,size=1,col='#ffffff',cv=True):
    l=bpy.data.lights.new('a','AREA'); l.energy=e; l.size=size; l.color=lin(col); o=link(bpy.data.objects.new('a',l)); o.location=loc; o.rotation_euler=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False; o.visible_glossy=S.get('gl',False); return o
def sun(rot,e,ang=3,col='#fff3dd'):
    l=bpy.data.lights.new('s','SUN'); l.energy=e; l.angle=math.radians(ang); l.color=lin(col); o=link(bpy.data.objects.new('s',l)); o.rotation_euler=[math.radians(x) for x in rot]
def point(loc,e,r=.05,col='#ffd9a0'):
    l=bpy.data.lights.new('p','POINT'); l.energy=e; l.shadow_soft_size=r; l.color=lin(col); o=link(bpy.data.objects.new('p',l)); o.location=loc
def spot(loc,look,e,deg=30,col='#ffffff',blend=.4,r=.1):
    l=bpy.data.lights.new('sp','SPOT'); l.energy=e; l.spot_size=math.radians(deg); l.spot_blend=blend; l.color=lin(col); l.shadow_soft_size=r; o=link(bpy.data.objects.new('sp',l)); o.location=loc; o.rotation_euler=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
def render(path,w=1600,h=1000,spp=48,transp=False,view='AgX',look='AgX - Medium High Contrast',exp=0):
    if S['style']=='toon': outline_all()
    s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=spp; s.cycles.use_denoising=True; s.cycles.max_bounces=6; s.render.resolution_x=w; s.render.resolution_y=h; s.render.film_transparent=transp; s.render.threads_mode='AUTO'; s.cycles.transparent_max_bounces=16
    s.view_settings.view_transform=view; s.view_settings.exposure=exp
    if look: s.view_settings.look=look
    s.render.image_settings.file_format='PNG'; s.render.filepath=path; bpy.ops.render.render(write_still=True)

# ------------------------------------------------ nábytek (čelem k -Y, počátek na zemi)
def legs(w,d,h,mat,r=.018,inset=.06,splay=.03,z=0):
    for a in(-1,1):
        for b in(-1,1): tube([(a*(w/2-inset),b*(d/2-inset),h),(a*(w/2-inset+splay*.5),b*(d/2-inset+splay*.5),h/2),(a*(w/2-inset+splay),b*(d/2-inset+splay),z),(a*(w/2-inset+splay),b*(d/2-inset+splay),z)],r,mat,lambda t:1-.4*t)
def pillow(loc,s,mat,rx=-.35,rz=0): return squish(loc,(s,.15,s),mat,.55,(rx,0,rz),n=36)
def sofa(kind,m,lg,p1=None,p2=None,w=2.1):
    if kind=='mid':   # nožičky, rovné linie
        legs(w,.8,.17,lg,.022); box((0,0,.25),(w,.82,.17),m,.04)
        for sg in(-1,1): squish((sg*(w-.3)/4,-.05,.40),((w-.3)/2,.72,.17),m,.22); squish((sg*(w-.3)/4,.26,.66),((w-.3)/2,.22,.46),m,.25,(-.16,0,0)); box((sg*(w/2-.07),0,.43),(.14,.84,.42),m,.05)
        box((0,.36,.55),(w-.2,.12,.55),m,.05)
    elif kind=='round':  # oblá, bouclé
        n=9
        squish((0,0,.27),(w,.95,.42),m,.55); squish((0,-.04,.43),(w*.9,.8,.2),m,.6)
        tube([(w/2-.14,-.28,.5),(w/2-.1,.1,.56),(w*.3,.33,.62),(0,.37,.64),(-w*.3,.33,.62),(-w/2+.1,.1,.56),(-w/2+.14,-.28,.5)],.17,m)
    elif kind=='tuft':   # chesterfield / samet
        legs(w,.8,.14,lg,.025,splay=.01); box((0,0,.25),(w,.84,.2),m,.05); box((0,.32,.58),(w,.2,.56),m,.08); tube([(-w/2+.05,.33,.84),(-w*.2,.35,.86),(w*.2,.35,.86),(w/2-.05,.33,.84)],.085,m)
        for sg in(-1,1): box((sg*(w/2-.09),0,.46),(.18,.86,.36),m,.07); tube([(sg*(w/2-.07),.36,.66),(sg*(w/2-.07),0,.66),(sg*(w/2-.07),-.2,.66),(sg*(w/2-.07),-.44,.66)],.095,m); squish((sg*(w-.36)/4,-.06,.41),((w-.36)/2,.68,.17),m,.2)
        b=M([x*.55 for x in m.node_tree.nodes['Principled BSDF'].inputs[0].default_value[:3]],rough=.4)
        for r in range(2):
            for i in range(9): squish((-w/2+.26+i*(w-.52)/8+(.06 if r else 0)*(i<8),.212,.6+r*.13),(.03,.02,.03),b,1)
    elif kind=='corner':
        sofa('mid',m,lg,None,None,w); box((-(w/2)+.45,-.75,.25),(.9,.85,.17),m,.04); squish((-(w/2)+.47,-.72,.40),(.84,.9,.17),m,.22); 
        for sg in(-1,1): tube([(-(w/2)+.45+sg*.36,-1.1,.17),(-(w/2)+.45+sg*.36,-1.1,.1),(-(w/2)+.45+sg*.36,-1.1,.05),(-(w/2)+.45+sg*.36,-1.1,0)],.02,lg)
    if p1: pillow((-w/2+.42,.05,.66),.4,p1,-.3,.25)
    if p2: pillow((w/2-.42,.05,.66),.4,p2,-.3,-.25); 
def armchair(m,lg):
    legs(.78,.74,.2,lg,.018); squish((0,0,.33),(.78,.76,.26),m,.4); squish((0,-.05,.45),(.6,.62,.16),m,.35); tube([(.33,-.27,.52),(.34,.05,.62),(.2,.27,.74),(0,.31,.77),(-.2,.27,.74),(-.34,.05,.62),(-.33,-.27,.52)],.1,m)
def table_round(top,lg,r=.42,h=.38):
    cyl((0,0,h-.035),r,.035,top); 
    for k in range(3): a=k*2.09+.5; tube([(math.cos(a)*r*.55,math.sin(a)*r*.55,h-.03),(math.cos(a)*r*.65,math.sin(a)*r*.65,h*.6),(math.cos(a)*r*.75,math.sin(a)*r*.75,0),(math.cos(a)*r*.75,math.sin(a)*r*.75,0)],.018,lg)
def books(loc,cols,rz=.2,lay=True):
    z=loc[2]
    for i,c in enumerate(cols): h=.025+.012*(i%2); box((loc[0],loc[1],z+h/2),(.22-.02*i,.16-.01*i,h),M(c),.004,rz+.15*i); z+=h
    return z
def vase(loc,mat,s=1,stems=None,leaf=None):
    lathe([(.04*s,0),(.075*s,.05*s),(.085*s,.11*s),(.05*s,.19*s),(.032*s,.22*s),(.042*s,.25*s)],mat,loc)
    if stems:
        rnd=random.Random(3)
        for i in range(9):
            a=i*2.4; r=.10*s+.05*rnd.random(); h=(.34+.16*rnd.random())*s; b=Vector(loc)+Vector((0,0,.22*s)); e=b+Vector((math.cos(a)*r,math.sin(a)*r,h*.75)); tube([b,b.lerp(e,.4)+Vector((0,0,.05)),b.lerp(e,.8)+Vector((0,0,.03)),e],.004,leaf); 
            for k in range(5): q=k*1.256; squish(e+Vector((math.cos(q)*.02*s,math.sin(q)*.02*s,0)),(.038*s,.038*s,.034*s),stems,1,n=16)
            squish(e+Vector((0,0,.012*s)),(.022*s,.022*s,.022*s),M('#f2c14e'),1,n=12)
def leafmesh(L,W,mat,base,az,el,droop=.5,n=9,split=0):
    v=[];f=[]; dr=Vector((math.cos(az),math.sin(az),0)); sd=Vector((-math.sin(az),math.cos(az),0)); p=Vector(base); e=el
    for i in range(n+1):
        t=i/n; w=W*math.sin(math.pi*min(1,t*.93+.05))**.8*(1 if not split or i%2 else .62); v+= [p+sd*w/2+Vector((0,0,w*.18)),p,p-sd*w/2+Vector((0,0,w*.18))]; p=p+(dr*math.cos(e)+Vector((0,0,math.sin(e))))*L/n; e-=droop*2/n
    for i in range(n):
        for k in(0,1): a=i*3+k; f.append((a,a+1,a+4,a+3))
    o=mesh(v,f,mat); s=o.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=2; s=o.modifiers.new('t','SOLIDIFY'); s.thickness=.003; return o
def plant(pot,g1,g2,h=1.1,kind='monstera',seed=2,soil=None):
    rnd=random.Random(seed); lathe([(.12,0),(.16,.06),(.185,.27),(.19,.30),(.17,.30),(.165,.26)],pot); cyl((0,0,.24),.165,.02,M('#4a3224'))
    n=13
    for i in range(n):
        a=i*2.4+rnd.random()*.4; t=i/n; 
        if kind=='monstera':
            H=.35+(h-.45)*(1-t*.8); r=.12+.26*t; e=Vector((math.cos(a)*r,math.sin(a)*r,H)); tube([(0,0,.25),(math.cos(a)*r*.2,math.sin(a)*r*.2,.25+(H-.25)*.5),(math.cos(a)*r*.6,math.sin(a)*r*.6,H*.95),e],.009,g2); leafmesh(.36+.1*rnd.random(),.28,g1 if i%3 else g2,e,a,.5-.6*t,.75,split=1)
        else: leafmesh(h*(.65+.35*rnd.random()),.075,g1 if i%2 else g2,(math.cos(a)*.05,math.sin(a)*.05,.24),a,1.45-.35*t,.35 if kind=='snake' else 1.0)
def lamp_floor(metal,shade,glow='#ffcf8a',e=2,h=1.55):
    cyl((0,0,0),.15,.025,metal); tube([(0,0,0),(0,0,h*.4),(0,0,h*.7),(0,0,h)],.012,metal); o=lathe([(.21,h-.12),(.15,h+.18)],shade,cap=False); lathe([(.06,h),(.06,h+.08)],M(glow,emit=e*3)); point((0,0,h+.02),12*e,.06,glow)
def lamp_arc(metal,shade,glow='#ffcf8a',e=2):
    cyl((0,0,0),.17,.05,metal); tube([(0,0,0),(0,0,1.2),(.1,0,1.95),(.65,0,2.15),(1.05,0,1.95),(1.12,0,1.75)],.014,metal); lathe([(.2,1.55),(.19,1.62),(.14,1.71),(.03,1.76)],shade,(1.12,0,0),cap=False); squish((1.12,0,1.6),(.13,.13,.13),M(glow,emit=e*4),1); point((1.12,0,1.5),14*e,.08,glow)
def pendant(loc,shade,metal,glow='#ffd9a0',e=2,r=.24,top=2.7):
    x,y,z=loc; tube([(x,y,z+.1),(x,y,z+.4),(x,y,top-.2),(x,y,top)],.005,metal); lathe([(r,0),(r*.97,.05),(r*.7,.15),(r*.2,.21),(.02,.22)],shade,loc,cap=False); squish((x,y,z+.05),(.12,.12,.12),M(glow,emit=e*4),1); point((x,y,z-.05),12*e,.1,glow)
def rug(dim,mat,mat2=None,round_=False,loc=(0,0,0),rz=0):
    if round_: cyl((loc[0],loc[1],loc[2]),dim[0]/2,.018,mat,n=72); 
    else: box((loc[0],loc[1],loc[2]+.009),(dim[0],dim[1],.018),mat,.008,rz)
    if mat2:
        if round_: 
            for k,rr in enumerate((.40,.3)): lathe([(dim[0]*rr,.0185),(dim[0]*rr,.021),(dim[0]*(rr-.035),.021),(dim[0]*(rr-.035),.0185)],mat2,loc,72,cap=False)
        else: 
            box((loc[0],loc[1],loc[2]+.012),(dim[0]-.2,dim[1]-.2,.018),mat2,.004,rz); box((loc[0],loc[1],loc[2]+.014),(dim[0]-.27,dim[1]-.27,.018),mat,.004,rz)
def shelf(w,h,m,cols,seed=1,back=None,d=.3,plantm=None):
    rnd=random.Random(seed); t=.025
    for sg in(-1,1): box((sg*(w/2-t/2),0,h/2),(t,d,h),m,.004)
    if back: box((0,d/2-.01,h/2),(w-.02,.01,h-.02),back,0)
    n=max(2,round(h/.38))
    for i in range(n+1):
        z=t/2+(h-t)*i/n; box((0,0,z),(w-.02,d,t),m,.004)
        if i==n: continue
        x=-w/2+.05; H=(h-t)/n
        mode=rnd.choice(['b','b','d','m']); lim=w/2-.05 if mode=='b' else (.02 if mode=='m' else -9)
        while x<lim-.04: bw=rnd.uniform(.022,.045); bh=H*rnd.uniform(.55,.8); box((x+bw/2,-.02,z+t/2+bh/2),(bw-.002,.18,bh),M(rnd.choice(cols)),.003); x+=bw
        if mode!='b':
            for q in ([.2*w,-.22*w] if mode=='d' else [.25*w]):
                k=rnd.choice('vbs'); c=M(rnd.choice(cols)); s=H/.36
                if k=='v': lathe([(.04*s,0),(.07*s,.05*s),(.06*s,.12*s),(.03*s,.17*s),(.04*s,.19*s)],c,(q,-.02,z+t/2))
                elif k=='b': box((q,-.02,z+t/2+.07*s),(.18*s,.16,.14*s),c,.01)
                else: squish((q,-.02,z+t/2+.07*s),(.14*s,.14*s,.14*s),c,1)
def frame(loc,w,h,fr,bg,art,kind=0,ry=0):
    def f():
        box((0,0,0),(w,.03,h),fr,.004); box((0,-.012,0),(w-.05,.016,h-.05),M('#fbf7ef'),0); box((0,-.016,0),(w-.13,.012,h-.13),bg,0); y=-.024; W=w-.15;H=h-.15
        A=[M(a) for a in art]
        if kind==0: cyl((0,y+.001,0),1,.001,A[0]) if False else squish((W*.12,y,H*.14),(W*.42,.004,W*.42),A[0],1); squish((-W*.12,y,-H*.27),(W*.7,.005,H*.32),A[1],.8); squish((W*.2,y-.001,-H*.33),(W*.5,.005,H*.2),A[2 % len(A)],.8)
        if kind==1:
            tube([(0,y,-H*.42),(0.01,y,-H*.1),(-.01,y,H*.15),(0,y,H*.38)],.005,A[1]); 
            for i in range(7): sg=1 if i%2 else -1; o=squish((sg*W*.15,y,-H*.28+i*H*.1),(W*.32,.004,H*.09),A[i%2],1,(0,-sg*.6,0))
        if kind==2:
            for i in range(3): squish((0,y-.001*i,-H*.05-i*H*.03),(W*(.8-.22*i),.004,H*(.72-.2*i)),A[i%len(A)],1)
    group(f,loc,ry)
def curtain(x,y,z0,z1,w,mat,n=7,ax='x'):
    v=[];q=[];N=n*12
    for r in range(9):
        t=r/8
        for i in range(N+1): u=i/N; a=(w*(u-.5)); d=.045*math.sin(u*n*2*math.pi)*(.7+.4*t); v.append((x+a,y+d,z1+(z0-z1)*t) if ax=='x' else (x+d,y+a,z1+(z0-z1)*t))
    for r in range(8):
        for i in range(N): a=r*(N+1)+i; q.append((a,a+1,a+N+2,a+N+1))
    o=mesh(v,q,mat); s=o.modifiers.new('t','SOLIDIFY'); s.thickness=.006
def wall(axis,at,L,H,mat,win=None,t=.12,x0=0):
    """axis x: stěna podél x v y=at; win=(stred,sirka,z0,z1)"""
    def b(a0,a1,z0,z1):
        if a1-a0<=.001 or z1-z0<=.001: return
        c=((a0+a1)/2,at+t/2,(z0+z1)/2) if axis=='x' else (at-t/2,(a0+a1)/2,(z0+z1)/2); d=(a1-a0,t,z1-z0) if axis=='x' else (t,a1-a0,z1-z0)
        o=box(c,d,mat,0,noink=True); 
        for m_ in list(o.modifiers): o.modifiers.remove(m_)
    if not win: b(x0,x0+L,0,H); return
    c,w,z0,z1=win; b(x0,c-w/2,0,H); b(c+w/2,x0+L,0,H); b(c-w/2,c+w/2,0,z0); b(c-w/2,c+w/2,z1,H)
def window(axis,at,c,w,z0,z1,fr,cols=2,rows=2,t=.12):
    def f():
        for sg in(-1,1): box((sg*(w/2-.025),0,(z0+z1)/2),(.05,.07,z1-z0),fr,.006)
        for z in(z0+.025,z1-.025): box((0,0,z),(w,.07,.05),fr,.006)
        for i in range(1,cols): box((-w/2+w*i/cols,0,(z0+z1)/2),(.03,.05,z1-z0),fr,.004)
        for i in range(1,rows): box((0,0,z0+(z1-z0)*i/rows),(w,.05,.03),fr,.004)
        box((0,-.05,z0-.01),(w+.12,.24,.06),fr,.008)
    group(f,(c,at+t/2,0) if axis=='x' else (at-t/2,c,0),0 if axis=='x' else math.pi/2)
def tree(loc,s,g1,trunk,seed=0):
    rnd=random.Random(seed); x,y,z=loc; tube([(x,y,z),(x+.03*s,y,z+.4*s),(x-.02*s,y,z+.8*s),(x,y,z+1.2*s)],.07*s,trunk,lambda t:1-.4*t)
    for i in range(9): a=rnd.random()*6.28; r=rnd.random()*.42*s; q=rnd.uniform(.45,.8)*s; squish((x+math.cos(a)*r,y+math.sin(a)*r,z+(1.25+rnd.random()*.6)*s),(q,q,q*.9),g1[i%len(g1)],.95,n=24)

# ------------------------------------------------ outfity
G_=lambda c:M(c,metal=1,rough=.28)
def outfit(k,c,pose='stand',**kw):
    """k: typ, c: barvy"""
    g=Girl(pose=pose,**kw.get('girl',{})); hk=kw.get('hair',('long',.3))
    if k in('gown','cocktail','slip'): g.heels()
    g.solve(); F='fabric'
    if k=='campus':
        g.top(M(c[0],F),1.85,.02,'crew',.008); j=M(c[1],F); g.top(j,1.7,-.03,'crew',.018,6,open_=.045,thick=.006,loose=.2); g.collar(M(c[0],F)); g.lapels(M([x*.8 for x in lin(c[1])],F))
        g.skirt(M(c[2],'plaid',col2=c[3]),z1=-.19,flare=.11,pleats=16,amp=.12); g.shoes(M(c[4],rough=.3),M('#2a1a16'),sock=M(c[0],'knit')); g.bag(M(c[5],rough=.4),G_('#d9b45a'))
    if k=='suit':
        g.top(M(c[0],'satin'),1.8,.02,'v',.007); j=M(c[1],F); g.top(j,1.75,-.04,'crew',.018,6,open_=.045,thick=.006,loose=.16); g.lapels(M([x*.82 for x in lin(c[1])],F)); g.lower(j,wide=.03); g.shoes(M(c[4],rough=.25),M('#2a1a16')); g.bag(M(c[5],rough=.4),G_('#d9b45a')); g.earrings(G_('#d9b45a'),.005)
    if k=='knit':
        g.top(M(c[0],'knit'),1.92,.02,c[6] if len(c)>6 else 'crew',.016,6,loose=.12); g.lower(M(c[1],F),wide=.045); g.shoes(M(c[4]),M('#ffffff')); g.bag(M(c[5],rough=.5),M(c[5]))
    if k=='sundress':
        m=M(c[0],'dots',col2=c[1],scale=26); g.top(m,.35,.12,'square' if 0 else 'v',.009,3); g.skirt(m,z1=-.33,flare=.17,pleats=12,amp=.09); g.belt(M(c[2]),r=.011); g.shoes(M(c[4]),M('#ffffff')); g.bag(M(c[5],rough=.6),M(c[5])); g.top(M(c[0]),None,.12,'v',.004,noink=True) if 0 else None
    if k=='rock':
        g.top(M(c[0],F),.5,.07,'crew',.009); j=M(c[1],rough=.32); g.top(j,1.8,.05,'crew',.02,5,open_=.055,thick=.007,loose=.1); g.lapels(M([x*.8 for x in lin(c[1])],rough=.32)); g.skirt(M(c[2],F),z1=-.16,flare=.05,pleats=0); g.belt(M('#1d1a20'),r=.012,buckle=G_('#cfd3da')); g.shoes(M(c[4],rough=.35),M('#17141a'),'boot')
    if k=='coat':
        g.top(M(c[0],'knit'),1.85,.02,'turtle',.01,5); j=M(c[1],F); g.top(j,1.82,-.08,'crew',.024,6,open_=.05,thick=.007,loose=.3); g.lapels(M([x*.82 for x in lin(c[1])],F)); g.lower(M(c[2],F),wide=.012); g.shoes(M(c[4],rough=.45),M('#2a1a16'),'boot'); g.bag(M(c[5],rough=.5),G_('#d9b45a'))
    if k=='gown':
        m=M(c[0],c[1]); g.top(m,None,.12,'square',.006); g.skirt(m,z1=-.72,flare=.2,pleats=9,amp=.08,curve=1.5); g.belt(G_(c[2]),r=.008); g.shoes(G_(c[2]),kind='pump'); g.earrings(G_(c[2]),.006,.035); g.necklace(G_(c[2]))
    if k=='cocktail':
        m=M(c[0],c[1]); g.top(m,None,.12,'v',.006); g.skirt(m,z1=-.24,flare=.09,pleats=0 if c[1]=='sequin' else 14,amp=.08); g.shoes(G_(c[2]),kind='pump'); g.earrings(G_(c[2]),.006,.03); g.belt(M(c[3],'satin'),r=.01); g.bag(M(c[3],'satin'),G_(c[2]),side='l',size=.17)
    if k=='jump':
        m=M(c[0],F); g.top(m,None,.12,'v',.008); g.lower(m,wide=.05); g.belt(M(c[2]),r=.012,buckle=G_('#d9b45a')); g.shoes(M(c[4]),M('#ffffff')); g.earrings(G_('#d9b45a'),.007,.02)
    if k=='tee':
        g.top(M(c[0],kw.get('teek',F),col2=c[2],scale=kw.get('ts',9)),.6,.04,'crew',.013,5,loose=.06); g.lower(M(c[1],F),wide=.03); g.shoes(M(c[4]),M('#ffffff'))
    g.body(); g.hair(hk[0],hk[1],**(hk[2] if len(hk)>2 else {})); 
    return g

def fit(objs,ang=(0,-1,.12),pad=1.12,lens=85,asp=1):
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); P=[]
    for o in objs:
        if o.type not in('MESH','CURVE'): continue
        e=o.evaluated_get(dg); me=e.to_mesh(); P+=[e.matrix_world@v.co for v in me.vertices]; e.to_mesh_clear()
    lo=Vector([min(p[i] for p in P) for i in range(3)]); hi=Vector([max(p[i] for p in P) for i in range(3)]); c=(lo+hi)/2; w=max(hi.x-lo.x,(hi.z-lo.z+.35*(hi.y-lo.y)*abs(ang[2]))*asp)*pad
    d=Vector(ang).normalized(); cam(c+d*(w*lens/36+(hi.y-lo.y)*.35),c,lens)
