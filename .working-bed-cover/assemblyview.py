from renders import *
from init import *
import vtk
from vtk.util.numpy_support import vtk_to_numpy
lights()
ren.SetBackground(.955,.96,.965)
window.SetSize(2880,1900)
def at(m,center,col,angles=(0,0,0)):
 act=show(m,col)
 act.SetOrigin(*m.bounds.mean(0));act.SetPosition(*(np.array(center)-m.bounds.mean(0)));act.SetOrientation(*angles)
 return act
cad=loadparts()
for i,(g,pos,col,angles) in enumerate(zip(cad,[(-168,0,0),(-54,0,0),(103,0,116),(103,0,-108),(103,0,4)],['343941','454e5b','39404a','39404a','424954'],[(0,0,0),(0,0,0),(23,0,-3),(23,0,0),(-12,0,-33)])):
 m=merge([g]);at(m,pos,col,angles)
def label(x,y,txt,sz,color=(.12,.15,.2)):
 act=vtk.vtkTextActor();act.SetInput(txt);prop=act.GetTextProperty()
 prop.SetFontFamilyToArial();prop.SetFontSize(int(sz*2));prop.SetColor(*color);prop.SetJustificationToCentered();prop.SetVerticalJustificationToCentered()
 act.SetPosition(2*x,2*(950-y));ren.AddViewProp(act)
cam=ren.GetActiveCamera();cam.SetFocalPoint(-23,0,0);cam.SetPosition(-367,-1000,120);cam.SetViewUp(0,0,1);cam.ParallelProjectionOn();cam.SetParallelScale(199)
ren.ResetCameraClippingRange()
for x,y,title,sub in [(392,54,'01   Cover','M3 × 8  ·  four places'),(650,54,'02   Tray','Four lid inserts'),(1005,86,'03   Upper mount','One insert  ·  two T-nuts'),(1005,327,'05   Moving saddle','Two spacers  ·  two M3 × 25'),(1005,605,'04   Lower mount','Two inserts  ·  two T-nuts')]:
 label(x,y,title,24);label(x,y+28,sub,18,(.31,.37,.43))
save(str(D/'Parts.png'),2)
