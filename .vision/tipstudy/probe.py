from head import *
from embreex.rtcore_scene import EmbreeScene
from embreex.mesh_construction import TriangleMesh
def scene(d):
 sc=EmbreeScene();ids=[]
 for k,g in d.items():TriangleMesh(sc,np.require(g.vertices,'f4','C'),np.require(g.faces,'i4','C'));ids.append(k)
 return sc,np.array(ids+[''])
def shoot(s,p,d):
 sc,ids=s
 r=sc.run(np.require(p,'f4','C'),np.require(d,'f4','C'),output=1)
 return r['tfar'],ids[r['geomID']]
O=np.array([0,0,-.64])
allmeshes=fixed|air|fan
if __name__=='__main__':
 sc=scene(allmeshes);a,b=np.mgrid[-24:25:2,-37:0:1];q=np.c_[a.ravel(),b.ravel(),np.full(a.size,-1)]
 t,k=shoot(sc,q,q*0+[0,0,1])
 for i in range(0,22,4):
  print('x=',i,'y,clearance z')
  for j in range(-30,-4,2):
   m=(q[:,0]==i)&(q[:,1]==j)
   print(j,k[m][0],round(t[m][0]-.36,1)if t[m][0]<80 else '---',end=' / ')
  print()
 for i in ['31_54','31_55','32_0']:
  m=fixed[i];print(i,m.vertices[m.vertices[:,2].argmin()])
