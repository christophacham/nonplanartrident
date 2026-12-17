from obstacles import *
import fcl, math
def collision(origin,meshes):
 cm=tr.collision.CollisionManager()
 for k,m in meshes:
  cm.add_object(str(k),m)
 return cm.in_collision_single(origin,return_names=True)[1]
groups={'L':[-373.2,246,-414,3],'R':[-16.8,116,-414,3],'E':[-78,354.25,-448,4],'U':[-165.5,364,-483,4],'B':[-362.51,376,-217,2.5],'A':[-27.49,376,-217,2.5]}
targets={'L':[-373,256],'R':[-17,106],'E':[-69,365],'U':[-146,365],'B':[-369.5,374],'A':[-14,376]}
def col(x,y,r,a,b):
 return tr.creation.cylinder(r,abs(a-b),sections=48).apply_translation([x,y,(a+b)*.5])
def limits(a,db):
 l,h=a.bounds
 for k,(v,f) in db.items():
  if np.any(v.min(0)>h+.01) or np.any(v.max(0)<l-.01):continue
  yield k,tr.Trimesh(v,f,process=False)
if __name__=='__main__':
 db=load()
 for key,(x,y,z,r) in groups.items():
  for xx,yy in [(x,y),targets[key]]:
   for a,b in [(z-1,-499.9),(-499.9,-518.9),(-518.9,-531)]:
    o=col(xx,yy,r,a,b)
    print(key,xx,yy,a,b,sorted(collision(o,limits(o,db))),flush=True)
