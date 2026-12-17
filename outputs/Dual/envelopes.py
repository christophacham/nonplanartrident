import sys,os
os.chdir('../Close')
sys.path.insert(0,'../Close')
from test import *
from clearance import manifest,exportmesh
for group1 in ['parts','context']:
 for i,e in enumerate(manifest[group1]):
  m=exportmesh(group1,i)
  print(group1,i,e.get('name','')[:30],(m.bounds+[0,0,500]).round(2).ravel())
for k in (0,1):
 a=merge([asmesh(g) for n,g,c in arm(k)]).apply_translation([195,155.8,137.55])
 print('front arm',k)
 for x in [10,15,20,25,30,35,40,45,50,55]:
  v=a.vertices; w=v[(v[:,0] if k==0 else 390-v[:,0])<x+1]
  print(x,w[:,1].max())
p=merge([asmesh(g) for n,g,c in base()])
from scipy.spatial import ConvexHull;v0=p.vertices[ConvexHull(p.vertices).vertices];mn=400
for t in range(31):
 for d in range(0,360,3):
  r,o,z,s=poses(t,d);v=v0@r.T+o
  a=195.-abs(v[:,0]).max()
  if a<mn:mn=a;at=(t,d)
print('min X',mn,at)
