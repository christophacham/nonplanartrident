import sys,os,pickle,math
from pathlib import Path
work=Path(__file__).resolve().parent
root=work.parent
for k in ['.alps-mech','.alps-lift','.alps-rack']:sys.path.append(str(root/k))
from prototype import *
from check import *
from itertools import product
out=root/'outputs/R2 250/ALPS industrial'
S=(0,1,0);A=(0,0,1);X=(1,0,0)
tool=(-195,153.251,-215.45)
def loadmesh(prefix,k):
 return pickle.load(open(root/('.alps-'+prefix)/(k+'.pkl'),'rb'))
def cqbox(s):
 q=s.BoundingBox()
 return np.array([[q.xmin,q.ymin,q.zmin],[q.xmax,q.ymax,q.zmax]])
def bounds(s):return np.round(cqbox(s).ravel(),3)
def read(p):return cq.Shape.importBrep(str(p))
def dump(k,obj):
 with open(work/(k+'.tmp'),'wb') as f:pickle.dump(obj,f)
 (work/(k+'.tmp')).replace(work/(k+'.pkl'))
def msh(s,t=.025):
 v,f=s.tessellate(t,.19);return tm.Trimesh([i.toTuple()for i in v],f)
def loadhead(k):return pickle.load(open(work/(k+'.pkl'),'rb'))
def cp(k):return read(root/'.working-cpap'/('31_'+str(k)+'.brep')).translate((0,0,10.641))
def machine():
 f=root/'.working-dd15/hw/10.pkl'
 return pickle.load(open(f,'rb'))
if __name__=='__main__':
 g=cp(26)
 print('rear body',bounds(g));b=msh(g);b.export('ch.stl')
 for y in [21,24,26,29,31,33,34,34.7,35,37,41]:
  v=tm.intersections.mesh_plane(b,[0,1,0],[0,y,0]).reshape(-1,3)
  if len(v)>0:print(y,np.round(v.min(0),1),np.round(v.max(0),1))
 for i in [19,21,22,23,24,25,26,27,28,56]:print(i,bounds(cp(i)))
