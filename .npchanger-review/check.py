from geom import *
from trimesh.transformations import translation_matrix as T
import fcl,csv
def cm(g):
 c=tm.collision.CollisionManager()
 for i,(k,col,m) in enumerate(g):c.add_object(k+str(i),m)
 return c
def combine(g):return tm.util.concatenate([m for n,c,m in g])
def pairs(g1,g2):
 c=cm(g1);o=cm(g2)
 print(c.in_collision_other(o,return_names=True),c.min_distance_other(o,return_names=True))
def bvh(m):
 a=fcl.BVHModel()
 a.beginModel(len(m.faces),len(m.vertices));a.addSubModel(np.ascontiguousarray(m.vertices,dtype=float),np.ascontiguousarray(m.faces,dtype=np.int32))
 a.endModel();return fcl.CollisionObject(a)
def dist(t,d,p):
 t.setTranslation(np.array(p,float))
 res=fcl.DistanceResult()
 n=fcl.distance(t,d,fcl.DistanceRequest(),res)
 return max(0.,n)
def metric(m):
 v=m.vertices;z=v[:,2];r=np.hypot(*v[:,:2].T)
 return min(np.degrees(np.arctan2(z[r>.7501],r[r>.7501]-.75))),min(np.degrees(np.arctan2(z+.2,r))),max(r*np.tan(np.deg2rad(20))-z)
if __name__=='__main__':
 h=get('head');d=h.filtered(lambda n:'duct' in n)
 ds=bvh(combine(d))
 print('head',metric(combine(h)))
 def cat(q):return q.filtered(lambda n:not n.startswith('Core'))
 def core(q):return q.filtered(lambda n:n.startswith('Core'))
 for k in 'ZMAEP':
  c=get(k);f=cat(c)
  print(k,'vs head without coupling surfaces')
  pairs(c,h.filtered(lambda n:'roller' not in n and 'drive' not in n and 'Floating' not in n))
  print(k,'vs dock');pairs(c,dock())
  print(k,'inner cart v hotend');pairs(core(c),f.filtered(lambda n:'Seat' not in n))
  print(k,'fan v seat');pairs(f.filtered(lambda n:'fan' in n),f.filtered(lambda n:'Seat' in n))
  print(k,metric(combine(h+c)))
  f1=bvh(combine(f));print('sweep',min((dist(f1,ds,[0,-j,0]),j)for j in np.arange(0,50.01,.25)),flush=True)
 print('dock v head');pairs(dock(),h)
 print('shaft')
