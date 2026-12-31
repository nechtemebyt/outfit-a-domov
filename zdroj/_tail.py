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
