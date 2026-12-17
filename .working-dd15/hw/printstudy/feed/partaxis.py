import cadquery as cq,os,numpy as np
from pathlib import Path
from OCP.BRepAdaptor import BRepAdaptor_Surface
def inspect(shape,name):
 for face in shape.Faces():
  if face.geomType()!='CYLINDER':continue
  cylinder=BRepAdaptor_Surface(face.wrapped).Cylinder()
  if not (1.45<=cylinder.Radius()<=3.6):continue
  axis=cylinder.Axis()
  xy=np.array(axis.Location().Coord())
  n=np.array(axis.Direction().Coord())
  b=face.BoundingBox()
  if ('10' in name and xy[0]<50 or '41'in name and abs(xy[0]+196.75)>5):continue
  print(name,'R=',round(cylinder.Radius(),4),xy.round(5),n.round(5),'Y',b.ymin,b.ymax,flush=True)
root=Path(os.environ['R2'])
for tag in ['41','10']:
 ass=cq.Assembly.load(str(next(root.glob(tag+'*.step'))))
 for i,(g,n,l,c) in enumerate(ass):
  if tag=='10' and 'ptfe_holder' in n.lower() or tag=='41' and 'PTFE cover' in n:
   s=g.moved(l)
   s.exportBrep(tag+'guide.brep')
   inspect(s,tag)
