from check78 import *
for k in ['CPAP','4010']:
 bodies=head(k);fanpair=tm.util.concatenate([bodies.pop('31_1'),bodies.pop('31_0')])
 c=CollisionManager();c.add_object('fan',fanpair)
 for name,m in (bodies|lead|models()).items():
  if np.min(np.minimum(fanpair.bounds[1],m.bounds[1])-np.maximum(fanpair.bounds[0],m.bounds[0]))<-1:continue
  v=c.min_distance_single(m)
  if v<1:print(k,name,v)
 for r in json.load(open('../../.working-full/paths.json')):
  if not r['id'].startswith('H'):continue
  m=tm.util.concatenate([tm.creation.cylinder(radius=r['diameter']/2,segment=np.array([u,v])-datum,sections=10)for u,v in zip(r['points'],r['points'][1:])if np.linalg.norm(np.subtract(u,v))>.001])
  ds,_,dd=c.min_distance_single(m,return_name=True,return_data=True)
  if ds<1:print('wire',r['id'],ds,dd.point('fan').round(3))
