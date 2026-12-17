from installed import *
import sys
from scipy.spatial import ConvexHull
sys.path.insert(0,'../Close')
from test import group, poses, wrap,hit,gap,merge,asmesh,setat
from clearance import exportmesh,manifest
import fcl,trimesh as tm
a=[installed(g,k) for k in [0,1] for n,g,c in parts()]
h=merge([asmesh(g) for g in a]+[asmesh(installed(g,k)) for k in [0,1] for g in fasteners()]).apply_translation([-195,-155.8,-137.55])
obj=wrap(h)
print('new assemblies',h.bounds,flush=True)
def ref(G,i,j=0):return exportmesh(G,i,j).apply_translation([-195,-155.8,362.45])
def testfixed():
 found=[]
 for G,I in [('parts',[0,1,2,12,13,14,15,*range(18,42),44,45,46,58,59,60,73,74,75]),('context',[2,3,4,5,6,7,8,9,10,12,13,14,15,16,17])]:
  for i in I:
   for j in range(len(manifest[G][i]['occurrences'])):
    m=ref(G,i,j);b=wrap(m)
    if hit(obj,b):
     print('contact',G,i,j,m.bounds+[195,155.8,137.55],flush=True)
     if G=='context' and i==3 and j in [4,5] and abs(m.bounds[1,2]+137.55)<.001:
      setat(obj,np.eye(3),[0.,0.,.01])
      if hit(obj,b):found.append((G,i,j))
      setat(obj,np.eye(3),[0.,0.,0.])
     else:found.append((G,i,j))
    if np.any(np.maximum(m.bounds[0]-h.bounds[1],h.bounds[0]-m.bounds[1])>35):continue
    if G=="context" and i==3:continue
    d=gap(obj,b)
    if d<30:print('fixed',G,i,j,round(d,2),flush=True)
 print('fixed hits',found,flush=True)
 assert not found
def check():
 cwd=os.getcwd();os.chdir('../Close')
 L=group();os.chdir(cwd)
 a=[merge([asmesh(g) for n,g,c in b]) for b in L]
 A=[wrap(g) for g in a]
 v=a[0].vertices
 v=v[ConvexHull(v).vertices]
 print('lowest XY joint vs top',min(ref('parts',i).bounds[0,2] for i in [30,32])-h.bounds[1,2])
 print('inward edge of tool parts at nominal X limits',min(ref('parts',i).bounds[0,0] for i in range(34,42))-125-h.bounds[0,0]-43)
 worst=300;ct=0
 # Test mean height of V29. Evaluate the entire projected plate independently of Z.
 for t in range(31):
  for d in range(0,360 if t else 1,5):
   r,o,z,s=poses(t,d)
   clear=195.-34-abs((v@r.T+o)[:,0]).max()
   if clear<worst:worst=clear;at=(t,d)
   setat(A[0],r,o+[0,0,40.])
   assert not hit(A[0],obj),(t,d)
   for i in range(3):
    setat(A[i+1],np.eye(3),[0.,0.,40+z[i]])
    assert not hit(A[i+1],obj),(t,d,i)
   ct+=1
 print('poses',ct,'min projected X clearance',worst,at,flush=True)
 for i in (1,2,3):
  mn=500
  for z in range(-135,166,1):
   setat(A[i],np.eye(3),[0.,0.,z])
   assert not hit(A[i],obj)
   if z in [-50,10,40,50,75,95,110,115,120,125,130,135,140,145,150,155,160,165]:mn=min(mn,gap(A[i],obj))
  print('arm',i,'gap samples',mn,flush=True)
check()
testfixed()
