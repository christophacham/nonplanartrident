from vertmodel import *
def moved(i):
 # extract exact axis from screw & carriage, shift only the modeled position to the center of the receiver, then seat on duct
 full=current([5,8][i])
 def axis_of(shape,r):
  for f in shape.Faces():
   if f.geomType()!='CYLINDER': continue
   c=BRepAdaptor_Surface(f.wrapped).Cylinder()
   x,y,z=c.Location().Coord()
   if abs(c.Radius()-r)<1e-4 and abs(c.Axis().Direction().Y())>.999 and 15<abs(x)<17 and 70<z<72 and x*(2*i-1)>0:
    return np.array([x,0,z])
 a=axis_of(full,1.5);b=axis_of(current(26),1.6)
 duct=mk(36+i);md=M(duct)
 pp=b-a;pp[1]=-.003
 q=full.translate(tuple(pp))
 return q,a,b
if __name__=='__main__':
 for i in [0,1]:
  q,a,b=moved(i)
  print(a,b,b-a,box(q).round(5),q.isValid())
  duct=mk(36+i);md=M(duct)
  shp=mesh(q,.001)
  lip=mesh(cyl(b[0],2.75,-30,2.17,b[2]),.002)
  cm=tm.collision.CollisionManager();cm.add_object('duct',duct)
  print('gap path',cm.min_distance_single(lip),'seat gap',cm.min_distance_single(shp), 'intersection',(md^M(shp)).volume(), 'vc gap',cyl(b[0],2.75,-30,2.17,b[2]).distance(vc), 'mount',q.distance(current(4)),'carriage',q.distance(current(26)),flush=True)
