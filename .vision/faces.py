from camcompare import *
import itertools
from scipy.spatial.transform import Rotation
setkit(True);cc[2]=newC
exec(Path('internalstress.py').read_text().split("v,f=D['fixed']")[1].split('g=np.mgrid')[0].replace('bedcolors=',"v,f=D['fixed']\nbedcolors="))
rays=[project(*cam) for cam in cc]
scenarios=[(60,60,80,0,0),(120,120,100,0,0),(80,80,160,0,0),(60,60,80,-60,50),(60,60,80,60,-50)]
def targets(s,step=4):
 w,h,d,x,y=s
 points=[];normals=[];faces=[];dim=np.array([w,h,d])
 for j,(axis,sign) in enumerate([(2,1),(0,-1),(0,1),(1,-1),(1,1)]):
  a,b=np.delete(dim,axis)
  q=np.mgrid[step/2:a:step,step/2:b:step].T.reshape(-1,2)-np.array([a,b])/2
  points.append(np.insert(q,axis,sign*dim[axis]/2,axis=1)+np.array([-195+x,155.8+y,-205.8-d/2]))
  normals.append(np.tile(sign*np.eye(3)[axis],(len(q),1)));faces.extend([j]*len(q))
 return np.vstack(points),np.vstack(normals),np.array(faces)
data=[targets(s) for s in scenarios]
Q=np.vstack([v[0] for v in data]);N=np.vstack([v[1] for v in data]);m=np.hstack([v[2] for v in data])
ids=np.hstack([np.full(len(v[0]),j)for j,v in enumerate(data)])
P=[];V=[];base=[];angles=[]
for p,R,F in rays:
 vec=Q-p;view=vec@R.T
 P.append(np.broadcast_to(p,Q.shape));V.append(vec)
 base.append(np.all(abs(view[:,:2])<view[:,2:]*F,axis=1))
 angles.append(np.sum(-unit(vec)*N,axis=1))
P=np.vstack(P);V=np.vstack(V)
def hit(sc,shift=0):return (cast(sc,P-shift,V)['tfar']>.99999).reshape(6,-1)
fixed=hit(ray.static['kit'])&hit(static['fixed'])&np.array(base)
res=[];bc={}
for xy in poses:
 d=np.r_[xy-[125,122.451],0]
 if xy[1] not in bc:bc[xy[1]]=hit(static['beam'],[0,d[1],0])
 res.append(fixed&bc[xy[1]]&hit(static['head'],d)&hit(tri(*mobile(xy))))
np.savez('faces',mask=res,angles=angles,ids=ids,face=m,poses=poses)
