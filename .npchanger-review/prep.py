import os,sys,pickle
from pathlib import Path
base=Path(__file__).resolve().parent
root=base.parent
os.environ['ROOT']=str(root)
os.chdir(root/'.working-dd15/hot18')
sys.path.insert(0,os.getcwd())
from assets20 import mesh20,col20,ids20,dX,dZ,seat,name20
import numpy as np,trimesh as tm, cadquery as cq
def read(s):
 a=cq.Shape.importBrep(str(s));v,f=a.tessellate(.025,.19)
 m=tm.Trimesh([v0.toTuple() for v0 in v],f)
 if m.volume<0:m.invert()
 return m
def save(fname,m):pickle.dump(m,open(base/(fname+'.pkl'),'wb'))
comps={}
for k in 'BEZAPVHMRXG':
 comps[k]=[(i,col20(i),mesh20(i).copy().apply_translation([-dX[k],0,-dZ[k]])) for i in ids20[k]]
save('hot',comps)
save('face',{k:seat[k]-dZ[k] for k in comps})
for j in [0,1]:
 m=read(root/f'.working-cpap/31_{j}.brep'); print('fan',j,m.bounds)
 save('fan'+str(j),m.apply_translation([.0295,0,-35.496]))
q=tm.load(root/'.working-integral/sideR.stl').apply_translation([0,0,.639799])
save('side',q)
for h in [25,32,38,46,53,63,70,72,75,82,90,99,101.1]:
 v=tm.intersections.mesh_plane(q,[0,0,1],[0,0,h]).reshape(-1,3)
 print(h,[(y,round(float(np.min(v[(v[:,1]<=y),0])),1) if (v[:,1]<=y).any() else None) for y in [-21,-15,-7,0,16]])
