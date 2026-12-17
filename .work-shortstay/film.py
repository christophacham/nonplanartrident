from space import *
import vtk
from vtk.util import numpy_support as vt
from PIL import Image,ImageDraw,ImageFont
import subprocess
from scipy.interpolate import CubicSpline
size=(1200,780);W,H=size
def array(s,dtype):return np.frombuffer(base64.b64decode(s),dtype).reshape(-1,3)
def col(c):return tuple(a/255 for a in bytes.fromhex(c))
def unit(v):return v/np.linalg.norm(v)
def geom(p,f):
 points=vtk.vtkPoints();points.SetData(vt.numpy_to_vtk(np.ascontiguousarray(p),deep=True))
 ix=vtk.vtkCellArray();ix.SetData(3,vt.numpy_to_vtkIdTypeArray(np.ascontiguousarray(f,dtype='int64').ravel(),deep=True))
 pd=vtk.vtkPolyData();pd.SetPoints(points);pd.SetPolys(ix)
 norm=vtk.vtkPolyDataNormals();norm.SetInputData(pd);norm.SetFeatureAngle(35);norm.ConsistencyOn();return norm
scene=vtk.vtkRenderer();scene.SetBackground(.932,.953,.959);win=vtk.vtkEGLRenderWindow();win.SetOffScreenRendering(True);win.SetSize(W,H);win.SetMultiSamples(0);win.AddRenderer(scene)
scene.SetUseFXAA(True);scene.AutomaticLightCreationOff()
def add(src,c):
 m=vtk.vtkPolyDataMapper();m.SetInputConnection(src.GetOutputPort());a=vtk.vtkActor();a.SetMapper(m)
 pr=a.GetProperty();pr.SetColor(*col(c));pr.SetAmbient(.29);pr.SetDiffuse(.71);pr.SetSpecular(.20);pr.SetSpecularPower(37);pr.SetInterpolationToPhong()
 scene.AddActor(a);return a
def tubing(P,r,c):
 q=vtk.vtkPoints();q.SetData(vt.numpy_to_vtk(np.array(P,dtype='f'),deep=True));pd=vtk.vtkPolyData();pd.SetPoints(q)
 z=vtk.vtkCellArray();z.InsertNextCell(len(P))
 for j in range(len(P)):z.InsertCellPoint(j)
 pd.SetLines(z);tube=vtk.vtkTubeFilter();tube.SetInputData(pd);tube.SetRadius(r);tube.SetNumberOfSides(16);tube.CappingOn()
 return add(tube,c),q
pl=np.zeros((381,3));cable,pipe=tubing(pl,4.25,'00bca3')
def cableat(P):
 s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]
 p=CubicSpline(s,P)(np.linspace(0,s[-1],len(pl)))
 vt.vtk_to_numpy(pipe.GetData())[:]=p;pipe.Modified()
import gzip
dataset=json.loads(gzip.decompress(base64.b64decode(Path('b64').read_bytes())))
actors=[]
for name,c,m,k,P,F in dataset['items']:
 if k=='lid':continue
 p=array(P,'f');f=array(F,'uint32' if len(p)>65535 else 'uint16')
 actors.append((name,add(geom(p,f),c),m,k))
for key,w in dataset['fixed'].items():
 if key in ['A32','A33','A34','B01','B02'] or max(q[2]for q in w['p'])>-445:continue
 actors.append((key,tubing(w['p'],w['r'],w['color'][1:])[0],'fixed','rest'))
cam=scene.GetActiveCamera();cam.ParallelProjectionOn()
views={'Overview':([-195,201,-399],[-.92,-.57,-.54],354),'Rear':([-251,303,-348],[-.85,-.57,-.15],208),'Saddle':([-215,348,-357],[-1,.36,-.59],58),'Bay':([-195,195,-546],[.01,.22,-1],310),'Bed':([-195,190,-320],[.12,.3,-1],243)}
def focus(key):
 at,d,s=views[key];at=np.array(at,dtype=float);d=unit(np.array(d));cam.SetFocalPoint(*at);cam.SetPosition(*(at+1200*d));cam.SetViewUp(0,0,1);cam.SetParallelScale(s);cam.SetClippingRange(100,2700)
 right=unit(np.cross([0,0,1],d));up=np.cross(d,right);mat=np.stack([right,up,d])
 scene.RemoveAllLights()
 for xyz,l in [((.45,.8,1.3),.89),((-.38,-.38,1),.43),((-.5,.3,-.52),.88),((1,-.3,.2),.33)]:
  light=vtk.vtkLight();light.SetPosition(*(at+np.array(xyz)@mat*650));light.SetFocalPoint(*at);light.SetIntensity(l);scene.AddLight(light)
 for name,a,m,k in actors:
  vis=True
  if key=='Overview' and k=='rest':vis=False
  if key=='Rear':vis=k not in ['plate','rails','deck','bay','rest','active'] and not name.startswith(('FL ','FR ','Hub'))
  if key=='Saddle':vis=k in ('saddle','gap','terminals','local')or(k=='structure' and name.startswith('Rear'))
  if key=='Bay':vis=k in ['active','rest','deck','bay']
  if key=='Bed':vis=k not in ['rails','bay','deck','rest','active','tray','fixed']
  a.SetVisibility(vis)
 cable.SetVisibility(key!='Bay')
def frame(t,h,l,key):
 m=pos(t,h,l);cableat(__import__('routing').newpath(m));M={}
 for k,(rot,trans) in m.items():
  q=np.eye(4);q[:3,:3]=rot;q[:3,3]=trans;M[k]=vtk.vtkMatrix4x4();M[k].DeepCopy(q.ravel())
 for _,a,mode,k in actors:
  if mode!='fixed':a.SetUserMatrix(M[mode])
 if key=='Saddle':
  at,d,s=views[key];a=np.array(at)+m['z2'][1];cam.SetFocalPoint(*a);cam.SetPosition(*(a+1200*unit(d)))
 win.Render()
 cap=vtk.vtkWindowToImageFilter();cap.SetInput(win);cap.ReadFrontBufferOff();cap.SetInputBufferTypeToRGB();cap.Update()
 return Image.fromarray(vt.vtk_to_numpy(cap.GetOutput().GetPointData().GetScalars()).reshape(H,W,3)[::-1].copy())
if __name__=='__main__':
 for k in views:
  focus(k);im=frame(20,5,0,k)
  im.save(out/'Views'/(k+'.png'));im.thumbnail((560,364));im.save(k+'.jpg')
  print(k,flush=True)
 win.Finalize()
