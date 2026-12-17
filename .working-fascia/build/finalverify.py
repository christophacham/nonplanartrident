import trimesh as tr,numpy as np
from pathlib import Path
m=tr.load(Path.home()/'Downloads/R2 front - closed ends verification.stl')
m.apply_translation([195,0,0]);print(m.volume,m.is_volume,m.extents)
assert abs(m.volume-198940)<20 and m.is_volume
m.export('closedlive.stl')
def check(p):
 for i in (1,-1):
  y=p.vertices[p.faces][:,:,1]
  ax=np.all(np.abs(y-10)<0.0005,axis=1)
  import shapely as sh
  from shapely.geometry import Polygon,box
  pts=p.triangles[ax][:,:,[0,2]]
  faces=sh.union_all([Polygon(verts) for verts in pts if i*verts[:,0].max()>145 or i*verts[:,0].min()>145])
  rect=box(*[i*150.65,-578.3,i*158.55,-524.5])
  print(i,'uncovered wall mm2',rect.difference(faces).area)
  assert rect.difference(faces).area<1e-3
  for x,z in [(161,-544.955),(160,-551),(161,-538),(155,-528),(155,-566)]:assert faces.covers(sh.Point(i*x,z))
check(m)
cm=tr.collision.CollisionManager();cm.add_object('fixed',m)
for n in ['leftshell','rightshell','../ideas/plug1','../ideas/plug4','../ideas/plug7','../ideas/plug10']:
 print(n,cm.min_distance_single(tr.load(n+'.stl')))
m.apply_transform(tr.transformations.euler_matrix(np.deg2rad(-35),0,np.deg2rad(42.5)))
m.apply_translation([-m.bounds[:,0].mean(),-m.bounds[:,1].mean(),-m.bounds[0,2]])
m.export('fixpack/Front - one color.stl')
assert tr.load('fixpack/Front - one color.stl').is_volume
