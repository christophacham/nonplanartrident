import vtk,sys,os
from math import sin,cos,radians
ren=vtk.vtkRenderer();win=vtk.vtkRenderWindow();win.SetOffScreenRendering(1);win.SetSize(550,485);win.AddRenderer(ren)
def show(name,color):
 r=vtk.vtkSTLReader();r.SetFileName(name+'.stl')
 normal=vtk.vtkPolyDataNormals();normal.SetInputConnection(r.GetOutputPort());normal.SetFeatureAngle(32)
 mp=vtk.vtkPolyDataMapper();mp.SetInputConnection(normal.GetOutputPort());ob=vtk.vtkActor();ob.SetMapper(mp)
 p=ob.GetProperty();p.SetColor(*color);p.SetDiffuse(.78);p.SetAmbient(.26);p.SetSpecular(.24);p.SetSpecularPower(35)
 ren.AddActor(ob)
for n in ['live','leftshell','rightshell','../flush/end2','../flush/end3']:show(n,(.31,.32,.34))
for n in ['leftpad','rightpad']:show(n,(.87,.04,.02))
ren.SetBackground(1,1,1);ren.SetUseFXAA(True)
for d,c in [((-.5,-.7,1.2),.86),((.8,-.45,.3),.65),((-.4,.8,.3),.37)]:
 l=vtk.vtkLight();l.SetPosition(*d);l.SetFocalPoint(0,0,0);l.SetColor(1,1,1);l.SetIntensity(c);ren.AddLight(l)
def view(i,center,d,up,scale,roll):
 cam=ren.GetActiveCamera();cam.SetViewUp(*up);cam.SetFocalPoint(*center);cam.SetPosition(*[c+400*t for c,t in zip(center,d)]);cam.ParallelProjectionOn();cam.SetParallelScale(scale);cam.Roll(roll);ren.ResetCameraClippingRange();win.Render()
 f=vtk.vtkWindowToImageFilter();f.SetInput(win);f.Update()
 writer=vtk.vtkPNGWriter();writer.SetFileName(f'why{i}.png');writer.SetInputConnection(f.GetOutputPort());writer.Write()
if __name__=='__main__':
 for i,x in enumerate([1,-1]):
  view(i,(x*158,5,-552),(-.28*x,1,-.19),(0,0,1),36,0)
  view(i+2,(x*158,5,-552),(-.22*x,1,-.19),(-x,0,0),36,-30)
