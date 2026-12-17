from harness import *
import pickle, vtk
from vtk.util.numpy_support import numpy_to_vtk as tovtk,numpy_to_vtkIdTypeArray as toidx
fn=Path('../.working-full/fixture.vtp')
if not fn.exists():
 data=pickle.load(open('../.working-full/newobs.pkl','rb'))
 faces=[];points=[];n=0;idx=[]
 for k,(v,f) in data.items():
  faces.append(f+n);n+=len(v);points.append(v);idx.append(len(f))
 p=vtk.vtkPoints();p.SetData(tovtk(np.concatenate(points),deep=True))
 a=vtk.vtkCellArray();a.SetData(3,toidx(np.concatenate(faces).reshape(-1).astype('int64'),deep=True))
 poly=vtk.vtkPolyData();poly.SetPoints(p);poly.SetPolys(a)
 b=vtk.vtkXMLPolyDataWriter();b.SetFileName(str(fn));b.SetInputData(poly);b.SetCompressorTypeToNone();b.SetDataModeToAppended();b.EncodeAppendedDataOff();b.Write()
 Path('../.working-full/fixture.json').write_text(json.dumps([list(data),np.cumsum(idx).tolist()]))
else:
 b=vtk.vtkXMLPolyDataReader();b.SetFileName(str(fn));b.Update();poly=b.GetOutput()
names,lim=json.loads(Path('../.working-full/fixture.json').read_text());lim=np.array(lim)
loc=vtk.vtkStaticCellLocator();loc.SetDataSet(poly);loc.BuildLocator()
def additional(p):
 close=[0.,0.,0.];g=vtk.mutable(0);cell=vtk.mutable(0);d=vtk.mutable(0.0)
 if not loc.FindClosestPointWithinRadius(p,4.,close,cell,g,d):return 8.,'free',close
 return math.sqrt(float(d)),names[np.searchsorted(lim,int(cell),'right')],close

from scene import nearest as prev
def nearest(p):
 a=prev(p);b=additional(p)
 return a if a[0]<b[0] else b
