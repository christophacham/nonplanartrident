import sys,os,numpy as np,trimesh as tm
sys.path.append("../.working-pi-ties")
from export import models
M=models();S=tm.load("../.front-mesh/cad.stl")
def toglass(m):
 v=m.copy();v.apply_translation([0,4.441,521]);v.apply_transform(tm.transformations.rotation_matrix(np.deg2rad(-35),[1,0,0]));return v
if __name__=="__main__":
 for k,v in sorted(M.items(),key=lambda p:-np.prod(p[1].extents)):
  t=toglass(v);print(k, "dims",np.round(t.extents,4),"bounds",np.round(t.bounds.flatten(),4), "vol",round(t.volume,2))
