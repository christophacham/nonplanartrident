from shell import *
import os
def cut(name,v,u0,w):
 g=read(home/'crown');dir=np.array([-w,1,-v]);dir=dir/np.linalg.norm(dir)
 pt0=(0,u0,101)
 pl=cq.Plane(pt0,normal=tuple(dir))
 t=tm.geometry.align_vectors(dir,[0,0,1])
 for i,sign in enumerate([-1,1]):
  p=cq.Workplane(pl).rect(440,440).extrude(400*sign).val()
  q=g.intersect(p,tol=2.e-6)
  print(name,i,q.isValid(),len(q.Solids()),round(q.Volume(),1),flush=True)
  if not q.isValid() or len(q.Solids())!=1:continue
  m=mesh(q);m.apply_translation(-np.array(pt0));m.apply_transform(t)
  if not i:m.apply_transform(tm.transformations.rotation_matrix(pi,[1,0,0]))
  if m.extents[0]>92:m.apply_transform(tm.transformations.rotation_matrix(pi/2,[0,0,1]))
  print('mesh',m.bounds,m.is_volume,flush=True)
  save(q,home/(name+str(i)))
  m.export(home/(name+str(i)+'.stl'))
for k in sys.argv[1:]:
 v,u,w={'C1':(.233,7.25,0),'C2':(.32,7.25,0),'C3':(.271,7.8,-.047),'C4':(.17,7.3,.07)}[k]
 cut(k,v,u,w)
