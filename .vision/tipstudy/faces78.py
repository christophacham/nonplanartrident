from solid76 import *
g=cq.Shape.importBrep('../../.working-cpap/32_0.brep')
print('vol',g.Volume(),len(g.Faces()))
for f in sorted(g.Faces(),key=lambda a:-a.Area()):
 b=bb(f);o=f.Center()
 if o.x<-1:continue
 if f.Area()<21:break
 print(round(f.Area(),1),f.geomType()[:4],b.flatten().round(2),round(f._geomAdaptor().Cylinder().Radius(),2)if False else '')
