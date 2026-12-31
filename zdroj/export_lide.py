# Publikum: šest zjednodušených postav v pevných pózách
src=open('/home/claude/hra/_head.py').read() if __import__('os').path.exists('/home/claude/hra/_head.py') else open('_head.py').read(); src=src[:src.index("for k,f in A.items(): item(k,f)")]
exec(src)
lib_tube=lib.tube
def tube3(pts,r,mat,taper=None,flat=1,tilt=0,res=8,cyclic=False,noink=False): return lib_tube(pts,r*1.35,mat,taper,flat,tilt,3,cyclic,noink)
lib.tube=tube3
def low(o,r):
    if o.type=='MESH' and len(o.data.vertices)>40: d=o.modifiers.new('dec','DECIMATE'); d.ratio=r
POZ={'tleska':(((.36,-.35,-.9),(-.40,-.85,.30)),((-.36,-.35,-.9),(.40,-.85,.30))),'foti':(((.42,-.55,-.75),(-.42,-.62,.72)),((-.42,-.55,-.75),(.42,-.62,.72))),'hura':(((.60,-.12,.72),(.14,-.10,1)),((-.60,-.12,.72),(-.14,-.10,1))),'mava':(((.28,.02,-1),(.14,-.16,-1)),((-.80,-.22,-.30),(-.34,-.30,1))),'stoj':(((.28,.02,-1),(-.30,-.80,-.10)),((-.28,.02,-1),(.30,-.80,-.10)))}
def clovek(k,poza,obl,vl,L,**q):
    new(); g=Girl(face='usmev',**G0); g.h.V
    for s,(u,w) in zip('lr',POZ[poza]):
        H_=g.h.h; a,b,c=[Vector(H_[x+'_'+s]) for x in('upperarm','lowerarm','hand')]; U=(b-a).rotation_difference(Vector(u)).to_matrix().to_4x4(); g.h.pose['upperarm_'+s]=U; g.h.pose['lowerarm_'+s]=(c-b).rotation_difference(U.inverted()@Vector(w)).to_matrix().to_4x4()
    g.solve(); g.hide=[]; g._sk=None; g._belt=False
    for f in obl: A[f](g)
    zh=g.hide; g.hide=[lambda c,zh=list(zh):any(x(c) for x in zh)]; g.skin='#e9ae8a'; g.brow='#4a3028'; g.hairc='#808080'; b=set(bpy.context.scene.objects); g.body(); b2=set(bpy.context.scene.objects); g.hair(vl,L,n=q.pop('n',20),**q)
    for o in bpy.context.scene.objects: low(o,.011 if o.name.startswith('body') else .05 if o not in b2 else (.05 if len(o.data.vertices)>1500 else .16) if o.type=='MESH' else 1)
    for o in bpy.context.scene.objects:
        e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()); me=e.to_mesh(); 
        if False: print('  ',o.name,o.type,len(me.polygons),[m_.type for m_ in o.modifiers])
    p=grab(list(bpy.context.scene.objects),ao=.14); models[k]=(p,{}); print(k,len(p),sum(len(o['idx']) for o in p.values()),flush=True)
models={}
clovek('lide0','tleska',['tee','wide','sneakers'],'long',.28); clovek('lide1','foti',['sundress','flats'],'bob',.10); clovek('lide2','hura',['sweater','slim','sneakers'],'pony',.28); clovek('lide3','tleska',['blouse','midi','flats'],'fringe',.22); clovek('lide4','mava',['knitdress','boots'],'long',.22,wave=.034); clovek('lide5','tleska',['shirt','pleat','loafers'],'bob',.06)
pack(models,'lide')
