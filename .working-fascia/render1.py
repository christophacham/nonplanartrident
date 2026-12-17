import vtk,sys
from pathlib import Path
from math import sin,cos,radians
ren=vtk.vtkRenderer(); win=vtk.vtkRenderWindow();win.SetOffScreenRendering(1);win.AddRenderer(ren)
def show(name,color,gloss=0.1):
 rr=vtk.vtkSTLReader(); rr.SetFileName(name+'.stl')
 normal=vtk.vtkPolyDataNormals();normal.SetInputConnection(rr.GetOutputPort());normal.SetFeatureAngle(32)
 mp=vtk.vtkPolyDataMapper();mp.SetInputConnection(normal.GetOutputPort())
 ob=vtk.vtkActor();ob.SetMapper(mp)
 p=ob.GetProperty();p.SetColor(*color);p.SetDiffuse(.80);p.SetAmbient(.24);p.SetSpecular(gloss);p.SetSpecularPower(32)
 ren.AddActor(ob)
show('black',(.21,.222,.241));show('red',(.94,.03,.02));show('display',(.105,.145,.176),.3)
ren.SetBackground(.93,.94,.95);ren.UseFXAAOn()
for d,c in [((-.5,-.7,1.2),.86),((.8,-.45,.3),.65),((-.4,.8,.3),.37)]:
 l=vtk.vtkLight();l.SetPosition(*d);l.SetFocalPoint(0,0,0);l.SetIntensity(c);ren.AddLight(l)
for i,d in enumerate([(0,-1,.23),(.66,-1,.78),(-1,-.47,.55),(0,1,-.4)]):
 cam=ren.GetActiveCamera();cam.SetViewUp(0,0,1);center=(0,-34,-552);cam.SetFocalPoint(*center);cam.SetPosition(*[c+400*t for c,t in zip(center,d)]);cam.ParallelProjectionOn()
 win.SetSize(1350,[370,670,920,430][i]);cam.SetParallelScale([53,96,109,60][i]);ren.ResetCameraClippingRange();win.Render()
 f=vtk.vtkWindowToImageFilter();f.SetInput(win);f.Update()
 writer=vtk.vtkPNGWriter();writer.SetFileName(f'angle{i}.png');writer.SetInputConnection(f.GetOutputPort());writer.Write()
