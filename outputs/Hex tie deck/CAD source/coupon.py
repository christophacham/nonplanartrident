from parms import *
import cadquery as cq, numpy as np, os, itertools
def dims(a):
 b=a.BoundingBox();return np.round([b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax],3).tolist()
A=[cq.Shape.importBrep('base'+str(i)+'.brep') for i in range(4)]
for i in range(2):
 u=A[i].intersect(cq.Solid.makeBox(30,49,32,(-19,23,-1))).clean()
 print('test',i,u.isValid(),len(u.Solids()),u.Volume(),dims(u),flush=True)
 assert u.isValid() and len(u.Solids())==1
 u.exportStl('results/Insert - '+'AB'[i]+'.stl',.016,.095)

for i,j in enumerate((0,2)):
 u=A[j].intersect(cq.Solid.makeBox(41,30,32,(-90.5,-123,-1))).clean()
 print('nut test',i,u.isValid(),len(u.Solids()),u.Volume(),dims(u),flush=True)
 assert u.isValid() and len(u.Solids())==1
 u.exportStl('results/Nut - '+'AB'[i]+'.stl',.016,.095)
