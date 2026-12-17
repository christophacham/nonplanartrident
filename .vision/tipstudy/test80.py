from show80 import *
a=tm.util.concatenate(list(module.values()))
cm=CollisionManager();cm.add_object('cover',red)
for label,m in (head("4010")|head("CPAP")|module|lead).items():
 if cm.in_collision_single(m):print('contact',label,flush=True)
print('mod',cm.min_distance_single(a))
jaw=mesh(clasp())
print('single',red.body_count,red.is_volume,round(q.Volume(),3),'margin',margin(red))
t=tm.util.concatenate([m for k,m in module.items() if k!='EZON Objective'])
print('drop rigid without barrel',min(cm.min_distance_single(t,transform=tm.transformations.translation_matrix(U*a)) for a in np.arange(0,11,.16)))
print('jaw',jaw.bounds)
j=(jaw.vertices-P)@np.array([X,U,D]).T
mm=(j[:,1]>.79)&(j[:,0]>0)
print('tip clear',j[mm,0].min()*2,flush=True)
P1=P-.06*D;T=tip+[0,-1,-.2]
for s in ['CPAP','4010']:
 sc=scene(head(s)|{'Red':red}|lead)
 length,nm=shoot(sc,np.array([P1]),np.array([T-P1]));print('aim',s,length,nm)
