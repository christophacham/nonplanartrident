from verify import *
d=cq.importers.importStep(str(out/'Nonplanar ducts/12032 pair - installed.step')).val().Solids()
g=cq.importers.importStep('revised/40B R2 clearance ducts.step').val().Solids()
assert len(g)==2 and all(k.isValid() for k in g)
# Check left and right against all original fan hardware and moving meshes
for i,t in enumerate(g):
 print('bounds',bb(t).round(2))
 for j,p in enumerate(d):
  if j in [0,6]:continue
  if abs(bb(p)[0,0]-bb(t)[0,0])>90:continue
  v=sum(q.Volume() for q in t.intersect(p).Solids())
  print(i,j,'common',v)
obs=tm.collision.CollisionManager()
for i,t in enumerate(g):obs.add_object(str(i),mesh(t))
mov=cm([x for x in moving() if x[0].startswith('s') or x[0] in ('h53','h72')])
for z in [0,-50,-150,-200,10]:
 T=np.eye(4);T[2,3]=z
 for name in mov._objs:mov.set_transform(name,T)
 print(z,mov.min_distance_other(obs,return_names=True))
for f in Path('revised').glob('*.stl'):
 m=tm.load(f);print(f,m.is_volume,m.body_count,m.extents)
