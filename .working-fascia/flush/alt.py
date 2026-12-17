from inspectbase import *
import trimesh as tr
from OCP.BRepCheck import BRepCheck_Analyzer
import OCP.TopAbs as types
a=near()
for name,o in [('src',a[9]),('patch',a[9].mirror((1,1,0)).translate((197.16,195,0)).intersect(block(155,196,-11,-6.6,-583.8,-522))),('joined',c.Shape.importBrep('foot9.brep'))]:
 print(name,o.isValid(),len(o.Solids()))
 if not o.isValid():
  ana=BRepCheck_Analyzer(o.wrapped)
  for f in o.Faces():
   if not ana.IsValid(f.wrapped):print('invalid',*bb(f),list(ana.Result(f.wrapped).Status()))
for name in ['../ideas/base9','../ideas/base14','foot9','foot14']:
 u=tr.load(name+'.stl')
 print(name,u.is_volume,u.is_watertight, u.is_winding_consistent)
