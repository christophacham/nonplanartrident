from scan import *
from calcs import *
from scipy.spatial import cKDTree
def centergap(p,x,z,r):
 pass
def tubecheck(points,r,ignore=[],reach=.7,wire=True):
 p=rounded(points,.23)
 l=p.min(0);h=p.max(0)
 bad=[]
 for k,(lower,higher) in boxes.items():
  if any(t in k for t in ignore) or np.any(lower>h+r+reach)or np.any(higher<l-r-reach):continue
  vs,fs=nodes[k]; t=vs[fs]
  ix=np.ones(len(t),bool)
  for j in range(3):
   ix&=~((t[:,:,j]>h[j]+r+reach).all(1)|(t[:,:,j]<l[j]-r-reach).all(1))
  if not ix.any():continue
  t=t[ix];tree=cKDTree(p)
  query=np.min(t,1);hi=t.max(1);rad=np.linalg.norm(hi-query,axis=1)*.5
  t=t[tree.query((query+hi)*.5)[0] < rad+r+reach]
  if not len(t):continue
  import vtk
  from vtk.util.numpy_support import numpy_to_vtk as tovtk,numpy_to_vtkIdTypeArray as toidx
  m=vtk.vtkPolyData();v=vtk.vtkPoints();v.SetData(tovtk(t.reshape(-1,3),deep=True));m.SetPoints(v)
  ar=vtk.vtkCellArray(); ar.SetData(3,toidx(np.arange(len(t)*3,dtype=np.int64),deep=True));m.SetPolys(ar)
  a=vtk.vtkStaticCellLocator();a.SetDataSet(m);a.BuildLocator()
  close=[0.,0.,0.];g=vtk.mutable(0);cell=vtk.mutable(0);d=vtk.mutable(0.0)
  def queryDist(q):
   if a.FindClosestPointWithinRadius(q,reach+r,close,cell,g,d):return float(d)**.5-r
   return 100
  dist=np.array([queryDist(q) for q in p])
  if dist.min()<reach:
   q=p[dist<reach]
   bad.append((k[:24],round(dist.min(),2),q[0].round(1).tolist(),q[-1].round(1).tolist()))
 if wire:
  for k in ids:
   if k in cross: continue
   q=rounded(R[k],.3)
   ds=cKDTree(q).query(p)[0]-float(net[k]['Diameter'])/2-r
   if ds.min()<reach:bad.append((k,round(ds.min(),2),p[np.argmin(ds)].round(1).tolist()))
 return np.linalg.norm(np.diff(p,axis=0),axis=1).sum().round(1),bad
examples={
 'L':(1.4,[[-373.2,246,-414,0],[-373.2,256,-414,6],[-373.2,256,-512,6],[-353,256,-512,0]]),
 'R':(1.4,[[-16.8,116,-414,0],[-16.8,105,-414,6],[-16.8,105,-426,6],[-28.5,105,-449,9],[-28.5,105,-516,6],[-28.5,126,-516,0]]),
 'E':(2.4,[[-78,354.3,-448,0],[-69,354.3,-448,6],[-69,354.3,-472,9],[-69,366,-488,8],[-69,366,-514,7],[-69,348,-514,0]]),
 'U':(3,[[-165.5,364,-483,0],[-165.5,364,-491.5,7],[-146,366,-491.5,7],[-146,366,-515,8],[-146,348,-515,0]])}
if __name__=='__main__':
 for k,(r,pp) in examples.items():
  print(k,tubecheck(pp,r,ignore=[],reach=.4))
 for k in ['LP','LN','RP','RN']:
  print(k,tubecheck(R[k][:4],.6,reach=.1,wire=False))
