import trimesh as tm
import numpy as np,sys
for k in 'CEFG':
 m=tm.load(sys.argv[1]+'/'+k+'.stl')
 print(k)
 area=m.area_faces
 for j in np.argsort(area*((m.face_normals[:,2]<-.708)&(m.triangles[:,:,2].max(1)>.01)))[-8:]:
  print(' ',round(area[j],1),m.face_normals[j].round(2),m.triangles[j].min(0).round(1),m.triangles[j].max(0).round(1))
