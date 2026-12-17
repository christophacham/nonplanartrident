from show74 import *
from fit import *
v,f=pickle.load(open('../../.feed43/motion/corner/render.pkl','rb'))['fixed']
v=v[:,:3];I=(v[f,2].max(1)>-227)&(v[f,2].min(1)<-152);m=tm.Trimesh(v,f[I],process=False)
q=tm.util.concatenate(list(assembly.values()))
print('local',q.bounds)
mgr=CollisionManager();mgr.add_object('R2',m)
b=q.bounds+np.array([[-320.004,30.8,-204.809],[-70.004,280.8,-204.809]])
print('whole sweep',b)
wall=tm.creation.box(b[1]-b[0]);wall.apply_translation(b.mean(0))
print('box clearance',mgr.min_distance_single(wall))
if mgr.in_collision_single(wall):
 for group,g in [('clamp',assembly['74-01 Front clamp']),('bolts',tm.util.concatenate([m for n,m in assembly.items()if n.startswith('M2')])),('cradle',assembly['74-02 Camera cradle'])]:
  a=g.bounds+np.array([[-320.004,30.8,-204.809],[-70.004,280.8,-204.809]])
  wall=tm.creation.box(a[1]-a[0]);wall.apply_translation(a.mean(0))
  ds,part,pts=mgr.min_distance_single(wall,return_name=True,return_data=True)
  print(group,ds,pts.point('R2'))
