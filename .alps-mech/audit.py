import sys
sys.path.insert(1,'../.alps-lift')
from prototype import *
def dat(b):
 for i,(n,c,g) in enumerate(b.cad):
  print(i,n, np.round([(getattr(g.BoundingBox(),a+'min'),getattr(g.BoundingBox(),a+'max')) for a in 'xyz'],3).ravel())
  if i in (5,13,12,14,18,19): 
   for f in g.Faces():
    if f.geomType()=='CYLINDER' and f.Area()>.5:
     a=f._geomAdaptor().Cylinder();p=a.Location();r=a.Radius();v=a.Axis().Direction()
     if r>.52 and (i!=19 or r>2):
      box=f.BoundingBox()
      print(' r%.3f'%r,np.round([p.X(),p.Y(),p.Z()],3),np.round([v.X(),v.Y(),v.Z()],2),'z',round(box.zmin,3),round(box.zmax,3))
b=core()
dat(b)
for i in [0,1]:
 g=loadshape(root/f'.working-cpap/31_{i}.brep').translate((.0295,0,48.5-35.496)); print('fan',i, len(g.Solids()),np.round([(getattr(g.BoundingBox(),a+'min'),getattr(g.BoundingBox(),a+'max')) for a in 'xyz'],3).ravel())
