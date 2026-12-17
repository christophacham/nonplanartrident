from insview import *
for k,cam in zip(keys,cc):cams[k]=cam
from scipy.spatial.transform import Rotation
import itertools
static={k:tri(*D[k]) for k in ['beam','head']}
v,f=D['fixed']
bedcolors=['788C9B','AAB8C3','242E38','79452C','1CB6AB','5A6874','15B5AE','354352','CE1327','929FA8']
kc=np.array([int(i,16)for i in bedcolors])
keep=~np.isin(np.rint(255*v[:,6:]).astype(int)@[65536,256,1],kc)
static['fixed']=tri(v,f[keep[f[:,0]]])
g=np.mgrid[-125:126:5,-125:126:5].T.reshape(-1,2)
uv=np.c_[g,np.zeros(len(g))]
scenarios=['Near flat','Front up','Rear up','Left up','Right up','Lowered','Test block']
pts=[];normals=[]
for x,y,z in [(0,0,-205.65),(-12,0,-238),(12,0,-238),(0,12,-238),(0,-12,-238),(0,0,-320),(0,0,-286)]:
 r=Rotation.from_euler('xy',[x,y],degrees=True).as_matrix()
 pts.append(uv@r.T+[-195,155.8,z]);normals.append(r[:,2])
P=[];V=[];base=[]
for j,(Q,normal) in enumerate(zip(pts,normals)):
 curr=[]
 for key in keys[:6]:
  p,R,F=project(*cams[key]);vec=Q-p;view=vec@R.T
  ok=np.all(abs(view[:,:2])<view[:,2:]*F,axis=1)&((vec@normal)<0)
  if j==6:
   # occlusion by 60 x 60 x 80 block
   t=np.array([([-225,125.8,-286.001]-p)/vec,([-165,185.8,-206]-p)/vec])
   ok&=np.minimum(t.max(0).min(1),1)<np.maximum(t.min(0).max(1),0)
  curr.append(ok);P.append(np.broadcast_to(p,Q.shape));V.append(vec)
 base.append(curr)
P=np.vstack(P);V=np.vstack(V)
def hit(sc,shift=0):
 r=cast(sc,P-shift,V);return (r['tfar']>.99999).reshape(len(pts),6,-1)
fixed=hit(ray.static['kit'])&hit(static['fixed'])&base
res=[];bc={}
for xy in poses:
 d=np.r_[xy-[125,122.451],0]
 if xy[1] not in bc:bc[xy[1]]=hit(static['beam'],[0,d[1],0])
 res.append(fixed&bc[xy[1]]&hit(static['head'],d)&hit(tri(*mobile(xy))))
np.savez('insidecases',mask=res)
with open(out/'Tilt and object.csv','w') as file:
 w=csv.writer(file);w.writerow(['Scenario','Views','Target samples per pose','Mean %','Worst %','2 or more %','Worst head X','Worst head Y'])
 for i,n in enumerate(scenarios):
  t=np.ones(len(g),bool) if i!=6 else (np.max(abs(g),1)>30)
  for k in ['EF','ABCD','ABCDEF']:
   v=np.array(res)[:,i,sub(k),:][:,:,t].sum(1);s=(v>0).mean(1)
   w.writerow([n,k,t.sum(),*np.round([s.mean()*100,min(s)*100,(v>1).mean()*100],3),*poses[s.argmin()]])
