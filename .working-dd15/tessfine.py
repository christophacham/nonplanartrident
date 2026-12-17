from common import *
from pm import ml,bad
import sys
p0=sys.argv[1]
for ang in [.083,.077,.094,.09,.085,.08,.095,.071,.098,.125,.087]:
 v=cq.Shape.importBrep(p0+'.brep')
 v.exportStl('testfine.stl',tolerance=.0025,angularTolerance=ang,relative=False)
 p=tm.load('testfine.stl')
 ms=ml.MeshSet();ms.add_mesh(ml.Mesh(p.vertices.copy(),p.faces.astype(np.int32)));ms.compute_selection_by_self_intersections_per_face()
 ids=ms.current_mesh().face_selection_array()
 print(ang,p.is_volume,p.body_count,len(p.faces),ids.sum(),np.unique(np.round(p.triangles_center[ids],0),axis=0)[:4].tolist(),flush=True)
 if ids.sum()==0 and p.is_volume and p.body_count==1:break
