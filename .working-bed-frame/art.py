from saved import flexref
from package import *
import vtk
from vtk.util import numpy_support as ns
from PIL import Image
win=vtk.vtkEGLRenderWindow()
win.SetOffScreenRendering(1)
win.SetMultiSamples(0)
ren=vtk.vtkRenderer();win.AddRenderer(ren)
ren.SetBackground(.928,.94,.95)
def show(g,c):
 m=mesh(g)
 pts=vtk.vtkPoints();pts.SetData(ns.numpy_to_vtk(np.ascontiguousarray(m.vertices,dtype='f'),deep=True))
 cells=vtk.vtkCellArray();cells.SetData(3,ns.numpy_to_vtkIdTypeArray(np.ascontiguousarray(m.faces.reshape(-1),dtype=np.int64),deep=True))
 geo=vtk.vtkPolyData();geo.SetPoints(pts);geo.SetPolys(cells)
 sm=vtk.vtkPolyDataNormals();sm.SetInputData(geo);sm.SetFeatureAngle(44);sm.AutoOrientNormalsOn();sm.SplittingOn();sm.Update()
 ma=vtk.vtkPolyDataMapper();ma.SetInputData(sm.GetOutput());ma.ScalarVisibilityOff()
 act=vtk.vtkActor();act.SetMapper(ma)
 prop=act.GetProperty();prop.SetColor(*[j/255. for j in bytes.fromhex(c)]);prop.SetInterpolationToPhong();prop.SetAmbient(.33);prop.SetDiffuse(.72);prop.SetSpecular(.16);prop.SetSpecularPower(38)
 ren.AddActor(act)
for vec,clr,amp in [((-.6,-.75,-.8),(1,.99,.98),.78),((.3,.6,-1),(.91,.93,1),.75),((.2,-.6,.85),(.87,.94,1),.65),((-.7,.65,.12),(1,.97,.91),.42)]:
 l=vtk.vtkLight();l.SetPosition(*vec);l.SetFocalPoint(0,0,0);l.SetColor(*clr);l.SetIntensity(amp);ren.AddLight(l)
ren.SetUseSSAO(False);ren.SetSSAORadius(9);ren.SetSSAOBias(.09);ren.SetSSAOKernelSize(72);ren.SetSSAOBlur(True)
def pic(name,look,pos,height,w,h):
 win.SetSize(2*w,2*h)
 cam=ren.GetActiveCamera();cam.SetFocalPoint(*look);cam.SetPosition(*(np.array(look)+np.array(pos)*640));cam.SetViewUp(0,-1,0) if pos[2]<-.5 else cam.SetViewUp(0,0,1)
 cam.ParallelProjectionOn();cam.SetParallelScale(height/2);ren.ResetCameraClippingRange()
 win.Render()
 bf=vtk.vtkWindowToImageFilter();bf.SetInput(win);bf.SetInputBufferTypeToRGB();bf.ReadFrontBufferOff();bf.Update()
 raw=ns.vtk_to_numpy(bf.GetOutput().GetPointData().GetScalars()).reshape(h*2,w*2,3)
 img=Image.fromarray(raw[::-1]);img.resize((w,h),Image.Resampling.LANCZOS).save(out/(name+'.png'))
 print(name,flush=True)
