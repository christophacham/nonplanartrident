from pathlib import Path
import vtk,numpy as np, trimesh as tr,zipfile
from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray
from vtkmodules.vtkRenderingOpenGL2 import vtkOpenGLRenderer
base=Path('../outputs/R2 250/Heat-set deck');out=Path('../outputs/R2 250/Nonplanar deck')
ren=vtk.vtkRenderer();ren.SetBackground(.91,.926,.94);ren.SetBackground2(.99,.99,.998);ren.GradientBackgroundOn()
win=vtk.vtkRenderWindow();win.SetOffScreenRendering(1);win.AddRenderer(ren);win.SetMultiSamples(8)
def add(m,hexcol):
 pts=vtk.vtkPoints();pts.SetData(numpy_to_vtk(np.ascontiguousarray(m.vertices.astype('float64')),deep=True))
 cells=vtk.vtkCellArray();cells.SetData(3,numpy_to_vtkIdTypeArray(np.ascontiguousarray(m.faces.ravel().astype('int64')),deep=True))
 p=vtk.vtkPolyData();p.SetPoints(pts);p.SetPolys(cells)
 mapr=vtk.vtkPolyDataMapper();mapr.SetInputData(p);act=vtk.vtkActor();act.SetMapper(mapr)
 paint=act.GetProperty();paint.SetColor(*(np.array(list(bytes.fromhex(hexcol)))/255));paint.SetAmbient(.29);paint.SetDiffuse(.76);paint.SetSpecular(.07);paint.SetSpecularPower(24)
 ren.AddActor(act)
def convert(m):
 m.apply_translation([195,195,500]);m.apply_transform(np.diag([-1.,1.,-1.,1.]))
 return m
def view(name,w,h,at,span,offs):
 cam=ren.GetActiveCamera();cam.ParallelProjectionOn();cam.SetViewUp(0,1,0);cam.SetPosition(*(np.array(at)+np.array(offs)));cam.SetFocalPoint(*at);cam.SetParallelScale(span/2)
 win.SetSize(w,h);ren.ResetCameraClippingRange();win.Render()
 f=vtk.vtkWindowToImageFilter();f.SetInput(win);f.Update()
 writer=vtk.vtkPNGWriter();writer.SetFileName(str(name));writer.SetInputConnection(f.GetOutputPort());writer.Write()
for i in range(1,5):
 if i in [1,4]:b=tr.load(list(base.glob('0%d *.stl'%i))[0])
 else:b=tr.load('shell%d.stl'%i)
 add(convert(b),'272930' if i in [2,3] else '303239')
 if i in [2,3]:add(convert(tr.load('color%d.stl'%i)),'EE1213'if i==2 else'F9FAFD')
view(out/'Front deck.png',1710,988,[-195,106,-500],230,[0,-338,930])
view(out/'Complete deck.png',1380,1380,[-195,195,-500],399,[0,-325,1350])
ren.RemoveAllViewProps()
for i in [2,3]:
 for obj in ['shell','color']:
  a=convert(tr.load(f'{obj}{i}.stl'));a.apply_translation([195,-195,500]);a.apply_transform(tr.transformations.euler_matrix(0,0,np.pi/2 if i==2 else 0))
  if obj=='shell':offset=-a.bounds.mean(0)+[170.9 if i==2 else 170.,210 if i==2 else 60,-21.5 if i==2 else -4.5]
  a.apply_translation(offset);add(a,'272930' if obj=='shell' else ('EE1213' if i==2 else 'FAFAFF'))
for size,sfx in [(512,''),(128,'_small')]:view(f'plate_1{sfx}.png',size,size,[170,160,-4],350,[0,-139,680])
with zipfile.ZipFile('three.3mf')as z,zipfile.ZipFile(base/'Reprint only - 02 and 03.3mf')as donor,zipfile.ZipFile(out/'Nonplanar - 02 and 03 - H2S AMS.3mf','w',zipfile.ZIP_DEFLATED)as d:
 for n in z.namelist():
  if n=='_rels/.rels':d.writestr(n,donor.read(n))
  else:d.writestr(n,z.read(n))
 for name in ['plate_1.png','plate_1_small.png']:d.write(name,'Metadata/'+name)
