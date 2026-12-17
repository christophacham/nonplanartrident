from section import *
import shapely as sp
def sections(m,h):
 x=tm.intersections.mesh_plane(m,[0,0,1],[0,0,h])[:,:,:2]
 for p in sp.get_parts(sp.line_merge(sp.set_precision(sp.MultiLineString(x.tolist()),.0005))):
  a,b,c,d=p.bounds
  if c-a>0.25 and d-b>.2:yield np.array([(a+c)/2,(d+b)/2,c-a,d-b])
if __name__=='__main__':
 m=tm.load('rmodel.stl')
 for h in (41.4,40.6,38.45,37.9,37,36.8):
  print('R',h,[u.round(2).tolist() for u in sections(m,h)][:18])
 g=rd('D9')
 for f in g.Faces():
  b=box(f)
  if b[5]>83.54:print('Dtip',f.geomType(),b.round(4))
