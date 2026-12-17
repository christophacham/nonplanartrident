from pathlib import Path
import trimesh as tm, os,numpy as np,sys
out=Path('.')
F=Path(os.environ['F'])
def mesh(g):return g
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
 prop=act.GetProperty();prop.SetColor(*[j/255. for j in bytes.fromhex(c)]);prop.SetInterpolationToPhong();prop.SetAmbient(.33);prop.SetDiffuse(.72);prop.SetSpecular(.08);prop.SetSpecularPower(38)
 ren.AddActor(act);return act
for vec,clr,amp in [((-.6,-.75,-.8),(1,.99,.98),.78),((.3,.6,-1),(.91,.93,1),.75),((.2,-.6,.85),(.87,.94,1),.65),((-.7,.65,.12),(1,.97,.91),.42)]:
 l=vtk.vtkLight();l.SetPosition(*vec);l.SetFocalPoint(0,0,0);l.SetColor(*clr);l.SetIntensity(amp);ren.AddLight(l)
ren.SetUseSSAO(True);ren.SetSSAORadius(4);ren.SetSSAOBias(.14);ren.SetSSAOKernelSize(120);ren.SetSSAOBlur(True)
def pic(name,look,pos,height,w,h):
 win.SetSize(2*w,2*h)
 cam=ren.GetActiveCamera();cam.SetFocalPoint(*look);cam.SetPosition(*(np.array(look)+np.array(pos)*640));cam.SetViewUp(0,-1,0) if pos[2]<-.5 else cam.SetViewUp(0,0,1)
 cam.ParallelProjectionOn();cam.SetParallelScale(height/2);ren.ResetCameraClippingRange()
 win.Render()
 bf=vtk.vtkWindowToImageFilter();bf.SetInput(win);bf.SetInputBufferTypeToRGB();bf.ReadFrontBufferOff();bf.Update()
 raw=ns.vtk_to_numpy(bf.GetOutput().GetPointData().GetScalars()).reshape(h*2,w*2,3)
 img=Image.fromarray(raw[::-1]);img.resize((w,h),Image.Resampling.LANCZOS).save(out/(name+'.png'))
 print(name,flush=True)
ren.RemoveAllLights()
for vec,clr,amp in [((.74,.84,.94),(1,.99,.98),.90),((-.8,.65,-.1),(.91,.93,1),.52),((.12,.2,-.95),(.87,.94,1),.54),((-.4,-.7,.7),(1,.97,.91),.55)]:
 l=vtk.vtkLight();l.SetPosition(*(np.array([-42,396,-545])+np.array(vec)*1500));l.SetFocalPoint(-42,396,-545);l.SetColor(*clr);l.SetIntensity(amp);ren.AddLight(l)
def look(tag,new=None):
 ren.RemoveAllViewProps()
 if new is None:new=F/'directCAD4.stl'
 g=tm.load(new);show(g,'4b5156')
 foot=tm.load(F/'liveV_Right rear corner - half hex.stl');show(foot,'3b4248')
 show(tm.load(F/'liveV_Right rear foot accent.stl'),'db231b')
 pic(tag,(-51,394,-552),(-.42,1,-.15),82,870,503)
 if tag=='before':
  ren.RemoveAllViewProps();g=tm.load(F/'directCAD3.stl');g.vertices=np.c_[g.vertices[:,1]-388.875,g.vertices[:,0]+390,g.vertices[:,2]];g.invert();show(g,'4b5156')
  pic('side',(-51,394,-552),(-.42,1,-.15),82,700,406)
if __name__=='__main__':look('before') if len(sys.argv)==1 else look(sys.argv[1],sys.argv[2])
