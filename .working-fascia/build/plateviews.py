import vtk,sys
from pathlib import Path
r=open('../render.py').read().split("show('black'")[0].replace("ren.AddActor(ob)","ren.AddActor(ob)\n return ob")
exec(r)
ren.SetBackground(.97,.97,.97);ren.SetUseFXAA(True)
for d,c in [((-.5,-.7,1.2),.86),((.8,-.45,.3),.65),((-.4,.8,.3),.37)]:
 l=vtk.vtkLight();l.SetPosition(*d);l.SetFocalPoint(0,0,0);l.SetColor(1,1,1);l.SetIntensity(c);ren.AddLight(l)
for mode in ['production','pairplate']:
 ren.RemoveAllViewProps()
 if mode=='production':
  for name,color in [('black',(.19,.205,.224)),('fineaccent',(.93,.03,.04))]:
   q=show(name,color,.12);q.SetPosition(0,0,550)
 else:
  for name,shift in [('A right front corner',48),('B left front corner',-48)]:
   q=show('../../outputs/R2 250/Curved front/'+name,(.19,.205,.224),.12);q.SetPosition(shift,0,0)
 cam=ren.GetActiveCamera();cam.ParallelProjectionOn();cam.SetViewUp(0,0,1);cam.SetFocalPoint(0,0,0);cam.SetPosition(*((160,-700,325) if mode=='production' else (150,-400,370)));ren.ResetCamera();cam.SetParallelScale(179 if mode=='production' else 94)
 for n,tail in [(512,''),(128,'_small')]:
  win.SetSize(n,n);ren.ResetCameraClippingRange();win.Render();f=vtk.vtkWindowToImageFilter();f.SetInput(win);f.Update()
  writer=vtk.vtkPNGWriter();writer.SetFileName(f'{mode}/plate_1{tail}.png');writer.SetInputConnection(f.GetOutputPort());writer.Write()
