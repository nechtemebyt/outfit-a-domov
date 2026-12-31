# Oblečení: každý střih do vlastního souboru data/obleceni/<střih>.js   použití: python3 export_obleceni.py [i/n] [jen,tyto,střihy]
import re,os,sys
def cti(f): return open('/home/claude/hra/'+f).read()
h_=cti('_head.py').replace("for k,f in A.items(): item(k,f)","HD=None").replace("for k,f in dict(beret=beret,strawhat=straw,bow=bow,glasses=glasses,earrings=ear).items(): headitem(k,f)","HD=dict(beret=beret,strawhat=straw,bow=bow,glasses=glasses,earrings=ear)")
h_=h_.replace("item('necklace',neck)",'').replace("item('scarf',scarf)",''); n_=cti('_nove.py'); n_=re.sub(r"for k,f in (\{\*\*B,\*\*C_\}|D_)\.items\(\):\n    try:.*\n    except.*\n","",n_)
t_=cti('_nove_tasky.py'); t_=re.sub(r"for k,f in (dict\(basket.*?\))\.items\(\):\n    try:.*\n    except.*",r"RI=\1",t_,flags=re.S)
te=cti('_telo.py'); i_=te.index('# tašky'); telo,te=te[:i_],te[i_:]; te='\n'.join(l for l in te.split('\n') if not l.startswith('rigid('))
exec(h_); exec(n_); exec(cti('_nove2.py')); exec(te); exec(t_); exec(cti('_nove2_tasky.py'))
V={}
for k,f in {**A,**B,**C_,**N2}.items(): V[k]=lambda k=k,f=f:item(k,f)
for k,f in {**HD,**D_,**H2}.items(): V[k]=lambda k=k,f=f:headitem(k,f)
for k,f in {**RI,**R2}.items(): V[k]=lambda k=k,f=f:rigid(k,f)
for k,f in dict(handbag=hb,tote=tote,clutch=clutch).items(): V[k]=lambda k=k,f=f:rigid(k,f)
V['necklace']=lambda:item('necklace',neck); V['scarf']=lambda:item('scarf',scarf)
KP=[i for i,c in enumerate(fcen) if not(c[2]>.605 or(c[2]>.535 and c[1]<-.05) or(c[2]>.56 and c[1]<-.02 and abs(c[0])>.035))]
def bity(k,me):
    if k not in HID: return me
    b=np.packbits(np.array([HID[k][i] for i in KP],bool)); return dict(me,skryj=base64.b64encode(b.tobytes()).decode()) if b.any() else me
if __name__=='__main__' and 'zaklad' in sys.argv:
    exec(cti('_mid.py')); Z=['tank','shorts','tee_heart','jeans','sneakers']
    for k in Z: V[k]()
    exec(telo.replace("fm.append(mask[i])","fm.append(mask[i])").replace("for i,f in zip(keep,Fb):","for i,f in enumerate(Fb):").replace("mask[i]","i").replace(",skryj=skryj","").replace("bits=list(HID)","bits=['tank']"))
    pack({k:(v[0],bity(k,v[1])) for k,v in models.items()},'zaklad'); sys.exit()
if __name__=='__main__':
    a=[x for x in sys.argv[1:] if '/' in x]; j=[x for x in sys.argv[1:] if '/' not in x]; K=sorted(V); K=[k for k in K if not j or k in j[0].split(',')]
    if a: i,n=map(int,a[0].split('/')); K=K[i::n]
    os.makedirs('data/obleceni',exist_ok=True)
    for k in K:
        try:
            models.clear(); V[k](); p,me=models[k]; me=bity(k,me)
            pack({k:(p,me)},'obleceni/'+k)
        except Exception as e: import traceback; print('CHYBA',k,e,flush=True); traceback.print_exc(limit=-3)
