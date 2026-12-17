import manifold3d as mf, numpy as np,trimesh as tm,os
from pathlib import Path
for i in [33,34]:
 m=tm.load(next((Path(os.environ['ROOT'])/'outputs'/'R2 250').glob(f'{i} *.stl')));m.apply_translation([195.004,-153.251,204.809]);m.export(f'duct{i}.stl')
 import pymeshlab as ml
 s=ml.MeshSet();s.add_mesh(ml.Mesh(m.vertices.copy(),m.faces.astype('i')))
 for n in (6500,3200,2100):
  s.meshing_decimation_quadric_edge_collapse(targetfacenum=n,preservenormal=True,preservetopology=True,planarquadric=True,qualitythr=.55)
  q=tm.Trimesh(s.current_mesh().vertex_matrix(),s.current_mesh().face_matrix());print(i,len(q.faces),q.volume,q.is_volume)
  q.export(f'duct{i}-{n}.stl')
