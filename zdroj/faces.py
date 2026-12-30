import sys; sys.argv=[sys.argv[0]]+sys.argv[1:]
from scenes import *
K=['jemny','oci','knoflik','usmev']
reset('soft'); HD=[1.42,1.62,1.62,1.62]
base=prop
for i,k in enumerate(K):
    def person2(spec,x,z=0,k=k,i=i):
        kk,c,pose=spec[:3]; kw=dict(spec[3]) if len(spec)>3 else dict(girl=dict(HER),hair=('long',.3,dict(wave=.016)))
        p=base(2); p.pop('warp'); p.update(face=k,head=HD[i],legs=.82 if i==0 else .74); kw['girl']={**p,**kw.get('girl',{})}; group(lambda:outfit(kk,c,pose,**kw),(x,0,z))
    person2(C[2]['you'],i*1.0)
box((1.5,1,-.05),(12,8,.1),M('#f9d3d6'),0,noink=True); box((1.5,2.2,3),(12,.1,8),M('#fbe3e5'),0)
world('#fff0ee',.6); area((-1,-5,4),(1.5,0,1),330,3.5,'#fff2e4'); area((5,-3,3),(1.5,0,1),120,3,'#ffe0e8')
V=dict(look='AgX - High Contrast',exp=.25)
q=float(sys.argv[1])
cam((1.5,-9,1.35),(1.5,0,.80),76); render('out/f_full.png',int(1800*q),int(820*q),32,**V)
for i in range(4): cam((i,-3.2,1.36 if i else 1.44),(i,0,1.28 if i else 1.36),132); render(f'out/f_{K[i]}.png',int(700*q),int(700*q),32,**V)
