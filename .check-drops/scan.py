from trial import *
from pathlib import Path
if (Path.home()/'Downloads/R2 Main drop audit.glb').exists():
 import now
 nodes={}
 for i,(l,h) in now.B.items():
  if not (l[2]<-390 and h[2]>-541 and (l[0]<-340 or h[0]>-50 or h[1]>334)):continue
  t=now.mesh(i)
  nodes[str(i)+' '+now.N[i]]=np.array(t.vertices),np.array(t.faces,dtype=np.int32)
 print('live',len(nodes),flush=True)
else:nodes=load()
boxes={k:(v.min(0),v.max(0))for k,(v,_) in nodes.items()}
def neighbors(x,y,r,z1,z2,cutoff=4):
 l=np.array([x-r,y-r,min(z1,z2)])-cutoff;h=np.array([x+r,y+r,max(z1,z2)])+cutoff
 for k,(lower,higher) in boxes.items():
  if np.any(lower>h) or np.any(higher<l):continue
  v,f=nodes[k]
  t=v[f];test=np.ones(len(t),dtype=bool)
  for axis in range(3):test&=~((t[:,:,axis]>h[axis]).all(1)|(t[:,:,axis]<l[axis]).all(1))
  if not test.any(): continue
  p=t[test].reshape(-1,3)
  yield k,tr.Trimesh(p,np.arange(len(p)).reshape(-1,3),process=False)
def hits(x,y,r,a,b,cut=1.5):
 o=col(x,y,r,a,b);m=tr.collision.CollisionManager();m.add_object('test',o)
 for k,t in neighbors(x,y,r,a,b,cut):
  d=m.min_distance_single(t)
  if d<=cut:yield k[:32],round(d,2)
if __name__=='__main__':
 for key,(x,y,z,r) in groups.items():
  for xx,yy in [(x,y),targets[key]]:
   print(key,xx,yy,'upper',list(hits(xx,yy,r,z-2,-499.85,.1)),'thru',list(hits(xx,yy,r,-499.95,-517,1.3)),'deep',list(hits(xx,yy,r,-517,-534,.4)),flush=True)
