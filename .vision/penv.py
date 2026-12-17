from bounds import *
import trimesh as tr
from trimesh.collision import CollisionManager
D=load('.feed43/motion/corner/render')
v,f=D['fixed'];v=v[:,:3]
def obstacles(p,side):
 env=CollisionManager()
 dv=v.copy()
 ix=f[(np.linalg.norm(dv-p,axis=1)<130)[f].any(1)]
 mm=tr.Trimesh(dv,ix,process=False);mm.remove_unreferenced_vertices()
 env.add_object('frame',mm)
 for k in ['head','beam']:
  q,t=D[k];q=q[:,:3].copy();q[:,1]+=-122.451 if side else 127.549
  if k=='head':q[:,0]+=(-125 if p[0]<-195 else 125) if side else 100
  mask=(q[:,2]<-160)&(q[:,1]<70 if side else q[:,1]>275);t=t[mask[t].any(1)]
  m=tr.Trimesh(q,t,process=False);m.remove_unreferenced_vertices()
  env.add_object(k,m)
 return env
def axes(a,tilt):
 a,t=np.deg2rad([a,tilt]); d=np.array([np.sin(a)*np.cos(t),np.cos(a)*np.cos(t),-np.sin(t)])
 x=np.array([np.cos(a),-np.sin(a),0]);y=np.cross(x,d)
 return np.stack([x,y,-d],1)
def test(cm,pt,a,tilt):
 R=axes(a,tilt);p=np.array(pt)
 def mk(d,w,h,z):
  b=tr.creation.box([w,h,d]);b.vertices=(b.vertices+[0,0,z])@R.T+p;return b
 objs=[mk(10,19,19,18.5),mk(13.5,15,15,6.75)]
 scores=[]
 for m in objs:
  lo,hi=m.bounds;scores.extend([min(lo[0]+400,10-hi[0],lo[1]+10,400-hi[1]),cm.min_distance_single(m)])
 return np.round(scores,1)
if __name__=='__main__':
 for side in (True,False):
  env=obstacles(np.array([-360,10,-200]if side else[-95,366,-195]),side)
  for x in ([-363,-361,-359,-357,-355,-353] if side else [-103,-99,-96,-94,-92,-90]):
   for y in ([13,14,15,16]if side else [360,363,366,368]):
    print(x,y,test(env,[x,y,-202 if side else -197],47 if side else 207,4))
