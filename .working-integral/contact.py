from skin import *
def cmake(ex=[]):
 mgr=tm.collision.CollisionManager()
 for k,m in d.items():
  if k.startswith('duct') or k in ex:continue
  mgr.add_object(k,m)
 return mgr
def test(g,cm=None,verbose=0):
 if cm==None:cm=cmake()
 p=mesh(g);ok,wh,data=cm.in_collision_single(p,return_names=True,return_data=True)
 print('hit',wh if ok else cm.min_distance_single(p,return_name=True),flush=True)
 if verbose:
  for k in wh:
   pts=np.array([i.point for i in data if k in i.names])
   print(k,pts.shape,pts.min(0).round(2),pts.max(0).round(2),flush=True)
 return wh
if __name__=='__main__':
 for k in ['A','B','C','D','upper']:
  print(k);test(read(home/('pass'+k)),verbose=1)
