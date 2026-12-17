import numpy as np,pickle,trimesh as tm
from embreex.rtcore_scene import EmbreeScene
from embreex.mesh_construction import TriangleMesh
s=EmbreeScene();names=[]
frame=pickle.load(open('../../../.working-dd15/hw/10.pkl','rb'))
for i,n,c,b,m in frame:
 if not(157<=i<=271 or 287<=i<=292 or 334<=i<=346) and b[5]>-300:
  names.append((i,n[-35:]))
  TriangleMesh(s,np.require(m.vertices,'f4','C'),np.require(m.faces,'i4','C'))
x,y=np.meshgrid(np.arange(-320,-69),np.arange(31,282));v=np.c_[x.ravel(),y.ravel(),x.ravel()*0-205.65];p=np.array([-195,155.8,185])
r=s.run(np.require(np.broadcast_to(p,v.shape),'f4','C'),np.require(v-p,'f4','C'),output=1)
for i in set(r['geomID'][r['tfar']<1]):
 hit=v[(r['geomID']==i)&(r['tfar']<1)]
 print(names[i],len(hit),hit.min(0),hit.max(0))
