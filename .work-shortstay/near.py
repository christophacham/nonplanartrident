from routing import *
from stay import *
import trimesh as tm
from scipy.interpolate import CubicSpline
from scipy.spatial import cKDTree
import vtk
from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray,vtk_to_numpy
def sdf(g):
 vs,ff=g.tessellate(.025,.14)
 pts=vtk.vtkPoints();pts.SetData(numpy_to_vtk(np.array([v.toTuple() for v in vs]),deep=True))
 a=vtk.vtkCellArray();a.SetData(3,numpy_to_vtkIdTypeArray(np.asarray(ff,'int64').ravel(),deep=True));pd=vtk.vtkPolyData();pd.SetPoints(pts);pd.SetPolys(a)
 clean=vtk.vtkCleanPolyData();clean.SetInputData(pd);clean.Update()
 s=vtk.vtkImplicitPolyDataDistance();s.SetInput(clean.GetOutput())
 return lambda p:np.array([s.EvaluateFunction(q)for q in p])
if __name__=='__main__':
 for name,g in [('body',fork()),('tie',band())]:
  dist=sdf(g)
  for i in [(0,0),(20,5),(30,0),(30,90),(30,180),(30,270),(30,300)]:
   m=pos(*i);s=newpath(m);q=s-m['z2'][1];t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))];pts=CubicSpline(t,q)(np.arange(0,225,.3));ds0=dist(pts)-4.25;j=ds0.argmin()
   print(name,i,round(ds0[j],3),pts[j].round(2),np.round(pts[ds0<0][::12],2)[:5],flush=True)
