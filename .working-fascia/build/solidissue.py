from flank import *
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.TopoDS import TopoDS
import sys
for n in sys.argv[1:]:
 o=c.Shape.importBrep(n+'.brep')
 gg=o.Solids()
 for so in gg:
  ca=BRepCheck_Analyzer(so.wrapped)
  print(n,ca.IsValid(),so.isValid(),flush=True)
  if not ca.IsValid():
   for group in (so.Faces(),so.Edges()):
    err=[(j,bb(f),str(list(ca.Result(f.wrapped).Status()))) for j,f in enumerate(group) if not ca.IsValid(f.wrapped)]
    print(len(err),err[:4])
