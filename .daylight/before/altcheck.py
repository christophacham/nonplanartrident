from study import *
import trimesh as tm
p=np.array([-421,308,-85]);q=np.c_[np.mgrid[-320:-69:1,30.8:281:1].reshape(2,-1).T,np.full(251*251,-205.7)]
for length in [158,270]:
 for z in [-107,-65,-58]:
  center=[-390,22+length/2,z]
  meshes=[tm.creation.box([16,length,16]).apply_translation(center)]
  for s in [-1,1]:
   y=center[1]+s*(49.45 if length==158 else 98.91)
   base=-150 if z==-107 else -40
   meshes.append(tm.creation.box([20,26,abs(z-base)+4]).apply_translation([-390,y,(z+base)/2]))
  m=tm.util.concatenate(meshes);sc=tri(m.vertices,m.faces)
  print(length,z,(cast(sc,np.broadcast_to(p,q.shape),q-p)['tfar']<1).sum())
