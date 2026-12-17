from wire import *
import pickle,io
from shapely.geometry import Polygon
from mark import piece
def tie(k):
 z=zipfile.ZipFile(Path.home()/'Downloads/R2 full routing - 65 check.zip')
 return tr.load(io.BytesIO(z.read(next(x for x in z.namelist() if k+' ' in x))),file_type='stl')
if __name__=='__main__':
 a=piece(1);cm=tr.collision.CollisionManager();cm.add_object("01",a)
 for k in ['HX458','HX485','HX470']:
  m=tie(k);print(k,m.bounds.ravel())
  for z in [-504.8,-510,-513]:
   print(z,[np.round(Polygon(p[:,:2]).centroid.coords[0],2).tolist()for p in m.section([0,0,1],[0,0,z]).discrete])
  if k=='HX458':
   for x,y in [(0,0),(-88,30.4841),(-88,0),(-79.2,45.7261)]:
    b=m.copy().apply_translation([x,y,0])
    print(x,y,cm.min_distance_single(b))
