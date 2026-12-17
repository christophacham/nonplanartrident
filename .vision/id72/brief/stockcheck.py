import cadquery as cq,numpy as np
for i in [25,26,45,46,85,86,149,150,151]:
 s=cq.Shape.importBrep('../../../.work-bed-select/cache/s%d.brep'%i);print(i,s.Center().toTuple(),len(s.Solids()))
