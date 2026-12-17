import numpy as np, trimesh as tr, shapely as sh
from shapely.geometry import Polygon,Point,box
def flat(n):
 m=tr.load(n+'.stl')
 rear='ear' in n or n=='endsRev'
 j=1 if rear else 0
 val=380 if rear else (-380 if n.endswith('2') else -10.0006)
 a=m.triangles[np.max(abs(m.triangles[:,:,j]-val),axis=1)<.00045]
 p=sh.union_all(sh.polygons(a[:,:,[1-j,2]]))
 print(n,round(p.area,2),p.geom_type)
 if p.geom_type=='Polygon':
  for hole in p.interiors:
   k=Polygon(hole); x,y=k.centroid.coords[0]
   if not rear and not 95<x<146:continue
   print(round(x,2),round(y,2),np.round(k.bounds,3),round(k.area,1))
 return p
if __name__=='__main__':
 for n in ['sideLive2','endsRev']:flat(n)
