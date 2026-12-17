from probe import *
from trimesh.collision import CollisionManager
sn=scene(allmeshes)
def cmap(d):
 c=CollisionManager()
 for k,v in d.items():
  if v.bounds[0,2]<28:c.add_object(k,v)
 return c
obj=cmap(allmeshes)
def check(q):return obj.min_distance_single(q,return_name=True)
slope=np.tan(np.radians(20.15))
def margin(q):
 v=q.vertices-O
 return round(np.min(v[:,2]-slope*(np.linalg.norm(v[:,:2],axis=1)-.75)),2)
def model(pt,sz,angle=None):
 d=np.array(pt,dtype=float);d/=np.linalg.norm(d);h=np.cross(d,[0,0,1]);h/=np.linalg.norm(h)
 R=np.column_stack([h,np.cross(d,h),d])
 m=tm.creation.box(sz)
 m.vertices=m.vertices@R.T+O+pt+d*sz[2]/2
 return m
def visible(P):
 pp=np.array(P)+O
 vec=O+[0,0,-.01]-pp
 t,k=shoot(sn,np.array([pp]),np.array([vec]))
 return (k[0],round(t[0]*np.linalg.norm(vec),2)) if t[0]<.999 else 'ok'
if __name__=='__main__':
 for z in [8,8.5,9,9.5,10,10.5,11,11.5,12,12.5,13,14,15,16]:
  d=18;pt=[0,-d,z];q=model(pt,[5.5,5.5,10]);r=model(pt,[6.7,6.7,11]);print(z,round(np.degrees(np.arctan2(z,d)),2),visible(pt),margin(q),check(q),margin(r),check(r),r.bounds[0,1].round(1))
 for pt in [[7,-20,14],[7,-22,14],[7,-20,13],[9,-21,12],[7,-22,13],[8,-21,14],[9,-20,12]]:
  q=model(pt,[3.5,2.6,2.2])
  print(pt,visible(pt),margin(q),check(q))
