from cut import *
from OCP.BRepBuilderAPI import BRepBuilderAPI_Sewing,BRepBuilderAPI_MakePolygon,BRepBuilderAPI_MakeFace
from OCP.gp import gp_Pnt
for i in [33,34]:
 n=3200
 m=tm.load('duct%d-%d.stl'%(i,n))
 sew=BRepBuilderAPI_Sewing(0.000001)
 pts=[gp_Pnt(*v) for v in m.vertices]
 for a,b,c in m.faces:
  sew.Add(BRepBuilderAPI_MakeFace(BRepBuilderAPI_MakePolygon(pts[a],pts[b],pts[c],True).Wire()).Face())
 sew.Perform()
 shp=cq.Shape.cast(sew.SewedShape())
 print(i,len(shp.Shells()),sew.NbFreeEdges(),flush=True)
 solid=cq.Solid.makeSolid(shp.Shells()[0]);print(i,solid.isValid(),solid.Volume(),flush=True)
 solid.exportBrep('duct%d.brep'%i)
