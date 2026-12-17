from base import *
from imxpose import axes,setup
from trimesh.collision import CollisionManager
from scipy.spatial import ConvexHull
G=pickle.load(open('side4/G.pkl','rb'))
setup['G']=([32,360,-203],-132,3,3.4)
p,R=axes('G')
def hull(q):
 h=ConvexHull(q);return tm.Trimesh(q,h.simplices,process=False)
shapes=[hull(np.vstack([(v-p)@R for k,v,f,c in G[7:]if (v.mean(0)-p)@R[:,2]>=lo and (v.mean(0)-p)@R[:,2]<hi])) for lo,hi in [(0,34),(34,88),(88,130)]]
v,f=D['beam'];v=v[:,:3];ix=f[(v[f,0].max(1)>-105)&(v[f,2].min(1)<-165)]
v1=np.unique(v[ix.ravel()],axis=0)
cm=CollisionManager()
for i in range(-106,14,3):
 w=v1[(v1[:,0]>=i)&(v1[:,0]<=i+4)]
 if len(w)>3:
  try:cm.add_object('beam'+str(i),hull(np.vstack([w+[0,127.55,0],w-[0,122.451,0]])))
  except:pass
v,f=D['fixed'];v=v[:,:3];q=v[f]
f=f[(q.max(1)>[-116,245,-255]).all(1)&(q.min(1)<[121,425,-150]).all(1)]
mm=tm.Trimesh(v,f,process=False);mm.remove_unreferenced_vertices();cm.add_object('frame',mm)
cm.add_object('duct',tm.Trimesh(duct[1][1],duct[1][2],process=False))
g=np.mgrid[0:251:5,0:251:5].T.reshape(-1,2)
g=g[(g[:,0]>=16)|(g[:,1]>=25)]
t=np.c_[g+[-320.004,30.8],np.full(len(g),-205.7)]
d=np.c_[g-[125,122.451],np.zeros(len(g))];by=d*[0,1,0]
for z in [-203,-201,-204,-205,-199,-207,-210,-215,-220,-225]:
 for y in range(305,376,3):
  for x in range(-35,34,2):
   ang=-90-np.degrees(np.arctan2(y-155.8,195+x))
   setup['G']=([x,y,z],ang,3,3.4)
   p,r=axes('G');T=np.eye(4);T[:3,:3]=r;T[:3,3]=p
   if any(cm.in_collision_single(m,T)for m in shapes):continue
   gap=min(cm.min_distance_single(m,T) for m in shapes)
   if gap<3:continue
   pos,r,lim=project(*eye(x,y,z,ang,3,3.4));P=np.broadcast_to(p,t.shape);vec=t-P;pr=vec@r.T
   ok=np.all(abs(pr[:,:2])<pr[:,2:]*lim,1)
   for k,u in [('fixed',0),('beam',by),('head',d),('kit',0)]:ok&=cast(ray.static[k],P-u,vec)['tfar']>.99999
   print(x,y,z,round(ang,2),round(gap,2),sum(ok),flush=True)
   break
