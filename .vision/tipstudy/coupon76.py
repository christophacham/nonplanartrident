from solid76 import *
import sys
s=cq.Shape.importBrep('v76/redC.brep')
g=s.intersect(B([0,-21,14.5],[21.8,20,15.5])).clean()
assert g.isValid() and len(g.Solids())==1
m=mesh(g);m.update_faces(m.nondegenerate_faces(height=1e-7));m.update_faces(m.unique_faces());m.remove_unreferenced_vertices()
m.apply_transform(tm.transformations.rotation_matrix(np.pi/2,X));m.apply_translation(-m.bounds[0])
p=out/'Fit sample only.stl';m.export(p);assert tm.load(p).is_volume
print(m.volume,m.extents)
