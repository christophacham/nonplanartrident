from base import *
out=Path('new')
root=Path(os.environ['R'])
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
 prop=act.GetProperty();prop.SetColor(*[j/255. for j in bytes.fromhex(c)]);prop.SetInterpolationToPhong();prop.SetAmbient(.33);prop.SetDiffuse(.72);prop.SetSpecular(.11);prop.SetSpecularPower(38)
 ren.AddActor(act);return act
for vec,clr,amp in [((-.6,-.75,-.8),(1,.99,.98),.78),((.3,.6,-1),(.91,.93,1),.75),((.2,-.6,.85),(.87,.94,1),.65),((-.7,.65,.12),(1,.97,.91),.42)]:
 l=vtk.vtkLight();l.SetPosition(*vec);l.SetFocalPoint(0,0,0);l.SetColor(*clr);l.SetIntensity(amp);ren.AddLight(l)
ren.SetUseSSAO(False);ren.SetSSAORadius(1.7);ren.SetSSAOBias(.025);ren.SetSSAOKernelSize(72);ren.SetSSAOBlur(True)
def pic(name,look,pos,height,w,h):
 win.SetSize(2*w,2*h)
 cam=ren.GetActiveCamera();cam.SetFocalPoint(*look);cam.SetPosition(*(np.array(look)+np.array(pos)*640));cam.SetViewUp(0,-1,0) if pos[2]<-.5 else cam.SetViewUp(0,0,1)
 cam.ParallelProjectionOn();cam.SetParallelScale(height/2);ren.ResetCameraClippingRange()
 win.Render()
 bf=vtk.vtkWindowToImageFilter();bf.SetInput(win);bf.SetInputBufferTypeToRGB();bf.ReadFrontBufferOff();bf.Update()
 raw=ns.vtk_to_numpy(bf.GetOutput().GetPointData().GetScalars()).reshape(h*2,w*2,3)
 img=Image.fromarray(raw[::-1]);img.resize((w,h),Image.Resampling.LANCZOS).save(out/(name+'.png'))
 print(name,flush=True)
def solids(path):return cq.importers.importStep(str(path)).val().Solids()
tray=solids(out/'Source/22 Inside bed cable cover.step')
def kit(opened=False):
 for j,g in enumerate(tray):
  if opened and j in [0,5,7,9,11]:continue
  if j==0:
   cuts=[f for f in g.Faces() if abs(f.Center().y-355.2)<.0002 and f.Area()<46 and f.geomType()=='PLANE']
   assert len(cuts)==4
   for face in cuts:
    show(face.translate((0,-.006,0)),'14181e').GetProperty().SetSpecular(.015)
  show(g.translate((0,0,15.52914 if j in [4,23,24] else 0)),'ba9552' if j in [6,8,10,12,14,16,18] else ('33383e' if j==0 else '404652') if j<=4 else '66717b')
kit()
ren.RemoveAllLights()
for vec,clr,amp in [((-.72,-.54,.74),(1,.985,.96),1.35),((.9,-.26,.35),(.72,.85,1),.72),((.1,-.36,-.83),(.77,.84,1),.44),((.62,.88,.1),(1,.98,.917),.68)]:
 l=vtk.vtkLight();l.SetPosition(*(np.array([-278,354,-207])+np.array(vec)*1600));l.SetFocalPoint(-278,354,-207);l.SetColor(*clr);l.SetIntensity(amp);ren.AddLight(l)
pic('Wave detail',(-277.8,354.6,-206.0),(.245,-1,.20),49,1040,532)
pic('Wave on lid',(-277.8,354.6,-207),(-.14,-1,.15),50,900,486)
ren.RemoveAllViewProps()
ren.SetSSAORadius(5);ren.SetSSAOBias(.07)
for i,(g,pos,col,angles) in enumerate(zip(tray[:5],[(-168,0,0),(-54,0,0),(103,0,116),(103,0,-108),(103,0,4)],['343941','454e5b','39404a','39404a','424954'],[(0,0,0),(0,0,0),(23,0,-3),(23,0,0),(-12,0,-33)])):
 act=show(g,col)
 ctr=bounds(g).mean(0);act.SetOrigin(*ctr);act.SetPosition(*(np.array(pos)-ctr));act.SetOrientation(*angles)
def label(x,y,txt,sz,color=(.12,.15,.2)):
 act=vtk.vtkTextActor();act.SetInput(txt);prop=act.GetTextProperty()
 prop.SetFontFamilyToArial();prop.SetFontSize(int(sz*2));prop.SetColor(*color);prop.SetJustificationToCentered();prop.SetVerticalJustificationToCentered()
 act.SetPosition(2*x,2*(950-y));ren.AddViewProp(act)
for x,y,title,sub in [(392,54,'01   Cover','M3 × 8  ·  four places'),(650,54,'02   Tray','Four lid inserts'),(1005,86,'03   Upper mount','One insert  ·  two T-nuts'),(1005,327,'05   Moving saddle','Two spacers  ·  two M3 × 25'),(1005,605,'04   Lower mount','Two inserts  ·  two T-nuts')]:
 label(x,y,title,24);label(x,y+28,sub,18,(.31,.37,.43))
pic('Parts',(-23,0,0),(-.19,-1,.085),398,1440,950)
ren.RemoveAllViewProps()
def import_assembly(path):
 a=cq.Assembly.load(str(path))
 for g in a.children:
  col=''.join('%02x'%int(c*255) for c in g.color.toTuple()[:3]) if g.color else '42484e'
  show(g.toCompound(),col)
kit()
import_assembly(root/'T-frame/T frame - saved tilt.step')
import_assembly(root/'WAGO 413/WAGO 413 - 15 degrees.step')
pic('Installed cover',(-218,274,-339),(-.27,-1,-.125),398,1220,1100)
