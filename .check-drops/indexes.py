from geom import *
from scipy.spatial import cKDTree
for i in [0,1,2]:
 m=get('fan'+str(i));n=get('fan'+str(i+6));v=m.vertices*np.array([-1,-1,1])+[-390,362,0];tree=cKDTree(n.vertices)
 print(i,np.round(v.min(0)-n.bounds[0],4),np.round(v.max(0)-n.bounds[1],4),len(v),len(n.vertices),np.quantile(tree.query(v)[0],[.5,.9,.99,1]))
for i,x in [(1,-392.4),(7,2.4)]:
 m=get('fan'+str(i))
 for xx in [x, x+(32.2 if i==1 else -32.2)]:
  print(i,xx,'X face area',np.round(m.area_faces[np.all(np.abs(m.triangles[:,:,0]-xx)<.01,1)].sum(),1))
