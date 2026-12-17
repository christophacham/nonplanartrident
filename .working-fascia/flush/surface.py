from inspectbase import *
s=c.Shape.importBrep('donor.brep')
for i,f in enumerate(s.Faces()):
 b=bb(f)
 if b[1]<60 or f.Area()<80 or f.geomType()!='PLANE': continue
 if f.normalAt().y<-.96 or f.normalAt().y>.96:print(i,round(f.Area(),1),*b)
# section at centre of web
import trimesh as tr
from pathlib import Path
t=tr.load('end2.stl')
for z in [-527,-535,-543,-554,-562,-572,-578]:
 sl=t.section(plane_origin=[0,0,z],plane_normal=[0,0,1])
 print(z, [(np.array([197-pts[:,1].max(),197-pts[:,1].min(),pts[:,0].min()+195,pts[:,0].max()+195]).round(2)).tolist() for pts in sl.discrete if pts[:,1].min()<100][:13])
