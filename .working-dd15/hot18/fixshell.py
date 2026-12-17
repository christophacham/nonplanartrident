from cfg import *
from OCP.ShapeAnalysis import ShapeAnalysis_FreeBounds
for k in ['rhshell0','rhshell1']:
 g=rd(k);b=ShapeAnalysis_FreeBounds(g.wrapped,1e-6,False,False)
 for label,p in [('Closed',b.GetClosedWires()),('Open',b.GetOpenWires())]:
  for w in cq.Shape.cast(p).Wires():
   print(k,label,len(w.Edges()),box(w),w.Length())
   if len(w.Edges())<50:
    for e in w.Edges():print(e.geomType(),box(e).round(2))
