from pathlib import Path
import trimesh as tr, numpy as np
m=tr.load('finefull.stl')
for a in [-35,-45,-28,0,90]:
 T=tr.transformations.euler_matrix(np.deg2rad(a),0,np.deg2rad(42.5))
 mm=m.copy().apply_transform(T);v=mm.vertices
 print(a,mm.extents,np.sum(mm.area_faces[mm.face_normals[:,2]<-.77]))
