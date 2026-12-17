from fromdirect import *
import shapely as sh
a=dict(read('integral skirts'))
h=dict(read('6020 hardware'))
for i in [2,3,4]:
 m=tr.load('directCAD%d.stl'%i)
 j=int(i==4);x=m.bounds[int(i==2),j];s=1 if i==2 else -1
 fs=m.triangles[np.max(abs(m.triangles[:,:,j]-x),axis=1)<.0002]
 g=sh.union_all(sh.polygons(fs[:,:,[1-j,2]]));print(i,'face',x,round(g.area,2),g.geom_type,len(g.interiors))
 assert g.geom_type=='Polygon' and m.is_volume and len(m.split())==1
 if i==4:continue
 screws=[o for k,o in h.items() if 'fan screw' in k and (o.centroid[0]<-200)==(i==2)]
 assert len(screws)==8
 for t in screws:
  y,z=t.bounds.mean(axis=0)[1:]
  q,idx,k=m.ray.intersects_location(np.array([[x+s*2,y+2.66,z],[x+s*2,y,z]]),np.array([[-s,0,0],[-s,0,0]]),multiple_hits=True)
  assert not any(idx==1)
  d=np.sort((x-q[:,0])*s)
  penetration=np.max((t.vertices[:,0]-x)*s)-(1 if i==3 else 0)
  print(round(y,3),round(z,3),d[:2].round(3),round(penetration,4))
  assert np.allclose(d[:2],[0,2.4 if i==2 else 1.8],atol=.006)
  assert abs(penetration-(3.6 if i==2 else 3.2))<.005
 cm=tr.collision.CollisionManager()
 cm.add_object('panel',m)
 for k,t in h.items():
  if '6020 cooling' in k and (t.centroid[0]<-200)==(i==2):
   print('to fan',k,cm.min_distance_single(t),t.bounds[:,0])
