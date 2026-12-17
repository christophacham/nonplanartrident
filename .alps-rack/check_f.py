from rack import *
from OCP.BRepBndLib import BRepBndLib
from OCP.Bnd import Bnd_Box
g=cq.Shape.importBrep(str(work.parent/'.alps-cooling/shape/F-fitted.brep'))
b=Bnd_Box()
BRepBndLib.AddOptimal_s(g.wrapped,b,False,False)
print('F outlet',b.Get(),'X-only clearance bound',166.05-125.-b.Get()[3])
r=capX(166.05,55,94,4,1.05)
print('Exact Y51.8',g.translate((125.,51.8,0.)).distance(r))
