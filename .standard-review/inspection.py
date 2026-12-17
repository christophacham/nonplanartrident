import os,sys,math,csv,pickle
from pathlib import Path
import cadquery as cq
import numpy as np
root=Path(__file__).resolve().parents[1]
sys.path.extend([str(root/p) for p in ['.alps-integration','.alps-lift','.alps-mech']])
saved=root/'outputs/R2 250/ALPS industrial'
dest=root/'outputs/R2 250/V25 extruder review'
def bounds(s):
 b=s.BoundingBox()
 return np.array([b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax])
def grouped(f):
 a=cq.Assembly.load(str(f),importType='STEP')
 return [(n,b.moved(l),c)for b,n,l,c in a]
def save(k,v):
 with open(k+'.pkl','wb')as f:pickle.dump(v,f)
def load(k):return pickle.load(open(k+'.pkl','rb'))
def solidset(k):return [(n,cq.Shape.importBrep(p),c)for n,p,c in load(k)]
def cachefile(name,path):
 rows=grouped(path)
 t=[]
 for j,(n,g,c) in enumerate(rows):
  p=name+str(j)+'.brep'
  g.exportBrep(p)
  t.append((n,p,bytes(round(i*255) for i in c.toTuple()[:3]).hex() if c else '566974'))
  print(name,j,n.split('/')[-1],bounds(g).round(3),flush=True)
 save(name,t)
if __name__=='__main__':
 cachefile('receiver',saved/'71 Receiver - sprung hex.step')
 cachefile('cart',saved/'72 HeatCore 4 ALPS cartridge.step')
