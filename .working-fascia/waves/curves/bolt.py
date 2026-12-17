from generate import *
from OCP.BRepAdaptor import BRepAdaptor_Surface
from OCP.GeomAbs import GeomAbs_Cylinder,GeomAbs_Cone
s=read('liveleft')
fan=geom('40')[1]
fan.exportBrep('fan.brep')
fan.exportStl('fan.stl',tolerance=.015,angularTolerance=.11,relative=False)
for i,obj in enumerate([s,fan]):
 print(i,bounds(obj))
 for f in obj.Faces():
  ad=BRepAdaptor_Surface(f.wrapped)
  if ad.GetType() not in (GeomAbs_Cylinder,GeomAbs_Cone):continue
  c=ad.Cylinder() if ad.GetType()==GeomAbs_Cylinder else ad.Cone()
  if abs(c.Axis().Direction().X())<.999:continue
  y,z=c.Location().Y(),c.Location().Z()
  if -445<z<-300 and 111<y<250:
   print('round',round(y,3),round(z,3),f.geomType(),round(c.Radius() if hasattr(c,'Radius') else c.RefRadius(),3),bounds(f))
