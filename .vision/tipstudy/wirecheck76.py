from cable76 import *
from solid76 import out,datum
import csv
def profile():
 p,r=routing()
 p[-4:-1,1]=335;p[-3:,0]=-274;r[-5:-3]=54;r[-3]=11
 return p,r
def jacket(points,d=1.6):
 c=np.gradient(points,axis=0);c=norm(c)
 u=np.cross(c,[.18,.46,.87]);u=norm(u);v=np.cross(c,u)
 a=np.arange(14)*np.pi/7
 w=points[:,None,:]+.5*d*(np.cos(a)[None,:,None]*u[:,None,:]+np.sin(a)[None,:,None]*v[:,None,:])
 i=np.arange((len(points)-1)*14);j=i+1-14*(i%14==13)
 return tm.Trimesh(w.reshape(-1,3),np.vstack([np.stack([i,j,i+14],1),np.stack([j,j+14,i+14],1)]),process=False)
if __name__=='__main__':
 p,r=profile();radiuscheck(p,r)
 v,_=fil(p,r);q=jacket(v)
 print('length',np.linalg.norm(np.diff(v,axis=0),axis=1).sum(),flush=True)
 c=CollisionManager();c.add_object('NC',q)
 for k,g in pickle.load(open('v76/upper.pkl','rb')).items():
  if k=='frame':
   f=g.faces
   f=f[(g.vertices[f,2].max(1)>-80)&(g.vertices[f,1].max(1)>170)&(g.vertices[f,0].min(1)<-165)]
   g=tm.Trimesh(g.vertices,f,process=False)
  dist,b,a=c.min_distance_single(g,return_name=True,return_data=True)
  if dist<7:print(k,round(dist,3),a.point('NC').round(3),flush=True)
 q.apply_translation(-datum)
 c=CollisionManager();c.add_object('NC',q)
 for k,g in existing().items():
  if (np.minimum(q.bounds[1],g.bounds[1])-np.maximum(q.bounds[0],g.bounds[0])).min()<-2:continue
  dist,b,a=c.min_distance_single(g,return_name=True,return_data=True)
  if dist<1.1:print(k,round(dist,3),a.point('NC').round(3),flush=True)
 for k in live:
  if not k['id'].startswith('H'):continue
  d=cdist(v,np.array(k['points'])).min(1)-k['diameter']*.5-.8
  print(k['id'],round(d.min(),3))
