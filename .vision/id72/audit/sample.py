from kin import *
from embreex.rtcore_scene import EmbreeScene
from embreex.mesh_construction import TriangleMesh
import pickle
b=pickle.load(open('../sense/bed','rb'))
for i in [164,176]:
 n,v,f,c,t,k=b[i];g=EmbreeScene();TriangleMesh(g,np.require(v+base,'f4','C'),np.require(f,'i4','C'))
 for z in [-345,-349,-353]:
  left=i==164;yy=np.arange(20,41,2)if left else np.arange(358,385,2);x=-410 if left else -160;sg=1 if left else -1
  a=np.array([[x,y,z]for y in yy],np.float32);f=g.run(a,np.tile(np.array([sg,0,0],np.float32),(len(a),1)),output=1)['tfar']
  print(z,[(int(y),round(float(x+sg*t),1))for y,t in zip(yy,f)if t<55])
