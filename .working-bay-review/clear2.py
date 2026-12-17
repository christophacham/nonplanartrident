from basic import *
from scipy.spatial import cKDTree
z=zipfile.ZipFile(Path.home()/'Downloads'/'R2 full routing - 65 check.zip')
def tie(i):
 file=next(f for f in z.namelist()if ' - HX%03d '%i in f)
 return tr.load(io.BytesIO(z.read(file)),file_type='stl')
if __name__=='__main__':
 a=tr.load('saddle.stl');cm=tr.collision.CollisionManager();cm.add_object('s',a)
 for i in [1,7,11]:
  b=tie(i);t=a.intersection(b,engine='manifold')
  print(i,b.bounds.round(3).flatten(),round(t.volume,3),t.bounds.round(4).flatten() if not t.is_empty else '-',cm.min_distance_single(b))
  print('ext',b.vertices[np.where(b.vertices[:,1]<51.6)].min(0).round(2),b.vertices[np.where(b.vertices[:,1]<51.6)].max(0).round(2))
 for k in ('tie_a','tie_b'):
  for i in [1,7,11]:
   cc=tr.collision.CollisionManager();cc.add_object('a',tr.load(k+'.stl'));print(k,i,cc.min_distance_single(tie(i)))
