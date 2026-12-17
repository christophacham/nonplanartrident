from info import *
import vtk
from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray,vtk_to_numpy
from PIL import Image
scene=pickle.load(open('scenes.pkl','rb'))
gr={k:v for k,v in scene.items() if k[0] in ('Toolhead','SHT36','Loom')}
def normals(m):
 p=vtk.vtkPoints();p.SetData(numpy_to_vtk(np.ascontiguousarray(m.vertices),deep=True))
 c=vtk.vtkCellArray();c.SetData(3,numpy_to_vtkIdTypeArray(m.faces.ravel(),deep=True))
 g=vtk.vtkPolyData();g.SetPoints(p);g.SetPolys(c)
 n=vtk.vtkPolyDataNormals();n.SetInputData(g);n.SetFeatureAngle(35);n.SplittingOn();n.ConsistencyOn();n.ComputePointNormalsOn();n.ComputeCellNormalsOff();n.Update()
 data=n.GetOutput()
 return tm.Trimesh(vtk_to_numpy(data.GetPoints().GetData()).copy(),vtk_to_numpy(data.GetPolys().GetConnectivityArray()).reshape(-1,3).copy(),vertex_normals=vtk_to_numpy(data.GetPointData().GetNormals()).copy(),process=False)
s=Path('render.py').read_text()
out=home
exec(s[s.index('def view('):s.index('head=[')].replace('im.save(file+','im.save(str(home/file)+'))
def buildscene(k):
 shapes=[tm.load(home/(p+'.stl')) for p in [k,'crown']]
 pair=tm.util.concatenate((shapes[0],shapes[0].copy().apply_scale([-1,1,1])))
 gr['Sides','353d48']=normals(pair.apply_translation(origin))
 gr['Bridge','353d48']=normals(shapes[1].apply_translation(origin))
if __name__=='__main__':
 buildscene(sys.argv[1])
 tags=['Toolhead','Sides','Bridge','SHT36','Loom']
 for n,cam in [('oblique',(1.15,-1.5,.35)),('side',(2,-.01,0)),('face',(0,-2,0))]:
  view(sys.argv[1]+n,cam,origin+[0,8,88],202,(730,875),tags,1)
