import numpy as np,trimesh as tm
from embreex.rtcore_scene import EmbreeScene
from embreex.mesh_construction import TriangleMesh
from pathlib import Path
g=tm.load('../.work-bed-select/revised/40B Duct - print two.stl')
# Inverse print transform T([294.5,96,9]) Ry(-90) -> (printer X,Y,Z)
v=(g.vertices-[294.5,96,9])[:,[2,1,0]]*[1,1,-1]+[-390,181,-500]
print(v.min(0),v.max(0))
sc=EmbreeScene();TriangleMesh(sc,np.require(v,'f4','C'),np.require(g.faces,'i4','C'))
for z in [-206,-208,-210,-212,-214,-216,-220,-224,-228,-230,-236,-240,-250,-260]:
 pts=np.array([[-435,y,z] for y in np.arange(80,284,1)],float)
 hits=sc.run(np.require(pts,'f4','C'),np.require(np.tile([1,0,0],(len(pts),1)),'f4','C'),output=1)
 xx=pts[:,0]+hits['tfar']
 yy=pts[abs(xx+399)<.05,1]
 print(z,'rear flat X -399', (yy[0],yy[-1],len(yy)) if len(yy) else 'none','above',xx[34:180:30].round(2))
