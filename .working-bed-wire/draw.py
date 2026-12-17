from saved import *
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
ren.SetUseSSAO(True);ren.SetSSAORadius(9);ren.SetSSAOBias(.09);ren.SetSSAOKernelSize(72);ren.SetSSAOBlur(True)
def pic(name,look,pos,height,w,h):
 win.SetSize(2*w,2*h)
 cam=ren.GetActiveCamera();cam.SetFocalPoint(*look);cam.SetPosition(*(np.array(look)+np.array(pos)*640));cam.SetViewUp(0,-1,0) if pos[2]<-.5 else cam.SetViewUp(0,0,1)
 cam.ParallelProjectionOn();cam.SetParallelScale(height/2);ren.ResetCameraClippingRange()
 win.Render()
 bf=vtk.vtkWindowToImageFilter();bf.SetInput(win);bf.SetInputBufferTypeToRGB();bf.ReadFrontBufferOff();bf.Update()
 raw=ns.vtk_to_numpy(bf.GetOutput().GetPointData().GetScalars()).reshape(h*2,w*2,3)
 img=Image.fromarray(raw[::-1]);img.resize((w,h),Image.Resampling.LANCZOS).save(out/(name+'.png'))
 print(name,flush=True)
bed=cq.importers.importStep(str(ROOT/'20 R2 magnetic lift.step')).val().Solids()
tray=cq.importers.importStep(str(ROOT/'Inside bed cable cover/Source/22 Inside bed cable cover.step')).val().Solids()
wire=cad()
for idx in [1,2]:
 ren.RemoveAllViewProps()
 r,o,h=reference(idx)
 for j,(n,g,c) in enumerate(wire):
  if idx==1 and j>=22:continue
  show(moved(g,r,o) if j<22 else g.translate((0,0,h)) if j>=30 else g,c)
 show(flexref(r,o,h),teal)
 for j in range(16):
  show(moved(bed[j],r,o),{0:'8999aa',2:'3b4044',4:'838d98',5:'b5c1cb',9:'9f6740',10:'b3bdc6',11:'bc8140',12:'b3bdc6',13:'bc8140',14:'b3bdc6',15:'bc8140'}.get(j,'484f57'))
 if idx==1:
  pic('Plate leads',(-228,269,-310),(.04,.22,-1),88,1400,665)
 else:
  for j in list(range(78,95))+list(range(97,109)):
   show(bed[j].translate((0,0,h)),{78:'3c424a',81:'505962',82:'dc2028',108:'c58b43'}.get(j,'747e88'))
  for j,g in enumerate(tray):
   if j in [0,5,7,9,11]:continue
   show(g.translate((0,0,h)) if j in [4,23,24] else g,('b99559' if j in [6,8,10,12,14,16,18] else '404850' if j<=4 else '66727f'))
  pic('Teal bed loom',(-250,347,-360),(-1,-.46,-.30),418,1130,1200)
  pic('Rear return',(-238,329,-346),(-.64,-1,-.20),347,1220,1060)
