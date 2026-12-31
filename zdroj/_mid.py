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
