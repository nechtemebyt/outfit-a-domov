import sys; W=sys.argv[1]; Q=float(sys.argv[2]); sys.argv=['x','2']
import scenes as s; from scenes import *
_p=s.prop
def prop2(n): p=dict(_p(2)); p.pop('warp',None); p.update(face='oci'); return p
s.prop=prop2
s.C[2]['riv'][0][3]['hair']=('bob',.09,dict(wave=.004))
if W=='home':
    c=dict(s.C[2]); c.update(fl=('#dcb08a','#cf9f78'),wall='#fbe9ea',wall2='#a9d3ca',rug=('#fff6ea','#f59bb0')); s.C[3]=c
    reset('soft'); S['gl']=False; s.scene_home(3); group(lambda:s.person(2,('tee',['#ffd27a','#8fd0c4','#fff6ea',0,'#ffffff'],'wave',dict(girl=dict(HER),hair=('long',.3,dict(wave=.016))))),(.62,.95,.02),.45)
    render('out/v2_home.png',int(1600*Q),int(1000*Q),32,look='AgX - High Contrast',exp=.3)
else:
    reset('soft'); S['gl']=True; getattr(s,'scene_'+W)(2); render(f'out/v2_{W}.png',int(1600*Q),int(1000*Q),32,look='AgX - High Contrast',exp=.3)
