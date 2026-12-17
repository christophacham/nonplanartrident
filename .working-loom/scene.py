from harness import *
import pickle, vtk
from vtk.util.numpy_support import numpy_to_vtk as tovtk,numpy_to_vtkIdTypeArray as toidx
fn=Path('static.vtp')
if not fn.exists():
 data=pickle.load(open('obs.pkl','rb'))
 faces=[];points=[];n=0;idx=[]
 for k,(v,f) in data.items():
  faces.append(f+n);n+=len(v);points.append(v);idx.append(len(f))
 p=vtk.vtkPoints();p.SetData(tovtk(np.concatenate(points),deep=True))
 a=vtk.vtkCellArray();a.SetData(3,toidx(np.concatenate(faces).reshape(-1).astype('int64'),deep=True))
 poly=vtk.vtkPolyData();poly.SetPoints(p);poly.SetPolys(a)
 b=vtk.vtkXMLPolyDataWriter();b.SetFileName(str(fn));b.SetInputData(poly);b.SetCompressorTypeToNone();b.SetDataModeToAppended();b.EncodeAppendedDataOff();b.Write()
 Path('static.json').write_text(json.dumps([list(data),np.cumsum(idx).tolist()]))
else:
 b=vtk.vtkXMLPolyDataReader();b.SetFileName(str(fn));b.Update();poly=b.GetOutput()
names,lim=json.loads(Path('static.json').read_text());lim=np.array(lim)
loc=vtk.vtkStaticCellLocator();loc.SetDataSet(poly);loc.BuildLocator()
def nearest(p):
 close=[0.,0.,0.];g=vtk.mutable(0);cell=vtk.mutable(0);d=vtk.mutable(0.0)
 if not loc.FindClosestPointWithinRadius(p,4.,close,cell,g,d):return 8.,'free',close
 return math.sqrt(float(d)),names[np.searchsorted(lim,int(cell),'right')],close
def audit(out='check.txt',ids=None):
 outputs=[]
 for k,o in R.items():
  if ids and k not in ids:continue
  q=detailed(o,.55);d=o['diameter']/2
  if q[:,2].min()>-477:continue
  report={}
  for i,p in enumerate(q):
   if p[2]>-477:continue
   u,name,c=nearest(p)
   if u>=d+.08:continue
   if name not in report:report[name]=[u-d,i,i]
   report[name][0]=min(report[name][0],u-d);report[name][2]=i
  for name,(gap,i,j) in report.items():
   outputs.append('%s %s %.2f %s %s'%(k,name[:18],gap,np.round(q[i],1),np.round(q[j],1)))
 Path(out).write_text('\n'.join(outputs)+'\n')
if __name__=='__main__':
 import layout
 layout.make();audit()
